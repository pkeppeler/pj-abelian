"""Referee R30, sec. 16 (L33 7e9a7c1): wall consumers. Exact rational arithmetic (the wall tree is tau-free).
Expected last line: ALL SEC16 CHECKS PASS.

A. Contraction: Lean's wStep / WSt.wm (WallG3.lean:147-151); child Dw = sW Dw or (1 - sW) Dw, sW = (2+r)/(3(1+r)).
   sW in [1/3, 2/3] for all r >= 0 (so (2/3)^d is valid), and 2/3 is the best uniform constant (sW -> 2/3 as r -> 0).
B. Wall chains (A.6 wall extension, wall_concat_arc_chain): chains toward the right end (nodes = true^n, q = wB) and
   the left end (nodes = false^n, q = wA) of the unit wall node (1, 1, 0, 1); arcs = segments between consecutive
   contacts wz. Checks: the child contact is vertex 4 (resp. 2) of wz + wsc H(r) (so the segment is in whex, convex),
   hq (constant endpoint), hcons, hfar (depth 40), q on no segment, and the hp bound |wz_n - q| <= (99/70)(2/3)^n.
   A finite-depth check of the real (tau-free) wall tree with polyline arcs: evidence for satisfiability, not a proof
   for all n.
"""
from fractions import Fraction as F
import sys
ok_all = True
def check(name, cond):
    global ok_all
    print(("PASS " if cond else "FAIL ") + name); ok_all &= bool(cond)

# ---------- A ----------
# sW >= 1/3  <=>  3(2+r) >= 3(1+r)  <=> 3 >= 0;  sW <= 2/3  <=>  3(2+r) <= 6(1+r)  <=>  0 <= 3r. Linear in r: coefficients.
check("A1 sW(r) >= 1/3 for r >= 0 (3(2+r) - 3(1+r) = 3)", (6 - 3, 3 - 3) == (3, 0))
check("A2 sW(r) <= 2/3 for r >= 0 (6(1+r) - 3(2+r) = 3r)", (6 - 6, 6 - 3) == (0, 3))
sW = lambda r: (2 + r) / (3 * (1 + r))
check("A3 2/3 is sharp: sW(1/1000) > 0.666", sW(F(1, 1000)) > F(666, 1000))
def wm(s): ka, kb, wa, wb = s; r = kb / ka; return wa + sW(r) * (wb - wa)
def wstep(s, b):
    ka, kb, wa, wb = s; m = wm(s)
    return (ka + kb, kb, m, wb) if b else (ka, ka + kb, wa, m)
root = (F(1), F(1), F(0), F(1))
lvl = [root]; okc = True
for d in range(1, 11):
    lvl = [wstep(s, b) for s in lvl for b in (False, True)]
    okc &= all(s[3] - s[2] <= F(2, 3) ** d * (root[3] - root[2]) for s in lvl)
check("A4 every depth-d node (d <= 10, 2^d nodes) has Dw <= (2/3)^d Dw0", okc)

# ---------- B ----------
H = lambda r: [(F(0), F(0)), (F(-1), -r), (F(-2), -(2 * r + 1)), (r - 1, -2 * (r + 1)), (2 * r, -(r + 2)), (r, F(-1))]
def wz(s): ka, kb, wa, wb = s; return ((kb * wa + ka * wb) / (ka + kb), wb - wa)
def wsc(s): ka, kb, wa, wb = s; return (wb - wa) / (3 * (1 + kb / ka))
def cross(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
def on_seg(p, a, b):
    return cross(a, b, p) == 0 and min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])
def seg_meet(a, b, c, d):
    d1, d2, d3, d4 = cross(c, d, a), cross(c, d, b), cross(a, b, c), cross(a, b, d)
    if d1 * d2 < 0 and d3 * d4 < 0: return True
    return on_seg(a, c, d) or on_seg(b, c, d) or on_seg(c, a, b) or on_seg(d, a, b)
N = 40
for side, b, vidx, qf in (("right", True, 4, lambda s: (s[3], F(0))), ("left", False, 2, lambda s: (s[2], F(0)))):
    nodes = [root]
    for _ in range(N + 1): nodes.append(wstep(nodes[-1], b))
    Z = [wz(s) for s in nodes]; q = qf(root)
    vert = all(Z[n + 1] == (Z[n][0] + wsc(nodes[n]) * H(nodes[n][1] / nodes[n][0])[vidx][0],
                            Z[n][1] + wsc(nodes[n]) * H(nodes[n][1] / nodes[n][0])[vidx][1]) for n in range(N))
    check(f"B1 {side}: child contact = vertex {vidx} of node's whex (children_wz), so segment n lies in whex(node n)", vert)
    check(f"B2 {side}: hq, constant wall endpoint q = {'wB' if b else 'wA'}", all(qf(s) == q for s in nodes))
    segs = [(Z[n], Z[n + 1]) for n in range(N)]
    check(f"B3 {side}: hcons (consecutive segments not collinear, distinct junctions)",
          all(cross(Z[n], Z[n + 1], Z[n + 2]) != 0 for n in range(N - 1)) and all(a != c for a, c in segs))
    check(f"B4 {side}: hfar (segments m, n >= m+2 disjoint, n < 40)",
          all(not seg_meet(*segs[m], *segs[n]) for m in range(N) for n in range(m + 2, N)))
    check(f"B5 {side}: q on no segment", all(not on_seg(q, *sg) for sg in segs))
    check(f"B6 {side}: |wz_n - q|^2 <= ((99/70)(2/3)^n Dw0)^2 (wall_chain_contacts bound)",
          all((Z[n][0] - q[0]) ** 2 + (Z[n][1] - q[1]) ** 2 <= (F(99, 70) * F(2, 3) ** n) ** 2 for n in range(N + 1)))
print("ALL SEC16 CHECKS PASS" if ok_all else "SOME SEC16 CHECK FAILED")
sys.exit(0 if ok_all else 1)
