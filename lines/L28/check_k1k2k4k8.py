"""Standalone exact checker for certs/k1k2k4k8.json against data/c_W.tsv (integers and Fractions only).

Lemmas used (all [proved], elementary):
 (B) If c(W) = floor(a W + b) for all W in an arithmetic progression A with difference m, then for Wa, Wb in A and
     n = 0 mod m with Wa+n, Wb+n in A: c(Wa+n) - c(Wa) and c(Wb+n) - c(Wb) both lie in {floor(an), floor(an)+1},
     so they differ by at most 1.   [floor(x+y) - floor(x) in {floor(y), floor(y)+1}]
     A K2 formula floor(a W + b_r), r = W mod m (even with a depending on r) restricts to such a formula on each class.
 (S) If c(W) - floor(hW + b) = d(W mod P) on [W0, Wmax] then on each class mod P, c(W) = floor(hW + b + d_r), so
     c(W) - hW lies in the half-open unit interval (b + d_r - 1, b + d_r]; two class members with
     |(c(Wa) - c(Wb)) - h (Wa - Wb)| > 1 make this impossible for every real b and integers d_r.
 (I) If u(W) = c(W) - c(W-1) = F(u(W-1), ..., u(W-r), W mod m) for all W in a range, two positions with equal
     residue and equal r previous increments have equal u. A collision with different u excludes every such F.
"""
import json, os, sys
from fractions import Fraction
from common import load_c, H_ENC, HERE, sign_lin, p2h

c = load_c()
cert = json.load(open(os.path.join(HERE, 'certs', 'k1k2k4k8.json')))
Wmax = max(c)
bad = 0

# h is irrational: rational roots of 13x^3+23x^2-21x-47 must be +-{1,47}/{1,13}
for p in (1, 47):
    for q in (1, 13):
        for s in (1, -1):
            assert p2h(Fraction(s * p, q)) != 0
print('[proved] 2h has no rational root candidate, so h is irrational; enclosure width', float(H_ENC[1] - H_ENC[0]))

print('K1 (m = 1) / K2 (m >= 2): floor(aW + b_r), r = W mod m, a and b_r real (a may even depend on r)')
k12_W0 = {}
for e in cert['K12']:
    if e is None: continue
    m, Wa, Wb, n = e
    ok = (Wa - Wb) % m == 0 and n % m == 0 and n > 0 and all(w in c for w in (Wa, Wb, Wa + n, Wb + n))
    ok = ok and abs((c[Wa + n] - c[Wa]) - (c[Wb + n] - c[Wb])) >= 2
    if not ok: bad += 1; print('  FAIL', e); continue
    k12_W0[m] = min(Wa, Wb)
ms = sorted(k12_W0)
mm = 0
while mm + 1 in k12_W0: mm += 1
print('  verified for every m = 1..%d; excluded on [W0, %d] for every W0 <= min_m W0(m) = %d'
      % (mm, Wmax, min(k12_W0[m] for m in range(1, mm + 1))))
print('  W0(m) for m = 1..12:', [k12_W0.get(m) for m in range(1, 13)])

print('K4: c(W) - floor(hW + b) periodic with period P on [W0, Wmax], h the proved constant, b real')
k4_W0 = {}
for e in cert['K4']:
    if e is None: continue
    P, Wa, Wb = e
    ok = (Wb - Wa) % P == 0 and Wb > Wa and Wa in c and Wb in c
    k, n = c[Wb] - c[Wa], Wb - Wa
    # need |k - n h| > 1, i.e. k - 1 - n h > 0 or k + 1 - n h < 0
    ok = ok and (sign_lin(k - 1, n) > 0 or sign_lin(k + 1, n) < 0)
    if not ok: bad += 1; print('  FAIL', e); continue
    k4_W0[P] = Wa
pp = 0
while pp + 1 in k4_W0: pp += 1
print('  verified for every P = 1..%d; min over these P of W0(P) = %s' % (pp, min(k4_W0[P] for P in range(1, pp + 1)) if pp else None))

print('K8 (increments): u(W) = F(u(W-1..W-r), W mod m)')
for blk in cert['K8']:
    m = blk['m']; rs = []
    for (mm_, r, Wa, Wb) in blk['certs']:
        ok = mm_ == m and (Wa - Wb) % m == 0 and Wa != Wb
        ok = ok and all(w in c and w - 1 in c for w in (Wa, Wb)) and all(Wa - k - 1 in c and Wb - k - 1 in c for k in range(1, r + 1))
        ok = ok and all(c[Wa - k] - c[Wa - k - 1] == c[Wb - k] - c[Wb - k - 1] for k in range(1, r + 1))
        ok = ok and c[Wa] - c[Wa - 1] != c[Wb] - c[Wb - 1]
        if not ok: bad += 1; print('  FAIL', m, r, Wa, Wb); continue
        rs.append((r, min(Wa, Wb)))
    rr = 0
    while rr + 1 in dict(rs): rr += 1
    print('  m=%2d: every memory r <= %d excluded; W0 for r = %d: %s' % (m, rr, rr, dict(rs).get(rr)))
print('RESULT:', 'ALL CERTIFICATES VERIFIED' if bad == 0 else '%d FAILURES' % bad)
sys.exit(1 if bad else 0)
