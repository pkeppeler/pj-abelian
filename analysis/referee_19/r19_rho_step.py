"""Referee 19: the rho-transport of sec.-5 data commutes with Annals' forest step (symbolic).
rho: z -> 2 + 2i - z acts on curvature coordinates (c, w) by w -> c(2+2i) - w (lines: w -> -w). It is affine in (c, w)
jointly, so it commutes with the Soddy step C0' = 2(C0 + C2 + C3) - C1, and it preserves tangency and clockwise order:
the forest maps to itself slot for slot. The data transform found on real data (r19_ford96 N5r, r19_diamond97 N5) is
  T(v) = e v,  T(a) = e (a - (1+i) conj v),   e = eps * i, eps = +-1.
Checked here, for symbolic complex v21, v32, v13, a21, a32, a13 and both e = +-i:
  (1) T commutes with the successor rule  v21' = v21 - i v32, v13' = v13 + i v32, a21' = a21 + i a32, a13' = a13 - i a32;
  (2) T commutes with the parent rotation (a permutation: trivial) and with Lemma 5.1(b) v_i0, a_i0;
  (3) T preserves Lemma 5.1(d) for the rho-image circles: if v^2 = c' w - c w' and 2 v a = w + w' then
      T(v)^2 = c' rho(w) - c rho(w') and 2 T(v) T(a) = rho(w) + rho(w'), for c, c' > 0, and with a line (c = 0).
So, given the data at the c = 4 roots (checked on real data), the transported data hold on the whole rho-image forest
(induction on the forest), i.e. for ALL right-line Ford circles and the whole second Diamond chain.
"""
import sympy as sp
I = sp.I
V = sp.symbols('v21 v32 v13 a21 a32 a13')
ok = True
for e in (I, -I):
    T = lambda v, a: (e * v, e * (a - (1 + I) * sp.conjugate(v)))
    v21, v32, v13, a21, a32, a13 = [sp.Symbol(str(s), complex=True) for s in V]
    # (1) successor
    nv21, na21 = v21 - I * v32, a21 + I * a32
    nv13, na13 = v13 + I * v32, a13 - I * a32
    (tv21, ta21), (tv32, ta32), (tv13, ta13) = T(v21, a21), T(v32, a32), T(v13, a13)
    lhs = [T(nv21, na21), T(nv13, na13)]
    rhs = [(tv21 - I * tv32, ta21 + I * ta32), (tv13 + I * tv32, ta13 - I * ta32)]
    s1 = all(sp.simplify(sp.expand(x - y)) == 0 for L, R in zip(lhs, rhs) for x, y in zip(L, R))
    # (2) Lemma 5.1(b): v10 = v13 - i v21, a10 = a13 + i a21
    s2 = sp.simplify(sp.expand(T(v13 - I * v21, a13 + I * a21)[0] - (tv13 - I * tv21))) == 0 and \
         sp.simplify(sp.expand(T(v13 - I * v21, a13 + I * a21)[1] - (ta13 + I * ta21))) == 0
    # (3) Lemma 5.1(d): write a = (w + w')/(2v); v v-bar = c + c' (|v|^2 = c + c' from (d), Annals' proof of (e))
    c, cp = sp.symbols('c cp', nonnegative=True)
    x, y = sp.symbols('x y', real=True); v = x + I * y
    w = sp.Symbol('w', complex=True)
    wp = (c * w - v ** 2) / c if False else None
    # parametrise by v and w (circle with c > 0): w' = (c' w - v^2)/c ; require |v|^2 = c + c'
    cp_val = x ** 2 + y ** 2 - c
    wp = (cp_val * w - v ** 2) / c
    a = (w + wp) / (2 * v)
    rw = c * (2 + 2 * I) - w; rwp = cp_val * (2 + 2 * I) - wp
    tv, ta = T(v, a)
    s3 = sp.simplify(sp.expand(tv ** 2 - (cp_val * rw - c * rwp))) == 0
    s3 &= sp.simplify(sp.expand(2 * tv * ta - (rw + rwp))) == 0
    # with a line as the second circle: c' = 0, w' = unit normal n (|n| = 1), v^2 = -c n, |v|^2 = c
    n = -v ** 2 / (x ** 2 + y ** 2)
    a_l = (w + n) / (2 * v); tvl, tal = T(v, a_l)
    s4 = sp.simplify(sp.expand(tvl ** 2 - (0 * (c * (2 + 2 * I) - w) - (x ** 2 + y ** 2) * (-n)))) == 0
    s4 &= sp.simplify(sp.expand(2 * tvl * tal - ((x ** 2 + y ** 2) * (2 + 2 * I) - w - n))) == 0
    print("e = %s: successor %s, Lemma 5.1(b) %s, Lemma 5.1(d) circle-circle %s, circle-line %s" % (e, s1, s2, s3, s4))
    ok &= s1 and s2 and s3 and s4
print("RESULT", "PASS" if ok else "FAIL")
