"""LPS chord rule as an exact identity (referee request): the edges of the Farey contact triangle are parallel to the
half-angle lines of c_G - c_i, G = inner Soddy circle of the Ford triple (rational: curvature 4(k_a^2 + k_a k_b + k_b^2)).
Normalisation k_a = 1, k_b = r, k_m = 1 + r, c_a = 0. P side: centres (1/k^2, 2c); Y side: (-1/k^2, 2c);
walls: (1/k^2 - 2, 2c) (shift of P). Half-angle direction of w = (p, q): (|w| + p, q), |w| = rho_G + rho_i rational.
Contact-triangle edges from Theorem 2 (P: T(r); Y: coordinate swap; the scale factors c Lam are scalars).
Log: chord_rule.log"""
import sympy as sp
r = sp.symbols("r", positive=True)
k = {"a": sp.Integer(1), "b": r, "m": 1 + r}
c = {"a": sp.Integer(0), "b": 1/r, "m": 1/(1 + r)}
out = open("chord_rule.log", "w")
def log(*x):
    t = " ".join(str(v) for v in x); print(t); out.write(t + "\n")
kG = 4*(k["a"]**2 + k["a"]*k["b"] + k["b"]**2)
log("identity k_a^2 k_m^2 + k_m^2 k_b^2 + k_b^2 k_a^2 - (k_a^2 + k_a k_b + k_b^2)^2 =",
    sp.expand(k["a"]**2*k["m"]**2 + k["m"]**2*k["b"]**2 + k["b"]**2*k["a"]**2 - (k["a"]**2 + k["a"]*k["b"] + k["b"]**2)**2))
for side, sgn in (("P", 1), ("Y", -1)):
    C = {i: sp.Matrix([sgn/k[i]**2, 2*c[i]]) for i in k}; rad = {i: 1/k[i]**2 for i in k}
    x, y = sp.symbols("x y"); rhoG = 1/kG
    eqs = [(x - C[i][0])**2 + (y - C[i][1])**2 - (rhoG + rad[i])**2 for i in ("a", "b", "m")]
    sol = sp.solve([sp.expand(eqs[0] - eqs[1]), sp.expand(eqs[0] - eqs[2])], [x, y], dict=True)[0]
    G = sp.Matrix([sp.simplify(sol[x]), sp.simplify(sol[y])])
    log(side, "inner Soddy circle: centre", list(G), "radius", rhoG, " tangency residuals:",
        [sp.simplify(e.subs({x: G[0], y: G[1]})) for e in eqs])
    half = {i: sp.Matrix([rhoG + rad[i] + (G - C[i])[0], (G - C[i])[1]]) for i in k}
    T = {"am-ab": sp.Matrix([-2, -(2*r + 1)]), "mb-ab": sp.Matrix([2*r, -(r + 2)])}
    T["mb-am"] = T["mb-ab"] - T["am-ab"]
    if side == "Y": T = {kk: sp.Matrix([v[1], v[0]]) for kk, v in T.items()}
    for edge, piece in (("am-ab", "a"), ("mb-ab", "b"), ("mb-am", "m")):
        cross = sp.simplify(T[edge][0]*half[piece][1] - T[edge][1]*half[piece][0])
        log(f"  {side}: edge z_{edge} parallel to half-angle line of c_G - c_{piece}: cross product = {cross}")
log("walls: centres differ from P by the constant (-2, 0), so all differences and the inner circle shift together: same result as P.")
out.close()
