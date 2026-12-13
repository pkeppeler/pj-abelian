"""Referee 14: independent machine check of Annals Lemma 8.1 (string concatenation) on every instance.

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

# ---------------- strings by brute search ----------------
def strings(A, B, N, cap=3):
    """All simple strings A -> B (Annals definition) with interior inside a window; return list (<= cap)."""
    d = sub(B, A)
    if d == (0, 0): return []
    mx = max(abs(cross(d, n)) for n in N)
    nmax = max(max(abs(n[0]), abs(n[1])) for n in N)
    dd = dot(d, d)
    R = 3 * nmax + 2 * int(dd ** 0.5) + 2     # window margin (doubled units), along the direction
    lo, hi = -R * (int(dd ** 0.5) + 1), dd + R * (int(dd ** 0.5) + 1)
    def Dv(P): return cross(d, sub(P, A))
    def adm(P):
        if Dv(P) < 0: return False
        return any(Dv(add(P, n)) < 0 for n in N)
    def inwin(P):
        s = dot(sub(P, A), d); return lo <= s <= hi
    out = []; path = [A]; onp = {A}
    nodes = [0]
    def dfs(P):
        if len(out) >= cap or nodes[0] > 200000: return
        nodes[0] += 1
        for n in N:
            Q = add(P, n)
            if Q == B:
                out.append(path + [B]); continue
            if Q in onp or not inwin(Q) or not adm(Q): continue
            path.append(Q); onp.add(Q); dfs(Q); path.pop(); onp.discard(Q)
    dfs(A)
    return out, nodes[0] > 200000

stats = defaultdict(int); fails = []
# self-test on the standard triangular lattice: L27/L23 counterexample A=(0,0), B=(-1,1), M=(0,-1)
E6 = {(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1)}
_ab, _ = strings((0,0), (-1,1), E6); _am, _ = strings((0,0), (0,-1), E6); _mb, _ = strings((0,-1), (-1,1), E6)
print("self-test CE: string(A,B) =", _ab, "| string(A,M)+string(M,B) =", [_am[0] + _mb[0][1:]] if _am and _mb else None)
if not (_ab == [[(0,0),(-1,0),(-1,1)]] and _am[0] + _mb[0][1:] != _ab[0]): fails.append(("selftest",))
for (C0, P, (v21, v32, v13)) in quads:
    V = vi0(v21, v32, v13)
    vkj = {0: v32, 1: v13, 2: v21}
    for s in range(3):
        Ci = P[s]
        if Ci[0] < 1: stats["slot c_i=0 (line): Lemma 8.1 not applicable"] += 1; continue
        A = sub(V[s], mi(V[s]))                 # doubled cent(R^-) - cent(T0)
        B = add(V[s], mi(V[s]))                 # doubled cent(R^+)
        M = neg(sub(vkj[s], mi(vkj[s])))         # doubled cent(T^-)
        # offsets e.rioffset (printed): R^+ - T^- = v_ki, T^- - R^- = -v_ji. Record what they are.
        vji = {0: v21, 1: v32, 2: v13}[s]; vik = {0: v13, 1: v21, 2: v32}[s]
        if sub(M, A) == sc(2, vji): stats["T^- - R^- = +v_ji (printed -v_ji)"] += 1
        else: fails.append(("offset1", C0, s))
        if sub(B, M) == sc(2, mi(vik)): stats["R^+ - T^- = i v_ik"] += 1
        else: fails.append(("offset2", C0, s))
        cr = cross(sub(B, A), sub(M, A))
        if cr != 4 * Ci[0]: fails.append(("area", C0, s, cr))
        cls = "c_i>1" if Ci[0] > 1 else "c_i=1"
        kind = "FORD" if any(p[0] == 0 for p in P) else ("DIAM" if sum(p[0] == 1 for p in P) == 2 else "GEN")
        if Ci[0] == 1: cls += "[" + kind + "]"
        readings = []
        if Ci[0] > 1:
            Ng = GEO.get(Ci)
            Nl = {sc(t, sc(2, e)) for e in PV[Ci] for t in (1, -1)}
            readings.append(("GEO" if Ng is not None else "LAT", Ng if Ng is not None else Nl))
        else:
            readings.append(("LIT", {(2, 0), (-2, 0), (0, 2), (0, -2)}))
            readings.append(("LAT", {sc(t, sc(2, e)) for e in PV[Ci] for t in (1, -1)}))
        for name, N in readings:
            tag = f"{cls}/{name}"
            stats[tag + ": instances"] += 1
            sAB, o1 = strings(A, B, N); sAM, o2 = strings(A, M, N); sMB, o3 = strings(M, B, N)
            if o1 or o2 or o3: stats[tag + ": search overflow"] += 1
            for lab, ss in (("AB", sAB), ("AM", sAM), ("MB", sMB)):
                if len(ss) == 0: stats[tag + f": NO string {lab}"] += 1
                elif len(ss) > 1: stats[tag + f": >1 string {lab}"] += 1
            if len(sAB) == 1:
                stats[tag + ": max length"] = max(stats[tag + ": max length"], len(sAB[0]) - 1)
                if M in sAB[0]: stats[tag + ": M on string(A,B)"] += 1
                if len(sAM) == 1 and len(sMB) == 1:
                    if sAM[0] + sMB[0][1:] == sAB[0]: stats[tag + ": CONCAT holds"] += 1
                    else: stats[tag + ": CONCAT FAILS"] += 1; fails.append((tag, C0, s))
            if name == "LIT" and len(sAB) == 0 and stats["lit_example"] == 0:
                stats["lit_example"] = 1
                print(f"  first LIT non-existence: C0 = {C0}, slot {s+1}, C_i = {Ci}, B - A = {sub(B,A)} (doubled), "
                      f"|v_0i|^2 = {dot(V[s], V[s])}")
for k in sorted(stats): print(f"  {k}: {stats[k]}")
# ---------- downstream: Lemma 9.7/9.8 geometry of the strings (interiors in T0, seam = meet of interiors) -------
def verts(Sq):
    out = set()
    for (x, y) in Sq:
        for dx in (-1, 1):
            for dy in (-1, 1): out.add((x + dx, y + dy))
    return out
def sectors(N):
    import math
    L = sorted(N, key=lambda n: math.atan2(n[1], n[0]))
    return [(L[j], L[(j + 1) % len(L)]) for j in range(len(L))]
def in_cone(x, p, r): return cross(p, x) >= 0 and cross(x, r) >= 0
GK2 = min(GK, K)
for (C0, P, (v21, v32, v13)) in quads:
    if C0[0] > GK2: continue
    S0, P0 = TILE[C0]; V0 = verts(S0)
    V = vi0(v21, v32, v13)
    vkj = {0: v32, 1: v13, 2: v21}
    for s in range(3):
        Ci = P[s]
        if Ci[0] < 1: continue
        A = sub(V[s], mi(V[s])); B = add(V[s], mi(V[s])); M = neg(sub(vkj[s], mi(vkj[s])))
        N = GEO[Ci] if Ci[0] > 1 else {sc(t, sc(2, e)) for e in PV[Ci] for t in (1, -1)}
        tag = "9.8geom c_i>1" if Ci[0] > 1 else "9.8geom c_i=1/LAT"
        # M10 invariant UNI: alpha = A - M and -beta = M - B in one closed sector of consecutive edge directions
        a, b = sub(A, M), sub(M, B)
        if any(in_cone(a, p, r) and in_cone(b, p, r) for p, r in sectors(N)): stats[tag + ": UNI (M10 invariant)"] += 1
        else: stats[tag + ": UNI fails"] += 1
        r_, _ = strings(A, B, N); s_, _ = strings(B, A, N)
        if len(r_) != 1 or len(s_) != 1: stats[tag + ": string missing"] += 1; continue
        Si, Di = TILE[Ci]
        sh0 = sub(add(P0, (0, 0)), Di)
        def place(X):
            sh = sub(add(P0, X), Di)
            assert sh[0] % 2 == 0 and sh[1] % 2 == 0
            return {add(q, sh) for q in Si}
        v2 = sc(2, V[s])
        S0i = {add(q, v2) for q in S0}; V0i = verts(S0i)
        intR = set(); intRv = set(); ok_in = True
        for X in r_[0][1:-1]:
            Q = place(X); intR |= Q; intRv |= verts(Q)
        intSv = set(); intS = set()
        for X in s_[0][1:-1]:
            Q = place(X); intS |= Q; intSv |= verts(Q)
        stats[tag + ": checked"] += 1
        if intR <= S0: stats[tag + ": int(rrr) squares in T0"] += 1
        if intS <= S0i: stats[tag + ": int(sss) squares in T0+v_i0"] += 1
        seam = V0 & V0i
        if seam == (intRv & intSv): stats[tag + ": seam == int(rrr) meet int(sss) (S1)"] += 1
        elif seam <= (intRv & intSv): stats[tag + ": seam strictly inside meet"] += 1
        else: stats[tag + ": seam NOT inside meet"] += 1
for k in sorted(x for x in stats if x.startswith("9.8geom")): print(f"  {k}: {stats[k]}")
# ---------- does Lemma 9.6's reduction produce left-lattice pairs along a curvature-1 parent? ----------
def edge_touch(S1, S2):
    if S1 & S2: return False
    for (x, y) in S1:
        for d in ((2, 0), (-2, 0), (0, 2), (0, -2)):
            if (x + d[0], y + d[1]) in S2: return True
    return False
u96 = defaultdict(int); ex96 = []
QOF = {qq[0]: qq for qq in quads}
for (C0, P, (v21, v32, v13)) in quads:
    if C0[0] > GK2: continue
    S0, P0 = TILE[C0]
    V = vi0(v21, v32, v13)
    vkj = {0: v32, 1: v13, 2: v21}
    def placed(Ci, X):
        Si, Di = TILE[Ci]; sh = sub(add(P0, X), Di)
        assert sh[0] % 2 == 0 and sh[1] % 2 == 0
        return frozenset(add(q, sh) for q in Si)
    for s in range(3):
        Ci = P[s]
        if Ci[0] < 2: continue          # c_i = 1 subtiles are single squares; c_i = 0 degenerate
        j, k = (s + 1) % 3, (s + 2) % 3
        off = sub(vkj[s], mi(vkj[s]))
        Tp, Tm = off, neg(off)
        v0j, v0k = sc(2, mi(V[j])), sc(2, mi(V[k]))   # doubled v_0j = i v_j0
        R = [add(Tp, v0k), sub(Tp, v0j), sub(Tm, v0k), add(Tm, v0j)]   # e.leftdecomp
        par = {sc(t, sc(2, e)): cP for e, cP in zip(PV[Ci], [None, None, None]) for t in (1, -1)}
        # curvature of the parent behind each parent vector of C_i: look up C_i's own quadruple
        if Ci not in QOF: continue
        Pi = QOF[Ci][1]
        gen_i = "GEN" if not any(p[0] == 0 for p in Pi) and sum(p[0] == 1 for p in Pi) < 2 else "FD"
        cpar = {}
        for e, Pm in zip(PV[Ci], Pi):
            for t in (1, -1): cpar[sc(t, sc(2, e))] = Pm[0]
        for Tn, TX in (("T+", Tp), ("T-", Tm)):
            A_ = placed(Ci, TX)
            for t_, RX in enumerate(R):
                d = sub(RX, TX)
                if d == (0, 0): continue
                if d in cpar and edge_touch(A_, placed(Ci, RX)):
                    u96[f"[C_i {gen_i}] left-lattice pair (T_i^+-, R_i^t) along parent of curvature {min(cpar[d], 2) if cpar[d] < 2 else '>1'}"] += 1
                    if cpar[d] == 1 and gen_i == "GEN" and len(ex96) < 3: ex96.append((C0, s + 1, Ci, Tn, t_))
for k_ in sorted(u96): print(f"  9.6 R-pairs: {k_}: {u96[k_]}")
for e_ in ex96: print("   example (C0, slot, C_i, T, R^t):", e_)
print(f"other failures: {len(fails)}")
for f in fails[:10]: print("  ", f)
print("RESULT", "PASS" if not fails and not geom_bad and not geo_issue else "FAIL")
