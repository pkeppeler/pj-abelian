"""R21: independent symbolic re-derivation of P1 (Claim 7.5 triangles) in both orientations, with T5 restricted to the
rotation pairs of the centre quadruple's stored clockwise order. Written from the formulas only (referee_17 sec. 1.2,
REPORT 11.5/11.11); uses no L23 matcher. Exact (sympy), v21 = a + ib, v32 = c + id, v13 = -v21 - v32.
Positions (relative to cent T0):  w_i = (v_kj - i v_kj)/2, (k, j) = (3,2), (1,3), (2,1) for i = 1, 2, 3;
  T_i^+- = +-w_i;  R_i^0 = w_i + v_0k, R_i^1 = w_i - v_0j, R_i^2 = -w_i - v_0k, R_i^3 = -w_i + v_0j ((i,j,k) rotations);
  v_10 = v13 - i v21, v_20 = v21 - i v32, v_30 = v32 - i v13, v_0i = i v_i0.
Smaller quadruples (Lemma 5.1(c): v(child, parent) = i v(parent, child)):
  Q1 = (C1; C4, C2, C3), stored order (4, 2, 3) by the successor rule, both orientations.
      parent->C1 vectors: v(2,1) = v21, v(3,1) = -i v13, v(4,1) = -(v(2,1) + v(3,1)).
  Q2, Annals order: (2; 3), v(3,2) = v32.   Q2, mirror order: (3; 2), v(2,3) = -i v32 (only change, REPORT 11.11).
T4 (centre X of circle D0, parent Di): Y = X + i^s v_i0 (circle D0), Z = X + i^s (v_i0 + v_0i)/2 (circle Di).
T5: Y = X + i^s (v_i0 + v_0i)/2 (circle Di), Z = X + i^s (v_j0 - v_0j)/2 (circle Dj), (i, j) a rotation pair of D0's
    stored order (Annals l.1475; R16's rotation-pair FIX, referee_17 sec. 7.2).
Runs: ANNALS (figure triangles), MIRROR (triangles relabelled by mren), and mutants:
  MUT-noPhi   mirror genealogy, triangles NOT relabelled            (expect failures: L23's P1x control says 4)
  MUT-revT5   T5 only for the REVERSED pairs (j, i)                  (expect the 6 T5 triangles to fail)
  MUT-v23     mirror, Q2's vector with the Annals sign (v(2,3) = +i v32). NOT a valid mutant: T4 at all rotations i^s is
              invariant under v -> i^m v, so the sign of v23 is invisible to P1m. Recorded to show this (expect 18/18).
  MUT-Q2vec   mirror, Q2's parent vector replaced by v21 (a wrong vector)  (expect the 4 Q2 triangles to fail)
Usage: python3 r21_p1sym.py L23_DIR    (L23_DIR only for fig_tile4_adjacency.txt)"""
import sys, os, itertools
import sympy as sp
a, b, c, d = sp.symbols("a b c d", real=True); I = sp.I
v21 = a + I * b; v32 = c + I * d; v13 = -v21 - v32
w = {1: (v32 - I * v32) / 2, 2: (v13 - I * v13) / 2, 3: (v21 - I * v21) / 2}
vi0 = {1: v13 - I * v21, 2: v21 - I * v32, 3: v32 - I * v13}; v0 = {i: I * vi0[i] for i in vi0}
pos = {}
for (i, j, k) in ((1, 2, 3), (2, 3, 1), (3, 1, 2)):
    pos["T%d+" % i] = (i, w[i]); pos["T%d-" % i] = (i, -w[i])
    pos["R%d0" % i] = (i, w[i] + v0[k]); pos["R%d1" % i] = (i, w[i] - v0[j])
    pos["R%d2" % i] = (i, -w[i] - v0[k]); pos["R%d3" % i] = (i, -w[i] + v0[j])
def zero(e): return sp.expand(e) == 0
def mren(n):
    k, i, r = n[0], int(n[1]), n[2:]
    return k + str({1: 1, 2: 3, 3: 2}[i]) + (r if k == "T" else str((1, 0, 3, 2)[int(r)]))

def quads(orient, mut=None):
    """centre circle -> (stored order, {parent: v(parent -> centre)})"""
    p1 = {2: v21, 3: -I * v13}; p1[4] = -(p1[2] + p1[3])
    Q = {1: ((4, 2, 3), p1)}
    if orient == "annals": Q[2] = ((3,), {3: v32})
    else: Q[3] = ((2,), {2: (I * v32 if mut == "v23" else v21 if mut == "Q2vec" else -I * v32)})
    return Q
def rotpairs(order, rev=False):
    n = len(order); pr = {(order[m], order[(m + 1) % n]) for m in range(n)} if n >= 2 else set()
    return {(y, x) for (x, y) in pr} if rev else pr
def match(tri, Q, rev=False):
    hits = []
    for X, Y, Z in itertools.permutations(tri):
        (cX, oX), (cY, oY), (cZ, oZ) = pos[X], pos[Y], pos[Z]
        if cX not in Q: continue
        order, vv = Q[cX]
        for s in range(4):
            r = I ** s
            for Di, v in vv.items():
                h = (v + I * v) / 2
                if cY == cX and cZ == Di and zero(oY - oX - r * v) and zero(oZ - oX - r * h): hits.append(("T4", X, Y, Z, s, Di))
                for (pi, pj) in rotpairs(order, rev):
                    if pi != Di or cY != Di or cZ != pj: continue
                    vj = vv[pj]
                    if zero(oY - oX - r * h) and zero(oZ - oX - r * (vj - I * vj) / 2): hits.append(("T5", X, Y, Z, s, pi, pj))
    return hits

fig = os.path.join(sys.argv[1], "fig_tile4_adjacency.txt")
names, E = [], set()
for ln in open(fig):
    p = ln.split()
    if p and p[0] == "TILE": names.append(p[1])
    elif p and p[0] == "EDGE": E.add(frozenset(p[1:3]))
tris = [t for t in itertools.combinations(sorted(names), 3) if all(frozenset(x) in E for x in itertools.combinations(t, 2))]
scope = [t for t in tris if any(x[0] == "R" for x in t)]
res = {}
def run(label, orient, relabel, mut=None, rev=False, show=False):
    Q = quads(orient, mut); ok = 0; kinds = {}
    for t in scope:
        tt = tuple(mren(x) for x in t) if relabel else t
        h = match(tt, Q, rev)
        if h: ok += 1; kinds[h[0][0]] = kinds.get(h[0][0], 0) + 1
        if show: print("  ", label, t, "->", tt, "->", h[0] if h else "NO MATCH")
    res[label] = ok
    print("%-10s %2d/%d triangles are exact T4/T5 instances (first-hit kinds %s)" % (label, ok, len(scope), kinds))
run("ANNALS", "annals", False, show=True)
run("MIRROR", "mirror", True, show=True)
run("MUT-noPhi", "mirror", False)
run("MUT-revT5", "annals", False, rev=True)
run("MUT-revT5m", "mirror", True, rev=True)
run("MUT-v23", "mirror", True, mut="v23")
run("MUT-Q2vec", "mirror", True, mut="Q2vec")
ok = res["ANNALS"] == res["MIRROR"] == res["MUT-v23"] == len(scope) and \
     all(res[k] < len(scope) for k in res if k.startswith("MUT") and k != "MUT-v23")
print("# RESULT", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
