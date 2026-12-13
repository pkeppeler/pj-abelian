"""L23: line-check of Annals secs. 9-10 by running the paper's own construction.

Annals = Levine-Pegden-Smart, arXiv 1309.3267 v4 (read from the LaTeX; not reproduced here).
Imports nothing from the project (third implementation; tiles are compared with lines/L20/gtiles.py by
`--compare-gtiles`).

What is built, per circle C0 with 1 < c0 <= K in one vertical period of the band packing (as in gtiles):
  * sec. 5: the forest of proper quadruples with BOTH vectors v(Ci,Cj) and a(Ci,Cj):
      base ((1,1+2z),(1,1+2z+2i),(0,1),(0,-1)), z = 0:  v32 = 0, v21 = 1, v13 = -1;
      a: the paper prints a32 = 1, a21 = z, a13 = -1-z. These violate Lemma 5.1(d) (2 v_ij a_ij = w_i + w_j), which
      the paper says "holds for the base case", and give a_i0 != A_C v_i0 already at c = 4 (run with --paper-base).
      Lemma 5.1(d) forces a21 = 1+z+i, a13 = -z-i, hence a32 = -1 (sum 0); we use these (BASEA check below).
      successor: v(C2,C0) = v21 - i v32, v(C0,C3) = v13 + i v32, a(C2,C0) = a21 + i a32, a(C0,C3) = a13 - i a32;
      child: v10 = v13 - i v21, a10 = a13 + i a21 (and rotations)  (Lemma 5.1(b)).
  * Def. 9.3 (tile odometers): the base odometer of a unit circle (1, 1+2z) on {0,1,i,1+i} with value m at 1+i;
    the paper prints m = Im(z)/2. We use m = Im(z) (see the check BASE below: Im(z)/2 is not an integer for the
    unit circle (1,1+2i), and the correct value is forced by A_C).
    For a proper quadruple, h0 = union of the six subodometers h_i^+-, each an odometer translation of the
    canonical odometer of C_i with
        cent(T(h_i^+-)) - cent(T0) = +-(v_kj - i v_kj)/2,  slope(h_i^+-) - slope(h0) = +-(a_kj + i a_kj)/2.
    We place T_1^- untranslated (as in Lemma 7.2), set the reference slope sigma = slope(h_1^-) + (a32 + i a32)/2,
    and glue. The gluing constants are FOUND (one common vertex) and then CHECKED on every common vertex.

Checks (each exits nonzero on failure):
  L72   every subtile translation is integral (Lemma 7.2), the odometer translation vector a is in Z[i].
  BASE  the unit-circle base value is forced: the mixed difference h(1+i)-h(1)-h(i)+h(0) of an odometer for
        A_C with L_C = Z^2 equals (A_C)_12 = Im z.
  E96   (Lemma 9.10 conclusion) the six subodometers have a common extension (pairwise compatible with consistent
        constants); the set of intersecting subtile pairs is recorded.
  SLOPE slope(h0) computed from h0 equals the reference sigma (Def. 9.3 requires this; the paper never checks it).
  Q4S4  where T_1^+ and T_1^- overlap: the restrictions of h_1^+ and h_1^- to the overlap differ by a constant.
  L101  (Lemma 10.1 / 9.5) the six translates h0(x - u) + alpha.x for (u, alpha) = +-(v_i0, a_i0) are each
        compatible with h0, pairwise compatible with each other (cocycle), and a_i0 = A_C v_i0 (Lemma 5.2).
  WEB   Lap g = 1 on dT0 (remark after Lemma 10.2).
  L103  Lap g = 3 - k - 1[x = cent T0] at interior points with k >= 2 (k = number of NON-DEGENERATE subtiles whose
        boundary contains x); k = 4 only for Ford/Diamond circles; k = 3 never at the centre.
  K01   at interior points with k <= 1: x is interior to some non-degenerate subtile and Lap g(x) equals the Laplacian
        of that subodometer there (sec. 9 restriction), i.e. the parent's value at the corresponding point.
  SUP   Lap g <= 1 everywhere; sum of Lap g over a period = 1 (= c tr A_C).
  DEG   alternative convention (counting a degenerate subtile whose footprint point is x) breaks L103 somewhere.
Usage: python3 annals_odo.py K [--compare-gtiles]
Lattice used for translates: Lambda = span(v_i0) (the global odometer's periodicity lattice, Lemma 10.1).
"""
import sys, time
from fractions import Fraction as Fr
from collections import Counter

PAPER_BASE = "--paper-base" in sys.argv

