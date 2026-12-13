"""L21 mirror_sym.py (JC.md sec. 2.38): R14 ruling (docs/referee_16.md sec. 9) items 1-5, the mirror relabelling sigma
(slots 2<->3, R index t -> (1,0,3,2), no +- swap) proved as identities in a MIRROR-normalisation engine.
Built on copies of L23's engines (lines/L23/annals_96sym.py, annals_75sym.py, annals_76sym.py; imported read-only for
Gaussian-linear-form helpers, the figure parser and annals_odo; nothing in lines/L23 is modified).

Item 1 (engine). Stored-slot data (annals_odo forest): q = (C0; C1, C2, C3) with v21 = v(C2,C1), v32 = v(C3,C2),
v13 = v(C1,C3), v21 + v32 + v13 = 0 (Lemma 5.1(a)), and the same for a. MIRROR normalisation (L23's "transposed order"
c(P0) > c(P2) > c(P1)): C1 youngest, par(C1) = {C2, C3, C4}, and C2 in par(C3) (Annals: C3 in par(C2)). Flips
(Lemma 5.1(c)): v(child, parent) = i v(parent, child), a(child, parent) = -i a(parent, child), applied with THIS
parenthood: v(1,2) = i v21, v(3,1) = -i v13 (as in Annals), and v(2,3) = -i v32 (Annals: v(2,3) = i v32).
Children (Lemma 5.1(b)) and v(4,1) = -(v(2,1) + v(3,1)) are slot formulas, identical in both normalisations.
Placements T_i^+-, R_i^t (Def. 7.1 / e.leftdecomp) and Q/S (inverse forest step u21 = v21 + i v32, u32 = v32,
u13 = v13 - i v32, Def. 7.1 for Q1) are the stored-slot formulas of annals_odo / annals_96sym / annals_76sym, which do
not depend on the normalisation; VAL below confirms them numerically on the mirror circles.
Smaller quadruples: Q1 = (C1; C4, C2, C3) as in Annals; the middle one is Q2' = (C3; C2, C5, C6) (Annals:
Q2 = (C2; C3, C5, C6)).
Item 2 (P1 under sigma): each sigma-image of the 18 R-triangles of Fig. f.righttile is an exact T3/T4/T5 instance for
Q1 or Q2', as an identity of linear forms in (v21, v32) (Gaussian-rational coefficients; POLY discipline as in L23).
Item 3 (P2 under sigma): S_4^+ = Q_4^- as an identity; the sigma-images of the 6 C2/C3 triples of annals_76sym are exact
T4 instances for Q2'; VAL: every T/R/Q/S offset equals the real Def. 9.3 placement on every mirror circle to K.
Mutation tests: the Annals flip v(2,3) = +i v32 in place of the mirror one (expect failures), and the Annals labels
without sigma (expect failures).
Usage: python3 mirror_sym.py K"""
import sys, os, itertools
from collections import Counter
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_h, "..", "L23"))
import annals_96sym as S96            # helpers gq, gadd, gmul, vadd, vscale, vneg, I, ONE, HALF (pure functions)
import annals_tiles73 as A7
import annals_odo as AO
gq, vadd, vscale, vneg, I, ONE, HALF = S96.gq, S96.vadd, S96.vscale, S96.vneg, S96.I, S96.ONE, S96.HALF
MI = gq(0, -1)
def sub(x, y): return vadd(x, vneg(y))
def rot(s, x):
    for _ in range(s): x = vscale(I, x)
    return x

