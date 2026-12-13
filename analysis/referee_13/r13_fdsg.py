"""Referee 13, item 1: independent check of Theorem FD-SG (LAP.md sec. 8.5) and of the one-owner clause of SG at
Ford/Diamond tiles, in the Annals sec. 4 normalisation. Written from scratch: no project code imported.
Inputs (the project's reading of Annals Lemmas 4.1, 4.5, as recorded in lines/L23/annals_fd.py and REPORT.md sec. 9):
 Ford p/q (q >= 2, reduced, 0 < p < q): T = [0,q]^2; g = ceil(p x1 x2 / q) on [0,q]^2 minus [2,q-2]^2;
   rules g(x+v) = g(x) + a.x + b for (v,a,b) = ((0,-q),(-p,0),0), ((q,q1),(p1,p),q1 p), ((-q,q2),(p2,-p),-q p2);
   parents p1 q - q1 p = 1, p2 q - q2 p = -1, q = q1 + q2; q = 1: g = x1(x1-1)/2 + p x1 x2.
   E1 = [0,q1]^2: g_{p1q1}(x);  E2 = [q2,q]^2: g_{p1q1}(x-(q2,q2)) + p2(x1+x2) - p2 q2 + 1;
   E3 = [q1,q]x[0,q2]: g_{p2q2}(x-(q1,0)) + p1 x2;  E4 = [0,q2]x[q1,q]: g_{p2q2}(x-(0,q1)) + p1 x1.
 Diamond k >= 2: T_k = {max(|x1|, |x2-k|, |x1|+|x2-k|-1) <= k}; g_k = |x1|(|x1|-1)/2 - floor((x1-x2)^2/4) on T_k;
   rules ((0,-2k),(-k,k-1),-k(k-2)), ((k+1,k),(k,1),k(k+1)/2), ((-k-1,k),(0,-k),-k(k+1)/2);
   pieces: T_{k-1} (offset 0, G = g_{k-1}), T_{k-1}+(0,2) (G = g_{k-1}(x-(0,2)) + x1 - x2 + 1), and four unit squares,
   G_U = x1(x1-1)/2 + beta x1 x2 + affine fitted on the square (Hessian of the unit parents (1,1), (1,1+2i)).
Checks, exact integers: (a) rule consistency on a band; (b) the closed forms B, L, U, R of LAP 8.5 for all t;
 (c) each G_piece = g on the piece's vertices (placement sanity); (d) at every x in dT, every subtile owning a square
 of T at x, every exit y in N(x)\\T: dev = G_S(y) - g(y), tabulated by (kind, one-owner/split, side/corner).
Usage: python3 r13_fdsg.py QMAX KMAX"""
import sys
from math import gcd
from collections import Counter, defaultdict

