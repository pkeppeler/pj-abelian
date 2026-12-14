"""Regression tests for lines/L34/qid34.c.

usage: python regress.py BUILD_DIR [--big U0.int64 W REF.raw REF.U]...

BUILD_DIR is a scratch directory outside the repo; binaries and temporary files go there.

Part A (small grids, all parities). Three programs must agree byte for byte on exit code, out.raw and out.U:
  qid34 (uint32 indices), qid34 built with -DIDX64, and the unmodified lines/L14/qidc.c.
  Verified results are also compared with solver/brute.c, an independent full-grid method.
  Seeds: the band bound; the exact potential minus a random symmetric nonnegative field (undershoot);
  the exact potential plus a block bump (overshoot), with and without peeling.
Part B (fault injection). qid34 built with -DQID_FAULT=k loses one chip transfer at toppling k. The certificate must
  fail every time. The script reports how often the burning test alone would have accepted the damaged result.
Part C (--big, optional). A stored seed with reference outputs from L14 qidc: byte-identical out.raw and out.U, a
  kill-and-resume run through the checkpoint, plus time and peak memory.
"""
import os, sys, subprocess, itertools, resource, signal, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")


def build(bd):
    os.makedirs(bd, exist_ok=True)
    cc = ["gcc", "-O3", "-march=native", "-Wall", "-Wextra", "-Werror"]
    src = os.path.join(HERE, "qid34.c")
    jobs = [(cc + ["-o", "qid34", src]), (cc + ["-DIDX64", "-o", "qid34_64", src]),
            (cc + ["-DQID_FAULT=fault_k", "-Dfault_k=atoll(getenv(\"QID_FAULT_K\"))", "-o", "qid34_fault", src]),
            ["gcc", "-O3", "-march=native", "-Wall", "-o", "qidc", os.path.join(ROOT, "lines", "L14", "qidc.c")],
            ["gcc", "-O3", "-march=native", "-Wall", "-I" + os.path.join(ROOT, "solver"), "-o", "brute",
             os.path.join(ROOT, "solver", "brute.c")]]
    for j in jobs:
        subprocess.run(j, cwd=bd, check=True)


def run(bd, prog, W, H, u0, tag, env=None):
    raw, U = os.path.join(bd, tag + ".raw"), os.path.join(bd, tag + ".U")
    for p in (raw, U, raw + ".unburnt"):
        if os.path.exists(p): os.unlink(p)
    r = subprocess.run([os.path.join(bd, prog), str(W), str(H), u0, raw, U], capture_output=True, text=True,
                       env=dict(os.environ, **(env or {})))
    return r.returncode, (open(raw, "rb").read() if os.path.exists(raw) else None), \
        (open(U, "rb").read() if os.path.exists(U) else None), r.stdout.strip()


def quarter(W, H):
    return (W + 1) // 2, (H + 1) // 2


def band_seed(W, H):
    Wq, Hq = quarter(W, H)
    x = np.arange(Wq, dtype=np.int64)
    return np.broadcast_to((x + 1) * (x - W), (Hq, Wq)).copy()


def three_way(bd, W, H, U0, name, env=None, expect=None):
    """Run the three programs on one seed. Returns (exit code, raw, U) after asserting they agree."""
    u0 = os.path.join(bd, "u0.int64"); U0.astype(np.int64).tofile(u0)
    res = [run(bd, p, W, H, u0, p, env) for p in ("qidc", "qid34", "qid34_64")]
    for p, r in zip(("qid34", "qid34_64"), res[1:]):
        assert r[0] == res[0][0], "%s %dx%d: exit %d vs qidc %d\n%s\n%s" % (name, W, H, r[0], res[0][0], r[3], res[0][3])
        assert r[1] == res[0][1], "%s %dx%d: out.raw differs (%s)" % (name, W, H, p)
        assert r[2] == res[0][2], "%s %dx%d: out.U differs (%s)" % (name, W, H, p)
    if expect is not None:
        assert res[0][0] == expect, "%s %dx%d: exit %d, expected %d\n%s" % (name, W, H, res[0][0], expect, res[1][3])
    return res[1]


