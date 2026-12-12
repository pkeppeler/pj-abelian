"""Referee 3b, check (d): soundness of the certification engines lines/L11/bern2.py (Cert2.nonneg, Cert2.positive)
and lines/L11/certify.py (Cert.nonneg), by black-box tests on known polynomials, random polynomials against dense
grids, and white-box checks of the pieces (monomial->Bernstein matrix, reduction mod the cubic, tau enclosure).
Imports the engines read-only from lines/L11. Log: certifier_tests.log.
"""
import os, sys, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "lines", "L11"))
import sympy as sp
import flint
from flint import fmpq, arb
import mpmath as mp
import bern2
from bern2 import Cert2, CTX, t_, s_, w_, mono_to_bern, reduce as red2
import certify
from certify import Cert, s as S1, t as T1, TAU

mp.mp.dps = 40
tau = mp.findroot(lambda x: 2 * x**3 - x**2 - 3 * x - 2, mp.mpf("1.7148"))
LOG = open(os.path.join(HERE, "certifier_tests.log"), "w")
BAD = []
def log(*a):
    x = " ".join(str(v) for v in a); print(x); LOG.write(x + "\n"); LOG.flush()
def expect(got, want, msg):
    ok = (got == want)
    log(("  ok   " if ok else "  FAIL ") + f"{msg}: got {got}, expected {want}")
    if not ok: BAD.append(msg)

log("== white box")
# tau enclosure
expect(bool(TAU.contains(arb(str(mp.nstr(tau, 35))))) or bool(abs(TAU - arb(str(mp.nstr(tau, 35)))) < arb(10)**-30), True,
       "TAU encloses the real root (mpmath findroot, 35 digits)")
log("  TAU radius", TAU.rad())
expect(sp.Poly(2 * T1**3 - T1**2 - 3 * T1 - 2, T1).is_irreducible, True, "cubic irreducible over Q (so 1, tau, tau^2 independent)")
# monomial -> Bernstein: compare with sympy evaluation through the Bernstein basis
okM = True
for n in range(0, 7):
    for (a, b) in ((F(0), F(1)), (F(1, 3), F(5, 7)), (F(-1, 2), F(1, 4))):
        M = mono_to_bern(n, a, b) if n > 0 else None
        c = [F(random.randint(-9, 9), random.randint(1, 5)) for _ in range(n + 1)]
        if n == 0: continue
        bc = [sum(M[i, k] * fmpq(c[k].numerator, c[k].denominator) for k in range(n + 1)) for i in range(n + 1)]
        u = sp.symbols("u")
        poly = sum(sp.Rational(c[k].numerator, c[k].denominator) * (sp.Rational(a.numerator, a.denominator) + (sp.Rational(b.numerator, b.denominator) - sp.Rational(a.numerator, a.denominator)) * u)**k for k in range(n + 1))
        bern = sum(sp.Rational(int(bc[i].p), int(bc[i].q)) * sp.binomial(n, i) * u**i * (1 - u)**(n - i) for i in range(n + 1))
        okM &= sp.expand(poly - bern) == 0
expect(okM, True, "mono_to_bern: Bernstein expansion reproduces the polynomial exactly (n <= 6, three intervals)")
# reduction mod cubic: remainder has t-degree <= 2 and differs by a multiple of the cubic
p = (t_**5 * s_ + 3 * t_**4 * w_**2 - t_**3 + 7)
rp = red2(p)
okR = max(m[0] for m in rp.monoms()) <= 2
q = p - rp
okR &= (q % (2 * t_**3 - t_**2 - 3 * t_ - 2)).is_zero()
expect(okR, True, "bern2.reduce: remainder of t-degree <= 2, p - rem divisible by the cubic")
# certify.reduce_t over a polynomial ring with s: full reduction?
e = sp.expand((T1**4 + S1 * T1**3) * (S1 + 2))
rt = certify.reduce_t(e)
expect(sp.Poly(rt, T1).degree() <= 2 and sp.rem(sp.expand(e - rt), 2 * T1**3 - T1**2 - 3 * T1 - 2, T1) == 0, True,
       "certify.reduce_t: degree <= 2 in t, same class mod the cubic (with s in the coefficients)")

log("== Cert2 black box (2D, (t, s, w))")
def P(expr_str):
    return eval(expr_str, {"t": t_, "s": s_, "w": w_, "fmpq": fmpq})
