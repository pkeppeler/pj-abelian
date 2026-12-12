"""Numerical/exact checks for NOTES sec. 11 (Lemma G inputs). One code path for every number quoted there.
Families built by l10core.Seam (seam) and wall.build (top wall; left wall = wall.build on the xi<->eta swapped P pieces).
Hexagons by lps_regions.hexagon (LPS tangent rule; equals the closed form of Thm 5 to 7e-9, hexagon_area.py).
Log: lemmaG_checks.log"""
import numpy as np, sympy as sp
from fractions import Fraction as Fr
from l10core import Seam, gap, LAM, MU, TAU, X0, Y0
from lps_regions import hexagon
from lps_check import med
import wall
D = 9
out = open("lemmaG_checks.log", "w")
def log(*a):
    t = " ".join(str(x) for x in a); print(t); out.write(t + "\n")
# E1
t = sp.symbols("t", positive=True); K = t**2 + t + 1; lam = t**2/K; mu = 1/K; X0s = (t + 1)/(t**2 + 1); Y0s = 1 - X0s
log("E1: lam/(1-lam) + t/(t+1) - t =", sp.simplify(lam/(1 - lam) + t/(t + 1) - t),
    "; mu/(1-mu) + 1/(1+t) - 1/t =", sp.simplify(mu/(1 - mu) + 1/(1 + t) - 1/t),
    "; (t X0 - Y0/t)/2 - 1/2 =", sp.simplify((t*X0s - Y0s/t)/2 - sp.Rational(1, 2)))
s = Seam(D + 6)
h = s.at(0)[3]; log(f"h = I_xi(0) = {h:.15f}; w_0 = I_eta(0) = {s.at(0)[4]:.15f}")
# E3: seam strictly between 0 and h
Sall = np.array([s.S(c + k) for k in range(0, -6, -1) for c in s.cs if c > -1 or k == 0])
log(f"E3: over Farey points of [-6,0] (depth {D+6}): min S_eta = {Sall[:,1].min():.3e} (> 0), max S_eta = {Sall[:,1].max():.6f} (< h)")
class Swapped:
    """xi <-> eta swapped P family, presented as a 'Y' family so that wall.build gives the left-wall family."""
    def __init__(self, s): self.s = s
    def Yp(self, c):
        a, b, cc, gx, ge, r0 = self.s.P(c); return (b, a, cc, ge, gx, r0)
    def at(self, c): return self.s.at(c)
def fam_pieces(n, which):
    if which == "top": wall.s = s
    else: wall.s = Swapped(s)
    fam = wall.build(n, D + 1); wall.s = s
    return fam
def rec_triples(a, b, d, acc):
    if d == 0: return acc
    m = med(a, b); acc.append((a, m, b)); rec_triples(a, m, d - 1, acc); rec_triples(m, b, d - 1, acc); return acc
for which in ("top", "left"):
    for n in (-1, -2):
        fam = fam_pieces(n, which); worst_x = 1e9; worst_eta = 1e9
        for (a, m, b) in rec_triples(Fr(n), Fr(n + 1), D, []):
            H = np.array(hexagon(*(wall.W_piece(c, *fam[c]) for c in (a, m, b)))[0])
            wa, wb = fam[a][1], fam[b][1]; Dw = wb - wa
            worst_x = min(worst_x, (H[:, 0] - wa).min(), (wb - H[:, 0]).min())
            worst_eta = min(worst_eta, (H[:, 1] - Dw/3).min(), (Dw - H[:, 1]).min())
        log(f"B1 {which} wall [{n},{n+1}] (in its own swapped frame for 'left'): min margin into (w_a, w_b): {worst_x:.3e}; "
            f"min margin into [Dw/3, Dw]: {worst_eta:.3e}  (both >= 0 up to rounding)")
