"""L21 P1: test, on every single tile T_C with 1 < c <= K, each hypothesis and each step of the proof that
|X| <= 2 (lines/L21/P1_single_tiles.md). Tiles from lines/L20/gtiles.py (doubled coordinates: a square is stored by
its doubled centre, its corners are centre +-1 +-1i; cent(T_C) = 0).

Notation: T_0 = T_C, subtiles T_i^+-; Q := T_1^+ cap T_1^-; A := T_1^+ - Q; B := T_1^- - Q; rho = rotation by
180 degrees about 0; Z = int T_0, F = union of subtile interiors, W = Z - F; X := W cap foot(Q).
Hypotheses (H*) and steps (S*) checked (overlap case, Q nonempty):
  H0  every non-degenerate subtile is a pinch-free disc;
  H1  Q nonempty iff c4 > 0 and c1 > 1; Q = canonical tile of C4 (Soddy precursor) placed at centroid 0
      (so |Q| = c4, rho Q = Q), Q a pinch-free disc;
  H2  the only overlapping pair of non-degenerate subtiles is (T_1^+, T_1^-);
  H3  A (and B) is a pinch-free disc;
  H4  (E): every square sharing an EDGE with Q lies in T_1^+ cup T_1^-;
  H4' (Claim c.isolatetwin, full form): every square sharing a VERTEX with Q lies in T_1^+ cup T_1^-.
      Annals claims it only in the general case; recorded per case type, not required.
  S1  the edges of the cycle dQ with outside square in A (label +) form ONE arc (so exactly 2 label changes);
  S2  the two label-change vertices form one rho-orbit; rho T_1^+ = T_1^- (rho = rotation about cent T_0 = 0);
  S3  X is contained in the set of label-change vertices (so |X| <= 2);  also recorded: |X| = 2.
Shape lemmas for the degenerate cases (S-ford, S-diamond):
  ford     (a parent is a line): T_0 is a q x q block of squares; T_1^+- are q1 x q1 blocks at two opposite corners,
           the other non-degenerate pair are q2 x q2 blocks at the other two corners (q = q1 + q2).
  diamond  (two unit parents): T_0 = D_k := {centres (x, y) in (Z + 1/2)^2 : |x| + |y| <= k}, c = 2k(k+1), and
           T_1^+- = D_{k-1} +- e for a unit vector e (in square units), T_2^+-, T_3^+- single squares.
Usage: python3 p1_check.py K [--log]     (exit status nonzero on failure)
"""
import sys, os
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "L20"))
import gtiles as G

SQ = ((1, 1), (-1, 1), (-1, -1), (1, -1))   # the 4 squares at a vertex, cyclic order (doubled offsets)
E4 = ((2, 0), (0, 2), (-2, 0), (0, -2))

def sqs_at(v): return [(v[0] + a, v[1] + b) for a, b in SQ]

def pinchfree_disc(T):
    if not G.is_disc(T): return False
    for v in G.foot(T):
        m = [q in T for q in sqs_at(v)]
        if sum(m) == 2 and m[0] == m[2]: return False
    return True

def boundary_cycle(Q):
    """boundary edges of Q (pinch-free disc) in cyclic order: list of (start vertex, end vertex, outside square)"""
    nxt = {}
    for q in Q:
        for (a, b) in (((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1)), ((-1, -1), (1, -1))):  # ccw
            u = (q[0] + a[0], q[1] + a[1]); w = (q[0] + b[0], q[1] + b[1])
            o = (u[0] + w[0] - q[0], u[1] + w[1] - q[1])          # square across the edge uw
            if o not in Q:
                if u in nxt: raise AssertionError("dQ not a simple cycle (pinch)")
                nxt[u] = (w, o)
    start = min(nxt); cyc = []; u = start
    while True:
        w, o = nxt[u]; cyc.append((u, w, o)); u = w
        if u == start: break
    if len(cyc) != len(nxt): raise AssertionError("dQ not one cycle")
    return cyc

def kind(nd):
    cs = sorted(p[0] for p in nd.P)
    if cs[0] == 0: return "ford"
    if cs[1] == 1: return "diamond"
    return "general"

def block(T):
    """(side, (xmin, ymin)) if T is a full square block, else None"""
    xs = [s[0] for s in T]; ys = [s[1] for s in T]
    w = (max(xs) - min(xs)) // 2 + 1; h = (max(ys) - min(ys)) // 2 + 1
    if w != h or w * h != len(T): return None
    return w, (min(xs), min(ys))

def ford_shape(nd, subs):
    T0 = nd.tile; b0 = block(T0)
    if b0 is None: return False
    q, (x0, y0) = b0
    nz = [(lab, sg, Tp) for (lab, sg, Tp) in subs]
    q1 = int(round(nd.P[0][0] ** 0.5))
    if q1 * q1 != nd.P[0][0]: return False
    corners = {(x0, y0), (x0 + 2 * (q - 1), y0), (x0, y0 + 2 * (q - 1)), (x0 + 2 * (q - 1), y0 + 2 * (q - 1))}
    got = []
    for (lab, sg, Tp) in nz:
        b = block(Tp)
        if b is None: return False
        side, (a0, c0) = b
        cs = {(a0, c0), (a0 + 2 * (side - 1), c0), (a0, c0 + 2 * (side - 1)), (a0 + 2 * (side - 1), c0 + 2 * (side - 1))}
        cc = cs & corners
        if len(cc) != 1: return False
        got.append((lab, side, cc.pop()))
    if len(got) != 4: return False
    one = [g for g in got if g[0] == 1]; oth = [g for g in got if g[0] != 1]
    if any(g[1] != q1 for g in one) or any(g[1] != q - q1 for g in oth): return False
    (_, _, ca), (_, _, cb) = one
    return ca[0] != cb[0] and ca[1] != cb[1]          # opposite corners

