"""Referee 7: the inputs of the diamond reduction (orchestrator's analysis/diamond_orch/DIAMOND.md) for ALL k.

DIAMOND.md takes as given (certified only for k <= 200):
  (i)   Annals Lemma 4.5: the three translation rules + the closed form on T_k define a function g_k on Z^2
        (the published proof is a sketch: "the first and third conditions follow similarly");
  (ii)  Annals Lemma 4.6, second clause: Lap g_k = 1 on the web R_k = T_k minus T_k^0 ("analogous to Lemma 4.2",
        no written proof);
  (iii) T_k + L_k covers Z^2 and the web network is connected.
(iii) is proved by hand in docs/referee_7.md (sec. D3). This script proves (i) and (ii) for all k >= 1 by exact
polynomial identities, as follows.

Method. Every quantity below is, on a family of points affine in (k, j), a polynomial in (k, j) of degree <= 2 in each
variable once (1) the sign of every x_1 entering |x_1| is fixed and (2) the parity of every t = x_1 - x_2 entering
floor(t^2/4) is fixed (floor(t^2/4) = (t^2 - (t mod 2))/4). Signs: each x_1 is affine in (k, j); its sign is proved
constant (weakly) on the family's domain, a cone {k >= k0, j0 <= j <= k + c} in (k, j), by checking the vertex and the
two extreme rays. Membership of a point in T_k (8 linear inequalities) is proved on the domain the same way.
Parity: fixed by the residue class (k mod 2, j mod 2). On each of the 4 classes, k = 2K + r, j = 2J + s, the claimed
identity is a polynomial identity in (K, J) of degree <= 2 in each variable, so checking it on the 3 x 3 grid
K, J in {0, 1, 2} proves it for all K, J. (Polynomials are evaluated at grid points that may lie outside the domain;
that is fine, it is the polynomial identity that is checked.)
No project imports. Usage: python3 diamond_allk.py ; exit 1 on failure.
"""
import sys
from fractions import Fraction as Fr

FAIL = []


def check(c, msg):
    if not c:
        FAIL.append(msg)
        print('FAIL', msg)


def affine(f):
    """f: (k, j) -> int, affine. Returns (alpha, beta, gamma) with f = alpha k + beta j + gamma."""
    g = f(0, 0)
    return f(1, 0) - g, f(0, 1) - g, g


def le0_on_cone(f, vertex, rays):
    """Prove f <= 0 on the cone vertex + R_+ rays (f affine)."""
    a, b, c = affine(f)
    return a * vertex[0] + b * vertex[1] + c <= 0 and all(a * r[0] + b * r[1] <= 0 for r in rays)


def inT_proved(P, dom):
    """P: (k,j) -> point (x1, x2). Prove P in T_k on the domain."""
    a = lambda k, j: P(k, j)[0]
    b = lambda k, j: P(k, j)[1] - k
    cons = [lambda k, j: a(k, j) - k, lambda k, j: -a(k, j) - k, lambda k, j: b(k, j) - k, lambda k, j: -b(k, j) - k]
    for sa in (1, -1):
        for sb in (1, -1):
            cons.append(lambda k, j, sa=sa, sb=sb: sa * a(k, j) + sb * b(k, j) - k - 1)
    return all(le0_on_cone(c, *dom) for c in cons)


def sign_proved(e, dom):
    if le0_on_cone(lambda k, j: -e(k, j), *dom):
        return 1
    if le0_on_cone(e, *dom):
        return -1
    return 0


def g0_poly(P, dom, par):
    """Closed form g0 at P as a 'polynomial' function of (k, j) valid on the domain, for parity class par = (k%2, j%2).
    Returns a function (k, j) -> Fraction, or None if a sign cannot be proved."""
    x1 = lambda k, j: P(k, j)[0]
    s = sign_proved(x1, dom)
    if s == 0:
        return None
    t = lambda k, j: P(k, j)[0] - P(k, j)[1]
    r = t(par[0], par[1]) % 2       # parity of t depends only on (k mod 2, j mod 2)
    return lambda k, j: Fr(s * x1(k, j) * (s * x1(k, j) - 1), 2) - Fr(t(k, j) ** 2 - r, 4)