def cdiv(a, b): return -((-a) // b)
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
def add(x, v): return (x[0] + v[0], x[1] + v[1])
def dot(a, x): return a[0] * x[0] + a[1] * x[1]

class Fail(Exception): pass
def need(c, *m):
    if not c: raise Fail(m)

def band_extend(base, rules, inwin):
    """base: dict of known values; rules: list (v,a,b) meaning g(x+v) = g(x) + a.x + b (inverses added here).
    One BFS closure restricted to inwin; every value derived twice is checked."""
    allr = []
    for (v, a, b) in rules:
        allr.append((v, a, b))
        allr.append(((-v[0], -v[1]), (-a[0], -a[1]), dot(a, v) - b))   # g(x-v) = g(x) - a.(x-v) - b
    g = dict(base); todo = list(base)
    while todo:
        x = todo.pop()
        for (v, a, b) in allr:
            y = add(x, v)
            if not inwin(y): continue
            val = g[x] + dot(a, x) + b
            if y in g: need(g[y] == val, "rule inconsistency", y, g[y], val)
            else: g[y] = val; todo.append(y)
    return g

# ------------------------------------------------------------------ Ford
def fparents(p, q):
    q1 = (-pow(p, -1, q)) % q
    p1 = (1 + q1 * p) // q; need(p1 * q - q1 * p == 1)
    q2, p2 = q - q1, p - p1; need(p2 * q - q2 * p == -1)
    return (p1, q1), (p2, q2)

FB = {}
def ford_band(p, q):
    """g_pq on {x : dist_inf(x, [0,q]^2) <= 2} minus [2,q-2]^2 (q >= 2), as a function."""
    if q == 1:
        return lambda x: x[0] * (x[0] - 1) // 2 + p * x[0] * x[1]
    if (p, q) in FB: return FB[(p, q)]
    (p1, q1), (p2, q2) = fparents(p, q)
    def inner(x): return 2 <= x[0] <= q - 2 and 2 <= x[1] <= q - 2
    base = {(a, b): cdiv(p * a * b, q) for a in range(q + 1) for b in range(q + 1) if not inner((a, b))}
    rules = [((0, -q), (-p, 0), 0), ((q, q1), (p1, p), q1 * p), ((-q, q2), (p2, -p), -q * p2)]
    def inwin(x): return -2 <= x[0] <= q + 2 and -2 <= x[1] <= q + 2 and not inner(x)
    g = band_extend(base, rules, inwin)
    # A_pq v = a on the generators (A = (1/q^2)[[1, pq], [pq, 0]])
    for (v, a, b) in rules:
        need(v[0] + p * q * v[1] == a[0] * q * q and p * q * v[0] == a[1] * q * q, "a != A v", p, q, v)
    f = lambda x: g[x]
    FB[(p, q)] = f
    return f

def ford_case(p, q, st, tab):
    (p1, q1), (p2, q2) = fparents(p, q)
    g = ford_band(p, q); g1 = ford_band(p1, q1); g2 = ford_band(p2, q2)
    E = {1: ((0, q1), (0, q1), lambda x: g1(x)),
         2: ((q2, q), (q2, q), lambda x: g1((x[0] - q2, x[1] - q2)) + p2 * (x[0] + x[1]) - p2 * q2 + 1),
         3: ((q1, q), (0, q2), lambda x: g2((x[0] - q1, x[1])) + p1 * x[1]),
         4: ((0, q2), (q1, q), lambda x: g2((x[0], x[1] - q1)) + p1 * x[0])}
    # (b) closed forms of LAP 8.5
    for t in range(q + 1):
        need(g((t, -1)) == -((p * t) // q), "B", p, q, t)
        need(g((-1, t)) == -((p * t - 1) // q), "L", p, q, t)
        need(g((t, q + 1)) == p * t + cdiv(p * t, q), "U", p, q, t)
        need(g((q + 1, t)) == p * t + cdiv(p * t + 1, q), "R", p, q, t)
    # (c) placement sanity on the outer band of T
    for i, ((a0, a1), (b0, b1), G) in E.items():
        for a in range(a0, a1 + 1):
            for b in range(b0, b1 + 1):
                if not (2 <= a <= q - 2 and 2 <= b <= q - 2):
                    need(G((a, b)) == g((a, b)), "placement", p, q, i, (a, b))
    def owners(s):   # square with lower-left s
        return [i for i, ((a0, a1), (b0, b1), G) in E.items() if a0 <= s[0] and s[0] + 1 <= a1 and b0 <= s[1] and s[1] + 1 <= b1]
    inT = lambda z: 0 <= z[0] <= q and 0 <= z[1] <= q
    bd = [(a, b) for a in range(q + 1) for b in range(q + 1) if a in (0, q) or b in (0, q)]
    for x in bd:
        sqs = [s for s in ((x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1))
               if 0 <= s[0] < q and 0 <= s[1] < q]
        own = [owners(s) for s in sqs]
        need(all(len(o) == 1 for o in own), "boundary square with != 1 owner", p, q, x, own)
        labs = sorted(set(o[0] for o in own))
        exits = [add(x, d) for d in N4 if not inT(add(x, d))]
        corner = len(sqs) == 1
        clause = "one-owner" if len(labs) == 1 else "split E%d|E%d" % tuple(labs)
        if len(labs) == 2:
            st["Ford split points"] += 1
            exp = sorted([(q1, 0), (0, q1), (q2, q), (q, q2)])
            need(x in exp, "unexpected split point", p, q, x)
        for i in labs:
            for y in exits:
                dev = E[i][2](y) - g(y)
                tab[("Ford", clause, "corner" if corner else "side", "E%d" % i if len(labs) == 2 else "")][dev] += 1

# ------------------------------------------------------------------ Diamond
DG = {}
def dia_glob(k):
    if k in DG: return DG[k]
    def inT(x): return max(abs(x[0]), abs(x[1] - k), abs(x[0]) + abs(x[1] - k) - 1) <= k
    V = [(a, b) for a in range(-k - 1, k + 2) for b in range(-2, 2 * k + 3) if inT((a, b))]
    base = {x: abs(x[0]) * (abs(x[0]) - 1) // 2 - ((x[0] - x[1]) ** 2) // 4 for x in V}
    rules = [((0, -2 * k), (-k, k - 1), -k * (k - 2)), ((k + 1, k), (k, 1), k * (k + 1) // 2),
             ((-k - 1, k), (0, -k), -(k * (k + 1) // 2))]
    c = 2 * k * (k + 1)
    for (v, a, b) in rules:   # A_k v = a, A_k = (1/c)[[k^2, k(k+1)], [k(k+1), 1-k^2]]
        need(k * k * v[0] + k * (k + 1) * v[1] == a[0] * c and k * (k + 1) * v[0] + (1 - k * k) * v[1] == a[1] * c, "Dia a != A v", k)
    def inwin(x): return -k - 6 <= x[0] <= k + 6 and -6 <= x[1] <= 2 * k + 6
    g = band_extend(base, rules, inwin)
    sq = {(a, b) for a in range(-k - 1, k + 1) for b in range(-1, 2 * k + 1)
          if all(inT(z) for z in ((a, b), (a + 1, b), (a, b + 1), (a + 1, b + 1)))}
    need(len(sq) == c, "Dia area", k, len(sq))
    DG[k] = (g, inT, sq)
    return DG[k]

def dia_case(k, st, tab):
    g, inT, sq = dia_glob(k)
    gp, inTp, sqp = dia_glob(k - 1)
    G = lambda x: g[x]
    pieces = {"Dlow": (set(sqp), lambda x: gp[x]),
              "Dup": ({(a, b + 2) for (a, b) in sqp}, lambda x: gp[(x[0], x[1] - 2)] + x[0] - x[1] + 1)}
    for nm, s in (("U_NE", (k - 1, k)), ("U_SE", (k - 1, k - 1)), ("U_NW", (-k, k)), ("U_SW", (-k, k - 1))):
        a, b = s
        m = g[(a + 1, b + 1)] - g[(a + 1, b)] - g[(a, b + 1)] + g[(a, b)]
        need(m in (0, 1), "unit mixed difference", k, s, m)
        Q = lambda x, m=m: x[0] * (x[0] - 1) // 2 + m * x[0] * x[1]
        c1 = g[(a + 1, b)] - g[(a, b)] - (Q((a + 1, b)) - Q((a, b)))
        c2 = g[(a, b + 1)] - g[(a, b)] - (Q((a, b + 1)) - Q((a, b)))
        c0 = g[(a, b)] - Q((a, b)) - c1 * a - c2 * b
        pieces[nm] = ({s}, lambda x, Q=Q, c0=c0, c1=c1, c2=c2: Q(x) + c1 * x[0] + c2 * x[1] + c0)
        st["Dia unit beta=%d" % m] += 1
    # piece list: union = T_k squares; units not in the diamonds
    un = set()
    for nm, (s, Gp) in pieces.items():
        need(s <= sq, "piece outside T_k", k, nm); un |= s
    need(un == sq, "pieces do not cover T_k", k)
    for nm in ("U_NE", "U_SE", "U_NW", "U_SW"):
        u = next(iter(pieces[nm][0]))
        need(u not in pieces["Dlow"][0] and u not in pieces["Dup"][0], "unit inside a diamond", k, nm)
    # placement sanity
    for nm, (s, Gp) in pieces.items():
        vs = {(a + i, b + j) for (a, b) in s for i in (0, 1) for j in (0, 1)}
        for x in vs: need(Gp(x) == G(x), "Dia placement", k, nm, x)
    Vt = {(a + i, b + j) for (a, b) in sq for i in (0, 1) for j in (0, 1)}
    for x in Vt:
        sqs = [s for s in ((x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)) if s in sq]
        if len(sqs) == 4: continue
        own = [frozenset(nm for nm, (s, Gp) in pieces.items() if q_ in s) for q_ in sqs]
        exits = [add(x, d) for d in N4 if add(x, d) not in Vt]
        allo = set().union(*own)
        oneowner = [nm for nm in allo if all(nm in o for o in own)]
        if oneowner:
            clause = "one-owner"; labs = oneowner
        else:
            clause = "split"; labs = sorted(allo)
            if not exits: st["Dia two-subtile points with no exit (inner corners)"] += 1; continue
            st["Dia split points with an exit"] += 1
            need(x in ((k, k), (-k, k)), "unexpected Diamond split point", k, x, own)
            need(all(len(o) == 1 for o in own) and len(allo) == 2 and all(n.startswith("U") for n in allo), "tip owners", k, x, own)
        kind = {1: "corner", 2: "side", 3: "inner"}[len(sqs)]
        for nm in labs:
            for y in exits:
                dev = pieces[nm][1](y) - G(y)
                tab[("Diamond", clause, kind, "")][dev] += 1

def main():
    QMAX, KMAX = int(sys.argv[1]), int(sys.argv[2])
    st = Counter(); tab = defaultdict(Counter); fails = 0
    for q in range(2, QMAX + 1):
        for p in range(1, q):
            if gcd(p, q) != 1: continue
            try:
                ford_case(p, q, st, tab); st["Ford circles"] += 1
            except Fail as e:
                fails += 1; print("FAIL Ford", e.args[0])
        FB.clear()
    for k in range(2, KMAX + 1):
        try:
            dia_case(k, st, tab); st["Diamond circles"] += 1
        except Fail as e:
            fails += 1; print("FAIL Diamond", e.args[0])
    for kk in sorted(st): print("  ", kk, st[kk])
    print("dev = G_S(y) - g(y)   (LAP's eps = -dev):")
    for kk in sorted(tab): print("  ", kk, dict(tab[kk]))
    exp = {("Ford", "split E1|E3"): {-1}, ("Ford", "split E2|E4"): {-1}, ("Ford", "split E1|E4"): {0}, ("Ford", "split E2|E3"): {0}}
    bad = fails
    for kk, cnt in tab.items():
        want = exp.get(kk[:2], {0})
        if set(cnt) != want: bad += 1; print("MISMATCH", kk, dict(cnt), "expected", want)
    print("QMAX =", QMAX, "KMAX =", KMAX, "RESULT", "PASS" if not bad else "FAIL")

if __name__ == "__main__":
    main()
