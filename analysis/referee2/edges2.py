import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from crossfam import s, swap, Fr
from l10core import TAU
p = swap(s.P(Fr(0))); v0 = -p[3] / p[0]
hc = (TAU**2 + 2*TAU - 1) / (2 * (1 + TAU**2))
print("P_0 left-wall touch v0 =", repr(v0), " closed-form h =", repr(hc), " diff", v0 - hc)