def engine(mirror=True):
    v = {}; a = {}
    v[(2, 1)] = (ONE, gq(0)); v[(3, 2)] = (gq(0), ONE); v[(1, 3)] = vneg(vadd(v[(2, 1)], v[(3, 2)]))
    a[(2, 1)] = (ONE, gq(0)); a[(3, 2)] = (gq(0), ONE); a[(1, 3)] = vneg(vadd(a[(2, 1)], a[(3, 2)]))
    par = {1: [2, 3, 4], 2: [], 3: [2]} if mirror else {1: [2, 3, 4], 2: [3], 3: []}
    for (x, y) in ((2, 1), (3, 2), (1, 3)):
        if x in par[y]:   v[(y, x)] = vscale(I, v[(x, y)]);  a[(y, x)] = vscale(MI, a[(x, y)])
        elif y in par[x]: v[(y, x)] = vscale(MI, v[(x, y)]); a[(y, x)] = vscale(I, a[(x, y)])
        else: raise RuntimeError("no parenthood %s" % ((x, y),))
    for (i, j, k) in ((1, 2, 3), (2, 3, 1), (3, 1, 2)):
        v[(i, 0)] = vadd(v[(i, k)], vneg(vscale(I, v[(j, i)]))); a[(i, 0)] = vadd(a[(i, k)], vscale(I, a[(j, i)]))
        v[(0, i)] = vscale(I, v[(i, 0)]); a[(0, i)] = vscale(MI, a[(i, 0)])
    v[(4, 1)] = vneg(vadd(v[(2, 1)], v[(3, 1)])); a[(4, 1)] = vneg(vadd(a[(2, 1)], a[(3, 1)]))
    v[(1, 4)] = vscale(I, v[(4, 1)]); a[(1, 4)] = vscale(MI, a[(4, 1)])
    # placements (stored-slot formulas, as annals_96sym / annals_76sym)
    pl = {}
    for (i, j, k) in ((1, 2, 3), (2, 3, 1), (3, 1, 2)):
        cv = vscale(HALF, vadd(v[(k, j)], vneg(vscale(I, v[(k, j)]))))
        pl["T%d+" % i] = (i, cv); pl["T%d-" % i] = (i, vneg(cv))
        Tp, Tm = pl["T%d+" % i][1], pl["T%d-" % i][1]
        pl["R%d0" % i] = (i, vadd(Tp, v[(0, k)])); pl["R%d1" % i] = (i, vadd(Tp, vneg(v[(0, j)])))
        pl["R%d2" % i] = (i, vadd(Tm, vneg(v[(0, k)]))); pl["R%d3" % i] = (i, vadd(Tm, v[(0, j)]))
    u = {"21": vadd(v[(2, 1)], vscale(I, v[(3, 2)])), "32": v[(3, 2)], "13": sub(v[(1, 3)], vscale(I, v[(3, 2)]))}
    def d71(w): return vscale(HALF, sub(w, vscale(I, w)))
    OFF = {4: d71(u["32"]), 2: d71(u["13"]), 3: d71(u["21"])}
    for i in (2, 3, 4):
        pl["Q%d+" % i] = (i, vadd(pl["T1+"][1], OFF[i])); pl["Q%d-" % i] = (i, sub(pl["T1+"][1], OFF[i]))
        pl["S%d+" % i] = (i, vadd(pl["T1-"][1], OFF[i])); pl["S%d-" % i] = (i, sub(pl["T1-"][1], OFF[i]))
    return v, a, par, pl

MIRROR_SLOT = {1: 1, 2: 3, 3: 2}; MIRROR_T = (1, 0, 3, 2)
def sigma(n):
    k, i, rest = n[0], int(n[1]), n[2:]
    return k + str(MIRROR_SLOT[i]) + (rest if k in "TQS" else str(MIRROR_T[int(rest)]))