def part_a(bd):
    rng = np.random.default_rng(34)
    sizes = [(w, h) for w, h in itertools.product(range(1, 13), repeat=2)]
    sizes += [(16, 24), (17, 24), (16, 25), (17, 25), (31, 47), (40, 60), (41, 61), (64, 96), (65, 97), (100, 150), (101, 151)]
    n = dict(band_ok=0, band_rej=0, brute=0, under=0, over_peel=0, over_nopeel=0)
    for W, H in sizes:
        Wq, Hq = quarter(W, H)
        code, raw, U, _ = three_way(bd, W, H, band_seed(W, H), "band")
        # ground truth from the independent brute-force program, and the exact potential from it via qid34
        r = subprocess.run([os.path.join(bd, "brute"), str(W), str(H), os.path.join(bd, "brute.raw")], capture_output=True, text=True)
        assert r.returncode == 0, "brute failed at %dx%d" % (W, H)
        e = np.fromfile(os.path.join(bd, "brute.raw"), np.uint8).reshape(H, W)
        assert np.array_equal(e, e[::-1]) and np.array_equal(e, e[:, ::-1])
        if code == 0:
            n["band_ok"] += 1; n["brute"] += 1
            assert np.array_equal(np.frombuffer(raw, np.uint8).reshape(Hq, Wq), e[:Hq, :Wq]), "band %dx%d: not the brute-force identity" % (W, H)
            Ux = np.frombuffer(U, np.int64).reshape(Hq, Wq)
        else:
            n["band_rej"] += 1
            continue
        # undershoot: exact potential minus a random nonnegative field (any integer field on the quarter is symmetric)
        d = rng.integers(0, 4, size=(Hq, Wq))
        code, raw2, U2, _ = three_way(bd, W, H, Ux - d, "under", expect=0)
        assert raw2 == raw and U2 == U, "under %dx%d: different result" % (W, H)
        n["under"] += 1
        # overshoot: exact potential plus a bump, with peeling (must recover) and without (must be rejected)
        if Wq >= 3 and Hq >= 3:
            b = np.zeros((Hq, Wq), np.int64); y0, x0 = rng.integers(0, Hq - 1), rng.integers(0, Wq - 1)
            b[y0:y0 + 2, x0:x0 + 2] = rng.integers(1, 4)
            for k in ("1", "3"):
                code, raw3, U3, _ = three_way(bd, W, H, Ux + b, "over", env=dict(QID_PEEL="100000", QID_PEEL_K=k), expect=0)
                assert raw3 == raw and U3 == U, "over+peel %dx%d: different result" % (W, H)
            n["over_peel"] += 1
            code, raw4, _, _ = three_way(bd, W, H, Ux + b, "over-nopeel", expect=2)
            assert raw4 is None
            n["over_nopeel"] += 1
    print("part A: %d sizes; band seed verified %d (all equal to brute force), rejected %d; undershoot %d; "
          "overshoot recovered by peeling %d, rejected without peeling %d: PASS" %
          (len(sizes), n["band_ok"], n["band_rej"], n["under"], n["over_peel"], n["over_nopeel"]))


def part_b(bd):
    trials = cert_fail = burn_pass = 0
    for W, H in [(16, 24), (17, 25), (40, 60), (41, 61), (64, 96), (100, 150)]:
        u0 = os.path.join(bd, "u0.int64"); band_seed(W, H).tofile(u0)
        _, _, _, line = run(bd, "qid34", W, H, u0, "ok")
        T = int(line.split(" topplings")[0].split()[-1])
        for k in sorted({0, 1, T // 7, T // 3, T // 2, (2 * T) // 3, T - T // 50}):
            code, raw, _, line = run(bd, "qid34_fault", W, H, u0, "fault", env=dict(QID_FAULT_K=str(k)))
            trials += 1
            assert code == 2 and raw is None, "fault at %d on %dx%d was accepted: %s" % (k, W, H, line)
            assert "certificate FAIL" in line, line
            cert_fail += 1
            burn_pass += "burning test PASS" in line and "final range [0,3]" in line
    print("part B: %d lost-update faults; certificate rejected %d; burning test and range check alone would have "
          "accepted %d: PASS" % (trials, cert_fail, burn_pass))


def part_c(bd, u0, W, ref_raw, ref_U):
    H = 3 * W // 2
    t0 = time.time()
    before = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
    code, raw, U, line = run(bd, "qid34", W, H, u0, "big")
    rss = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
    Wq, Hq = quarter(W, H)
    print(line)
    assert code == 0
    assert raw == open(ref_raw, "rb").read(), "out.raw differs from the reference"
    assert U == open(ref_U, "rb").read(), "out.U differs from the reference"
    print("part C %d: byte-identical out.raw and out.U; wall %.0fs; peak RSS %.2f GB = %.1f B/cell%s" %
          (W, time.time() - t0, rss / 2**20, rss * 1024 / (Wq * Hq), "" if rss > before else " (upper bound: earlier child was larger)"))
    # kill and resume through the checkpoint
    ck = os.path.join(bd, "big.ckpt")
    if os.path.exists(ck): os.unlink(ck)
    env = dict(os.environ, QID_CKPT=ck, QID_CKPT_SEC="1")
    args = [os.path.join(bd, "qid34"), str(W), str(H), u0, os.path.join(bd, "res.raw"), os.path.join(bd, "res.U")]
    p = subprocess.Popen(args, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    while not os.path.exists(ck) and p.poll() is None: time.sleep(0.2)
    time.sleep(1.5); p.send_signal(signal.SIGKILL); p.wait()
    assert os.path.exists(ck), "run finished before the first checkpoint; use a larger seed"
    r = subprocess.run(args, env=env, capture_output=True, text=True)
    assert r.returncode == 0 and "resumed from checkpoint" in r.stderr, r.stderr[-500:]
    assert open(args[4], "rb").read() == raw and open(args[5], "rb").read() == U, "resumed run differs"
    print("part C %d: killed and resumed from a checkpoint, result identical: PASS" % W)
    for f in (ck, args[4], args[5]): os.unlink(f)


if __name__ == "__main__":
    bd = os.path.abspath(sys.argv[1])
    assert not bd.startswith(os.path.abspath(ROOT) + os.sep), "BUILD_DIR must be outside the repository"
    build(bd)
    part_a(bd)
    part_b(bd)
    a = sys.argv[2:]
    while a:
        assert a[0] == "--big"
        part_c(bd, a[1], int(a[2]), a[3], a[4]); a = a[5:]
