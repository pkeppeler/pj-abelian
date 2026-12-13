"""L23 M15: Lemma 9.6 at Diamond circles, for ALL k (closes the gap of REPORT 10.10).

Diamond circles (two unit parents, no line parent) form two chains D_k^{+-}, c = 2k(k+1), k >= 2, each D_{k+1} the
child of D_k's quadruple that keeps both unit parents.
Steps (each checked here; exit 1 on failure):
  AFF   q.v and q.a of D_k are affine in k (fitted at k = 2, 3, checked at every k in range), and the affine formula is
        invariant under the forest step (child replacing P1: v21 -> v21 - i v32, v13 -> v13 + i v32,
        a21 -> a21 + i a32, a13 -> a13 - i a32), symbolically in k (sympy). With the k = 2 data this gives the
        formula for every k by induction.
  PAT   every Lemma 9.6 pair at D_k (R-part: subodometer kk of a right-lattice neighbour h of h0; S-part: subodometer
        kk of h0 against an S-adjacent placement h of a parent) has a label pattern independent of k, and its RELATIVE
        data X(k) = (2(cent kk - cent h), slope kk - slope h) is affine in k. This holds by construction: Def. 9.3
        places subodometers at cent(T0) +- (v - i v)/2 with slope sigma +- (a + i a)/2, and h at cent(T0) + (offset
        linear in v) with slope sigma + (linear in a), so cent(T0) and sigma cancel. It is checked at every k.
  REL   9.6's conclusion for a pattern is "X(k) equals one of finitely many targets T(k)", each affine in k. If it holds
        at every k in range (>= T + 1 values), some target matches at >= 2 values of k (pigeonhole), hence
        identically: it holds for every k.
  NOREL for each pattern where the conclusion fails at some k: both pieces are units (fixed unit circles), and either
        (i) the unit offset dt(k) is constant, and then dt, dal (slope difference) are constant, so contact type and
        compatibility are the same finite computation for every k (checked); or (ii) dt(k) is non-constant affine,
        and contact (|dt|_inf <= 1) happens only for k up to an explicit bound, all of which lie in the checked range.
Conclusion: at every Diamond circle, every Lemma 9.6 pair either satisfies 9.6's conclusion or is a unit-unit pair
that is compatible (edge contact) or meets in one vertex (corner contact), for all k. Together with REPORT 10.10
(corner contacts are harmless) this is what otileR's induction needs at Diamond pieces.
Usage: python3 annals_96diamond.py K   (K >= 2*12*13 = 312 gives k = 2..12 per chain)"""
import sys
from collections import Counter, defaultdict
from fractions import Fraction as Fr
import sympy as sp
import annals_odo as AO
import annals_web as AW
from annals_odo import ga, gs, gi, gk

def mi(z): return (z[1], -z[0])
fail = []
def need(c, *m):
    if not c: fail.append(m); print("  FAIL", *m)