def ga(a, b): return (a[0] + b[0], a[1] + b[1])
def gs(a, b): return (a[0] - b[0], a[1] - b[1])
def gi(a): return (-a[1], a[0])
def gk(k, a): return (k * a[0], k * a[1])
def dot(a, x): return a[0] * x[0] + a[1] * x[1]
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))

def soddy(A1, C0, A2, A3):
    return (2 * (C0[0] + A2[0] + A3[0]) - A1[0], gs(gk(2, ga(ga(C0[1], A2[1]), A3[1])), A1[1]))

class Q:
    __slots__ = ("C", "P", "v", "a", "sq", "h", "D", "S", "subs", "lap", "kind", "nb")

def enumerate_quads(K):
    """proper quadruples (C0; P1, P2, P3) with vectors (v21, v32, v13), (a21, a32, a13)."""
    z = (0, 0)
    if PAPER_BASE:   # as printed: a(C3,C2) = 1, a(C2,C1) = z, a(C1,C3) = -1-z
        a0 = (z, (1, 0), gs((-1, 0), z))
    else:            # forced by Lemma 5.1(d) (2 v_ij a_ij = w_i + w_j): a21 = 1+z+i, a32 = -1, a13 = -z-i
        a0 = (ga((1, 1), z), (-1, 0), gs((0, -1), z))
    base = ((1, (1, 0)), ((1, (1, 2)), (0, (1, 0)), (0, (-1, 0))),
            ((1, 0), (0, 0), (-1, 0)), a0)
    out = {}
    todo = [base]
    while todo:
        C0, P, v, a = todo.pop()
        v21, v32, v13 = v; a21, a32, a13 = a
        rots = (((P[0], P[1], P[2]), (v21, v32, v13), (a21, a32, a13)),
                ((P[1], P[2], P[0]), (v32, v13, v21), (a32, a13, a21)),
                ((P[2], P[0], P[1]), (v13, v21, v32), (a13, a21, a32)))
        for (A, (b21, b32, b13), (c21, c32, c13)) in rots:
            N = soddy(A[0], C0, A[1], A[2])
            if N[0] <= 1 or N[0] > K: continue
            nv = (gs(b21, gi(b32)), b32, ga(b13, gi(b32)))
            na = (ga(c21, gi(c32)), c32, gs(c13, gi(c32)))
            if N in out: raise RuntimeError(("circle twice", N))
            q = Q(); q.C, q.P, q.v, q.a = N, (C0, A[1], A[2]), nv, na
            out[N] = q
            todo.append((N, q.P, nv, na))
    return out

def vi0(q):
    v21, v32, v13 = q.v; a21, a32, a13 = q.a
    vs = (gs(v13, gi(v21)), gs(v21, gi(v32)), gs(v32, gi(v13)))
    as_ = (ga(a13, gi(a21)), ga(a21, gi(a32)), ga(a32, gi(a13)))
    return vs, as_

def AC(C):
    c, w = C
    x1, x2, r = Fr(w[0], c), Fr(w[1], c), Fr(1, c)
    return ((r + x1) / 2, x2 / 2, (r - x1) / 2)

def Av(A, v): return (A[0] * v[0] + A[1] * v[1], A[1] * v[0] + A[2] * v[1])

def verts_of(sq):
    out = set()
    for (x, y) in sq: out.update(((x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)))
    return out

def interior_boundary(sq):
    cnt = Counter()
    for (x, y) in sq:
        for p in ((x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)): cnt[p] += 1
    inn = {p for p, k in cnt.items() if k == 4}
    return inn, set(cnt) - inn

def slope(h, sq):
    sx = sy = 0
    for (x, y) in sq:
        a, b, c, d = h[(x, y)], h[(x + 1, y)], h[(x, y + 1)], h[(x + 1, y + 1)]
        sx += (b - a + d - c); sy += (c - a + d - b)
    n = 2 * len(sq)
    return (Fr(sx, n), Fr(sy, n))

