"""R31 (referee R30) sec. 11: exact checks of L33 1912ce9's hand witnesses for cover_limit_G3 (similar-triangle
tree), corner_inside (unit square) and fill_corner_am / corner_inside_cone (hexagon H(r)), and of the convexity
of H(r) for several r. Run: python3 -I witness_check_sec11.py"""
import importlib.util, os, sys, random
from fractions import Fraction as Fr
_here = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("toy_configs", os.path.join(_here, "toy_configs.py"))
T = importlib.util.module_from_spec(s); s.loader.exec_module(T)
P, inside, check_graph, meets_inside, report, segs, EU = T.P, T.inside, T.check_graph, T.meets_inside, T.report, T.segs, T.EU
src_vt = open(os.path.join(_here, "vacuity_toys.py")).read().split("ok_all = True")[0]
ns = {"__file__": os.path.join(_here, "vacuity_toys.py")}; exec(src_vt, ns)
same_set, image = ns["same_set"], ns["image"]
okall = True

# ---- 1. similar-triangle tree for cover_limit_G3, with L8/L33's sX, sY at a rational t > 1
t = Fr(12, 7)
K = t*t + t + 1
sX = lambda r: t*t*(r + t + 1) / ((r + t) * K)
sY = lambda r: (r*t + t + 1) / ((r*t + 1) * K)
def node_graph(Sa, Sb, z, s):
    Sm = (Sa[0] + s*(Sb[0]-Sa[0]), Sa[1] + s*(Sb[1]-Sa[1]))
    zam = (Sa[0] + s*(z[0]-Sa[0]), Sa[1] + s*(z[1]-Sa[1]))
    zmb = (Sb[0] + (1-s)*(z[0]-Sb[0]), Sb[1] + (1-s)*(z[1]-Sb[1]))
    v = [z, zam, zmb, Sa, Sm, Sb]
    src = [0, 1, 3, 4, 2, 0, 4, 4, 1]; tgt = [1, 3, 4, 5, 5, 2, 1, 2, 2]
    return v, src, tgt, [[v[src[i]], v[tgt[i]]] for i in range(9)]
print("1. cover_limit_G3: similar-triangle tree (t = 12/7, root r0 = 1, x0 = 1, y0 = 1/2)")
root = (P(0, 0), P(1, 0), P(Fr(1, 2), -1))
x0, y0, r0 = Fr(1), Fr(1, 2), Fr(1)
diam2_root = max((p[0]-q[0])**2 + (p[1]-q[1])**2 for p in root for q in root)   # = 5/4
C2 = diam2_root / x0**2                                                       # C = diam(root)/x0
random.seed(3); ok = True; nchk = 0
for trial in range(60):
    d = random.randint(0, 9)
    path = [random.random() < 0.5 for _ in range(d)]            # read from the root; False = [a, m]
    Sa, Sb, z = root; r, dX, dY = r0, x0, y0
    for bit in path:
        sv = sX(r)
        _, _, _, E = node_graph(Sa, Sb, z, sv)
        if not bit: Sa, Sb, z = E[2][0], E[2][1], E[1][0]          # child (S(a), S(m), z_am)
        else:       Sa, Sb, z = E[3][0], E[3][1], E[4][0]          # child (S(m), S(b), z_mb)
        r, dX, dY = ((r/(1+r), (1-sX(r))*dX, (1-sY(r))*dY) if bit else (1+r, sX(r)*dX, sY(r)*dY))
    v, src, tgt, E = node_graph(Sa, Sb, z, sX(r))
    good = check_graph("node", v, src, tgt, E)
    J, F, D = EU(E, [0, 1, 2, 3, 4, 5]), EU(E, [8, 5, 0]), EU(E, [7, 6, 0, 5])
    good &= meets_inside([E[6]], J) and meets_inside([E[7]], J) and not meets_inside([E[6], E[7]], F)
    cF = ((v[0][0]+v[1][0]+v[2][0])/3, (v[0][1]+v[1][1]+v[2][1])/3)
    good &= inside(cF, F) and inside(cF, D)
    good &= same_set([[Sa, z], [z, Sb], [Sb, Sa]], J)            # J_sigma is the node triangle
    good &= Sb[0] - Sa[0] == dX and Sa[1] == 0 and Sb[1] == 0   # base on the root seam, length dX_sigma
    good &= all((p[0]-Sa[0])**2 + (p[1]-Sa[1])**2 <= C2 * (dX + dY)**2 for p in (Sa, Sb, z))   # hG3
    ok &= good; nchk += 1
