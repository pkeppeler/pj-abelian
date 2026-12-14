#!/usr/bin/env python3
"""
Tests for verify.c (referee RV1, line L34).

    python3 test_verifier.py BUILD_DIR SCRATCH_DIR [--brute PATH_TO_solver/brute] [--quick]

BUILD_DIR must contain: verify, verify_lapdump (-DLAP_DUMP), verify_burn (-DBURN_ONLY), fullgrid_ref.
See the Makefile. All generated files go to SCRATCH_DIR. Exit status 0 iff every test passed.

Everything here is independent of the project's solvers: identities come from the textbook formula
id = stab(c - stab(c)) with c = 6 everywhere (own vectorised toppler), potentials from the two odometers,
and the oracle is a plain full-grid Python implementation of the spec (sec. 2), with Python integers.
The only use of project code is running solver/brute as a black box to compare identities (part A).
"""
import hashlib, itertools, lzma, os, random, re, subprocess, sys
from fractions import Fraction
import numpy as np

BUILD, SCR = sys.argv[1], sys.argv[2]
BRUTE = sys.argv[sys.argv.index("--brute") + 1] if "--brute" in sys.argv else None
QUICK = "--quick" in sys.argv
os.makedirs(SCR, exist_ok=True)
VERIFY, LAPDUMP, BURN, REF = (os.path.join(BUILD, n) for n in ("verify", "verify_lapdump", "verify_burn", "fullgrid_ref"))
rng = random.Random(20261214)
results = []          # (name, cases, failures)
fail_notes = []


def record(name, cases, failures, note=""):
    results.append((name, cases, failures, note))
    print(f"{'ok  ' if not failures else 'FAIL'} {name}: {cases} cases, {failures} failures {note}", flush=True)


# ---------------------------------------------------------------- own mathematics (full grid)

def stabilise(c):
    """Stabilise c >= 0 on the full grid; returns (stable configuration, odometer)."""
    c = c.astype(np.int64).copy()
    u = np.zeros_like(c)
    while True:
        t = c >> 2
        if not t.any():
            return c, u
        u += t
        c -= 4 * t
        c[1:, :] += t[:-1, :]
        c[:-1, :] += t[1:, :]
        c[:, 1:] += t[:, :-1]
        c[:, :-1] += t[:, 1:]


def lap_full(V):
    """Lap of a full-grid array of Python ints (dtype object) or int64, sink outside. Returns object array."""
    V = np.asarray(V, dtype=object)
    H, W = V.shape
    P = np.zeros((H + 2, W + 2), dtype=object)
    P[1:-1, 1:-1] = V
    return P[1:-1, :-2] + P[1:-1, 2:] + P[:-2, 1:-1] + P[2:, 1:-1] - 4 * V


_id_cache = {}


def identity(W, H):
    """(e, V) on the full grid: e the identity, V integer with Lap V = e."""
    if (W, H) not in _id_cache:
        c = np.full((H, W), 6, np.int64)
        s1, u1 = stabilise(c)
        e, u2 = stabilise(c - s1)
        V = u2 - u1
        assert (lap_full(V) == e).all() and e.min() >= 0 and e.max() <= 3
        assert (e == e[::-1]).all() and (e == e[:, ::-1]).all() and (V == V[::-1]).all() and (V == V[:, ::-1]).all()
        assert burn_full(e).all()
        _id_cache[(W, H)] = (e, V)
    return _id_cache[(W, H)]


def burn_full(e):
    """Dhar burning, spec sec. 2 form, on the full grid. Returns the boolean burnt array."""
    H, W = e.shape
    burnt = np.zeros((H, W), bool)
    unb = np.full((H, W), 4, np.int64)
    unb[0, :] -= 1; unb[-1, :] -= 1; unb[:, 0] -= 1; unb[:, -1] -= 1
    work = [(y, x) for y in range(H) for x in range(W) if e[y, x] >= unb[y, x]]
    for y, x in work:
        burnt[y, x] = True
    while work:
        y, x = work.pop()
        for yy, xx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
            if 0 <= yy < H and 0 <= xx < W:
                unb[yy, xx] -= 1
                if not burnt[yy, xx] and e[yy, xx] >= unb[yy, xx]:
                    burnt[yy, xx] = True
                    work.append((yy, xx))
    return burnt


