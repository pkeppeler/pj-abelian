"""R27 (referee_28) item 5: independent check of FD-ID (L23 REPORT 11.26). Own code; imports nothing from the project.
Usage: python3 -I r28_fdid_indep.py K [--periods a,b] [--mutant NAME]

1. Forest (Annals sec. 5), built from scratch:
   - base quadruples ((1, 1+2z), (1, 1+2z+2i), (0, 1), (0, -1)), z = n i, for every period n in the build range;
     v21 = 1, v32 = 0, v13 = -1 (as printed; checked against Lemma 5.1(d) v^2 = c_j w_i - c_i w_j);
   - the base a-data are NOT copied: a21, a13 are DERIVED from Lemma 5.1(d) (2 v a = w_i + w_j), and a32 from the
     sum rule (Lemma 5.1(a)) -- since the printed ones violate 5.1(d) (L23 REPORT sec. 2);
   - successor rule as printed (v21 - i v32, v13 + i v32, a21 + i a32, a13 - i a32);
   - every generated pair with v != 0 is checked against Lemma 5.1(d) (v^2 and 2 v a), and a_i0 = A_C v_i0.
2. Def. 9.3 tile odometers built from scratch, by curvature, ONLY for circles whose hierarchy is Ford/Diamond/unit/line.
   Unit base: m = Im z = (A_C)_12 (corrected; the printed Im(z)/2 is mutant "unit_half").
   Pieces placed by centroid offsets s(v_kj - i v_kj)/2, slopes s(a_kj + i a_kj)/2; gluing constants found and checked
   on every shared vertex; slope(h0) recomputed and required to equal the reference; area = c; line footprints are
   lattice points of T0.
3. Sec. 4 functions from scratch: Lemma 4.1 by its recursion (all prescriptions checked consistent), Lemma 4.5's
   closed form on T_k; sec. 4 pieces: Ford E1..E4 (+ line footprints (q1,0), (q2,q)), Diamond D_lo, D_hi, 4 units.
4. PRESCRIPTIVE FD-ID test for every Ford/Diamond circle C of the evaluation periods. Class, C*, R, H are predicted
   from the geometry of C alone (centre, period n):
     left-line Ford         : C* = C,        R = id,  H = 0
     left-line Ford, alt.   : C* = C - 2ci n (period-0 copy), R = id, H = n J      (the J part)
     right-line Ford        : C* = rho C,    R = rot, H = H_rho                    (rot = +-90, both tried; must be one)
     Diamond, x < 1, per. n : C* = D_k,      R = id,  H = n J
     Diamond, x > 1, per. n : C* = D_k,      R = rot, H = H_rho + n J
   Required, on T_C's vertices: h_C(R x + t) - g*(x) - Q_H(R x + t) is affine with INTEGER gradient (Q_H integer).
   Subodometer clause: the multiset {(piece circle, piece squares or footprint)} of h_C equals the image of the sec. 4
   pieces, circles mapped by the class map (id / rho / shift / both), squares by x -> R x + t.
   Label clause: for every piece, its Def. 9.3 label (slot circle, sign) equals the label of the corresponding piece of
   C*'s OWN Def. 9.3 build (sec. 9 labels are transported with their signs), when C* is in the build.
5. Also checked: the classification by parents (line parent = Ford; two unit parents, no line = Diamond) agrees with
   the geometric one (w1 in {1, 2c-1}; Im centre odd), and every FD circle gets exactly one class.
Mutants (each must make RESULT FAIL; the count of failing circles is printed):
   H0        rho classes with H = 0 (affine only)             Htr      rho classes with H = H_rho + I (trace 2)
   refl      rho classes with a reflection instead of rot   wrongp   left Ford with g*_{p+q... } replaced by g*_{-p,q}
   noJ       Diamond period n != 0 with H = 0 (J dropped)    unit_half  unit base m = Im(z)/2
   paperbase base a-data as printed (a32 = 1, a21 = z, a13 = -1-z)
   wrongsign R forced to the other sign (180 for base / J, +90 for rho): values and pieces still pass (Lemma 9.5's
             central symmetry), so only the label clause can catch it.
   swaplab   (recorded VACUOUS: swapping every sign is the same as choosing -R, which the search then picks)
"""
import sys
from fractions import Fraction as F
from collections import Counter, defaultdict

