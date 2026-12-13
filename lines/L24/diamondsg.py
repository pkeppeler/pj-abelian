r"""L24: SG's one-owner clause at Diamond CORNERS (x on dT_k with exactly one square of T_k, two exits), for every k >= 2.
Source: Annals Lemma 4.5 only (sec. 4 normalisation; transfer to the sec. 9-10 tile by FD-ID, LAP sec. 8.5).

Model. g_k on T_k = {max(|x1|, |x2-k|, |x1|+|x2-k|-1) <= k} is |x1|(|x1|-1)/2 - floor((x1-x2)^2/4); off T_k it is given by
ONE application of a translation rule of Lemma 4.5 (y = z + lam, z in T_k, lam one of the six vectors +-(0,-2k),
+-(k+1,k), +-(-k-1,k)); the rule index is recorded. Pieces of T_k (Lemma 4.6 / L23 krule2): D_lo = T_{k-1},
D_hi = T_{k-1} + (0,2), and four unit squares (lower-left corners (k-1,k), (k-1,k-1), (-k,k), (-k,k-1)). Each piece's
global extension is G_S(x) = f_S(x - t_S) + al.x + b with f_S = g_{k-1} (diamonds) or the unit odometer
x1(x1-1)/2 + zi x1 x2 of the parent (zi = 1 for the unit squares at (k-1,k) and (-k,k-1), 0 for the other two:
the mixed second difference of g_k on the square; the unit parents (1,1+2i) and (1,1)), (al, b) fitted on three points of S and
CHECKED on every point of S (this is "G_S = g on S"). The script checks that the pieces cover T_k and overlap
exactly in the twin tile T_{k-2} + (0,2) = D_lo ∩ D_hi (Annals' T_1^+ ∩ T_1^-), which is interior (so every corner has one owner).

Statement checked: at every corner x of T_k and each exit y (a neighbour of x outside T_k), the owner S of x's square
has G_S(y) = g_k(y).

Symbolic in k. Each check gets a key: (owner, side signs of x1 and x2-k, r = |x1| + |x2-k| - k, end flags
(|x1| - k and |x2-k| - k when within 3 of k, else 'gen'), exit direction, x1 mod 2, k mod 2, rule index for g_k(y),
rule index for f_S(y - t_S) and the signs of the first coordinates at which the closed form is evaluated). Within a key,
x and y are affine in (x1, k), every closed-form evaluation has a fixed sign of its |.| argument and a fixed parity of
its floor argument, so dev = G_S(y) - g_k(y) is a polynomial of total degree <= 2 in (x1, k) (rule terms a(k).z + b(k)
are bilinear / quadratic). On the sublattice x1 = 2m + e1, k = 2n + e2 it is a degree <= 2 polynomial in (m, n). It
vanishes identically if it vanishes on a 3x3 grid of (m, n) (2-D key) or, when x1 is an affine function of k in the
key (1-D key), on 3 values of n. The script finds such a grid in every key that occurs at some k > KMAX/2; keys occurring only at k <= KMAX/2 are small-k
special positions, all checked directly. Completeness of the key list beyond KMAX
is reported as the k at which the last new key first appears ([cert], not proved).
Usage: python3 diamondsg.py KMAX"""
import sys
from collections import Counter, defaultdict

def inT(k, x):
    a, b = abs(x[0]), abs(x[1] - k)
    return max(a, b, a + b - 1) <= k

def gT(x):
    d = x[0] - x[1]
    return abs(x[0]) * (abs(x[0]) - 1) // 2 - (d * d) // 4

