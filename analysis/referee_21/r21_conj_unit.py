"""R21 copy of analysis/referee_17/r17_conj.py (R16), ONE change: kind() admits circles with exactly one unit parent.
R17 (task 2): conjugation kappa(x, y) = (x, -y) versus L23's mirror relabelling (annals_succ.mren).

For every circle q (c0 <= K, two parents > 1) whose parents are in Annals order (c(P0) > c(P1) > c(P2)) or in mirror
order (c(P0) > c(P2) > c(P1)), let r be the circle (c0, conj w0) (mod 2 c0 Z[i], i.e. the band-packing period). Checks:
  KIND   r exists in the enumerated period, and q mirror <=> r Annals order;
  SLOT   r's parent slots are the conjugates of q's with slots 2 <-> 3;
  VEC    r.v = eps * i * conj(q.v) with indices reversed: v'21 = eps i conj(v13), v'32 = eps i conj(v32),
         v'13 = eps i conj(v21), for one sign eps = +-1 per circle;
  TILE   kappa(T_q) is a translate of T_r;
  ALL    SLOT (2 3) and VEC for EVERY proper quadruple of the period (the base of r17_conj_sym (S1)); the two
         self-conjugate c0 = 4 roots have the transposition (1 3) instead and are only recorded.
  LABEL  under that translate of kappa, every one of the 30 labelled tiles of q (T_i^+-, R_i^t, Q_i^+-, S_i^+-; as
         built by annals_succ.config) is mapped onto exactly one labelled tile of r; the resulting label map
         (q-label -> r-label) is recorded, and compared with L23's relabelling mren (Annals label -> mirror label),
         modulo the central reflection sigma of T0 (T_i^+- <-> T_i^-+, R_i^t <-> R_i^{t+2}, Q_i^+- <-> S_i^-+).
Usage: python3 r17_conj.py K L23_DIR"""
import sys
sys.path.insert(0, sys.argv[2])
from collections import Counter
import annals_odo as AO
import annals_succ as SU
if "--mutant" in sys.argv: SU.MIRROR_T = (0, 1, 2, 3)   # wrong R index map: must give NEITHER

def kap(S): return {(x, -y - 1) for (x, y) in S}
def cj(a): return (a[0], -a[1])
def mul_i(a): return (-a[1], a[0])
def neg(a): return (-a[0], -a[1])

K = int(sys.argv[1]); quads = AO.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
def kind(q):
    if any(p[0] == 0 for p in q.P) or sum(p[0] == 1 for p in q.P) > 1: return None   # R21: one unit parent allowed
    c = [p[0] for p in q.P]
    if c[0] > c[1] > c[2]: return "annals"
    if c[0] > c[2] > c[1]: return "mirror"
    return None
byc = {}
for q in quads.values(): byc.setdefault(q.C[0], []).append(q)
def eqC(A, B):
    if A[0] != B[0]: return False
    if A[0] == 0: return A[1] == B[1]
    return (A[1][0] - B[1][0]) % (2 * A[0]) == 0 and (A[1][1] - B[1][1]) % (2 * A[0]) == 0
def conjC(C): return (C[0], cj(C[1]))
from fractions import Fraction as Fr
def rel(P, C0):   # parent P relative to child C0: (curvature, centre offset) or the line itself
    if P[0] == 0: return (0, P[1])
    return (P[0], (Fr(P[1][0], P[0]) - Fr(C0[1][0], C0[0]), Fr(P[1][1], P[0]) - Fr(C0[1][1], C0[0])))
def slotmap(q, r):  # for each parent of q, the r-slots holding its conjugate (relative to the child)
    out = []
    for P in q.P:
        a = rel(P, q.C); a = (a[0], cj(a[1])) if a[0] else a
        out.append([m for m, Pr in enumerate(r.P) if rel(Pr, r.C) == a])
    return out
def sig(n):   # central reflection of T0's labelled layout
    k, i, rest = n[0], n[1], n[2:]
    if k == "T": return "T" + i + {"+": "-", "-": "+"}[rest]
    if k == "R": return "R" + i + str((int(rest) + 2) % 4)
    return {"Q": "S", "S": "Q"}[k] + i + {"+": "-", "-": "+"}[rest]
