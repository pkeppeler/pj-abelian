"""Referee 12: independent machine check of the L24 sec. 6 reduction and the L21 Mass Lemma bookkeeping.

Tiles: analysis/referee_8/ref8_tiles.py (build only: canonical tiles, subtile shifts).  Nothing else is imported from
the project: the pattern recursion, the odometer, the alignment and every check below are written here.

Odometer (own code): for C = (c, w) with c > 1, A = A_C = (1/2c)[[1+Re w, Im w],[Im w, 1-Re w]],
Lambda = Z v10 + Z v20 (v_i0 = v_ik - i v_ji, Annals (5.1b)).  f(x) = ceil(q_A(x) + b.x) with q_A(v) + b.v in Z on
Lambda, so Lap f is Lambda-periodic; g = f + psi with psi >= 0 Lambda-periodic, found by toppling (a site with
Lap g > 1 fires: psi += 1 there).  The aligned odometer is G_C(x) = g(x + t), t chosen so that Lap G_C = 1 on dT_C
and Lap G_C(x) = Lap G_{C_S}(x - sh) at points interior to subtiles (no use of the Lemma 10.3 formula).

Per circle C (1 < c <= K):
  S1  sum over one period of Lap g = 1                       (holds by construction: toppling conserves the sum)
  R   restriction: for every non-degenerate subtile S (circle C_S, shift sh), G_C - G_{C_S}(. - sh) is affine with
      integer gradient on foot(S)                             (Annals sec. 9; used for the interior-to-subtile values)
  W   Lap G_C = 1 on dT_C                                     (Theorem W, certified)
  I   x interior to a subtile S: Lap G_C(x) = Lap G_{C_S}(x - sh)
  K2  k(x) = 2, x != cent: Lap G_C(x) = 1
  U   the unknown set U = {k >= 3} u ({cent} if cent is a vertex of W):
        bookkeeping   sum_U Lap G_C = 1 - #(dT classes) - #K2 - sum_I Lap G_C  ( = sum_U P; = 0 for generic C)
        direct        sum_U Lap G_C = 0, and each value = 3 - k - 1[cent]
  M   Mass Lemma: P (own recursion: 1 on dT, 3-k-1[cent] at k >= 2, parent pattern inside subtiles, a conflict on
      overlaps is an error) sums to 1 over a period; junction count sum_W (k-2) = n - 2; cent in W iff c4 = 0
  E   GR-equivalence edge case: adjacent x, y both in foot(S) with no square of S along the edge xy (count)
Usage: python3 -I ref12_check.py K [--fd-detail]
"""
import sys, os, time
from fractions import Fraction as Fr
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "referee_8"))
import ref8_tiles as R8

N4 = ((1, 0), (0, 1), (-1, 0), (0, -1))
def add(a, b): return (a[0] + b[0], a[1] + b[1])
def sub(a, b): return (a[0] - b[0], a[1] - b[1])
def mi(a): return (-a[1], a[0])              # multiplication by i

def sqfoot(S):  # vertex set
    return {(q[0] + a, q[1] + b) for q in S for a in (0, 1) for b in (0, 1)}
