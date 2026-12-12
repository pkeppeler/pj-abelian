import numpy as np
from fractions import Fraction
from wallfamily import Yq, gapz, wall_contact
import wall1d as w
Ym2, Ym1 = dict(Yq(-2)), dict(Yq(-1))
def ch(fa, fb):
    c = Fraction(fa["c"].numerator + fb["c"].numerator, fa["c"].denominator + fb["c"].denominator); k = fa["k"] + fb["k"]
    return w.children(fa, fb, c, k)[0]
W32 = ch(Ym2, Ym1); W53 = ch(Ym2, W32); W74 = ch(Ym2, W53)
c, k = Fraction(-12, 7), 7
xa, xb = wall_contact(W74), wall_contact(W53)
gref = 0.5 * (W74["g"][1] + W53["g"][1])
best = []
for parent_b, parent_a, name in ((W53, W74, "tangent to -5/3, gap with -7/4"), (W74, W53, "tangent to -7/4, gap with -5/3")):
    xs = np.linspace(xa, xb, 3001)[1:-1]
    rows = []
    for x in xs:
        gs = w.roots1d(lambda g: gapz(w.mk(x, g, k, c), parent_b)[0], gref - 1.5, gref + 1.5, 20000)
        for g in gs:
            f = w.mk(x, g, k, c)
            zb = gapz(f, parent_b)[1]; ga, za = gapz(f, parent_a)
            rows.append((x, g, ga, za[1], zb[1]))
    rows = np.array(rows)
    inside = (rows[:, 3] > 0) & (rows[:, 4] > 0)
    j = np.argmin(np.abs(rows[:, 2]))
    ji = np.argmin(np.abs(np.where(inside, rows[:, 2], np.inf)))
    print(name)
    print("   min |gap| overall %.3e at xw=%.6f (contact etas %.5f, %.5f)" % (abs(rows[j, 2]), rows[j, 0], rows[j, 3], rows[j, 4]))
    print("   min |gap| with both contacts inside %.3e at xw=%.6f (etas %.5f, %.5f)" % (abs(rows[ji, 2]), rows[ji, 0], rows[ji, 3], rows[ji, 4]))
    sg = np.sign(rows[inside, 2]); print("   sign changes of gap on the inside branch:", int((np.diff(sg) != 0).sum()), " gap range on inside branch: [%.3e, %.3e]" % (rows[inside, 2].min(), rows[inside, 2].max()))
