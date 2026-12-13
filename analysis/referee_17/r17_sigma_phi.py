"""R17 (task 2): L23's relabelling phi (annals_succ.mren) is unique only up to T0's central symmetry sigma.
On every mirror circle (c0 <= K) the 12 face orbits get a single common vertex under phi AND under sigma o phi
(sigma: T_i^+- <-> T_i^-+, R_i^t <-> R_i^{t+2}, Q_i^+- <-> S_i^-+); a T-sign swap alone (no Q <-> S) fails.
Usage: python3 r17_sigma_phi.py K L23_DIR"""
import sys
sys.path.insert(0, sys.argv[2])
from collections import Counter
import annals_odo as AO, annals_succ as SU, annals_rho as R
from annals_odo import verts_of
quads = AO.enumerate_quads(int(sys.argv[1])); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
def sig(n):
    k, i, rest = n[0], n[1], n[2:]
    if k == "T": return "T" + i + {"+": "-", "-": "+"}[rest]
    if k == "R": return "R" + i + str((int(rest) + 2) % 4)
    return {"Q": "S", "S": "Q"}[k] + i + {"+": "-", "-": "+"}[rest]
def tsw(m): return m[:2] + {"+": "-", "-": "+"}[m[2]] if m[0] == "T" else m
st = Counter()
for q in quads.values():
    if not SU.mirror(q): continue
    T, _ = SU.config(q, quads)
    for tag, L in (("phi", SU.mren), ("sigma o phi", lambda n: sig(SU.mren(n))), ("T-sign swap only (mutant)", lambda n: tsw(SU.mren(n)))):
        ok = all(len(set.intersection(*[verts_of(T[L(n)]) for n in src])) == 1 for f, src in R.FACES)
        st[(tag, "12 single-vertex faces" if ok else "fails")] += 1
for k in sorted(st): print(k, st[k])
ok = st[("phi", "12 single-vertex faces")] == st[("sigma o phi", "12 single-vertex faces")] > 0 and st[("T-sign swap only (mutant)", "fails")] > 0
print("# RESULT", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
