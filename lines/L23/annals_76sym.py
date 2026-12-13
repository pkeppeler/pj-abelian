"""L23 M22 (P2): Annals Claim 7.6 (c.doubledecomp, l.1538), symbolic, in the restricted form the proof of Claim 7.7 uses.

Pieces: T1+ (resp. T1-) decomposes by Def. 7.1 for C1's own quadruple Q1 = (C1; C4, C2, C3) into Q_i^+- (resp. S_i^+-),
i in {2, 3, 4}. Q1's vectors in q's basis come from the inverse forest step (q is the child of Q1 replacing C4):
  u21 = v(C2,C4) = v21 + i v32,  u32 = v(C3,C2) = v32,  u13 = v(C4,C3) = v13 - i v32
(annals_odo successor rule; VALIDATED below against the real Def. 9.3 placements on every generic circle to K).
Def. 7.1 for Q1 (parents P1, P2, P3 = C4, C2, C3): piece of P_i at +-(u_kj - i u_kj)/2 from the centre of T1+-.
Checks:
  Q4S4  S_4^+ = Q_4^- (identity).
  VAL   the symbolic offsets equal the real ones (doubled centroids of the actual Q/S pieces) on every circle in scope.
  FIG   the figure f.doubledecomp (tile5.tikz, parsed to derived facts) adjacency.
  TRI   every triple of pairwise adjacent figure tiles among the C2/C3 pieces {T2+-, T3+-, Q2+-, Q3+-, S2+-, S3+-}, not
        all inside one T1+- and with no overlapping pair, is an EXACT T4/T5 instance (some ordering, some rotation s)
        for Q2 = (C2; C3, C5, C6) using only v(C3,C2) and v(C2,C3). These are the triples the proof of Claim 7.7 uses
        (the rho choices Q2+,T2+,T3- and Q2+,T2+,S3-); they do not involve C4, hence are independent of the tangency
        order of C4 (Fig. f.sixdecompositions). Triples containing a C4 piece are reported, not used.
POLY: all offsets are linear (degree 1) in v21, v32 in Z[i]; each match is an identity of linear forms.
Usage: python3 annals_76sym.py K [FIGFILE]   (default: the committed derived facts fig_tile5_adjacency.txt)"""
import sys, re, itertools
from collections import Counter
import annals_96sym as S
import annals_odo as AO
from annals_odo import verts_of

V = S.v; I = S.I; HALF = S.HALF
def add(x, y): return S.vadd(x, y)
def sub(x, y): return S.vadd(x, S.vneg(y))
def sc(c, x): return S.vscale(c, x)
def rot(s, x):
    for _ in range(s): x = sc(I, x)
    return x
u = {"21": add(V[(2, 1)], sc(I, V[(3, 2)])), "32": V[(3, 2)], "13": sub(V[(1, 3)], sc(I, V[(3, 2)]))}
def d71(w): return sc(HALF, sub(w, sc(I, w)))
OFF = {4: d71(u["32"]), 2: d71(u["13"]), 3: d71(u["21"])}     # P1=C4: u32; P2=C2: u13; P3=C3: u21
pc = dict()
for nm in ("T2+", "T2-", "T3+", "T3-", "T1+", "T1-"): pc[nm] = (S.pl[nm][0], S.pl[nm][1])
for i in (2, 3, 4):
    pc["Q%d+" % i] = (i, add(S.pl["T1+"][1], OFF[i])); pc["Q%d-" % i] = (i, sub(S.pl["T1+"][1], OFF[i]))
    pc["S%d+" % i] = (i, add(S.pl["T1-"][1], OFF[i])); pc["S%d-" % i] = (i, sub(S.pl["T1-"][1], OFF[i]))

def parse_fig(path):
    if not path.endswith(".tikz"):
        T = {}; 
        for ln in open(path):
            if ln.startswith("TILE5"): _, lab, sq = ln.split(" ", 2); T[lab] = set(eval(sq))
        return T
    T = {}; cur = None
    for ln in open(path).read().split("\n"):
        if "--" in ln: cur = [tuple(float(t) for t in p.split(",")) for p in re.findall(r"\(([-\d.]+,[-\d.]+)\)", ln)]
        m = re.search(r"node \{\$(.)_(\d)\^(.)\$\}", ln)
        if m and cur is not None:
            poly = cur; cur = None
            def inside(pt):
                x, y = pt; c = False
                for i in range(len(poly) - 1):
                    (x1, y1), (x2, y2) = poly[i], poly[i + 1]
                    if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): c = not c
                return c
            xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
            T[m.group(1) + m.group(2) + m.group(3)] = {(int(x - 0.5), int(y - 0.5)) for x in range(int(min(xs)), int(max(xs)) + 1)
                                                      for y in range(int(min(ys)), int(max(ys)) + 1) if inside((x, y))}
    return T

Q2_SLOTS = (2, 3)   # (centre, parent) of Q2 in slot labels; M34 mirror: (3, 2)
def match(tri):
    D0, Di = Q2_SLOTS
    vi0, v0i = V[(Di, D0)], V[(D0, Di)]
    for (X, Y, Z) in itertools.permutations(tri):
        (cX, oX), (cY, oY), (cZ, oZ) = pc[X], pc[Y], pc[Z]
        for s in range(4):
            if cX == cY == D0 and cZ == Di and sub(oY, oX) == rot(s, vi0) and sub(oZ, oX) == rot(s, sc(HALF, add(vi0, v0i))):
                return ("T4", X, Y, Z, s)
    return None

