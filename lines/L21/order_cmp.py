"""L21 order_cmp.py (JC.md sec. 2.39): does up_succ.py's per-circle order choice (Annals order vs mirror relabelling)
agree with L23's annals_succ.py --unit (M34) on every circle with no line and at most one unit parent, c <= K?
Both modules imported read-only; L23's with --unit set in argv before import.
Usage: python3 order_cmp.py K [--log]"""
import sys, os
from collections import Counter
K = int(sys.argv[1]); LOG = "--log" in sys.argv
_h = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_h, "..", "L23")); sys.path.insert(0, _h)
sys.argv = [sys.argv[0], str(K), "--unit"]
import annals_odo as AO
import annals_succ as L23S
import up_succ as MINE
quads = AO.enumerate_quads(K)
st = Counter()
for q in quads.values():
    cs = [p[0] for p in q.P]
    if 0 in cs or cs.count(1) > 1: continue
    a = "mirror" if L23S.mirror(q) else ("annals" if L23S.generic(q) else "out of scope")
    b = "mirror" if MINE.mirror(q) else ("annals" if MINE.generic(q) else "out of scope")
    st[("unit parent" if 1 in cs else "no unit", "L23", a, "L21", b, "AGREE" if a == b else "DISAGREE")] += 1
out = ["order_cmp.py: K = %d" % K] + ["  %s %s" % (k, v) for k, v in sorted(st.items(), key=str)]
print("\n".join(out))
if LOG: open(os.path.join(_h, "order_cmp_%d.log" % K), "w").write("\n".join(out) + "\n")
