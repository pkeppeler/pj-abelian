"""Referee 14 (sec. 10): independent classification of Annals Lemma 9.6 pairs, and (header of r14_strings.py follows)
Referee 14: independent machine check of Annals Lemma 8.1 (string concatenation) on every instance.

Written from the Annals LaTeX (arXiv 1309.3267, current e-print, gamma.tex), importing nothing from lines/.
  * Quadruples: base data of sec. 5 (v32 = 0, v21 = 1, v13 = -1 for ((1,1+2z),(1,1+2z+2i),(0,1),(0,-1))),
    successor rule e.latticeinductdefin, parent rotations. v_i0 by e.lattice.induct (rotated).
  * Tiles: prototiles built literally from Def. 7.1 (e.tdecompconst), as sets of unit squares (doubled centres).
  * Touching: two squares of different tiles sharing a unit edge (Sec. 7 "touch": boundary meet has >= 2 vertices).
    The touching vectors N(C) of each circle are read off the tile geometry, NOT from the v-vectors.
  * Strings: brute DFS over all simple paths A -> B whose interior points satisfy the Annals string definition
    (closed left half-plane, and a touching tile strictly right), inside a generous window.
  * Instances: every proper quadruple with c0 <= K and every slot i with c_i >= 1:
        A = cent(R_i^-), B = cent(R_i^+), cent(R_i^+-) = cent(T0) + (v_i0 +- v_0i)/2, v_0i = i v_i0,
        M = cent(T_i^-) = cent(T0) - (v_kj - i v_kj)/2.
    Check: string(A,B) exists and is unique; string(A,M), string(M,B) unique; M on string(A,B);
           string(A,B) = string(A,M) + string(M,B).
  For c_i = 1 two readings are run: LIT (touching = edge-sharing unit squares, N = {+-1, +-i}) and
  LAT (graph with edges +- v(P, C_i), P the parents of C_i in its semi-proper quadruple).
All arithmetic exact (Gaussian integers as int pairs, positions doubled).
Usage: python3 -I r14_strings.py K [geomK]
"""
import sys
from collections import defaultdict

def add(a, b): return (a[0] + b[0], a[1] + b[1])
def sub(a, b): return (a[0] - b[0], a[1] - b[1])
def neg(a): return (-a[0], -a[1])
def mi(a): return (-a[1], a[0])            # multiply by i
def sc(k, a): return (k * a[0], k * a[1])
def cross(a, b): return a[0] * b[1] - a[1] * b[0]
def dot(a, b): return a[0] * b[0] + a[1] * b[1]

K = int(sys.argv[1]) if len(sys.argv) > 1 else 600
GK = int(sys.argv[2]) if len(sys.argv) > 2 else K   # build geometric tiles for circles with c <= GK

# circle = (c, w) with w = c * centre (Gaussian int); lines (0, +-1)
BIG0, BIG1, L1, L2 = (1, (1, 0)), (1, (1, 2)), (0, (1, 0)), (0, (-1, 0))
BASE_V = ((1, 0), (0, 0), (-1, 0))   # (v21, v32, v13) for (C0,C1,C2,C3) = (BIG0, BIG1, L1, L2)

def vi0(v21, v32, v13):
    # e.lattice.induct and its rotations: v10 = v13 - i v21, v20 = v21 - i v32, v30 = v32 - i v13
    return (sub(v13, mi(v21)), sub(v21, mi(v32)), sub(v32, mi(v13)))

def comb(Cs, k):  # Soddy successor replacing parent k: 2(C0 + others) - Ck
    C0, P = Cs[0], Cs[1:]
    o = [P[j] for j in range(3) if j != k]
    c = 2 * (C0[0] + o[0][0] + o[1][0]) - P[k][0]
    w = sub(sc(2, add(add(C0[1], o[0][1]), o[1][1])), P[k][1])
    return (c, w)