def main():
    K = int(sys.argv[1]); quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
    V, _ = AW.collect_vectors(quads)
    lat = {}
    def in_lat(C, lam):
        if C[0] == 1: return True
        if C not in lat:
            vs, _ = AO.vi0(quads[C]); lat[C] = (vs[0], vs[1], vs[0][0] * vs[1][1] - vs[0][1] * vs[1][0])
        v1, v2, det = lat[C]
        return (lam[0] * v2[1] - lam[1] * v2[0]) % det == 0 and (v1[0] * lam[1] - v1[1] * lam[0]) % det == 0
    def lstar(p1, p2):
        if p1[0] != p2[0]: return False
        dD = gs(p2[1], p1[1])
        if dD[0] % 2 or dD[1] % 2 or dD == (0, 0): return False
        lam = (dD[0] // 2, dD[1] // 2)
        if not in_lat(p1[0], lam): return False
        Al = AO.Av(AO.AC(p1[0]), lam)
        return (p2[2][0] - p1[2][0], p2[2][1] - p1[2][1]) == (Fr(Al[0]), Fr(Al[1]))
    def rel(p1, p2):
        r = AW.relation(p1, p2, quads, V) if (p1[0][0] > 1 or p2[0][0] > 1) else set()
        if lstar(p1, p2): r.add("L*")
        return r
    def VAL(p, x): return p[7].h[(x[0] - p[5][0], x[1] - p[5][1])] + p[6][0] * x[0] + p[6][1] * x[1]
    def COMPAT(p, r): return len({VAL(p, x) - VAL(r, x) for x in p[4] & r[4]}) <= 1
    D = [q for q in quads.values() if sum(1 for p in q.P if p[0] == 1) >= 2 and not any(p[0] == 0 for p in q.P)]
    chains = defaultdict(dict)
    for q in D:
        k = next(k for k in range(1, 100) if 2 * k * (k + 1) == q.C[0])
        chains[1 if q.C[1][0] > q.C[0] else -1][k] = q
    ks_all = {f: sorted(c) for f, c in chains.items()}
    print("chains:", {f: (ks[0], ks[-1], len(ks)) for f, ks in ks_all.items()})
    kk = sp.Symbol("k")
    def role(C): return "unit" + str(C) if C[0] == 1 else "diamond"
    for f, ch in chains.items():
        ks = ks_all[f]; need(len(ks) >= 9 and ks[0] == 2, "range", f, ks)
        # AFF
        def affine_fit(getter):
            a2, a3 = getter(ch[2]), getter(ch[3])
            return [(x2, x3 - x2) for x2, x3 in zip(a2, a3)]          # value = c0 + (k - 2) c1
        flat = lambda q: [c for vec in q.v + q.a for c in vec]
        fit = affine_fit(flat)
        for k in ks:
            need(flat(ch[k]) == [c0 + (k - 2) * c1 for (c0, c1) in fit], "AFF data", f, k)
            need(ch[k].P[1:] == ch[2].P[1:] and (k == 2 or ch[k].P[0] == ch[k - 1].C), "chain parents", f, k)
        sym = [c0 + (kk - 2) * c1 for (c0, c1) in fit]
        Z = lambda i: sp.Integer(0) + sym[2 * i] + sp.I * sym[2 * i + 1]
        v21, v32, v13, a21, a32, a13 = (Z(i) for i in range(6))
        step = [v21 - sp.I * v32, v32, v13 + sp.I * v32, a21 + sp.I * a32, a32, a13 - sp.I * a32]
        nxt = [z.subs(kk, kk + 1) for z in (v21, v32, v13, a21, a32, a13)]
        need(all(sp.expand(s_ - n_) == 0 for s_, n_ in zip(step, nxt)), "AFF step invariance", f)
        print("  chain %+d: v, a affine in k, invariant under the forest step [proved]" % f)
        # PAT / REL / NOREL
        pats = defaultdict(dict); tags = defaultdict(set)
        for k in ks:
            q = ch[k]; h0 = AW.place(q, (0, 0), (0, 0)); subs0 = AW.subs_of(h0); vs, as_ = AO.vi0(q)
            def add(key, a, b, ok):
                X = (gs(a[1], b[1]), (a[2][0] - b[2][0], a[2][1] - b[2][1]))
                c = a[4] & b[4]
                lam_par = None
                if a[0] == b[0] and a[0][0] > 1 and X[0][0] % 2 == 0 and X[0][1] % 2 == 0:
                    lam = (X[0][0] // 2, X[0][1] // 2); pv = AO.vi0(quads[a[0]])[0]
                    lam_par = lam in pv or gk(-1, lam) in pv
                pats[key][k] = (X, ok, len(c), COMPAT(a, b) if c else True, gs(a[5], b[5]) if a[0][0] == b[0][0] == 1 else None, lam_par)
            for i in range(3):
                for sg in (1, -1):
                    h = AW.place(q, gk(sg, gi(vs[i])), gk(sg, mi(as_[i])))
                    for (s_, lab) in AW.subs_of(h):
                        r = rel(s_, h0)
                        add(("R", i, sg, lab, role(s_[0])), s_, h0, "S" in r and s_[0][0] < q.C[0]); tags[("R", i, sg, lab, role(s_[0]))].add(tuple(sorted(r)))
            for i in range(3):
                Ci = q.P[i]; Pi = get(Ci)
                sv = ga(vs[i], gi(vs[i])); sa = ga(as_[i], mi(as_[i]))
                for s in range(4):
                    dv, da = sv, sa
                    for _ in range(s): dv = gi(dv); da = mi(da)
                    tt = gs(ga(q.D, dv), Pi.D); t = (tt[0] // 2, tt[1] // 2)
                    Sh = (q.S[0] + Fr(da[0], 2), q.S[1] + Fr(da[1], 2)); al = (int(Sh[0] - Pi.S[0]), int(Sh[1] - Pi.S[1]))
                    h = AW.place(Pi, t, al)
                    for (s_, lab) in subs0:
                        r = rel(h, s_)
                        add(("S", role(Ci), i, s, lab, role(s_[0])), s_, h, bool(r & {"L*", "S"})); tags[("S", role(Ci), i, s, lab, role(s_[0]))].add(tuple(sorted(r)))
        st = Counter(); nomeet = []
        for key, d in pats.items():
            need(sorted(d) == ks, "pattern present at every k", f, key)
            X2, X3 = d[2][0], d[3][0]
            lin = lambda k, a, b: tuple(tuple(Fr(a[j][m]) + (k - 2) * (Fr(b[j][m]) - Fr(a[j][m])) for m in range(2)) for j in range(2))
            need(all(tuple(tuple(Fr(c) for c in vv) for vv in d[k][0]) == lin(k, X2, X3) for k in ks), "PAT affine", f, key)
            meets = [k for k in ks if d[k][2] > 0]
            if not meets:
                st["never meets in range"] += 1; nomeet.append((f, key, d)); continue
            if all(d[k][1] for k in ks):
                st["REL at every k (=> identically)"] += 1; st["REL tag sets " + str(sorted(tags[key]))] += 1
                need(len(ks) > 16, "pigeonhole needs > 16 values of k", f)
                lstar_only = any(t == ("L*",) for t in tags[key])
                if lstar_only and not key[-1].startswith("unit"):
                    # L* with lambda = +-v_i0 of the circle is L, by Lemma 5.2 (a_i0 = A_C v_i0)
                    need(all(d[k][5] for k in ks), "L* at a non-unit pattern with lambda not a parent vector", f, key)
                    st["  of which L* with lambda = +-v_i0 (= L by Lemma 5.2)"] += 1
                continue
            # NOREL: must be unit-unit
            need(d[2][4] is not None, "NOREL pattern not unit-unit", f, key)
            dt2, dt3 = d[2][4], d[3][4]
            if dt2 == dt3:
                need(all(d[k][4] == dt2 and d[k][0] == d[2][0] for k in ks), "NOREL constant data", f, key)
                need(all(d[k][3] for k in ks), "NOREL incompatible", f, key)
                st["NOREL, unit-unit, constant data: contact %s, compatible, same for every k" % ("edge" if d[2][2] == 2 else "corner" if d[2][2] == 1 else "none")] += 1
            else:
                slope_ = gs(dt3, dt2)
                # contact needs |dt(k)|_inf <= 1; dt(k) = dt2 + (k-2) slope_
                bad_k = [k for k in range(2, 10 ** 4) if max(abs(dt2[0] + (k - 2) * slope_[0]), abs(dt2[1] + (k - 2) * slope_[1])) <= 1]
                need(all(k in ks for k in bad_k), "NOREL growing pattern meets beyond range", f, key, bad_k)
                need(all(d[k][3] for k in ks), "NOREL incompatible (growing)", f, key)
                st["NOREL, unit-unit, growing offset: contact only at k in %s (checked)" % bad_k] += 1
        for k_ in sorted(st): print("   chain %+d:" % f, k_, st[k_])
        # SEP: never-meeting patterns never meet for any k. Pieces are odd-L1 balls (checked: SHAPE): squares s with
        # |2s + 1 - D|_1 <= 2m (D doubled centroid; m = 0 unit, k - 1 for D_{k-1}, k for D_k). Meeting needs two
        # squares at L_inf distance <= 1, i.e. doubled-centre L1 distance <= 4, so |Delta|_1 <= 2(m1 + m2) + 4.
        # margin(k) = |Delta(k)|_1 - 2(m1 + m2); Delta affine. Beyond the range the signs of Delta's coordinates are
        # stable if their roots are <= kmax; then margin is affine there; require slope >= 0 and margin(kmax) > 4.
        kmax = ks[-1]
        def radius(role_, k, partner_of_R=False):
            if role_.startswith("unit"): return 0
            return k if partner_of_R else k - 1
        nsep = 0; st_b = [0, 0]
        for (_, key, d) in nomeet:
            r1 = lambda k: radius(key[-1], k)
            r2 = (lambda k: radius("diamond", k, True)) if key[0] == "R" else (lambda k: radius(key[1], k))
            Dl2, Dl3 = d[2][0][0], d[3][0][0]
            sl = gs(Dl3, Dl2)
            Dk = lambda k: (Dl2[0] + (k - 2) * sl[0], Dl2[1] + (k - 2) * sl[1])
            def roots_ok(c):
                return sl[c] == 0 or (Dl2[c] - 2 * sl[c]) * 0 == 0 and all((Dk(k)[c] > 0) == (Dk(kmax)[c] > 0) and Dk(k)[c] != 0 for k in (kmax, kmax + 10 ** 6)) and (Dk(kmax)[c] != 0)
            marg = lambda k: abs(Dk(k)[0]) + abs(Dk(k)[1]) - 2 * (r1(k) + r2(k))
            stable = all((sl[c] == 0) or (Dk(kmax)[c] * Dk(kmax + 10 ** 6)[c] > 0 and Dk(kmax)[c] * sl[c] > 0) for c in (0, 1))
            ok = stable and marg(kmax) > 4 and marg(kmax + 1) >= marg(kmax)
            if not ok and stable and marg(kmax) == 4 and marg(kmax + 1) == 4:
                # borderline: a meeting needs a closest pair at offset (+-2, +-2). With Delta = (u, w) up to signs and
                # u = min(|Delta_x|, |Delta_y|) <= 1, the facing tips give p' - p = (u + b - a, 4 - u + |a| + |b|),
                # second coordinate > 2 always, so no meeting. Need u constant in k (its coordinate's slope 0).
                c = 0 if abs(Dk(kmax)[0]) <= abs(Dk(kmax)[1]) else 1
                ok = abs(Dk(kmax)[c]) <= 1 and sl[c] == 0
                if ok: st_b[0] += 1
            if not ok:
                # PROJ: square index ranges along an axis, from D (doubled centroid) and m: diamond (D even):
                # s in [(D - 2m)/2, (D + 2m - 2)/2]; unit (D odd, m = 0): s = (D - 1)/2. Footprints share a vertex only
                # if the index ranges are within 1 on both axes, so a gap >= 2 on one axis, non-decreasing in k
                # (affine), separates them for every k > kmax.
                def rng(Dc, m): return ((Dc - 1) // 2, (Dc - 1) // 2) if m == 0 else ((Dc - 2 * m) // 2, (Dc + 2 * m - 2) // 2)
                def gap(k, c):
                    # PROJ only for a Diamond partner (doubled centroid even, placed at 0); unit partners are not handled
                    # here (R14 NIT: the old unit-partner branch had a parity slip; it was never reached)
                    A_ = rng(Dk(k)[c], r1(k)); B_ = rng(0, r2(k))
                    return max(B_[0] - A_[1], A_[0] - B_[1])
                for c in ((0, 1) if r2(kmax) > 0 else ()):
                    if gap(kmax, c) >= 2 and gap(kmax + 1, c) >= gap(kmax, c) and gap(kmax + 2, c) - gap(kmax + 1, c) == gap(kmax + 1, c) - gap(kmax, c):
                        ok = True; st_b[1] += 1; break
            need(ok, "SEP", f, key, marg(kmax), marg(kmax + 1))
            nsep += ok
        print("   chain %+d: SEP: %d never-meeting patterns separated for every k > %d (margin affine non-decreasing > 4, or borderline 4 with an axis-aligned offset: %d; or separated projections: %d)" % (f, nsep, kmax, st_b[0], st_b[1]))
        # SHAPE: the tiles are the odd-L1 balls used by SEP (cert in range; for all k: REPORT 9.7 diamond identification)
        for k in ks:
            q = ch[k]; m = k
            ball = {(x, y) for x in range(-3 * k - 4, 3 * k + 5) for y in range(-3 * k - 4, 3 * k + 5)
                    if abs(2 * x + 1 - q.D[0]) + abs(2 * y + 1 - q.D[1]) <= 2 * m}
            need(ball == q.sq, "SHAPE", f, k)
        print("   chain %+d: SHAPE: T(D_k) = odd-L1 ball of radius k about its doubled centroid, k <= %d" % (f, kmax))
    print("RESULT", "PASS" if not fail else "FAIL"); sys.exit(1 if fail else 0)

if __name__ == "__main__":
    main()
