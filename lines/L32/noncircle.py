"""L32: non-circle Hessians of L29's catalogue (tangency points, "other"). Pre-registered in PREREG_noncircle.md (5751bd9)
before this script was run.

Data: L29 true-patch records (w{W}_patches.json, owner maps) read-only; packing circles from L23 annals_odo (K = 400)
plus the unit circles; exact rationals throughout; integer functions evaluated as scaled numpy integers.
Usage: python3 noncircle.py DATA_DIR ANNALS_DIR W [W ...]"""
import sys, os, json, math, itertools
from fractions import Fraction as Fr
from collections import Counter, defaultdict
import numpy as np

DATA, ANN = sys.argv[1], sys.argv[2]; WS = [int(w) for w in sys.argv[3:]]
sys.path.insert(0, ANN)
_argv = sys.argv; sys.argv = ["x"]
import annals_odo as AO
sys.argv = _argv
K = 400

# ---------------- integer functions ----------------
class Fn:
    def __init__(s, r, m=0):
        s.r = r; s.A = tuple(Fr(x) for x in r["A"]); s.a_, s.b_, s.d_ = r["lattice_hnf"]
        s.beta = tuple(Fr(x) for x in r["beta"]); s.gamma = Fr(r["gamma"]); s.m = m     # m: extra integer xy term
        s.p = {tuple(int(t) for t in k.split(",")): Fr(v) for k, v in r["p"].items()}
        dens = [x.denominator for x in s.A + s.beta + (s.gamma,)] + [v.denominator for v in s.p.values()] + [2]
        s.den = 1
        for d in dens: s.den = s.den * d // math.gcd(s.den, d)
    def scaled(s, X, Y, D):
        """D * F on integer arrays X, Y (int64, exact; D must clear every denominator)."""
        a, b, c = s.A
        def I(q):
            v = q * D; assert v.denominator == 1; return int(v)
        row = Y - 1; col = X - 1
        rm = np.mod(row, s.a_); k = (row - rm) // s.a_; cm = np.mod(col - k * s.b_, s.d_)
        P = np.zeros(X.shape, dtype=np.int64)
        for key, v in s.p.items(): P[(rm == key[0]) & (cm == key[1])] = I(v)
        return (I(a / 2) * X * X + I(c + s.m) * X * Y + I(b / 2) * Y * Y + I(s.beta[0]) * X + I(s.beta[1]) * Y + I(s.gamma) + P)
    def exact(s, X, Y):
        a, b, c = s.A
        row = Y - 1; col = X - 1
        rm = row % s.a_; k = (row - rm) // s.a_; cm = (col - k * s.b_) % s.d_
        return a * X * X / 2 + (c + s.m) * X * Y + b * Y * Y / 2 + s.beta[0] * X + s.beta[1] * Y + s.gamma + s.p[(rm, cm)]

def _unused_grid_vals(f, X0, Y0, nx, ny):
    """exact Fraction values of f on the box, as a 2D object array (rows = Y)."""
    out = np.empty((ny, nx), dtype=object)
    for j in range(ny):
        for i in range(nx): out[j, i] = f.exact(X0 + i, Y0 + j)
    return out

def kind_of(A):
    a, b, c = A; r = a + b - 2
    if A == (2, 0, 0) or A == (0, 2, 0): return "band"
    if r == 0: return "tangency"
    if r > 0 and (1 / r).denominator == 1: return "circle"
    return "other"
def geo(A):
    a, b, c = A; return (a - b, 2 * c), a + b - 2

# ---------------- packing circles ----------------
quads = AO.enumerate_quads(K)
CIRC = []    # (centre_x, centre_y mod 2 representative, radius, label)
for C in quads:
    c0, (w1, w2) = C
    for sgn in (1, -1):
        CIRC.append((Fr(sgn * w1, c0), Fr(w2, c0) % 2, Fr(1, c0), "c0=%d w=(%d,%d)%s" % (c0, sgn * w1, w2, "" if sgn > 0 else " [transposed]")))
