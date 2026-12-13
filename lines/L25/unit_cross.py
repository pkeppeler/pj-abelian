"""L25: Lemma U's L*-step at c_i = 1, certified with the translation-invariant unit diagonal (R14 sec. 14).

For generic C0 (1 < c0 <= K) with a unit parent C_i, seam pi = T0 n T0', T0' = T0 + v_i0:
  DELTA  the diagonal delta = v(U, C_i), U the other unit circle bounding C0's gap (U = (1, w_i + 2i sgn Im(z0 - z_i)),
         z = centre), read from the lattice-vector table (no parity rule). Recorded against R14's values
         (lower circle (1,1): +-(1+i); upper (1,1+2i): +-(1-i)).
  STRING on each side of pi, the bordering unit squares form ONE path in the graph with steps +-1, +-i, +-delta (they are
         the interior string tiles, L27 UPRIME), and every graph-adjacent pair of them (same side or across pi) is
         strictly left-lattice adjacent in the L* sense with lam = the step (slope difference A_{C_i} lam).
  END    the endpoint R^- (S-placement rotation s = 3 of T0) equals the S-placement rotation s = 2 of T0' (same centroid
         AND slope: the endpoint identity (E), an algebraic identity), and R^- is L* to the bordering pieces on BOTH sides
         (so both strings telescope through R^- into one class; 9.8's cross-pair step is not needed).
Usage: python3 unit_cross.py K
"""
import sys, time
from collections import Counter
from fractions import Fraction as Fr
from l25common import *
import annals_odo as AO
from mproof import all_pieces

def mi(z): return (z[1], -z[0])

def splace(W, q, i, s, base_D, base_S):
    vs, as_ = AO.vi0(q); Pi = W.get(q.P[i])
    sv = ga(vs[i], gi(vs[i])); sa = ga(as_[i], mi(as_[i])); dv, da = sv, sa
    for _ in range(s): dv = gi(dv); da = mi(da)
    tt = gs(ga(base_D, dv), Pi.D); assert tt[0] % 2 == 0 and tt[1] % 2 == 0
    t = (tt[0] // 2, tt[1] // 2)
    Sh = (base_S[0] + Fr(da[0], 2), base_S[1] + Fr(da[1], 2)); al = (Sh[0] - Pi.S[0], Sh[1] - Pi.S[1])
    assert al[0].denominator == 1 and al[1].denominator == 1
    return place(Pi, t, (int(al[0]), int(al[1])))

def main():
    K = int(sys.argv[1]); t0 = time.time()
    W = World(K)
    st = Counter(); bad = []
    for q in sorted(W.quads.values(), key=lambda q: q.C[0]):
        if W.is_fd(q): continue
        vs, as_ = AO.vi0(q)
        for i in range(3):
            Ci = q.P[i]
            if Ci[0] != 1: continue
            st["unit seams"] += 1
            # invariant diagonal
            z0i = Fr(q.C[1][1], q.C[0]) - Ci[1][1]          # Im(z0 - z_i), z_i = w_i (c_i = 1)
            sgn = 1 if z0i > 0 else -1
            U = (1, (Ci[1][0], Ci[1][1] + 2 * sgn))
            if (U, Ci) not in W.V: bad.append(("no v(U,C_i) in table", q.C, Ci, U)); continue
            deltas = {v for (v, a) in W.V[(U, Ci)]}
            dl = next(iter(deltas)); D = {dl, gk(-1, dl)}
            r14 = {(1, 1), (-1, -1)} if Ci[1] == (1, 0) else ({(1, -1), (-1, 1)} if Ci[1] == (1, 2) else None)
            st["delta = %s for C_i = %s" % (sorted(D), Ci)] += 1
            if r14 is not None and D != r14: bad.append(("delta differs from R14", q.C, Ci, D))
            T0 = place(q, (0, 0), (0, 0)); T1 = place(q, vs[i], as_[i])
            pcs = {}
            for p in all_pieces(T0) + all_pieces(T1):
                if p[0] == Ci: pcs.setdefault(next(iter(p[3])), []).append(p)
            seamV = T0[4] & T1[4]
            side = {}
            for x in seamV:
                for d in ((1, 0), (0, 1)):
                    y = ga(x, d)
                    if y not in seamV: continue
                    s1, s2 = ((x[0], x[1]), (x[0], x[1] - 1)) if d == (1, 0) else ((x[0], x[1]), (x[0] - 1, x[1]))
                    for s_ in (s1, s2):
                        if s_ in T0[3]: side[s_] = 0
                        elif s_ in T1[3]: side[s_] = 1
            if any(s_ not in pcs for s_ in side): bad.append(("bordering square not a unit piece", q.C, i)); continue
            steps = [(1, 0), (-1, 0), (0, 1), (0, -1)] + list(D)
            A = AO.AC(Ci)
            # STRING: each side connected under steps; graph-adjacent pairs strictly L* with lam = step
            for sd in (0, 1):
                S_ = [s_ for s_ in side if side[s_] == sd]
                seen = {S_[0]}; st_ = [S_[0]]
                while st_:
                    u = st_.pop()
                    for e in steps:
                        w = ga(u, e)
                        if w in side and side[w] == sd and w not in seen: seen.add(w); st_.append(w)
                if len(seen) != len(S_): bad.append(("side not connected under +-1,+-i,+-delta", q.C, i, sd))
            for s_ in side:
                for e in steps:
                    w = ga(s_, e)
                    if w not in side: continue
                    p, r = pcs[s_][0], pcs[w][0]
                    Al = AO.Av(A, e)
                    ok = (r[2][0] - p[2][0], r[2][1] - p[2][1]) == (Fr(Al[0]), Fr(Al[1]))
                    kind = ("cross" if side[s_] != side[w] else "same-side") + (" diagonal" if e in D else " edge")
                    st["adjacent pairs " + kind] += 1
                    if not ok: bad.append(("adjacent pair not L with lam = step", q.C, i, s_, e))
            # END: endpoint identity and telescoping through R^-
            Rm0 = splace(W, q, i, 3, q.D, q.S)                 # from T0
            Rm1 = splace(W, q, i, 2, T1[1], T1[2])             # from T0'
            if not (Rm0[1] == Rm1[1] and Rm0[2] == Rm1[2]): bad.append(("endpoint identity fails", q.C, i)); continue
            st["endpoint identity (E)"] += 1
            for sd in (0, 1):
                p = next(pcs[s_][0] for s_ in side if side[s_] == sd)
                if not W.lstar(Rm0, p): bad.append(("R^- not L* to side", q.C, i, sd))
                else: st["R^- L* to the string on side %d" % sd] += 1
    for k in sorted(st): print("  ", k, st[k])
    for b in bad[:20]: print("FAIL", b)
    print("K =", K, "failures", len(bad), "time %.1fs" % (time.time() - t0))
    print("RESULT", "PASS" if not bad else "FAIL")

if __name__ == "__main__":
    main()
