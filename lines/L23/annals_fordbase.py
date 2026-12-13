"""L23 M40: the Ford base of Lemma 7.3 (T1-T5, Thm 7.4) as a finite symbolic table over RATIO CELLS.

Canonical Ford frame (annals_fordseam.py LAYOUT/LATTICE; Annals' labels 1 = the q1-circle, 2 = the q2-circle,
3 = the line; q1 > q2 >= 1, q = q1 + q2; this is the frame of a VAL map of sign eta = -1; a map of sign eta = +1 is its
composition with the central symmetry sigma, see VAL. eta is a frame choice, not a class of circles: -1 is in D4, so
every circle has an eta = -1 map. Code variable: eps):
  F = [0,q)^2;  T1+ = [q2,q) x [0,q1),  T1- = [0,q1) x [q2,q),  T2- = [0,q2)^2,  T2+ = [q1,q)^2;  T3+- = points (0,q2),
  (q,q1);  v10 = (-q1, q), v20 = (-q2, -q), v30 = (q, 0);  v0i = i v_i0;  parent tiles are q_i x q_i squares.
All coordinates of all rectangles below are HOMOGENEOUS linear forms in (q1, q2) (no constants). Hence:
  (INV) every statement checked here (disc, EDGE-touching = the common footprint graph is a simple path with >= 2
        vertices, triple point unique, vertex-disjointness) is a topological property of a finite union of
        axis-parallel rectangles, so it depends only on the ORDER TYPE of the x-coordinate forms and of the
        y-coordinate forms (a strictly increasing PL map of each axis carries one realisation to another and preserves
        all of these). The order type depends only on the ratio r = q1/q2.
  (CELLS) the order type is constant on each cell of the breakpoints {r > 1 : two x-forms or two y-forms coincide}
        (computed by the script, exactly, from all pairs of forms); the cells are the breakpoints and the open
        intervals between them and beyond. One integer representative per cell is evaluated.
Checks: T1 (F disc, |F| = q^2, F \\ T_i^+- a disc EDGE-touching T_i^+-, i = 1, 2), T2 (F is 90-degree symmetric),
T3 (F, F + v_i0, F - v_j0 triples, all rotations), T4 (F, F + v_i0, T_i at (v_i0 + v_0i)/2), T5 (F, T_i at
(v_i0 + v_0i)/2, T_j at (v_j0 - v_0j)/2, (i,j,k) a rotation as in Lemma 7.3; the 3 non-rotation pairs FAIL and
are recorded as a control), T74 (the 6 neighbours F + v touch F; all other lattice translates with
coefficients in [-3,3]^2 are vertex-disjoint from F; tiling: |F| = det Lambda and F n (F + lam) = 0 for lam != 0,
proved by hand in REPORT 11.14). Degenerate (line) pieces: a point touches a tile iff it is a boundary vertex.
VAL [cert]: on every real Ford circle 4 < c <= K (both classes), the real F, labelled T-pieces and v_i0, mapped to
the canonical frame, equal the symbolic ones (map sign eta = -1 directly; eta = +1 via sigma: v -> -v, T_i^+- -> T_i^-+).
T6 (q2 >= 2), in canonical AND sigma labels (an extra reading; sigma is a symmetry of the model): double decomposition Q/S fitted from the real tiles
(one formula for both cases 2q2 > q1, 2q2 < q1; VAL below); first clause in the EDGE/square sense; the VERTEX sense
FAILS at Ford, by exactly 4 single-vertex corner contacts (T1+ R22, T1- R20, T2+ R13, T2- R11), recorded as a check;
(b), (c) footprint (vertex-set) inclusions.
Usage: python3 annals_fordbase.py K"""
import sys, itertools
from fractions import Fraction as Fr
from collections import Counter

# ---------- symbolic objects: a form is (a, b) meaning a*q1 + b*q2 ----------
def F_(a, b): return (Fr(a), Fr(b))
def fadd(u, v): return (u[0] + v[0], u[1] + v[1])
def fneg(u): return (-u[0], -u[1])
def fsc(c, u): return (c * u[0], c * u[1])
Q1, Q2, ZERO = F_(1, 0), F_(0, 1), F_(0, 0)
QQ = fadd(Q1, Q2)
def vec(x, y): return (x, y)              # a vector = pair of forms
def vadd(u, v): return (fadd(u[0], v[0]), fadd(u[1], v[1]))
def vneg(u): return (fneg(u[0]), fneg(u[1]))
def vsc(c, u): return (fsc(c, u[0]), fsc(c, u[1]))
def vi(u): return (fneg(u[1]), u[0])     # multiply by i

