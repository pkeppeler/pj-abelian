"""Referee R17: R15's r15_unitU.py (Lemma U conclusions + which diagonal makes the string tiles actual C_i pieces)
run in further translation classes. The source of analysis/referee_15/r15_unitU.py is exec'd unchanged except for the
class loop "for m in (0, 1)", which becomes the classes given here. Class m: circle (c, w) -> (c, w + 2 c m i), base
a-data shifted by m J v (as in r15_unitU.engine). Usage: python3 -I r18_unitU_more.py K m1 [m2 ...]"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "referee_15", "r15_unitU.py")
src = open(P).read(); OLD = "for m in (0, 1): run(m, st, bad)"
assert src.count(OLD) == 1
ms = tuple(int(x) for x in sys.argv[2:])
src = src.replace(OLD, "for m in %r: run(m, st, bad)" % (ms,))
src = src.replace('print("K =", K)', 'print("K =", K, "classes", %r)' % (ms,))
sys.argv = [P, sys.argv[1]]
G = {"__file__": P, "__name__": "__main__"}
exec(compile(src, P, "exec"), G)