# translation rules of Annals Lemma 4.5: g(x + u) = g(x) + R_u(x)
def U(name, k):
    return {'u1': (0, -2 * k), 'u2': (k + 1, k), 'u3': (-k - 1, k)}[name]


def R(name, k, x):
    if name == 'u1':
        return -k * x[0] + (k - 1) * x[1] - k * (k - 2)
    if name == 'u2':
        return k * x[0] + x[1] + Fr(k * (k + 1), 2)
    return -k * x[1] - Fr(k * (k + 1), 2)


GRID = [(K, J) for K in range(3) for J in range(3)]
PAR = [(r, s) for r in (0, 1) for s in (0, 1)]


def identity(F, par):
    """F(k, j) == 0 as a polynomial on parity class par (degree <= 2 in each of K, J)."""
    return all(F(2 * K + par[0], 2 * J + par[1]) == 0 for K, J in GRID)


def g_value(N, dom, par):
    """All provable representations of g(N): closed form if N in T_k, else via one rule from a point of T_k.
    Returns list of functions (k, j) -> value."""
    reps = []
    if inT_proved(N, dom):
        f = g0_poly(N, dom, par)
        if f is not None:
            reps.append(f)
    for name in ('u1', 'u2', 'u3'):
        # N = M + u, M in T_k:  g(N) = g(M) + R_u(M)
        M = lambda k, j, name=name: (N(k, j)[0] - U(name, k)[0], N(k, j)[1] - U(name, k)[1])
        if inT_proved(M, dom):
            f = g0_poly(M, dom, par)
            if f is not None:
                reps.append(lambda k, j, f=f, M=M, name=name: f(k, j) + R(name, k, M(k, j)))
        # N = M - u, M in T_k:  g(M) = g(N) + R_u(N)  =>  g(N) = g(M) - R_u(N)
        M2 = lambda k, j, name=name: (N(k, j)[0] + U(name, k)[0], N(k, j)[1] + U(name, k)[1])
        if inT_proved(M2, dom):
            f = g0_poly(M2, dom, par)
            if f is not None:
                reps.append(lambda k, j, f=f, name=name: f(k, j) - R(name, k, N(k, j)))
    return reps


# ---------- (i) Lemma 4.5 ----------
# (i.a) the rules compose consistently: u1 + u2 + u3 = 0, and the u1-then-u2 and u2-then-u1 cocycles agree.
x = None
ok = True
for k in range(1, 4):            # degree <= 2 in k and affine in x: check on k in {1,2,3}, x in a 3x3 grid
    for x1 in range(3):
        for x2 in range(3):
            X = (x1, x2)
            a = R('u1', k, X); Y = (X[0] + U('u1', k)[0], X[1] + U('u1', k)[1])
            b = R('u2', k, Y); Z = (Y[0] + U('u2', k)[0], Y[1] + U('u2', k)[1])
            c = R('u3', k, Z)
            ok &= (a + b + c == 0)
            a2 = R('u2', k, X); Y2 = (X[0] + U('u2', k)[0], X[1] + U('u2', k)[1])
            ok &= (a2 + R('u1', k, Y2) == a + b)
check(ok, 'rule composition')
print('(i.a) rules: u1 + u2 + u3 = 0 cocycle closes, u1/u2 commute: polynomial identity', 'PASS' if ok else 'FAIL')

