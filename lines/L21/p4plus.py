"""L21 p4plus.py (JC.md sec. 2.49): (P4+) on real tiles. For every circle q handled by L23's annals_succ (generic or mirror
order, at most one unit parent with --unit, as r2_rot sets it) and each of its 12 faces f: the source triple S(f)
(annals_succ.faces / config, read-only) placed on the real tiles has a unique common vertex rho_f (P4), and
  (P4+) the three source members own ALL FOUR squares at rho_f, one of them two (a 2-1-1 triple);
  also recorded: which source member owns two squares, and whether it is a full piece (T, R tile) or a Q/S sub-piece.
Usage: python3 p4plus.py K [--log]"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__))
K = int(sys.argv[1]); LOG = "--log" in sys.argv
sys.path.insert(0, os.path.join(_h, "..", "L23")); sys.argv = ['x', '--unit']
import annals_succ as S, annals_odo as AO
from collections import Counter
quads = AO.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
st = Counter(); first = []
for q in sorted(quads.values(), key=lambda q: q.C[0]):
    if not (S.generic(q) or S.mirror(q)): continue
    T, META = S.config(q, quads)
    for face, src in S.faces(q):
        common = set.intersection(*[AO.verts_of(T[n]) for n in src])
        if len(common) != 1: st[("P4: common vertex not unique", len(common))] += 1; continue
        (x,) = tuple(common)
        sqs = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
        own = [[n for n in src if s in T[n]] for s in sqs]
        if any(len(o) > 1 for o in own): res = "some square in 2 source members"
        elif any(len(o) == 0 for o in own): res = "NOT covering: a square at rho owned by no source member"
        else:
            cnt = Counter(o[0] for o in own)
            res = "2-1-1" if sorted(cnt.values()) == [1, 1, 2] else "pattern %s" % sorted(cnt.values())
        two = [n for n in src if sum(1 for o in own if o == [n]) == 2]
        kind = ("full piece" if two and two[0][0] in "TR" else ("Q/S sub-piece" if two else "-"))
        fname = face if S.generic(q) else "mirror:" + face
        st[("P4+", res)] += 1
        st[("by face", fname.replace("mirror:", ""), "order", "mirror" if S.mirror(q) else "annals", res, "two-square source", two[0] if two else "-", kind)] += 1
        if res != "2-1-1" and len(first) < 5: first.append((q.C, face, src, res))
out = ["p4plus.py: K = %d" % K] + ["  %s %s" % (k, v) for k, v in sorted(st.items(), key=str)] + ["  FIRST %s" % (f,) for f in first]
bad = sum(v for k, v in st.items() if k[0] == "P4+" and k[1] != "2-1-1") + sum(v for k, v in st.items() if k[0].startswith("P4:"))
out.append("RESULT " + ("PASS" if bad == 0 else "FAIL (%d)" % bad))
print("\n".join(out))
if LOG: open(os.path.join(_h, "p4plus_%d.log" % K), "w").write("\n".join(out) + "\n")
sys.exit(0 if bad == 0 else 1)