def children(q):
    """q = (C0, (P1,P2,P3), (v21,v32,v13)). Rotate so the replaced parent is slot 1, then successor."""
    C0, P, (v21, v32, v13) = q
    out = []
    rots = [((P[0], P[1], P[2]), (v21, v32, v13)), ((P[1], P[2], P[0]), (v32, v13, v21)),
            ((P[2], P[0], P[1]), (v13, v21, v32))]
    for (Q1, Q2, Q3), (a21, a32, a13) in rots:
        cnew = 2 * (C0[0] + Q2[0] + Q3[0]) - Q1[0]
        wnew = sub(sc(2, add(add(C0[1], Q2[1]), Q3[1])), Q1[1])
        # e.latticeinductdefin: v(C2,C0) = v21 - i v32 ; v(C0,C3) = v13 + i v32 ; v(C3,C2) unchanged
        nv = (sub(a21, mi(a32)), a32, add(a13, mi(a32)))
        out.append(((cnew, wnew), (C0, Q2, Q3), nv))
    return out

# ---------------- enumerate proper quadruples (one translation class: descendants of the z = 0 base) ----------
base = (BIG0, (BIG1, L1, L2), BASE_V)
quads = []          # proper quadruples, in generation order (parents' quadruples come first)
stack = []
for ch in children(base):
    if ch[0][0] > 1: stack.append(ch)
# BFS by curvature to guarantee parents first
import heapq
heap = [(ch[0][0], n, ch) for n, ch in enumerate(stack)]
heapq.heapify(heap)
cnt = len(heap)
while heap:
    c, _, q = heapq.heappop(heap)
    quads.append(q)
    for ch in children(q):
        if ch[0][0] <= K:
            cnt += 1
            heapq.heappush(heap, (ch[0][0], cnt, ch))
print(f"K = {K}: {len(quads)} proper quadruples (circles) with c0 <= K, one translation class")

# parent vectors of each circle (its own quadruple). Big circles: from the semi-proper base.
PV = {BIG0: vi0(*BASE_V)}
# BIG1's quadruple is the base for z+i: same data
PV[BIG1] = vi0(*BASE_V)
for (C0, P, v) in quads:
    assert C0 not in PV, "circle generated twice"
    PV[C0] = vi0(*v)
    assert add(add(PV[C0][0], PV[C0][1]), PV[C0][2]) == (0, 0)

# ---------------- tiles from Def. 7.1 (doubled square centres) ----------------
TILE = {}   # circle -> (frozenset of doubled square centres, doubled centroid as (num, den) exact)
def centroid(S):
    n = len(S); sx = sum(p[0] for p in S); sy = sum(p[1] for p in S)
    return (sx, sy, n)
TILE[BIG0] = (frozenset([(1, 1)]), (1, 1))   # single square s_0, doubled centre (1,1)
TILE[BIG1] = TILE[BIG0]
for L in (L1, L2): TILE[L] = (frozenset(), (0, 0))   # degenerate, footprint a vertex (even, even)
geom_bad = []
for (C0, P, (v21, v32, v13)) in quads:
    if C0[0] > GK: continue
    vkj = {0: v32, 1: v13, 2: v21}       # slot i -> v_kj, (i,j,k) rotation of (1,2,3)
    parts = []
    for s in range(3):
        Ti = P[s]
        if Ti not in TILE: geom_bad.append(("missing parent tile", C0, Ti)); break
        S, D = TILE[Ti]
        off = sub(vkj[s], mi(vkj[s]))        # doubled (v_kj - i v_kj)
        for sgn in (1, -1):
            parts.append((S, D, sc(sgn, off), Ti[0]))
    else:
        # choose doubled centre P0 of T0 so that every shift is even (lattice-valued)
        S1, D1, o1, _ = parts[0]
        P0 = (0, 0)
        if (D1[0] - o1[0]) % 2 or (D1[1] - o1[1]) % 2: P0 = ((D1[0] - o1[0]) % 2, (D1[1] - o1[1]) % 2)
        U = set(); tot = 0
        for S, D, o, cc in parts:
            tgt = add(P0, o); sh = sub(tgt, D)
            if sh[0] % 2 or sh[1] % 2: geom_bad.append(("odd shift", C0)); break
            U |= {add(x, sh) for x in S}; tot += len(S)
        if len(U) != C0[0]: geom_bad.append(("area", C0, len(U), C0[0]))
        cx, cy, n = centroid(U)
        if (cx, cy) != (P0[0] * n, P0[1] * n): geom_bad.append(("centroid", C0))
        TILE[C0] = (frozenset(U), P0)
