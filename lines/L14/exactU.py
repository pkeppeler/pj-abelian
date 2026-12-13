"""Exact integer potential U (Lap U = e, U = 0 on the sink) of a stored quarter identity, quarter domain.
U = rint(quarter Poisson of e), accepted only if lap_quarter(U) == e exactly (so U is THE potential).
usage: python exactU.py W H in.q.2bit.xz out.int64"""
import os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "L1")); sys.path.insert(0, os.path.join(HERE, "..", ".."))
from qpipe import qdims, quarter_poisson, lap_quarter
from sandpile.core import load

def exact_U_quarter(eq, W, H):
    U = np.rint(quarter_poisson(eq.astype(np.float64), W, H)).astype(np.int64)
    if not np.array_equal(lap_quarter(U, W, H), eq.astype(np.int64)):
        raise ValueError("rounded Poisson solution is not exact")
    return U

if __name__ == "__main__":
    W, H = int(sys.argv[1]), int(sys.argv[2]); Wq, Hq = qdims(W, H)
    t = time.time()
    eq = load(sys.argv[3], Wq, Hq)
    U = exact_U_quarter(eq, W, H)
    U.tofile(sys.argv[4])
    print(f"W={W} H={H}: exact U ok, min {U.min()} max {U.max()}, {time.time()-t:.0f}s")