st = Counter(); fails = []
for q in sorted(quads.values(), key=lambda q: q.C):
    k = kind(q)
    if k is None: continue
    rs = [r for r in byc[q.C[0]] if eqC(r.C, conjC(q.C))]
    if len(rs) != 1 or kind(rs[0]) != {"annals": "mirror", "mirror": "annals"}[k]:
        fails.append(("KIND", q.C, [r.C for r in rs])); continue
    r = rs[0]; st[(k, "KIND ok")] += 1
    slot = slotmap(q, r)
    if slot != [[0], [2], [1]]: fails.append(("SLOT", q.C, slot)); continue
    v21, v32, v13 = q.v; w21, w32, w13 = r.v
    eps = None
    for e in (1, -1):
        f = lambda a: mul_i(cj(a)) if e == 1 else neg(mul_i(cj(a)))
        if (w21, w32, w13) == (f(v13), f(v32), f(v21)): eps = e
    if eps is None: fails.append(("VEC", q.C, q.v, r.v)); continue
    st[(k, "VEC ok, eps", eps)] += 1
    Tq, _ = SU.config(q, quads); Tr, _ = SU.config(r, quads)
    A = kap(Tq["T1+"] | Tq["T1-"] | Tq["T2+"] | Tq["T2-"] | Tq["T3+"] | Tq["T3-"])
    B = Tr["T1+"] | Tr["T1-"] | Tr["T2+"] | Tr["T2-"] | Tr["T3+"] | Tr["T3-"]
    tau = (min(x for x, y in B) - min(x for x, y in A), min(y for x, y in B) - min(y for x, y in A))
    def mv(S): return frozenset((x + tau[0], y + tau[1]) for (x, y) in kap(S))
    if mv(set().union(*[Tq[n] for n in Tq if n[0] == "T"])) != frozenset(B):
        fails.append(("TILE", q.C)); continue
    st[(k, "TILE ok")] += 1
    rinv = {}
    for n, S in Tr.items(): rinv.setdefault(frozenset(S), []).append(n)
    # names sharing one square set (only Q4- = S4+, Claim 7.6) are matched as a class
    qinv = {}
    for n, S in Tq.items(): qinv.setdefault(frozenset(S), []).append(n)
    lm = {}; bad = False
    for S, ns in qinv.items():
        hit = rinv.get(mv(S), [])
        if len(hit) != len(ns): bad = True; break
        if len(ns) == 1: lm[ns[0]] = hit[0]
        else:
            for n in ns: lm[n] = "=".join(sorted(hit))
    if bad or len(qinv) != len(rinv): fails.append(("LABEL unmatched", q.C)); continue
    st[(k, "LABEL 1-1 on all %d labelled tiles" % len(lm))] += 1
    # compare with mren: Annals-label a -> mirror-label mren(a). For q mirror: lm maps mirror -> Annals, expect
    # lm(mren(a)) == a or sig(a) for all a in the Annals-order circle r's labels used by mren (T, R, Q2/Q3, S2/S3).
    if k == "mirror":
        dom = [a for a in Tr if not (a[0] in "QS" and a[1] == "4")]
        same = all(lm.get(SU.mren(a)) == a for a in dom); sgm = all(lm.get(SU.mren(a)) == sig(a) for a in dom)
        tag = "= mren^-1" if same else "= sigma o mren^-1" if sgm else "NEITHER"
        st[(k, "label map vs L23 mren", tag, "eps", eps)] += 1
        if tag == "NEITHER": fails.append(("MREN", q.C, {a: lm.get(SU.mren(a)) for a in dom}))
        # Q4/S4 (not used by mren): record where they go
        st[(k, "Q4/S4 map", str(sorted((n, lm[n]) for n in lm if n[0] in "QS" and n[1] == "4" and "=" not in lm[n])), "eps", eps)] += 1
# ALL: VEC + SLOT for every proper quadruple of the period (any parent curvatures), the base of r17_conj_sym's (S1)
for q in quads.values():
    rs = [r for r in byc[q.C[0]] if eqC(r.C, conjC(q.C))]
    if len(rs) != 1: fails.append(("ALL conj missing", q.C)); continue
    r = rs[0]
    sm = slotmap(q, r)
    if sm != [[0], [2], [1]]:
        # the two c0 = 4 roots are self-conjugate with a unit circle in slot 0; conjugation transposes the two
        # non-line parents there. They are the induction's roots only: their children are checked in the (2 3) form.
        if q.C[0] == 4 and r.C == q.C and sorted(len(x) for x in sm) == [1, 1, 1]:
            st[("ALL root c0 = 4 (self-conjugate), slot map", q.C, str(sm))] += 1; continue
        fails.append(("ALL SLOT", q.C, sm)); continue
    v21, v32, v13 = q.v; e_ok = []
    for e in (1, -1):
        f = lambda a: mul_i(cj(a)) if e == 1 else neg(mul_i(cj(a)))
        if r.v == (f(v13), f(v32), f(v21)): e_ok.append(e)
    if len(e_ok) != 1: fails.append(("ALL VEC", q.C)); continue
    st[("ALL quadruples", "SLOT + VEC ok")] += 1
    if q.C[0] == 9: st[("ALL children of the roots (c0 = 9)", "eps", e_ok[0])] += 1
for key in sorted(st, key=str): print(key, st[key])
print("failures:", len(fails), fails[:5])
print("# RESULT", "PASS" if not fails else "FAIL"); sys.exit(1 if fails else 0)
