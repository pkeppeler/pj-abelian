"""S3 at real nodes near the s -> 0 corner (orchestrator 20:43Z): is the grandchild contact g = z^Y_{m', b} (m' = m (+) b)
strictly inside L11's octagon container U_mu = [S(a), A, c_a, z_ab, c_b, B, S(b), Ap] (formulas copied from
lines/L11/yside_hex_proof.py, cont_num)? Signed distance to the boundary (+ inside) relative to |g - S(b)|.
Also the same for the left grandchild z_{m'', m}... not needed here. Log: s3_check.log"""
import numpy as np
from fractions import Fraction as Fr
from l10core import SeamPath, gap, TAU
s = SeamPath(); tf = TAU
def Sp(X, Y): return np.array([(X + Y) / 2, (X - Y) / 2])
def hex_num(rr, dXv, dYv, Zv):
    D2v = (6*tf**2 + 10*tf + 4)*rr**2 + (17*tf**2 + 17*tf + 10)*rr + (6*tf**2 + 10*tf + 4)
    sc = tf*(tf + 1)/D2v*(dXv*(rr*tf + 1) - dYv*(rr + tf))
    H = [(0, 0), (-1, -rr), (-2, -(2*rr + 1)), (rr - 1, -2*(rr + 1)), (2*rr, -(rr + 2)), (rr, -1)]
    return [Zv + sc*np.array([h[1], h[0]]) for h in H]
def cont_num(rr, dXv, dYv, ov):
    thX = tf/(tf + rr); thY = 1/(1 + rr*tf)
    m = Sp(thX*dXv, thY*dYv); Sbv = Sp(dXv, dYv)
    Zv = ov + np.array([m[0] + rr*m[1] + (Sbv[1] - m[1])/rr, m[1]])
    Sav = ov; Sbv = ov + Sbv
    hx = hex_num(rr, dXv, dYv, Zv); ca_, cb_ = hx[1], hx[5]
    A_ = ca_ + (Sav[1] - ca_[1])*np.array([rr + 1, 1.0]); B_ = cb_ + (Sbv[1] - cb_[1])/(-rr)*np.array([rr + 1, -rr])
    ax = (Sbv[1] + Sbv[0] - Sav[1] + Sav[0])/2
    return [Sav, A_, ca_, Zv, cb_, B_, Sbv, np.array([ax, Sav[1] + ax - Sav[0]])]
def signed_dist(H, p):
    wn = 0.0; dmin = np.inf
    for i in range(len(H)):
        a, b = H[i], H[(i + 1) % len(H)]; ab = b - a
        tt = np.clip(np.dot(p - a, ab)/max(np.dot(ab, ab), 1e-300), 0, 1)
        dmin = min(dmin, np.linalg.norm(a + tt*ab - p))
        u, v = a - p, b - p; wn += np.arctan2(u[0]*v[1] - u[1]*v[0], np.dot(u, v))
    return dmin if abs(wn) > np.pi else -dmin
def med(a, b): return Fr(a.numerator + b.numerator, a.denominator + b.denominator)
out = open("s3_check.log", "w")
def log(*x):
    t = " ".join(str(v) for v in x); print(t); out.write(t + "\n")
for (L, R) in [(6, 3), (7, 3), (8, 3), (7, 4), (8, 4), (9, 4), (8, 5), (9, 5), (10, 6), (4, 3), (5, 4), (6, 4)]:
    a, b = Fr(-1), Fr(0)
    for _ in range(L): b = med(a, b)
    for _ in range(R): a = med(a, b)
    ka, kb = s.at(a)[0], s.at(b)[0]; r = kb/ka
    Sa, Sb = s.S(a), s.S(b); d = Sb - Sa; dXv, dYv = d.sum(), d[0] - d[1]
    Q = dYv/dXv*(r + tf)/(r*tf + 1)
    U = cont_num(r, dXv, dYv, Sa)
    zab = gap(s.Yp(a), s.Yp(b))[0]
    m = med(a, b); mp = med(m, b)
    g = gap(s.Yp(mp), s.Yp(b))[0]
    sd = signed_dist(U, g); rel = sd/np.linalg.norm(g - Sb)
    log(f"L^{L} R^{R}: r={r:.4f} Q={Q:.5f} j={round(np.log(Q/0.7742465846681)/np.log(tf**2))}: |z_ab(formula) - z_ab(gap)| = "
        f"{np.linalg.norm(U[3]-zab):.1e}; g - S(b) = {np.array2string(g - Sb, precision=3)}; signed dist/|g - S(b)| = {rel:+.4f}"
        f"  B - S(b) = {np.array2string(U[5] - Sb, precision=3)}")
out.close()
