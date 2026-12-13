"""Referee 15, item 2: (LE) at the same-sign Ford seam ends, re-derived symbolically (sympy + z3), own code.
Imports r15_sssym (my item-1 frame) only; nothing from lines/.

For each order (q1 > q2, q1 < q2, and c = 4: q1 = q2 = 1, p1 = 1, p2 = 0) and each same-sign end x in {(q1, 0),
(q2, q)}, and each of the two outside squares s_b at x:
  (a) z3: exactly one of the eight S-placements H(i, s) contains s_b, for ALL q1, q2 in the order (so the actual
      partner P occupying a placement and owning s_b is that H);
  (b) z3: the inside square edge-adjacent to s_b lies in exactly one Def. 9.3 block E';
  (c) sympy: H and E' have the same circle C_i and are related by ONE Annals-L step along the line, using C_i's own
      Prop. 5.4 data: cent(E') - cent(H) = t v30(C_i) = -t q_i i, slope difference t a30(C_i) = -t p_i, same t.
      (For a unit C_i this is L* with A = [[1, p_i], [p_i, 0]].)
  (d) the right-translate description used by L24's lesym.py (R13 = T1- + v_02, R22 = T2- - v_01, R20 = T2+ + v_01,
      R11 = T1+ - v_02, with v_0i = i v_i0, a_0i = -i a_i0): each equals the H found in (a), centroid AND slope.
Mutations: E' replaced by the diagonal (opposite) inside block; slope sign t flipped independently (vacuous, so
not counted, where p_i = 0: the c = 4 instance has p2 = 0); wrong flip
v_0i = -i v_i0 in (d).
Usage: python3 -I r15_le.py"""
import sympy as sp, z3, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r15_sssym as S
from r15_sssym import p1, q1, p2, q2, p, q, I, zero, QI, PI, Q1, Q2, Qz

def blocks_owning(s):
    return [n for n in ("T1+", "T1-", "T2+", "T2-")]

def main():
    ok = True
    T, H = S.build()
    v10, v20 = q + q1 * I, -q + q2 * I; a10, a20 = p1 + p * I, p2 - p * I
    def lin(e): return S.lin(e)
    ends = {"(q1,0)": (q1, 0), "(q2,q)": (q2, q)}
    for order, cons in (("q1>q2", [Q1 > Q2, Q2 >= 1]), ("q1<q2", [Q1 < Q2, Q1 >= 1]), ("c=4", [Q1 == 1, Q2 == 1])):
        for en, x in ends.items():
            xz = (lin(sp.sympify(x[0])), lin(sp.sympify(x[1])))
            sq = S.sqs(xz)                      # NE NW SW SE
            ins = [j for j in range(4) if z3.Solver().check(*cons, z3.Not(S.inF(sq[j]))) == z3.unsat]
            outs = [j for j in range(4) if z3.Solver().check(*cons, S.inF(sq[j])) == z3.unsat]
            assert len(ins) == 2 and len(outs) == 2, (order, en, ins, outs)
            for jb in outs:
                own = [hn for hn in sorted(H) if z3.Solver().check(*cons, z3.Not(S.inH(H, hn, sq[jb]))) == z3.unsat]
                maybe = [hn for hn in sorted(H) if z3.Solver().check(*cons, S.inH(H, hn, sq[jb])) == z3.sat]
                ja = [j for j in ins if (j - jb) % 4 in (1, 3)][0]      # edge-adjacent inside square
                jd = [j for j in ins if j != ja][0]                      # diagonal inside square
                def owners(j):
                    a_ = [n for n in ("T1+", "T1-", "T2+", "T2-") if z3.Solver().check(*cons, z3.Not(S.blk(n, sq[j]))) == z3.unsat]
                    m_ = [n for n in ("T1+", "T1-", "T2+", "T2-") if z3.Solver().check(*cons, S.blk(n, sq[j])) == z3.sat]
                    return a_, m_
                Ea, Em = owners(ja); Da, Dm = owners(jd)
                good_ab = len(own) == 1 and maybe == own and len(Ea) == 1 and Em == Ea
                hn, En = own[0], Ea[0]
                i, cH, sH = H[hn]; j, cE, sE = T[En]
                sub_ = {} if order != "c=4" else {q1: 1, q2: 1, p1: 1, p2: 0}
                def L_line(cA, sA, cB, sB, ii, tflip=1):
                    res = []
                    for t in (1, -1):
                        d = (cB - cA - t * (-QI[ii] * I)).subs(sub_); e = (sB - sA - tflip * t * (-PI[ii])).subs(sub_)
                        if zero(d) and zero(e): res.append(t)
                    return res
                tl = L_line(cH, sH, cE, sE, i) if i == j else []
                # mutants
                jD = Da[0]; _, cD, sD = T[jD]
                mut_opp = (T[jD][0] == i) and bool(L_line(cH, sH, cD, sD, i))
                pz = sp.simplify(PI[i].subs(sub_)) == 0          # p_i = 0 (c = 4 instance, C2 = 0/1): sign mutant vacuous
                mut_sign = (bool(L_line(cH, sH, cE, sE, i, tflip=-1)) if i == j else False) and not pz
                print("%-6s %-7s outside %s: placement %s (unique: %s), E' = %s (unique: %s), diag inside = %s; "
                      "same circle C%d: %s; L via line with t = %s | mutants: opposite-block L %s, slope-sign-flip L %s"
                      % (order, en, ("NE", "NW", "SW", "SE")[jb], hn, len(own) == 1 and maybe == own, En,
                         len(Ea) == 1 and Em == Ea, Da, i, i == j, tl, mut_opp, mut_sign))
                ok &= good_ab and i == j and len(tl) == 1 and not mut_opp and not mut_sign
    # (d) lesym's right-translate partners vs the S-placements
    v0 = {1: I * v10, 2: I * v20}; a0 = {1: -I * a10, 2: -I * a20}
    Rdef = {"R13": ("T1-", 2, +1), "R22": ("T2-", 1, -1), "R20": ("T2+", 1, +1), "R11": ("T1+", 2, -1)}
    for flip, tag in ((1, "correct flip v_0i = i v_i0"), (-1, "MUTANT flip v_0i = -i v_i0")):
        match = {}
        for nm, (b, jj, sg) in Rdef.items():
            ii, c, s_ = T[b]
            cR, sR = c + sg * flip * v0[jj], s_ + sg * flip * a0[jj]
            match[nm] = [hn for hn in sorted(H) if H[hn][0] == ii and zero(H[hn][1] - cR) and zero(H[hn][2] - sR)]
        print("(d) %s: lesym partners = S-placements %s" % (tag, match))
        if flip == 1: ok &= all(len(v) == 1 for v in match.values())
        else: ok &= all(len(v) == 0 for v in match.values())
    print("RESULT", "PASS" if ok else "FAIL")

if __name__ == "__main__":
    main()
