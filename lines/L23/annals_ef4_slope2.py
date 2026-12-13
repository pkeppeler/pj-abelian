"""L23 M61: (EF-4) lattice and slope clauses at terminal faces with Annals' FIGURE slopes [cert] (REPORT 11.23).

Slopes of G(q)'s configuration pieces, relative to h0 (T0 = q's tile), as Annals assigns them (annals_96sym header):
  T_i^+-:  Def. 9.3, +-(a_kj + i a_kj)/2                    (= P.S + al - sigma in annals_odo.build);
  R_i^t:   the T piece's slope +- a_0k / a_0j, with a_0k = -i a_k0 (Lemma 5.1(c));   (e.leftdecomp, Lemma 9.6)
  Q/S:     Def. 9.3 of C1 inside T_1^+-.
  a Def. 9.3 subtile of a member: the member's slope + its Def. 9.3 offset (P.S + al - P.S_ref).
At every terminal face (Ford or Diamond centre Q, U Ford with a same-sign split; as annals_ef4.py), checks
  (S-inst) the members' slope differences are the Lemma 7.3 instance offsets under the TWIN rule (v -> a, i^s -> (-i)^s,
           v_0i = i v_i0 -> a_0i = -i a_i0), with Q's real a-vectors:
           T4: slope(Y) - slope(X) = (-i)^s a_i0;  slope(Z) - slope(X) = (-i)^s (a_i0 + a_0i)/2;
           T5: slope(Y) - slope(X) = (-i)^s (a_i0 + a_0i)/2;  slope(Z) - slope(X) = (-i)^s (a_j0 - a_0j)/2;
  LAT      C(P_i) = C(S_i) =: C and r_i e_i in Lambda_C (span of C's v_i0; Z^2 for a unit);
  SLOPE    slope(P_i) - slope(S_i) = A_C (r_i e_i).
--mut: non-vacuity mutant, a_0k = +i a_k0 for the R tiles; must FAIL (log annals_ef4_slope2_mut_600.log).
--mutA: non-vacuity mutant, A_C perturbed in SLOPE; must FAIL in T4 and T5 (log annals_ef4_slope2_mutA_600.log).
Usage: python3 annals_ef4_slope2.py K [--mut | --mutA]"""
import sys, itertools
MUT = '--mut' in sys.argv     # non-vacuity: wrong twin rule a_0k = +i a_k0 (expected FAIL)
MUTA = '--mutA' in sys.argv   # non-vacuity: perturbed A_C (off-diagonal + 1) in SLOPE (expected FAIL, T4 included)
K = int(sys.argv[1]); sys.argv = ['x', '--unit']
from fractions import Fraction as Fr
from collections import Counter
import annals_succ as S, annals_odo as AO
from annals_odo import verts_of, AC, Av, ga, gs, gi, gk

quads = AO.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
def ford(C): return C in quads and any(p[0] == 0 for p in quads[C].P)
def lattice(C):
    if C[0] == 1: return ((1, 0), (0, 1))
    vs, _ = AO.vi0(quads[C]); return (vs[0], vs[1])
def inL(C, v):
    L = lattice(C); det = L[0][0] * L[1][1] - L[0][1] * L[1][0]
    return (v[0] * L[1][1] - v[1] * L[1][0]) % det == 0 and (L[0][0] * v[1] - L[0][1] * v[0]) % det == 0
def F2(v): return (Fr(v[0]), Fr(v[1]))
def add(a, b): return (a[0] + b[0], a[1] + b[1])
def sub(a, b): return (a[0] - b[0], a[1] - b[1])
def mi(v): return (v[1], -v[0])                         # multiply by -i
def rot(s, v, f):
    for _ in range(s): v = f(v)
    return v
def half(v): return (Fr(v[0]) / 2, Fr(v[1]) / 2)