def sq_at(x):   # lower-left corners of the 4 squares at vertex x: NE, NW, SW, SE
    return [x, (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
def interior(S):
    return {x for x in sqfoot(S) if all(s in S for s in sq_at(x))}

class Circ:
    pass

def lattice(quad):
    _, P1, P2, P3, v21, v32, v13 = quad
    return sub(v13, mi(v21)), sub(v21, mi(v32)), sub(v32, mi(v13))

def make_odometer(C, quad):
    c, w = C
    A = ((Fr(1 + w[0], 2 * c), Fr(w[1], 2 * c)), (Fr(w[1], 2 * c), Fr(1 - w[0], 2 * c)))
    assert A[0][0] + A[1][1] == Fr(1, c)
    v10, v20, v30 = lattice(quad)
    D = v10[0] * v20[1] - v10[1] * v20[0]
    assert abs(D) == c, ("index", C, D)
    for v in (v10, v20, v30):     # (ai0vi0): A v integral
        assert all((A[r][0] * v[0] + A[r][1] * v[1]).denominator == 1 for r in (0, 1))
    def key(x):
        return ((x[0] * v20[1] - x[1] * v20[0]) % D, (v10[0] * x[1] - v10[1] * x[0]) % D)
    def q(x): return (A[0][0] * x[0] * x[0] + 2 * A[0][1] * x[0] * x[1] + A[1][1] * x[1] * x[1]) / 2
    r1, r2 = -q(v10), -q(v20)
    b = (Fr(r1 * v20[1] - r2 * v10[1], D), Fr(v10[0] * r2 - v20[0] * r1, D))
    assert q(v10) + b[0] * v10[0] + b[1] * v10[1] == 0 and q(v20) + b[0] * v20[0] + b[1] * v20[1] == 0
    # transversal of Z^2 / Lambda: walk
    reps = {}; todo = [(0, 0)]
    while todo:
        x = todo.pop(); k = key(x)
        if k in reps: continue
        reps[k] = x
        for e in N4: todo.append(add(x, e))
    assert len(reps) == c
    keys = list(reps); idx = {k: i for i, k in enumerate(keys)}
    nbr = [[idx[key(add(reps[k], e))] for e in N4] for k in keys]
    for shift in range(0, 8):
        cst = Fr(shift, 8)
        def f(x, cst=cst):
            y = q(x) + b[0] * x[0] + b[1] * x[1] + cst
            return -((-y.numerator) // y.denominator)
        s = [sum(f(add(reps[k], e)) for e in N4) - 4 * f(reps[k]) for k in keys]
        y0 = add(reps[keys[0]], v10)
        assert sum(f(add(y0, e)) for e in N4) - 4 * f(y0) == s[0]
        psi = [0] * c; stack = [i for i in range(c) if s[i] > 1]; it = 0; ok = True
        while stack:
            i = stack.pop()
            if s[i] <= 1: continue
            n = (s[i] - 1 + 3) // 4
            s[i] -= 4 * n; psi[i] += n; it += n
            for j in nbr[i]:
                s[j] += n
                if s[j] > 1: stack.append(j)
            if it > 20 * c * c + 1000: ok = False; break
        if ok:
            assert max(s) <= 1
            def g(x, f=f): return f(x) + psi[idx[key(x)]]
            return g, s, key, keys, idx, (v10, v20, v30)
    raise RuntimeError(("no stabilisation", C))

def lap(g, x): return sum(g(add(x, e)) for e in N4) - 4 * g(x)

def main():
    K = int(sys.argv[1]); t0 = time.time()
    quads, tiles, get = R8.build(K)
    order = sorted(tiles, key=lambda C: (C[0], C[1]))
    info = {}      # C -> Circ with G (aligned odometer), S (squares), lapG dict on foot+, P dict
    st = Counter(); fails = []
    # unit circles
    def unit(C):
        u = Circ(); u.c = 1; u.S = frozenset([(0, 0)])
        z = (C[1][0] - 1, C[1][1])     # w = 1 + 2z
        assert z[0] % 2 == 0 and z[1] % 2 == 0
        r, m = z[0] // 2, z[1] // 2
        u.G = lambda x, r=r, m=m: (1 + r) * x[0] * (x[0] - 1) // 2 - r * x[1] * (x[1] - 1) // 2 + m * x[0] * x[1]
        u.lapG = lambda x: 1
        u.P = lambda x: 1
        return u
    def circ(C):
        if C[0] == 1: return unit(C)
        return info[C]
    for C in order:
        T = tiles[C]; c = C[0]; quad = quads[C]
        S = T.S; F = sqfoot(S); I = interior(S); B = F - I
        cen2 = T.cen2; cent = (cen2[0] // 2, cen2[1] // 2) if cen2[0] % 2 == 0 and cen2[1] % 2 == 0 else None
        subs = []
        for (P, sh, pt) in T.subs:
            if sh is None: continue
            p = circ(P)
            Ss = frozenset(add(q_, sh) for q_ in p.S)
            subs.append((P, sh, p, Ss, sqfoot(Ss), interior(Ss)))
        n = len(subs)
        fd = any(P[0] == 0 for P in (quad[1], quad[2], quad[3])) or sum(1 for P in (quad[1], quad[2], quad[3]) if P[0] == 1) >= 2
        c4 = 2 * (quad[1][0] + quad[2][0] + quad[3][0]) - c
        # ---- combinatorics: k, W, P (own recursion)
        kk = {x: sum(1 for s_ in subs if x in s_[4] and x not in s_[5]) for x in I}
        inS = {x: [s_ for s_ in subs if x in s_[5]] for x in I}
        Wset = [x for x in I if not inS[x]]
        for x in I:
            if inS[x]: assert kk[x] <= 1, ("interior point with k>=2", C, x)
            else: assert kk[x] >= 2, ("W point with k<2", C, x)
        Pv = {}
        for x in B: Pv[x] = 1
        for x in Wset: Pv[x] = 3 - kk[x] - (1 if x == cent else 0)
        for x in I:
            if inS[x]:
                vals = {s_[2].P(sub(x, s_[1])) for s_ in inS[x]}
                if len(vals) != 1: fails.append(("P conflict on overlap", C, x, vals))
                Pv[x] = vals.pop()
        # dT classes, period sum of P
        st["circles"] += 1; st["fd" if fd else "gen"] += 1
        # ---- odometer and alignment
        g, s, key, keys, idx, (v10, v20, v30) = make_odometer(C, quad)
        st["S1 period sum Lap g = 1"] += (sum(s) == 1)
        if sum(s) != 1: fails.append(("S1", C))
        lapc = {k: s[i] for i, k in enumerate(keys)}
        bkeys = {key(x) for x in B}
        nb = len(bkeys)
        Psum = len(bkeys) + sum(Pv[x] for x in I)
        assert len(bkeys) + len(I) == c and len({key(x) for x in I}) == len(I) and not ({key(x) for x in I} & bkeys)
        if Psum != 1: fails.append(("M period sum of P", C, Psum))
        else: st["M period sum P = 1"] += 1
        # alignment: t with Lap g(x+t) = 1 on B and = parent value at interior-to-subtile points
        # enumerate translations t over a transversal: t = vertex classes; use the walk from make_odometer
        Tset = set(); todo = [(0, 0)]; trans = []
        while todo:
            t = todo.pop(); kt = key(t)
            if kt in Tset: continue
            Tset.add(kt); trans.append(t)
            for e in N4: todo.append(add(t, e))
        good = []
        for t in trans:
            if all(lapc[key(add(x, t))] == 1 for x in B):
                okI = True
                for x in I:
                    if inS[x]:
                        s_ = inS[x][0]
                        if lapc[key(add(x, t))] != s_[2].lapG(sub(x, s_[1])): okI = False; break
                if okI: good.append(t)
        if not good:
            fails.append(("no alignment", C)); continue
        st["alignments unique" if len(good) == 1 else "alignments multiple"] += 1
        t = good[0]
        Gc = lambda x, t=t, g=g: g(add(x, t))
        lapG = lambda x, t=t, lapc=lapc, key=key: lapc[key(add(x, t))]
        # R: restriction affine with integer gradient on each subtile footprint
        for (P, sh, p, Ss, Fs, Is) in subs:
            pts = sorted(Fs)
            dlt = {x: Gc(x) - p.G(sub(x, sh)) for x in pts}
            x0 = min(pts)
            # gradient from two unit steps inside Fs
            a1 = a2 = None
            for x in pts:
                if add(x, (1, 0)) in Fs and a1 is None: a1 = dlt[add(x, (1, 0))] - dlt[x]; xa = x
                if add(x, (0, 1)) in Fs and a2 is None: a2 = dlt[add(x, (0, 1))] - dlt[x]; xb = x
            b0 = dlt[x0] - a1 * x0[0] - a2 * x0[1]
            if all(dlt[x] == a1 * x[0] + a2 * x[1] + b0 for x in pts): st["R restriction affine"] += 1
            else: fails.append(("R", C, P, sh))
        # W, I, K2, U
        if all(lapG(x) == 1 for x in B): st["W Lap=1 on dT"] += 1
        else: fails.append(("W", C))
        sumI = 0; nK2 = 0; U = []
        for x in I:
            if inS[x]:
                s_ = inS[x][0]; v = lapG(x)
                if v != s_[2].lapG(sub(x, s_[1])): fails.append(("I", C, x))
                if len(inS[x]) == 2 and v != inS[x][1][2].lapG(sub(x, inS[x][1][1])): fails.append(("I overlap", C, x))
                sumI += v
            elif kk[x] == 2 and x != cent:
                nK2 += 1
                if lapG(x) != 1: fails.append(("K2", C, x, lapG(x)))
            else:
                U.append(x)
        book = 1 - nb - nK2 - sumI
        direct = sum(lapG(x) for x in U)
        kU = Counter((kk[x], x == cent) for x in U)
        PU = sum(3 - kk[x] - (1 if x == cent else 0) for x in U)
        if book == direct == PU: st["U bookkeeping sum_U Lap = sum_U P (from the other values)"] += 1
        else: fails.append(("U sum", C, book, direct, PU))
        if not fd:
            if book == 0: st["U gen: sum_U Lap = 0"] += 1
            else: fails.append(("U gen sum != 0", C, book))
        if all(lapG(x) == 3 - kk[x] - (1 if x == cent else 0) for x in U): st["U values = 3-k-1[cent]"] += 1
        else: fails.append(("U values", C, [(x, kk[x], lapG(x)) for x in U]))
        tag = "fd" if fd else "gen"
        st[f"{tag} U-shape {tuple(sorted(kU.items()))}"] += 1
        # M: junction count and centre
        J = sum(kk[x] - 2 for x in Wset)
        if J == n - 2: st["M junction sum_W(k-2) = n-2"] += 1
        else: fails.append(("J", C, J, n))
        cinW = cent is not None and cent in Wset
        if fd: st[f"fd centre in W={cinW} c4={c4}"] += 1
        elif cinW == (c4 == 0): st["M gen: cent in W iff c4 = 0"] += 1
        else: fails.append(("centre", C, c4, cinW))
        # E: edges between foot vertices not carried by a square of S
        for (P, sh, p, Ss, Fs, Is) in subs:
            for x in Fs:
                for e in ((1, 0), (0, 1)):
                    y = add(x, e)
                    if y in Fs:
                        sqs = [x, (x[0], x[1] - 1)] if e == (1, 0) else [x, (x[0] - 1, x[1])]
                        st["E subtile foot edges checked"] += 1
                        if not any(q_ in Ss for q_ in sqs): fails.append(("E uncarried edge", C, P, x, y))
        # store
        o = Circ(); o.c = c; o.S = S; o.G = Gc; o.lapG = lapG
        # P extended periodically by class
        Pk = {}
        for x, v in Pv.items(): Pk.setdefault(key(x), v)
        o.P = lambda x, Pk=Pk, key=key: Pk[key(x)]
        # sanity: P(x) == Lap G(x) everywhere on foot (consistency of my P with the odometer)
        if all(Pv[x] == lapG(x) for x in F): st["P == Lap G_C on foot(T_C)"] += 1
        else: fails.append(("P != LapG", C))
        info[C] = o
    print(f"ref12_check.py K = {K}: {st['circles']} circles (generic {st['gen']}, FD {st['fd']})")
    for k in sorted(st): print(f"  {k}: {st[k]}")
    print("failures:", len(fails))
    for f_ in fails[:40]: print("  ", f_)
    print("RESULT:", "PASS" if not fails else "FAIL", f"time {time.time() - t0:.1f}s")

if __name__ == "__main__":
    main()