print(f"tiles built for {sum(1 for C in TILE if C[0] >= 1)} circles (c <= {GK}); Def 7.1 defects: {len(geom_bad)}")
for b in geom_bad[:5]: print("  ", b)

def lattice_key_fn(C):
    e1, e2 = PV[C][0], PV[C][1]
    E1, E2 = sc(2, e1), sc(2, e2)
    Dt = cross(E1, E2)
    def key(u):
        return (cross(u, E2) % abs(Dt), cross(E1, u) % abs(Dt))
    return key, Dt

def touching_vectors(C):
    """Geometric touching vectors (doubled) of the tiling T_C + Lambda_C, Lambda_C = span v(P, C)."""
    S, D = TILE[C]
    key, Dt = lattice_key_fn(C)
    rep = {}
    for t in S:
        k = key(sub(t, D))
        if k in rep: return None, "not a residue system (overlap)"
        rep[k] = t
    if len(rep) * 4 != abs(Dt): return None, "residue count != det"
    N = set()
    for t in S:
        for d in ((2, 0), (-2, 0), (0, 2), (0, -2)):
            s2 = add(t, d)
            if s2 in S: continue
            k = key(sub(s2, D))
            N.add(sub(s2, rep[k]))
    return N, None

GEO = {}
geo_issue = []
for C in list(TILE):
    if C[0] < 1 or C == BIG1: continue
    N, err = touching_vectors(C)
    if err: geo_issue.append((C, err)); continue
    GEO[C] = N
    lat = {sc(s, sc(2, e)) for e in PV[C] for s in (1, -1)}
    if C[0] > 1 and N != lat: geo_issue.append((C, "touching set != +-v(P,C)", sorted(N)))
    if C[0] == 1 and N != {(2, 0), (-2, 0), (0, 2), (0, -2)}: geo_issue.append((C, "unit tile N", N))
print(f"geometric touching sets: {len(GEO)} circles; tiling/Thm 7.4 issues: {len(geo_issue)}")
for g in geo_issue[:5]: print("  ", g)
print(f"  unit circle touching vectors (doubled): {sorted(GEO[BIG0])}; its +-2v(P,C): "
      f"{sorted({sc(s, sc(2, e)) for e in PV[BIG0] for s in (1, -1)})}")


# ======================= Lemma 9.6 classifier (R14 sec. 10) =======================
# a-vectors: corrected base (L23 REPORT sec. 2, re-derived from e.lattice.matrix): (a21, a32, a13) = (1+i, -1, -i)
# at z = 0; successor a(C2,C0) = a21 + i a32, a(C0,C3) = a13 - i a32; a_i0 = a13 + i a21 (rotated); a_0i = -i a_i0.
def mmi(a): return (a[1], -a[0])          # multiply by -i
BASE_A = ((1, 1), (-1, 0), (0, -1))
def ai0(a21, a32, a13):
    return (add(a13, mi(a21)), add(a21, mi(a32)), add(a32, mi(a13)))
