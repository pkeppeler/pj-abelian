r"""L24: Ford seam ends and the world-neighbour direction, machine-proved (z3, all q1, q2 >= 1, sec. 4 frame).
F = [0,q]^2 (squares [0,q)^2), world lattice Lambda = <v10, v20, v30> = <(q, q1), (-q, q2), (0, -q)> (Prop. 5.4),
neighbour vectors +-v10, +-v20, +-v30. At each of the four seam ends (q1, 0), (0, q1), (q2, q), (q, q2) of Lemma 4.1's
layout, F owns two squares, and the two outside squares lie in ONE neighbour translate F + lam (a two-tile point).
Claim: lam = +-v30 = +-v(line, F) (the neighbour along the line) exactly at the same-sign ends (q1, 0) [T1+|T2+] and
(q2, q) [T2-|T1-]; at the opposite-sign ends (0, q1), (q, q2) lam = +-v10 or +-v20 (a Ford-parent direction).
z3 proves, separately for q1 > q2, q1 < q2 and q1 = q2 = 1: (i) at each end, both outside squares lie in the stated translate; (ii) they lie in no other neighbour
translate. For q1 = q2 = 1 (c = 4) the opposite-sign ends are triple points, with no outside square in a line translate.
Non-vacuity: the claim with the line direction swapped between the two kinds of end is refuted.
Usage: python3 fordiface.py"""
import z3
q1, q2 = z3.Ints("q1 q2"); q = q1 + q2
NB = {"+v10": (q, q1), "-v10": (-q, -q1), "+v20": (-q, q2), "-v20": (q, -q2), "+v30": (0, -q), "-v30": (0, q)}
def inF(s): return z3.And(s[0] >= 0, s[0] < q, s[1] >= 0, s[1] < q)
def inTr(s, lam): return inF((s[0] - lam[0], s[1] - lam[1]))
ENDS = {"(q1,0) same-sign": ((q1, 0), [(q1 - 1, -1), (q1, -1)], "+v30"),
        "(q2,q) same-sign": ((q2, q), [(q2 - 1, q), (q2, q)], "-v30"),
        "(0,q1) opposite-sign": ((0, q1), [(-1, q1 - 1), (-1, q1)], None),
        "(q,q2) opposite-sign": ((q, q2), [(q, q2 - 1), (q, q2)], None)}
ok = True
for order, oc in (("q1>q2", q1 > q2), ("q1<q2", q1 < q2), ("q1=q2=1", z3.And(q1 == 1, q2 == 1))):
  print(" order", order)
  for name, (x, outs, want) in ENDS.items():
      found = []
      for nm, lam in NB.items():
          s = z3.Solver(); s.add(q1 >= 1, q2 >= 1, oc, z3.Not(z3.And(*[inTr(o, lam) for o in outs])))
          if s.check() == z3.unsat: found.append(nm)          # both outside squares in F + lam for ALL q1, q2
      # uniqueness: no other neighbour translate contains either outside square, for any q1, q2
      others_ok = True
      for nm, lam in NB.items():
          if nm in found: continue
          for o in outs:
              s = z3.Solver(); s.add(q1 >= 1, q2 >= 1, oc, inTr(o, lam))
              if s.check() != z3.unsat: others_ok = False
      line = [f for f in found if f.endswith("v30")]
      if order == "q1=q2=1" and want is None:
          # c = 4: the opposite-sign ends are TRIPLE points (no translate holds both outside squares); neither outside
          # square lies in a line translate
          nl = True
          for nm in ("+v30", "-v30"):
              for o in outs:
                  s_ = z3.Solver(); s_.add(q1 == 1, q2 == 1, inTr(o, NB[nm])); nl &= s_.check() == z3.unsat
          good = not found and nl
          print("    (c = 4: triple point, neither outside square in a line translate: %s)" % nl)
      else:
          good = len(found) == 1 and others_ok and ((want is not None and found == [want]) or (want is None and not line))
      print("  %-22s outside squares in F + %s (this order; and in no other neighbour): %s   %s" % (name, found, others_ok, "OK" if good else "FAIL"))
      ok &= good
# non-vacuity: the line direction does NOT serve the opposite-sign ends
bad = 0
for name in ("(0,q1) opposite-sign", "(q,q2) opposite-sign"):
    x, outs, _ = ENDS[name]
    for nm in ("+v30", "-v30"):
        s = z3.Solver(); s.add(q1 >= 1, q2 >= 1, z3.And(*[inTr(o, NB[nm]) for o in outs]))
        bad += s.check() == z3.sat
print("non-vacuity: the line translate contains the outside squares of an opposite-sign end for some q: %d (expected 0)" % bad)
ok &= bad == 0
print("RESULT", "PASS" if ok else "FAIL")
