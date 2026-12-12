"""Adjacent patch pairs in the data-derived label map (W=4800): tangent (Farey neighbours of the same kind,
P_c|Y_c, P_0|band) or not.  For non-tangent pairs: gap, and kink type along the shared boundary."""
import numpy as np, collections
from fractions import Fraction
from pieces import piece_table
kinds, T, A, h = piece_table(N=30, depth=8)
selp = ((kinds == "P") | (kinds == "Y")) & (T[:, 0] >= -12)
Tp, kp = T[selp], kinds[selp]
arg = np.load("/tmp/claude-0/s/341368454067/scratchpad/classify_arg.npy")
E = np.load("/tmp/claude-0/s/341368454067/scratchpad/classify_err.npy")
good = E < 1.0
def lab(i):
    if i < 0: return ("G", Fraction(0), 1)
    return (kp[i], Fraction(Tp[i, 0]).limit_denominator(10**5), int(Tp[i, 1]))
pairs = collections.Counter()
for d in ((0, 1), (1, 0)):
    a1 = arg[: arg.shape[0] - d[0], : arg.shape[1] - d[1]]; a2 = arg[d[0]:, d[1]:]
    g = good[: arg.shape[0] - d[0], : arg.shape[1] - d[1]] & good[d[0]:, d[1]:]
    m = g & (a1 != a2)
    for x, y in zip(a1[m], a2[m]):
        pairs[tuple(sorted((int(x), int(y))))] += 1
def tangent(l1, l2):
    k1, c1, q1 = l1; k2, c2, q2 = l2
    if "G" in (k1, k2):
        o = l2 if k1 == "G" else l1
        return o[0] == "P" and o[1] == 0
    if k1 != k2: return c1 == c2
    return abs(c1.numerator * c2.denominator - c2.numerator * c1.denominator) == 1
tan = non = 0
nonlist = []
for (i, j), n in pairs.items():
    l1, l2 = lab(i), lab(j)
    if tangent(l1, l2): tan += n
    else:
        non += n; nonlist.append((n, l1, l2))
print("adjacent label pairs:", len(pairs), " boundary samples tangent:", tan, " non-tangent:", non)
nonlist.sort(key=lambda t: -t[0])
for n, l1, l2 in nonlist[:25]:
    print(n, l1, l2)
