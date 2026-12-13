"""L32: data probe for the rank-1-descent route to NL (NOTES sec. 7.4). NOT a proof.

Setting: even-s T4 rows whose NL cell c (NOTES 7.1) EQUALS a single piece of Y's Def. 9.3 tree. These are the types
(Annals Q, i = 1) and (mirror Q, i = 3), s = 0, 2. On the data the path from Y down to c always enters the stored-slot-1
(rank-1) piece T1^sigma of the current tile A (asserted).
State. d = cent(c) - cent(A), as an exact linear form a V21 + b V32 (a, b Gaussian rationals) in the CURRENT circle's
stored parameters. Initial (A = Y, circle Q, Q's frame): d0 = sigma_c w_m + lambda_c - i^s v_i0 (Def. 7.1 / e.leftdecomp).
Step A -> A' = A's T1^sigma piece (circle P1 of A):
  d -> d - sigma w_1, with w_1 = (v32 - i v32)/2                      (Def. 7.1 at A)
  rewrite in A''s cyclic parameters (P4, P2, P3): v21 = U21 - i U32, v32 = U32    (L23 11.5 P2 inverse forest step)
  rotate to A''s stored labels (the stored order is a cyclic shift r of (P4, P2, P3); r read from the circles).
Every step is VALIDATED numerically: the form, evaluated at the real circle's (v21, v32), equals the real offset.
Reported, at c0 <= K:
  - the number of distinct states (a, b), and the number of distinct (state, r) and (state, sigma) pairs;
  - FUNC: is sigma (the piece entered) a function of the state? Is the next state a function of (state, r)?
  - the terminal state (c = A) is the zero form, every time;
  - growth: compare the counts at two K.
Usage: python3 nl_descent.py K"""
import sys, os
from fractions import Fraction as Fr
from collections import Counter, defaultdict
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_h, "..", "L23"))
K = int(sys.argv[1]); sys.argv = ["x", "--unit"]
import annals_succ as S, annals_odo as AO
from annals_odo import gi, verts_of
S.UNIT = True

# Gaussian rationals as (re, im) of Fractions; a form = (a, b): a V21 + b V32
def g(x, y=0): return (Fr(x), Fr(y))
def gadd(x, y): return (x[0] + y[0], x[1] + y[1])
def gneg(x): return (-x[0], -x[1])
def gmul(x, y): return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])
I = g(0, 1); H = g(Fr(1, 2))
def fadd(f, h): return (gadd(f[0], h[0]), gadd(f[1], h[1]))
def fsc(c, f): return (gmul(c, f[0]), gmul(c, f[1]))
V21, V32 = (g(1), g(0)), (g(0), g(1)); V13 = fsc(g(-1), fadd(V21, V32))
VI0 = {1: fadd(V13, fsc(gneg(I), V21)), 2: fadd(V21, fsc(gneg(I), V32)), 3: fadd(V32, fsc(gneg(I), V13))}
V0 = {k: fsc(I, f) for k, f in VI0.items()}
W = {1: fsc(H, fadd(V32, fsc(gneg(I), V32))), 2: fsc(H, fadd(V13, fsc(gneg(I), V13))), 3: fsc(H, fadd(V21, fsc(gneg(I), V21)))}
def ipow(s):
    x = g(1)
    for _ in range(s): x = gmul(x, I)
    return x
def to_child_cyclic(f):
    """a v21 + b v32 (parent A's params) -> in A' = P1^A cyclic params: v21 = U21 - i U32, v32 = U32."""
    a, b = f; return (a, gadd(b, gmul(gneg(I), a)))
def rotate(f, r):
    """cyclic params (U21, U32) -> stored params of A' whose slot 1 is cyclic slot 1 + r."""
    a, b = f
    if r == 0: return f
    if r == 1: return (gneg(b) if False else gadd(gneg(a), b), gneg(a)) if False else (gadd(b, gneg(a)), gneg(a))   # U21 = -V21 - V32, U32 = V21
    if r == 2: return (gneg(b), gadd(a, gneg(b)))      # U21 = V32, U32 = -V21 - V32