# check e.lattice.matrix at the base: 2 v_ij a_ij = w_i + w_j for (2,1): v21 = 1, w2 = 1 (line (0,1)), w1 = 1+2i
def gmul(x, y): return (x[0]*y[0] - x[1]*y[1], x[0]*y[1] + x[1]*y[0])
assert sc(2, gmul(BASE_V[0], BASE_A[0])) == add(L1[1], BIG1[1]), "base a21"
assert sc(2, gmul(BASE_V[2], BASE_A[2])) == add(BIG1[1], L2[1]), "base a13"
# redo the enumeration with a-vectors (same order as quads)
AQ = {}
stackA = [(BIG0, (BIG1, L1, L2), BASE_V, BASE_A)]
def childrenA(q):
    C0, P, (v21, v32, v13), (a21, a32, a13) = q
    out = []
    rots = [((P[0], P[1], P[2]), (v21, v32, v13), (a21, a32, a13)), ((P[1], P[2], P[0]), (v32, v13, v21), (a32, a13, a21)),
            ((P[2], P[0], P[1]), (v13, v21, v32), (a13, a21, a32))]
    for (Q1, Q2, Q3), (b21, b32, b13), (c21, c32, c13) in rots:
        cnew = 2 * (C0[0] + Q2[0] + Q3[0]) - Q1[0]
        wnew = sub(sc(2, add(add(C0[1], Q2[1]), Q3[1])), Q1[1])
        nv = (sub(b21, mi(b32)), b32, add(b13, mi(b32)))
        na = (add(c21, mi(c32)), c32, sub(c13, mi(c32)))
        out.append(((cnew, wnew), (C0, Q2, Q3), nv, na))
    return out
while stackA:
    q = stackA.pop()
    for ch in childrenA(q):
        if 1 < ch[0][0] <= K:
            AQ[ch[0]] = ch; stackA.append(ch)
assert set(AQ) == {q[0] for q in quads}
# A_C (symmetric, doubled to stay integral) from Lemma 5.2: a_i0 = A_C v_i0
from fractions import Fraction as F
def AC_of(C):
    if C[0] == 1:
        z2 = sub(C[1], (1, 0))            # w = 1 + 2z
        k, m = F(z2[0], 2), F(z2[1], 2)
        return (1 + k, m, -k)
    _, _, v, a = AQ[C]
    V = vi0(*v); Aa = ai0(*a)
    (x1, y1), (x2, y2) = V[0], V[1]; (p1, q1), (p2, q2) = Aa[0], Aa[1]
    # unknowns A11, A12, A22: A11 x + A12 y = p ; A12 x + A22 y = q (for both vectors)
    import itertools
    det = x1 * y2 - x2 * y1
    # solve A [v1 v2] = [a1 a2]  ->  A = [a1 a2][v1 v2]^-1
    inv = ((F(y2, det), F(-x2, det)), (F(-y1, det), F(x1, det)))
    A11 = p1 * inv[0][0] + p2 * inv[1][0]; A12 = p1 * inv[0][1] + p2 * inv[1][1]
    A21 = q1 * inv[0][0] + q2 * inv[1][0]; A22 = q1 * inv[0][1] + q2 * inv[1][1]
    assert A12 == A21, ("A not symmetric", C)
    Av3 = (A11 * V[2][0] + A12 * V[2][1], A12 * V[2][0] + A22 * V[2][1])
    assert Av3 == Aa[2], ("Lemma 5.2 third vector", C)
    return (A11, A12, A22)
ACm = {}
def AC(C):
    if C not in ACm: ACm[C] = AC_of(C)
    return ACm[C]
def Amul(C, lam):
    A = AC(C); return (A[0] * lam[0] + A[1] * lam[1], A[1] * lam[0] + A[2] * lam[1])
# parent (v, a) pairs of each circle C (its own quadruple; units: base data with a = A_C v)
def pva(C):
    if C[0] == 1:
        return [(e, Amul(C, e)) for e in vi0(*BASE_V)]
    _, _, v, a = AQ[C]
    return list(zip(vi0(*v), ai0(*a)))
def parents_of(C):
    if C[0] == 1: return [None, None, None]
    return list(AQ[C][1])

def verts(Sq):
    out = set()
    for (x, y) in Sq:
        for dx in (-1, 1):
            for dy in (-1, 1): out.add((x + dx, y + dy))
    return out

def place(C, X2, S2):
    """tile of C with doubled centroid X2 (absolute), doubled relative slope S2. returns dict."""
    Sq, D = TILE[C]
    sh = sub(X2, D); assert sh[0] % 2 == 0 and sh[1] % 2 == 0
    Sset = frozenset(add(q, sh) for q in Sq)
    return {"C": C, "X": X2, "S": S2, "sq": Sset, "V": verts(Sset)}

