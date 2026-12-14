#!/usr/bin/env python3
"""
Solver against verifier on small grids (referee RV1, line L34). The solver is a black box:

    python3 solver_agreement.py BUILD_DIR SCRATCH_DIR PATH_TO_qid34_BINARY

For every grid size and several hand-made seeds U0 (derived from this directory's own identity and potential,
never from solver code), run `qid34 W H U0 out.raw out.U`, then run verify on whatever out.U / out.raw it wrote.
Agreement means: solver exit status 0 ("VERIFIED IDENTITY") iff verify says PASS, and in that case out.raw is this
directory's own identity. Any disagreement is printed and makes the exit status 1.
"""
import os, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD, SCR, QID = sys.argv[1], sys.argv[2], os.path.abspath(sys.argv[3])
os.makedirs(SCR, exist_ok=True)
sys.argv = [sys.argv[0], BUILD, os.path.join(SCR, "t"), "--quick"]
exec(open(os.path.join(HERE, "test_verifier.py")).read().split("test_sha()\nall3")[0])   # definitions only

sizes = [(W, H) for W in range(1, 13) for H in range(1, 13)] + LARGER
rs = np.random.default_rng(34)
table = {}
disagree = []
for W, H in sizes:
    e, V = identity(W, H)
    vq, eq = quarter(V), quarter(e)
    Hq, Wq = vq.shape
    ring = np.zeros_like(vq); ring[0, :] = 1; ring[:, 0] = 1
    seeds = {
        "U0 = V (exact)": vq,
        "U0 = V - 1": vq - 1,
        "U0 = V - 7": vq - 7,
        "U0 = V - random 0..3": vq - rs.integers(0, 4, vq.shape),
        "U0 = V - random 0..40": vq - rs.integers(0, 41, vq.shape),
        "U0 = 0": vq * 0,
        "U0 = V + 1 (overshoot)": vq + 1,
        "U0 = V + 1 on the boundary ring": vq + ring,
        "U0 = V + 1 at the centre cell": vq + (np.arange(vq.size).reshape(vq.shape) == vq.size - 1),
        "U0 = V + random 0..1": vq + rs.integers(0, 2, vq.shape),
    }
    for name, U0 in seeds.items():
        d = SCR
        for f in ("out.raw", "out.U"):
            if os.path.exists(os.path.join(d, f)):
                os.remove(os.path.join(d, f))
        U0.astype("<i8").tofile(os.path.join(d, "U0"))
        r = subprocess.run([QID, str(W), str(H), "U0", "out.raw", "out.U"], cwd=d, capture_output=True)
        solver_ok = r.returncode == 0
        have = all(os.path.exists(os.path.join(d, f)) for f in ("out.raw", "out.U"))
        if have:
            rc, out = run([W, H, os.path.join(d, "out.U"), os.path.join(d, "out.raw")])
            ver = "PASS" if rc == 0 else "FAIL check=" + str(parse(out)[1])
            same = np.array_equal(np.fromfile(os.path.join(d, "out.raw"), np.uint8), eq.astype(np.uint8).ravel())
        else:
            ver, same = "no output files", False
        key = (name, "solver VERIFIED" if solver_ok else f"solver rejects (exit {r.returncode})", ver,
               "out.raw = own identity" if same else "out.raw differs from own identity")
        table[key] = table.get(key, 0) + 1
        if solver_ok != (ver == "PASS") or (solver_ok and not same):
            disagree.append((W, H, name, r.returncode, ver, (r.stdout + r.stderr).decode().strip()[:300]))
for key in sorted(table):
    print(f"{table[key]:5d}  " + " | ".join(key))
print(f"{len(sizes)} sizes x {len(seeds)} seeds = {sum(table.values())} solver runs; disagreements: {len(disagree)}")
for d in disagree:
    print("  DISAGREE", d)
sys.exit(1 if disagree else 0)
