"""P3 (L9 Theorem I checklist): exact certification that every model piece's Hessian A lies on dGamma_3, i.e.
A = m(C): circle C of the band packing (centre (a - b, 2c), radius a + b - 2), or integer Hessian with a + b = 3.
All arithmetic in Fractions.  Packing facts used: the band packing between x = 0 and x = 2 contains the unit circles
centred (1, 2n), is invariant under (x, y) -> (x + 2k, y), (x, y) -> (2 - x, y), (x, y) -> (x, y + 2n), and contains every
circle tangent to three mutually tangent members (or lines x = 0, 2) inside the gap they bound (Descartes).
Certificates:
  Ford P_{p/k}: circle ((1/k^2, 2p/k), 1/k^2): tangent to x = 0 (centre_x = r), tangent to the circles of its two Farey
  parents (|z - z_i| = r + r_i) -> it is the Descartes circle of (parent, parent, line x = 0), hence in the packing.
  Y_{p/k}: mirror ((-1/k^2, 2p/k)) = translate by (-2, 0) of the reflection x -> 2 - x of a Ford circle.
  Top-wall W_{p/k}: ((1/k^2 - 2, 2p/k), 1/k^2) = Ford circle translated by (-2, 0).  Left-wall: ((2 - 1/k^2, 2p/k), 1/k^2) =
  reflection x -> 2 - x of a Ford circle.  Gaskets: Descartes circle of three mutually tangent Ford circles, checked
  exactly (rational centre, |z4 - zi| = r4 + ri for i = 1..3)."""
from fractions import Fraction as F
import json, math

def ford(p, k):   # circle tangent to x = 0 at y = 2p/k
    return ((F(1, k * k), F(2 * p, k)), F(1, k * k))
def tangent(c1, c2):
    (x1, y1), r1 = c1; (x2, y2), r2 = c2
    return (x1 - x2) ** 2 + (y1 - y2) ** 2 == (r1 + r2) ** 2
def farey_parents(p, k):
    # p/k with k >= 2: parents a/b < p/k < c/d with c*k - d*p = 1 and p*b - k*a = 1
    for b in range(1, k):
        if (p * b - 1) % k == 0:
            a = (p * b - 1) // k
            return (a, b), (p - a, k - b)
    return None
report = dict(ford=0, ford_fail=[], gaskets=[], integer=0)
cs = sorted(set(F(p, k) for k in range(1, 41) for p in range(-3 * k, 1) if math.gcd(p, k) == 1))
for c in cs:
    p, k = c.numerator, c.denominator
    if k == 1:
        # unit circle centre (1, 2p): integer Hessian (2, 1, p), a + b = 3: integer witness x^2 + y(y-1)/2 + p x y
        report["integer"] += 1; continue
    C = ford(p, k)
    (pa, ka), (pb, kb) = farey_parents(p, k)
    ok = C[0][0] == C[1] and tangent(C, ford(pa, ka)) and tangent(C, ford(pb, kb))
    if ok: report["ford"] += 1
    else: report["ford_fail"].append(str(c))
# gaskets: Descartes on mutually tangent Ford triples (a, mediant, b), exact
def isqrt_frac(q):
    n, d = q.numerator, q.denominator
    rn, rd = math.isqrt(n), math.isqrt(d)
    return F(rn, rd) if rn * rn == n and rd * rd == d else None
def csqrt_exact(re, im):
    # sqrt of complex rational re + i im, exact if possible
    mod2 = re * re + im * im; mod = isqrt_frac(mod2)
    if mod is None: return None
    x2 = (mod + re) / 2; y2 = (mod - re) / 2
    x, y = isqrt_frac(x2), isqrt_frac(y2)
    if x is None or y is None: return None
    if im < 0: y = -y
    return x, y
for (a, b) in [(F(-1), F(0)), (F(-1), F(-1, 2)), (F(-1, 2), F(0)), (F(-2, 3), F(-1, 2)), (F(-1, 3), F(0)), (F(-2), F(-1)), (F(-1), F(-2, 3)), (F(-3, 4), F(-2, 3))]:
    m = F(a.numerator + b.numerator, a.denominator + b.denominator)
    circ = [ford(x.numerator, x.denominator) for x in (a, m, b)]
    ks = [1 / c[1] for c in circ]
    k4s = []
    s = isqrt_frac(ks[0] * ks[1] + ks[1] * ks[2] + ks[2] * ks[0])
    res = None
    for sg in (1, -1):
        k4 = ks[0] + ks[1] + ks[2] + sg * 2 * s
        if k4 <= 0: continue
        # complex Descartes: k4 z4 = sum k_i z_i +- 2 sqrt(sum k_i k_j z_i z_j)
        zs = [(c[0][0], c[0][1]) for c in circ]
        Sre = sum(k * z[0] for k, z in zip(ks, zs)); Sim = sum(k * z[1] for k, z in zip(ks, zs))
        def mul(u, v): return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])
        pre = (F(0), F(0))
        for i, j in ((0, 1), (1, 2), (2, 0)):
            t = mul(zs[i], zs[j]); pre = (pre[0] + ks[i] * ks[j] * t[0], pre[1] + ks[i] * ks[j] * t[1])
        rt = csqrt_exact(*pre)
        if rt is None: continue
        for sg2 in (1, -1):
            z4 = ((Sre + sg2 * 2 * rt[0]) / k4, (Sim + sg2 * 2 * rt[1]) / k4)
            C4 = (z4, 1 / k4)
            if all(tangent(C4, c) for c in circ) and C4[0][0] != C4[1]:      # not the next Ford circle (not tangent to x = 0)
                res = dict(triple=[str(a), str(m), str(b)], curvature=str(k4), centre=[str(z4[0]), str(z4[1])],
                           hessian=[str((2 + 1 / k4 + z4[0]) / 2), str((2 + 1 / k4 - z4[0]) / 2), str(z4[1] / 2)], exact_tangent_to_all_three=True)
    report["gaskets"].append(res if res else dict(triple=[str(a), str(m), str(b)], failed=True))
print("Ford P/Y/wall circles certified exactly (k = 2..40, c in [-3, 0]):", report["ford"], " failures:", report["ford_fail"])
print("integer pieces (k = 1, a + b = 3, witness):", report["integer"])
for g in report["gaskets"]: print("gasket", g)
json.dump(report, open("p3_exact.json", "w"), indent=1)
