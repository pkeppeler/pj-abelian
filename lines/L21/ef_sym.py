"""L21 ef_sym.py (JC.md sec. 2.16): the two Lemma 0 steps of (EF) as symbolic identities, using L23's engine
(lines/L23/annals_96sym.py) read-only. At E2 the partners are T1+ and T2+ of right-lattice translates of F, i.e.
L23's R_1^0 = T1+ + v_03, R_1^1 = T1+ - v_02 and R_2^0 = T2+ + v_01, R_2^1 = T2+ - v_03 (e.leftdecomp, i = 1: (j,k) =
(2,3); i = 2: (j,k) = (3,1)); the inside pieces are T1- and T2-. Prints relations() for every (R_i^t, T_i^-+) pair with
the same circle. Usage: python3 ef_sym.py"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_h, "..", "L23"))
import annals_96sym as S

EXPECT = {("R11", "T1-"): "L(P=C3)", ("R20", "T2-"): "L(P=C3)", ("R22", "T2+"): "L(P=C3)", ("R13", "T1+"): "L(P=C3)",   # the (EF) steps
          ("R10", "T1-"): "L(P=C2)", ("R12", "T1+"): "L(P=C2)"}                                                      # the other LEFT pairs
ok = True; nL = 0
for i in (1, 2, 3):
    for t in range(4):
        R = "R%d%d" % (i, t)
        for T in ("T%d+" % i, "T%d-" % i):
            rel = S.relations(R, T)
            print(R, T, "->", rel or "none")
            exp = EXPECT.get((R, T))
            got = rel or []
            if exp is None: ok &= (not got)                 # no relation expected
            else: ok &= (got == [exp]); nL += 1
gate = nL == 6
print("GATE the 6 LEFT pairs checked (incl. the four (EF) steps via C3): %d: %s" % (nL, "PASS" if gate else "FAIL"))
print("RESULT", "PASS" if ok and gate else "FAIL")
sys.exit(0 if ok and gate else 1)
