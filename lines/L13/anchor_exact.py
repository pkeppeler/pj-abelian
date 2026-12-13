"""L13: exact anchor point for the connectedness argument of C11_extension.md sec. 3 (Proposition K).

At omega_0 = the Ford triple of our P-side gap (-1, -1/2, 0) (radii 1, 1/4, 1; band-packing centres (1/k^2, 2c)),
build the standard configuration K(omega_0) exactly (sympy; everything lies in Q(sqrt 13)) and verify:
  (ii)  apex sign conditions d_s(c_s) > 0, d_t(c_s) < 0, d_u(c_s) < 0 for all s, and right angles at the contacts;
  (E)   at each corner u: (x_u, y_s, y_t) non-collinear, and the Lemma 7.5 matrix B'_u of (phi_0, phi_s, phi_t)
        equals m(C'_u)^-, C'_u the successor of (C_s, C_t, C_0);
  [Y]   y_s = centroid of the control triangle (x_t, c_s, x_u)   (consequence of (E) + median lemma; checked);
  identities used for kappa: area(Delta_s)/area(T) = k_s/k_0, area(y-triangle)/area(T) = 1/3.
Exits nonzero on failure. Log: anchor_exact.log
"""
import os, sys
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__))
out = open(os.path.join(HERE, "anchor_exact.log"), "w")
def log(*a):
    t = " ".join(str(v) for v in a); print(t); out.write(t + "\n")
FAIL = []
def check(c, w):
    log(("ok   " if c else "FAIL ") + w)
    if not c: FAIL.append(w)
R = sp.Rational; V = lambda a, b: sp.Matrix([a, b])
def simp(e): return sp.nsimplify(sp.simplify(e)) if False else sp.simplify(sp.radsimp(e))
def M(a, b, c): return sp.Matrix([[c + a, b], [b, c - a]]) / 2
def m_of(C): (c, r) = C; return M(c[0], c[1], r + 2)
def minus(A): return A - (A.trace() - 2) * sp.eye(2)
def half(w):
    """a vector along the complex square root of w = (p, q) (q != 0 or p > 0): (|w| + p, q)."""
    if simp(w[1]) == 0 and simp(w[0]) < 0: return V(0, 1)          # w on the negative real axis
    return V(sp.sqrt(w[0] ** 2 + w[1] ** 2) + w[0], w[1])
def perp(v): return V(-v[1], v[0])
def cross(u, v): return u[0] * v[1] - u[1] * v[0]
def inter(p, d, q, e):
    t = sp.symbols("t"); s_ = sp.symbols("s_")
    sol = sp.solve(list(p + t * d - q - s_ * e), [t, s_], dict=True)[0]
    return (p + sol[t] * d).applyfunc(simp)
def area(a, b, c): return sp.Abs(cross(b - a, c - a)) / 2
def soddy(Cs):
    """successor of three mutually externally tangent circles: the tangent circle of curvature k1+k2+k3+2sqrt(..)."""
    k = [1 / r for _, r in Cs]
    k0 = simp(sum(k) + 2 * sp.sqrt(k[0] * k[1] + k[1] * k[2] + k[2] * k[0])); r0 = 1 / k0
    x, y = sp.symbols("x y", real=True)
    eqs = [(x - c[0]) ** 2 + (y - c[1]) ** 2 - (r + r0) ** 2 for c, r in Cs]
    sols = sp.solve([sp.expand(eqs[0] - eqs[1]), sp.expand(eqs[0] - eqs[2])], [x, y], dict=True)
    sol = sols[0]
    cen = V(simp(sol[x]), simp(sol[y]))
    assert all(simp(e.subs({x: cen[0], y: cen[1]})) == 0 for e in eqs)
    return (cen, r0)

# omega_0: P side Ford circles for c = -1, -1/2, 0 (k = 1, 2, 1): centres (1/k^2, 2c), radii 1/k^2
C = [(V(1, -2), R(1)), (V(R(1, 4), -1), R(1, 4)), (V(1, 0), R(1))]
for i in range(3):
    for j in range(i + 1, 3):
        assert simp((C[i][0] - C[j][0]).norm() - (C[i][1] + C[j][1])) == 0
C0 = soddy(C)
log("omega_0: circles", [(list(c), r) for c, r in C], " successor C0:", list(C0[0]), C0[1])
B = minus(m_of(C0))
# contact triangle: edge s perpendicular to v_s = (c_s - c_0)^(1/2); edges as lines n_s . x = 1 around 0
n = [half(C[s][0] - C0[0]) for s in range(3)]
n = [v / sp.sqrt(v.dot(v)) for v in n]
sg = None
for cand in [(1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)]:
    N = [cand[i] * n[i] for i in range(3)]
    lam = sp.Matrix.hstack(N[0], N[1]).solve(-N[2])
    if all(simp(l) > 0 for l in lam): sg = cand
n = [(sg[i] * n[i]).applyfunc(simp) for i in range(3)]
x = []
for s in range(3):
    t, u = (s + 1) % 3, (s + 2) % 3
    x.append(sp.Matrix.vstack(n[t].T, n[u].T).solve(sp.Matrix([1, 1])).applyfunc(simp))
cap = []
for s in range(3):
    t, u = (s + 1) % 3, (s + 2) % 3
    cap.append(inter(x[t], half(C[u][0] - C[s][0]), x[u], half(C[t][0] - C[s][0])))