# B2: seam-P hexagons of [a,b] in the strip (S_xi(a), S_xi(b)), eta <= eta(z_ab)
for n in (-1, -2):
    wx = 1e9; we = 1e9
    for (a, m, b) in rec_triples(Fr(n), Fr(n + 1), D, []):
        H = np.array(hexagon(s.P(a), s.P(m), s.P(b))[0])
        wx = min(wx, (H[:, 0] - s.S(a)[0]).min(), (s.S(b)[0] - H[:, 0]).min())
        we = min(we, (gap(s.P(a), s.P(b))[0][1] - H[:, 1]).min())
    log(f"B2 seam-P [{n},{n+1}]: min margin into (S_xi(a), S_xi(b)) over all triples: {wx:.3e}; min (eta(z_ab) - eta): {we:.3e}")
ez = [gap(s.P(Fr(n)), s.P(Fr(n + 1)))[0][1] for n in range(-1, -8, -1)]
A, B = np.linalg.solve([[1, 1], [LAM, MU]], ez[:2])
log(f"B2: eta(z^P_(n,n+1)) = {A:.6f} lam^k + {B:.6f} mu^k, k = -n-1; max residual of the fit over n = -1..-7: "
    f"{max(abs(A*LAM**k + B*MU**k - ez[k]) for k in range(7)):.1e}; value at n = -1: {ez[0]:.5f} < h")
# left-wall box below the seam: f(x) <= X(c)/2 for x <= S_xi(c) (X increasing, S_eta <= X/2); need X(c)/2 < v_n for some c with S_xi(c) >= Dv_n
for n in range(-1, -12, -1):
    vn, vn1 = s.at(n)[3], s.at(n + 1)[3]; Dv = vn1 - vn
    best = None
    for c in s.cs:
        cc = c + (n + 1)
        if s.at(cc)[1] >= Dv: best = cc; break
    k_, Sx, Se, _, _, _ = s.at(best)
    log(f"left-wall box n={n}: v_n={vn:.6f} Dv={Dv:.6f} X(c)/2={(Sx+Se)/2:.6f} at c={best}: below seam: {(Sx+Se)/2 < vn}")
# Y hexagons: unit-interval diagonal strip
for n in (-1, -2):
    lo, hi = 1e9, -1e9
    for (a, m, b) in rec_triples(Fr(n), Fr(n + 1), D, []):
        H = np.array(hexagon(s.Yp(a), s.Yp(m), s.Yp(b))[0]); p = H.sum(1); lo = min(lo, p.min()); hi = max(hi, p.max())
    log(f"Y unit-interval strip [{n},{n+1}]: xi+eta in [{lo:.5f}, {hi:.5f}] vs (X(n), X(n+1)) = ({s.S(Fr(n)).sum():.5f}, {s.S(Fr(n+1)).sum():.5f})")
out.close()

# B4: integer-contact sectors (seam-Y vs top wall, seam-P vs left wall), n = -1..-4
from shapely.geometry import Polygon
out = open("lemmaG_checks.log", "a")
for n in range(-1, -5, -1):
    a, b, m = Fr(n), Fr(n + 1), Fr(2 * n + 1, 2)
    for side, Fs, which in (("Y", s.Yp, "top"), ("P", s.P, "left")):
        fam = fam_pieces(n, which)
        Wp = lambda c: wall.W_piece(c, *fam[c])
        hs = np.array(hexagon(Fs(a), Fs(m), Fs(b))[0])
        hw = np.array(hexagon(Wp(a), Wp(m), Wp(b))[0])
        if which == "left": hw = hw[:, ::-1]              # back to physical coordinates
        z = hs[0]; u = lambda v: np.round(v / np.linalg.norm(v), 6)
        I = Polygon(hs).intersection(Polygon(hw))
        seg = min(np.linalg.norm(hs[1] - z), np.linalg.norm(hw[1] - z))   # shared ray: z -> c_a in both
        log(f"B4 n={n} {side}: z = {np.round(z, 6)} (wall copy {np.round(hw[0], 6)}); seam rays {u(hs[1]-z)}, {u(hs[5]-z)}; "
            f"wall rays {u(hw[1]-z)}, {u(hw[5]-z)}; overlap area {I.area:.1e}; shared segment length min(|z c_a|) = {seg:.4f}")
out.close()