def ev(f, q):
    """evaluate a form at circle q's stored (v21, v32) (Gaussian integers (x, y)); returns a Gaussian rational."""
    v21, v32 = q.v[0], q.v[1]
    return gadd(gmul(f[0], g(*v21)), gmul(f[1], g(*v32)))

quads = AO.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
def tile(C, t): return frozenset((a + t[0], b + t[1]) for a, b in get(C).sq)
def cent2(C, t): D = get(C).D; return (D[0] + 2 * t[0], D[1] + 2 * t[1])     # doubled centroid

straddle_states = set(); st = Counter(); states = Counter(); trans = defaultdict(set); choose = defaultdict(set); bad = []
def fkey(f): return tuple((str(x[0]), str(x[1])) for x in f)
for q in sorted(quads.values(), key=lambda q: q.C[0]):
    if not (S.generic(q) or S.mirror(q)): continue
    T, META = S.config(q, quads)
    for face, src in S.faces(q):
        (x,) = tuple(set.intersection(*[verts_of(T[n]) for n in src]))
        piece = lambda m: (META[m][0], (META[m][1].D[0] + 2 * META[m][2][0], META[m][1].D[1] + 2 * META[m][2][1]))
        ins = S.instance([piece(n) for n in src], quads)
        if ins is None or ins[0] != "T4" or ins[3] % 2: continue
        kind, ix, D0, s_ = ins; Q = quads[D0]
        if any(p[0] == 0 for p in Q.P) or sum(1 for p in Q.P if p[0] == 1) >= 2: continue
        o = "M" if S.mirror(Q) else "A"
        Zn = [n for n in src if META[n][0] != D0][0]; i = list(Q.P).index(META[Zn][0]) + 1
        if (o, i) not in (("A", 1), ("M", 3)): continue
        Yn = [n for j_, n in enumerate(src) if j_ != ix and META[n][0] == D0][0]
        tX = META[src[ix]][2]; Yt = META[Yn][2]
        TQ, MQ = S.config(Q, quads); vq, _ = AO.vi0(Q); L1, L2 = gi(vq[0]), gi(vq[1])
        m = (i + 1) % 3 + 1; k = i % 3 + 1; Ek = {1: (1, 0), 2: (0, 1), 3: (-1, -1)}[k]
        sg = -1 if s_ == 0 else 1
        nm = "T%d%s" % (m, "-" if s_ == 0 else "+"); ab = (sg * Ek[0], sg * Ek[1])
        mu = (ab[0] * L1[0] + ab[1] * L2[0], ab[0] * L1[1] + ab[1] * L2[1])
        cC = MQ[nm][0]; ct = (MQ[nm][2][0] + tX[0] + mu[0], MQ[nm][2][1] + tX[1] + mu[1]); csq = tile(cC, ct)
        # initial form: d0 = cent(c) - cent(Y) = sg*w_m + sg*v_0k - i^s v_i0   (Q's stored params)
        d = fadd(fadd(fsc(g(sg), W[m]), fsc(g(sg), V0[k])), fsc(gneg(ipow(s_)), VI0[i]))
        A_C, A_t = D0, Yt; typ = (o, i, s_); path = []
        while True:
            # numeric validation: 2 * form(A's params) == doubled centroid difference
            num = cent2(cC, ct); den = cent2(A_C, A_t); real = (num[0] - den[0], num[1] - den[1])
            e = ev(d, quads[A_C]); ok = (2 * e[0] == real[0] and 2 * e[1] == real[1])
            st[("VAL form = real offset", ok)] += 1
            if not ok and len(bad) < 5: bad.append((q.C, face, path, A_C, real, e))
            sk = fkey(d); states[sk] += 1
            if tile(A_C, A_t) == csq:
                st[("terminal state is the zero form", sk == fkey(((g(0), g(0)), (g(0), g(0)))) if False else d == (g(0), g(0)))] += 1
                st[("descent length", len(path))] += 1; break
            Aq = quads.get(A_C)
            eq = [u for u in (Aq.subs if Aq else []) if not u["deg"] and csq == tile(u["C"], (A_t[0] + u["t"][0], A_t[1] + u["t"][1]))]
            if eq:
                # terminal step: c EQUALS the piece T_j^sigma of A; symbolically d - sigma w_j must be the zero form
                u = eq[0]; j = u["lab"][0]; sig = 1 if u["lab"][1] == "+" else -1
                dz = fadd(d, fsc(g(-sig), W[j]))
                st[("terminal: c = piece T_j^sigma of A; d - sigma w_j is the zero form", dz == ((g(0), g(0)), (g(0), g(0))))] += 1
                st[("terminal piece slot j", j)] += 1
                kindA = "Ford" if any(p_[0] == 0 for p_ in Aq.P) else "Diamond" if sum(1 for p_ in Aq.P if p_[0] == 1) >= 2 else "unit-parent" if any(p_[0] == 1 for p_ in Aq.P) else "generic"
                st[("terminal A kind", kindA, "zero form", dz == ((g(0), g(0)), (g(0), g(0))))] += 1
                st[("terminal A", A_C if A_C[0] == 4 else "c0=%d" % A_C[0], "c's circle curvature", cC[0])] += 1
                trans[(sk, "END", j, sig)].add("END")
                st[("descent length (rank-1 steps)", len(path))] += 1; break
            nxt = [u for u in (Aq.subs if Aq else []) if not u["deg"] and csq <= tile(u["C"], (A_t[0] + u["t"][0], A_t[1] + u["t"][1]))]
            if not nxt:
                kindA = "Ford" if any(p_[0] == 0 for p_ in Aq.P) else "Diamond" if sum(1 for p_ in Aq.P if p_[0] == 1) >= 2 else "unit-parent" if any(p_[0] == 1 for p_ in Aq.P) else "generic"
                st["c straddles pieces of A (not a single-piece row)"] += 1
                st[("straddle: A kind", kindA, "c curvature", cC[0] if cC[0] <= 4 else ">4", "after rank-1 steps", len(path))] += 1
                straddle_states.add(sk); break
            slots = {u["lab"] for u in nxt}
            if any(l[0] != 1 for l in slots): st["non-rank-1 step (!)"] += 1; break
            st[("c in both T1+ and T1-", len(slots) > 1)] += 1
            u = nxt[0]; sig = 1 if u["lab"][1] == "+" else -1
            choose[sk].add(sig)
            d1 = fadd(d, fsc(g(-sig), W[1]))
            d1 = to_child_cyclic(d1)
            # r: A' stored order vs cyclic (P4, P2, P3)
            A2 = quads.get(u["C"])
            if A2 is None: st["child not in quads (unit/terminal)"] += 1; break
            P4 = [p for p in A2.P if p not in Aq.P]
            cyc = (P4[0] if P4 else None, Aq.P[1], Aq.P[2])
            r = [rr for rr in range(3) if tuple(A2.P) == cyc[rr:] + cyc[:rr]]
            if len(r) != 1: st["stored order not a rotation of (P4, P2, P3) (!)"] += 1; break
            r = r[0]; d2 = rotate(d1, r)
            trans[(sk, sig, r)].add(fkey(d2))
            path.append((sig, r)); A_C, A_t = u["C"], (A_t[0] + u["t"][0], A_t[1] + u["t"][1]); d = d2
        st[("type rows", typ)] += 1

for kk in sorted(st, key=str): print("  ", kk, st[kk])
print("distinct states (forms a V21 + b V32):", len(states))
print("distinct (state, sigma, r) transitions:", len(trans), "; next state a function of (state, sigma, r):", all(len(v) == 1 for v in trans.values()))
print("sigma a function of the state:", all(len(v) == 1 for v in choose.values()),
      "; states with both signs used:", sum(1 for v in choose.values() if len(v) > 1))
print("distinct states at straddle points:", len(straddle_states))
for sk, n in states.most_common(12): print("   state", sk, n)
for b in bad: print("BAD", b)
