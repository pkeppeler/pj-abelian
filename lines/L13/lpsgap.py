"""L13: the standard LPS gap configuration K(omega) of a triple of mutually externally tangent circles (float64).

Conventions (lines/L13/C11_extension.md sec. 1): M(a,b,c) = [[c+a, b],[b, c-a]]/2, m(C) = M(centre, r+2),
A^- = A - (tr A - 2) I (LPS sec. 2.2 prints a spurious factor 2). Contact x[s] = contact of the two pieces other than s;
arc s joins x[s+1], x[s+2]; apex cap[s] = intersection of its end tangents (tangent rule: at the contact with piece p the
tangent of piece s is along (c_p - c_s)^(1/2)). Normal form: phi_s = x.B.x/2 + a_s d_s^2/2, B = m(C0)^-,
d_s = n_s.(x - x[s+1]), n_s the unit normal of edge s pointing away from x[s].
"""
import numpy as np

def Mabc(a, b, c): return 0.5 * np.array([[c + a, b], [b, c - a]])
def m_of(cen, r): return Mabc(cen[0], cen[1], r + 2)
def minus(A): return A - (np.trace(A) - 2) * np.eye(2)
def csqrt(w):
    z = np.sqrt(complex(w[0], w[1])); return np.array([z.real, z.imag])
def unit(v): return v / np.linalg.norm(v)
def perp(v): return np.array([-v[1], v[0]])
def cross2(u, v): return u[0] * v[1] - u[1] * v[0]
def line_inter(p, d, q, e):
    t = np.linalg.solve(np.array([d, -e]).T, q - p); return p + t[0] * d
def tri_area(a, b, c): return 0.5 * abs(cross2(b - a, c - a))

def place(r1, r2, r3):
    """three mutually externally tangent circles with radii r1, r2, r3, counter-clockwise."""
    c1 = np.zeros(2); c2 = np.array([r1 + r2, 0.0])
    d13, d23, d12 = r1 + r3, r2 + r3, r1 + r2
    x = (d13 ** 2 - d23 ** 2 + d12 ** 2) / (2 * d12); y = np.sqrt(max(d13 ** 2 - x * x, 0.0))
    return [(c1, r1), (c2, r2), (np.array([x, y]), r3)]

def soddy_inner(C):
    k = [1 / r for _, r in C]; z = [complex(*c) for c, _ in C]
    s = k[0] * k[1] + k[1] * k[2] + k[2] * k[0]
    k0 = k[0] + k[1] + k[2] + 2 * np.sqrt(s)
    t = k[0] * k[1] * z[0] * z[1] + k[1] * k[2] * z[1] * z[2] + k[2] * k[0] * z[2] * z[0]
    best = None
    for sg in (1, -1):
        z0 = (k[0] * z[0] + k[1] * z[1] + k[2] * z[2] + sg * 2 * np.sqrt(t)) / k0
        res = max(abs(abs(z0 - zz) - (1 / k0 + 1 / kk)) / (1 / k0 + 1 / kk) for zz, kk in zip(z, k))
        if best is None or res < best[0]: best = (res, np.array([z0.real, z0.imag]), 1 / k0)
    return best[1], best[2], best[0]

def standard(C):
    """K(omega): contact triangle (inradius 1, incentre 0), apexes, normal-form data."""
    C0c, C0r, res = soddy_inner(C)
    v = [csqrt(c - C0c) for c, _ in C]
    # edge s is perpendicular to v_s: line {n_s . x = 1} with n_s = +-unit(v_s), signs so that 0 is inside
    n = [unit(vv) for vv in v]
    best = None
    for sg in [(1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)]:
        N = [sg[i] * n[i] for i in range(3)]
        # 0 inside iff sum lambda_i N_i = 0 with lambda_i > 0
        M = np.array([N[0], N[1]]).T; lam = np.linalg.solve(M, -N[2])
        if lam[0] > 0 and lam[1] > 0: best = N
    if best is None: raise ValueError("no triangle")
    n = best
    x = []
    for s in range(3):
        t, u = (s + 1) % 3, (s + 2) % 3
        x.append(np.linalg.solve(np.array([n[t], n[u]]), np.ones(2)))   # x_s = edge t ∩ edge u
    cap = []
    for s in range(3):
        t, u = (s + 1) % 3, (s + 2) % 3
        cap.append(line_inter(x[t], csqrt(C[u][0] - C[s][0]), x[u], csqrt(C[t][0] - C[s][0])))
    B = minus(m_of(C0c, C0r))
    a = [n[s] @ (m_of(*C[s]) - B) @ n[s] for s in range(3)]
    return dict(C=C, C0=(C0c, C0r), soddy_res=res, x=x, n=n, cap=cap, B=B, a=a)

def lps_step(g):
    """Lemma 7.4 (corrected): X0, touching points y_s, constant K; phi_0 = x.B.x/2 + b|x-X0|^2/2 + K."""
    x, n, a = g["x"], g["n"], g["a"]; b = g["C0"][1]
    w = [np.sqrt(1 / b - 1 / a[s]) for s in range(3)]
    beta = [w[s] * np.linalg.norm(x[(s + 1) % 3] - x[(s + 2) % 3]) for s in range(3)]
    X0 = sum(beta[s] * x[s] for s in range(3)) / sum(beta)
    h = [-(X0 - x[(s + 1) % 3]) @ n[s] for s in range(3)]
    y = [X0 + a[s] * h[s] / (a[s] - b) * n[s] for s in range(3)]
    K = -0.5 * h[0] ** 2 * a[0] * b / (a[0] - b)
    return X0, y, K, h

def lemma75_B(As, pts):
    """LPS Lemma 7.5: B with A_i - B = alpha_i q_i^perp (x) q_i^perp, q_i = p_j - p_k (p non-collinear)."""
    q = [pts[(i + 2) % 3] - pts[(i + 1) % 3] for i in range(3)]
    mq = [np.outer(perp(qq), perp(qq)) for qq in q]
    def vec(S): return np.array([S[0, 0], S[1, 1], S[0, 1]])
    # unknowns alpha_0, alpha_1, alpha_2 ; equations A_0 - a0 m0 = A_1 - a1 m1 = A_2 - a2 m2 (6 eq, 3 unknowns)
    M = np.zeros((6, 3)); R = np.zeros(6)
    M[0:3, 0] = vec(mq[0]); M[0:3, 1] = -vec(mq[1]); R[0:3] = vec(As[0] - As[1])
    M[3:6, 0] = vec(mq[0]); M[3:6, 2] = -vec(mq[2]); R[3:6] = vec(As[0] - As[2])
    al, resid, *_ = np.linalg.lstsq(M, R, rcond=None)
    B = As[0] - al[0] * mq[0]
    return B, np.linalg.norm(M @ al - R)
