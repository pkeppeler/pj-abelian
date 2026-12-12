"""Exact LPS fill hexagon of a Farey triple, symbolically in r: area(Z) = (3/2) area(contact triangle), and the apexes.
Normalisation: k_a = 1, k_b = r, k_m = 1 + r; P-side contacts z_ab = 0, z_am = (-2, -(2r+1)), z_mb = (2r, -(r+2))
(Theorem 2 up to the positive factor c Lam_P; Y side and walls: see the remarks at the end). Circle centres
(Hessian (A, B, C) -> (A - B, 2C)) of P_c: (1/k^2, 2c). Half-angle direction of w = (p, q) is (|w| + p, q); for Ford
neighbours |w| is rational: |(x - 1/x, 2)| = x + 1/x. Log: hexagon_area.log"""
import sympy as sp
r = sp.symbols("r", positive=True)
ka, kb, km = sp.Integer(1), r, 1 + r
a = sp.Integer(0); b = a + 1/(ka*kb); m = a + 1/(ka*km)
C = {"a": sp.Matrix([1/ka**2, 2*a]), "b": sp.Matrix([1/kb**2, 2*b]), "m": sp.Matrix([1/km**2, 2*m])}
z = {("a", "b"): sp.Matrix([0, 0]), ("a", "m"): sp.Matrix([-2, -(2*r + 1)]), ("m", "b"): sp.Matrix([2*r, -(r + 2)])}
def Z(i, j): return z[(i, j)] if (i, j) in z else z[(j, i)]
def half(w):
    p, q = w
    nrm = sp.sqrt(sp.factor(p**2 + q**2))
    nrm = sp.simplify(sp.sqrt(sp.factor(p**2 + q**2)))
    return sp.Matrix([sp.simplify(nrm + p), q])
def meet(p1, d1, p2, d2):
    t, s = sp.symbols("t s")
    sol = sp.solve(list(p1 + t*d1 - p2 - s*d2), [t, s], dict=True)[0]
    return sp.simplify(p1 + sol[t]*d1)
apex = {}
for i, (j, k) in {"a": ("b", "m"), "m": ("a", "b"), "b": ("m", "a")}.items():
    apex[i] = meet(Z(i, j), half(C[j] - C[i]), Z(i, k), half(C[k] - C[i]))
def area(pts):
    s = 0
    for P, Q in zip(pts, pts[1:] + pts[:1]): s += P[0]*Q[1] - P[1]*Q[0]
    return sp.simplify(s/2)
T = [Z("a", "b"), Z("a", "m"), Z("m", "b")]
H = [Z("a", "b"), apex["a"], Z("a", "m"), apex["m"], Z("m", "b"), apex["b"]]
out = open("hexagon_area.log", "w")
def log(*x):
    t = " ".join(str(v) for v in x); print(t); out.write(t + "\n")
for i in apex: log(f"apex c_{i} =", [sp.factor(e) for e in apex[i]])
log("area(T) =", sp.factor(area(T)), "  area(Z) =", sp.factor(area(H)), "  ratio =", sp.simplify(area(H)/area(T)))
# outer triangles separately
for i, (j, k) in {"a": ("b", "m"), "m": ("a", "b"), "b": ("m", "a")}.items():
    log(f"outer triangle at c_{i}: area / area(T) =", sp.factor(sp.simplify(area([Z(i, j), apex[i], Z(i, k)]) / area(T))))
# right angles at contacts: tangent of i at contact with j  vs tangent of j at contact with i
for (i, j) in [("a", "b"), ("a", "m"), ("m", "b")]:
    log(f"right angle at z_{i}{j}:", sp.simplify(half(C[j] - C[i]).dot(half(C[i] - C[j]))) == 0)
log("Walls: wall-family centres (1/k^2 - 2, 2c) differ from the P ones by a constant shift, so the same tangent directions;"
    " wall contact triangle is the same T(r) (Thm 3 (c)): identical hexagon, ratio 3/2.")
log("Y side: centres (-1/k^2, 2c) and contact triangle = coordinate swap of T(r) times Lam_Y; swapping coordinates maps"
    " the direction (|w| + p, q) of w = (p, q) to that of the swapped/reflected centre difference -- checked numerically"
    " by the orchestrator (ratio 3/2 to 1e-12) and below.")
out.close()

# numerical check of the closed-form hexagon on all three families, depth 8:
# P: Z = z_ab + c Lam_P H(r);  Y: Z = z_ab + c Lam_Y swap(H(r));  wall: Z = z_ab + Dw/(3(1+r)) H(r)
if __name__ == "__main__":
    import numpy as np
    from fractions import Fraction as Fr
    from l10core import Seam, gap, TAU
    from lps_regions import hexagon
    from lps_check import med
    import wall
    s = Seam(12); wfam = wall.build(-1, 9)
    def Hn(r): return np.array([[0, 0], [-1, -r], [-2, -(2*r + 1)], [r - 1, -2*(r + 1)], [2*r, -(r + 2)], [r, -1]], float)
    D2 = lambda r: (6*TAU**2 + 10*TAU + 4)*r**2 + (17*TAU**2 + 17*TAU + 10)*r + (6*TAU**2 + 10*TAU + 4)
    worst = {"P": 0, "Y": 0, "W": 0}
    def rec(a, b, d):
        if d == 0: return
        m = med(a, b); r = s.at(b)[0]/s.at(a)[0]
        Sa, Sb = s.S(a), s.S(b); dX = (Sb - Sa).sum(); dY = (Sb - Sa)[0] - (Sb - Sa)[1]
        c = TAU*(TAU + 1)/D2(r)
        for key, F, scale, sw in (("P", s.P, c*(dX*(r*TAU + 1) + dY*(r + TAU)), False),
                                  ("Y", s.Yp, c*(dX*(r*TAU + 1) - dY*(r + TAU)), True)):
            hx = np.array(hexagon(F(a), F(m), F(b))[0]); H = Hn(r)[:, ::-1] if sw else Hn(r)
            pred = hx[0] + scale*H
            worst[key] = max(worst[key], np.abs(hx - pred).max()/abs(scale))
        ka, wa, _ = wfam[a]; kb, wb, _ = wfam[b]
        hx = np.array(hexagon(wall.W_piece(a, *wfam[a]), wall.W_piece(m, *wfam[m]), wall.W_piece(b, *wfam[b]))[0])
        sc = (wb - wa)/(3*(1 + r)); worst["W"] = max(worst["W"], np.abs(hx - (hx[0] + sc*Hn(r))).max()/sc)
        rec(a, m, d - 1); rec(m, b, d - 1)
    rec(Fr(-1), Fr(0), 8)
    msg = f"closed-form hexagon vs constructed, depth 8 (relative to scale): {worst}"
    print(msg); open("hexagon_area.log", "a").write(msg + "\n")
