"""L32: positive and mutant controls for noncircle.py's T2 test (PREREG_noncircle.md). F' := F_C - floor((v.x)^2 / 2)
is, by construction, 'circle pattern minus a one-variable function'; T2 must find tau = 0 (and only lattice-equivalent
taus), and the v -> w mutant must find none.
Usage: python3 noncircle_control.py DATA_DIR ANNALS_DIR"""
import sys
from fractions import Fraction as Fr
D_, A_ = sys.argv[1], sys.argv[2]
sys.argv = ["x", D_, A_, "4800"]
src = open(__file__.replace("noncircle_control.py", "noncircle.py")).read(); src = src[:src.index("# ---------------- run")]
exec(src)
class Mod:
    def __init__(s, f, v): s.f = f; s.v = v; s.a_ = f.a_; s.d_ = f.d_; s.den = f.den
    def scaled(s, X, Y, D):
        n = s.v[0] * X + s.v[1] * Y
        return s.f.scaled(X, Y, D) - D * ((n * n) // 2)
ok = True
for Ac in [(Fr(1), Fr(10, 9), Fr(-2, 3)), (Fr(1, 4), Fr(2), Fr(-1, 2)), (Fr(14, 11), Fr(25, 33), Fr(-5, 11))]:
    rec, m = pattern_for(Ac); fc = Fn(rec["r"], m)
    for v in [(3, -1), (1, 1), (0, 1), (2, 1)]:
        ft = Mod(fc, v); p, _ = t2(ft, fc, v); pw, _ = t2(ft, fc, (-v[1], v[0]))
        good = (0, 0) in p and len(p) < fc.a_ * fc.d_ and not pw
        ok &= good
        print("C=(%s,%s,%s) v=%s: tau passing %d/%d incl. 0: %s | mutant v->w passing %d -> %s" % (*Ac, v, len(p), fc.a_ * fc.d_, (0, 0) in p, len(pw), "OK" if good else "BAD"))
print("# RESULT", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
