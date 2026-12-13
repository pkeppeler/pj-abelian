"""R14 sec. 11: independent check of L24 LAP 8.5 (SG one-owner clause at Diamond corners), from Annals Lemma 4.5 only.
Imports nothing from lines/.
  - g_k: closed form on T_k; off T_k by reducing y with the lattice of the three Lemma 4.5 rules (any number of steps,
    greedy towards T_k), so the "one rule suffices" premise of diamondsg.py is TESTED, not assumed (ONE-RULE count).
  - pieces of T_k: D_lo = T_{k-1}, D_hi = T_{k-1} + (0,2), four unit squares, as in L24; their global extensions
    G_S = f_S(. - t_S) + affine, affine part fitted on a DIFFERENT triple of points than L24 and checked on all of S.
  - corners x of T_k (one square of T_k at x), exits y; dev = G_S(y) - g_k(y).
  - keys: L24's key definition re-implemented (owner, signs, r, end flags, exit, parities, rule data of both
    evaluations). Reports the number of keys, the k at which each first appears, and the last new key.
  - POLY: within each key (and parity class), the VALUES G_S(y), g_k(y), and the fitted affine data of the owner, as
    functions of (x1, k), are each fitted by one polynomial of total degree <= 2 on all of the key's points.
    This is the structural premise of the interpolation argument (dev polynomial on the key), tested on the values
    themselves rather than on dev = 0.
Usage: python3 -I r14_diamondsg.py KMAX [KLO REFKEYFILE]  (KEYCMP: keys realised at k >= KLO vs a reference list)"""
import sys
from fractions import Fraction as F
from collections import defaultdict, Counter

def inT(k, x):
    a, b = abs(x[0]), abs(x[1] - k)
    return max(a, b, a + b - 1) <= k
def gT(x):
    d = x[0] - x[1]
    return abs(x[0]) * (abs(x[0]) - 1) // 2 - (d * d) // 4
