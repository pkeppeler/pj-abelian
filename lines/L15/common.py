"""Shared helpers for line L15: load a verified quarter identity and its exact integer potential.

Conventions (as lines/L1): quarter = rows 0..Hq-1, cols 0..Wq-1 of the W x H grid (top-left), sink at
row/col -1 and W/H. Lap U = e with Lap U(x) = sum_nbrs U - 4 U(x), U = 0 on the sink. U <= 0.
1-based coords X = x + 1, Y = y + 1; L = W + 1.
"""
import os, sys, re
import numpy as np
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "lines/L1"))
from sandpile.core import load  # noqa: E402
from qpipe import qdims, quarter_poisson, lap_quarter  # noqa: E402

DATA = os.path.join(ROOT, "lines/L1/data")
SCR = os.environ.get("L15_SCRATCH", "/tmp/claude-0/s/217012387842/scratchpad")


def widths():
    out = []
    for f in sorted(os.listdir(DATA)):
        m = re.match(r"w(\d+)_h(\d+)\.q\.2bit\.xz", f)
        if m:
            out.append((int(m.group(1)), int(m.group(2))))
    return sorted(out)


def load_q(W, H=None, cache=True):
    """(eq, Uq) for the verified quarter identity; Uq exact (checked: lap_quarter(Uq) == eq)."""
    if H is None:
        H = dict(widths())[W]
    Wq, Hq = qdims(W, H)
    cp = os.path.join(SCR, f"U_{W}_{H}.npy")
    eq = load(os.path.join(DATA, f"w{W}_h{H}.q.2bit.xz"), Wq, Hq)
    if cache and os.path.exists(cp):
        return eq, np.load(cp, mmap_mode="r"), H
    U = np.rint(quarter_poisson(eq.astype(np.float64), W, H)).astype(np.int64)
    if not np.array_equal(lap_quarter(U, W, H), eq.astype(np.int64)):
        raise ValueError("rounded Poisson solution is not exact")
    if cache:
        np.save(cp, U)
    return eq, U, H
