r"""Referee 9: independent check of L21 P1 (lines/L21/P1_single_tiles.md). Imports NOTHING from lines/L21.
Tiles come from analysis/referee_8/ref8_tiles.py (build() only: squares by lower-left corner, vertices integer
points, T.cen2 = doubled centroid). Every check below is written here.

For every circle C with 1 < c <= K (one vertical period of the band packing):
  kind      'ford' (a parent is a line), 'diamond' (two unit parents), else 'general' (Annals sec. 7 general case);
  youngest  the parent P1 whose subtiles are T_1^+- has the largest curvature;
  rho       rho(T_1^+) = T_1^- (rotation by 180 degrees about cent T_0), checked directly;
  Q         Q = T_1^+ cap T_1^-; nonempty  <=>  c_4 > 0 and c_1 > 1 (recorded);
  X         W = int T_0 minus the interiors of all non-degenerate subtiles, X = W cap foot(Q);
            REQUIRED: |X| = 2 and X = {x, rho x} with x != rho x;
  X2        X computed a second way, from the proof's Step 2: vertices of dQ where the two dQ-edges have outside
            squares in different T_1^{+-} \ Q; must equal X;
  shape     ford:    T_0 and Q are square blocks and X = two opposite corners of Q;
            diamond: T_0 = D_k, Q = D_{k-2} (centred), X = {centre +- (k-2) u} with u a unit vector orthogonal
                     to the offset of T_1^+-;
  (E)/iso   edge form and full vertex form of Claim c.isolatetwin, recorded per kind;
  isoDeg    general circles with c_4 = 0 (C_1 a Ford circle, Q_4^- degenerate): the vertex form of c.isolatetwin
            at the one-point footprint foot(Q_4^-) = foot(S_4^+) (Annals claims c.isolatetwin in the whole general
            case, with no condition on c_4); recorded.
Also checks the Ford lattice-vector algebra used by the Ford shape lemma (sec. 3.2): from Prop. p.fordlattice's
v_10, v_20, v_30 and Lemma 5.1(a),(b), solve for v_13 and v_32.
Usage: python3 -I r9_xcheck.py K
"""
import sys, os
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "referee_8"))
import ref8_tiles as R   # tiles only

def sq_at(v):            # the four squares (lower-left corners) at vertex v
    x, y = v
    return [(x, y), (x - 1, y), (x - 1, y - 1), (x, y - 1)]

def verts(S):
    return {(q[0] + a, q[1] + b) for q in S for a in (0, 1) for b in (0, 1)}

def interior(S):
    S = set(S)
    return {v for v in verts(S) if all(s in S for s in sq_at(v))}

def connected(S):
    S = set(S)
    if not S: return False
    s0 = next(iter(S)); seen = {s0}; st = [s0]
    while st:
        a = st.pop()
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            b = (a[0] + d[0], a[1] + d[1])
            if b in S and b not in seen: seen.add(b); st.append(b)
    return len(seen) == len(S)

def pinchfree_disc(S):
    S = set(S)
    if not connected(S): return False
    xs = [q[0] for q in S]; ys = [q[1] for q in S]
    box = {(x, y) for x in range(min(xs) - 1, max(xs) + 2) for y in range(min(ys) - 1, max(ys) + 2)}
    if not connected(box - S): return False
    for v in verts(S):
        m = [s in S for s in sq_at(v)]
        if sum(m) == 2 and m[0] == m[2]: return False
    return True

def edges_out(S):
    """boundary edges of S as (frozenset of 2 endpoints, outside square)"""
    out = []
    for (x, y) in S:
        for (ends, o) in ((((x, y), (x + 1, y)), (x, y - 1)), (((x + 1, y), (x + 1, y + 1)), (x + 1, y)),
                          (((x, y + 1), (x + 1, y + 1)), (x, y + 1)), (((x, y), (x, y + 1)), (x - 1, y))):
            if o not in S: out.append((frozenset(ends), o))
    return out

