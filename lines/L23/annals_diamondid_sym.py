"""L23 M6c: the diamond sec.-4 odometer g_k restricted to T_k is a Def. 9.3 tile odometer: centroid and slope
conditions, symbolically in k, from Prop. 5.5's vectors (p.diamondlattice: v10 = k+1+ki, v20 = -k-1+ki, v30 = -2ki;
a10 = k+i, a20 = -ki, a30 = -k+(k-1)i) and Lemma 5.1 (a), (b). Quadruple (C_k; C1 = (1,1+2i), C2 = (1,1), C3 = C_{k-1}).
Pieces in Annals' frame (T_k centred at (0,k)), with [proved] slopes:
  slope(g_k on T_k) = (k/2)(1 - i): the |x1|(|x1|-1)/2 term contributes 0 by the x1 -> -x1 symmetry of T_k; on a
  square with lower-left (a,b) the -floor((x1-x2)^2/4) term has gradient (-t/2, t/2), t = a - b, since
  floor((t+1)^2/4) - floor((t-1)^2/4) = t exactly; and the average of a - b over the squares of T_k is -k.
  C_{k-1} pieces: T_{k-1} (centre (0,k-1), g_k = g_{k-1}, slope ((k-1)/2)(1-i)) and T_{k-1} + (0,2) (centre (0,k+1),
  g_k = g_{k-1}(. - (0,2)) + (x1 - x2 + 1), slope ((k+1)/2)(1-i)).
  Unit squares (lower-left (a,b)) with slope (f'(a) - t/2, t/2), f'(a) = a (a >= 0), a + 1 (a < 0):
  (k-1,k), (-k,k-1), (k-1,k-1), (-k,k).
Usage: python3 annals_diamondid_sym.py  (needs sympy)"""
import sympy as sp
k = sp.symbols('k'); I = sp.I
v10, v20, v30 = k + 1 + k * I, -k - 1 + k * I, -2 * k * I
a10, a20, a30 = k + I, -k * I, -k + (k - 1) * I
assert sp.expand(v10 + v20 + v30) == 0 and sp.expand(a10 + a20 + a30) == 0
v21, v32, v13, a21, a32, a13 = sp.symbols('v21 v32 v13 a21 a32 a13')
sv = sp.solve([sp.Eq(v10, v13 - I * v21), sp.Eq(v20, v21 - I * v32), sp.Eq(v21 + v32 + v13, 0)], [v21, v32, v13], dict=True)[0]
sa = sp.solve([sp.Eq(a10, a13 + I * a21), sp.Eq(a20, a21 + I * a32), sp.Eq(a21 + a32 + a13, 0)], [a21, a32, a13], dict=True)[0]
assert sp.expand(sv[v32] - I * sv[v13] - v30) == 0 and sp.expand(sa[a32] + I * sa[a13] - a30) == 0
req = {}
for i, (V, A) in {1: (sv[v32], sa[a32]), 2: (sv[v13], sa[a13]), 3: (sv[v21], sa[a21])}.items():
    for sg in (1, -1):
        req[(i, sg)] = (sp.expand(sg * (V - I * V) / 2), sp.expand(sg * (A + I * A) / 2))
cent0 = k * I; sig0 = (k / 2) * (1 - I)
def unit(a, b):
    t = a - b; fp = a if a.subs(k, 10) >= 0 else a + 1   # branch f'(a) = a or a+1 chosen at k = 10: valid for every k >= 1, since the arguments are k-1 >= 0 or -k < 0 (R18 NIT)
    return ((a + sp.Rational(1, 2)) + (b + sp.Rational(1, 2)) * I, (fp - t / 2) + (t / 2) * I)
pieces = {"C_{k-1} on T_{k-1}": ((k - 1) * I, ((k - 1) / 2) * (1 - I), 3),
          "C_{k-1} on T_{k-1}+(0,2)": ((k + 1) * I, ((k + 1) / 2) * (1 - I), 3),
          "unit (k-1,k)": unit(k - 1, k) + (1,), "unit (-k,k-1)": unit(-k, k - 1) + (1,),
          "unit (k-1,k-1)": unit(k - 1, k - 1) + (2,), "unit (-k,k)": unit(-k, k) + (2,)}
ok = True; labels = []   # M50 (R18 referee_19 sec. 3.3, D7): the piece -> label map must be a bijection
for nm, (ce, sl, i) in pieces.items():
    d = (sp.expand(ce - cent0), sp.expand(sl - sig0))
    hit = [sg for sg in (1, -1) if sp.expand(d[0] - req[(i, sg)][0]) == 0 and sp.expand(d[1] - req[(i, sg)][1]) == 0]
    print(nm, "-> T_%d^%s" % (i, "+" if hit and hit[0] > 0 else "-") if hit else "NO MATCH (C_%d)" % i, d)
    ok &= bool(hit)
    if hit: labels.append((i, hit[0]))
bij = sorted(labels) == [(1, -1), (1, 1), (2, -1), (2, 1), (3, -1), (3, 1)]
ok &= bij
print("bijection of the six pieces onto {T_1^+-, T_2^+-, T_3^+-}:", bij)
# numeric check of the slope formula
def g(x): return abs(x[0]) * (abs(x[0]) - 1) // 2 - ((x[0] - x[1]) ** 2) // 4
from fractions import Fraction as Fr
for kk in range(1, 40):
    sq = [(a, b) for a in range(-kk - 1, kk + 1) for b in range(-1, 2 * kk + 1) if abs(2 * a + 1) + abs(2 * b + 1 - 2 * kk) <= 2 * kk]
    sx = sum(g((a + 1, b)) - g((a, b)) + g((a + 1, b + 1)) - g((a, b + 1)) for a, b in sq)
    sy = sum(g((a, b + 1)) - g((a, b)) + g((a + 1, b + 1)) - g((a + 1, b)) for a, b in sq)
    assert (Fr(sx, 2 * len(sq)), Fr(sy, 2 * len(sq))) == (Fr(kk, 2), Fr(-kk, 2)), kk
print("slope(g_k on T_k) = (k/2)(1-i): numeric check k < 40 PASS")
print("RESULT", "PASS: the six diamond pieces satisfy Def. 9.3's centroid and slope conditions identically in k" if ok else "FAIL")
