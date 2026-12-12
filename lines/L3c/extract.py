"""Exact integer potential U of a verified identity; save the top-left quadrant (int64 .npy) to a scratch dir.
usage: python extract.py W H outdir"""
import sys, os, time, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from sandpile.core import load, exact_U, REPO
W, H, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
t0 = time.time()
e = load(os.path.join(REPO, "data/identities", f"w{W}_h{H}.2bit.xz"), W, H)
U = exact_U(e)
assert (U <= 0).all() and (e <= 3).all()
# symmetry check (identity is symmetric under both reflections)
assert np.array_equal(U, U[::-1]) and np.array_equal(U, U[:, ::-1])
np.save(os.path.join(out, f"Uq_{W}.npy"), np.ascontiguousarray(U[: int(0.8 * W), : W // 2 + 2]))
print(W, H, "done", time.time() - t0, "s")
