r"""L26: which SPLIT S-steps DIAG actually makes at Ford / Diamond pieces (for (DF-a)).

Wraps L25's DIAG (l25common.diag) and runs L25's k2proof.py and mproof.py unchanged. At every S-step it looks for a
SPLIT (L25 CHAINS.md sec. 2.5): the decomposed piece D owns 2 squares at x, the partner P owns 1, and the subtile k
of D owning D's diagonal square owns only that square. It records D's kind, whether c(D) = 4, the contact type of
(k, P) (edge if they share a lattice edge, else corner), and whether (k, P) is admissible.
Usage: python3 cmp_split.py K     (needs lines/L25, lines/L23 next to lines/L26)
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L25"))
import l25common as LC
from l25common import sqs_at, subs_of, kind_of, verts_of
from collections import Counter
ST = Counter(); _orig = LC.diag
def diag(W, pA, pB, sA, sB, trace=None, depth=0):
    r = W.rel(pA, pB)
    if "L*" not in r and "R" not in r and "S" in r:
        D, P, sD = (pA, pB, sA) if pA[0][0] > pB[0][0] else (pB, pA, sB)
        x = next(iter(set(verts_of({sA})) & set(verts_of({sB}))))
        sq = sqs_at(x)
        nP = sum(1 for z in sq if z in P[3]); nD = sum(1 for z in sq if z in D[3])
        ks = [k for (k, lb) in subs_of(D) if sD in k[3]]
        for k in ks:
            nk = sum(1 for z in sq if z in k[3])
            if nP == 1 and nk == 1 and nD == 2:
                common = k[4] & P[4]
                edge = any((a + 1, b) in common or (a, b + 1) in common for (a, b) in common if True) and \
                       any(((a, b) in common and (a + 1, b) in common) or ((a, b) in common and (a, b + 1) in common) for (a, b) in common)
                ST["SPLIT at %s D (c=4: %s) | (k, P) contact: %s | admissible: %s" % (kind_of(W, D[0]), D[0][0] == 4,
                   "edge" if edge else "corner", bool(W.rel(k, P) & {"L*", "R", "S"}))] += 1
    if trace is None: trace = []
    return _orig(W, pA, pB, sA, sB, trace, depth)
LC.diag = diag
import io, contextlib
import k2proof; sys.argv = ["k2proof.py", sys.argv[1]]; k2proof.diag = diag
with contextlib.redirect_stdout(io.StringIO()): k2proof.main()
import mproof; sys.argv = ["mproof.py", sys.argv[1]]; mproof.diag = diag
with contextlib.redirect_stdout(io.StringIO()): mproof.main()
for k in sorted(ST): print("  ", k, ST[k])
