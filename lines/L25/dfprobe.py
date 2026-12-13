import sys, io, contextlib
from collections import Counter
from l25common import *
import l25common as LC
seen = Counter()
orig = LC.diag
def hooked(W_, pA, pB, sA, sB, trace=None, depth=0):
    r = W_.rel(pA, pB)
    if "S" in r and "L*" not in r and "R" not in r:
        dec, oth, s = (pA, pB, sA) if pA[0][0] > pB[0][0] else (pB, pA, sB)
        x = next(iter(set(verts_of({sA})) & set(verts_of({sB}))))
        kd = kind_of(W_, dec[0])
        sq = sqs_at(x)
        own = [t for t in sq if t in dec[3]]
        nown = len(own); noth = sum(1 for t in sq if t in oth[3])
        subs = [k for (k, lab) in subs_of(dec)]
        split = len(own) >= 2 and not any(all(t in k[3] for t in own) for k in subs)
        seen[(kd, "dec owns %d" % nown, "partner %d" % noth, "SPLIT" if split else "one subtile")] += 1
    return orig(W_, pA, pB, sA, sB, trace, depth)
LC.diag = hooked
import k2proof, mproof
k2proof.diag = hooked; mproof.diag = hooked
K = sys.argv[1]
sys.argv = ["x", K]
with contextlib.redirect_stdout(io.StringIO()):
    k2proof.main(); mproof.main()
for k in sorted(seen): print(k, seen[k])
