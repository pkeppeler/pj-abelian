"""K5: linear recurrences with constant coefficients. Exact certificate = a nonsingular Hankel matrix.

Lemma (H) [proved]. If c(W) = a_1 c(W-1) + ... + a_k c(W-k) (+ a_0, optional constant) for all W in [W0+k, W0+2K]
with k <= K (coefficients in any field containing Q, e.g. C), then the (K+1) x (K+1) Hankel matrix
H_ij = c(W0 + i + j), 0 <= i, j <= K, is singular when no constant term is used (the vector (0,..,0,-a_k,..,-a_1,1)
padded to length K+1 is in its kernel). With a constant term, d(W) = c(W+1) - c(W) satisfies the
homogeneous recurrence d(W) = a_1 d(W-1) + ... + a_k d(W-k), so the Hankel matrix of d of size K+1 is singular.
So det H != 0 (checked mod a prime p: det mod p != 0 implies det != 0 over Z, hence over
Q and C) excludes every recurrence of order <= K on that window; a recurrence on [W0, inf) restricts to it.
usage: python3 check_k5.py [W0 ...]   (default W0 = 1 and W0 = 200; K = floor((Wmax - W0)/2))
"""
import sys
import numpy as np
from common import load_c, rank_mod_p

c = load_c(); Wmax = max(c)
W0s = [int(a) for a in sys.argv[1:]] or [1, 200]
bad = 0
for W0 in W0s:
    K = (Wmax - W0) // 2
    H = [[c[W0 + i + j] for j in range(K + 1)] for i in range(K + 1)]
    rk = rank_mod_p(H)
    d = {W: c[W + 1] - c[W] for W in range(W0, Wmax)}
    K2 = (Wmax - 1 - W0) // 2
    Hd = [[d[W0 + i + j] for j in range(K2 + 1)] for i in range(K2 + 1)]
    rkd = rank_mod_p(Hd)
    okh, okd = rk == K + 1, rkd == K2 + 1
    bad += not (okh and okd)
    print('W0=%d: Hankel(c) %dx%d rank mod p = %d (%s): no homogeneous recurrence of order <= %d holds on [W0, %d]'
          % (W0, K + 1, K + 1, rk, 'nonsingular' if okh else 'SINGULAR', K, Wmax))
    print('       Hankel(diff c) %dx%d rank mod p = %d (%s): no recurrence with constant term of order <= %d holds on [W0, %d]'
          % (K2 + 1, K2 + 1, rkd, 'nonsingular' if okd else 'SINGULAR', K2, Wmax))
print('RESULT:', 'ALL CERTIFICATES VERIFIED' if not bad else '%d not certified (singular mod p is inconclusive)' % bad)
sys.exit(1 if bad else 0)