V0 = {1: vec(fneg(Q1), QQ), 2: vec(fneg(Q2), fneg(QQ)), 3: vec(QQ, ZERO)}      # v_i0, map sign eta = -1
V0i = {k: vi(v) for k, v in V0.items()}                                       # v_0i
ROT = ((1, 2, 3), (2, 3, 1), (3, 1, 2))
SIDE = {1: Q1, 2: Q2, 3: None}

def rect(x0, x1, y0, y1): return ("R", x0, x1, y0, y1)
def point(x, y): return ("P", x, y)
def shift(o, v):
    if o[0] == "R": return ("R", fadd(o[1], v[0]), fadd(o[2], v[0]), fadd(o[3], v[1]), fadd(o[4], v[1]))
    return ("P", fadd(o[1], v[0]), fadd(o[2], v[1]))
F = rect(ZERO, QQ, ZERO, QQ)
CENT = (fsc(Fr(1, 2), QQ), fsc(Fr(1, 2), QQ))
PIECES = {"T1+": [rect(Q2, QQ, ZERO, Q1)], "T1-": [rect(ZERO, Q1, Q2, QQ)], "T2-": [rect(ZERO, Q2, ZERO, Q2)],
          "T2+": [rect(Q1, QQ, Q1, QQ)], "T3+": [point(ZERO, Q2)], "T3-": [point(QQ, Q1)]}
def frm(a, b): return F_(a, b)
# double decomposition (fitted from the real tiles, VAL below; one formula for both cases 2q2 > q1, 2q2 < q1)
QS = {"Q2+": [rect(frm(1, 0), frm(1, 1), frm(1, -1), frm(1, 0))], "Q2-": [rect(frm(0, 1), frm(0, 2), frm(0, 0), frm(0, 1))],
      "Q4+": [rect(frm(0, 2), frm(1, 1), frm(0, 0), frm(1, -1))], "Q4-": [rect(frm(0, 1), frm(1, 0), frm(0, 1), frm(1, 0))],
      "S2+": [rect(frm(1, -1), frm(1, 0), frm(1, 0), frm(1, 1))], "S2-": [rect(frm(0, 0), frm(0, 1), frm(0, 1), frm(0, 2))],
      "S4+": [rect(frm(0, 1), frm(1, 0), frm(0, 1), frm(1, 0))], "S4-": [rect(frm(0, 0), frm(1, -1), frm(0, 2), frm(1, 1))],
      "Q3+": [point(frm(0, 1), frm(0, 1))], "Q3-": [point(frm(1, 1), frm(1, -1))],
      "S3+": [point(frm(0, 0), frm(0, 2))], "S3-": [point(frm(1, 0), frm(1, 0))]}
def tile_at(k, c):
    """tile of parent k (q_k square, or a point for the line) with centroid c (pair of forms)"""
    if SIDE[k] is None: return [point(c[0], c[1])]
    h = fsc(Fr(1, 2), SIDE[k])
    return [rect(fadd(c[0], fneg(h)), fadd(c[0], h), fadd(c[1], fneg(h)), fadd(c[1], h))]
def shiftU(U, v): return [shift(o, v) for o in U]

