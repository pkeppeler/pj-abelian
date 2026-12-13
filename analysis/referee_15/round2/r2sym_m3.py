"""L23 M48: (R2) input (a), symbolically. For a generic quadruple Q (v21, v32 generic Gaussian; v13 = -v21 - v32), every
parent-tile placement used by T4/T5 instances (centroid offset i^s (v_i0 + v_0i)/2 or i^s (v_i0 - v_0i)/2 from cent(T_Q),
s = 0..3, i = 1, 2, 3) equals a Def. 7.1 piece position +- w_i (w_i = (v_kj - i v_kj)/2) plus an INTEGER combination
A v_01 + B v_02 with A, B constant: an exact identity of linear forms (POLY degree 1), so the parent tile is the piece
T_i^sigma translated by an L_Q vector, i.e. an L-cell (for i = 1, sigma = +, the FULL piece T1+; its tilde cell is
T1+ \\ Q4^-, see REPORT 11.18). Prints the (piece, A, B) per case; exit 1 if any case has no identity.
Usage: python3 annals_r2_sym.py"""
import sys
import sympy as sp
a1, a2, b1, b2 = sp.symbols('a1 a2 b1 b2', real=True); I = sp.I
v21 = a1 + I * a2; v32 = b1 + I * b2; v13 = -v21 - v32
vi0 = {1: v13 - I * v21, 2: v21 - I * v32, 3: v32 - I * v13}; v0 = {k: I * v for k, v in vi0.items()}
w = {1: (v32 - I * v32) / 2, 2: (v13 - I * v13) / 2, 3: (v21 - I * v21) / 2}
A, B = sp.symbols('A B')
ok = True
for i in (1, 2, 3):
    for sgn, nm in ((1, "(v_i0 + v_0i)/2"), (-1, "(v_i0 - v_0i)/2")):
        for s in range(4):
            off = (-I) ** s * (vi0[i] + sgn * v0[i]) / 2 + (vi0[1] if i == 2 and s == 1 else 0)
            out = []
            for sig in (1, -1):
                d = sp.expand(off - sig * w[i] - A * v0[1] - B * v0[2])
                eqs = sp.Poly(d, a1, a2, b1, b2).coeffs()
                eqs = [sp.re(e) for e in eqs] + [sp.im(e) for e in eqs]
                sol = sp.solve(eqs, [A, B], dict=True)
                if sol and all(x.is_integer for x in sol[0].values()):
                    out.append("T%d%s + (%s) v01 + (%s) v02" % (i, "+" if sig > 0 else "-", sol[0][A], sol[0][B]))
            ok &= bool(out)
            print("i=%d  i^%d %s  ->  %s" % (i, s, nm, out if out else "NO IDENTITY"))
print("# RESULT", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
