"""L32: the time-boxed attack on 11.18's even-s nesting lemma NL (c(i,s) inside Y), depth-2 identity route. NEGATIVE.

What would count as closing it by identities: a FIXED labelled matching, the same for every circle of a type
(orientation, i, s), of c(i,s) as a union of pieces of Y's Def. 9.3 tree (each c-piece EQUAL to a Y-piece at a fixed
label path), because only equalities of same-circle placements are linear identities. Depth 1 fails (L23 M49,
annals_r2_nest.log). This script measures, on the real tiles, the depth such a matching needs:
  c-depth: how far c must be decomposed until every sub-tile EQUALS a piece of Y's tree;
  Y-depth: the deepest Y-piece used; and, for the C3 cell (c equal to a single Y-piece), the label path to it.
If the depths grow with c0 and the label paths differ within one type, no finite identity table closes NL.
Usage: python3 nest_depth.py K"""
import sys, os, itertools
from collections import Counter, defaultdict
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_h, "..", "L23"))
K = int(sys.argv[1]); sys.argv = ["x", "--unit"]
import annals_succ as S, annals_odo as AO
from annals_odo import gi, verts_of
S.UNIT = True
quads = AO.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
def tile(C, t): return frozenset((a + t[0], b + t[1]) for a, b in get(C).sq)
def subs(C, t):
    if C[0] <= 1 or C not in quads: return []
    return [(u, (t[0] + u["t"][0], t[1] + u["t"][1])) for u in quads[C].subs if not u["deg"]]
def ypath(t_sq, C, t, maxd=16):
    """labels of the chain of Y-pieces containing t_sq, until one EQUALS t_sq (None if never)"""
    path = []
    while True:
        if tile(C, t) == t_sq: return path
        nxt = [(u, t2) for (u, t2) in subs(C, t) if t_sq <= tile(u["C"], t2)]
        if not nxt or len(path) >= maxd: return None
        u, t2 = nxt[0]
        rank = sorted([p[0] for p in quads[C].P], reverse=True).index(u["C"][0]) + 1
        path.append("T%d%s/r%d" % (list(quads[C].P).index(u["C"]) + 1, u["lab"][1], rank)); C, t = u["C"], t2
def cdepth(C, t, YC, Yt, k=0):
    p = ypath(tile(C, t), YC, Yt)
    if p is not None: return (0, len(p))
    ps = subs(C, t)
    if not ps or k > 14: return None
    r = [cdepth(u["C"], t2, YC, Yt, k + 1) for (u, t2) in ps]
    if any(x is None for x in r): return None
    return (1 + max(x[0] for x in r), max(x[1] for x in r))
st = Counter(); paths = defaultdict(Counter); rng = defaultdict(list)
for q in sorted(quads.values(), key=lambda q: q.C[0]):
    if not (S.generic(q) or S.mirror(q)): continue
    T, META = S.config(q, quads)
    for face, src in S.faces(q):
        (x,) = tuple(set.intersection(*[verts_of(T[n]) for n in src]))
        piece = lambda m: (META[m][0], (META[m][1].D[0] + 2 * META[m][2][0], META[m][1].D[1] + 2 * META[m][2][1]))
        ins = S.instance([piece(n) for n in src], quads)
        if ins is None or ins[0] != "T4" or ins[3] % 2: continue
        kind, ix, D0, s_ = ins; Q = quads[D0]
        if any(p[0] == 0 for p in Q.P) or sum(1 for p in Q.P if p[0] == 1) >= 2: continue
        o = "M" if S.mirror(Q) else "A"
        Yn = [n for j_, n in enumerate(src) if j_ != ix and META[n][0] == D0][0]
        Zn = [n for n in src if META[n][0] != D0][0]; i = list(Q.P).index(META[Zn][0]) + 1
        tX = META[src[ix]][2]; Yt = META[Yn][2]
        TQ, MQ = S.config(Q, quads); vq, _ = AO.vi0(Q); L1, L2 = gi(vq[0]), gi(vq[1])
        m = (i + 1) % 3 + 1; E = {1: (1, 0), 2: (0, 1), 3: (-1, -1)}[i % 3 + 1]
        nm, ab = ("T%d-" % m, (-E[0], -E[1])) if s_ == 0 else ("T%d+" % m, E)
        mu = (ab[0] * L1[0] + ab[1] * L2[0], ab[0] * L1[1] + ab[1] * L2[1])
        cC = MQ[nm][0]; ct = (MQ[nm][2][0] + tX[0] + mu[0], MQ[nm][2][1] + tX[1] + mu[1])
        typ = (o, "i=%d" % i, "s=%d" % s_, "cell " + nm)
        if nm[:2] == "T1":
            st[typ + ("C1 cell: tilde/straddling, depth not measured",)] += 1; continue
        r = cdepth(cC, ct, D0, Yt)
        st[typ + ("(c-depth, Y-depth)", r)] += 1
        if r: rng[typ].append((Q.C[0], r))
        if r and r[0] == 0: paths[typ][" ".join(ypath(tile(cC, ct), D0, Yt))] += 1
for k in sorted(st, key=str): print("  ", k, st[k])
print("\nDepth vs c0 (Q's curvature), per type: max (c-depth, Y-depth) in c0 bands of 150")
for typ, L in sorted(rng.items()):
    b = defaultdict(lambda: (0, 0))
    for c0, (cd, yd) in L: k = c0 // 150; b[k] = (max(b[k][0], cd), max(b[k][1], yd))
    print("  ", typ, {"c0<%d" % (150 * (k + 1)): v for k, v in sorted(b.items())})
print("\nC3/C2 cells EQUAL to a single Y-piece: distinct label paths per type (Y's tree, slot+sign/rank)")
for typ, P in sorted(paths.items()):
    print("  ", typ, "%d distinct paths, lengths %s" % (len(P), sorted({len(p.split()) for p in P})))
    for p, n in sorted(P.items(), key=lambda kv: (len(kv[0]), kv[0]))[:3]: print("      e.g. %s  (%d rows)" % (p, n))
ok = any(len(P) > 1 for P in paths.values())
print("# OBSTRUCTION", "CONFIRMED: within one type the realisation (label path / depth) varies with the circle" if ok else "not shown")