def rules(k):   # Annals Lemma 4.5 (l.760ff): g(x + v) = g(x) + a.x + b
    return [((0, -2 * k), (-k, k - 1), -k * (k - 2)), ((k + 1, k), (k, 1), k * (k + 1) // 2),
            ((-k - 1, k), (0, -k), -k * (k + 1) // 2)]
def dist(k, x):  # L-infinity-ish distance of x to T_k, for greedy reduction
    a, b = abs(x[0]), abs(x[1] - k)
    return max(0, a - k, b - k, a + b - 1 - k)
def g(k, y, cache):
    """value of g_k at y, number of rule steps used, and the rule index + sign/parity data of the first step."""
    if inT(k, y):
        return gT(y), 0, ("in", (y[0] > 0) - (y[0] < 0), (y[0] - y[1]) % 2)
    # first single-step rule in Lemma 4.5 order (y - v, then y + v, rule by rule): canonical tag, as in diamondsg
    for i, (v, a, b) in enumerate(rules(k)):
        for s in (1, -1):
            z = (y[0] - s * v[0], y[1] - s * v[1])
            if inT(k, z):
                val = gT(z) + a[0] * z[0] + a[1] * z[1] + b if s == 1 else gT(z) - a[0] * y[0] - a[1] * y[1] - b
                return val, 1, (2 * i + (0 if s == 1 else 1), (z[0] > 0) - (z[0] < 0), (z[0] - z[1]) % 2)
    best = None
    for i, (v, a, b) in enumerate(rules(k)):
        for s in (1, -1):
            z = (y[0] - s * v[0], y[1] - s * v[1])
            if best is None or dist(k, z) < dist(k, best[0]): best = (z, i, s)
    z, i, s = best
    if dist(k, z) >= dist(k, y): raise RuntimeError("greedy reduction stuck")
    v, a, b = rules(k)[i]
    gz, n, info = g(k, z, cache)
    if s == 1: val = gz + a[0] * z[0] + a[1] * z[1] + b         # y = z + v
    else: val = gz - a[0] * y[0] - a[1] * y[1] - b              # y = z - v
    tag = (2 * i + (0 if s == 1 else 1), (z[0] > 0) - (z[0] < 0), (z[0] - z[1]) % 2) if n == 0 else ("multi",)
    return val, n + 1, tag

def V4(s): return [(s[0], s[1]), (s[0] + 1, s[1]), (s[0], s[1] + 1), (s[0] + 1, s[1] + 1)]
def sqset(k):
    return {(a, b) for a in range(-k - 1, k + 1) for b in range(-2, 2 * k + 2) if all(inT(k, v) for v in V4((a, b)))}

def pieces(k):
    lo = sqset(k - 1); out = []
    for name, t in (("Dlo", (0, 0)), ("Dhi", (0, 2))):
        out.append((name, {(a + t[0], b + t[1]) for (a, b) in lo}, ("D", t)))
    for c, beta in (((k - 1, k), 1), ((k - 1, k - 1), 0), ((-k, k), 0), ((-k, k - 1), 1)):
        out.append(("U(%s,%s)" % ("+" if c[0] > 0 else "-", c[1] - k), {c}, ("U", beta)))
    res = []
    for name, sq, (typ, par) in out:
        if typ == "D":
            t = par; base = lambda x, t=t: g(k - 1, (x[0] - t[0], x[1] - t[1]), None)
        else:
            beta = par; base = lambda x, beta=beta: (x[0] * (x[0] - 1) // 2 + beta * x[0] * x[1], 0, ("unit",))
        pts = sorted({v for s in sq for v in V4(s)}, key=lambda p: (-p[1], -p[0]))      # different triple than L24
        p0 = pts[0]; p1 = (p0[0] - 1, p0[1]); p2 = (p0[0], p0[1] - 1)
        if p1 not in pts or p2 not in pts:
            p1 = next(p for p in pts if p[1] == p0[1] and p[0] != p0[0]); p2 = next(p for p in pts if p[1] != p0[1] and p[0] == p0[0])
        r = lambda p: gT(p) - base(p)[0]
        al = (F(r(p1) - r(p0), p1[0] - p0[0]), F(r(p2) - r(p0), p2[1] - p0[1]))
        b0 = r(p0) - al[0] * p0[0] - al[1] * p0[1]
        G = lambda x, base=base, al=al, b0=b0: base(x)[0] + al[0] * x[0] + al[1] * x[1] + b0
        ok = all(G(p) == gT(p) for p in pts)
        res.append((name, sq, G, ok, (al, b0), base))
    return res

def polyfit_ok(samples):
    """samples: list of ((u, w), value). Is there ONE polynomial of total degree <= 2 in (u, w) through all of them?"""
    mons = lambda u, w: [F(1), F(u), F(w), F(u * u), F(u * w), F(w * w)]
    rows = [mons(u, w) + [F(val)] for (u, w), val in samples]
    # gaussian elimination: consistent iff rank(A) == rank([A|b])
    A = [r[:] for r in rows]; m = len(A); n = 6; rank = 0; piv_cols = []
    for c in range(n + 1):
        p = next((i for i in range(rank, m) if A[i][c] != 0), None)
        if p is None: continue
        if c == n: return False
        A[rank], A[p] = A[p], A[rank]
        for i in range(m):
            if i != rank and A[i][c] != 0:
                f = A[i][c] / A[rank][c]; A[i] = [x - f * y for x, y in zip(A[i], A[rank])]
        rank += 1
    return True

def main():
    KMAX = int(sys.argv[1])
    st = Counter(); fails = []; first = {}; samples = defaultdict(list); multi = 0
    for k in range(2, KMAX + 1):
        P = pieces(k); Tsq = sqset(k)
        for (n, sq, G, ok, _, _) in P:
            if not ok: fails.append(("G_S != g on S", k, n))
        cov = Counter(s for p in P for s in p[1])
        twin = {(a, b + 2) for (a, b) in sqset(k - 2)} if k >= 3 else set()
        if set(cov) != Tsq or {s for s, v in cov.items() if v > 1} != twin: fails.append(("cover/twin", k))
        verts = {v for s in Tsq for v in V4(s)}
        for x in verts:
            mine = [s for s in ((x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)) if s in Tsq]
            if len(mine) != 1: continue
            owners = [p for p in P if mine[0] in p[1]]
            if len(owners) != 1: fails.append(("corner with 2 owners", k, x)); continue
            n, sq, G, _, (al, b0), base = owners[0]
            for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                y = (x[0] + d[0], x[1] + d[1])
                if y in verts: continue
                gy = g(k, y, None); By = base(y); Gy = G(y); dev = Gy - gy[0]
                st["checks"] += 1; st["dev=%s" % dev] += 1
                if gy[1] > 1 or (By[1] > 1 if len(By) > 1 else False): multi += 1
                if dev != 0: fails.append(("dev", k, x, y, dev))
                a1, a2 = abs(x[0]), abs(x[1] - k)
                end = lambda a: a - k if a >= k - 3 else "gen"
                key = (n, (x[0] > 0) - (x[0] < 0), (x[1] > k) - (x[1] < k), a1 + a2 - k, end(a1), end(a2), d,
                       x[0] % 2, k % 2, gy[2], By[2])
                first.setdefault(key, k)
                samples[key].append(((x[0], k), Gy, gy[0], al, b0))
    # POLY test per key: values G_S(y), g_k(y) and the owner's affine data as polynomials of degree <= 2 in (x1, k)
    pk = Counter(); badpoly = []
    for key, sm in samples.items():
        e1, e2 = key[7], key[8]
        conv = lambda xk: ((xk[0] - e1) // 2, (xk[1] - e2) // 2)
        okG = polyfit_ok([(conv(xk), Gy) for xk, Gy, _, _, _ in sm])
        okg = polyfit_ok([(conv(xk), gy) for xk, _, gy, _, _ in sm])
        oka = all(polyfit_ok([(conv(xk), al[c]) for xk, _, _, al, _ in sm]) for c in (0, 1)) and polyfit_ok([(conv(xk), b0) for xk, _, _, _, b0 in sm])
        kspan = sorted({xk[1] for xk, *_ in sm})
        tag = "ok" if okG and okg and oka else "NOT one polynomial"
        pk[(tag, "k-range>=3" if len(kspan) >= 3 else "few k")] += 1
        if tag != "ok": badpoly.append((key, kspan[:6], len(sm), okG, okg, oka))
    ks_first = sorted(first.values())
    if len(sys.argv) > 2:
        lo = int(sys.argv[2]); conv = lambda t: (0, 0, 0) if t == ("unit",) else t
        mine = {key[:10] + (conv(key[10]),) for key in samples if any(xk[1] >= lo for xk, *_ in samples[key])}
        ref = set(eval(open(sys.argv[3]).read()))
        print(f"KEYCMP keys realised at k >= {lo}: mine {len(mine)}, L24 non-early list {len(ref)}, equal: {mine == ref}; "
              f"mine-ref {len(mine - ref)}, ref-mine {len(ref - mine)}")
    print(f"KMAX = {KMAX}: checks {st['checks']}, dev values {dict((k_, v) for k_, v in st.items() if k_.startswith('dev'))}")
    print(f"keys: {len(first)}; last new key first appears at k = {max(ks_first)}; keys first seen at k > 11: {sum(1 for v in ks_first if v > 11)}")
    print(f"multi-step reductions needed (one rule not enough): {multi}")
    print("POLY per key:", dict(pk))
    for b in badpoly[:8]: print("  key not one polynomial:", b)
    print("failures:", len(fails), fails[:5])
    print("RESULT", "PASS" if not fails else "FAIL")

if __name__ == "__main__":
    main()