C = Cert2(maxdepth=10)
OPEN_S = frozenset({("s", 0), ("s", 1)})
cases = [
    ("1 + 0*s", "pos", True, frozenset()),
    ("s", "pos", False, frozenset()),                       # zero on s = 0 (closed)
    ("s", "pos", True, frozenset({("s", 0)})),              # s = 0 excluded
    ("s*w", "pos", False, frozenset({("s", 0)})),           # zero on w = 0 (closed)
    ("s*w", "pos", True, frozenset({("s", 0), ("w", 0)})),
    ("s + w", "pos", True, frozenset({("s", 0)})),          # corner (0,0) on an open edge
    ("s + w", "pos", False, frozenset()),                   # corner (0,0) required
    ("(s - fmpq(1,2))**2", "pos", False, OPEN_S),           # interior zero on a subdivision line
    ("(s - fmpq(1,3))**2 + (w - fmpq(1,2))**2", "pos", False, OPEN_S),
    ("(s - fmpq(1,3))**2 + (w - fmpq(1,2))**2 - fmpq(1,10**6)", "nonneg", False, None),
    # true but NOT certifiable: Cert2 never splits w, and the w-Bernstein row of (w-1/2)^2 has a -1/4 (conservative)
    ("(s - fmpq(1,3))**2 + (w - fmpq(1,2))**2 + fmpq(1,10**4)", "pos", False, frozenset()),
    ("(2*t**3 - t**2 - 3*t - 2)*(1 + s)", "pos", False, frozenset()),   # exactly 0 in Q(tau)
    ("(2*t**3 - t**2 - 3*t - 2)*(1 + s)", "nonneg", True, None),
    ("t**2 - t - 1", "pos", True, frozenset()),             # 0.2258 > 0, needs tau
    ("t - fmpq(17148059167, 10**10)", "pos", True, frozenset()),    # tau - 1.7148059167 = +3.4e-11
    ("t - fmpq(17148059168, 10**10)", "pos", False, frozenset()),   # -6.6e-11
    ("t - fmpq(17148059168, 10**10)", "nonneg", False, None),
    ("(t - fmpq(17148059167, 10**10))*s*(1 - s) + s**2*w", "pos", True, OPEN_S),
    ("s**2*(w - fmpq(1,1000)) + s**3", "pos", False, OPEN_S),       # negative for small s near w = 0
    ("s**2*(1 + w)", "pos", True, OPEN_S),                  # exact s^2 factor, open s = 0 edge (the S3 pattern)
    ("s**2*(1 + w) - fmpq(1, 10**9)*s", "pos", False, OPEN_S),       # tiny negative linear term near s = 0
]
for ex, kind, want, oe in cases:
    p = P(ex)
    got = C.positive(p, open_edges=oe) if kind == "pos" else C.nonneg(p)
    expect(got, want, f"Cert2.{'positive' if kind == 'pos' else 'nonneg'}({ex}, open={sorted(oe) if oe else '-'})")

log("== Cert2 random polynomials vs dense grid (no false positives allowed)")
random.seed(3)
fp = 0; tested = 0; accepted = 0
for trial in range(300):
    ds, dw = random.randint(1, 4), random.randint(0, 3)
    p = 0 * t_
    for i in range(ds + 1):
        for j in range(dw + 1):
            for k in range(3):
                if random.random() < 0.5:
                    p += fmpq(random.randint(-6, 6), random.randint(1, 4)) * t_**k * s_**i * w_**j
    shift = fmpq(random.randint(-30, 30), 10)
    p += shift
    # numeric min on a fine grid
    def ev(sv, wv):
        return sum(float(c) * float(tau)**int(m[0]) * sv**int(m[1]) * wv**int(m[2]) for m, c in zip(p.monoms(), p.coeffs()))
    grid = [ev(i / 60, j / 30) for i in range(61) for j in range(31)]
    mn = min(grid)
    got = Cert2(maxdepth=8).positive(p, open_edges=frozenset())
    tested += 1
    if got: accepted += 1
    if got and mn <= 0: fp += 1; log("  FALSE POSITIVE", p, mn)
    got2 = Cert2(maxdepth=8).nonneg(p)
    if got2 and mn < -1e-12: fp += 1; log("  FALSE NONNEG", p, mn)
expect(fp, 0, f"random polynomials: {tested} tested, {accepted} accepted as positive, false positives")

log("== certify.Cert black box (1D, (s, t))")
C1 = Cert(maxdepth=14)
c1cases = [
    ("1 + s", True), ("s*(1 - s)", True), ("-s", False), ("(s - sp.Rational(1,3))**2 - sp.Rational(1,10**6)", False),
    ("t - sp.Rational(17148059168, 10**10)", False), ("t - sp.Rational(17148059167, 10**10)", True),
    ("(t**2 - t - 1)/(s - sp.Rational(1,2))", False),       # pole inside
    ("1/(1 + s)", True),
]
for ex, want in c1cases:
    got, txt = C1.nonneg(eval(ex, {"s": S1, "t": T1, "sp": sp}))
    expect(got, want, f"Cert.nonneg({ex}) [{txt}]")
log("  KNOWN DEFECT (Cert.nonneg's strictness claim): interior_zero is reset by the denominator call")
for ex in ("(s - sp.Rational(1,2))**2", "(s - sp.Rational(1,4))**2*t", "(s - sp.Rational(3,8))**2/(1 + s)"):
    got, txt = C1.nonneg(eval(ex, {"s": S1, "t": T1, "sp": sp}))
    log(f"  Cert.nonneg({ex}) -> {got}, '{txt}'   (the function vanishes at an interior dyadic point; '> 0' is wrong)")
    if txt == "> 0": BAD.append("certify.Cert.nonneg reports '> 0' for a numerator with an interior dyadic zero")
log(f"RESULT: {len(BAD)} unexpected" + ("" if not BAD else ": " + "; ".join(BAD)))
