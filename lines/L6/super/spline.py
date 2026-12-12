"""C^1 piecewise-quadratic supersolution v on the quarter [0, 1/2] x [0, H] (even in xi about 1/2), glued C^1 to the band
b = xi(xi-1) at eta = H.  Mesh: nx x ny squares, each cut by both diagonals (4 triangles), one quadratic per triangle.
Constraints (all linear except the Hessian cones):
  * C^1 across every interior edge (value at 3 points, gradient at both endpoints);
  * symmetry: d_xi v = 0 on xi = 1/2;  band glue: v = b, grad v = grad b on eta = H;
  * walls: v >= 0 on xi = 0 and eta = 0, imposed via nonnegative Bernstein coefficients of the edge quadratics (sufficient);
  * Hessian of each triangle in a chosen cone of Gamma-bar: either tr <= 2 (floor) or A <= N_C = M(z_C) + (1 + r_C/2) I.
Then u <= v (L9's comparison for C^{1,1} supersolutions) and the cap height is <= H."""
import numpy as np, cvxpy as cp, itertools

def mesh(nx, ny, H):
    xs = np.linspace(0, 0.5, nx + 1); ys = np.linspace(0, H, ny + 1)
    tris = []   # each: 3 vertices (as tuples)
    for i in range(nx):
        for j in range(ny):
            x0, x1, y0, y1 = xs[i], xs[i + 1], ys[j], ys[j + 1]
            c = ((x0 + x1) / 2, (y0 + y1) / 2)
            corners = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
            for k in range(4):
                tris.append((corners[k], corners[(k + 1) % 4], c))
    return tris, xs, ys

def basis(x, y):
    return np.array([1, x, y, x * x, x * y, y * y])
def grad_basis(x, y):
    return np.array([[0, 1, 0, 2 * x, y, 0], [0, 0, 1, 0, x, 2 * y]])

def solve(nx, ny, H, cone_of, objective="int", verbose=False):
    tris, xs, ys = mesh(nx, ny, H)
    nt = len(tris)
    C = cp.Variable((nt, 6))
    cons = []
    # edges
    edge_map = {}
    for t, tri in enumerate(tris):
        for a, b in ((0, 1), (1, 2), (2, 0)):
            key = tuple(sorted((tuple(np.round(tri[a], 12)), tuple(np.round(tri[b], 12)))))
            edge_map.setdefault(key, []).append(t)
    rows_eq = []; rhs_eq = []
    def eq(t, vec, val):
        rows_eq.append((t, vec)); rhs_eq.append(val)
    bern = []
    for key, ts in edge_map.items():
        P, Q = np.array(key[0]), np.array(key[1]); M = (P + Q) / 2
        if len(ts) == 2:
            t1, t2 = ts
            for pt in (P, Q, M):
                cons.append(basis(*pt) @ C[t1] == basis(*pt) @ C[t2])
            for pt in (P, Q):
                cons.append(grad_basis(*pt) @ C[t1] == grad_basis(*pt) @ C[t2])
        else:
            t = ts[0]
            if abs(P[0] - 0.5) < 1e-12 and abs(Q[0] - 0.5) < 1e-12:          # symmetry line
                for pt in (P, Q): cons.append(grad_basis(*pt)[0] @ C[t] == 0)
            elif abs(P[1] - H) < 1e-12 and abs(Q[1] - H) < 1e-12:          # band glue
                for pt in (P, Q, M): cons.append(basis(*pt) @ C[t] == pt[0] * (pt[0] - 1))
                for pt in (P, Q): cons.append(grad_basis(*pt) @ C[t] == np.array([2 * pt[0] - 1, 0.0]))
            else:                                                            # walls: v >= 0 (Bernstein)
                vP, vQ, vM = basis(*P) @ C[t], basis(*Q) @ C[t], basis(*M) @ C[t]
                cons += [vP >= 0, vQ >= 0, 2 * vM - (vP + vQ) / 2 >= 0]
    # Hessian cones
    for t, tri in enumerate(tris):
        cen = np.mean(tri, 0)
        kind, data = cone_of(cen[0], cen[1], H)
        h11, h12, h22 = 2 * C[t, 3], C[t, 4], 2 * C[t, 5]
        if kind == "floor":
            cons.append(h11 + h22 <= 2 - data)
        else:
            z1, z2, r, slack = data
            n11 = z1 / 2 + 1 + r / 2; n22 = -z1 / 2 + 1 + r / 2; n12 = z2 / 2
            Mx = cp.bmat([[n11 - slack - h11, n12 - h12], [n12 - h12, n22 - slack - h22]])
            S = cp.Variable((2, 2), symmetric=True)
            cons += [S == (Mx + Mx.T) / 2, S >> 0]
    # objective: integral of v (minimise -> as close to the solution as possible) evaluated at triangle centroids*area
    obj = 0
    for t, tri in enumerate(tris):
        cen = np.mean(tri, 0); P = np.array(tri)
        area = 0.5 * abs((P[1, 0] - P[0, 0]) * (P[2, 1] - P[0, 1]) - (P[2, 0] - P[0, 0]) * (P[1, 1] - P[0, 1]))
        obj = obj + area * (basis(*cen) @ C[t])
    prob = cp.Problem(cp.Minimize(obj), cons)
    try:
        prob.solve(solver="CLARABEL", verbose=verbose)
    except Exception:
        try: prob.solve(solver="SCS", verbose=verbose, max_iters=20000)
        except Exception: return "solver_error", None, tris
    return prob.status, (C.value if C.value is not None else None), tris