def D(k, sh=(0, 0)):
    """doubled centres of D_k shifted by sh (doubled)"""
    out = set()
    for x in range(-2 * k + 1, 2 * k, 2):
        for y in range(-2 * k + 1, 2 * k, 2):
            if abs(x) + abs(y) <= 2 * k: out.add((x + sh[0], y + sh[1]))
    return frozenset(out)

def diamond_shape(nd, subs):
    k = 1
    while 2 * k * (k + 1) < nd.c: k += 1
    if 2 * k * (k + 1) != nd.c or nd.tile != D(k): return False
    one = [Tp for (lab, sg, Tp) in subs if lab == 1]
    if len(one) != 2 or {Tp for Tp in one} not in ({D(k - 1, (0, 2)), D(k - 1, (0, -2))}, {D(k - 1, (2, 0)), D(k - 1, (-2, 0))}):
        return False
    return all(len(Tp) == 1 for (lab, sg, Tp) in subs if lab != 1)

def run(K):
    nodes = G.build_all(K)
    st = Counter(); fails = []
    for C in sorted(nodes):
        nd = nodes[C]; T0 = nd.tile; kd = kind(nd)
        subs = [(lab, sg, Tp) for (P, d, Tp, sg, lab) in nd.subs if Tp is not None]
        tag = (C, kd)
        if kd == "ford" and nd.P[0][0] > 1:
            if not ford_shape(nd, subs): fails.append(("S-ford shape", tag))
            else: st["ford: shape lemma"] += 1
        if kd == "diamond":
            if not diamond_shape(nd, subs): fails.append(("S-diamond shape", tag))
            else: st["diamond: shape lemma"] += 1
        if any(not pinchfree_disc(Tp) for (lab, sg, Tp) in subs): fails.append(("H0", tag)); continue
        T1 = {sg: Tp for (lab, sg, Tp) in subs if lab == 1}
        c1 = nd.P[0][0]; c4 = 2 * sum(p[0] for p in nd.P) - nd.c
        if len(T1) == 2 and frozenset((-q[0], -q[1]) for q in T1["+"]) != T1["-"]:
            fails.append(("rho T_1^+ != T_1^-", tag)); continue
        if len(T1) == 2: st["rho T_1^+ = T_1^- checked"] += 1
        Q = (T1["+"] & T1["-"]) if len(T1) == 2 else frozenset()
        own = Counter(q for (lab, sg, Tp) in subs for q in Tp)
        if {q for q, n in own.items() if n > 1} != set(Q): fails.append(("H2", tag)); continue
        if bool(Q) != (c4 > 0 and c1 > 1): fails.append(("H1 nonempty iff", tag)); continue
        if not Q: st[f"{kd}: no overlap"] += 1; continue
        C4 = G.soddy(nd.C, *nd.P)
        if Q != G.tile_of(nodes, C4): fails.append(("H1 Q = tile of C4", tag)); continue
        if not pinchfree_disc(Q): fails.append(("H1 Q pinch-free disc", tag)); continue
        A = T1["+"] - Q; B = T1["-"] - Q
        if not (pinchfree_disc(A) and pinchfree_disc(B)): fails.append(("H3", tag)); continue
        if any((q[0] + e[0], q[1] + e[1]) not in T1["+"] | T1["-"] for q in Q for e in E4):
            fails.append(("H4 (E)", tag)); continue
        iso = all(s in T1["+"] or s in T1["-"] for v in G.foot(Q) for s in sqs_at(v))
        st[f"{kd}: H4' full isolatetwin {'holds' if iso else 'FAILS (allowed)'}"] += 1
        if kd == "general" and not iso: fails.append(("H4' isolatetwin in the general case (Annals claim)", tag))
        cyc = boundary_cycle(Q)
        lab = ["+" if o in A else "-" for (u, w, o) in cyc]
        ch = [cyc[i][0] for i in range(len(cyc)) if lab[i - 1] != lab[i]]
        if len(ch) != 2: fails.append(("S1 + edges not one arc", tag, len(ch))); continue
        a, b = ch
        if (a[0] + b[0], a[1] + b[1]) != (0, 0): fails.append(("S2 not a rho-orbit", tag))
        Z = G.interior_boundary(T0)[0]
        Fs = set()
        for (l_, s_, Tp) in subs: Fs |= G.interior_boundary(Tp)[0]
        X = (Z - Fs) & G.foot(Q)
        if not X <= set(ch): fails.append(("S3 X not within the label-change vertices", tag))
        st[f"{kd}: overlap, H0-H4 and S1-S3 hold; |X| = {len(X)}"] += 1
        if len(X) != 2: fails.append(("|X| != 2 (not needed for G5)", tag, len(X)))
    return nodes, st, fails

if __name__ == "__main__":
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    nodes, st, fails = run(K)
    out = [f"p1_check.py: {len(nodes)} circles with 1 < c <= {K} (lines/L20/gtiles.py tiles)"]
    for k, v in sorted(st.items()): out.append(f"  {k}: {v}")
    fk = Counter(f[0] for f in fails)
    for k, v in fk.items(): out.append(f"  FAIL {k}: {v}")
    shown = set()
    for f in fails:
        if f[0] not in shown: shown.add(f[0]); out.append(f"    smallest: {f}")
    out.append("RESULT: " + ("PASS" if not fails else "FAIL"))
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(HERE, f"p1_check_{K}.log"), "w").write("\n".join(out) + "\n")
    sys.exit(1 if fails else 0)