ROT_MIRROR = ((1, 3, 2), (3, 2, 1), (2, 1, 3))
def objects(vsign=1, rots=ROT):
    """every named union of rectangles/points used by the checks. vsign = +1: v_0i = i v_i0 in the canonical frame
    (the real circle maps to it by an orientation-PRESERVING D4 map); vsign = -1: v_0i = -i v_i0 (orientation-REVERSING
    map, R16 referee_17 sec. 10). rots: the real stored rotations, read in Annals roles (ROT if the Annals labels are
    clockwise in stored order, ROT_MIRROR otherwise)."""
    V0i = {k: (vi(v) if vsign > 0 else vneg(vi(v))) for k, v in V0.items()}
    ROT = rots
    O = {"F": [F]}
    for n, U in PIECES.items(): O[n] = U
    for (i, j, k) in ROT:
        O["F+v%d0" % i] = shiftU([F], V0[i]); O["F-v%d0" % j] = shiftU([F], vneg(V0[j]))
    for i in (1, 2, 3):
        O["T4tile%d" % i] = tile_at(i, vadd(CENT, vsc(Fr(1, 2), vadd(V0[i], V0i[i]))))
        O["T5a%d" % i] = O["T4tile%d" % i]
        O["T5b%d" % i] = tile_at(i, vadd(CENT, vsc(Fr(1, 2), vadd(V0[i], vneg(V0i[i])))))
    for (i, j, k) in ROT:
        Tp, Tm = PIECES["T%d+" % i], PIECES["T%d-" % i]
        O["R%d0" % i] = shiftU(Tp, V0i[k]); O["R%d1" % i] = shiftU(Tp, vneg(V0i[j]))
        O["R%d2" % i] = shiftU(Tm, vneg(V0i[k])); O["R%d3" % i] = shiftU(Tm, V0i[j])
    for n, U in QS.items(): O[n] = U
    lat = (vec(QQ, ZERO), vec(Q2, QQ))
    for a in range(-3, 4):
        for b in range(-3, 4):
            if (a, b) != (0, 0): O["F+lam(%d,%d)" % (a, b)] = shiftU([F], vadd(vsc(a, lat[0]), vsc(b, lat[1])))
    return O

def forms(O):
    xs, ys = set(), set()
    for U in O.values():
        for o in U:
            if o[0] == "R": xs |= {o[1], o[2]}; ys |= {o[3], o[4]}
            else: xs.add(o[1]); ys.add(o[2])
    return xs, ys

def cells(xs, ys):
    """exact breakpoints r = q1/q2 > 1 where two forms of the same axis coincide; cells and integer representatives"""
    bps = set()
    for S in (xs, ys):
        for u, v in itertools.combinations(S, 2):
            d = (u[0] - v[0], u[1] - v[1])          # d0 q1 + d1 q2 = 0  ->  r = -d1/d0
            if d[0] != 0:
                r = -d[1] / d[0]
                if r > 1: bps.add(r)
    bps = sorted(bps)
    reps = []
    pts = [Fr(1)] + bps
    for k, b in enumerate(bps):
        reps.append(("r = %s" % b, b))
        lo = pts[k]
        reps.append(("%s < r < %s" % (lo, b), (lo + b) / 2))
    last = bps[-1] if bps else Fr(1)
    reps.append(("r > %s" % last, last + 1))
    out = []
    for name, r in reps:
        # smallest integer point (q1, q2) with q1/q2 = r and q2 >= 1, scaled so q2 >= 2 when possible (both fine)
        p, t = r.numerator, r.denominator
        k = 1
        while t * k < 2: k += 1
        out.append((name, r, p * k, t * k))
    return bps, out

# ---------- concrete evaluation at integer (q1, q2) ----------
def ev(f, q1, q2):
    x = f[0] * q1 + f[1] * q2
    assert x.denominator in (1, 2), x
    return x
def concrete(U, q1, q2):
    """-> (set of unit squares, set of degenerate points)"""
    S, P = set(), set()
    for o in U:
        if o[0] == "R":
            x0, x1, y0, y1 = (ev(f, q1, q2) for f in o[1:])
            assert all(v.denominator == 1 for v in (x0, x1, y0, y1)), o
            S |= {(x, y) for x in range(int(x0), int(x1)) for y in range(int(y0), int(y1))}
        else:
            x, y = ev(o[1], q1, q2), ev(o[2], q1, q2); assert x.denominator == 1 and y.denominator == 1
            P.add((int(x), int(y)))
    return S, P

def sq_edges(S):
    E = set()
    for (x, y) in S:
        E |= {frozenset(((x, y), (x + 1, y))), frozenset(((x, y), (x, y + 1))), frozenset(((x + 1, y), (x + 1, y + 1))), frozenset(((x, y + 1), (x + 1, y + 1)))}
    return E
def sq_verts(S): return {(x + a, y + b) for (x, y) in S for a in (0, 1) for b in (0, 1)}
def is_disc(S):
    if not S: return False
    from annals_tiles73 import is_disc as d
    return d(S)
def foot(T):
    S, P = T
    return (sq_verts(S) | P, sq_edges(S))
def common(A, B):
    VA, EA = foot(A); VB, EB = foot(B)
    return VA & VB, EA & EB