ok &= report(f"{nchk} random nodes (depth <= 9): NodeHyps, J = node triangle, base = dX_sigma on the seam, hG3 with C = diam(root)/x0", ok)
# hL/hR at a sample node: children triangles are the parent's J_am, J_mb
v, src, tgt, E = node_graph(*root, sX(r0))
ok2 = same_set([[E[2][0], E[1][0]], [E[1][0], E[2][1]], [E[2][1], E[2][0]]], EU(E, [6, 2, 1])) and \
      same_set([[E[3][0], E[4][0]], [E[4][0], E[3][1]], [E[3][1], E[3][0]]], EU(E, [7, 3, 4]))
okall &= ok & report("hL, hR at the root: child triangles = J_am, J_mb", ok2)

# ---- 2. corner_inside on the unit square
print("2. corner_inside witness: unit square, a = 0, b = 1+i, c0 = 0->1->1+i (v0 = 1), c1 = 0->i->1+i (v1 = i)")
cross = lambda u, w: u[0]*w[1] - u[1]*w[0]
c0 = [P(0, 0), P(1, 0), P(1, 1)]; c1 = [P(0, 0), P(0, 1), P(1, 1)]
ok = report("cross(v0, v1) = 1 > 0", cross(P(1, 0), P(0, 1)) == 1)
ok &= report("closed square in {cross(1, w) >= 0} = {Im w >= 0}", all(p[1] >= 0 for p in c0 + c1))
d = P(1, 1)
ok &= report("d = 1+i: cross(v0, d) > 0, cross(d, v1) > 0, and t d is inside for t = 1/100",
             cross(P(1, 0), d) > 0 and cross(d, P(0, 1)) > 0 and inside(P(Fr(1, 100), Fr(1, 100)), [c0, c1]))
okall &= ok

# ---- 3. hexagon H(r)
print("3. fill_corner_am / corner_inside_cone witness: hexagon H(r), corner z_am")
def hexP(r): return [P(0, 0), P(-1, -r), P(-2, -(2*r+1)), P(r-1, -2*(r+1)), P(2*r, -(r+2)), P(r, -1)]
ok = True
for r in (Fr(0), Fr(1, 2), Fr(1), Fr(2), Fr(5)):
    H = hexP(r)
    cr = [cross((H[(i+1) % 6][0]-H[i][0], H[(i+1) % 6][1]-H[i][1]), (H[(i+2) % 6][0]-H[(i+1) % 6][0], H[(i+2) % 6][1]-H[(i+1) % 6][1])) for i in range(6)]
    if r > 0:
        ok &= report(f"H({r}) strictly convex (all six turns positive)", all(c > 0 for c in cr))
    else:   # r = 0 is outside the use (r = k_b/k_a > 0); the Lean lemmas allow it
        ok &= report(f"H(0) convex, not strictly (turns {sorted(set(1 if c > 0 else -1 if c < 0 else 0 for c in cr))}: one straight angle)", all(c >= 0 for c in cr))
H = hexP(Fr(1))
c0 = [H[2], H[3], H[4], H[5], H[0]]; c1 = [H[2], H[1], H[0]]
ok &= report("r = 1: c0 (z_am -> c_m -> z_mb -> c_b -> 0) and c1 (z_am -> c_a -> 0) simple, meeting only at z_am and 0",
             T.simple(c0) and T.simple(c1) and all((x is None) or (x[0] == 'pt' and x[1] in (H[2], H[0]))
             for s1 in segs(c0) for s2 in segs(c1) for x in [T.seg_inter(*s1, *s2)]))
ok &= report("v0 = c_m - z_am = (2,-1), v1 = c_a - z_am = (1,2) (k0 = k1 = 1)",
             (H[3][0]-H[2][0], H[3][1]-H[2][1]) == (2, -1) and (H[1][0]-H[2][0], H[1][1]-H[2][1]) == (1, 2))
dd = (Fr(3), Fr(1))   # p = q = 1
ok &= report("direction (c_m - z) + (c_a - z) = (3, 1) points inside near z_am", inside((H[2][0] + dd[0]/100, H[2][1] + dd[1]/100), [c0, c1]))
okall &= ok
print("ALL SEC 11 WITNESSES CHECK" if okall else "SOME CHECK FAILED")
sys.exit(0 if okall else 1)