def match(tri, v, pl, quads):
    out = []
    for (X, Y, Z) in itertools.permutations(tri):
        (cX, oX), (cY, oY), (cZ, oZ) = pl[X], pl[Y], pl[Z]
        dY, dZ = sub(oY, oX), sub(oZ, oX)
        for qn, (D0, Ps) in quads.items():
            for s in range(4):
                for Di in Ps:
                    vi0, v0i = v[(Di, D0)], v[(D0, Di)]
                    if cX == cY == cZ == D0:
                        for Dj in Ps:
                            if Dj != Di and dY == rot(s, vi0) and dZ == rot(s, vneg(v[(Dj, D0)])): out.append(("T3", qn, X, Y, Z, s))
                    if cX == cY == D0 and cZ == Di and dY == rot(s, vi0) and dZ == rot(s, vscale(HALF, vadd(vi0, v0i))):
                        out.append(("T4", qn, X, Y, Z, s))
                    if cX == D0 and cY == Di:
                        for Dj in Ps:
                            if Dj == Di or cZ != Dj: continue
                            if dY == rot(s, vscale(HALF, vadd(vi0, v0i))) and dZ == rot(s, vscale(HALF, sub(v[(Dj, D0)], v[(D0, Dj)]))):
                                out.append(("T5", qn, X, Y, Z, s))
    return out

R_TRIANGLES = None
def annals_r_triangles():
    names, E, _ = A7.fig_from_txt(A7.FIG_TXT)
    adj = {frozenset(e) for e in E}
    tris = [t for t in itertools.combinations(sorted(names), 3) if all(frozenset(p) in adj for p in itertools.combinations(t, 2))]
    return [t for t in tris if any(x.startswith("R") for x in t)], tris
P2_TRIPLES = [("Q2+", "S3-", "T2+"), ("Q2+", "T2+", "T3-"), ("Q2-", "Q3+", "T2-"), ("Q3+", "S2-", "T2-"), ("S2+", "S3-", "T2+"), ("S2-", "T2-", "T3+")]

def run_checks(mirror_flips, use_sigma, label):
    v, a, par, pl = engine(mirror_flips)
    quadsQ = {"Q1": (1, [2, 3, 4]), "Q2'": (3, [2])} if mirror_flips else {"Q1": (1, [2, 3, 4]), "Q2": (2, [3])}
    scope, alltris = annals_r_triangles()
    f = sigma if use_sigma else (lambda n: n)
    p1 = [(t, match(tuple(f(n) for n in t), v, pl, quadsQ)) for t in scope]
    p1ok = sum(1 for t, m in p1 if m)
    # P2: the 6 C2/C3 triples as T4 for the middle quadruple only
    mid = {"Q2'": quadsQ["Q2'"]} if mirror_flips else {"Q2": quadsQ["Q2"]}
    p2 = [(t, [m for m in match(tuple(f(n) for n in t), v, pl, mid) if m[0] == "T4"]) for t in P2_TRIPLES]
    p2ok = sum(1 for t, m in p2 if m)
    q4s4 = pl["S4+"][1] == pl["Q4-"][1]
    return v, pl, p1, p1ok, p2, p2ok, q4s4, len(scope), alltris

