"""L23 M59: why the (EF-4) slope clause cannot be read off the G(q) configuration (REPORT 11.22). Recorded fact [cert].

G(q)'s configuration (annals_succ.config, Claim 7.7's figure) contains the R tiles R_i^t = T_i^+- + (+-v_0k or +-v_0j),
right-lattice translates (v_0k = i v_k0 in L = i Lambda). A slope can be assigned to a piece of the configuration from
q's hierarchy (T0 and its Lambda-neighbours T0 + lambda, slope shift A_q lambda) only if the piece is a piece of that
hierarchy. For an R tile of circle C_i the only candidates at level 1 are T_i^+- + lambda, lambda in Lambda_q (no
deeper piece has circle C_i). This script counts, over all generic/mirror q <= K (--unit), how many R tiles are such
Lambda-translates. Expected (and found): almost none, so the slope clause of (EF-4) must be carried along the (P)
trace on ACTUAL pieces (L21's f1_ef4 does this [cert]); the (R2) matcher (11.7, 11.18) is slope-blind.
Also checked: every R tile is T_i^+- + w with w = +-v_0j or +-v_0k as in Annals' figure (construction), and w is in
L = i Lambda.
Usage: python3 annals_ef4_slope.py K"""
import sys
K = int(sys.argv[1]); sys.argv = ['x', '--unit']
from collections import Counter
import annals_succ as S, annals_odo as AO

quads = AO.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())

def inspan(L, v):
    det = L[0][0] * L[1][1] - L[0][1] * L[1][0]
    return (v[0] * L[1][1] - v[1] * L[1][0]) % det == 0 and (L[0][0] * v[1] - L[0][1] * v[0]) % det == 0

st = Counter()
for q in quads.values():
    if not (S.generic(q) or S.mirror(q)): continue
    T, META = S.config(q, quads)
    vs, _ = AO.vi0(q); Lam = (vs[0], vs[1]); Lr = ((-vs[0][1], vs[0][0]), (-vs[1][1], vs[1][0]))
    for n in T:
        if n[0] != "R": continue
        C_ = META[n][0]
        lam_hit = l_hit = False
        for m in T:
            if m[0] != "T" or META[m][0] != C_: continue
            w = (min(T[n])[0] - min(T[m])[0], min(T[n])[1] - min(T[m])[1])
            if {(a + w[0], b + w[1]) for (a, b) in T[m]} != T[n]: continue
            lam_hit |= inspan(Lam, w); l_hit |= inspan(Lr, w)
        st["R tile is a Lambda_q-translate of a same-circle T piece: %s" % lam_hit] += 1
        st["R tile is an L = i Lambda_q translate of a same-circle T piece: %s" % l_hit] += 1
for k, v in sorted(st.items()): print("#", k, v)
ok = st["R tile is an L = i Lambda_q translate of a same-circle T piece: False"] == 0
print("# RESULT", "PASS (recorded fact)" if ok else "FAIL"); sys.exit(0 if ok else 1)
