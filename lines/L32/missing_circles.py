"""L32: circle Hessians missing from annals_odo's enumeration (PREREG_noncircle.md, addendum A, 6075d27).
For each missing circle M (from L29's gencat_7801.txt): (M1) membership in the band packing, decided exactly:
(a) annals_odo at K = 2000, both sides, all vertical images; (b) a packing circle whose open disk meets M's interior
(contains it, internally tangent, or crossing), which proves M is not a packing circle. (M2) under internal tangency,
the T2 identity test against the containing circle C's pattern (gated as in noncircle.py).
Usage: python3 missing_circles.py DATA_DIR ANNALS_DIR [GENCAT]
  DATA_DIR = lines/L29/data; GENCAT defaults to DATA_DIR/../results/gencat_7801.txt (lines/L29/results)."""
import sys, os, json, math
from fractions import Fraction as Fr
DATA, ANN = sys.argv[1], sys.argv[2]
GENCAT = sys.argv[3] if len(sys.argv) > 3 else os.path.join(DATA, "..", "results", "gencat_7801.txt")
sys.argv = ["x", DATA, ANN, "7801", "4800", "3001"]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "noncircle.py")).read()
exec(src[:src.index("# ---------------- run")])
Kbig = 2000
qbig = AO.enumerate_quads(Kbig)
SET = set()
for c0, (w1, w2) in qbig:
    for sg in (1, -1): SET.add((c0, sg * w1, w2 % (2 * c0)))
print("# annals_odo K=%d: %d circles (one side), %d with mirror" % (Kbig, len(qbig), len(SET)))
miss = [e for e in (json.loads(l) for l in open(GENCAT)) if "A" in e and "circle not in annals" in e.get("status", "")]
print("# missing circles listed by L29:", len(miss))
res = []
for e in miss:
    A = tuple(Fr(x) for x in e["A"]); (mx, my), rM = geo(A); c = 1 / rM
    assert c.denominator == 1; c = int(c); w1, w2 = c * mx, c * my
    member = (c, int(w1), int(w2) % (2 * c)) in SET
    # (b) packing circles whose interior meets M's interior
    hits = []
    for cx, cy, rad, lab in CIRC:
        k0 = (my - cy) / 2
        for k in (math.floor(k0) - 1, math.floor(k0), math.floor(k0) + 1, math.floor(k0) + 2):
            yy = cy + 2 * k; d2 = (cx - mx) ** 2 + (yy - my) ** 2
            if d2 < (rad + rM) ** 2:          # interiors overlap
                rel = "contains M" if d2 < (rad - rM) ** 2 else ("internally tangent (M inside C)" if d2 == (rad - rM) ** 2 and rad > rM else "crossing / overlapping")
                hits.append((cx, yy, rad, lab, rel))
    cells = sum(R["r"]["cells_owned"] for R in byA.get(A, []))
    print("\nM: A=(%s,%s,%s) curvature %d w=(%s,%s) centre=(%s,%s) cells(7801)=%d" % (*A, c, w1, w2, mx, my, cells))
    print("  (M1a) in annals_odo enumeration at K=%d (both sides, vertical images): %s" % (Kbig, member))
    print("  (M1b) packing circles whose interior meets M's: %d" % len(hits))
    for h in hits[:4]: print("      C %s centre=(%s,%s) r=%s : %s" % (h[3], h[0], h[1], h[2], h[4]))
    verdict = "PACKING CIRCLE (beyond K=400)" if member else ("NOT IN PACKING (proved: interior meets packing circle %s)" % hits[0][3] if hits else "UNDECIDED")
    m2 = []
    for cx, yy, rad, lab, rel in hits:
        if not rel.startswith("internally"): continue
        Ac = hess_of_circle(cx, yy, rad); rec, mm = pattern_for(Ac)
        M_ = ((Ac[0] - A[0], Ac[2] - A[2]), (Ac[2] - A[2], Ac[1] - A[1])); v = rank1_dir(M_)
        if rec is None or v is None or A not in byA: m2.append("C %s: pattern unavailable" % lab); continue
        fc = Fn(rec["r"], mm)
        for R in byA[A]:
            ft = Fn(R["r"]); passed, _ = t2(ft, fc, v); pw, _ = t2(ft, fc, (-v[1], v[0]))
            void = len(passed) == fc.a_ * fc.d_
            big = [tau for tau in passed[:2] if verify_big(ft, fc, v, tau, 2 * max(ft.a_ * ft.d_, fc.a_ * fc.d_) // max(1, min(ft.a_, fc.a_)) + 8)]
            m2.append("C %s v=%s: tau passing %d/%d, big %d, G2 %d -> %s" % (lab, v, len(passed), fc.a_ * fc.d_, len(big), len(pw),
                      "PASS" if passed and big and not void and not pw else ("VOID" if void else "FAIL")))
    print("  verdict:", verdict)
    for x in m2: print("  (M2)", x)
    res.append((verdict, m2))
n_dec = sum(1 for v, _ in res if not v.startswith("UNDECIDED"))
print("\n# decided %d/%d; not in packing %d; packing beyond K %d" % (n_dec, len(res), sum(v.startswith("NOT") for v, _ in res), sum(v.startswith("PACKING") for v, _ in res)))
print("# RESULT", "PASS (membership decided for all)" if n_dec == len(res) else "FAIL")