for sgn in (1, -1): CIRC.append((Fr(sgn), Fr(0), Fr(1), "unit circle x=%d" % sgn))
def fr_sqrt(q):
    if q < 0: return None
    n, d = q.numerator, q.denominator; rn, rd = math.isqrt(n), math.isqrt(d)
    return Fr(rn, rd) if rn * rn == n and rd * rd == d else None
def circles_through(t, internal_radius=None):
    """packing circles (with vertical image) through t; with internal_radius r: circles C with |t - c| = r_C - r."""
    out = []
    for cx, cy, rad, lab in CIRC:
        R = rad if internal_radius is None else rad - internal_radius
        if R < 0: continue
        dx = t[0] - cx; s2 = R * R - dx * dx; s = fr_sqrt(s2)
        if s is None: continue
        for sg in ((1, -1) if s != 0 else (1,)):
            ky = t[1] - cy - sg * s       # = 2k
            if ky.denominator == 1 and ky.numerator % 2 == 0:
                out.append((cx, cy + ky, rad, lab))
    return out
def hess_of_circle(cx, cy, rad):
    a = (rad + 2 + cx) / 2; b = (rad + 2 - cx) / 2; c = cy / 2; return (a, b, c)

# ---------------- records ----------------
REC = []
for W in WS:
    d = json.load(open(os.path.join(DATA, "w%d_patches.json" % W)))
    own = np.load(os.path.join(DATA, "w%d_patch_owner.npz" % W))["owner"]
    for r in d["pieces"]:
        REC.append(dict(W=W, r=r, A=tuple(Fr(x) for x in r["A"]), own=own, meta=d["meta"]))
byA = defaultdict(list)
for R in REC: byA[R["A"]].append(R)
def pattern_for(Ageo):
    """a record whose A equals Ageo up to an integer change of c; returns (record, m) with m = c_geo - c_rec."""
    for A2, Rs in byA.items():
        if A2[0] == Ageo[0] and A2[1] == Ageo[1] and (Ageo[2] - A2[2]).denominator == 1:
            return Rs[0], int(Ageo[2] - A2[2])
    return None, None

