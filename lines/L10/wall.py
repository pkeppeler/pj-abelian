"""L10 task 3: the wall families in closed form (top wall from Y_n; left wall from P_n by the xi <-> eta swap).

Top-wall piece at Farey c = p/k:  W_c = eta (eta + c xi + g_c) + (xi - w_c)^2 / (2k^2),  Hessian (1/k^2, 2, c).
(Every quadratic with that Hessian whose minimum on eta = 0 is 0, attained at xi = w_c, has this form.)
Y_n = W_n (k = 1) by the integer wall law. Recursion (derived in NOTES sec. 3.1, 'between' branch):
   w_m = w_a + sW(r) (w_b - w_a),  sW(r) = (2 + r)/(3(1 + r)),   g_a - g_b = (b - a) xi*_ab,
   xi*_ab = (k_b w_a + k_a w_b)/(k_a + k_b);  contact of W_a, W_b = (xi*_ab, w_b - w_a).
Log: wall.log
"""
import json, os
import numpy as np
from fractions import Fraction as Fr
from l10core import Seam, gap, ev, sub, crit, TAU
from gapgeom import angles

out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "wall.log"), "w")
def log(*a):
    t = " ".join(str(x) for x in a); print(t); out.write(t + "\n")
s = Seam(12)

def wall_data_of(Yp):
    """(w, g) of a piece with Hessian (1/k^2, 2, c) touching eta = 0: u = eta^2 + c xi eta + g eta + (xi - w)^2/2k^2."""
    a, b, cc, gx, ge, r0 = Yp
    w = -gx / a                         # (xi - w)^2 a/2 = a xi^2/2 - a w xi + a w^2/2  ->  gx = -a w
    assert abs(r0 - a * w * w / 2) < 1e-14, ("not touching the wall", r0 - a * w * w / 2)
    return w, ge
def W_piece(c, k, w, g):
    return (1.0 / k ** 2, 2.0, float(c), -w / k ** 2, g, w * w / (2 * k ** 2))
def sW(r): return (2 + r) / (3 * (1 + r))
def med(a, b): return Fr(a.numerator + b.numerator, a.denominator + b.denominator)

def build(n, D):
    """top-wall family on [n, n+1] (n <= -1) to depth D. returns dict c -> (k, w, g)."""
    fam = {}
    for c in (Fr(n), Fr(n + 1)):
        w, g = wall_data_of(s.Yp(c)); fam[c] = (1, w, g)
    def rec(a, b, d):
        if d == 0: return
        ka, wa, ga = fam[a]; kb, wb, gb = fam[b]
        m = med(a, b); km = ka + kb; r = kb / ka
        wm = wa + sW(r) * (wb - wa)
        xam = (km * wa + ka * wm) / (ka + km)
        gm = ga - float(m - a) * xam
        fam[m] = (km, wm, gm)
        rec(a, m, d - 1); rec(m, b, d - 1)
    rec(Fr(n), Fr(n + 1), D)
    return fam

def main():
    global maxgap, maxcontact
    maxgap = 0.0; maxcontact = 0.0; worst_ang = [180, 0]
    for n in [-1, -2, -3]:
        fam = build(n, 10)
        P = {c: W_piece(c, *fam[c]) for c in fam}
        # integer check: W_n equals Y_n exactly
        for c in (Fr(n), Fr(n + 1)):
            assert max(abs(x - y) for x, y in zip(P[c], s.Yp(c))) < 1e-14
        def rec(a, b, d):
            global maxgap, maxcontact
            if d == 0: return
            m = med(a, b)
            for (u, v) in [(a, m), (m, b), (a, b)]:
                z, val = gap(P[u], P[v])
                maxgap = max(maxgap, abs(val))
                ku, wu, gu = fam[u]; kv, wv, gv = fam[v]
                pred = np.array([(kv * wu + ku * wv) / (ku + kv), wv - wu])
                maxcontact = max(maxcontact, np.abs(z - pred).max())
            A = angles(gap(P[a], P[m])[0], gap(P[m], P[b])[0], gap(P[a], P[b])[0])
            worst_ang[0] = min(worst_ang[0], min(A)); worst_ang[1] = max(worst_ang[1], max(A))
            rec(a, m, d - 1); rec(m, b, d - 1)
        rec(Fr(n), Fr(n + 1), 9)
        if n == -1:
            # compare with L6 wallexact (delta = 0, [-1, 0])
            L6 = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L6", "ustar", "wallexact_D4.json")))
            recs = L6["-1_0"]["rec"]
            dmax = max(abs(fam[Fr(e["c"])][1] - e["xw"][0]) for e in recs)
            log(f"[-1,0]: max |w (closed form) - xw (L6 wallexact, depth 4)| over {len(recs)} nodes = {dmax:.2e}")
        # Y_n / Y_{n+1} contact from the seam side equals the wall-family contact
        z, _ = gap(s.Yp(Fr(n)), s.Yp(Fr(n + 1)))
        k0, w0, g0 = fam[Fr(n)]; k1, w1, g1 = fam[Fr(n + 1)]
        log(f"[{n},{n+1}]: Y_n/Y_n+1 contact {z} vs ((w_n + w_n+1)/2, w_n+1 - w_n) = {((w0 + w1) / 2, w1 - w0)}")
    log(f"max |gap| over all Farey pairs used (depth 9, 3 unit intervals): {maxgap:.2e}")
    log(f"max |contact - (xi*, w_b - w_a)|: {maxcontact:.2e}")
    log(f"wall contact-triangle angles in [{worst_ang[0]:.4f}, {worst_ang[1]:.4f}] deg")
    out.close()

if __name__ == "__main__":
    main()
