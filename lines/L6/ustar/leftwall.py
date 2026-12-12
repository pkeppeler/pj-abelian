"""Left-wall Ford family (Hessians (2, 1/k^2, c)) between consecutive P_n wall contacts, via the top-wall solver in
swapped coordinates (xi <-> eta): P_n -> (1, 2, n), wall xi = 0 -> eta' = 0.  Interval [-1, 0] ends at P_0, whose wall
touch is (0, h) = the corner of the cap with the band.  Reports consistency, touch points, contacts, and
q - band at each wall piece's contacts (u* - b must be >= 0 in the cap)."""
import numpy as np, sys, json
from fractions import Fraction
from pieces import piece_table
import wallexact as we
from wallfamily import gapz, wall_contact
kinds, T, A, h = piece_table(N=30, depth=8)
idx = {(k, round(c, 12)): i for i, (k, c) in enumerate(zip(kinds, T[:, 0]))}
def Pswapped(n):
    c, k, a, b, cc, gx, ge, r0 = T[idx[("P", float(n))]]
    # swap coordinates: Hessian (b, a, cc), gradient (ge, gx)
    return dict(H=np.array([[b, cc], [cc, a]]), g=np.array([ge, gx]), r=r0, c=Fraction(n), k=1)
def unswap(f):
    return dict(H=f["H"][::-1, ::-1].copy(), g=f["g"][::-1].copy(), r=f["r"], c=f["c"], k=f["k"])
def build(fa, fb, d, D, acc):
    if d >= D: return True
    c = Fraction(fa["c"].numerator + fb["c"].numerator, fa["c"].denominator + fb["c"].denominator); k = fa["k"] + fb["k"]
    sols, _ = we.children(fa, fb, c, k, nx=8001)
    for f in sols:
        acc.append((f, fa, fb))
        if build(fa, f, d + 1, D, acc) and build(f, fb, d + 1, D, acc): return True
        acc.pop()
    return False
if __name__ == "__main__":
    D = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    out = {}
    for n in (-1, -2):
        fa, fb = Pswapped(n), Pswapped(n + 1)
        acc = []; ok = build(fa, fb, 0, D, acc)
        print("[%d,%d] left-wall tree depth %d consistent: %s  (%d pieces); P_%d, P_%d touch eta = %.6f, %.6f" % (n, n + 1, D, ok, len(acc), n, n + 1, wall_contact(fa), wall_contact(fb)), flush=True)
        rows = []
        for f, pa, pb in sorted(acc, key=lambda t: float(t[0]["c"])):
            za = gapz(f, pa)[1][::-1]; zb = gapz(f, pb)[1][::-1]      # back to (xi, eta)
            fu = unswap(f)
            def val(fp, z): return 0.5 * z @ fp["H"] @ z + fp["g"] @ z + fp["r"]
            band = lambda z: z[0] * (z[0] - 1)
            rows.append(dict(c=str(f["c"]), k=f["k"], touch_eta=wall_contact(f), za=za.tolist(), zb=zb.tolist(),
                             qmb_a=val(fu, za) - band(za), qmb_b=val(fu, zb) - band(zb)))
            print("   c=%-6s k=%d touch eta=%.6f contacts (xi,eta) %s %s   q-band there: %.3e %.3e" % (f["c"], f["k"], wall_contact(f), za.round(5), zb.round(5), rows[-1]["qmb_a"], rows[-1]["qmb_b"]))
        out[n] = dict(ok=ok, rows=rows)
    json.dump(out, open("leftwall_D%d.json" % D, "w"), indent=1, default=float)