def rank1_dir(M):
    (a, c), (c2, b) = M
    if a * b - c * c != 0 or a + b <= 0: return None
    v = (a, c) if a != 0 else (c, b)
    L = 1
    for x in v: L = L * x.denominator // math.gcd(L, x.denominator)
    vi = [int(x * L) for x in v]; g = math.gcd(*vi) if any(vi) else 1
    return (vi[0] // g, vi[1] // g)

def lcm(*xs):
    L = 1
    for x in xs: L = L * x // math.gcd(L, x)
    return L
def t2(ft, fc, v, box_mult=2):
    """all tau (mod C's lattice) with D(x+w)-D(x) const on the box; returns (passing taus, box)."""
    w = (-v[1], v[0])
    ny = box_mult * max(ft.a_, fc.a_) + abs(w[1]) + 2; nx = box_mult * max(ft.d_, fc.d_) + abs(w[0]) + 2
    D = lcm(ft.den, fc.den)
    Yg, Xg = np.mgrid[1:1 + ny, 1:1 + nx]
    Vt = ft.scaled(Xg, Yg, D)
    Yb, Xb = np.mgrid[1:1 + ny + fc.a_, 1:1 + nx + fc.d_]
    Vcb = fc.scaled(Xb, Yb, D)
    passed = []
    ys = slice(max(0, -w[1]), ny - max(0, w[1])); xs = slice(max(0, -w[0]), nx - max(0, w[0]))
    ys2 = slice(ys.start + w[1], ys.stop + w[1]); xs2 = slice(xs.start + w[0], xs.stop + w[0])
    for ty in range(fc.a_):
        for tx in range(fc.d_):
            Dm = Vcb[ty:ty + ny, tx:tx + nx] - Vt
            dd = Dm[ys2, xs2] - Dm[ys, xs]
            if dd.size and (dd == dd.flat[0]).all(): passed.append((tx, ty))
    return passed, (nx, ny)

def verify_big(ft, fc, v, tau, n):
    w = (-v[1], v[0]); D = lcm(ft.den, fc.den)
    Yg, Xg = np.mgrid[1:1 + n, 1:1 + n]
    d0 = fc.scaled(Xg + tau[0], Yg + tau[1], D) - ft.scaled(Xg, Yg, D)
    d1 = fc.scaled(Xg + w[0] + tau[0], Yg + w[1] + tau[1], D) - ft.scaled(Xg + w[0], Yg + w[1], D)
    dd = d1 - d0
    return bool((dd == dd.flat[0]).all())

def phi_profile(ft, fc, v, tau, n=12):
    """second differences of phi along v (D restricted to the line x = s*v')."""
    # pick x0 and step u with v.u = 1 (Bezout)
    g, s_, t_ = egcd(v[0], v[1])
    u = (s_, t_)
    D = [fc.exact(1 + k * u[0] + tau[0], 1 + k * u[1] + tau[1]) - ft.exact(1 + k * u[0], 1 + k * u[1]) for k in range(n)]
    return [D[k + 1] - 2 * D[k] + D[k - 1] for k in range(1, n - 1)]
def egcd(a, b):
    if b == 0: return (a, 1, 0) if a >= 0 else (-a, -1, 0)
    g, x, y = egcd(b, a % b); return g, y, x - (a // b) * y

# ---------------- run ----------------
out = []; st = Counter()
def report(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)
kinds = defaultdict(list)
for A, Rs in byA.items(): kinds[kind_of(A)].append(A)
tot_cells = {W: sum(R["r"]["cells_owned"] for R in REC if R["W"] == W) for W in WS}
for k in ("band", "circle", "tangency", "other"):
    for W in WS:
        c = sum(R["r"]["cells_owned"] for A in kinds[k] for R in byA[A] if R["W"] == W)
        report("# kind %-9s W=%d: %d Hessians-with-records, %d cells (%.3f%% of patch cells)" % (k, W, len({A for A in kinds[k] if any(R['W'] == W for R in byA[A])}), c, 100 * c / tot_cells[W]))

report("\n## T: tangency points")
for A in sorted(kinds["tangency"], key=lambda A: -sum(R["r"]["cells_owned"] for R in byA[A])):
    Rs = byA[A]; t, _ = geo(A)
    ft_list = [Fn(R["r"]) for R in Rs]
    distinct = len({json.dumps(sorted(R["r"]["p"].items())) + str(R["r"]["lattice_hnf"]) for R in Rs})
    circ = circles_through(t)
    line = "A=(%s,%s,%s) t=(%s,%s) records=%d (W %s) distinct-pattern-records=%d cells=%d | circles through t: %d" % (
        A[0], A[1], A[2], t[0], t[1], len(Rs), sorted({R['W'] for R in Rs}), distinct, sum(R['r']['cells_owned'] for R in Rs), len(circ))
    st[("T1 circles through t", len(circ))] += 1
    # EXPLORATORY (not pre-registered): tangent objects = the packing circles through t, plus a band line x in {0, +-2}
    # through t (curvature 0); mirror images across x = 0 of the same circle count once (the line x = 0 is the
    # common boundary of the two half-bands). Check det(Lambda_t) = sum of the curvatures of the two tangent objects,
    # and that (c1 + c2) t is integral (t as a degenerate circle with curvature c1 + c2, w = w1 + w2).
    objs = []
    for cx, cy, rad, lab in circ:
        if any(o[0] == "circle" and o[1] == -cx and o[2] == cy and o[3] == rad for o in objs) and t[0] == 0: continue
        objs.append(("circle", cx, cy, rad))
    on_line = t[0] in (0, 2, -2)
    curv = [1 / o[3] for o in objs] + ([0] if on_line else [])
    dets = {f.a_ * f.d_ for f in ft_list}
    csum = sum(curv)
    okdet = len(curv) == 2 and dets == {csum} and all(((csum * t[0]).denominator == 1, (csum * t[1]).denominator == 1))
    st[("EXPL det(Lambda_t) = c1 + c2, (c1+c2) t integral, exactly two tangent objects", okdet)] += 1
    line += " | tangent objects %s curvatures %s, det %s %s" % (len(curv), [str(c) for c in curv], sorted(dets), "= c1+c2" if okdet else "MISMATCH")
    verdict_any = False; details = []
    for cx, cy, rad, lab in circ:
        Ac = hess_of_circle(cx, cy, rad)
        rec, m = pattern_for(Ac)
        M = ((Ac[0] - A[0], Ac[2] - A[2]), (Ac[2] - A[2], Ac[1] - A[1]))
        v = rank1_dir(M)
        if rec is None:
            details.append("  C %s r=%s: pattern unavailable (A_C=(%s,%s,%s))" % (lab, rad, *Ac)); continue
        fc = Fn(rec["r"], m)
        ok_all = True
        for i_, ft in enumerate(ft_list):
            passed, box = t2(ft, fc, v)
            void = len(passed) == fc.a_ * fc.d_
            big = [tau for tau in passed[:3] if verify_big(ft, fc, v, tau, 2 * max(ft.a_ * ft.d_, fc.a_ * fc.d_) // max(1, min(ft.a_, fc.a_)) + 8)]
            # gate G2: v -> w
            w = (-v[1], v[0]); passed_mut, _ = t2(ft, fc, w)
            good = bool(passed) and not void and bool(big)
            ok_all &= good
            prof = phi_profile(ft, fc, v, passed[0]) if passed else []
            details.append("  C %s r=%s A_C=(%s,%s,%s) v=%s | record %d: tau passing %d/%d (box %s), big-box %d/%d, G2(v->w) passing %d, phi'' %s -> %s" % (
                lab, rad, *Ac, v, i_, len(passed), fc.a_ * fc.d_, box, len(big), min(3, len(passed)), len(passed_mut), [str(x) for x in prof[:6]], "PASS" if good else ("VOID" if void else "FAIL")))
            st[("G2 mutant passes (must be 0)", len(passed_mut) > 0)] += 1
        if ok_all: verdict_any = True
    # gate G1: a packing circle not through t, similar curvature: the nearest-curvature circle with a pattern
    g1 = None
    for cx, cy, rad, lab in sorted(CIRC, key=lambda c: abs(c[2] - (circ[0][2] if circ else Fr(1, 9)))):
        if any(abs(cx - c2[0]) == 0 and abs(c2[2] - rad) == 0 for c2 in circ): continue
        Ac = hess_of_circle(cx, cy, rad); rec, m = pattern_for(Ac)
        if rec is None: continue
        Mm = ((Ac[0] - A[0], Ac[2] - A[2]), (Ac[2] - A[2], Ac[1] - A[1]))
        vm = rank1_dir(Mm) or (1, 0)
        passed, _ = t2(ft_list[0], Fn(rec["r"], m), vm)
        g1 = (lab, len(passed)); break
    st[("G1 control passes (must be 0)", bool(g1 and g1[1]))] += 1
    st[("T verdict", "PASS" if verdict_any else "FAIL")] += 1
    report(line + " | G1 control %s | T %s" % (g1, "PASS" if verdict_any else "FAIL"))
    for d_ in details: report(d_)

report("\n## O: other Hessians")
for A in sorted(kinds["other"], key=lambda A: -sum(R["r"]["cells_owned"] for R in byA[A])):
    Rs = byA[A]; cen, rad = geo(A)
    cls = None; info = ""
    # O1 rank-1 relative: packing circles C internally tangent to the circle of A (|c - c_C| = r_C - r_A)
    if rad > 0:
        for cx, cy, rC, lab in circles_through(cen, internal_radius=rad):
            Ac = hess_of_circle(cx, cy, rC); rec, m = pattern_for(Ac)
            M = ((Ac[0] - A[0], Ac[2] - A[2]), (Ac[2] - A[2], Ac[1] - A[1])); v = rank1_dir(M)
            if rec is None or v is None: info += " [C %s: pattern unavailable]" % lab; continue
            fc = Fn(rec["r"], m); ft = Fn(Rs[0]["r"])
            passed, _ = t2(ft, fc, v); void = len(passed) == fc.a_ * fc.d_
            big = [tau for tau in passed[:2] if verify_big(ft, fc, v, tau, 2 * max(ft.a_ * ft.d_, fc.a_ * fc.d_) // max(1, min(ft.a_, fc.a_)) + 8)]
            info += " [C %s r=%s v=%s: tau %d/%d big %d]" % (lab, rC, v, len(passed), fc.a_ * fc.d_, len(big))
            if passed and not void and big: cls = "O1 rank-1 relative of %s" % lab; break
    if cls is None:
        for R in Rs:
            bb = R["r"]["bbox_rowcol"]; Hq, Wq = R["meta"]["quarter_shape"]
            if bb[0] == 0 or bb[2] == 0 or bb[1] >= Hq - 1 or bb[3] >= Wq - 1: cls = "O2 wall-touching"; break
    if cls is None:
        for R in Rs:
            own = R["own"]; me = own == R["r"]["id"]
            band_ids = [R2["r"]["id"] for R2 in REC if R2["W"] == R["W"] and R2["A"] in ((2, 0, 0), (0, 2, 0))]
            bm = np.isin(own, band_ids)
            adj = (me[1:, :] & bm[:-1, :]).any() or (me[:-1, :] & bm[1:, :]).any() or (me[:, 1:] & bm[:, :-1]).any() or (me[:, :-1] & bm[:, 1:]).any()
            if adj: cls = "O3 band-adjacent"; break
    if cls is None: cls = "O4 genuinely new"
    # EXPLORATORY (not pre-registered): negative-radius twin A = A_C - r_C I of a packing circle C (same centre,
    # radius negated); and det(Lambda) = curvature of C
    twin = "no"
    if rad < 0 and (1 / -rad).denominator == 1:
        k = int(1 / -rad); w1, w2 = k * cen[0], k * cen[1]
        if w1.denominator == 1 and w2.denominator == 1:
            on = any(c0 == k and abs(sg * ww1) == abs(int(w1)) and (int(w1) == sg * ww1) and (int(w2) - ww2) % (2 * k) == 0
                     for (c0, (ww1, ww2)) in quads for sg in (1, -1))
            dets = {R["r"]["lattice_hnf"][0] * R["r"]["lattice_hnf"][2] for R in Rs}
            twin = "A_C - r_C I, C = (c0=%d, w=(%d,%d)) %s, det %s %s" % (k, w1, w2, "in packing" if on else "NOT in packing", sorted(dets), "= c0" if dets == {k} else "!= c0")
            st[("EXPL other = negative-radius twin of a packing circle, det = c0", on and dets == {k})] += 1
        else: st[("EXPL other = negative-radius twin of a packing circle, det = c0", False)] += 1
    else: st[("EXPL other = negative-radius twin of a packing circle, det = c0", False)] += 1
    info += " | twin: " + twin
    st[("O class", cls.split(" ")[0])] += 1
    st[("O cells", cls.split(" ")[0])] += sum(R["r"]["cells_owned"] for R in Rs)
    report("A=(%s,%s,%s) centre=(%s,%s) r=%s records=%d (W %s) cells=%d -> %s%s" % (A[0], A[1], A[2], cen[0], cen[1], rad, len(Rs), sorted({R['W'] for R in Rs}), sum(R['r']['cells_owned'] for R in Rs), cls, info))

report("\n## summary")
for k in sorted(st, key=str): report("  ", k, st[k])