K = int(sys.argv[1])
MUT = sys.argv[sys.argv.index("--mutant") + 1] if "--mutant" in sys.argv else None
PER = (-1, 1)
if "--periods" in sys.argv:
    a_, b_ = sys.argv[sys.argv.index("--periods") + 1].split(","); PER = (int(a_), int(b_))
EVAL = range(PER[0], PER[1] + 1)
BUILD = range(PER[0] - 2, PER[1] + 3)          # rho and the shifts move circles between periods

def add(a, b): return (a[0] + b[0], a[1] + b[1])
def sub(a, b): return (a[0] - b[0], a[1] - b[1])
def mul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def sc(k, a): return (k * a[0], k * a[1])
def iz(a): return (-a[1], a[0])
I_ = (0, 1)

class Bad(Exception): pass
def need(c, *m):
    if not c: raise Bad(m)

# ---------- 1. forest ----------
def AC(C):
    c, (w1, w2) = C
    return (F(1 + w1, 2 * c), F(w2, 2 * c), F(1 - w1, 2 * c))
def Av(A, v): return (A[0] * v[0] + A[1] * v[1], A[1] * v[0] + A[2] * v[1])
def cdiv(a, b):                     # exact complex division of Fractions
    d = b[0] * b[0] + b[1] * b[1]
    n = mul(a, (b[0], -b[1]))
    return (F(n[0], d), F(n[1], d))
def check51d(Ci, Cj, v, a):
    """Lemma 5.1(d) for the ordered pair (Ci, Cj): v^2 = c_j w_i - c_i w_j, 2 v a = w_i + w_j (v != 0)."""
    (ci, wi), (cj, wj) = Ci, Cj
    need(mul(v, v) == sub(sc(cj, wi), sc(ci, wj)), "5.1(d) v^2", Ci, Cj, v)
    if v != (0, 0): need(sc(2, mul(v, a)) == add(wi, wj), "5.1(d) 2va", Ci, Cj, v, a)

def soddy(C0, A1, A2, A3):
    return (2 * (C0[0] + A2[0] + A3[0]) - A1[0], sub(sc(2, add(add(C0[1], A2[1]), A3[1])), A1[1]))