def rules(k):
    return [((0, -2 * k), (-k, k - 1), -k * (k - 2)), ((k + 1, k), (k, 1), k * (k + 1) // 2),
            ((-k - 1, k), (0, -k), -k * (k + 1) // 2)]

def g(k, y):
    """returns (value, rule index, sign of z1, parity of z1 - z2) for the closed-form evaluation point z."""
    sg = lambda z: (z[0] > 0) - (z[0] < 0)
    if inT(k, y): return gT(y), -1, sg(y), (y[0] - y[1]) % 2
    for i, (v, a, b) in enumerate(rules(k)):
        z = (y[0] - v[0], y[1] - v[1])                       # y = z + v
        if inT(k, z): return gT(z) + a[0] * z[0] + a[1] * z[1] + b, 2 * i, sg(z), (z[0] - z[1]) % 2
        z = (y[0] + v[0], y[1] + v[1])                       # y = z - v:  g(z) = g(y) + a.y + b
        if inT(k, z): return gT(z) - a[0] * y[0] - a[1] * y[1] - b, 2 * i + 1, sg(z), (z[0] - z[1]) % 2
    raise RuntimeError(("no single rule reaches T_k", k, y))

def V4(s): return [(s[0], s[1]), (s[0] + 1, s[1]), (s[0], s[1] + 1), (s[0] + 1, s[1] + 1)]

def sqset(k): return {(a, b) for a in range(-k - 1, k + 1) for b in range(-2, 2 * k + 2) if all(inT(k, v) for v in V4((a, b)))}

def pieces(k):
    out = []
    lo = sqset(k - 1)
    for name, t in (("Dlo", (0, 0)), ("Dhi", (0, 2))):
        sq = {(a + t[0], b + t[1]) for (a, b) in lo}
        f = lambda w, k=k: g(k - 1, w)
        out.append((name, sq, f, t))
    for c, zi in (((k - 1, k), 1), ((k - 1, k - 1), 0), ((-k, k), 0), ((-k, k - 1), 1)):
        f = lambda w, zi=zi: (w[0] * (w[0] - 1) // 2 + zi * w[0] * w[1], 0, 0, 0)
        out.append(("U(%s,%s)" % ("+" if c[0] > 0 else "-", c[1] - k), {c}, f, (0, 0)))
    res = []
    for (name, sq, f, t) in out:
        pts = sorted({v for s in sq for v in V4(s)})
        base = lambda x, f=f, t=t: f((x[0] - t[0], x[1] - t[1]))
        p0, p1, p2 = pts[0], next(p for p in pts if p[1] == pts[0][1] + 1 and p[0] == pts[0][0]), next(p for p in pts if p[0] == pts[0][0] + 1 and p[1] == pts[0][1])
        r = lambda p: gT(p) - base(p)[0]
        al = (r(p2) - r(p0), r(p1) - r(p0)); b = r(p0) - al[0] * p0[0] - al[1] * p0[1]
        G = lambda x, base=base, al=al, b=b: (base(x)[0] + al[0] * x[0] + al[1] * x[1] + b,) + tuple(base(x)[1:])
        ok = all(G(p)[0] == gT(p) for p in pts)
        res.append((name, sq, G, ok))
    return res

def main():
    KMAX = int(sys.argv[1])
    st = Counter(); cells = defaultdict(dict); fails = []; first = {}
    for k in range(2, KMAX + 1):
        P = pieces(k); Tsq = sqset(k)
        for (n, sq, G, ok) in P:
            if not ok: fails.append(("G_S != g on S", k, n))
        cov = Counter(s for (_, sq, _, _) in P for s in sq)
        twin = {(a, b + 2) for (a, b) in sqset(k - 2)} if k >= 3 else set()
        if set(cov) != Tsq or {s for s, v in cov.items() if v > 1} != twin or max(cov.values()) > 2:
            fails.append(("pieces do not cover T_k, overlapping exactly in the twin tile T_{k-2} + (0,2)", k))
        verts = {v for s in Tsq for v in V4(s)}
        for x in verts:
            mine = [s for s in ((x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)) if s in Tsq]
            if len(mine) != 1: continue
            (n, sq, G, _), = [p for p in P if mine[0] in p[1]]
            for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                y = (x[0] + d[0], x[1] + d[1])
                if y in verts: continue
                gy = g(k, y); Gy = G(y); dev = Gy[0] - gy[0]
                st["dev = %d" % dev] += 1
                if dev: fails.append(("SG one-owner corner", k, x, n, y, dev))
                a1, a2 = abs(x[0]), abs(x[1] - k)
                end = lambda a: a - k if a >= k - 3 else "gen"
                key = (n, (x[0] > 0) - (x[0] < 0), (x[1] > k) - (x[1] < k), a1 + a2 - k, end(a1), end(a2), d,
                       x[0] % 2, k % 2, gy[1:], Gy[1:])
                cells[key].setdefault(k, set()).add(x[0])
                first.setdefault(key, k)
    # grid test per key
    nd = Counter(); bad = []; early = []
    for key, d in cells.items():
        ks = sorted(d); e1, e2 = key[7], key[8]
        line = all(len(v) == 1 for v in d.values())
        if line:
            # x1 must be affine in k on the key (check on all k), and >= 3 values of n
            if len(ks) >= 2:
                k0, k1 = ks[0], ks[1]; s = (next(iter(d[k1])) - next(iter(d[k0]))) / (k1 - k0)
                aff = all(next(iter(d[kk])) - next(iter(d[k0])) == s * (kk - k0) for kk in ks)
            else: aff = False
            ok = aff and len(ks) >= 3; nd["1-D keys"] += 1
        else:
            pts = {((x1 - e1) // 2, (kk - e2) // 2) for kk, xs in d.items() for x1 in xs}
            ok = any(all((m + i, n + j) in pts for i in range(3) for j in range(3)) for (m, n) in pts); nd["2-D keys"] += 1
        if not ok and ks[-1] <= KMAX // 2: nd["keys seen only at k <= %d (checked, no grid needed for k > KMAX/2)" % (KMAX // 2)] += 1; early.append((key, ks)); continue
        if not ok: bad.append((key, {kk: sorted(v) for kk, v in d.items()}))
    print("checks:", dict(st))
    print("keys:", len(cells), dict(nd), " last new key first appears at k =", max(first.values()))
    for e in bad[:10]: print("  key without an interpolation grid:", e)
    print("keys without grid:", len(bad), "; early keys' last k:", max([ks[-1] for _, ks in early], default=None))
    print("failures:", len(fails), fails[:5])
    print("RESULT", "PASS" if not fails and not bad else "FAIL", " KMAX =", KMAX)

if __name__ == "__main__":
    main()