def is_simple_path(V, E):
    if len(V) < 2 or len(E) != len(V) - 1: return False
    deg = Counter()
    for e in E:
        for v in e: deg[v] += 1
    if any(deg[v] > 2 for v in V) or any(v not in V for e in E for v in e): return False
    # connected
    adj = {v: set() for v in V}
    for e in E:
        a, b = tuple(e); adj[a].add(b); adj[b].add(a)
    s = next(iter(V)); seen = {s}; st = [s]
    while st:
        u = st.pop()
        for w in adj[u]:
            if w not in seen: seen.add(w); st.append(w)
    return len(seen) == len(V)
def touchE(A, B):
    (SA, PA), (SB, PB) = A, B
    if SA & SB: return False
    if not SA and not SB: return False
    if not SA: return PA <= foot(B)[0] and len(PA) == 1 and not (PA <= {v for v in sq_verts(SB)} - boundary_verts(SB))
    if not SB: return touchE(B, A)
    V, E = common(A, B)
    return is_simple_path(V, E)
def boundary_verts(S):
    V = set()
    for e in sq_edges(S):
        pass
    cnt = Counter()
    for (x, y) in S:
        for e in (frozenset(((x, y), (x + 1, y))), frozenset(((x, y), (x, y + 1))), frozenset(((x + 1, y), (x + 1, y + 1))), frozenset(((x, y + 1), (x + 1, y + 1)))):
            cnt[e] += 1
    for e, k in cnt.items():
        if k == 1: V |= set(e)
    return V
def tripleE(A, B, C):
    if not (touchE(A, B) and touchE(B, C) and touchE(A, C)): return False
    return len(foot(A)[0] & foot(B)[0] & foot(C)[0]) == 1
def minus(A, B): return (A[0] - B[0], set())

def check_cell(q1, q2, O, ROT=ROT, transport=False):
    C = {n: concrete(U, q1, q2) for n, U in O.items()}
    q = q1 + q2; res = {}
    Fc = C["F"]
    res["T1 F disc, |F| = q^2"] = is_disc(Fc[0]) and len(Fc[0]) == q * q
    for i in (1, 2):
        for sg in "+-":
            T = C["T%d%s" % (i, sg)]; R = minus(Fc, T)
            res["T1 F \\ T%d%s disc touching T%d%s" % (i, sg, i, sg)] = is_disc(R[0]) and touchE(R, T)
    rot = {(q - 1 - y, x) for (x, y) in Fc[0]}
    res["T2 F 90-degree symmetric"] = rot == Fc[0]
    for (i, j, k) in ROT:
        if "F-v%d0" % j not in C: C["F-v%d0" % j] = concrete(shiftU([F], vneg(V0[j])), q1, q2)
        res["T3 (F, F+v%d0, F-v%d0)" % (i, j)] = tripleE(Fc, C["F+v%d0" % i], C["F-v%d0" % j])
    for i in (1, 2, 3):
        res["T4 (F, F+v%d0, T%d)" % (i, i)] = tripleE(Fc, C["F+v%d0" % i], C["T4tile%d" % i])
    for (i, j, k) in ROT:      # Lemma 7.3: (i, j, k) a rotation of (1, 2, 3)
        res["T5 (F, T%d, T%d)" % (i, j)] = tripleE(Fc, C["T5a%d" % i], C["T5b%d" % j])
    for (i, j) in [(b, a) for (a, b, c) in ROT]:   # control: non-rotation pairs are NOT claimed; recorded
        res["control (not claimed): T5 at non-rotation pair (%d,%d) fails" % (i, j)] = not tripleE(Fc, C["T5a%d" % i], C["T5b%d" % j])
    nbr = {"(1,0)", "(-1,0)", "(0,1)", "(0,-1)", "(-1,1)", "(1,-1)"}
    ok_n = ok_far = True
    for n in O:
        if not n.startswith("F+lam"): continue
        key = n[5:]
        if key in nbr: ok_n &= touchE(Fc, C[n])
        else: ok_far &= not (foot(Fc)[0] & foot(C[n])[0])
    res["T74 the 6 neighbours touch F"] = ok_n
    if q2 >= 2:
        import annals_tiles73 as A7
        names, E, _ = A7.fig_from_txt(A7.FIG_TXT)
        Eset = {frozenset(e) for e in E}
        PHI_R = (1, 0, 3, 2)   # mirror-labelled circles: T6 holds only in phi-transported labels ((G3), referee_17 sec. 2.3)
        def tr(n):
            return n[:2] + str(PHI_R[int(n[2])]) if (transport and n[0] == "R") else n
        if transport:
            # record that the LITERAL reading (no transport) fails in this frame type
            Ts0 = ("T1+", "T1-", "T2+", "T2-", "T3+", "T3-")
            lit_bad = [(x, y) for x in Ts0 for y in names if y != x and ((foot(C[x])[1] & foot(C[y])[1]) or (C[x][0] & C[y][0])) and frozenset((x, y)) not in Eset]
            res["(G3) T6 first clause read LITERALLY in mirror labels FAILS (EDGE sense)"] = bool(lit_bad)
        def sig(n):   # central symmetry sigma on labels (extra reading)
            if n[0] == "T": return n[:2] + ("-" if n[2] == "+" else "+")
            if n[0] == "R": return n[:2] + str((int(n[2]) + 2) % 4)
            return {"Q": "S", "S": "Q"}[n[0]] + n[1] + ("-" if n[2] == "+" else "+")
        for lab, mp in (("", lambda n: tr(n)), (" [sigma labels]", lambda n: sig(tr(n)))):
            def V(n): return foot(C[mp(n)])[0]
            def Ed(n): return foot(C[mp(n)])[1]
            Ts = ("T1+", "T1-", "T2+", "T2-", "T3+", "T3-")
            edge_bad = [(x, y) for x in Ts for y in names
                        if y != x and ((Ed(x) & Ed(y)) or (C[mp(x)][0] & C[mp(y)][0])) and frozenset((x, y)) not in Eset]
            res["T6 first clause, EDGE/square sense: T_i^+- shares an edge or square only with figure-adjacent tiles" + lab] = not edge_bad
            corners = sorted({tuple(sorted((x, y))) for x in Ts for y in names
                              if y != x and (V(x) & V(y)) and frozenset((x, y)) not in Eset})
            res["T6 first clause, VERTEX sense FAILS at Ford: non-adjacent vertex contacts are exactly 4 single-vertex corners" + lab] = (
                corners == sorted(tuple(sorted(p)) for p in (("T1+", "R22"), ("T1-", "R20"), ("T2+", "R13"), ("T2-", "R11")))
                and all(len(V(x) & V(y)) == 1 for x, y in corners))
            res["T6 (b) foot(T1+) n foot(T2+) <= foot(Q2+) n foot(T2+), vertices" + lab] = (V("T1+") & V("T2+")) <= (V("Q2+") & V("T2+"))
            rhs = (V("Q2+") & V("S3-")) | V("Q4-") | (V("Q3+") & V("S2-"))
            res["T6 (c) foot(T1+) n foot(T1-) <= (Q2+ n S3-) u Q4- u (Q3+ n S2-), vertices" + lab] = (V("T1+") & V("T1-")) <= rhs
    q2 = q2
    res["T74 other translates (coeffs <= 3) vertex-disjoint"] = ok_far
    return res

