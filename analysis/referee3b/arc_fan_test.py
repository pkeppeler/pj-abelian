"""Referee 3b (B2 fix): apply the three-arc fan test to copies of yside_hex_proof.py and ystrict_proof.py in DIR.
Usage: python arc_fan_test.py DIR   (then run both scripts in DIR; result: arc_rerun.log)"""
import os, sys
D = sys.argv[1]
for fn in ("yside_hex_proof.py", "ystrict_proof.py"):
    p = os.path.join(D, fn); src = open(p).read()
    old = '''def tests_valid(v, Vs, pair):
    T = [("o", v, Vs[i], Vs[i + 1], 1) for i in range(NV - 2)]
    T.append(("o", v, Vs[-1], Vs[0], 1))                # exterior wedge at v convex
    T.append(("o", v, Vs[pair], Vs[pair + 2], 1))       # two consecutive fan angles sum <= 180 deg
    return T'''
    new = '''SPLITS = [(a, b) for a in range(1, 6) for b in range(a + 1, 6)]   # referee 3b: three arcs [0,a], [a,b], [b,6]
def tests_valid(v, Vs, pair):
    T = [("o", v, Vs[i], Vs[i + 1], 1) for i in range(NV - 2)]
    T.append(("o", v, Vs[-1], Vs[0], 1))                # exterior wedge at v convex
    a, b = SPLITS[pair]
    for (p, q) in ((0, a), (a, b), (b, NV - 2)):         # each arc of consecutive fan angles <= 180 deg
        for j in range(p + 2, q + 1):
            T.append(("o", v, Vs[p], Vs[j], 1))
    return T'''
    assert src.count(old) == 1, fn
    src = src.replace(old, new).replace("for pair in range(NV - 3)", "for pair in range(len(SPLITS))").replace("opts[:6]", "opts[:12]")
    open(p, "w").write(src)