def d(s, z): return simp(n[s].dot(z - x[(s + 1) % 3]))
for s in range(3):
    t, u = (s + 1) % 3, (s + 2) % 3
    check(d(s, cap[s]) > 0 and d(t, cap[s]) < 0 and d(u, cap[s]) < 0,
          f"(ii) apex c_{s}: d_s = {d(s, cap[s])}, d_t = {d(t, cap[s])}, d_u = {d(u, cap[s])}")
    check(simp((cap[t] - x[s]).dot(cap[u] - x[s])) == 0, f"right angle at x_{s}")
# normal form: A_s - B = a_s n_s n_s^T
A = [m_of(C[s]) for s in range(3)]
a = []
for s in range(3):
    a_s = simp((n[s].T * (A[s] - B) * n[s])[0]); a.append(a_s)
    check(all(simp(e) == 0 for e in (A[s] - B - a_s * n[s] * n[s].T)), f"normal form A_{s} - B = a_s n_s n_s^T, a_s = {a_s}")
# quadratics phi_s = x.B.x/2 + a_s d_s^2/2 ; Lemma 7.4 (corrected)
X, Yv = sp.symbols("X Y"); P = V(X, Yv)
def phi_s(s): return (P.T * B * P)[0] / 2 + a[s] * d(s, P) ** 2 / 2
b = C0[1]
w = [sp.sqrt(1 / b - 1 / a[s]) for s in range(3)]
beta = [w[s] * (x[(s + 1) % 3] - x[(s + 2) % 3]).norm() for s in range(3)]
X0 = ((beta[0] * x[0] + beta[1] * x[1] + beta[2] * x[2]) / sum(beta)).applyfunc(simp)
h = [simp(-d(s, X0)) for s in range(3)]
check(all(hh > 0 for hh in h), f"X0 inside T (h = {h})")
Ks = [simp(-h[s] ** 2 * a[s] * b / (a[s] - b) / 2) for s in range(3)]
check(simp(Ks[0] - Ks[1]) == 0 and simp(Ks[0] - Ks[2]) == 0, "Lemma 7.4 constant K consistent")
K = Ks[0]
phi0 = (P.T * B * P)[0] / 2 + b * (P - X0).dot(P - X0) / 2 + K
y = [(X0 + a[s] * h[s] / (a[s] - b) * n[s]).applyfunc(simp) for s in range(3)]
def grad(f): return V(sp.diff(f, X), sp.diff(f, Yv))
for s in range(3):
    sub = {X: y[s][0], Yv: y[s][1]}
    e1 = simp((phi0 - phi_s(s)).subs(sub)); e2 = [simp(e) for e in (grad(phi0) - grad(phi_s(s))).subs(sub)]
    check(e1 == 0 and e2 == [0, 0], f"phi_0 touches phi_{s} to first order at y_{s}")
    t, u = (s + 1) % 3, (s + 2) % 3
    check(all(simp(e) == 0 for e in (y[s] - (x[t] + cap[s] + x[u]) / 3)), f"[Y] y_{s} = centroid of (x_t, c_s, x_u)")
check(all(simp(e) == 0 for e in (sp.hessian(phi0, (X, Yv)) - m_of(C0))), "Hess phi_0 = m(C0)")
# (E) at each corner
A0 = m_of(C0)
def lemma75(As, pts):
    q = [pts[(i + 2) % 3] - pts[(i + 1) % 3] for i in range(3)]
    mq = [perp(qq) * perp(qq).T for qq in q]
    al = sp.symbols("al0:3")
    eqs = list(As[0] - al[0] * mq[0] - As[1] + al[1] * mq[1]) + list(As[0] - al[0] * mq[0] - As[2] + al[2] * mq[2])
    sol = sp.solve([simp(e) for e in eqs], al, dict=True)
    assert len(sol) == 1
    return (As[0] - sol[0][al[0]] * mq[0]).applyfunc(simp)
for u in range(3):
    s, t = (u + 1) % 3, (u + 2) % 3
    Ppts = [x[u], y[t], y[s]]      # phi_0 opposite x_u, phi_s opposite y_t, phi_t opposite y_s
    det = simp(cross(Ppts[1] - Ppts[0], Ppts[2] - Ppts[0]))
    check(det != 0, f"(E) corner {u}: contacts non-collinear (det = {det})")
    Bp = lemma75([A0, A[s], A[t]], Ppts)
    Cn = soddy([C[s], C[t], C0])
    good = minus(m_of(Cn)); bad = minus(m_of(C[u]))
    check(all(simp(e) == 0 for e in (Bp - good)), f"(E) corner {u}: B'_u = m(C'_u)^-, C'_u = {list(Cn[0])}, r = {Cn[1]}")
    check(any(simp(e) != 0 for e in (Bp - bad)), f"(E) corner {u}: B'_u != m(C_u)^-")
AT = area(*x)
kk = [1 / C[s][1] for s in range(3)]; k0 = 1 / C0[1]
for s in range(3):
    check(simp(area(x[(s + 1) % 3], cap[s], x[(s + 2) % 3]) / AT - kk[s] / k0) == 0, f"area(Delta_{s})/area(T) = k_s/k_0 = {kk[s] / k0}")
check(simp(area(*y) / AT) == R(1, 3), "area(y_1 y_2 y_3)/area(T) = 1/3")
log("RESULT:", "PASS" if not FAIL else f"FAIL ({len(FAIL)})")
out.close(); sys.exit(1 if FAIL else 0)