st = Counter(); bad = []
for q in quads.values():
    if not (S.generic(q) or S.mirror(q)): continue
    T, META = S.config(q, quads)
    vs, as_ = AO.vi0(q); sig = q.S
    a0 = {m + 1: (gi(as_[m]) if MUT else mi(as_[m])) for m in range(3)}       # a_0m = -i a_m0, stored slots
    subl = {u["lab"]: u for u in q.subs}
    slope = {}
    for i in (1, 2, 3):
        for sg in "+-":
            u = subl[(i, sg)]
            if not u["deg"]: slope["T%d%s" % (i, sg)] = sub(add(u["P"].S, u["al"]), sig)
    import annals_rho as R
    for (i, j, k) in R.ROT:
        for nm, base, w in (("R%d0" % i, "T%d+" % i, a0[k]), ("R%d1" % i, "T%d+" % i, gk(-1, a0[j])),
                            ("R%d2" % i, "T%d-" % i, gk(-1, a0[k])), ("R%d3" % i, "T%d-" % i, a0[j])):
            if base in slope: slope[nm] = add(slope[base], w)
    Q1 = quads[q.P[0]]
    for n in T:
        if n[0] in "QS":
            C_, P_, t_ = META[n]; sgT = "+" if n[0] == "Q" else "-"
            u = [w for w in Q1.subs if not w["deg"] and w["C"] == C_ and
                 {(a + w["t"][0] + subl[(1, sgT)]["t"][0], b + w["t"][1] + subl[(1, sgT)]["t"][1]) for (a, b) in w["P"].sq} == T[n]][0]
            slope[n] = add(sub(add(u["P"].S, u["al"]), Q1.S), slope["T1" + sgT])
    def piece(n): C, P, t = META[n]; return (C, (P.D[0] + 2 * t[0], P.D[1] + 2 * t[1]))
    for face, src in S.faces(q):
        (x,) = tuple(set.intersection(*[verts_of(T[n]) for n in src]))
        pcs = [piece(n) for n in src]
        kind, ix, D0, s_ = S.instance(pcs, quads); Qq = quads[D0]
        isF = any(p[0] == 0 for p in Qq.P); isD = (not isF) and sum(1 for p in Qq.P if p[0] == 1) >= 2
        if not (isF or isD): continue
        sqs = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
        two = [n for n in src if sum(s in T[n] for s in sqs) == 2][0]
        if not ford(META[two][0]): continue
        # recover the full instance (X, Y, Z) roles with the same search as annals_succ.instance, and check (S-inst)
        vQ, aQ = AO.vi0(Qq); par = {P: (vQ[m], aQ[m]) for m, P in enumerate(Qq.P)}
        found = None
        for perm in itertools.permutations(range(3)):
            Xp, Yp, Zp = (pcs[p] for p in perm)
            if Xp[0] != D0: continue
            dY = gs(Yp[1], Xp[1]); dZ = gs(Zp[1], Xp[1])
            for Pi, (vi_, ai_) in par.items():
                for s in range(4):
                    if Yp[0] == D0 and Zp[0] == Pi and dY == rot(s, gk(2, vi_), gi) and dZ == rot(s, ga(vi_, gi(vi_)), gi):
                        found = found or (perm, s, rot(s, F2(ai_), mi), half(rot(s, add(ai_, mi(ai_)), mi)))
                    for Pj, (vj, aj) in par.items():
                        if Pj != Pi and Yp[0] == Pi and Zp[0] == Pj and dY == rot(s, ga(vi_, gi(vi_)), gi) and dZ == rot(s, gs(vj, gi(vj)), gi):
                            found = found or (perm, s, half(rot(s, add(ai_, mi(ai_)), mi)), half(rot(s, sub(aj, mi(aj)), mi)))
        perm, s, dYa, dZa = found
        nX, nY, nZ = (src[p] for p in perm)
        sinst = sub(slope[nY], slope[nX]) == dYa and sub(slope[nZ], slope[nX]) == dZa
        cls = "Ford Q" if isF else "Diamond Q"
        st["%s %s: (S-inst) twin-rule member slopes %s" % (cls, kind, "PASS" if sinst else "FAIL (!)")] += 1
        def kids(n):
            C, P, t = META[n]
            if C[0] == 1 or not getattr(P, "subs", None): return [(C, T[n], slope[n])]
            return [(u["C"], {(a + u["t"][0] + t[0], b + u["t"][1] + t[1]) for (a, b) in u["P"].sq},
                     add(sub(add(u["P"].S, u["al"]), P.S), slope[n])) for u in P.subs if not u["deg"]]
        P_two = META[two][1]; t_two = META[two][2]
        labd = {}
        for u in P_two.subs:
            if u["deg"]: continue
            labd[frozenset((a + u["t"][0] + t_two[0], b + u["t"][1] + t_two[1]) for (a, b) in u["P"].sq)] = u["lab"]
        kU = kids(two); s_two = [s for s in sqs if s in T[two]]
        own = {s: [k for k in kU if s in k[1]][0] for s in s_two}
        la, lb = labd[frozenset(own[s_two[0]][1])], labd[frozenset(own[s_two[1]][1])]
        if la == lb or la[1] != lb[1]: continue
        for s in s_two:
            C, Sset, sS = own[s]
            sp = [t for t in sqs if t not in T[two] and abs(t[0] - s[0]) + abs(t[1] - s[1]) == 1][0]
            e = (sp[0] - s[0], sp[1] - s[1]); r = int(round(len(Sset) ** 0.5))
            target = {(a + r * e[0], b + r * e[1]) for (a, b) in Sset}
            owner = [n for n in src if sp in T[n]][0]
            hit = [c for c in [(META[owner][0], T[owner], slope[owner])] + kids(owner) if c[1] == target]
            if not hit: st["partner MISSING (!)"] += 1; bad.append((q.C, face)); continue
            Cp, _, sP = hit[0]; re_ = (r * e[0], r * e[1])
            AA = AC(C); AA = (AA[0], AA[1] + 1, AA[2]) if MUTA else AA
            lat = Cp == C and inL(C, re_); slo = sub(sP, sS) == Av(AA, re_)
            st["%s %s: LAT %s, SLOPE %s" % (cls, kind, "PASS" if lat else "FAIL (!)", "PASS" if slo else "FAIL (!)")] += 1
for k, v in sorted(st.items()): print("#", k, v)
fails = sum(v for k, v in st.items() if "(!)" in k)
print("# RESULT", "PASS" if not fails else "FAIL (%d)" % fails); sys.exit(1 if fails else 0)
