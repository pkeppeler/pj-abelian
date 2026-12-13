"""L20 step 3: the referee-5 chain induction, run on the general Annals tiles (all circles of B with c <= K).

A *cluster* is a list of placed copies (circle C', doubled centroid d) of tiles inside the top tile T_C. They are all
(iterated) subtiles of T_C, so Lap g_C at an interior vertex of a copy is that copy's own pattern (Lemma 10.3 recursion,
gtiles.lap_pattern); this is asserted on every vertex used.
  Z(cluster)      = union of the copies' interior vertices;
  sub-pieces      = the non-degenerate subtiles T_i^+- of every copy (Definition 8.1), deduplicated;
  Step A          : with every vertex outside Z burnt and every sub-piece interior vertex frozen, Dhar burning
                    (x burns iff #unburnt neighbours <= Lap g(x) + 2) burns exactly Z minus the sub-piece interiors;
  Step B (groups) : sub-pieces with non-empty interior, grouped by "interiors overlap or are 4-adjacent", form the
                    next-level clusters. We record their shape: one circle? offsets an arithmetic progression?
                    step = (u - i u) for which parent vector u of the copied circle?
If Step A holds for every cluster at every level, the tile interior burns (induction over levels; unit tiles have empty
interior). Also checked: plain Dhar burning of int T_C (finite rigidity, (R_T)).

Usage: python3 chain.py K [--log]     exit status nonzero on any failure.
"""
import sys, os
from collections import Counter
import gtiles as G
HERE = os.path.dirname(os.path.abspath(__file__))
N4 = ((2, 0), (-2, 0), (0, 2), (0, -2))

_cache = {}
def inner_of(nodes, C):
    if C not in _cache:
        T = G.tile_of(nodes, C)
        _cache[C] = G.interior_boundary(T)[0] if T is not None else set()
    return _cache[C]

def copy_interior(nodes, cp):
    C, d = cp
    return {(x[0] + d[0], x[1] + d[1]) for x in inner_of(nodes, C)}

def sub_pieces(nodes, cp):
    C, d = cp
    if C[0] <= 1: return []
    out = []
    for (P, dP, Tp, sg, lab) in nodes[C].subs:
        if Tp is None: continue
        out.append((P, (d[0] + dP[0], d[1] + dP[1])))
    return out

def dhar(region, lap, frozen=frozenset()):
    unb = set(region); changed = True
    while changed:
        changed = False
        for x in list(unb):
            if x in frozen: continue
            k = sum((x[0] + e[0], x[1] + e[1]) in unb for e in N4)
            if k <= lap[x] + 2: unb.discard(x); changed = True
    return unb

def step_label(nodes, C, step):
    """name the doubled step between consecutive copies of circle C as +-2(u - i u) for a parent vector u of C
    (v32 = v(P3,P2), v13 = v(P1,P3), v21 = v(P2,P1); P1 the youngest parent). Consecutive T_i^+ / T_i^- of one tile
    differ by (u - i u) (Definition 8.1), i.e. by 2(u - i u) in doubled coordinates."""
    if C[0] <= 1: return "unit"
    nd = nodes[C]
    for name, u in (("v32", nd.v32), ("v13", nd.v13), ("v21", nd.v21)):
        uu = G.gsub(u, G.gmuli(u))
        for sgn, s in (("+", 1), ("-", -1)):
            if step == (2 * s * uu[0], 2 * s * uu[1]): return sgn + name
    return "other"

def run_circle(nodes, C, stats, fails, maxk):
    nd = nodes[C]
    lap = G.periodic_lap(nd)
    inner = set(nd.lap)
    if dhar(inner, lap): fails.append((C, "plain burning fails")); return
    clusters = [[(C, (0, 0))]]
    level = 0
    while clusters:
        nxt = []
        for cl in clusters:
            stats["clusters"] += 1
            Z = set()
            for cp in cl:
                I = copy_interior(nodes, cp)
                # consistency: the copy's own pattern equals Lap g_C on its interior
                Cc, d = cp
                if Cc[0] > 1:
                    for x in nodes[Cc].lap:
                        y = (x[0] + d[0], x[1] + d[1])
                        if lap[y] != nodes[Cc].lap[x]: fails.append((C, "copy pattern mismatch", cp, y)); return
                Z |= I
            sub = []
            for cp in cl:
                for s in sub_pieces(nodes, cp):
                    if s not in sub: sub.append(s)
            subint = set()
            for s in sub: subint |= copy_interior(nodes, s)
            if not subint <= Z: fails.append((C, "sub-piece interior leaves Z", cl)); continue
            left = dhar(Z, lap, frozen=frozenset(subint))
            if left != subint:
                fails.append((C, "Step A fails", level, cl, sorted(left - subint)[:6], len(left - subint))); continue
            sp = [s for s in sub if s[0][0] > 1 and copy_interior(nodes, s)]
            I = [copy_interior(nodes, s) for s in sp]
            par = list(range(len(sp)))
            def find(i):
                while par[i] != i: par[i] = par[par[i]]; i = par[i]
                return i
            for i in range(len(sp)):
                di = I[i] | {(x[0] + e[0], x[1] + e[1]) for x in I[i] for e in N4}
                for j in range(i + 1, len(sp)):
                    if di & I[j]: par[find(i)] = find(j)
            groups = {}
            for i in range(len(sp)): groups.setdefault(find(i), []).append(sp[i])
            for gr in groups.values():
                types = {cp[0] for cp in gr}
                k = len(gr)
                if k > 1:
                    if len(types) != 1: fails.append((C, "mixed cluster", gr)); continue
                    offs = sorted(cp[1] for cp in gr)
                    dif = {(b[0] - a[0], b[1] - a[1]) for a, b in zip(offs, offs[1:])}
                    if len(dif) != 1: fails.append((C, "non-arithmetic cluster", gr)); continue
                    st = dif.pop()
                    lab = step_label(nodes, gr[0][0], st)
                    # does consecutive overlap happen (interiors intersect) or only adjacency?
                    ov = bool(copy_interior(nodes, (gr[0][0], offs[0])) & copy_interior(nodes, (gr[0][0], offs[1])))
                    stats["chain:" + lab + (":overlap" if ov else ":adjacent")] += 1
                maxk[k] += 1
                nxt.append(gr)
        clusters = nxt
        level += 1

if __name__ == "__main__":
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    nodes = G.build_all(K)
    stats = Counter(); fails = []; maxk = Counter()
    for C in sorted(nodes):
        run_circle(nodes, C, stats, fails, maxk)
    lines = [f"chain.py: {len(nodes)} circles with 1 < c <= {K}; clusters {stats['clusters']}; sizes {dict(sorted(maxk.items()))}"]
    for k, v in sorted(stats.items()):
        if k != "clusters": lines.append(f"  {k}: {v}")
    for f in fails[:30]: lines.append(f"  FAIL {f}")
    lines.append("RESULT: " + ("PASS" if not fails else f"FAIL ({len(fails)})"))
    print("\n".join(lines))
    if "--log" in sys.argv:
        open(os.path.join(HERE, "chain.log"), "w").write("\n".join(lines) + "\n")
    sys.exit(1 if fails else 0)
