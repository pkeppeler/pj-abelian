"""R21 (L23 11.24 INDEP): why INDEP needs the identity on an OPEN ratio cell, not only on a ray cell.
Canonical Ford frame (11.14): v21 = -i q1 - q2, v32 = q2. INDEP: det of the coefficient matrix in (q1, q2) is +-i, so
c1 v21 + c2 v32 == d1 v21 + d2 v32 on a 2-dimensional set forces (c1, c2) = (d1, d2). On a RAY q1 = r q2 (a breakpoint
cell such as r = 2) it does not: v21 = -(i r + 1) v32 there, so two different combinations agree on the whole ray.
11.24 is safe only because each combination's outcome is the same on every cell (annals_ef4_sym 'union over cells'
has one entry; annals_ef4_c4z 'cells agree: True'), so every identity used also holds on an open cell.
Usage: python3 r21_indep_ray.py"""
import sympy as sp
q1, q2 = sp.symbols("q1 q2", positive=True); I = sp.I
v21 = -I * q1 - q2; v32 = q2
M = sp.Matrix([[sp.diff(v21, q1), sp.diff(v21, q2)], [sp.diff(v32, q1), sp.diff(v32, q2)]])
print("det =", sp.simplify(M.det()))
for r in (sp.Rational(3, 2), 2, 3, 4, 5):
    lhs = v21.subs(q1, r * q2); rhs = (-(I * r + 1) * v32).subs(q1, r * q2)
    print("ray r = %s: v21 == -(i r + 1) v32 on the ray: %s; as formal combinations equal: %s" %
          (r, sp.simplify(lhs - rhs) == 0, sp.simplify(v21 - (-(I * r + 1) * v32)) == 0))
