r"""L24 (LAP 13.8): what pins a wall record's constant in L29's domain-restricted system.
Lower record v's constant by 1 with domain D_v = its owned cells, i.e. G' = U* - 1 on A = D_v and U* elsewhere. Then
Lap G'(p) = e(p) + out_A(p) for p in A, where e = Lap U* and out_A(p) = the number of neighbours outside A, the sink
included; Lap G' only decreases off A. So G' is inadmissible exactly at the cells p in A with e(p) + out_A(p) >= 4.
By L29 Lemma 7 such cells must exist. This script lists them by type: wall-adjacent (X = 1, has a sink neighbour)
or not, and whether removing the wall's contribution (pretending the sink neighbour were in A) would leave a failure.
If every record has failures off the wall column, the wall is not what pins k_v.
Usage: python3 wallpin.py w4800_patches.json w4800_patch_owner.npz U4800.npy"""
import sys, json
import numpy as np
from collections import Counter
from fractions import Fraction as F
P = json.load(open(sys.argv[1]))['pieces']; own = np.load(sys.argv[2])['owner']; U = np.load(sys.argv[3])
Hq, Wq = U.shape
# e = Lap U* on the quarter, with reflection across the symmetry axes (last row/col) and sink 0 outside the walls
Up = np.zeros((Hq + 2, Wq + 2), np.int64); Up[1:-1, 1:-1] = U
Up[-1, 1:-1] = U[-1, :]; Up[1:-1, -1] = U[:, -1]          # reflection: neighbour across the axis equals itself
e = Up[:-2, 1:-1] + Up[2:, 1:-1] + Up[1:-1, :-2] + Up[1:-1, 2:] - 4 * U
st = Counter()
for i, r in enumerate(P):
    if F(r['A'][0]) != 2 or not (own[:, 0] == i).any(): continue
    A = own == i
    Ap = np.zeros((Hq + 2, Wq + 2), bool); Ap[1:-1, 1:-1] = A
    Ap[-1, 1:-1] = A[-1, :]; Ap[1:-1, -1] = A[:, -1]
    inA = Ap[:-2, 1:-1].astype(int) + Ap[2:, 1:-1] + Ap[1:-1, :-2] + Ap[1:-1, 2:]
    out = 4 - inA
    fail = A & (e + out >= 4)
    wallcol = np.zeros_like(A); wallcol[:, 0] = True
    fw = int((fail & wallcol).sum()); fo = int((fail & ~wallcol).sum())
    # pretend the sink counted as lowered: wall-adjacent cells lose 1 from out
    fail2 = A & (e + out - wallcol.astype(int) >= 4)
    st[("failures on wall column: %s" % ("yes" if fw else "no"), "failures off the wall column: %s" % ("yes" if fo else "no"),
        "still inadmissible without the wall: %s" % bool(fail2.any()))] += 1
for k, v in sorted(st.items()): print(v, k)