def extend(q, W, H):
    """Quarter array (Hq x Wq) to the full grid by the two mirrors."""
    Hq, Wq = q.shape
    f = np.empty((H, W), dtype=q.dtype)
    for y in range(H):
        for x in range(W):
            f[y, x] = q[min(y, H - 1 - y), min(x, W - 1 - x)]
    return f


def quarter(f):
    H, W = f.shape
    return f[:(H + 1) // 2, :(W + 1) // 2]


def oracle(W, H, Vq, Eq):
    """Spec verdict from the quarter arrays (Vq: Python ints, Eq: ints 0..255). Returns (check, cell) or ('PASS', None)."""
    Hq, Wq = (H + 1) // 2, (W + 1) // 2
    Eq = np.asarray(Eq, dtype=object).reshape(Hq, Wq)
    Vq = np.asarray(Vq, dtype=object).reshape(Hq, Wq)
    for y in range(Hq):
        for x in range(Wq):
            if not 0 <= Eq[y, x] <= 3:
                return "1", (x, y)
    e, V = extend(Eq, W, H), extend(Vq, W, H)
    L = lap_full(V)
    for y in range(Hq):
        for x in range(Wq):
            if L[y, x] != e[y, x]:
                return "2", (x, y)
    assert (L == e).all()
    b = burn_full(e.astype(np.int64))
    for y in range(Hq):
        for x in range(Wq):
            if not b[y, x]:
                return "3", (x, y)
    return "PASS", None


# ---------------------------------------------------------------- file helpers

def pack2(cells):
    cells = list(cells) + [0] * (-len(cells) % 4)
    return bytes(cells[i] | cells[i + 1] << 2 | cells[i + 2] << 4 | cells[i + 3] << 6 for i in range(0, len(cells), 4))


def write(name, data):
    p = os.path.join(SCR, name)
    with open(p, "wb") as f:
        f.write(data)
    return p


def vbytes(Vq):
    return b"".join(int(v).to_bytes(8, "little", signed=True) for v in np.asarray(Vq, dtype=object).ravel())


def run(args, exe=VERIFY):
    r = subprocess.run([exe] + [str(a) for a in args], capture_output=True)
    return r.returncode, r.stdout.decode().strip()


def parse(out):
    """-> (verdict, check, cell)"""
    verdict = out.split()[0] if out else "?"
    m = re.search(r"check=(\w+)", out)
    c = re.search(r"cell=\((\d+),(\d+)\)", out)
    return verdict, (m.group(1) if m and verdict == "FAIL" else None), ((int(c.group(1)), int(c.group(2))) if c else None)


def check_case(W, H, Vq, Eq, tag, expect=None, formats=("raw",), ref=True):
    """Run the verifier on quarter arrays, compare with the oracle (check and cell), the full-grid C reference
    (check) and, if given, the spec's expected check. Returns the number of disagreements."""
    want, cell = oracle(W, H, Vq, Eq)
    pv = write("t.V.int64", vbytes(Vq))
    cells = [int(v) for v in np.asarray(Eq, dtype=object).ravel()]
    bad = 0
    for fmt in formats:
        if fmt == "raw":
            pe = write("t.E.raw", bytes(cells))
        elif fmt == "2bit.xz":
            pe = write("t.E.q.2bit.xz", lzma.compress(pack2(cells)))
        elif fmt == "2bit":
            pe = write("t.E.q.2bit", pack2(cells))
        elif fmt == "raw.xz":
            pe = write("t.E.raw.xz", lzma.compress(bytes(cells)))
        rc, out = run([W, H, pv, pe])
        verdict, chk, c = parse(out)
        got = "PASS" if verdict == "PASS" else chk
        ok = got == want and (rc == 0) == (want == "PASS") and (want == "PASS" or c == cell)
        ok = ok and hashlib.sha256(open(pv, "rb").read()).hexdigest() in out and hashlib.sha256(open(pe, "rb").read()).hexdigest() in out
        if expect is not None and got != expect:
            ok = False
        if not ok:
            bad += 1
            fail_notes.append(f"{tag} {W}x{H} fmt={fmt}: verifier '{out}' (rc {rc}); oracle {want} {cell}; expected {expect}")
    if ref and max(cells) <= 255:
        pe = write("t.E.raw", bytes(cells))
        rc, out = run([W, H, pv, pe], REF)
        m = re.search(r"check=(\w+)", out)
        got = "PASS" if "REF PASS" in out else (m.group(1) if m else "?")
        if got != want:
            bad += 1
            fail_notes.append(f"{tag} {W}x{H}: full-grid reference '{out}' vs oracle {want}")
    return bad


# ---------------------------------------------------------------- sizes

SMALL = [(W, H) for W in range(1, 13) for H in range(1, 13)]
LARGER = [(31, 47), (32, 48), (31, 48), (32, 47), (50, 75), (51, 75), (50, 77), (64, 64), (65, 65), (1, 40), (2, 41),
          (40, 1), (41, 2), (3, 100), (100, 150), (101, 151), (100, 151), (101, 150), (128, 192), (150, 100)]
if QUICK:
    LARGER = LARGER[:6]
ALL = SMALL + LARGER

# ---------------------------------------------------------------- 0. sha256 implementation

def test_sha():
    bad = n = 0
    for size in list(range(0, 130)) + [1000, 4096, 65535, 65536, 65537, 1 << 20, (1 << 20) + 55, (1 << 20) + 56, 3 * (1 << 20) + 7]:
        data = rng.randbytes(size)
        # use a 1 x 1 grid: both hashes are printed whatever the verdict
        pv, pe = write("s.V", data), write("s.E", data[::-1])
        _, out = run([1, 1, pv, pe])
        n += 1
        if f"sha256(V)={hashlib.sha256(data).hexdigest()}" not in out or f"sha256(E)={hashlib.sha256(data[::-1]).hexdigest()}" not in out:
            bad += 1
            fail_notes.append(f"sha size {size}: {out}")
    record("0. sha256 of both files vs hashlib (sizes 0..129 and around block and buffer limits)", n, bad)


# ---------------------------------------------------------------- A. positive

def test_positive():
    bad = n = nb = badb = 0
    all3 = []
    for W, H in ALL:
        e, V = identity(W, H)
        if (e == 3).all():
            all3.append((W, H))
        n += 1
        bad += check_case(W, H, quarter(V), quarter(e), "A", expect="PASS", formats=("raw", "2bit.xz", "2bit", "raw.xz"))
        if BRUTE:
            pb = os.path.join(SCR, "brute.raw")
            subprocess.run([BRUTE, str(W), str(H), pb], capture_output=True, check=True)
            b = np.frombuffer(open(pb, "rb").read(), np.uint8)
            nb += 1
            if b.size == W * H:
                same = (b.reshape(H, W) == e).all()
            elif b.size == quarter(e).size:
                same = (b.reshape(quarter(e).shape) == quarter(e)).all()
            else:
                same = False
            if not same:
                badb += 1
                fail_notes.append(f"A {W}x{H}: own identity differs from solver/brute")
    record("A1. identity + own V: PASS in 4 formats; oracle and full-grid reference agree", n, bad,
           f"(sizes: all W,H in 1..12 and {len(LARGER)} larger)")
    if BRUTE:
        record("A2. own brute-force identity equals solver/brute output", nb, badb)
    print("    sizes whose identity is 3 everywhere (N3 not constructible):", all3)
    return all3


# ---------------------------------------------------------------- B. Lap on the quarter vs full grid

def test_lap():
    bad = n = 0
    sizes = SMALL + [(31, 47), (32, 48), (31, 48), (32, 47), (1, 40), (2, 41), (40, 1), (41, 2)]
    for W, H in sizes:
        Hq, Wq = (H + 1) // 2, (W + 1) // 2
        for lim in (3, 10 ** 6, (1 << 60) - 1):
            Vq = np.array([rng.randint(-lim, lim) for _ in range(Wq * Hq)], dtype=object).reshape(Hq, Wq)
            if lim == (1 << 60) - 1:   # extreme values, both signs, to exercise the overflow bound
                Vq = np.array([rng.choice((-lim, lim, lim - 1, 0)) for _ in range(Wq * Hq)], dtype=object).reshape(Hq, Wq)
            pv = write("l.V", vbytes(Vq))
            pe = write("l.E", bytes(Wq * Hq))
            r = subprocess.run([LAPDUMP, str(W), str(H), pv, pe], capture_output=True)
            got = [int.from_bytes(r.stdout[i:i + 8], "little", signed=True) for i in range(0, len(r.stdout), 8)]
            want = [int(v) for v in quarter(lap_full(extend(Vq, W, H))).ravel()]
            n += 1
            if got != want:
                bad += 1
                fail_notes.append(f"B lap {W}x{H} lim {lim}")
    record("B. (Lap V) on every quarter cell, verify.c mirror rules vs full-grid Python integers (random V, 3 ranges)", n, bad)


# ---------------------------------------------------------------- C. burn on the quarter vs full grid

def test_burn():
    bad = n = partial = full = 0
    sizes = SMALL + [(31, 47), (32, 48), (31, 48), (32, 47), (1, 40), (2, 41), (40, 1), (41, 2)]
    reps = 3 if QUICK else 12
    for W, H in sizes:
        Hq, Wq = (H + 1) // 2, (W + 1) // 2
        for rep in range(reps):
            wts = [(1, 1, 1, 1), (1, 2, 4, 8), (0, 1, 3, 6), (0, 0, 1, 3), (1, 1, 6, 12), (0, 1, 1, 30)][rep % 6]
            Eq = np.array(rng.choices(range(4), wts, k=Wq * Hq), dtype=np.int64).reshape(Hq, Wq)
            b = burn_full(extend(Eq, W, H))
            assert (b == b[::-1]).all() and (b == b[:, ::-1]).all()
            bq = quarter(b).ravel()
            want_n = int(bq.sum())
            want_first = -1 if bq.all() else int(np.argmin(bq))
            partial += 0 < want_n < bq.size
            full += want_n == bq.size
            pe = write("b.E", bytes(int(v) for v in Eq.ravel()))
            for q in ((), ("-q", "1"), ("-q", "3")):
                rc, out = run(list(q) + [W, H, pe], BURN)
                n += 1
                if out != f"BURN burnt={want_n} of={bq.size} first_unburnt={want_first}":
                    bad += 1
                    fail_notes.append(f"C burn {W}x{H} q={q}: {out} want {want_n} {want_first}")
    record("C. burnt set of the quarter burn vs full-grid Python burn (random symmetric stable e; queue default, 1, 3)",
           n, bad, f"({full // 1} fully burnt, {partial} partly burnt configurations)")


# ---------------------------------------------------------------- D. negative vectors

def test_negative(all3):
    cnt = {k: [0, 0] for k in ("N1", "N2", "N3", "N4", "N4b", "N5", "N5-2bit", "N7", "N8", "N10")}
    n4_sizes, n5_sizes, n7_pass, n8_pass = [], [], [], []
    sizes = ALL if not QUICK else SMALL
    for W, H in sizes:
        e, V = identity(W, H)
        eq, vq = quarter(e).astype(object), quarter(V).astype(object)
        Hq, Wq = eq.shape
        cells = [(y, x) for y in range(Hq) for x in range(Wq)]
        pick = cells if len(cells) <= 36 else rng.sample(cells, 10) + [cells[0], cells[-1], (0, Wq - 1), (Hq - 1, 0)]
        small = W <= 12 and H <= 12
        # N1: one cell of e changed
        for y, x in pick:
            for v in range(4):
                if v != eq[y, x]:
                    e2 = eq.copy(); e2[y, x] = v
                    want, cell = oracle(W, H, vq, e2)
                    cnt["N1"][0] += 1
                    cnt["N1"][1] += check_case(W, H, vq, e2, "N1", expect="2", ref=small) + (cell != (x, y))
        # N2: one cell of V changed by 1
        for y, x in pick:
            for d in (1, -1):
                v2 = vq.copy(); v2[y, x] += d
                cnt["N2"][0] += 1
                cnt["N2"][1] += check_case(W, H, v2, eq, "N2", expect="2", ref=small)
        # N3: e' = 3 everywhere, true V
        if (W, H) not in all3:
            cnt["N3"][0] += 1
            cnt["N3"][1] += check_case(W, H, vq, np.full_like(eq, 3), "N3", expect="2")
        # N4 / N5: V + 1, e - beta
        beta = np.zeros((H, W), dtype=object)
        beta[0, :] += 1; beta[-1, :] += 1; beta[:, 0] += 1; beta[:, -1] += 1
        e2 = quarter(e.astype(object) - beta)
        if e2.min() >= 0:
            n4_sizes.append((W, H))
            cnt["N4"][0] += 1
            cnt["N4"][1] += check_case(W, H, vq + 1, e2, "N4", expect="3", formats=("raw", "2bit.xz"))
        else:
            n5_sizes.append((W, H))
            cnt["N5"][0] += 1
            cnt["N5"][1] += check_case(W, H, vq + 1, e2 % 256, "N5", expect="1")
            # the 2-bit format cannot hold a negative cell: -1 is stored as 3, and the failure moves to check 2
            cnt["N5-2bit"][0] += 1
            cnt["N5-2bit"][1] += check_case(W, H, vq + 1, e2 % 4, "N5-2bit", expect="2", formats=("2bit.xz",))
        # N4b: V + s 1_S for symmetric rectangles S, kept when Lap stays in 0..3: stable, class 0, not the identity
        if small:
            for a in range(0, (W + 1) // 2):
                for b in range(0, (H + 1) // 2):
                    for s in (1, -1):
                        if a == 0 and b == 0 and s == 1:
                            continue
                        V2 = V.astype(object).copy()
                        V2[b:H - b, a:W - a] += s
                        e3 = lap_full(V2)
                        if e3.min() >= 0 and e3.max() <= 3:
                            cnt["N4b"][0] += 1
                            cnt["N4b"][1] += check_case(W, H, quarter(V2), quarter(e3), "N4b", expect="3")
        # N7: same files, a width or height of the other parity with the same quarter size
        for W2, H2 in ((W + 1 if W % 2 else W - 1, H), (W, H + 1 if H % 2 else H - 1), (W + 1 if W % 2 else W - 1, H + 1 if H % 2 else H - 1)):
            want, _ = oracle(W2, H2, vq, eq)
            cnt["N7"][0] += 1
            cnt["N7"][1] += check_case(W2, H2, vq, eq, "N7")
            if want == "PASS":
                n7_pass.append((W, H, W2, H2))
        # N8: same files, W and H swapped (the byte counts agree)
        if W != H:
            want, _ = oracle(H, W, vq.reshape(Wq, Hq), eq.reshape(Wq, Hq))
            cnt["N8"][0] += 1
            cnt["N8"][1] += check_case(H, W, vq.reshape(Wq, Hq), eq.reshape(Wq, Hq), "N8")
            if want == "PASS":
                n8_pass.append((W, H))
        # N10: e = 0, V = 0: stable, class 0, recurrent only on the 1 x 1 grid
        cnt["N10"][0] += 1
        cnt["N10"][1] += check_case(W, H, np.zeros_like(vq), np.zeros_like(eq), "N10", expect="PASS" if (W, H) == (1, 1) else "3")
    record("N1. one cell of e changed to each other value: FAIL check 2 at that cell", *cnt["N1"])
    record("N2. one cell of V changed by +1 and by -1: FAIL check 2 at the oracle's cell", *cnt["N2"])
    record("N3. e' = 3 everywhere with the true V: FAIL check 2", *cnt["N3"], f"(not constructible on {len(all3)} sizes, see A)")
    record("N4. V + 1, e - beta >= 0: FAIL check 3 (raw and 2bit.xz)", *cnt["N4"], f"sizes: {n4_sizes}")
    record("N4b. V +- indicator of a centred rectangle, Lap in 0..3: FAIL check 3", *cnt["N4b"])
    record("N5. V + 1, e - beta with a negative cell, raw uint8 (-1 stored as 255): FAIL check 1", *cnt["N5"], f"({len(n5_sizes)} sizes)")
    record("N5-2bit. same in 2-bit format (-1 stored as 3): FAIL check 2", *cnt["N5-2bit"])
    record("N7. certificate presented with the other parity of W and/or H: verdict equals the oracle's", *cnt["N7"],
           f"(oracle PASS in {len(n7_pass)} cases: {n7_pass})")
    record("N8. certificate presented with W and H swapped: verdict equals the oracle's", *cnt["N8"],
           f"(oracle PASS in {len(n8_pass)} cases: {n8_pass})")
    record("N10. e = 0, V = 0: FAIL check 3 (PASS on 1 x 1, where 0 is the identity)", *cnt["N10"])


def test_sizes_and_formats():
    """N6 and the file-level vectors."""
    bad = n = 0

    def expect(args, want_rc, want_sub, tag):
        nonlocal bad, n
        rc, out = run(args)
        n += 1
        if rc != want_rc or want_sub not in out or not out.startswith("FAIL" if want_rc else "PASS") or out.count("\n"):
            bad += 1
            fail_notes.append(f"{tag}: rc {rc} '{out}' (wanted rc {want_rc} and '{want_sub}')")

    for W, H in [(1, 1), (2, 2), (5, 7), (8, 12), (9, 12), (32, 48), (31, 47)]:
        e, V = identity(W, H)
        cells = [int(v) for v in quarter(e).ravel()]
        vb = vbytes(quarter(V))
        Wq = (W + 1) // 2
        good_v, good_raw = write("f.V.int64", vb), write("f.E.raw", bytes(cells))
        good_xz = write("f.E.q.2bit.xz", lzma.compress(pack2(cells)))
        expect([W, H, good_v, good_raw], 0, "PASS", "baseline raw")
        expect([W, H, good_v, good_xz], 0, "PASS", "baseline xz")
        # N6: V truncated or over-long
        for name, data in (("-1 byte", vb[:-1]), ("-8 bytes", vb[:-8]), ("-1 row", vb[:-8 * Wq]), ("empty", b""),
                           ("+1 byte", vb + b"\0"), ("+8 bytes", vb + bytes(8)), ("+1 row", vb + vb[:8 * Wq])):
            expect([W, H, write("f.Vbad", data), good_raw], 1, "check=size file=V", f"N6 V {name} {W}x{H}")
            expect([W, H, write("f.Vbad", data), good_xz], 1, "check=size file=V", f"N6 V {name} {W}x{H} xz")
        # N6 through a pipe: no file size to look at, so the stream length itself is checked
        for name, data, want_rc, sub in (("exact", vb, 0, "PASS"), ("-1 byte", vb[:-1], 1, "check=size file=V"),
                                         ("+1 byte", vb + b"\0", 1, "check=size file=V"), ("empty", b"", 1, "check=size file=V")):
            r = subprocess.run([VERIFY, str(W), str(H), "/dev/stdin", good_raw], input=data, capture_output=True)
            out = r.stdout.decode().strip()
            n += 1
            if r.returncode != want_rc or sub not in out or hashlib.sha256(data).hexdigest() not in out:
                bad += 1
                fail_notes.append(f"N6 V pipe {name} {W}x{H}: rc {r.returncode} '{out}'")
        # N6: E raw truncated or over-long
        raw = bytes(cells)
        for name, data in (("-1", raw[:-1]), ("empty", b""), ("+1 zero", raw + b"\0"), ("+1 row", raw + raw[:Wq]), ("+1 bad", raw + b"\x09")):
            expect([W, H, good_v, write("f.Ebad.raw", data)], 1, "check=size file=E", f"N6 E raw {name} {W}x{H}")
        # N6: 2-bit packed, decoded length wrong
        pk = pack2(cells)
        for name, data in (("-1", pk[:-1]), ("empty", b""), ("+1", pk + b"\0"), ("x2", pk + pk)):
            expect([W, H, good_v, write("f.Ebad.q.2bit.xz", lzma.compress(data))], 1, "check=size file=E", f"N6 E 2bit.xz {name} {W}x{H}")
            expect([W, H, good_v, write("f.Ebad.q.2bit", data)], 1, "check=size file=E", f"N6 E 2bit {name} {W}x{H}")
        # N11: xz container damage
        xz = lzma.compress(pk)
        expect([W, H, good_v, write("f.Ebad.q.2bit.xz", xz + b"garbage!")], 1, "check=size file=E", f"N11 trailing garbage {W}x{H}")
        expect([W, H, good_v, write("f.Ebad.q.2bit.xz", xz[:-4])], 1, "check=size file=E", f"N11 truncated xz {W}x{H}")
        mid = bytearray(xz); mid[len(mid) // 2] ^= 0x55
        expect([W, H, good_v, write("f.Ebad.q.2bit.xz", bytes(mid))], 1, "check=size file=E", f"N11 corrupt xz {W}x{H}")
        expect([W, H, good_v, write("f.Ebad.q.2bit.xz", pk)], 1, "check=size file=E", f"N11 not xz {W}x{H}")
        # two concatenated xz streams that decode to the right bytes are a legal .xz file
        if len(pk) >= 2:
            expect([W, H, good_v, write("f.Eok.q.2bit.xz", lzma.compress(pk[:1]) + lzma.compress(pk[1:]))], 0, "PASS", f"two xz streams {W}x{H}")
        # N11: nonzero padding bits in the last packed byte
        if len(cells) % 4:
            padded = bytearray(pk); padded[-1] |= 0xC0
            expect([W, H, good_v, write("f.Ebad.q.2bit.xz", lzma.compress(bytes(padded)))], 1, "nonzero_padding", f"N11 padding {W}x{H}")
        # both files bad: size is reported before any content check
        bad_e = bytearray(raw); bad_e[0] = 7
        expect([W, H, write("f.Vbad", vb[:-8]), write("f.Ebad.raw", bytes(bad_e))], 1, "check=size file=V", f"size before check 1 {W}x{H}")
        # raw value out of range in the first and the last cell
        expect([W, H, good_v, write("f.Ebad.raw", bytes(bad_e))], 1, "check=1 cell=(0,0) e=7", f"check 1 first {W}x{H}")
        bad_e = bytearray(raw); bad_e[-1] = 4
        expect([W, H, good_v, write("f.Ebad.raw", bytes(bad_e))], 1, f"check=1 cell=({Wq - 1},{(H + 1) // 2 - 1}) e=4", f"check 1 last {W}x{H}")
        expect([W, H, good_v, write("f.Ebad.raw.xz", lzma.compress(bytes(bad_e)))], 1, "check=1", f"check 1 raw.xz {W}x{H}")
        # N12: arguments
        for args in ([0, H, good_v, good_raw], [W, 0, good_v, good_raw], [-3, H, good_v, good_raw], ["x", H, good_v, good_raw],
                     [f"{W}.0", H, good_v, good_raw], [f" {W}", H, good_v, good_raw], [W, H, good_v], [W, H, good_v, good_raw, "extra"],
                     [W, H, os.path.join(SCR, "missing"), good_raw], [W, H, good_v, os.path.join(SCR, "missing")], ["9" * 13, H, good_v, good_raw]):
            expect(args, 2, "error=", f"N12 args {args[:2]}")
    record("N6/N11/N12. truncated, over-long, damaged files and bad arguments: FAIL at the size check (or usage error)", n, bad)


def test_overflow():
    """N9: potentials for which wrapped 64-bit arithmetic would give Lap V = e."""
    bad = n = 0
    cases = [
        (1, 1, [1 << 62], [0], "2", "V_out_of_range"),          # -4 * 2^62 = -2^64 = 0 mod 2^64
        (1, 1, [-(1 << 62)], [0], "2", "V_out_of_range"),
        (2, 2, [-(1 << 63)], [0], "2", "V_out_of_range"),        # Lap = -2 V = 2^64 = 0 mod 2^64
        (1, 1, [1 << 60], [0], "2", "V_out_of_range"),
        (1, 1, [-(1 << 60)], [0], "2", "V_out_of_range"),
        (1, 1, [(1 << 60) - 1], [0], "2", "lapV=-4611686018427387900"),
        (1, 1, [-((1 << 60) - 1)], [0], "2", "lapV=4611686018427387900"),
        (3, 3, [0, 0, 0, 1 << 62], [0, 0, 0, 0], "2", "V_out_of_range"),
        (6, 6, [0] * 8 + [1 << 61], [0] * 9, "2", "V_out_of_range"),
    ]
    for W, H, Vq, Eq, chk, sub in cases:
        pv, pe = write("o.V", vbytes(Vq)), write("o.E", bytes(Eq))
        rc, out = run([W, H, pv, pe])
        n += 1
        if rc != 1 or f"check={chk}" not in out or sub not in out:
            bad += 1
            fail_notes.append(f"N9 {W}x{H} {Vq}: {out}")
    record("N9. potentials that satisfy Lap V = e only modulo 2^64, and |V| at the bound: FAIL check 2", n, bad)


def test_exhaustive():
    """Every symmetric stable e on tiny grids: the verifier must accept exactly one certificate per grid."""
    bad = n = certs = passes = 0
    sizes = [(W, H) for W in range(1, 13) for H in range(1, 13) if ((W + 1) // 2) * ((H + 1) // 2) <= (4 if QUICK else 6) and W * H <= 64]
    for W, H in sizes:
        Hq, Wq = (H + 1) // 2, (W + 1) // 2
        nq = Wq * Hq
        # reduced system on the quarter: unknowns Vq, equations at quarter cells (the extension is symmetric)
        A = [[Fraction(0)] * nq for _ in range(nq)]
        for k in range(nq):
            Vq = np.zeros((Hq, Wq), dtype=object); Vq.flat[k] = 1
            col = quarter(lap_full(extend(Vq, W, H))).ravel()
            for r in range(nq):
                A[r][k] = Fraction(int(col[r]))
        # invert by Gauss-Jordan over Q
        M = [A[r] + [Fraction(int(r == c)) for c in range(nq)] for r in range(nq)]
        for c in range(nq):
            p = next(r for r in range(c, nq) if M[r][c] != 0)
            M[c], M[p] = M[p], M[c]
            M[c] = [v / M[c][c] for v in M[c]]
            for r in range(nq):
                if r != c and M[r][c] != 0:
                    M[r] = [a - M[r][c] * b for a, b in zip(M[r], M[c])]
        inv = [row[nq:] for row in M]
        e_id = [int(v) for v in quarter(identity(W, H)[0]).ravel()]
        found = 0
        for cfg in itertools.product(range(4), repeat=nq):
            Vq = [sum(inv[r][c] * cfg[c] for c in range(nq)) for r in range(nq)]
            n += 1
            if any(v.denominator != 1 for v in Vq):
                continue
            certs += 1
            rc, out = run([W, H, write("x.V", vbytes([int(v) for v in Vq])), write("x.E", bytes(cfg))])
            is_id = list(cfg) == e_id
            found += is_id
            passes += rc == 0
            if (rc == 0) != is_id or (rc != 0 and "check=3" not in out):
                bad += 1
                fail_notes.append(f"exhaustive {W}x{H} {cfg}: {out}")
        if found != 1:
            bad += 1
            fail_notes.append(f"exhaustive {W}x{H}: identity met {found} times")
    record(f"X. exhaustive: all symmetric stable e on {len(sizes)} tiny grids; those with an integer potential ({certs}) "
           f"go to the verifier: PASS iff e is the identity, else FAIL check 3", n, bad, f"({passes} PASS = one per grid)")


test_sha()
all3 = test_positive()
test_lap()
test_burn()
test_negative(all3)
test_sizes_and_formats()
test_overflow()
test_exhaustive()

print()
tot = sum(r[1] for r in results)
totbad = sum(r[2] for r in results)
for note in fail_notes[:60]:
    print("  !", note)
print(f"TOTAL: {tot} cases in {len(results)} groups, {totbad} failures")
sys.exit(1 if totbad else 0)