def subs(h):
    """Def. 9.3 subodometers of placement h (non-degenerate only)."""
    C = h["C"]; _, P, v, a = AQ[C]
    v21, v32, v13 = v; a21, a32, a13 = a
    vkj = {0: v32, 1: v13, 2: v21}; akj = {0: a32, 1: a13, 2: a21}
    out = []
    for s in range(3):
        if P[s][0] < 1: continue
        ov = sub(vkj[s], mi(vkj[s])); oa = add(akj[s], mi(akj[s]))
        for sg in (1, -1):
            out.append((place(P[s], add(h["X"], sc(sg, ov)), add(h["S"], sc(sg, oa))), (s, sg)))
    return out

def in_lattice(C, lam):          # lam (undoubled) in Lambda_C
    if C[0] == 1: return True
    e1, e2 = PV[C][0], PV[C][1]; Dt = cross(e1, e2)
    return cross(lam, e2) % Dt == 0 and cross(e1, lam) % Dt == 0

def rel_L(p, q):     # same circle, lattice offset lam, slope offset A lam  (L*, contains Annals' L)
    if p["C"] != q["C"]: return False
    d = sub(q["X"], p["X"])
    if d == (0, 0) or d[0] % 2 or d[1] % 2: return False
    lam = (d[0] // 2, d[1] // 2)
    if not in_lattice(p["C"], lam): return False
    Al = Amul(p["C"], lam); dS = sub(q["S"], p["S"])
    return (F(dS[0], 2), F(dS[1], 2)) == Al
def rel_L_strict(p, q):   # Annals' L: offset +-v(P,C), slope +-a(P,C)
    if p["C"] != q["C"]: return False
    d = sub(q["X"], p["X"]); dS = sub(q["S"], p["S"])
    for (v, a) in pva(p["C"]):
        for t in (1, -1):
            if d == sc(2 * t, v) and dS == sc(2 * t, a): return True
    return False
def rel_S(par, ch):  # par's circle P a parent of ch's circle C; cent(par)-cent(ch) = i^s (v(P,C)+v(C,P))/2 etc.
    P, C = par["C"], ch["C"]
    if C[0] <= 1 or P not in parents_of(C): return False
    j = parents_of(C).index(P); v, a = pva(C)[j]
    sv = add(v, mi(v)); sa = add(a, mmi(a))          # v(P,C) + v(C,P), a(P,C) + a(C,P); doubled offsets /2*2
    d = sub(par["X"], ch["X"]); dS = sub(par["S"], ch["S"])
    for s in range(4):
        if d == sv and dS == sa: return True
        sv = mi(sv); sa = mmi(sa)
    return False

def unit_val(h, p, m):
    """unit tile odometer with doubled centre X, relative doubled slope S, base value m at the upper-right corner;
    affine part alpha = S/2 - (m/2)(1+i) up to the common unknown slope of h0 (cancels in differences)."""
    t = ((h["X"][0] - 1) // 2, (h["X"][1] - 1) // 2)       # lower-left corner, undoubled
    loc = ((p[0] // 2) - t[0], (p[1] // 2) - t[1])
    base = m if loc == (1, 1) else 0
    al = (F(h["S"][0], 2) - F(m, 2), F(h["S"][1], 2) - F(m, 2))
    return base + al[0] * (p[0] // 2) + al[1] * (p[1] // 2)
def mval(C):       # base value Im z for unit circle (1, 1+2z)
    return (C[1][1]) // 2

def contact(Vs):
    return "edge" if any((x + 2, y) in Vs or (x, y + 2) in Vs for (x, y) in Vs) else "corner"

def kind(q):
    P = q[1]
    if any(p[0] == 0 for p in P): return "ford"
    if sum(p[0] == 1 for p in P) >= 2: return "diamond"
    return "generic"

# --- sign consistency: v(P, C) as seen in a quadruple q vs in C's own quadruple (L23 sec. 2 "well-definedness") ---
sgn = defaultdict(int)
for C0_, (Cq, P, v, a) in AQ.items():
    v21, v32, v13 = v; a21, a32, a13 = a
    kd_ = "ford" if any(p[0] == 0 for p in P) else ("diamond" if sum(p[0] == 1 for p in P) >= 2 else "generic")
    for (Ca, Cb, vec, avec) in ((P[1], P[0], v21, a21), (P[2], P[1], v32, a32), (P[0], P[2], v13, a13)):
        # v(Ca, Cb) given. If Ca is a parent of Cb compare with Cb's own data; else flip (child, parent) = i (parent, child)
        for (x, y, w, wa) in ((Ca, Cb, vec, avec), (Cb, Ca, mmi(vec), mi(avec))):
            if y[0] < 1 or x[0] < 0: continue
            if y[0] == 1:
                if x[0] == 1 or x[0] == 0: continue      # base-level pairs: known sign ambiguity (L23 sec. 2)
            if x not in parents_of(y): continue
            j = parents_of(y).index(x); rv, ra = pva(y)[j]
            tag = "line" if x[0] == 0 else ("unit" if x[0] == 1 else "circle")
            r = "same" if (w, wa) == (rv, ra) else ("opposite(common)" if (w, wa) == (neg(rv), neg(ra)) else "MIXED")
            sgn[(kd_, "parent=" + tag, r)] += 1
print("\n=== sign consistency of (v(P,C), a(P,C)) across quadruples ===")
for k_ in sorted(sgn): print("  ", k_, sgn[k_])

# --- AFF (numeric): along each Diamond chain the quadruple data (v, a) are affine in k ---
chains = []
for C, q in AQ.items():
    if C[0] == 12 and sum(p[0] == 1 for p in q[1]) == 2: chains.append([q])
for ch in chains:
    while True:
        cur = ch[-1]; nxt = [q for q in AQ.values() if cur[0] in q[1] and sum(p[0] == 1 for p in q[1]) == 2]
        if not nxt: break
        assert len(nxt) == 1; ch.append(nxt[0])
affok = True
for ch in chains:
    data = [tuple(x for pair in (q[2] + q[3]) for x in pair) for q in ch]
    for t in range(len(data) - 2):
        if any(data[t][u] - 2 * data[t + 1][u] + data[t + 2][u] for u in range(len(data[t]))): affok = False
    print(f"AFF chain from {ch[0][0]}: {len(ch)} diamonds (k = 2..{len(ch) + 1}), second differences of (v, a) zero: {affok}")
    print("   slot curvatures along chain (first, last):", [p[0] for p in ch[0][1]], [p[0] for p in ch[-1][1]])
FORDPAT = defaultdict(int)
st = defaultdict(int); ex = {}; bad = []
for C0 in sorted(AQ, key=lambda C: C[0]):
    if C0[0] > GK: continue
    q = AQ[C0]; kd = kind(q)
    h0 = place(C0, TILE[C0][1], (0, 0)); S0 = subs(h0)
    V = vi0(*q[2]); Aa = ai0(*q[3])
    def record(part, ok, k, h, pat=None):
        if pat is not None and kd == "ford" and C0[0] > 4 and contact(k["V"] & h["V"]) == "edge":
            ls = [ii for ii, p in enumerate(q[1]) if p[0] == 0][0]
            FORDPAT[(ls,) + pat] += 1
        Vs = k["V"] & h["V"]
        c = contact(Vs)
        if not ok and k["C"][0] == 1 and h["C"][0] == 1:
            vals = {unit_val(k, p, mval(k["C"])) - unit_val(h, p, mval(h["C"])) for p in Vs}
            cp = "compat" if len(vals) <= 1 else "INCOMPAT"
        elif not ok and c == "corner": cp = "compat(1 vertex)" if len(Vs) == 1 else "corner>1?"
        elif not ok: cp = "UNCHECKED"
        else: cp = "-"
        key = (part, kd + ("(c=4)" if C0[0] == 4 else ""), "REL" if ok else "noREL", c, cp)
        st[key] += 1; ex.setdefault(key, (C0, k["C"], h["C"]))
        if kd == "generic" and not ok: bad.append(key)
        if cp in ("INCOMPAT", "UNCHECKED", "corner>1?"): bad.append(key)
    # R-part
    for i in range(3):
        for sg in (1, -1):
            h = place(C0, add(h0["X"], sc(2 * sg, mi(V[i]))), sc(2 * sg, mmi(Aa[i])))
            for (k, lab) in subs(h):
                if not (k["V"] & h0["V"]): continue
                record("R", rel_S(k, h0), k, h0, ("R", i, sg) + lab)
    # S-part
    for i in range(3):
        Ci = q[1][i]
        if Ci[0] < 1: continue
        sv = add(V[i], mi(V[i])); sa = add(Aa[i], mmi(Aa[i]))
        for s in range(4):
            h = place(Ci, add(h0["X"], sv), sa)
            for (k, lab) in S0:
                if k["V"] & h["V"]:
                    ok = rel_L(h, k) or rel_S(h, k) or rel_S(k, h)
                    if rel_L(h, k) and not rel_L_strict(h, k) and not (rel_S(h, k) or rel_S(k, h)):
                        dd = sub(k["X"], h["X"])
                        st[("note: L* only (not Annals' strict L)", kd, k["C"][0] == 1, contact(k["V"] & h["V"]), dd)] += 1
                    record("S", ok, k, h, ("S", i, s) + lab)
            sv = mi(sv); sa = mmi(sa)
print(f"\n=== Lemma 9.6 classification (R14 independent), circles 1 < c <= {GK} ===")
tot = 0
for kk in sorted(st):
    tot += st[kk] if not str(kk[0]).startswith("note") else 0; print(f"  {kk}: {st[kk]}   e.g. {ex.get(kk, '')}")
print(f"  total pairs: {tot}")
print(f"problems: {len(bad)}  {bad[:5]}")
print("RESULT96", "PASS" if not bad else "FAIL")

# ---------- symbolic check of every Ford (c > 4) edge-pair pattern, both line slots ----------
import sympy as sp
I_ = sp.I
X = sp.symbols("x1 y1 x2 y2 p1 q1 p2 q2", real=True)
v21 = X[0] + I_ * X[1]; v32 = X[2] + I_ * X[3]; v13 = -v21 - v32
a21 = X[4] + I_ * X[5]; a32 = X[6] + I_ * X[7]; a13 = -a21 - a32
VV = {(2, 1): v21, (3, 2): v32, (1, 3): v13}; AA = {(2, 1): a21, (3, 2): a32, (1, 3): a13}
def fl(child, par, d, sgn):     # v(child, par) = i v(par, child); a(child, par) = -i a(par, child)
    if (par, child) in d: return (I_ if sgn else -I_) * d[(par, child)]
    return (-I_ if sgn else I_) * d[(child, par)] if (child, par) in d else None
def setup(ls):
    """ls = slot of the line (1 or 2, 0-indexed in data). Slots 1..3 = data slots 0..2. Parent structure of the
    Ford quadruple (C0; C1, C2, C3): C1 youngest; the line L and the other Ford/unit parent F. F is a parent of C1,
    L is a parent of C1 and of F. C1's parents: L, F, C4."""
    Ls = ls + 1; Fs = 5 - Ls - 1 + 0   # the other non-youngest slot
    Fs = 3 if Ls == 2 else 2
    v = dict(VV); a = dict(AA)
    for (ch, pa) in ((1, Ls), (1, Fs), (Fs, Ls)):          # child-parent pairs among parents
        if (ch, pa) not in v:
            v[(ch, pa)] = I_ * v[(pa, ch)] if False else None
    # fill both directions: for each listed (x, y) in VV, the reverse via the flip with known parenthood
    par = {1: [Ls, Fs, 4], Fs: [Ls], Ls: []}
    for (x, y) in list(VV):
        # VV[(x,y)] = v(Cx, Cy). If Cx parent of Cy: v(Cy, Cx) = i v(Cx, Cy); else Cy parent of Cx: v(Cy,Cx) = -i v(Cx,Cy)
        if x in par.get(y, []): v[(y, x)] = I_ * VV[(x, y)]; a[(y, x)] = -I_ * AA[(x, y)]
        elif y in par.get(x, []): v[(y, x)] = -I_ * VV[(x, y)]; a[(y, x)] = I_ * AA[(x, y)]
        else: raise Exception(("no parenthood", x, y))
    v[(4, 1)] = -(v[(Ls, 1)] + v[(Fs, 1)]); a[(4, 1)] = -(a[(Ls, 1)] + a[(Fs, 1)])
    for (i, j, k) in ((1, 2, 3), (2, 3, 1), (3, 1, 2)):
        v[(i, 0)] = v[(i, k)] - I_ * v[(j, i)]; a[(i, 0)] = a[(i, k)] + I_ * a[(j, i)]
        v[(0, i)] = I_ * v[(i, 0)]; a[(0, i)] = -I_ * a[(i, 0)]
    par[0] = [1, 2, 3]
    return v, a, par, Ls
def zero(e): return sp.simplify(sp.expand(e)) == 0
def sym_check(pat):
    ls, part, i, ss, j, sgn = pat
    v, a, par, Ls = setup(ls)
    vkj = {1: v[(3, 2)], 2: v[(1, 3)], 3: v[(2, 1)]}; akj = {1: a[(3, 2)], 2: a[(1, 3)], 3: a[(2, 1)]}
    jj = j + 1
    sub_c = sgn * (vkj[jj] - I_ * vkj[jj]) / 2; sub_s = sgn * (akj[jj] + I_ * akj[jj]) / 2
    ii = i + 1
    if part == "R":
        hc, hs = ss * v[(0, ii)], ss * a[(0, ii)]
        kc, ks, kcirc = hc + sub_c, hs + sub_s, jj
        # 9.6: k S-adjacent to h0 (circle C_jj parent of C0): cent k - cent h0 = i^t (v(jj,0) + v(0,jj))/2
        sv = (v[(jj, 0)] + v[(0, jj)]) / 2; sa = (a[(jj, 0)] + a[(0, jj)]) / 2
        return any(zero(kc - I_**t * sv) and zero(ks - (-I_)**t * sa) for t in range(4))
    # S part: h = placement of C_ii at i^s (v_i0 + v_0i)/2; k = sub (jj, sgn) of h0
    hc = I_**ss * (v[(ii, 0)] + v[(0, ii)]) / 2; hs = (-I_)**ss * (a[(ii, 0)] + a[(0, ii)]) / 2
    kc, ks = sub_c, sub_s
    d, dS = kc - hc, ks - hs
    if ii == jj:   # L: same circle C_ii, +-v(P, C_ii), P parent of C_ii
        for P in par.get(ii, []):
            for t in (1, -1):
                if zero(d - t * v[(P, ii)]) and zero(dS - t * a[(P, ii)]): return True
        return False
    for (pa, ch, D_, S_) in ((ii, jj, hc - kc, hs - ks), (jj, ii, kc - hc, ks - hs)):
        if pa in par.get(ch, []):
            sv = (v[(pa, ch)] + v[(ch, pa)]) / 2; sa = (a[(pa, ch)] + a[(ch, pa)]) / 2
            if any(zero(D_ - I_**t * sv) and zero(S_ - (-I_)**t * sa) for t in range(4)): return True
    return False
print("\n=== Ford c > 4 edge-pair patterns: symbolic identities (both line slots) ===")
fb = 0
for pat in sorted(FORDPAT):
    okp = sym_check(pat)
    fb += not okp
    print(f"  line slot {pat[0]+1} {pat[1:]} x{FORDPAT[pat]}: {'IDENTITY' if okp else 'NOT AN IDENTITY'}")
print(f"Ford patterns: {len(FORDPAT)}, not identities: {fb}")
print("RESULTFORD", "PASS" if fb == 0 else "FAIL")
