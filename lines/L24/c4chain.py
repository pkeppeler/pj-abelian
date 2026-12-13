# L24 (B-F, c4 > 0), route (a) step 1: are the Def. 7.1 data affine in the chain index k along the Apollonian chain on
# {A, Y} (L21 c4p_series.py series, logic copied read-only)?  For each chain X_0 <- X_1 <- ... (X_k has parents A, Y,
# X_{k-1}), in X_k's canonical frame (all X_k frames agree with A's canonical frame up to translation, since A's piece
# is the canonical A tile translated), record:
#   - the lattice vectors u (q.nb) for the parent slots of A, Y and pred = X_{k-1} (both signs);
#   - for every level-1 piece P of X_k (role A/Y/pred, label): 2 t_P - D_X (doubled offset from the centroid) and
#     t_P - t_A* (offset from the junction's A piece; A* = the A piece of label lab_A of the first junction);
# and test second differences in k over every 3 consecutive chain members (only chains with Y in {U, F, D} and >= 3
# members; Y generic reported separately). Usage: python3 c4chain.py K
import sys, os, math
_h = os.environ.get("L21_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L21"))
sys.path.insert(0, os.path.join(_h, "..", "L27"))
from boundary_check import *
from collections import Counter, defaultdict

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    def ctype(C):
        if C[0] == 0: return "L"
        if C[0] <= 1: return "U"
        if C not in quads: return "?"
        if not fd.get(C, False): return "g"
        return "F" if any(c[0] == 0 for c in quads[C].P) else "D"
    # chains on {A, Y}: X generic with parents A (Ford), Y, pred, pred generic with parents containing A and Y
    st = Counter(); chains = {}
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        c4 = 2 * sum(p[0] for p in q.P) - q.C[0]
        if c4 == 0: continue
        for Ac in q.P:
            if ctype(Ac) != "F": continue
            others = [p for p in q.P if p != Ac]
            if len(others) != 2: continue
            Y, pred = sorted(others, key=lambda c: c[0])
            if ctype(Y) not in ("U", "F", "D", "g"): continue
            # extend chain downward: is pred itself a chain member on {A, Y}?
            chains.setdefault((Ac, Y), set()).add(q.C)
    data = []
    for (Ac, Y), members in chains.items():
        # order members along the chain by curvature; keep maximal runs X_{k-1} -> X_k (pred link)
        ms = sorted(members, key=lambda C: C[0])
        succ = {}
        for C in ms:
            P = quads[C].P; pr = [p for p in P if p not in (Ac, Y)]
            if len(pr) == 1 and pr[0] in members: succ[pr[0]] = C
        starts = [C for C in ms if C not in succ.values()]
        for s0 in starts:
            run = [s0]
            while run[-1] in succ: run.append(succ[run[-1]])
            if len(run) >= 3: data.append((Ac, Y, run))
    st[("chains with >= 3 members", )] = len(data)
    for Ac, Y, run in data:
        yt = ctype(Y)
        feats = []
        for C in run:
            q = quads[C]; W = full_world(q, (0, 0), (0, 0), 0)
            pr = [p for p in q.P if p not in (Ac, Y)][0]
            role = lambda c: "A" if c == Ac else ("Y" if c == Y else ("pred" if c == pr else "?"))
            f = {}
            for i, P in enumerate(q.P):
                for sgn in (0, 1):
                    f[("u", role(P), sgn)] = q.nb[2 * i + sgn][0]
            pcs = [p for p in W if p["pid"] == 0]
            Aps = sorted([p for p in pcs if p["C"] == Ac], key=lambda p: str(p["lab"]))
            for p in pcs:
                key = (role(p["C"]), p["lab"][1])
                f[("2t-D", key)] = gs(gk(2, p["t"]), q.D)
                for a in Aps:
                    f[("t - tA" + a["lab"][1], key)] = gs(p["t"], a["t"])
            feats.append(f)
        keys = set(feats[0])
        for f in feats[1:]: keys &= set(f)
        for key in keys:
            ok = all(ga(gs(feats[j + 2][key], gk(2, feats[j + 1][key])), feats[j][key]) == (0, 0) for j in range(len(feats) - 2))
            st[("Y type", yt, "feature", key[0], "affine in k", ok)] += 1
        miss = set().union(*[set(f) for f in feats]) - keys
        if miss: st[("Y type", yt, "features not present at every k (role relabel?)", len(miss))] += 1
    for k, v in sorted(st.items(), key=str): print(" ", k, v)

main()
