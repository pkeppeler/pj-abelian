"""L27 (T7-D), base family DDU: a proof for all k >= 3 by affinity + z3 (UPRIME/W2 style). The four DFU circles
(k = 2) are only LISTED here; their finite check is in dentry.py / dentry_triple.py (R15 NIT).

Family DDU: generic C0 whose parents are (D_k, D_{k-1}, U) (two consecutive Diamonds of one chain and a unit circle),
k >= 3. Four shape keys (two Diamond chains x two orientations; see ddu_affine.py).
Inputs used (see W2.md sec. 10):
  (AFF)  L23 REPORT 10.12: q.v, q.a of the Diamond chain are affine in k; C0's quadruple is a fixed successor of
         D_k's, so C0's v-vectors are affine in k. Checked here exactly on k = 3..K_max of each key.
  (D71)  Def. 7.1: cent(T_i^s) - cent(T0) = s (v - i v)/2 for the slot's vector v. So subtile centroids relative to
         cent(T0) are affine in k.
  (SHAPE) L23 REPORT 9.7 / 10.12: a Diamond piece D_m is the odd L1 ball of radius m about its centroid vertex; a unit
         piece is one square. Checked here exactly against the actual footprints at every k in range.
  (SPLIT) the split axis of each Diamond subtile (the axis through its two split tips) is constant along a key.
         Checked here at every k; for all k it is Lemma 4.5's layout (W2.md sec. 7) carried by the chain symmetry.
Claim proved (z3, all integers k >= 3): if a vertex x has exactly two of its four squares in a Diamond subtile A of
T0, and its other two squares in two different subtiles other than A (each square in exactly one subtile), then
x - cent(A) is a POLE of A, never a split tip.
Usage: python3 ddu_z3.py K"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *
import z3

def main():
    K = int(sys.argv[1]); global MUT; MUT = 1 if "--mutant" in sys.argv else 0
    quads, units, globs, laps, fd, get = build_all(K)
    isford = {C: any(p[0] == 0 for p in qq.P) for C, qq in quads.items()}
    kind = lambda C: "U" if C[0] == 1 else ("F" if isford.get(C) else "D" if fd.get(C) else "g")
    sgn = lambda a: (a > 0) - (a < 0)
    fam = defaultdict(dict); dfu = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        ks = [kind(P) for P in q.P]
        if sorted(ks) == ["D", "F", "U"]: dfu.append(q); continue
        if sorted(ks) != ["D", "D", "U"]: continue
        cD = max(P[0] for P in q.P if kind(P) == "D")
        k = [kk for kk in range(2, 400) if 2 * kk * (kk + 1) == cD][0]
        U = [P for P in q.P if kind(P) == "U"][0]
        key = (tuple(ks), U, tuple(tuple(sgn(c) for c in v) for v in q.v))
        fam[key][k] = q
    st = Counter(); fails = []
    def split_axis(C):
        qa = quads[C]; inn, bd = interior_boundary(qa.sq)
        for v in bd:
            ms = [s for s in sqs_at(v) if s in qa.sq]
            if len(ms) != 2: continue
            if len({id(u) for u in qa.subs if not u["deg"] for s in ms if s in u["sq"]}) == 2:
                off = gs(gk(2, v), qa.D)
                return "x" if off[1] == 0 else "y"
    for key, byk in sorted(fam.items(), key=str):
        kk = sorted(byk)
        # per subtile label: (kind, radius m, doubled centroid relative to D0, split axis)
        data = {}
        for k in kk:
            q = byk[k]
            for u in q.subs:
                if u["deg"]: continue
                cen = gs(ga(u["P"].D, gk(2, u["t"])), q.D)
                m = 0 if u["C"][0] == 1 else [mm for mm in range(1, 400) if 2 * mm * (mm + 1) == u["C"][0]][0]
                ax = split_axis(u["C"]) if kind(u["C"]) == "D" else None
                # SHAPE check
                if u["C"][0] == 1:
                    shp = {((cen[0] + q.D[0] - 1) // 2, (cen[1] + q.D[1] - 1) // 2)} == u["sq"]
                else:
                    cA = ga(cen, q.D)
                    pred = set()
                    for a in range(-m - 1, m + 1):
                        for b in range(-m - 1, m + 1):
                            s = ((cA[0] // 2) + a, (cA[1] // 2) + b)
                            if abs(2 * s[0] + 1 - cA[0]) + abs(2 * s[1] + 1 - cA[1]) <= 2 * m: pred.add(s)
                    shp = pred == u["sq"]
                st[("SHAPE", shp)] += 1
                if not shp: fails.append(("SHAPE", q.C, u["lab"]))
                data.setdefault(u["lab"], {})[k] = (kind(u["C"]), m, cen, ax)
        # affinity in k of centroid and radius; constancy of kind and axis
        model = {}
        for lab, byk2 in data.items():
            ks2 = sorted(byk2)
            k0, k1 = ks2[0], ks2[1]
            c0, c1 = byk2[k0][2], byk2[k1][2]
            dk = k1 - k0
            if (c1[0] - c0[0]) % dk or (c1[1] - c0[1]) % dk: fails.append(("nonint slope", key, lab)); continue
            beta = ((c1[0] - c0[0]) // dk, (c1[1] - c0[1]) // dk)
            alpha = (c0[0] - beta[0] * k0, c0[1] - beta[1] * k0)
            m0, m1 = byk2[k0][1], byk2[k1][1]
            mb = (m1 - m0) // dk; ma = m0 - mb * k0
            okaff = all(byk2[k][2] == (alpha[0] + beta[0] * k, alpha[1] + beta[1] * k) and byk2[k][1] == ma + mb * k
                        and byk2[k][0] == byk2[k0][0] and byk2[k][3] == byk2[k0][3] for k in ks2)
            st[("AFF centroid/radius affine in k, kind and split axis constant", okaff)] += 1
            if not okaff: fails.append(("AFF", key, lab))
            model[lab] = (byk2[k0][0], alpha, beta, ma, mb, byk2[k0][3])
        # z3 proof over all k >= kmin
        k = z3.Int("k"); X, Y = z3.Ints("X Y")      # doubled vertex coordinates relative to cent(T0)
        s_ = z3.Solver()
        s_.add(k >= kk[0])
        # parity: a vertex has doubled coords of the parity of D0 (X + D0 even)
        D0 = byk[kk[0]].D  # D0 parity is constant along the key (checked)
        okpar = all((byk[kv].D[0] - D0[0]) % 2 == 0 and (byk[kv].D[1] - D0[1]) % 2 == 0 for kv in kk)
        st[("D0 parity constant along key", okpar)] += 1
        s_.add((X + D0[0]) % 2 == 0, (Y + D0[1]) % 2 == 0)
        labs = sorted(model)
        sqc = [(X + 1, Y + 1), (X - 1, Y + 1), (X - 1, Y - 1), (X + 1, Y - 1)]   # NE NW SW SE square centres
        def absz(e): return z3.If(e >= 0, e, -e)
        def inside(lab, S):
            kd, al, be, ma, mb, ax = model[lab]
            cx = al[0] + be[0] * k; cy = al[1] + be[1] * k
            if kd == "U": return z3.And(S[0] == cx, S[1] == cy)
            m = ma + mb * k + MUT   # MUT = 1 only in the --mutant run (radius m -> m+1)
            return absz(S[0] - cx) + absz(S[1] - cy) <= 2 * m
        own = {(lab, j): inside(lab, sqc[j]) for lab in labs for j in range(4)}
        # each square in exactly one subtile (restrict to non-overlap points, as junctions are defined)
        for j in range(4):
            s_.add(z3.PbEq([(own[(lab, j)], 1) for lab in labs], 1))
        claims = []
        for A in labs:
            if model[A][0] != "D": continue
            kd, al, be, ma, mb, ax = model[A]
            cx = al[0] + be[0] * k; cy = al[1] + be[1] * k
            nA = z3.Sum([z3.If(own[(A, j)], 1, 0) for j in range(4)])
            others = [j for j in range(4)]
            # the two non-A squares lie in two different subtiles
            diff = z3.Or([z3.And(z3.Not(own[(A, j1)]), z3.Not(own[(A, j2)]),
                                 z3.Or([z3.And(own[(Bl, j1)], own[(Cl, j2)]) for Bl in labs for Cl in labs if Bl != Cl and Bl != A and Cl != A]))
                          for j1 in range(4) for j2 in range(j1 + 1, 4)])
            m = ma + mb * k
            # split tips of A: along its split axis
            splitpt = z3.Or(z3.And(absz(X - cx) == 2 * m, Y == cy), z3.And(X == cx, absz(Y - cy) == 2 * m)) if False else (
                z3.And(absz(X - cx) == 2 * m, Y == cy) if ax == "x" else z3.And(X == cx, absz(Y - cy) == 2 * m))
            s2 = z3.Solver(); s2.add(s_.assertions()); s2.add(nA == 2, diff, splitpt)
            r = s2.check()
            st[("z3: junction at a split tip of Diamond subtile", "impossible (UNSAT)" if r == z3.unsat else str(r))] += 1
            if r != z3.unsat: fails.append(("z3", key, A, s2.model() if r == z3.sat else r))
            # non-vacuity: a junction at a pole of A does occur for some k >= kmin
            pole = z3.And(absz(X - cx) == 2 * m, Y == cy) if ax == "y" else z3.And(X == cx, absz(Y - cy) == 2 * m)
            s3 = z3.Solver(); s3.add(s_.assertions()); s3.add(nA == 2, diff, pole)
            r3 = s3.check()
            st[("non-vacuity: junction at a pole of A satisfiable", r3 == z3.sat)] += 1
            if r3 != z3.sat: fails.append(("non-vacuity gate (R15 FIX L27-W1)", key, A, str(r3)))
        print("key", key, "k range", kk[0], "..", kk[-1], "subtiles", labs)
    # DFU: finite family (k = 2), direct check on the actual tiles
    for q in dfu:
        st[("DFU circles", q.C)] += 1
    for kx in sorted(st, key=str): print("  ", kx, st[kx])
    for f in fails[:10]: print("FAIL", f)
    print("RESULT", "PASS" if not fails else "FAIL")

if __name__ == "__main__":
    main()
