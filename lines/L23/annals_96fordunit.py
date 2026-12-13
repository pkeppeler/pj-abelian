"""L23 M21 (P7): Lemma 9.6 at Ford circles whose second parent is a unit, for ALL q. These lie outside Lemma 7.3 T6's
hypothesis (c_2 > 1), so the pair-list completeness there was [cert] only (sec. 10.13); this replaces it by a proof.

The circles: Ford circles C0 = (q^2, .) with parents (Ford circle of size q - 1, a unit circle, a line); they form 4
chains (two lines x two unit circles), each the successor chain "replace P1 by C0", q = 3, 4, ... (c = 9, 16, ...).
Steps (as annals_96diamond.py, REPORT 10.12; exit 1 on failure):
  AFF   q.v, q.a affine in q (fit at the first two q, checked on all), invariant under the forest step (sympy).
  PAT   all candidate 9.6 label pairs (R-part: 6 right neighbours x their non-degenerate subodometers; S-part: the
        S-placements of the non-line parents x the subodometers of h0) are enumerated WITHOUT a meeting condition, so
        the list is q-independent; their relative data are affine in q (checked at every q).
  REL   pairs satisfying 9.6's conclusion at every q in range (> T + 1 = 17 values) satisfy it identically
        (pigeonhole over <= 16 affine targets).
  SHAPE every piece is an axis-parallel square block: the Ford tile of size q (REPORT 10.14 LAYOUT; sec. 4 = Def. 9.3,
        REPORT 9.6), its Ford sub-blocks of size q - 1, unit squares. Checked in range; for all q by 10.14.
  SEP   for blocks, "meet" (share a vertex) is EXACTLY: on both axes the index intervals are within 1. Both
        intervals are affine in q. A pattern that does not meet at the top of the range, with an axis gap >= 2 that
        is non-decreasing (affine), never meets again; one that meets at every q from some point on has constant
        meeting type. Every pattern must be: REL at every q, or never meeting, or (unit-unit) constant data and
        compatible.
Usage: python3 annals_96fordunit.py K   (K = 1500 gives q = 3..38 per chain)"""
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
    def lstar(p1, p2):
        if p1[0] != p2[0]: return False
        dD = gs(p2[1], p1[1])
        if dD[0] % 2 or dD[1] % 2 or dD == (0, 0): return False
        lam = (dD[0] // 2, dD[1] // 2)
        if p1[0][0] > 1:
            if p1[0] not in lat:
                vs, _ = AO.vi0(quads[p1[0]]); lat[p1[0]] = (vs[0], vs[1], vs[0][0] * vs[1][1] - vs[0][1] * vs[1][0])
            v1, v2, det = lat[p1[0]]
            if (lam[0] * v2[1] - lam[1] * v2[0]) % det or (v1[0] * lam[1] - v1[1] * lam[0]) % det: return False
        Al = AO.Av(AO.AC(p1[0]), lam)
        return (p2[2][0] - p1[2][0], p2[2][1] - p1[2][1]) == (Fr(Al[0]), Fr(Al[1]))
    def rel(p1, p2):
        r = AW.relation(p1, p2, quads, V) if (p1[0][0] > 1 or p2[0][0] > 1) else set()
        if lstar(p1, p2): r.add("L*")
        return r
    def VAL(p, x): return p[7].h[(x[0] - p[5][0], x[1] - p[5][1])] + p[6][0] * x[0] + p[6][1] * x[1]
    def COMPAT(p, r): return len({VAL(p, x) - VAL(r, x) for x in p[4] & r[4]}) <= 1
    chains = defaultdict(dict)
    for q in quads.values():
        if not (any(p[0] == 0 for p in q.P) and any(p[0] == 1 for p in q.P) and q.C[0] > 4): continue
        Q = int(round(q.C[0] ** 0.5)); assert Q * Q == q.C[0]
        chains[tuple(p if p[0] <= 1 else "F" for p in q.P)][Q] = q
    kk = sp.Symbol("k")
    def role(C, Q): return ("unit" + str(C)) if C[0] == 1 else ("line" if C[0] == 0 else ("F(q)" if C[0] == Q * Q else "F(q-1)"))
    for f, ch in chains.items():
        ks = sorted(ch); k0 = ks[0]
        need(k0 == 3 and ks == list(range(3, ks[-1] + 1)) and len(ks) > 17, "range", f, ks[:3], len(ks))
        flat = lambda q: [c for vec in q.v + q.a for c in vec]
        a0, a1 = flat(ch[k0]), flat(ch[k0 + 1]); fit = [(x, y - x) for x, y in zip(a0, a1)]
        for k in ks:
            need(flat(ch[k]) == [c0 + (k - k0) * c1 for (c0, c1) in fit], "AFF data", f, k)
            need(k == k0 or (ch[k].P[0] == ch[k - 1].C and ch[k].P[1:] == ch[k0].P[1:]), "chain parents", f, k)
        sym = [c0 + (kk - k0) * c1 for (c0, c1) in fit]
        Z = lambda i: sp.Integer(0) + sym[2 * i] + sp.I * sym[2 * i + 1]
        v21, v32, v13, a21, a32, a13 = (Z(i) for i in range(6))
        step = [v21 - sp.I * v32, v32, v13 + sp.I * v32, a21 + sp.I * a32, a32, a13 - sp.I * a32]
        nxt = [z.subs(kk, kk + 1) for z in (v21, v32, v13, a21, a32, a13)]
        need(all(sp.expand(s_ - n_) == 0 for s_, n_ in zip(step, nxt)), "AFF step invariance", f)
        print("  chain %s: v, a affine in q, invariant under the forest step [proved]" % (f,))
        pats = defaultdict(dict); tags = defaultdict(set)
        for k in ks:
            q = ch[k]; h0 = AW.place(q, (0, 0), (0, 0)); subs0 = AW.subs_of(h0); vs, as_ = AO.vi0(q)
            # SHAPE
            xs = [x for x, y in q.sq]; ys = [y for x, y in q.sq]
            need(len(q.sq) == k * k and max(xs) - min(xs) == k - 1 and max(ys) - min(ys) == k - 1, "SHAPE", f, k)
            for (s_, lab) in subs0:
                sx = [x for x, y in s_[3]]; sy = [y for x, y in s_[3]]; m = max(sx) - min(sx) + 1
                need(len(s_[3]) == m * m and max(sy) - min(sy) + 1 == m, "SHAPE sub", f, k, lab)
            def add(key, a, b, ok):
                X = (gs(a[1], b[1]), (a[2][0] - b[2][0], a[2][1] - b[2][1]))
                def blk(p):
                    xs_ = [x for x, y in p[3]]; ys_ = [y for x, y in p[3]]
                    return (min(xs_) - min(x for x, y in b[3]), max(xs_) - min(x for x, y in b[3]), min(ys_) - min(y for x, y in b[3]), max(ys_) - min(y for x, y in b[3]))
                c = a[4] & b[4]
                pats[key][k] = (X, ok, len(c), COMPAT(a, b) if c else True, blk(a), blk(b))
            for i in range(3):
                for sg in (1, -1):
                    h = AW.place(q, gk(sg, gi(vs[i])), gk(sg, mi(as_[i])))
                    for (s_, lab) in AW.subs_of(h):
                        r = rel(s_, h0); key = ("R", i, sg, lab, role(s_[0], k))
                        add(key, s_, h0, "S" in r and s_[0][0] < q.C[0]); tags[key].add(tuple(sorted(r)))
            for i in range(3):
                Ci = q.P[i]
                if Ci[0] == 0: continue
                Pi = get(Ci); sv = ga(vs[i], gi(vs[i])); sa = ga(as_[i], mi(as_[i]))
                for s in range(4):
                    dv, da = sv, sa
                    for _ in range(s): dv = gi(dv); da = mi(da)
                    tt = gs(ga(q.D, dv), Pi.D); t = (tt[0] // 2, tt[1] // 2)
                    Sh = (q.S[0] + Fr(da[0], 2), q.S[1] + Fr(da[1], 2)); al = (int(Sh[0] - Pi.S[0]), int(Sh[1] - Pi.S[1]))
                    h = AW.place(Pi, t, al)
                    for (s_, lab) in subs0:
                        r = rel(h, s_); key = ("S", role(Ci, k), i, s, lab, role(s_[0], k))
                        add(key, s_, h, bool(r & {"L*", "S", "L"})); tags[key].add(tuple(sorted(r)))
        st = Counter(); kmax = ks[-1]
        for key, d in pats.items():
            need(sorted(d) == ks, "pattern present at every q", f, key)
            # PAT: relative data and block intervals affine in q
            def affine_ok(getter):
                g0, g1 = getter(d[k0]), getter(d[k0 + 1])
                return all(getter(d[k]) == tuple(Fr(x0) + (k - k0) * (Fr(x1) - Fr(x0)) for x0, x1 in zip(g0, g1)) for k in ks)
            flatX = lambda e: tuple(Fr(c) for vv in e[0] for c in vv)
            need(affine_ok(flatX) and affine_ok(lambda e: tuple(Fr(c) for c in e[4] + e[5])), "PAT affine", f, key)
            meets = [k for k in ks if d[k][2] > 0]
            if all(d[k][1] for k in ks):
                st["REL at every q (=> identically, pigeonhole)"] += 1; continue
            def axgap(e, ax):
                a, b = e[4], e[5]; lo1, hi1 = (a[0], a[1]) if ax == 0 else (a[2], a[3]); lo2, hi2 = (b[0], b[1]) if ax == 0 else (b[2], b[3])
                return max(lo2 - hi1, lo1 - hi2)        # >= 2: separated on this axis; 1: adjacent; <= 0: overlapping
            if meets and all(axgap(d[k], 0) == 1 and axgap(d[k], 1) == 1 for k in ks):
                # diagonal (corner-only) contact at every q; the gaps are affine (PAT), equal to 1 on > 2 values, hence
                # constant: corner-only for every q. Harmless for otileR (REPORT 10.10: Def. 9.1 vacuous on one point).
                need(all(d[k][2] == 1 for k in ks), "corner pattern with != 1 common vertex", f, key)
                st["NOREL, corner-only (both axis gaps = 1) at every q => harmless"] += 1
                continue
            if meets:
                # must be unit-unit with constant data, compatible
                const = all(d[k][0] == d[k0][0] and d[k][4][0] - d[k][5][0] == d[k0][4][0] - d[k0][5][0] for k in ks)
                uu = key[-1].startswith("unit") and (key[0] == "S" and key[1].startswith("unit"))
                need(uu and const and all(d[k][3] for k in ks), "NOREL meeting pattern not unit-unit/constant/compatible", f, key)
                st["NOREL, unit-unit, constant, compatible (%s contact)" % ("edge" if d[k0][2] >= 2 else "corner")] += 1
                continue
            # SEP: never meets in range; show never meets for any q > kmax (exact block criterion)
            okS = False
            for ax in (0, 1):
                g = [axgap(d[k], ax) for k in ks]
                if g[-1] >= 2 and g[-1] - g[-2] >= 0: okS = True; break
            need(okS, "SEP", f, key)
            st["never meets: separated for every q (exact block criterion, affine gap non-decreasing)"] += okS
        for k_ in sorted(st): print("   chain %s:" % (f,), k_, st[k_])
    print("RESULT", "PASS" if not fail else "FAIL"); sys.exit(1 if fail else 0)

if __name__ == "__main__":
    main()
