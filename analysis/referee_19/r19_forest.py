"""Referee 19: my own implementation of Annals sec. 5's (v, a) recursion, independent of lines/.

Circles are (c, w) with w = c * centre (Gaussian integer; for a line, the outward unit normal), as in Annals sec. 5.
A quadruple record is (C0, (C1, C2, C3), v, a) with v = (v21, v32, v13), a = (a21, a32, a13), i.e.
v21 = v(C2, C1), v32 = v(C3, C2), v13 = v(C1, C3).

Base (semi-proper) quadruple at z = 0: ((1, 1), (1, 1 + 2i), (0, 1), (0, -1)) with v32 = 0, v21 = 1, v13 = -1
(as printed) and the CORRECTED a-data a21 = 1 + z + i, a13 = -z - i, a32 = -1 (REPORT sec. 2; re-derived here from
Lemma 5.1(d) in check_base()).
Successor (Annals e.latticeinductdefin): (C0; C1, C2, C3) -> (2(C0 + C2 + C3) - C1; C0, C2, C3) with
  v(C2, C0) = v21 - i v32, v(C0, C3) = v13 + i v32, a(C2, C0) = a21 + i a32, a(C0, C3) = a13 - i a32.
Children of a quadruple: the successors of its three parent rotations.
"""
I = 1j

def gi(z):
    """exact Gaussian integer as a pair (re, im); inputs are Python complex with integer parts"""
    return (int(round(z.real)), int(round(z.imag)))

def rot(q):
    """parent rotation (C1, C2, C3) -> (C2, C3, C1)"""
    C0, (C1, C2, C3), (v21, v32, v13), (a21, a32, a13) = q
    return (C0, (C2, C3, C1), (v32, v13, v21), (a32, a13, a21))

def succ(q):
    C0, (C1, C2, C3), (v21, v32, v13), (a21, a32, a13) = q
    N = (2 * (C0[0] + C2[0] + C3[0]) - C1[0], 2 * (C0[1] + C2[1] + C3[1]) - C1[1])
    return (N, (C0, C2, C3), (v21 - I * v32, v32, v13 + I * v32), (a21 + I * a32, a32, a13 - I * a32))

def vi0(q):
    """(v10, v20, v30), (a10, a20, a30) of quadruple q by Lemma 5.1(b) and its rotations"""
    _, _, (v21, v32, v13), (a21, a32, a13) = q
    return ((v13 - I * v21, v21 - I * v32, v32 - I * v13), (a13 + I * a21, a21 + I * a32, a32 + I * a13))

def base(z=0):
    return ((1, 1 + 2 * z), ((1, 1 + 2 * z + 2 * I), (0, 1), (0, -1)), (1, 0, -1), (1 + z + I, -1, -z - I))

def check_base(z=0):
    """Lemma 5.1(d) on the three parent pairs of the base: 2 v a = w_i + w_j (v != 0) and v^2 = c_j w_i - c_i w_j"""
    C0, (C1, C2, C3), (v21, v32, v13), (a21, a32, a13) = base(z)
    ok = True
    for (Ci, Cj, v, a) in ((C2, C1, v21, a21), (C1, C3, v13, a13), (C3, C2, v32, a32)):
        ok &= abs(v * v - (Cj[0] * Ci[1] - Ci[0] * Cj[1])) < 1e-9
        if v != 0: ok &= abs(2 * v * a - (Ci[1] + Cj[1])) < 1e-9
    return ok

def forest(cmax, z=0):
    """all proper quadruples (keyed by child circle, in the rotation the recursion produced) with c0 <= cmax"""
    out = {}
    stack = [base(z)]
    while stack:
        q = stack.pop()
        for r in range(3):
            qq = q
            for _ in range(r): qq = rot(qq)
            ch = succ(qq)
            C0 = ch[0]
            if C0[0] <= max(P[0] for P in ch[1]): continue   # not proper (the other big circle)
            if C0[0] > cmax: continue
            key = (C0[0], gi(C0[1]))
            if key in out: continue
            out[key] = ch
            stack.append(ch)
    return out

def rotate_to(q, order):
    """rotate q's parents so that its parent tuple equals `order` (list of circles keyed by (c, gi(w)))"""
    for _ in range(3):
        if tuple((P[0], gi(P[1])) for P in q[1]) == tuple(order): return q
        q = rot(q)
    return None
