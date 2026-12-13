"""L27 W2.md 10.15: (DT1) for all k, by affinity + exact shapes + z3 (no Lemma S needed).
For every Diamond circle Q = D_k (two unit parents, no line parent) with c <= K and every T4 / T5 placement triple of
Q (Lemma 7.3 placements as in diamond_term.py / L23 annals_succ.instance), group by key
  (chain, kind, s, type of Y, type of Z)      chain = sign of Re(w) - c;  types: Q (= D_k), D (= D_{k-1}), F (c = 4
  block, k = 2 only), U0 / U2 (unit circles (1,1), (1,1+2i)).
Members are modelled as (shape, radius m, doubled centroid relative to cent(T_Q)):
  (SHAPE) a Diamond / c=4 piece of radius m is the odd L1 ball {s : |2s+1-c_x| + |2s+1-c_y| <= 2m}; a unit is one
          square.  Checked exactly against the real footprint at every k in range.
  (AFF)   centroids and radii are affine in k along a key (L23 10.12 AFF + the linear Lemma 7.3 placement rule).
          Checked exactly at every k in range.
  (SPLIT) the split axis of D_k and D_{k-1} is constant along a chain (W2 sec. 7 + L24 Lemma 10.4). Checked.
z3 then proves, for ALL integers k >= k_min of the key:
  (Z1) the triple has exactly one common footprint vertex x (existence and uniqueness), or none at all (keys that are
       not touching at any k in range);
  (Z3) on touching keys, X, Y, Z own the four squares at x exactly once each (the cover used for N3, W2.md 10.13);
  (Z2) for every two-square Diamond member M (radius m): x - cent(M) = +-(2m) e with e an axis unit vector (doubled
       coordinates), i.e. x is a tip of M; pole iff e is perpendicular to M's split axis.
Non-vacuity gates (R15 FIX L27-W1): every UNSAT verdict has a SAT check of the same encoding with the claim removed;
RESULT is FAIL unless all gates are SAT.  --mutant: every Diamond radius m -> m+1 inside z3 (shapes/data unchanged);
this must give RESULT FAIL.
Usage: python3 dt1_z3.py K [--mutant]"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_h, "..", "L23"))
K = int(sys.argv[1]); MUT = 1 if "--mutant" in sys.argv else 0; sys.argv = ["x", "--unit"]
import annals_odo as AO
from annals_odo import ga, gs, gi, gk, verts_of
from collections import Counter
import z3

def main():
    quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
    isdia = lambda C: C in quads and sum(1 for p in quads[C].P if p[0] == 1) >= 2 and all(p[0] > 0 for p in quads[C].P)
    radius = lambda C: 0 if C[0] == 1 else [m for m in range(1, 400) if 2 * m * (m + 1) == C[0]][0]
    def rot(s_, v):
        for _ in range(s_): v = gi(v)
        return v
    def split_axis(C):
        qa = quads[C]; inn, bd = AO.interior_boundary(qa.sq)
        for v in bd:
            ms = [s for s in [(v[0], v[1]), (v[0] - 1, v[1]), (v[0] - 1, v[1] - 1), (v[0], v[1] - 1)] if s in qa.sq]
            if len(ms) != 2: continue
            if len({id(u) for u in qa.subs if not u["deg"] for s in ms if s in u["P"].sq and False} | {i for i, u in enumerate(qa.subs) if not u["deg"] for s in ms if (s[0] - u["t"][0], s[1] - u["t"][1]) in u["P"].sq}) == 2:
                off = (2 * v[0] - qa.D[0], 2 * v[1] - qa.D[1])
                return "x" if off[1] == 0 else "y"
    st = Counter(); fails = []; data = {}
    for Q in sorted(quads.values(), key=lambda q: q.C[0]):
        if not isdia(Q.C): continue
        k = radius(Q.C); chain = "w>c" if Q.C[1][0] > Q.C[0] else "w<c"
        vs, _ = AO.vi0(Q); par = list(zip(Q.P, vs))
        def ptype(P):
            if P == Q.C: return "Q"
            if P[0] == 1: return "U%d" % P[1][1]
            return "F" if P[0] == 4 else "D"
        insts = []
        for s_ in range(4):
            for (Pi, vi) in par:
                insts.append(("T4", s_, (Q.C, rot(s_, gk(2, vi))), (Pi, rot(s_, ga(vi, gi(vi))))))
                for (Pj, vj) in par:
                    if Pj != Pi:
                        insts.append(("T5", s_, (Pi, rot(s_, ga(vi, gi(vi)))), (Pj, rot(s_, gs(vj, gi(vj))))))
        for kind, s_, Y, Z in insts:
            key = (chain, kind, s_, ptype(Y[0]), ptype(Z[0]))
            mem = []
            for (C, off) in ((Q.C, (0, 0)), Y, Z):
                g = get(C); Dt = ga(Q.D, off)
                t = ((Dt[0] - g.D[0]) // 2, (Dt[1] - g.D[1]) // 2)
                sq = {(a + t[0], b + t[1]) for (a, b) in g.sq}
                m = radius(C)
                # SHAPE (absolute coordinates)
                if C[0] == 1: pred = {((Dt[0] - 1) // 2, (Dt[1] - 1) // 2)}
                else:
                    pred = {(a, b) for a in range(Dt[0] // 2 - m - 1, Dt[0] // 2 + m + 2) for b in range(Dt[1] // 2 - m - 1, Dt[1] // 2 + m + 2)
                            if abs(2 * a + 1 - Dt[0]) + abs(2 * b + 1 - Dt[1]) <= 2 * m}
                st[("SHAPE exact", pred == sq)] += 1
                if pred != sq: fails.append(("SHAPE", Q.C, key))
                ax = split_axis(C) if isdia(C) else None
                mem.append((C[0] == 1, m, off, ax, isdia(C), sq))
            common = set.intersection(*[verts_of(m_[5]) for m_ in mem])
            xo = None
            if len(common) == 1:
                (x,) = tuple(common); xo = (2 * x[0] - Q.D[0], 2 * x[1] - Q.D[1])
            data.setdefault(key, {})[k] = ([(u, m, off, ax, dia) for (u, m, off, ax, dia, sq) in mem], len(common), xo,
                                          (Q.D[0] % 2, Q.D[1] % 2))
    def affine(vals):
        ks = sorted(vals); k0, k1 = ks[0], ks[1]
        out = []
        for c in range(len(vals[k0])):
            b = (vals[k1][c] - vals[k0][c]) // (k1 - k0); a = vals[k0][c] - b * k0
            if any(vals[kk][c] != a + b * kk for kk in ks): return None
            out.append((a, b))
        return out
    nZ1 = nZ2 = 0
    for key, byk in sorted(data.items(), key=str):
        ks = sorted(byk)
        if len(ks) < 3: st[("key with < 3 values of k (k=2 only: F parent)", key[3:])] += 1; continue
        # constancy: member types, Diamond flags, split axes, number of common vertices, D parity
        const = len({tuple((u, ax, dia) for (u, m, off, ax, dia) in byk[kk][0]) + (byk[kk][1], byk[kk][3]) for kk in ks}) == 1
        st[("types / split axes / #common / parity constant along key", const)] += 1
        if not const: fails.append(("CONST", key)); continue
        model = []
        for j in range(3):
            af = affine({kk: (byk[kk][0][j][1], byk[kk][0][j][2][0], byk[kk][0][j][2][1]) for kk in ks})
            if af is None: fails.append(("AFF", key, j)); break
            model.append((byk[ks[0]][0][j][0], af, byk[ks[0]][0][j][3], byk[ks[0]][0][j][4]))
        else:
            st[("AFF radii and centroids exactly affine in k", True)] += 1
            ncom = byk[ks[0]][1]; par = byk[ks[0]][3]
            k = z3.Int("k"); X, Y = z3.Ints("X Y")
            base = [k >= ks[0], (X + par[0]) % 2 == 0, (Y + par[1]) % 2 == 0]   # vertex: 2v - D has the parity of D
            def absz(e): return z3.If(e >= 0, e, -e)
            def sq_in(j, Sx, Sy):
                unit, af, ax, dia = model[j]
                m = af[0][0] + af[0][1] * k + (MUT if not unit else 0); cx = af[1][0] + af[1][1] * k; cy = af[2][0] + af[2][1] * k
                if unit: return z3.And(Sx == cx, Sy == cy)
                return absz(Sx - cx) + absz(Sy - cy) <= 2 * m
            sqc = lambda Px, Py: [(Px + 1, Py + 1), (Px - 1, Py + 1), (Px - 1, Py - 1), (Px + 1, Py - 1)]
            def isvert(j, Px, Py): return z3.Or([sq_in(j, a, b) for (a, b) in sqc(Px, Py)])
            commonv = lambda Px, Py: z3.And([isvert(j, Px, Py) for j in range(3)])
            def gate(name, cons):
                g = z3.Solver(); g.add(cons); r = g.check()
                st[("non-vacuity gate (SAT)", name, r == z3.sat)] += 1
                if r != z3.sat: fails.append(("GATE", name, key, str(r)))
            # gates: the same encodings with the claim removed must be satisfiable (R15 FIX L27-W1)
            for j in range(3): gate("member has a vertex", base + [isvert(j, X, Y)])
            if ncom == 0:
                # G1 (R20, referee_21 sec. 12a): the pairs (X, Y), (X, Z) do meet for some k (SAT), so the triple's
                # emptiness has a concrete cause; and the pair (Y, Z) never meets (UNSAT, recorded).
                gate("G1: pair (X, Y) shares a vertex", base + [isvert(0, X, Y), isvert(1, X, Y)])
                gate("G1: pair (X, Z) shares a vertex", base + [isvert(0, X, Y), isvert(2, X, Y)])
                sYZ = z3.Solver(); sYZ.add(base + [isvert(1, X, Y), isvert(2, X, Y)]); rYZ = sYZ.check()
                st[("G1: pair (Y, Z) never shares a vertex (UNSAT, recorded)", rYZ == z3.unsat)] += 1
                s1 = z3.Solver(); s1.add(base + [commonv(X, Y)])
                r = s1.check(); ok = r == z3.unsat
                st[("Z1 non-touching key: no common vertex for all k (UNSAT)", ok)] += 1; nZ1 += ok
                if not ok: fails.append(("Z1-none", key, r))
                continue
            xa = affine({kk: byk[kk][2] for kk in ks})
            if xa is None: fails.append(("x not affine", key)); continue
            px = xa[0][0] + xa[0][1] * k; py = xa[1][0] + xa[1][1] * k
            gate("Z1a: p(k) common vertex, claim side", base[:1] + [commonv(px, py)])
            gate("Z1b: some common vertex", base + [commonv(X, Y)])
            s1 = z3.Solver(); s1.add(base[:1] + [z3.Not(commonv(px, py))])
            r1 = s1.check()
            s2 = z3.Solver(); s2.add(base + [commonv(X, Y), z3.Or(X != px, Y != py)])
            r2 = s2.check()
            ok = r1 == z3.unsat and r2 == z3.unsat
            st[("Z1 touching key: p(k) is a common vertex and the only one, all k (UNSAT x2)", ok)] += 1; nZ1 += ok
            if not ok: fails.append(("Z1", key, r1, r2))
            # Z3 (cover, for W2.md 10.13 N3): the three members own the four squares at p(k) exactly once each, all k
            cover = z3.And([z3.PbEq([(sq_in(j, a, b), 1) for j in range(3)], 1) for (a, b) in sqc(px, py)])
            gate("Z3: cover at p(k), claim side", base[:1] + [cover])
            s4 = z3.Solver(); s4.add(base[:1] + [z3.Not(cover)]); r4 = s4.check()
            st[("Z3 touching key: X, Y, Z own the four squares at p exactly once each, all k (UNSAT)", r4 == z3.unsat)] += 1
            if r4 != z3.unsat: fails.append(("Z3", key, r4))
            # Z2: tip identity for two-square Diamond members (an identity of affine forms, checked symbolically)
            for j in range(3):
                unit, af, ax, dia = model[j]
                if not dia: continue
                ma, mb = af[0]; dx = (xa[0][0] - af[1][0], xa[0][1] - af[1][1]); dy = (xa[1][0] - af[2][0], xa[1][1] - af[2][1])
                if dy == (0, 0) and dx in ((2 * ma, 2 * mb), (-2 * ma, -2 * mb)): e = "x"
                elif dx == (0, 0) and dy in ((2 * ma, 2 * mb), (-2 * ma, -2 * mb)): e = "y"
                else:
                    # not a tip: then M owns 1 or 3 squares at x (check with z3 that it never owns exactly 2)
                    cnt = z3.Sum([z3.If(sq_in(j, a, b), 1, 0) for (a, b) in sqc(px, py)])
                    gate("Z2 non-tip: M owns a square at p", base[:1] + [cnt >= 1])
                    s3 = z3.Solver(); s3.add(base[:1] + [cnt == 2]); r3 = s3.check()
                    st[("Z2 Diamond member, x not a tip: never two squares (UNSAT)", r3 == z3.unsat)] += 1
                    if r3 != z3.unsat: fails.append(("Z2-nontip", key, j))
                    continue
                verdict = "pole" if e != ax else "SPLIT TIP"
                st[("Z2 tip identity, all k", key[1], "s%2", key[2] % 2, verdict)] += 1; nZ2 += 1
                rule = "pole" if (key[1] == "T4" and key[2] % 2 == 1) or (key[1] == "T5" and key[2] % 2 == 0) else "SPLIT TIP"
                st[("DT1 rule (pole iff T4 odd / T5 even) matches", verdict == rule)] += 1
                if verdict != rule: fails.append(("RULE", key, j, verdict))
                print("KEY", key, "k>=%d" % ks[0], "member", j, "radius %d+%dk" % (ma, mb), "tip axis", e, "split axis", ax, verdict)
    for kk in sorted(st, key=str): print("  ", kk, st[kk])
    print("FAILS", fails[:10])
    print("RESULT", "PASS" if not fails else "FAIL")

if __name__ == "__main__":
    main()
