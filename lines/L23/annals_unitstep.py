"""L23 M24: the slope relation for consecutive actual unit string tiles, including the 1-i step of the upper unit circle.
NOTE (M60, R17 referee_18 sec. 5): the diagonal below is keyed on the parity of Im z. That rule agrees with the
invariant delta = +-v(U, C_i) (REPORT 10.15(2)) only in the z = 0 class enumerated here (enumerate_quads' period), so
the logs are valid; the code is not the invariant statement. R17 checked the invariant rule in classes -1, 0, 1, 2.

Claim (needed by 9.7 "respects" at c_i = 1, by L27's (PA_1) route and by L25's Lemma U): consecutive tiles X, Y of a
C_i boundary string, C_i a unit circle, carry odometers (restrictions of h0 / the R^+- placements) with
    slope(Y) - slope(X) = A_{C_i} (cent(Y) - cent(X))            (L*: the unit odometers are restrictions of one Q)
Reduction (proof in REPORT 10.15): the 9.7 induction builds every C_i string from base 3-tile strings
(R^-, T_i^-, R^+) at quadruples where C_i is the youngest parent; concatenation creates no new consecutive pair. For a
unit C_i those quadruples are the c0 = 4 circles (two unit parents + a line). Translations z -> z + i of the packing
act by A_C -> A_C + J and a -> a + J v (J z = i conj z), under which the relation is invariant.
This script checks the relation EXACTLY at the base strings of every c0 = 4 circle of one period (8 pairs: 2 circles x
2 unit slots x 2 steps), and certifies it along every actual unit string to K (consecutive pairs in all c_i = 1
boundary strings, unit_diag graph).
Usage: python3 annals_unitstep.py K"""
import sys
from fractions import Fraction as Fr
from collections import Counter
import annals_odo as AO
import annals_s81_c1 as S1
from annals_odo import ga, gs, gi, gk
def mi(z): return (z[1], -z[0])

def main():
    K = int(sys.argv[1]); quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
    st = Counter(); bad = []
    def placements(q, i):
        vs, as_ = AO.vi0(q); vi0, ai0 = vs[i], as_[i]
        Rm = (ga(q.D, gs(vi0, gi(vi0))), (q.S[0] + Fr(ai0[0] - mi(ai0)[0], 2), q.S[1] + Fr(ai0[1] - mi(ai0)[1], 2)))
        Rp = (ga(q.D, ga(vi0, gi(vi0))), (q.S[0] + Fr(ai0[0] + mi(ai0)[0], 2), q.S[1] + Fr(ai0[1] + mi(ai0)[1], 2)))
        return Rm, Rp
    # BASE: c0 = 4
    for q in [x for x in quads.values() if x.C[0] == 4]:
        for i, P in enumerate(q.P):
            if P[0] != 1: continue
            A = AO.AC(P); Rm, Rp = placements(q, i)
            u = [u for u in q.subs if u["lab"] == (i + 1, "-")][0]
            Tm = (ga(u["P"].D, gk(2, u["t"])), (u["P"].S[0] + u["al"][0], u["P"].S[1] + u["al"][1]))
            for nm, (X, Y) in (("R- -> T-", (Rm, Tm)), ("T- -> R+", (Tm, Rp))):
                dc = gs(Y[0], X[0]); lam = (dc[0] // 2, dc[1] // 2); ds = (Y[1][0] - X[1][0], Y[1][1] - X[1][1])
                ok = ds == tuple(Fr(c) for c in AO.Av(A, lam))
                print("  BASE", q.C, "C_i", P, nm, "step", lam, "slope diff", tuple(map(str, ds)), "=" if ok else "!=", "A_C step")
                st["BASE pairs exact"] += ok
                if not ok: bad.append(("BASE", q.C, P, nm))
    # CERT: every consecutive pair of every c_i = 1 boundary string (unit_diag graph), slope from h0's values
    for q in quads.values():
        vs, _ = AO.vi0(q)
        for i, P in enumerate(q.P):
            if P[0] != 1: continue
            A = AO.AC(P); dg = (1, 1) if (P[1][1] // 2) % 2 == 0 else (1, -1)
            NB = S1.N4 + [dg, (-dg[0], -dg[1])]
            Rm, Rp = placements(q, i)
            sq_at = lambda D2: ((D2[0] - 1) // 2, (D2[1] - 1) // 2)
            R = S1.strings(sq_at(Rm[0]), sq_at(Rp[0]), NB)
            if len(R) != 1: bad.append(("string", q.C, P)); continue
            R = R[0]
            def slope_of(s, idx):
                if idx == 0: return Rm[1]
                if idx == len(R) - 1: return Rp[1]
                # Def. 9.3 slope of the unit piece on s = average gradient of h0 over the square (annals_odo.slope);
                # for the upper unit circle this is (bottom/left differences) + (m/2)(1,1), m = Im z
                return AO.slope(q.h, {s})
            for idx in range(len(R) - 1):
                lam = gs(R[idx + 1], R[idx]); s0 = slope_of(R[idx], idx); s1 = slope_of(R[idx + 1], idx + 1)
                ok = (s1[0] - s0[0], s1[1] - s0[1]) == tuple(Fr(c) for c in AO.Av(A, lam))
                st["CERT consecutive pairs ok (step %s)" % ("diag" if lam in (dg, (-dg[0], -dg[1])) else "axis")] += ok
                if not ok: bad.append(("CERT", q.C, P, idx, lam))
    for k in sorted(st): print("  ", k, st[k])
    print("failures:", len(bad), bad[:5]); print("RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