def main():
    K = int(sys.argv[1]); fig = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else __file__.rsplit('/', 1)[0] + '/fig_tile5_adjacency.txt'
    bad = []
    # Q4S4
    ok = pc["S4+"][1] == pc["Q4-"][1]; print("Q4S4: S_4^+ = Q_4^- as an identity:", ok); ok or bad.append("Q4S4")
    # VAL on real circles
    quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
    nval = 0; NV = Counter()
    def ev(lin, q):
        v21, v32, _ = q.v
        z21 = complex(*v21); z32 = complex(*v32)
        z = complex(float(lin[0][0]), float(lin[0][1])) * z21 + complex(float(lin[1][0]), float(lin[1][1])) * z32
        return (round(2 * z.real), round(2 * z.imag))     # doubled
    for q in quads.values():
        cs = sorted(p[0] for p in q.P)
        rr = [p[0] for p in q.P]                                   # generic scope (no line, no unit; --unit: one unit, c0 > 4)
        if 0 in rr or rr.count(1) > ("--unit" in sys.argv) or (rr.count(1) == 1 and rr[0] <= 4): continue
        ann = q.P[0][0] > q.P[1][0] > q.P[2][0]                    # Annals' normalisation as in q's slot order
        mir = q.P[0][0] > q.P[2][0] > q.P[1][0]                    # M34: transposed order (mirror circles)
        if not (ann or ("--mirror" in sys.argv and mir)): continue
        orient = ("Annals order" if ann else "mirror") + (", one unit parent" if 1 in rr else "")
        Q1 = quads[q.P[0]]
        sub1 = {u_["lab"]: u_ for u_ in q.subs}
        for sgn, T1lab in (("+", (1, "+")), ("-", (1, "-"))):
            t1 = sub1[T1lab]
            for u_ in Q1.subs:
                if u_["deg"]: continue
                # Q1 slot order (P1,P2,P3) = (C4, C2, C3)?  map circle -> index
                # C4 = the parent of Q1 not among q's parents; the successor rotation lists Q1's parents cyclically as
                # (C4, C2, C3), and Def. 7.1 is invariant under cyclic relabelling, so map by circle identity
                C4 = [P for P in Q1.P if P not in q.P][0]
                cyc = [Q1.P[(Q1.P.index(C4) + r) % 3] for r in range(3)]
                if cyc != [C4, q.P[1], q.P[2]]: bad.append(("Q1 not cyclic (C4, C2, C3)", orient, q.C)); break
                circ = {C4: 4, q.P[1]: 2, q.P[2]: 3}
                i = circ[u_["C"]]
                nm = ("Q" if sgn == "+" else "S") + "%d%s" % (i, u_["lab"][1])
                Dpiece = (u_["P"].D[0] + 2 * (t1["t"][0] + u_["t"][0]), u_["P"].D[1] + 2 * (t1["t"][1] + u_["t"][1]))
                real = (Dpiece[0] - q.D[0], Dpiece[1] - q.D[1])
                if ev(pc[nm][1], q) != real: bad.append(("VAL", orient, q.C, nm, ev(pc[nm][1], q), real))
                nval += 1; NV[orient] += 1
    print("VAL: %d piece offsets compared with the real Def. 9.3 placements" % nval, dict(NV))
    # FIG + TRI
    if fig.endswith(".tikz"):
        T = parse_fig(fig)
        T["Q4-"] = T["S4+"]
        names = sorted(T); Vs = {n: verts_of(T[n]) for n in names}
        adj = {frozenset((a, b)) for a, b in itertools.combinations(names, 2) if len(Vs[a] & Vs[b]) >= 2}
        over = {frozenset((a, b)) for a, b in itertools.combinations(names, 2) if T[a] & T[b] and {a, b} != {"Q4-", "S4+"}}
    else:
        names, adj, over = [], set(), set()
        for ln in open(fig):
            p = ln.split()
            if not p or p[0].startswith("#"): continue
            if p[0] == "TILE": names.append(p[1])
            elif p[0] == "ADJ": adj.add(frozenset(p[1:3]))
            elif p[0] == "OVER": over.add(frozenset(p[1:3]))
        names.sort()
    C23 = [n for n in names if n[1] in "23"]
    st = Counter()
    for t in itertools.combinations(names, 3):
        if not all(frozenset(p) in adj for p in itertools.combinations(t, 2)): continue
        if all(x[0] == "Q" or x == "S4+" for x in t) or all(x[0] == "S" or x == "Q4-" for x in t): continue
        if any(frozenset(p) in over for p in itertools.combinations(t, 2)): st["triples with an overlapping pair (excluded, sec. 5.2)"] += 1; continue
        if not all(x in C23 for x in t): st["triples containing a C4 piece (not used by Claim 7.7)"] += 1; continue
        m = match(t)
        print("  ", t, "->", m if m else "NO MATCH")
        st["C2/C3 triples matched" if m else "C2/C3 triples UNMATCHED"] += 1
        if not m: bad.append(("TRI", t))
    for k in sorted(st): print("  ", k, st[k])
    print("failures:", len(bad), bad[:5]); print("RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