FRAMES = set()
def val(K):
    """VAL against the real tiles (canonical frame as in annals_fordseam, plus the lattice condition)"""
    import annals_odo as AO
    from annals_fordseam import D4, canon_owner
    quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
    st = Counter(); bad = []
    for q in quads.values():
        if not any(p[0] == 0 for p in q.P) or q.C[0] <= 4: continue
        Q = int(round(q.C[0] ** 0.5)); xs = [x for x, y in q.sq]; ys = [y for x, y in q.sq]; ox, oy = min(xs), min(ys)
        subs = [u for u in q.subs if not u["deg"]]
        big = [u for u in subs if u["C"] == q.P[0]]
        q1 = int(round(big[0]["C"][0] ** 0.5)); q2 = Q - q1
        vs, _ = AO.vi0(q); L = [vs[0], vs[1]]; det = L[0][0] * L[1][1] - L[0][1] * L[1][0]
        def inl(v): return (v[0] * L[1][1] - v[1] * L[1][0]) % det == 0 and (L[0][0] * v[1] - L[0][1] * v[0]) % det == 0
        role = {m: (3 if p[0] == 0 else (1 if p == q.P[0] else 2)) for m, p in enumerate(q.P)}
        done = None
        for g in D4:
            lin = lambda v, g=g: (g(v[0], v[1], Q)[0] - g(0, 0, Q)[0], g(v[0], v[1], Q)[1] - g(0, 0, Q)[1])
            # lattice condition
            def linv(v, lin=lin):
                for w in [(v[0], v[1]), (-v[0], v[1]), (v[0], -v[1]), (-v[0], -v[1]), (v[1], v[0]), (-v[1], v[0]), (v[1], -v[0]), (-v[1], -v[0])]:
                    if lin(w) == v: return w
            gens = [linv((Q, 0)), linv((q2, Q))]
            if not (all(inl(w) for w in gens) and abs(gens[0][0] * gens[1][1] - gens[0][1] * gens[1][0]) == abs(det)): continue
            # canonical v_i0 and eps
            cv = {role[m]: lin(vs[m]) for m in range(3)}
            sym = {k: (int(ev(V0[k][0], q1, q2)), int(ev(V0[k][1], q1, q2))) for k in (1, 2, 3)}
            if all(cv[k] == sym[k] for k in (1, 2, 3)): eps = -1
            elif all(cv[k] == (-sym[k][0], -sym[k][1]) for k in (1, 2, 3)): eps = 1
            else: continue
            # labelled real pieces in canonical frame
            ok = True
            for u in subs:
                i = role[[m for m, p in enumerate(q.P) if p == u["C"]][0]]
                sg = u["lab"][1]
                if eps == 1: sg = "-" if sg == "+" else "+"
                real = {g(a - ox, b - oy, Q) for (a, b) in u["sq"]}
                symS, _ = concrete(PIECES["T%d%s" % (i, sg)], q1, q2)
                if real != symS: ok = False; break
            realF = {g(a - ox, b - oy, Q) for (a, b) in q.sq}
            ok &= realF == concrete([F], q1, q2)[0]
            ddgood = 0
            if ok and q2 >= 2:
                # double decomposition: C1's own Def. 9.3 subtiles placed in T1+-, and the degenerate (line) points
                gv = lambda x, y, g=g: g(x - ox, y - oy, Q + 1)
                C1 = q.P[0]; QA = quads[C1]; C4 = [P for P in QA.P if P not in q.P][0]
                c2 = [p for m, p in enumerate(q.P) if role[m] == 2][0]
                t1 = {u["lab"][1]: u for u in subs if u["C"] == C1}
                for sgT, pre in (("+", "Q"), ("-", "S")):
                    for w in QA.subs:
                        circ = "4" if w["C"] == C4 else ("2" if w["C"] == c2 else "3")
                        pre2 = pre if eps == -1 else {"Q": "S", "S": "Q"}[pre]
                        sg2 = w["lab"][1] if eps == -1 else ("-" if w["lab"][1] == "+" else "+")
                        S_, P_ = concrete(QS[pre2 + circ + sg2], q1, q2)
                        if w["deg"]:
                            real = {gv(w["pt"][0] + t1[sgT]["t"][0], w["pt"][1] + t1[sgT]["t"][1])}
                            good = real == P_
                        else:
                            real = {g(a + t1[sgT]["t"][0] - ox, b + t1[sgT]["t"][1] - oy, Q) for (a, b) in w["sq"]}
                            good = real == S_
                        ddgood += good
                        if not good: ok = False
            if ok:
                # M45 (R16 referee_17 sec. 10, FIX 1): the v_0i-derived objects (R tiles, T4/T5 placements) of the REAL
                # circle, mapped to the canonical frame, equal the symbolic ones of its frame type
                # (vsign = det of g's linear part, rotation order = whether the Annals labels are clockwise in stored order)
                e1, e2 = lin((1, 0)), lin((0, 1)); detg = e1[0] * e2[1] - e1[1] * e2[0]
                inv = {role[m]: m for m in range(3)}
                orient = "cw" if (inv[1], inv[2], inv[3]) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else "mirror"
                Osym = objects(vsign=detg, rots=ROT if orient == "cw" else ROT_MIRROR)
                def sg_(S):     # central symmetry of F in canonical coordinates
                    return ({(Q - 1 - x, Q - 1 - y) for (x, y) in S[0]}, {(Q - x, Q - y) for (x, y) in S[1]})
                def symc(name):
                    S_ = concrete(Osym[name], q1, q2)
                    return S_ if eps == -1 else sg_(S_)
                def canpiece(m, sgn):
                    # M57 (R19 referee_20 sec. 3.6, FIX 6): the real piece of stored sign sgn, in canonical coordinates.
                    # For eta = +1 the label flip T+- -> T-+ IS the sigma image, so sigma is not applied again (the
                    # pre-M57 code applied both, rejecting 448 valid eta = +1 maps; harmless, VAL is an existence check).
                    lab = "T%d%s" % (role[m], sgn if eps == -1 else ("-" if sgn == "+" else "+"))
                    return concrete(PIECES[lab], q1, q2)
                v0r = {m: (-vs[m][1], vs[m][0]) for m in range(3)}           # real v_0m = i v_m0
                def sh(S_, u): return ({(x + u[0], y + u[1]) for (x, y) in S_[0]}, {(x + u[0], y + u[1]) for (x, y) in S_[1]})
                okR = True
                for (m, n_, o) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
                    reals = {0: sh(canpiece(m, "+"), lin(v0r[o])), 1: sh(canpiece(m, "+"), lin((-v0r[n_][0], -v0r[n_][1]))),
                             2: sh(canpiece(m, "-"), lin((-v0r[o][0], -v0r[o][1]))), 3: sh(canpiece(m, "-"), lin(v0r[n_]))}
                    for t, X in reals.items():
                        Y = symc("R%d%d" % (role[m], t))
                        okR &= (X == Y)
                # T4 / T5 placements: parent tile of role r at cent + lin((v + v0)/2) and cent + lin((v - v0)/2)
                for m in range(3):
                    r_ = role[m]
                    for nm, w in (("T4tile%d", (vs[m][0] + v0r[m][0], vs[m][1] + v0r[m][1])), ("T5b%d", (vs[m][0] - v0r[m][0], vs[m][1] - v0r[m][1]))):
                        Y = symc(nm % r_)
                        # real tile: centre (Q/2, Q/2) + lin(w)/2 in canonical coordinates
                        lw = lin(w); c2 = (Q + lw[0], Q + lw[1])          # doubled centre
                        if r_ == 3:
                            X = (set(), {(c2[0] // 2, c2[1] // 2)})
                        else:
                            s_ = q1 if r_ == 1 else q2
                            x0, y0 = (c2[0] - s_) // 2, (c2[1] - s_) // 2
                            X = ({(x0 + a, y0 + b) for a in range(s_) for b in range(s_)}, set())
                        okR &= (X == Y)
                st["VAL v_0i-derived objects (R tiles, T4/T5 placements), frame type (det %+d, %s)" % (detg, orient)] += okR
                FRAMES.add((detg, orient))
                if not okR: ok = False
            if ok:
                done = eps; st["VAL double decomposition piece matched (accepted map only)"] += ddgood; break
        st["VAL Ford circle matched, eta = %s (sign of the VAL map, not referee_17's VEC sign)" % done] += 1
        if done is None: bad.append(q.C)
        # parent tiles are q_k squares
        for p in q.P:
            if p[0] > 1:
                P_ = quads[p]; s = int(round(p[0] ** 0.5))
                xs_ = [x for x, y in P_.sq]; ys_ = [y for x, y in P_.sq]
                st["VAL parent tile is a square"] += (len(P_.sq) == s * s and max(xs_) - min(xs_) == s - 1 and max(ys_) - min(ys_) == s - 1)
                st["VAL parent tiles checked"] += 1
    return st, bad

def main():
    K = int(sys.argv[1])
    st, bad = val(K)
    for k in sorted(st): print("# VAL", k, st[k])
    print("# VAL failures:", bad[:5])
    allok = not bad
    print("frame types realised by the real Ford circles: %s" % sorted(FRAMES))
    for (vsign, orient) in sorted(FRAMES):
        rots = ROT if orient == "cw" else ROT_MIRROR
        O = objects(vsign=vsign, rots=rots); xs, ys = forms(O)
        bps, reps = cells(xs, ys)
        tag = "[frame det %+d, %s]" % (vsign, orient)
        print("%s forms: %d x-forms, %d y-forms; breakpoints r = q1/q2: %s" % (tag, len(xs), len(ys), [str(b) for b in bps]))
        table = Counter()
        for name, r, q1, q2 in reps:
            res = check_cell(q1, q2, O, rots, transport=(orient == "mirror"))
            fails = [k for k, v in res.items() if not v]
            print("CELL %s %-22s rep (q1,q2) = (%d,%d): %d checks, %s" % (tag, name, q1, q2, len(res), "ALL PASS" if not fails else "FAIL " + str(fails)))
            for k, v in res.items(): table[(tag, k, v)] += 1
            allok &= not fails
        for k in sorted(table, key=str): print("#", k, table[k])
    print("# RESULT", "PASS" if allok else "FAIL"); sys.exit(0 if allok else 1)

if __name__ == "__main__":
    main()