def main():
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    bad = []
    print("== Item 1: mirror engine (C2 in par(C3), C3 in par(C1), par(C1) = {C2, C3, C4}) ==")
    v, pl, p1, p1ok, p2, p2ok, q4s4, nsc, alltris = run_checks(True, True, "mirror+sigma")
    print("== Item 2: P1 under sigma: %d R-triangles, %d exact T3/T4/T5 instances for Q1 / Q2' (identities in v21, v32)" % (nsc, p1ok))
    for t, m in p1:
        print("   ", t, "-> sigma", tuple(sigma(n) for n in t), "->", m[0] if m else "NO MATCH")
        if not m: bad.append(("P1", t))
    print("== Item 3: P2 under sigma: S4+ = Q4- identity: %s; C2/C3 triples as T4 for Q2': %d/6" % (q4s4, p2ok))
    for t, m in p2:
        print("   ", t, "-> sigma", tuple(sigma(n) for n in t), "->", m[0] if m else "NO MATCH")
        if not m: bad.append(("P2", t))
    if not q4s4: bad.append("Q4S4")
    # mutations
    _, _, _, m1, _, m2, _, _, _ = run_checks(False, True, "annals flips + sigma")
    _, _, _, m3, _, m4, _, _, _ = run_checks(True, False, "mirror flips, no sigma")
    print("== Mutations: Annals flip v(2,3) = +i v32 with sigma: P1 %d/%d, P2 %d/6;  mirror flips without sigma: P1 %d/%d, P2 %d/6" % (m1, nsc, m2, m3, nsc, m4))
    # VAL on real mirror circles
    quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
    def ev(lin, q):
        v21, v32, _ = q.v
        z = complex(float(lin[0][0]), float(lin[0][1])) * complex(*v21) + complex(float(lin[1][0]), float(lin[1][1])) * complex(*v32)
        return (round(2 * z.real), round(2 * z.imag))
    nval = 0; nmir = 0; vbad = []; vcat = Counter()
    pl_ann = engine(False)[3]
    for q in quads.values():
        cs = [p[0] for p in q.P]
        if any(c == 0 for c in cs) or cs.count(1) > 1: continue
        if cs[0] > cs[2] > cs[1]: cat, plq = ("mirror order" + (", unit parent (slot 1)" if 1 in cs else ", no unit")), pl
        elif cs[0] > cs[1] > cs[2]: cat, plq = ("Annals order" + (", unit parent (slot 2)" if 1 in cs else ", no unit")), pl_ann
        else: continue
        nmir += 1; vcat[cat] += 1
        sub1 = {u_["lab"]: u_ for u_ in q.subs}
        real = {}
        for i in (1, 2, 3):
            for sg in "+-":
                u_ = sub1[(i, sg)]; real["T%d%s" % (i, sg)] = (u_["P"].D[0] + 2 * u_["t"][0] - q.D[0], u_["P"].D[1] + 2 * u_["t"][1] - q.D[1])
        vs, _ = AO.vi0(q); v0 = {m + 1: AO.gi(vs[m]) for m in range(3)}
        for (i, j, k) in ((1, 2, 3), (2, 3, 1), (3, 1, 2)):
            for nm, base, w in (("R%d0" % i, "T%d+" % i, v0[k]), ("R%d1" % i, "T%d+" % i, AO.gk(-1, v0[j])),
                                ("R%d2" % i, "T%d-" % i, AO.gk(-1, v0[k])), ("R%d3" % i, "T%d-" % i, v0[j])):
                real[nm] = (real[base][0] + 2 * w[0], real[base][1] + 2 * w[1])
        Q1 = quads[q.P[0]]; C4 = [P for P in Q1.P if P not in q.P][0]
        cyc = [Q1.P[(Q1.P.index(C4) + r) % 3] for r in range(3)]
        if cyc != [C4, q.P[1], q.P[2]]: vbad.append(("Q1 not cyclic", q.C)); continue
        idx = {C4: 4, q.P[1]: 2, q.P[2]: 3}
        for sgT, pre in (("+", "Q"), ("-", "S")):
            t1 = sub1[(1, sgT)]
            for u_ in Q1.subs:
                if u_["deg"]: continue
                nm = "%s%d%s" % (pre, idx[u_["C"]], u_["lab"][1])
                real[nm] = (u_["P"].D[0] + 2 * (t1["t"][0] + u_["t"][0]) - q.D[0], u_["P"].D[1] + 2 * (t1["t"][1] + u_["t"][1]) - q.D[1])
        for nm, val in real.items():
            nval += 1
            if ev(plq[nm][1], q) != val: vbad.append(("VAL", q.C, cat, nm, ev(plq[nm][1], q), val))
    print("== VAL: %d circles (c <= %d) by order: %s; %d piece offsets (T, R, Q, S) compared with real Def. 9.3 placements: %d mismatches"
          % (nmir, K, dict(vcat), nval, len(vbad)), vbad[:3])
    bad += vbad
    print("failures:", len(bad), bad[:5]); print("RESULT", "PASS" if not bad else "FAIL")

if __name__ == "__main__":
    main()