def forest(K):
    quads = {}
    todo = []
    for n in BUILD:
        z = (0, n)
        C0 = (1, add((1, 0), sc(2, z))); C1 = (1, add(C0[1], (0, 2))); C2 = (0, (1, 0)); C3 = (0, (-1, 0))
        v21, v32, v13 = (1, 0), (0, 0), (-1, 0)
        if MUT == "paperbase":
            a21, a32, a13 = z, (1, 0), sub((-1, 0), z)
        else:
            a21 = cdiv(add(C2[1], C1[1]), sc(2, v21)); a13 = cdiv(add(C1[1], C3[1]), sc(2, v13))
            need(a21[0].denominator == 1 and a21[1].denominator == 1 and a13[0].denominator == 1, "base a not integral")
            a21 = (int(a21[0]), int(a21[1])); a13 = (int(a13[0]), int(a13[1]))
            a32 = sc(-1, add(a21, a13))
        for (Ci, Cj, v) in ((C2, C1, v21), (C3, C2, v32), (C1, C3, v13)):
            need(mul(v, v) == sub(sc(Cj[0], Ci[1]), sc(Ci[0], Cj[1])), "base v^2", Ci, Cj)
        todo.append((C0, (C1, C2, C3), (v21, v32, v13), (a21, a32, a13)))
    while todo:
        C0, P, v, a = todo.pop()
        for r in range(3):
            Pr = P[r:] + P[:r]
            vv = (v, (v[1], v[2], v[0]), (v[2], v[0], v[1]))[r]
            aa = (a, (a[1], a[2], a[0]), (a[2], a[0], a[1]))[r]
            N = soddy(C0, Pr[0], Pr[1], Pr[2])
            if N[0] <= 1 or N[0] > K: continue
            n = (N[1][1] // (2 * N[0])) if N[0] else 0
            b21, b32, b13 = vv; c21, c32, c13 = aa
            nv = (sub(b21, iz(b32)), b32, add(b13, iz(b32)))
            na = (add(c21, iz(c32)), c32, sub(c13, iz(c32)))
            nP = (C0, Pr[1], Pr[2])
            need(N not in quads, "circle twice", N)
            quads[N] = (nP, nv, na)
            todo.append((N, nP, nv, na))
    return quads

def vi0(nP, v, a):
    """(v_i0, a_i0) for i = 1, 2, 3 by Lemma 5.1(b) rotations: v10 = v13 - i v21, v20 = v21 - i v32, v30 = v32 - i v13."""
    v21, v32, v13 = v; a21, a32, a13 = a
    return [(sub(v13, iz(v21)), add(a13, iz(a21))), (sub(v21, iz(v32)), add(a21, iz(a32))), (sub(v32, iz(v13)), add(a32, iz(a13)))]

def check_quad(N, nP, v, a):
    v21, v32, v13 = v; a21, a32, a13 = a
    P1, P2, P3 = nP
    for (Ci, Cj, vv, aa) in ((P2, P1, v21, a21), (P3, P2, v32, a32), (P1, P3, v13, a13)):
        check51d(Ci, Cj, vv, aa)
    A = AC(N)
    for (vv, aa), Pi in zip(vi0(nP, v, a), nP):
        check51d(Pi, N, vv, aa)
        need(Av(A, vv) == aa, "a_i0 != A v_i0", N)

# ---------- 2. Def. 9.3 ----------
class T: pass
def verts(sq):
    out = set()
    for (x, y) in sq: out |= {(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)}
    return out
def slope(h, sq):
    sx = sy = 0
    for (x, y) in sq:
        a, b, c, d = h[(x, y)], h[(x + 1, y)], h[(x, y + 1)], h[(x + 1, y + 1)]
        sx += b - a + d - c; sy += c - a + d - b
    return (F(sx, 2 * len(sq)), F(sy, 2 * len(sq)))
def cent(sq):
    n = len(sq)
    return (F(sum(2 * x + 1 for x, y in sq), 2 * n), F(sum(2 * y + 1 for x, y in sq), 2 * n))

def unit_tile(C):
    t = T(); t.C = C
    zi = F(C[1][1], 2)
    m = zi / 2 if MUT == "unit_half" else zi
    t.sq = {(0, 0)}; t.h = {(0, 0): 0, (1, 0): 0, (0, 1): 0, (1, 1): m}
    t.cent = cent(t.sq); t.slope = slope(t.h, t.sq); t.pieces = []
    return t

def build(N, nP, v, a, get):
    v21, v32, v13 = v; a21, a32, a13 = a
    slots = ((nP[0], v32, a32), (nP[1], v13, a13), (nP[2], v21, a21))
    ref = None; pcs = []; c0 = None
    offs = []
    for idx, (Pc, vv, aa) in enumerate(slots):
        off_c = (F(vv[0] + vv[1], 2), F(vv[1] - vv[0], 2))         # (v - i v)/2
        off_s = (F(aa[0] - aa[1], 2), F(aa[1] + aa[0], 2))         # (a + i a)/2
        for s in (1, -1):
            offs.append(((idx + 1, s), Pc, (s * off_c[0], s * off_c[1]), (s * off_s[0], s * off_s[1])))
    # cent(T0): chosen so that the first non-degenerate piece is untranslated (any choice differs by a translation)
    for lab, Pc, oc, os_ in offs:
        if Pc[0] > 0:
            c0 = sub(get(Pc).cent, oc); break
    for lab, Pc, oc, os_ in offs:
        ac = add(c0, oc)                                             # absolute centroid of the piece
        if Pc[0] == 0:
            need(ac[0].denominator == 1 and ac[1].denominator == 1, "line footprint not a vertex", N, lab)
            pcs.append(dict(lab=lab, C=Pc, deg=True, pt=(int(ac[0]), int(ac[1]))))
            continue
        P = get(Pc)
        tt = sub(ac, P.cent)
        need(tt[0].denominator == 1 and tt[1].denominator == 1, "non-integral translation", N, lab)
        tt = (int(tt[0]), int(tt[1]))
        if ref is None:
            ref = sub(P.slope, os_)                                  # reference slope sigma (alpha = 0 for this piece)
        al = sub(add(ref, os_), P.slope)
        need(al[0].denominator == 1 and al[1].denominator == 1, "slope shift not integral", N, lab)
        al = (int(al[0]), int(al[1]))
        pcs.append(dict(lab=lab, C=Pc, deg=False, P=P, t=tt, al=al,
                        sq={(x + tt[0], y + tt[1]) for (x, y) in P.sq}))
    nd = [p for p in pcs if not p["deg"]]
    val = lambda p, x: p["P"].h[(x[0] - p["t"][0], x[1] - p["t"][1])] + p["al"][0] * x[0] + p["al"][1] * x[1]
    h = {}; done = [nd[0]]
    for x in verts(nd[0]["sq"]): h[x] = val(nd[0], x)
    left = nd[1:]
    while left:
        prog = False
        for p in list(left):
            V = verts(p["sq"]); com = [x for x in V if x in h]
            if not com: continue
            b = h[com[0]] - val(p, com[0])
            for x in com: need(h[x] == val(p, x) + b, "incompatible pieces", N, p["lab"])
            for x in V: h.setdefault(x, val(p, x) + b)
            left.remove(p); prog = True
        need(prog, "disconnected pieces", N)
    sq = set().union(*[p["sq"] for p in nd])
    need(len(sq) == N[0], "area", N, len(sq))
    need(slope(h, sq) == ref, "slope(h0) != reference", N)
    need(cent(sq) == c0, "centroid", N)
    for p in pcs:
        if p["deg"]: need(p["pt"] in h, "footprint outside T0", N, p["lab"])
    t = T(); t.C = N; t.sq = sq; t.h = h; t.cent = cent(sq); t.slope = ref; t.pieces = pcs
    return t

# ---------- 3. sec. 4 ----------
def egcd_inv(a, m):
    return pow(a % m, -1, m)
def ford_parents(p, q):
    # p1 q - q1 p = 1, 0 <= q1 < q ; p2 q - q2 p = -1, 0 < q2 <= q
    q1 = (-egcd_inv(p, q)) % q if q > 1 else 0
    p1 = (1 + q1 * p) // q
    need(p1 * q - q1 * p == 1, "ford p1")
    q2 = q - q1; p2 = p - p1
    need(p2 * q - q2 * p == -1 and 0 < q2 <= q, "ford p2")
    return (p1, q1), (p2, q2)
G41 = {}
def g41(p, q):
    """Lemma 4.1 on [0,q]^2, by its recursion; every point's prescriptions must agree."""
    if (p, q) in G41: return G41[(p, q)]
    if q == 1:
        g = {(x, y): x * (x - 1) // 2 + p * x * y for x in (0, 1) for y in (0, 1)}
        G41[(p, q)] = g; return g
    (p1, q1), (p2, q2) = ford_parents(p, q)
    g1, g2 = g41(p1, q1), g41(p2, q2)
    pre = defaultdict(set)
    for x in range(q + 1):
        for y in range(q + 1):
            if not (2 <= x <= q - 2 and 2 <= y <= q - 2): pre[(x, y)].add(-((-p * x * y) // q))
    for (x, y), u in g1.items():
        pre[(x, y)].add(u)
        X = (x + q2, y + q2); pre[X].add(u + p2 * (X[0] + X[1]) - p2 * q2 + 1)
    for (x, y), u in g2.items():
        X = (x + q1, y); pre[X].add(u + p1 * X[1])
        X = (x, y + q1); pre[X].add(u + p1 * X[0])
    need(len(pre) == (q + 1) ** 2 and all(len(s) == 1 for s in pre.values()), "Lemma 4.1 inconsistent", p, q)
    g = {x: next(iter(s)) for x, s in pre.items()}
    G41[(p, q)] = g; return g
def box(a, b, c, d): return {(x, y) for x in range(a, b) for y in range(c, d)}   # squares of [a,b]x[c,d]
def ford_star(p, q):
    """(g on the tile's vertices, tile squares, pieces [(circle, squares) or (line, point)])"""
    g = g41(p, q); sq = box(0, q, 0, q)
    if q == 1: return g, sq, None
    (p1, q1), (p2, q2) = ford_parents(p, q)
    C1 = (q1 * q1, (1, 2 * p1 * q1)); C2 = (q2 * q2, (1, 2 * p2 * q2))
    pcs = [(C1, frozenset(box(0, q1, 0, q1))), (C1, frozenset(box(q2, q, q2, q))),
           (C2, frozenset(box(q1, q, 0, q2))), (C2, frozenset(box(0, q2, q1, q)))]
    lines = [(q1, 0), (q2, q)]
    return g, sq, (pcs, lines)
def inTk(x, k): return max(abs(x[0]), abs(x[1] - k), abs(x[0]) + abs(x[1] - k) - 1) <= k
def Tk_sq(k): return {(x, y) for x in range(-k - 1, k + 1) for y in range(-1, 2 * k + 1)
                     if all(inTk(p, k) for p in ((x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)))}
def diamond_star(k):
    sq = Tk_sq(k); need(len(sq) == 2 * k * (k + 1), "T_k area", k)
    V = verts(sq); need(V == {x for x in V if inTk(x, k)}, "T_k verts")
    g = {x: abs(x[0]) * (abs(x[0]) - 1) // 2 - ((x[0] - x[1]) ** 2) // 4 for x in V}
    Dk1 = (2 * (k - 1) * k, (2 * (k - 1) ** 2 - 1, 2 * (k - 1) * k))
    lo = frozenset(Tk_sq(k - 1)); hi = frozenset((x, y + 2) for (x, y) in Tk_sq(k - 1))   # centres (0, k -+ 1)
    U1, U0 = (1, (1, 2)), (1, (1, 0))
    pcs = [(Dk1, lo), (Dk1, hi), (U1, frozenset({(k - 1, k)})), (U1, frozenset({(-k, k - 1)})),
           (U0, frozenset({(k - 1, k - 1)})), (U0, frozenset({(-k, k)}))]
    need(set().union(*[s for _, s in pcs]) == sq, "diamond union lemma", k)
    return g, sq, (pcs, [])

# ---------- 4. maps ----------
ROT = {"id": lambda x: x, "180": lambda x: (-x[0], -x[1]), "+90": lambda x: (-x[1], x[0]), "-90": lambda x: (x[1], -x[0]), "swap": lambda x: (x[1], x[0])}
def map_sq(R, s):
    pts = [R(p) for p in ((s[0], s[1]), (s[0] + 1, s[1]), (s[0], s[1] + 1), (s[0] + 1, s[1] + 1))]
    return (min(p[0] for p in pts), min(p[1] for p in pts))
def rho_C(C):
    c, w = C
    return (c, (-w[0], -w[1])) if c == 0 else (c, sub(sc(c, (2, 2)), w))
def shift_C(C, n):
    c, w = C
    return C if c == 0 else (c, add(w, (0, 2 * c * n)))
def QH(H, x): return F(H[0] * x[0] * x[0] + 2 * H[1] * x[0] * x[1] + H[2] * x[1] * x[1] + H[0] * x[0] + H[2] * x[1], 2)
def affine_int(D):
    pts = list(D); o = min(pts)
    gx = D[(o[0] + 1, o[1])] - D[o] if (o[0] + 1, o[1]) in D else None
    # find gradients from any horizontal / vertical edge
    gx = next(D[(x + 1, y)] - D[(x, y)] for (x, y) in pts if (x + 1, y) in D)
    gy = next(D[(x, y + 1)] - D[(x, y)] for (x, y) in pts if (x, y + 1) in D)
    b = D[o] - gx * o[0] - gy * o[1]
    if any(D[p] != gx * p[0] + gy * p[1] + b for p in pts): return None
    if F(gx).denominator != 1 or F(gy).denominator != 1: return None
    return (gx, gy)

def test(hC, gstar, sq_star, pcs_star, Rname, H, Cmap):
    R = ROT[Rname]
    Rsq = {map_sq(R, s) for s in sq_star}
    mh = min(hC.sq); mg = min(Rsq); t = sub(mh, mg)
    if {add(s, t) for s in Rsq} != hC.sq: return "tile"
    if any(QH(H, x).denominator != 1 for x in hC.h): return "Q not integer"
    D = {}
    for x, u in gstar.items():
        y = add(R(x), t)
        if y not in hC.h: return "verts"
        D[y] = hC.h[y] - u - QH(H, y)
    if len(D) != len(hC.h): return "verts"
    if affine_int(D) is None: return "values"
    if pcs_star is not None:
        mine = Counter()
        for p in hC.pieces:
            mine[(p["C"], ("pt", p["pt"]) if p["deg"] else frozenset(p["sq"]))] += 1
        theirs = Counter()
        pcs, lines = pcs_star
        for Cp, s in pcs: theirs[(Cmap(Cp), frozenset(add(map_sq(R, z), t) for z in s))] += 1
        line_mine = sorted(p["pt"] for p in hC.pieces if p["deg"])
        line_theirs = sorted(add(R(z), t) for z in lines)
        nd_mine = Counter({k_: v_ for k_, v_ in mine.items() if not isinstance(k_[1], tuple)})
        if nd_mine != theirs: return "pieces"
        if line_mine != line_theirs: return "line footprints"
    return None

SLOTROT = {}
def label_check(hC, hS, Rname, Cmap, t):
    """sec. 9 labels transported: piece of C* with label L, circle P, squares S  <->  piece of C with label L,
    circle Cmap(P), squares R S + t'. t' = translation between the two Def. 9.3 tiles."""
    R = ROT[Rname]
    Rsq = {map_sq(R, s) for s in hS.sq}; tt = sub(min(hC.sq), min(Rsq))
    if {add(s, tt) for s in Rsq} != hC.sq: return False
    mine = {}
    for p in hC.pieces:
        key = (p["C"], ("pt", p["pt"]) if p["deg"] else frozenset(p["sq"]))
        mine[key] = p["lab"]
    for p in hS.pieces:
        key = (Cmap(p["C"]), ("pt", add(R(p["pt"]), tt)) if p["deg"] else frozenset(add(map_sq(R, z), tt) for z in p["sq"]))
        sgn = p["lab"][1]
        if MUT == "swaplab": sgn = -sgn
        if key not in mine or mine[key][1] != sgn: return False
        if mine[key][0] != p["lab"][0]: SLOTROT[hC.C] = 1     # same circle and sign, slot index rotated
    return True

def main():
    quads = forest(K)
    for N, (nP, v, a) in quads.items(): check_quad(N, nP, v, a)
    tiles = {}
    def get(C):
        if C[0] == 1:
            if C not in tiles: tiles[C] = unit_tile(C)
            return tiles[C]
        return tiles[C]
    def isFD_parents(nP):
        lines = sum(1 for P in nP if P[0] == 0); units = sum(1 for P in nP if P[0] == 1)
        return ("Ford" if lines else ("Diamond" if units >= 2 else None))
    FD = {N for N, (nP, v, a) in quads.items() if isFD_parents(nP)}
    # closed under parents?
    for N in FD:
        for P in quads[N][0]: need(P[0] <= 1 or P in FD or P not in quads, "FD hierarchy not closed", N, P)
    build_fail = Counter()
    skipped = set()
    for N in sorted(FD, key=lambda C: C[0]):
        if any(P[0] > 1 and P not in tiles for P in quads[N][0]):
            skipped.add(N); continue          # a parent lies outside the built periods (build-range boundary)
        try: tiles[N] = build(N, *quads[N], get)
        except Bad as e: build_fail[str(e.args[0][0])] += 1
    if build_fail:
        print("# BUILD FAILURES:", dict(build_fail)); print("# RESULT FAIL"); return False
    st = Counter(); bad = Counter(); rots = Counter(); labs = Counter(); vals = Counter(); geo_ok = True
    for N in sorted(FD, key=lambda C: (C[0], C[1])):
        if N in skipped: continue
        c, (w1, w2) = N
        kind = isFD_parents(quads[N][0])
        geoF = w1 in (1, 2 * c - 1)
        if (kind == "Ford") != geoF: geo_ok = False
        yc = F(w2, c)
        if kind == "Ford":
            n = int(yc // 2)
        else:
            if yc.denominator != 1 or yc % 2 != 1: geo_ok = False
            n = int((yc - 1) // 2)
        if n not in EVAL: continue
        need(N in tiles, "evaluation circle not built (build range too small)", N)
        cases = []
        if kind == "Ford" and w1 == 1:
            q = int(round(c ** 0.5)); need(q * q == c and w2 % (2 * q) == 0, "Ford coords", N); p = w2 // (2 * q)
            cases.append(("Ford left (C* = C)", N, ford_star(p, q), ["id"], (0, 0, 0), lambda C: C, "base"))
            pn = p - n * q
            cases.append(("Ford left, J alt. (C* = period-0 copy)", (c, (1, 2 * pn * q)), ford_star(pn, q), ["id"],
                          (0, n, 0), lambda C: shift_C(C, n), "J"))
        elif kind == "Ford":
            Cs = rho_C(N); q = int(round(c ** 0.5)); p = Cs[1][1] // (2 * q)
            need(Cs[1][0] == 1, "rho Ford", N)
            cases.append(("Ford right (C* = rho C)", Cs, ford_star(p, q), ["+90", "-90"], (1, 1, -1), rho_C, "rho"))
        else:
            ks = [k for k in range(1, 100) if 2 * k * (k + 1) == c]; need(ks, "diamond c", N); k = ks[0]
            Dk = (c, (2 * k * k - 1, 2 * k * (k + 1)))
            if F(w1, c) < 1:
                need(shift_C(Dk, n) == N, "diamond left position", N)
                cases.append(("Diamond x<1 (C* = D_k)", Dk, diamond_star(k), ["id"], (0, n, 0),
                              (lambda m: (lambda C: shift_C(C, m)))(n), "J" if n else "base"))
            else:
                need(shift_C(rho_C(Dk), n) == N, "diamond right position", N)
                cases.append(("Diamond x>1 (C* = D_k)", Dk, diamond_star(k), ["+90", "-90"], (1, 1 + n, -1),
                              (lambda m: (lambda C: shift_C(rho_C(C), m)))(n), "rho"))
        for (cls, Cs, (gs_, sqs, pcs), Rs, H, Cmap, tag) in cases:
            # mutants act on the prediction
            if MUT == "H0" and tag == "rho": H = (0, H[1] - 1, 0)
            if MUT == "Htr" and tag == "rho": H = (H[0] + 1, H[1], H[2] + 1)
            if MUT == "refl" and tag == "rho": Rs = ["swap"]
            if MUT == "noJ" and n != 0 and tag == "J": H = (0, 0, 0)
            if MUT == "wrongp" and tag == "base" and kind == "Ford":
                pp = -Cs[1][1] // (2 * int(round(c ** 0.5)))
                gs_, sqs, pcs = ford_star(pp, int(round(c ** 0.5)))
            if tag in ("base", "J") and MUT != "refl": Rs = ["id", "180"]
            if MUT == "wrongsign": Rs = ["180"] if tag in ("base", "J") else ["+90"]   # R18's e = -i reversed
            ok_R = [R for R in Rs if test(tiles[N], gs_, sqs, pcs, R, H, Cmap) is None]
            key = "%s, period %+d" % (cls, n)
            vals[(cls, len(ok_R))] += 1
            if not ok_R:
                why = [test(tiles[N], gs_, sqs, pcs, R, H, Cmap) for R in Rs]
                bad[key + " " + "/".join(str(w) for w in why)] += 1; continue
            if Cs in tiles:
                lab_R = [R for R in ok_R if label_check(tiles[N], tiles[Cs], R, Cmap, None)]
                if len(lab_R) != 1:
                    bad[key + " [labels: %d rotations]" % len(lab_R)] += 1; continue
                labs["ok"] += 1; rots[(cls, lab_R[0])] += 1
            else:
                labs["C* not built"] += 1
            st[key] += 1
    for k_, v_ in sorted(st.items()): print("# PASS", k_, v_)
    for k_, v_ in sorted(vals.items()): print("# values+pieces: number of R (of the candidates) that pass", k_, v_)
    for k_, v_ in sorted(rots.items()): print("# R fixed by the label clause", k_, v_)
    print("# label clause (sec. 9 labels: same circle and same sign; slot index is only defined up to parent rotation):", dict(labs))
    print("# ... circles whose slot index differs by a parent rotation:", sorted(SLOTROT))
    for k_, v_ in sorted(bad.items()): print("# FAIL", k_, v_)
    print("# classification by parents = geometric:", geo_ok)
    classes = {k_.split(",")[0] + ("" if "J alt" not in k_ else " J") for k_ in st}
    need4 = {"Ford left (C* = C)", "Ford right (C* = rho C)", "Diamond x<1 (C* = D_k)", "Diamond x>1 (C* = D_k)"} <= {k_.split(", period")[0] for k_ in st}
    pers = {int(k_.split("period ")[1]) for k_ in st}
    print("# non-vacuity: all four classes present:", need4, "; periods with passes:", sorted(pers),
          "; circles tested:", sum(st.values()) + sum(bad.values()))
    ok = (not bad) and geo_ok and need4 and pers == set(EVAL) and labs.get("ok", 0) > 0
    print("# RESULT", "PASS" if ok else "FAIL")
    return ok

if __name__ == "__main__":
    try: ok = main()
    except Bad as e:
        print("# ABORT", e.args); ok = False; print("# RESULT FAIL")
    sys.exit(0 if ok else 1)
