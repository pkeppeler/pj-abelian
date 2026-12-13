"""L27 (T7-D), chain family DDg (parents D_k, D_{k-1}, Y generic; Y on the chain of circles tangent to both Diamonds,
starting at the DDU circle Y_1 = child in the gap (D_k, D_{k-1}, U); chain index n >= 2). Same scheme as dug_z3.py:

Step W (witnesses) [cert]: at every level-1 junction x of a DUg circle whose two-square subtile A is a Diamond
(D_k), the squares of B and C at x are owned by Diamond or unit pieces B', C' at depth <= 2 (B' = B if B is D/U,
else the child of B owning the square). This is the Claim 7.6 source-triple structure (T2+ with Q2+, S3-, ...).
Step POS [cert]: the signature (kind and curvature of B', C'; centroids of B', C' and of x relative to cent(A),
doubled) depends on (label triple, k) only, not on n, and is affine in k along each label triple.
Step Z [proved by z3, all k >= kmin]: with A = odd L1 ball of radius k at the origin, B', C' balls/squares at the
affine offsets of POS, every vertex X at which A owns exactly two squares and B', C' own the other two (one each)
is a POLE of A (split axis from SPLIT; every signature is rotated so that the split axis is the x-axis); the pole version is SAT (non-vacuity).
Encoding check [cert]: the encoded footprints of A, B', C' equal the real tiles cell for cell at every (k, n).
Usage: python3 ddg_z3.py K"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *
import z3

def main():
    K = int(sys.argv[1]); global MUT; MUT = 1 if "--mutant" in sys.argv else 0
    quads, units, globs, laps, fd, get = build_all(K)
    isford = {C: any(p[0] == 0 for p in qq.P) for C, qq in quads.items()}
    kind = lambda C: "U" if C[0] == 1 else ("F" if isford.get(C) else "D" if fd.get(C) else "g")
    rad = lambda C: 0 if C[0] == 1 else [m for m in range(1, 400) if 2 * m * (m + 1) == C[0]][0]
    nidx = {}
    def chain_n(q):
        if q.C in nidx: return nidx[q.C]
        ks = sorted(kind(P) for P in q.P)
        if ks in (["D", "D", "U"], ["D", "F", "U"]): nidx[q.C] = 1; return 1
        if ks == ["D", "D", "g"]:
            X = [P for P in q.P if kind(P) == "g"][0]
            Ds = sorted(P for P in q.P if kind(P) == "D")
            if sorted(P for P in quads[X].P if kind(P) == "D") != Ds: nidx[q.C] = None; return None
            r = chain_n(quads[X]); nidx[q.C] = None if r is None else r + 1; return nidx[q.C]
        nidx[q.C] = None; return None
    st = Counter(); fails = []
    sigs = defaultdict(lambda: defaultdict(set))
    axis = {}
    def split_axis(C):
        if C not in axis:
            qa = quads[C]; inn, bd = interior_boundary(qa.sq); ax = None
            for v in bd:
                ms = [s for s in sqs_at(v) if s in qa.sq]
                if len(ms) == 2 and len({id(u) for u in qa.subs if not u["deg"] for s in ms if s in u["sq"]}) == 2:
                    off = gs(gk(2, v), qa.D); ax = "x" if off[1] == 0 else "y"
            axis[C] = ax
        return axis[C]
    def ball(cen, m):
        out = set()
        for a in range(-m - 1, m + 1):
            for b in range(-m - 1, m + 1):
                s = ((cen[0] // 2) + a, (cen[1] // 2) + b)
                if abs(2 * s[0] + 1 - cen[0]) + abs(2 * s[1] + 1 - cen[1]) <= 2 * m: out.add(s)
        return out
    ESQ = (((1, 0), (0, 3)), ((0, 1), (0, 1)), ((-1, 0), (1, 2)), ((0, -1), (2, 3)))
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C] or sorted(kind(P) for P in q.P) != ["D", "D", "g"]: continue
        n = chain_n(q)
        st[("chain index known (parent chain reaches a DDU/DFU circle)", n is not None)] += 1
        if n is None: fails.append(("chain", q.C)); continue
        W = []; world(q, (0, 0), (0, 0), 0, W, maxdepth=2)
        kids = defaultdict(list)
        for i, p in enumerate(W): kids[p["pid"]].append(i)
        lvl1 = kids[0]
        def cent(p):
            D = get(p["C"]).D if p["C"][0] > 1 else (1, 1)
            return ga(D, gk(2, p["t"]))
        def footprint_ok(p):
            c = cent(p)
            if p["C"][0] == 1: return p["sq"] == {((c[0] - 1) // 2, (c[1] - 1) // 2)}
            return p["sq"] == ball(c, rad(p["C"]))
        for x in q.h:
            sq4 = sqs_at(x); own = [[i for i in lvl1 if s in W[i]["sq"]] for s in sq4]
            if any(len(o) != 1 for o in own): continue
            labs = [o[0] for o in own]
            if len(set(labs)) != 3: continue
            for (d, (a_, b_)) in ESQ:
                Bi, Ci = labs[a_], labs[b_]; rest = [k for k in range(4) if k not in (a_, b_)]
                if Bi == Ci or labs[rest[0]] != labs[rest[1]] or labs[rest[0]] in (Bi, Ci): continue
                Ai = labs[rest[0]]
                if kind(W[Ai]["C"]) != "D": continue
                wits = []
                for Xi, si in ((Bi, a_), (Ci, b_)):
                    s = sq4[si]
                    if kind(W[Xi]["C"]) in "DU": wits.append(Xi); continue
                    c = [j for j in kids[Xi] if s in W[j]["sq"] and kind(W[j]["C"]) in "DU"]
                    wits.append(c[0] if c else None)
                okW = all(w is not None for w in wits)
                st[("W witnesses exist", okW)] += 1
                if not okW: fails.append(("W", q.C, x)); continue
                enc = all(footprint_ok(W[i]) for i in [Ai] + wits)
                st[("encoding equals real tiles cell for cell", enc)] += 1
                if not enc: fails.append(("ENC", q.C, x))
                k = rad(W[Ai]["C"]); cA = cent(W[Ai])
                ax_ = split_axis(W[Ai]["C"])
                rot = (lambda v: (v[1], -v[0])) if ax_ == "y" else (lambda v: v)   # normalise: split axis -> x
                sig = (tuple((kind(W[w]["C"]), rad(W[w]["C"]), rot(gs(cent(W[w]), cA))) for w in wits), rot(gs(gk(2, x), cA)),
                       "x")
                sigs[(W[Ai]["lab"], W[Bi]["lab"], W[Ci]["lab"])][(k, n)].add(sig)
    # POS: n-independence per (label triple, k); affinity in k after matching
    models = []
    for lt, d in sorted(sigs.items(), key=str):
        byk = defaultdict(set)
        for (k, n), s in d.items(): byk[k].add(frozenset(s))
        nind = all(len(v) == 1 for v in byk.values())
        st[("POS n-independent per (label triple, k)", nind)] += 1
        if not nind: fails.append(("POS-n", lt)); continue
        ks = sorted(byk)
        # match across k by the sign pattern of the (normalised) junction offset and witness kinds
        sk = lambda s: ((s[1][0] > 0) - (s[1][0] < 0), (s[1][1] > 0) - (s[1][1] < 0), s[0][0][0], s[0][1][0])
        per_k = {k: sorted(next(iter(byk[k])), key=sk) for k in ks}
        # match signatures across k by (kinds, radius-k offsets) order; require same count
        if len({len(v) for v in per_k.values()}) != 1: fails.append(("POS-count", lt)); continue
        for j in range(len(per_k[ks[0]])):
            series = {k: per_k[k][j] for k in ks}
            models.append((lt, j, series))
    st[("model series", len(models))] += 1
    # Z: for each series, fit affine in k (needs >= 2 k values; verified on all), then z3
    kk = z3.Int("k"); X, Y = z3.Ints("X Y")
    def absz(e): return z3.If(e >= 0, e, -e)
    for lt, j, series in models:
        ks = sorted(series)
        if len(ks) < 2:
            st[("Z: single k value (finite check only)", True)] += 1
            continue
        def fit(get_):
            k0, k1 = ks[0], ks[1]; a0, a1 = get_(series[k0]), get_(series[k1])
            dk = k1 - k0
            if (a1 - a0) % dk: return None
            b = (a1 - a0) // dk; a = a0 - b * k0
            if not all(get_(series[k]) == a + b * k for k in ks): return None
            return (a, b)
        fits = {}
        okfit = True
        for name, g in (("xx", lambda s: s[1][0]), ("xy", lambda s: s[1][1]),
                        ("b0x", lambda s: s[0][0][2][0]), ("b0y", lambda s: s[0][0][2][1]), ("b0r", lambda s: s[0][0][1]),
                        ("b1x", lambda s: s[0][1][2][0]), ("b1y", lambda s: s[0][1][2][1]), ("b1r", lambda s: s[0][1][1])):
            f = fit(g)
            if f is None: okfit = False; break
            fits[name] = f
        kinds = {series[k][0][0][0] + series[k][0][1][0] for k in ks}
        axes = {series[k][2] for k in ks}
        okfit = okfit and len(kinds) == 1 and len(axes) == 1
        st[("POS affine in k (series)", okfit)] += 1
        if not okfit: fails.append(("POS-aff", lt, j)); continue
        kb, kc = next(iter(kinds)); ax = next(iter(axes))
        A = lambda e, nm: fits[nm][0] + fits[nm][1] * kk
        sqc = [(X + 1, Y + 1), (X - 1, Y + 1), (X - 1, Y - 1), (X + 1, Y - 1)]
        def inA(S): return absz(S[0]) + absz(S[1]) <= 2 * (kk + MUT)   # MUT = 1 only in the --mutant run (radius m -> m+1)
        def inW(S, which, kd):
            cx, cy, r = A(None, which + "x"), A(None, which + "y"), A(None, which + "r")
            if kd == "U": return z3.And(S[0] == cx, S[1] == cy)
            return absz(S[0] - cx) + absz(S[1] - cy) <= 2 * r
        s = z3.Solver(); s.add(kk >= ks[0])
        # parity (R15 NIT L27-W2): coordinates are doubled offsets from cent(A), and cent(A) is a lattice vertex
        # (SHAPE: D_m is the odd L1 ball about a vertex), so every vertex has X, Y even. This is the only parity
        # constraint; the former dead line '(X + kk) % 2 == 0 if False else True' was a no-op and is removed.
        s.add(X % 2 == 0, Y % 2 == 0)
        nA = z3.Sum([z3.If(inA(S), 1, 0) for S in sqc])
        others = z3.Or([z3.And(z3.Not(inA(sqc[j1])), z3.Not(inA(sqc[j2])), inW(sqc[j1], "b0", kb), inW(sqc[j2], "b1", kc),
                               z3.Not(inW(sqc[j1], "b1", kc)), z3.Not(inW(sqc[j2], "b0", kb)))
                        for j1 in range(4) for j2 in range(4) if j1 != j2])
        split = z3.And(absz(X) == 2 * kk, Y == 0) if ax == "x" else z3.And(X == 0, absz(Y) == 2 * kk)
        pole = z3.And(absz(X) == 2 * kk, Y == 0) if ax == "y" else z3.And(X == 0, absz(Y) == 2 * kk)
        s1 = z3.Solver(); s1.add(s.assertions()); s1.add(nA == 2, others, split)
        r1 = s1.check()
        s2 = z3.Solver(); s2.add(s.assertions()); s2.add(nA == 2, others, pole)
        r2 = s2.check()
        st[("Z: split-tip junction impossible", r1 == z3.unsat)] += 1
        st[("Z: pole version SAT (non-vacuity)", r2 == z3.sat)] += 1
        if r1 != z3.unsat: fails.append(("Z", lt, j, str(r1)))
        if r2 != z3.sat: fails.append(("non-vacuity gate (R15 FIX L27-W1)", lt, j, str(r2)))
    kn = sorted({kn for d in sigs.values() for kn in d})
    print("  (k, n) pairs observed:", kn)
    for k in sorted(st, key=str): print("  ", k, st[k])
    for f in fails[:10]: print("FAIL", f)
    print("RESULT", "PASS" if not fails else "FAIL")

if __name__ == "__main__":
    main()