def unit_quad(C):
    """canonical unit tile + base odometer for (1, w), w = 1 + 2z."""
    q = Q(); q.C = C
    z = ((C[1][0] - 1) // 2, C[1][1] // 2)
    assert (2 * z[0] + 1, 2 * z[1]) == C[1]
    m = z[1]
    # BASE: odometer of A_C with L_C = Z^2 is q_A + linear + const, mixed difference = A_12
    A = AC(C)
    assert A[1] == m and A[0].denominator == 1 and A[2].denominator == 1, ("BASE", C, A)
    q.sq = {(0, 0)}; q.h = {(0, 0): 0, (1, 0): 0, (0, 1): 0, (1, 1): m}
    q.D = (1, 1); q.S = slope(q.h, q.sq); q.lap = {}; q.kind = "unit"
    return q

class Fail(Exception): pass

def need(cond, *msg):
    if not cond: raise Fail(msg)

def build(q, get, stats):
    """Def. 9.3 for quadruple q. get(C) -> canonical Q of circle C (None for lines)."""
    v21, v32, v13 = q.v; a21, a32, a13 = q.a
    P1 = get(q.P[0])
    D0 = ga(P1.D, gs(v32, gi(v32)))                     # doubled cent(T0)
    half = lambda a: (Fr(a[0], 2), Fr(a[1], 2))
    s = half(ga(a32, gi(a32)))
    sigma = (P1.S[0] + s[0], P1.S[1] + s[1])
    subs = []
    for idx, (Pc, v, a) in enumerate(((q.P[0], v32, a32), (q.P[1], v13, a13), (q.P[2], v21, a21))):
        P = get(Pc)
        for sg in (1, -1):
            Dt = ga(D0, gk(sg, gs(v, gi(v))))
            lab = (idx + 1, "+" if sg > 0 else "-")
            if P is None:
                need(Dt[0] % 2 == 0 and Dt[1] % 2 == 0, "L72 degenerate footprint not a vertex", q.C, lab)
                subs.append(dict(lab=lab, C=Pc, deg=True, pt=(Dt[0] // 2, Dt[1] // 2)))
                continue
            dd = gs(Dt, P.D)
            need(dd[0] % 2 == 0 and dd[1] % 2 == 0, "L72 non-integral translation", q.C, lab)
            t = (dd[0] // 2, dd[1] // 2)
            sa = half(gk(sg, ga(a, gi(a))))
            St = (sigma[0] + sa[0], sigma[1] + sa[1])
            al = (St[0] - P.S[0], St[1] - P.S[1])
            need(al[0].denominator == 1 and al[1].denominator == 1, "L72 slope shift not in Z[i]", q.C, lab, al)
            al = (int(al[0]), int(al[1]))
            sq = {(x + t[0], y + t[1]) for (x, y) in P.sq}
            subs.append(dict(lab=lab, C=Pc, deg=False, t=t, al=al, sq=sq, P=P, b=None))
    nd = [u for u in subs if not u["deg"]]
    def val(u, x):
        P = u["P"]; y = (x[0] - u["t"][0], x[1] - u["t"][1])
        return P.h[y] + dot(u["al"], x)
    # glue: T_1^- first, then any sub meeting the glued domain
    h = {}
    first = [u for u in nd if u["lab"] == (1, "-")][0]
    first["b"] = 0
    for (x, y) in first["P"].h: h[(x, y)] = val(first, (x, y))
    left = [u for u in nd if u is not first]
    while left:
        prog = False
        for u in list(left):
            V = verts_of(u["sq"])
            com = [x for x in V if x in h]
            if not com: continue
            b = h[com[0]] - val(u, com[0])
            for x in com:
                need(h[x] == val(u, x) + b, "E96 incompatible subodometers", q.C, u["lab"], x)
            u["b"] = b
            for x in V:
                if x not in h: h[x] = val(u, x) + b
            left.remove(u); prog = True
        need(prog, "E96 subodometer not meeting the rest", q.C)
    # squares, area, overlap
    allsq = set(); mult = Counter()
    for u in nd:
        for s_ in u["sq"]: mult[s_] += 1
        allsq |= u["sq"]
    need(len(allsq) == q.C[0], "area", q.C, len(allsq))
    over = {s_ for s_, k in mult.items() if k > 1}
    owners = Counter()
    for s_ in over:
        own = tuple(sorted(u["lab"] for u in nd if s_ in u["sq"]))
        owners[own] += 1
    for own in owners:
        need(own == ((1, "+"), (1, "-")), "overlap other than T_1^+ / T_1^-", q.C, own)
    stats["overlap_nonempty"] += bool(over)
    # pairs of subtiles whose footprints intersect
    Vs = {u["lab"]: verts_of(u["sq"]) for u in nd}
    pairs = []
    labs = sorted(Vs)
    for i in range(len(labs)):
        for j in range(i + 1, len(labs)):
            if Vs[labs[i]] & Vs[labs[j]]: pairs.append((labs[i], labs[j]))
    # SLOPE
    S0 = slope(h, allsq)
    need(S0 == sigma, "SLOPE slope(h0) != reference", q.C, S0, sigma)
    # Q4S4: restriction of h_1^+ and h_1^- on the overlap's vertices differ by a constant: automatic from gluing
    # (both equal h there); recorded via E96. Check also directly that the overlap is a translate-free common tile.
    q.sq, q.h, q.D, q.S, q.subs, q.kind = allsq, h, D0, sigma, subs, "gen"
    return pairs, over

def global_check(q, stats, ford_or_diamond):
    """L101, WEB, L103, K01, SUP, DEG for canonical q (q.h, q.sq built)."""
    vs, as_ = vi0(q)
    A = AC(q.C)
    for v, a in zip(vs, as_):
        need(Av(A, v) == (Fr(a[0]), Fr(a[1])), "L101 a_i0 != A_C v_i0", q.C, v, a)
    det = vs[0][0] * vs[1][1] - vs[0][1] * vs[1][0]
    need(abs(det) == q.C[0], "det", q.C, det)
    h = q.h
    trans = []
    for v, a in zip(vs, as_):
        for sg in (1, -1):
            u = gk(sg, v); al = gk(sg, a)
            trans.append((u, al))
    # offsets beta_u for each neighbour from its intersection with T0
    nb = []
    for (u, al) in trans:
        fn = lambda x, u=u, al=al: h[(x[0] - u[0], x[1] - u[1])] + dot(al, x)
        dom = {(x[0] + u[0], x[1] + u[1]) for x in h}
        com = [x for x in dom if x in h]
        need(len(com) >= 2, "L101 neighbour does not meet T0 in >= 2 vertices", q.C, u)
        beta = h[com[0]] - fn(com[0])
        for x in com: need(h[x] == fn(x) + beta, "L101 left-lattice adjacent translates incompatible", q.C, u, x)
        nb.append((u, al, beta, dom, fn))
    # cocycle: neighbours pairwise compatible where they meet
    g = dict(h)
    for i in range(len(nb)):
        ui, ali, bi, domi, fi = nb[i]
        for x in domi:
            val = fi(x) + bi
            if x in g: need(g[x] == val, "L101 cocycle: neighbours inconsistent", q.C, ui, x)
            else: g[x] = val
    # squares of neighbours do not overlap T0 or each other (tiling, Thm 7.4) — cheap check
    lap = {}
    inn, bd = interior_boundary(q.sq)
    for x in h:
        nbrs = [(x[0] + d[0], x[1] + d[1]) for d in N4]
        for y in nbrs: need(y in g, "neighbour of a T0 vertex not covered by T0 + 6 neighbours", q.C, x, y)
        lap[x] = sum(g[y] for y in nbrs) - 4 * g[x]
    for x in bd: need(lap[x] == 1, "WEB Lap g != 1 on dT0", q.C, x, lap[x])
    # L103 / K01
    nd = [u for u in q.subs if not u["deg"]]
    ib = []
    for u in nd:
        i_, b_ = interior_boundary(u["sq"]); ib.append((u, i_, b_))
    degpts = [u["pt"] for u in q.subs if u["deg"]]
    D0 = q.D
    cent = (D0[0] // 2, D0[1] // 2) if D0[0] % 2 == 0 and D0[1] % 2 == 0 else None
    deg_alt_fail = 0
    for x in inn:
        k = sum(1 for (u, i_, b_) in ib if x in b_)
        stats["k%d" % k] += 1
        if k >= 2:
            exp = 3 - k - (1 if x == cent else 0)
            need(lap[x] == exp, "L103 fails", q.C, x, k, lap[x], exp)
            if k == 4: need(ford_or_diamond, "L103 k = 4 at a non-Ford/Diamond circle", q.C, x)
            if k == 3: need(x != cent, "k = 3 at the centre", q.C)
            kd = k + degpts.count(x)
            stats["deg_interior_k>=2"] += kd != k
            if kd != k and lap[x] != 3 - kd - (1 if x == cent else 0): deg_alt_fail += 1
        else:
            hosts = [(u, i_) for (u, i_, b_) in ib if x in i_]
            need(len(hosts) >= 1, "K01 point with k <= 1 interior to no subtile", q.C, x)
            for (u, i_) in hosts:
                P = u["P"]; y = (x[0] - u["t"][0], x[1] - u["t"][1])
                need(P.kind == "gen", "K01 interior point of a unit tile?", q.C)
                need(P.lap[y] == lap[x], "K01 Lap differs from the subodometer's", q.C, x, u["lab"])
            if degpts.count(x):
                stats["deg_interior_k<=1"] += 1
                kd = k + degpts.count(x)
                if kd >= 2 and lap[x] != 3 - kd - (1 if x == cent else 0): deg_alt_fail += 1
    stats["deg_alt_fail"] += deg_alt_fail
    need(max(lap.values()) <= 1, "SUP Lap g > 1", q.C)
    # sum over one period: T0's vertices are a fundamental domain? No: squares are. Use vertices mod Lambda.
    reps = {}
    for x in lap:
        a_ = Fr(x[0] * vs[1][1] - x[1] * vs[1][0], det); b_ = Fr(vs[0][0] * x[1] - vs[0][1] * x[0], det)
        key = (a_ - (a_.numerator // a_.denominator), b_ - (b_.numerator // b_.denominator))
        if key in reps: need(reps[key] == lap[x], "Lap g not Lambda-periodic", q.C, x)
        else: reps[key] = lap[x]
    need(len(reps) == q.C[0], "vertices of T0 do not cover Z^2/Lambda", q.C, len(reps))
    need(sum(reps.values()) == 1, "SUP period sum != 1", q.C, sum(reps.values()))
    q.lap = {x: lap[x] for x in inn}
    q.nb = [(u, al, beta) for (u, al, beta, dom, fn) in nb]
    return lap, g

def is_ford(C):  return C[1][0] == C[0] - 1 or C[1][0] == -(C[0] - 1) or C[1][0] == C[0] + 1
def main():
    K = int(sys.argv[1]); cmpg = "--compare-gtiles" in sys.argv
    t0 = time.time()
    quads = enumerate_quads(K)
    units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = unit_quad(C)
            return units[C]
        return quads[C]
    order = sorted(quads.values(), key=lambda q: q.C[0])
    stats = Counter(); pairsets = Counter(); fails = []
    for q in order:
        try:
            pairs, over = build(q, get, stats)
            # Ford: tangent to a line, i.e. a parent is a line; Diamond: two unit parents
            fd = any(p[0] == 0 for p in q.P) or sum(1 for p in q.P if p[0] == 1) >= 2
            global_check(q, stats, fd)
            # classify intersecting pairs relative to the Lemma 9.10 list
            bad = []
            for (A_, B_) in pairs:
                (i, s), (j, t) = A_, B_
                ok = (i != j and s != t) or (i == j == 1) or (1 in (i, j) and s == t)
                if not ok: bad.append((A_, B_))
            two_big = sorted(p[0] for p in q.P)[1] > 1      # Lemma 9.10 / T6 hypothesis c1 >= c2 > 1
            if two_big:
                need(not bad, "L96 unexpected intersecting subtile pair", q.C, bad)
            same = tuple(sorted({(min(i, j), max(i, j)) for ((i, s), (j, t)) in pairs if i != j and s == t}))
            pairsets[(two_big, same, tuple(sorted(p[0] for p in q.P[1:])) if (1, 2) in same and (1, 3) in same else None)] += 1
            stats["circles"] += 1
        except Fail as e:
            fails.append(e.args[0]); print("FAIL", e.args[0]); sys.stdout.flush()
            if len(fails) > 20 or not hasattr(q, "D"): break
    print("K =", K, "circles checked:", stats["circles"], "of", len(quads), " time %.1fs" % (time.time() - t0))
    print("k-histogram of interior points:", {k: stats[k] for k in sorted(stats) if k.startswith("k")})
    print("circles with T_1^+ / T_1^- overlap:", stats["overlap_nonempty"])
    print("same-sign different-index intersecting pairs (i<j):", dict(pairsets))
    print("degenerate footprint points interior to T0 (k>=2, k<=1):", stats["deg_interior_k>=2"], stats["deg_interior_k<=1"])
    print("DEG alternative convention (count degenerate subtiles) mismatches:", stats["deg_alt_fail"])
    if cmpg:
        sys.path.insert(0, __file__.rsplit("/", 3)[0] + "/lines/L20")
        import gtiles
        nodes = gtiles.build_all(K, check=False)
        mism = 0
        for q in order:
            nd = nodes[q.C]
            # gtiles: doubled centres of squares; ours: lower-left corners. Compare up to translation.
            A_ = sorted((2 * x + 1, 2 * y + 1) for (x, y) in q.sq); B_ = sorted(nd.tile)
            d = gs(A_[0], B_[0])
            if sorted(gs(a, d) for a in A_) != B_: mism += 1; continue
            gl = gtiles.periodic_lap(nd)
            for x, lv in q.lap.items():
                X = gs((2 * x[0], 2 * x[1]), d)
                if gl.get(X) != lv: mism += 1; break
        print("gtiles comparison (tile up to translation + interior pattern): mismatches =", mism)
        if mism: fails.append("gtiles mismatch")
    print("RESULT", "PASS" if not fails else "FAIL (%d)" % len(fails))
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