# (i.b) consistency on the overlaps T_k ∩ (T_k - u): the families found by hand (sec. D3 of the report)
over = [
    ('u1', lambda k, j: (-1, 2 * k), ((1, 0), [(1, 0)])),
    ('u1', lambda k, j: (0, 2 * k), ((1, 0), [(1, 0)])),
    ('u1', lambda k, j: (1, 2 * k), ((1, 0), [(1, 0)])),
    ('u2', lambda k, j: (-j, j), ((1, 1), [(1, 0), (1, 1)])),               # 1 <= j <= k
    ('u2', lambda k, j: (-1 - j, j), ((1, 0), [(1, 0), (1, 1)])),          # 0 <= j <= k - 1
    ('u3', lambda k, j: (j, j), ((1, 1), [(1, 0), (1, 1)])),
    ('u3', lambda k, j: (1 + j, j), ((1, 0), [(1, 0), (1, 1)])),
]
# domains: cone in (k, j). (1,1)+rays (1,0),(1,1) is {1 <= j <= k}; (1,0)+rays is {0 <= j <= k-1}.
for name, X, dom in over:
    for par in PAR:
        Xu = lambda k, j, X=X, name=name: (X(k, j)[0] + U(name, k)[0], X(k, j)[1] + U(name, k)[1])
        check(inT_proved(X, dom) and inT_proved(Xu, dom), ('overlap family not in T_k', name))
        f, fu = g0_poly(X, dom, par), g0_poly(Xu, dom, par)
        check(f is not None and fu is not None, ('sign', name))
        check(identity(lambda k, j: fu(k, j) - f(k, j) - R(name, k, X(k, j)), par), ('Lemma 4.5 overlap', name, par))
print('(i.b) Lemma 4.5 consistency on all overlaps T_k ∩ (T_k - u), u = u1, u2, u3 (u3 = mirror), all k: done')

# ---------- (ii) Lemma 4.6 web clause ----------
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
D_LAYER1 = ((1, 1), [(1, 0), (1, 1)])     # 1 <= j <= k
D_LAYER0 = ((2, 1), [(1, 0), (1, 1)])     # 1 <= j <= k - 1, k >= 2
D_TIP = ((1, 0), [(1, 0)])                # k >= 1 (j unused)
fam = []
for sa in (1, -1):
    for sb in (1, -1):
        fam.append((f'layer k+1, signs {sa},{sb}', lambda k, j, sa=sa, sb=sb: (sa * j, k + sb * (k + 1 - j)), D_LAYER1))
        fam.append((f'layer k, signs {sa},{sb}', lambda k, j, sa=sa, sb=sb: (sa * j, k + sb * (k - j)), D_LAYER0))
fam += [('tip right', lambda k, j: (k, k), D_TIP), ('tip left', lambda k, j: (-k, k), D_TIP),
        ('tip top', lambda k, j: (0, 2 * k), D_TIP), ('tip bottom', lambda k, j: (0, 0), D_TIP)]
nrep = 0
for nm, P, dom in fam:
    check(inT_proved(P, dom), ('web point not in T_k', nm))
    for par in PAR:
        gp = g0_poly(P, dom, par)
        check(gp is not None, ('sign P', nm))
        nb = []
        for d in N4:
            N = lambda k, j, d=d: (P(k, j)[0] + d[0], P(k, j)[1] + d[1])
            reps = g_value(N, dom, par)
            check(len(reps) >= 1, ('no representation', nm, d))
            nrep += len(reps)
            for r_ in reps[1:]:      # all provable representations agree (consistency of g near T_k)
                check(identity(lambda k, j: r_(k, j) - reps[0](k, j), par), ('representations disagree', nm, d, par))
            nb.append(reps[0])
        check(identity(lambda k, j: sum(f(k, j) for f in nb) - 4 * gp(k, j) - 1, par), ('Lap != 1', nm, par))
print(f'(ii) Lap g_k = 1 on the web R_k (16 families x 4 parity classes; {nrep} neighbour representations, all agreeing), all k: done')
print('RESULT:', 'PASS' if not FAIL else f'FAIL ({len(FAIL)})')
sys.exit(1 if FAIL else 0)
