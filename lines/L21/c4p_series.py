"""L21 c4p_series.py (JC.md sec. 2.41): do the c4 > 0 slot-2/3 Ford-A junctions (808 at K = 600) split into finitely
many one-parameter series with A fixed (the L27 W2.md sec. 10 AFF route)?
For each such junction (same selection as ford_base.py): X has parents {A, B, C} with A the Ford circle of the two-square
subtile. The series through X with A fixed is the Apollonian chain on the pair {A, Y}, Y = the older of B, C; the newer
one is X's predecessor. Walk back (X <- pred) while pred is generic and its parents contain A and Y; the walk length is
the chain index k, the last circle the base X0. Series key = (A, Y, X0's third parent side). Report: number of series,
size distribution, whether the x-position (in A's frame, units q, q1, q2) is constant along each series, and how many
distinct A / Y types occur. L27/L24 builders read-only.
Usage: python3 c4p_series.py K [--log]"""
import sys, os, math
from collections import Counter, defaultdict
_h = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_h, "..", "L27")); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    def ctype(C):
        if C[0] == 0: return "L"
        if C[0] <= 1: return "U"
        if C not in quads: return "?"
        if not fd.get(C, False): return "g"
        return "F" if any(c[0] == 0 for c in quads[C].P) else "D"
    series = defaultdict(list); st = Counter()
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        c4 = 2 * sum(p[0] for p in q.P) - q.C[0]
        if c4 == 0: continue
        W = full_world(q, (0, 0), (0, 0), 0)
        subs = [i for i, p in enumerate(W) if p["pid"] == 0]
        for x in verts_of(q.sq):
            sq4 = sqs_at(x)
            if not all(s in q.sq for s in sq4): continue
            owners = {s: [i for i in subs if s in W[i]["sq"]] for s in sq4}
            if any(len(o) != 1 for o in owners.values()): continue
            ids = [o[0] for o in owners.values()]
            if len(set(ids)) != 3: continue
            for Ai in set(ids):
                if ids.count(Ai) != 2: continue
                A = W[Ai]
                if ctype(A["C"]) != "F" or A["lab"][0] == 1: continue
                Ac = A["C"]; qA = quads[Ac]
                others = [p for p in q.P if p != Ac]
                if len(others) != 2: st[("A not a parent of X?",)] += 1; continue
                Y, pred = sorted(others, key=lambda c: c[0])      # older (smaller curvature) first
                k, cur, prv = 0, q.C, pred
                while prv in quads and not fd[prv] and Ac in quads[prv].P and Y in quads[prv].P:
                    k += 1; cur = prv; prv = [p for p in quads[prv].P if p not in (Ac, Y)][0]
                # x-position in A's frame
                qq = math.isqrt(Ac[0]); fp = sorted([math.isqrt(c[0]) for c in qA.P if c[0] > 0], reverse=True)
                xA = gs(x, A["t"]); xs = [s_[0] for s_ in qA.sq]; ys = [s_[1] for s_ in qA.sq]
                rel = (xA[0] - min(xs), xA[1] - min(ys))
                def nm(t):
                    for lab, val in (("0", 0), ("q", qq), ("q1", fp[0]), ("q2", fp[1] if len(fp) > 1 else -1)):
                        if t == val: return lab
                    return "other"
                oth = [W[owners[s_][0]] for s_ in sq4 if owners[s_][0] != Ai]
                role = lambda C: "A" if C == Ac else ("Y" if C == Y else ("pred" if C == pred else "?"))
                st[("other owners at x (role, label slot)", tuple(sorted((role(o["C"]), o["lab"][0]) for o in oth)), "Y type", ctype(Y))] += 1
                key = (Ac, Y, prv)
                series[key].append((k, q.C, (nm(rel[0]), nm(rel[1])), A["lab"], ctype(Y), ctype(pred)))
                st[("junction", "A slot", A["lab"][0], "Y type", ctype(Y), "pred type", ctype(pred), "base pred type", ctype(prv))] += 1
    out = ["c4p_series.py: K = %d" % K]
    tot = sum(len(v) for v in series.values())
    out.append("  junctions %d, series (A, Y, base) %d, distinct A %d, distinct (A, Y) %d" % (
        tot, len(series), len({k[0] for k in series}), len({k[:2] for k in series})))
    sz = Counter(len({m[0] for m in v}) for v in series.values())
    out.append("  series by number of distinct chain indices k present: %s" % sorted(sz.items()))
    kmax = Counter(max(m[0] for m in v) for v in series.values())
    out.append("  series by max k: %s" % sorted(kmax.items()))
    sub = defaultdict(set)
    for k_, v in series.items():
        for m in v: sub[(k_, m[3], m[0])].add(m[2])
    per = defaultdict(set)
    for (k_, lab, kk), poss in sub.items(): per[(k_, lab)].add(frozenset(poss))
    const = sum(1 for v in per.values() if len(v) == 1)
    out.append("  (series, A label) whose set of x-positions in A's frame is the same at every k: %d / %d" % (const, len(per)))
    out.append("  junctions per (X, A label): %s" % sorted(Counter(len(p) for p in sub.values()).items()))
    allpos = Counter(p for poss in sub.values() for p in poss)
    out.append("  x-positions (A frame): %s" % sorted(allpos.items()))
    bypos = Counter(len({m[1] for m in v}) for v in series.values())
    out.append("  series by number of X circles: %s" % sorted(bypos.items()))
    # Is X's chain index ever >= 1 (i.e. pred also in the chain)?  How many X are bases (k = 0)?
    out.append("  junctions by k: %s" % sorted(Counter(m[0] for v in series.values() for m in v).items()))
    # the A circles' denominators
    out.append("  A denominators: %s" % sorted(Counter(math.isqrt(k[0][0]) for k in series).items()))
    for k_, v in sorted(st.items(), key=str): out.append("  %s %s" % (k_, v))
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(_h, "c4p_series_%d.log" % K), "w").write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()