def is_block(S):
    xs = [q[0] for q in S]; ys = [q[1] for q in S]
    w = max(xs) - min(xs) + 1; h = max(ys) - min(ys) + 1
    return (w == h and w * h == len(S)), (min(xs), min(ys), w)

def ford_vector_algebra(N=60):
    """Prop. p.fordlattice: v10 = q + q1 i, v20 = -q + q2 i, v30 = -q i (Annals labels: C1 = C_{p1q1}, C3 the line).
    Lemma 5.1(a) v32 + v13 + v21 = 0 and (b) v10 = v13 - i v21 (and rotations) determine v13, v32 uniquely:
    v13 = -i v10 - v30, v32 = v30 + i v13. Returns the list of (q1, q2, v13, v32)."""
    out = []
    for q1 in range(1, N):
        for q2 in range(1, N):
            q = q1 + q2
            v10 = complex(q, q1); v20 = complex(-q, q2); v30 = complex(0, -q)
            v13 = -1j * v10 - v30; v32 = v30 + 1j * v13; v21 = -v13 - v32
            assert v10 == v13 - 1j * v21 and v20 == v21 - 1j * v32 and v30 == v32 - 1j * v13
            out.append((q1, q2, v13, v32))
    return out

def main(K):
    alg = ford_vector_algebra()
    assert all(v13 == complex(q1, 0) and v32 == complex(0, -q2) for (q1, q2, v13, v32) in alg), "Ford algebra"
    quads, tiles, get = R.build(K)
    st = Counter(); fails = []
    for C in sorted(tiles, key=lambda C: (C[0], C[1])):
        T = tiles[C]
        _, P1, P2, P3, v21, v32, v13 = T.quad
        cs = sorted(p[0] for p in (P1, P2, P3))
        kind = "ford" if cs[0] == 0 else ("diamond" if cs[1] == 1 else "general")
        if P1[0] != max(cs): fails.append(("youngest parent not largest", C)); continue
        placed = [(P, R.shift(get(P).S, sh)) for (P, sh, pt) in T.subs if sh is not None]
        if P1[0] == 0: fails.append(("P1 a line", C)); continue
        (Pa, Tp), (Pb, Tm) = placed[0], placed[1]
        if not (Pa == P1 and Pb == P1): fails.append(("subs order", C)); continue
        p = T.cen2                                         # doubled centroid; rho(vertex v) = p - v
        rho_sq = lambda s: (p[0] - 1 - s[0], p[1] - 1 - s[1])
        if {rho_sq(s) for s in Tp} != set(Tm): fails.append(("rho T1+ != T1-", C)); continue
        Q = Tp & Tm
        c4 = 2 * (P1[0] + P2[0] + P3[0]) - C[0]
        if bool(Q) != (c4 > 0 and P1[0] > 1): fails.append(("Q nonempty iff", C)); continue
        if not Q:
            st[f"{kind}: no overlap"] += 1
            if kind == "general" and c4 == 0:
                # degenerate Q_4^-: one-point footprints of the line-subtiles of T_1^+ and of T_1^-
                def line_pts(sh):
                    t = get(P1)
                    return {(pt[0] // 2 + sh[0], pt[1] // 2 + sh[1]) for (P, s2, pt) in t.subs if s2 is None}
                shp = T.subs[0][1]; shm = T.subs[1][1]
                common = line_pts(shp) & line_pts(shm)
                if len(common) != 1: fails.append(("isoDeg: Q_4^- = S_4^+ point not unique", C, len(common))); continue
                v = common.pop()
                ok = all(s in Tp or s in Tm for s in sq_at(v))
                st[f"general, c4 = 0: vertex-form isolatetwin at the degenerate point {'holds' if ok else 'FAILS'}"] += 1
            continue
        A = Tp - Q; B = Tm - Q
        for nm, S in (("T1+", Tp), ("T1-", Tm), ("Q", Q), ("A", A), ("B", B)):
            if not pinchfree_disc(S): fails.append((f"{nm} not a pinch-free disc", C))
        U = Tp | Tm
        E = all((q[0] + d[0], q[1] + d[1]) in U for q in Q for d in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        iso = all(s in U for v in verts(Q) for s in sq_at(v))
        st[f"{kind}: (E) {'holds' if E else 'FAILS'}; vertex-form isolatetwin {'holds' if iso else 'FAILS'}"] += 1
        if not E: fails.append(("(E)", C)); continue
        # X
        W = interior(T.S)
        for P, S in placed: W -= interior(S)
        X = W & verts(Q)
        x = min(X) if X else None
        ok = len(X) == 2 and (p[0] - x[0], p[1] - x[1]) in X and (2 * x[0], 2 * x[1]) != tuple(p)
        if not ok: fails.append(("|X| = 2, X = {x, rho x}", C, sorted(X))); continue
        # X2: label-change vertices of dQ (Step 2)
        lab = {}
        for (e, o) in edges_out(Q):
            if o in A: l = "+"
            elif o in B: l = "-"
            else: l = "?"
            for v in e: lab.setdefault(v, []).append(l)
        if any(len(ls) != 2 for ls in lab.values()): fails.append(("dQ vertex not on exactly 2 boundary edges", C)); continue
        X2 = {v for v, ls in lab.items() if ls[0] != ls[1]}
        if X2 != X: fails.append(("X != label-change vertices", C, sorted(X), sorted(X2))); continue
        # shapes
        if kind == "ford":
            b0, _ = is_block(T.S); bq, (qx, qy, w) = is_block(Q)
            cq = [(qx, qy), (qx + w, qy), (qx, qy + w), (qx + w, qy + w)]
            if not (b0 and bq and X <= set(cq)): fails.append(("ford shape / X at corners of Q", C)); continue
        if kind == "diamond":
            k = 1
            while 2 * k * (k + 1) < C[0]: k += 1
            # build D_k around the doubled centroid directly
            def D(k):
                out = set()
                for X0 in range(p[0] // 2 - k - 2, p[0] // 2 + k + 3):
                    for Y0 in range(p[1] // 2 - k - 2, p[1] // 2 + k + 3):
                        if abs(2 * X0 + 1 - p[0]) + abs(2 * Y0 + 1 - p[1]) <= 2 * k: out.add((X0, Y0))
                return out
            if 2 * k * (k + 1) != C[0] or set(T.S) != D(k) or set(Q) != D(k - 2): fails.append(("diamond shape", C)); continue
            # offset of T_1^+ (doubled): centroid of Tp minus p
            sx = sum(2 * s[0] + 1 for s in Tp); sy = sum(2 * s[1] + 1 for s in Tp)
            off = (sx // len(Tp) - p[0], sy // len(Tp) - p[1])     # doubled; = +-(0, 2) or +-(2, 0)
            u = (off[1] // 2, -off[0] // 2)                         # orthogonal unit vector
            want = {((p[0] + 2 * (k - 2) * u[0]) // 2, (p[1] + 2 * (k - 2) * u[1]) // 2),
                    ((p[0] - 2 * (k - 2) * u[0]) // 2, (p[1] - 2 * (k - 2) * u[1]) // 2)}
            if abs(off[0]) + abs(off[1]) != 2 or X != want: fails.append(("diamond X position", C, sorted(X), sorted(want))); continue
        st[f"{kind}: overlap, |X| = 2, X = {{x, rho x}}, X = Step-2 change vertices, shape ok"] += 1
    out = [f"r9_xcheck.py: {len(tiles)} circles with 1 < c <= {K} (tiles: analysis/referee_8/ref8_tiles.py)",
           f"  Ford lattice algebra: v13 = +q1, v32 = -i q2 for all 1 <= q1, q2 < 60 ({len(alg)} pairs)"]
    for k_, v_ in sorted(st.items()): out.append(f"  {k_}: {v_}")
    for k_, v_ in Counter(f[0] for f in fails).items(): out.append(f"  FAIL {k_}: {v_}")
    seen = set()
    for f in fails:
        if f[0] not in seen: seen.add(f[0]); out.append(f"    first: {f}")
    out.append("RESULT: " + ("PASS" if not fails else "FAIL"))
    print("\n".join(out))
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 200))
