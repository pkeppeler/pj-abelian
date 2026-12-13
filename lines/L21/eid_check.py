"""eid_check.py: JC.md sec. 2.9. For every tile circle C (c > 1) to K and all index pairs (k, j): does a_0k(C) = A_{C_j} v_0k(C) hold? ((E_L27) is the case k = j.) Usage: python3 eid_check.py K > eid_check_K.log"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r2_dom as RD
from fractions import Fraction as Fr
from collections import Counter
R8 = RD.R8
K = int(sys.argv[1])
quads, tiles, get = R8.build(K)
def Amat(C):
    c, w = C
    return ((Fr(1 + w[0], 2 * c), Fr(w[1], 2 * c)), (Fr(w[1], 2 * c), Fr(1 - w[0], 2 * c)))
def Av(A, v): return (A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1])
def gm(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
st = Counter()
for C, T in tiles.items():
    if C[0] <= 1: continue
    A0 = Amat(C)
    lat = R8.lattice_of(T); qs = T.quad[1:4]
    for k, v in enumerate(lat):
        a = Av(A0, v)                       # a_k0 = A_C v_k0 (Lemma 10.1)
        v0 = gm((0, 1), v); a0 = (a[1], -a[0])   # v_0k = i v, a_0k = -i a
        for j, Cj in enumerate(qs):
            if Cj[0] == 0: continue
            st[(k == j, "a_0k(C) == A_{C_j} v_0k(C)", Av(Amat(Cj), v0) == a0)] += 1
for k_, v_ in sorted(st.items(), key=str): print(k_, v_)
