"""L27 PCHAIN sec. 9: (EF-4) SLOPE at post-Diamond c = 4 splits, by the twin map along L24 Lemma 10.4's descent.
Part A (proof for 2 <= k <= K's Diamonds, exact): a FORMAL forest (every pair vector as a Q(i)-combination of the
root symbols V21, V32, built by annals_odo's own successor rule, numeric part checked equal to annals_odo), so every
Def. 9.3 offset and instance offset is a formal combination.  For every Diamond Q = D_k and every touching T4/T5
instance of Q at the chain parities (T4 odd s, T5 even s) whose two-square member U is a Diamond (a Q copy, or the parent D_{k-1} placement): descend U's tower
(Def. 9.3 children holding both squares) to the split S_1, S_2; find each partner P_i (the piece of circle C(S_i)
owning s_i', among the other members and their Def. 9.3 children; LAP 14.9's tile part); F = cent(P_i) - cent(S_i)
as a formal combination.  Checks: F's numeric value is e_i, and the slope difference tau(F) (Lemma T; SINST) equals
A_C(e_i) exactly, C = C(S_i) a unit circle.  Also: tau(formal v) = annals_odo's a on every Diamond / c = 4 quadruple;
the chain step is rotation 0 at every step (so D_k = (I + (k-2) N) D_2 with N = M - I, N^2 = 0, checked); per pattern
key the descent label, C(S_i) and e are constant in k and F's coefficients are an exact quadratic in k.
Mutants (must FAIL): --mut-noconj (tau without conjugation), --mut-sign (compare with A_C(-e)).
Exits 1 on any failed gate.  Usage: python3 postdiam_slope.py K [--mut-noconj | --mut-sign]"""
import sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L23"))
K = int(sys.argv[1]); MUT = [a for a in sys.argv if a.startswith("--mut")]; sys.argv = ["x", "--unit"]
import annals_odo as AO
from annals_odo import ga, gs, gi, gk, verts_of
from collections import Counter
from fractions import Fraction as Fr
# formal vectors: (num, al, be) Gaussian pairs; meaning num-value and formal al*V21 + be*V32 (root symbols)
def fa(x, y): return tuple(ga(p, q) for p, q in zip(x, y))
def fsub(x, y): return tuple(gs(p, q) for p, q in zip(x, y))
def fi(x): return tuple(gi(p) for p in x)
def fk(k, x): return tuple(gk(k, p) for p in x)
quads = AO.enumerate_quads(K)
# formal forest: replicate enumerate_quads
z = (0, 0)
base_v = (((1, 0), (1, 0), (0, 0)), ((0, 0), (0, 0), (1, 0)), ((-1, 0), (-1, 0), (-1, 0)))   # v21, v32, v13 formal
base = ((1, (1, 0)), ((1, (1, 2)), (0, (1, 0)), (0, (-1, 0))), base_v)
FV = {}; todo = [base]
while todo:
    C0, P, v = todo.pop()
    v21, v32, v13 = v
    rots = (((P[0], P[1], P[2]), (v21, v32, v13)), ((P[1], P[2], P[0]), (v32, v13, v21)), ((P[2], P[0], P[1]), (v13, v21, v32)))
    for (A, (b21, b32, b13)) in rots:
        N = AO.soddy(A[0], C0, A[1], A[2])
        if N[0] <= 1 or N[0] > K: continue
        nv = (fsub(b21, fi(b32)), b32, fa(b13, fi(b32)))
        FV[N] = ((C0, A[1], A[2]), nv)
        todo.append((N, (C0, A[1], A[2]), nv))
ok_forest = all(FV[C][0] == quads[C].P and tuple(f[0] for f in FV[C][1]) == quads[C].v for C in quads)
print("formal forest numeric part = annals_odo:", ok_forest, len(FV))
units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
isdia = lambda C: C in quads and sum(1 for p in quads[C].P if p[0] == 1) >= 2 and all(p[0] > 0 for p in quads[C].P)
need = set()
for C in quads:
    if isdia(C) or (C[0] == 4): need.add(C)
for C in sorted(need, key=lambda c: c[0]): AO.build(quads[C], get, Counter())
# twin check: tau(formal v) == numeric a for every needed quad
a_root = ((1, 1), (-1, 0))
def gm(z, w): return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])
def conj(z): return (z[0], -z[1])
def tau(f): return ga(gm(conj(f[1]), a_root[0]), gm(conj(f[2]), a_root[1]))
CJ = (lambda z: z) if '--mut-noconj' in MUT else conj
tw = all(tau(FV[C][1][j]) == quads[C].a[j] for C in need for j in range(3))
print("tau(formal v) = numeric a on Diamond/c4 quads:", tw)
from fractions import Fraction as Fr
def fvi0(C):
    v21, v32, v13 = FV[C][1]
    return (fsub(v13, fi(v21)), fsub(v21, fi(v32)), fsub(v32, fi(v13)))
def frot(s_, f):
    for _ in range(s_): f = fi(f)
    return f
ZERO = ((0, 0), (0, 0), (0, 0))
def children(C, t, F):
    """actual Def. 9.3 children of the tile of circle C at translation t with formal doubled centroid F"""
    if C[0] == 1: return []
    q = quads[C]; v21, v32, v13 = FV[C][1]; slot = {1: v32, 2: v13, 3: v21}
    out = []
    for u in q.subs:
        if u["deg"]: continue
        i_, sg = u["lab"]; w = slot[i_]; off = fsub(w, fi(w))
        Fc = fa(F, off) if sg == "+" else fsub(F, off)
        # N1 (R28): numeric part of the formal offset = actual doubled-centroid offset of this child
        tc = (t[0] + u["t"][0], t[1] + u["t"][1]); gC = get(u["C"])
        act = ((gC.D[0] + 2 * tc[0]) - (q.D[0] + 2 * t[0]), (gC.D[1] + 2 * tc[1]) - (q.D[1] + 2 * t[1]))
        CHILD[act == fsub(Fc, F)[0]] += 1
        out.append((u["C"], tc, Fc, u["lab"]))
    return out
def sqs(C, t): return {(a + t[0], b + t[1]) for (a, b) in get(C).sq}
st = Counter(); fails = []; CHILD = Counter(); SKIPS = []; REC = {}
for Q in sorted((quads[C] for C in quads if isdia(C)), key=lambda q: q.C[0]):
    k = [m for m in range(1, 400) if 2 * m * (m + 1) == Q.C[0]][0]
    vs = fvi0(Q.C)
    insts = []
    for s_ in range(4):
        for m, Pm in enumerate(Q.P):
            insts.append(("T4", s_, [(Q.C, frot(s_, fk(2, vs[m]))), (Pm, frot(s_, fa(vs[m], fi(vs[m]))))]))
            for n, Pn in enumerate(Q.P):
                if n != m:
                    insts.append(("T5", s_, [(Pm, frot(s_, fa(vs[m], fi(vs[m])))), (Pn, frot(s_, fsub(vs[n], fi(vs[n]))))]))
    for kind, s_, YZ in insts:
        good = (kind == "T4" and s_ % 2 == 1) or (kind == "T5" and s_ % 2 == 0)
        mem = []
        for (C, Foff) in [(Q.C, ZERO)] + YZ:
            g = get(C); Dt = ga(Q.D, Foff[0]); t = ((Dt[0] - g.D[0]) // 2, (Dt[1] - g.D[1]) // 2)
            mem.append((C, t, Foff))
        common = set.intersection(*[verts_of(sqs(C, t)) for (C, t, F) in mem])
        if len(common) != 1:
            st[("skip: no unique common vertex", kind, good, "pair", tuple(P_[0] for P_, _ in YZ) if kind == "T5" else None, len(common))] += 1
            SKIPS.append((kind, good, s_, YZ)); continue
        (x,) = tuple(common)
        sq4 = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
        Us = [j for j, (C, t, F) in enumerate(mem) if isdia(C) and sum(s in sqs(C, t) for s in sq4) == 2]
        if Us: st[("U role", "Q copy" if mem[Us[0]][0] == Q.C else "parent D_{k-1}", kind, good)] += 1
        if not Us: continue
        (ju,) = Us; U = mem[ju]; sqU = {s for s in sq4 if s in sqs(U[0], U[1])}
        # descend U's tower
        cur = U; depth = 0; labs = []
        while True:
            ch = [c for c in children(cur[0], cur[1], cur[2]) if sqU & sqs(c[0], c[1])]
            if len(ch) == 1: cur = ch[0][:3]; labs.append(ch[0][3]); depth += 1; continue
            break
        if len(ch) != 2:
            st[("descent ends without a two-piece split", kind, good)] += 1; continue
        same = ch[0][3][1] == ch[1][3][1]
        st[("bottom split", good, "circle c=%d" % cur[0][0], "same-sign" if same else "opposite")] += 1
        if not good: continue
        # partners and formal F
        for (Cs, ts, Fs, labS) in ch:
            (si,) = tuple(sqU & sqs(Cs, ts))
            sp = [s for s in sq4 if s not in sqU and abs(s[0] - si[0]) + abs(s[1] - si[1]) == 1]
            (si_,) = sp; e = (si_[0] - si[0], si_[1] - si[1])
            cand = []
            for j, M in enumerate(mem):
                if j == ju: continue
                for P in [M] + [c[:3] for c in children(M[0], M[1], M[2])]:
                    if P[0] == Cs and sqs(P[0], P[1]) == {si_}: cand.append(P)
            st[("partner found (unique)", len(cand) == 1)] += 1
            if len(cand) != 1: fails.append(("partner", Q.C, kind, s_)); continue
            P = cand[0]
            F2 = fsub(P[2], Fs)                       # doubled formal offset
            F = tuple((Fr(z[0], 2), Fr(z[1], 2)) for z in F2)
            num_ok = F[0] == e
            slope_formal = ga(gm(CJ(F[1]), a_root[0]), gm(CJ(F[2]), a_root[1]))
            want = AO.Av(AO.AC(Cs), (-e[0], -e[1]) if '--mut-sign' in MUT else e)
            ok = num_ok and slope_formal == want
            st[("SLOPE: tau(F) = A_C(e) exactly", ok)] += 1
            if not ok: fails.append(("slope", Q.C, kind, s_, F, slope_formal, want))
            st[("k", k)] += 1
            key = (Q.C[1][0] > Q.C[0], kind, s_, tuple(c for c, t, F in mem).index(Cs) if False else None, labs[:1], labS, Cs, e)
            REC.setdefault((Q.C[1][0] > Q.C[0], kind, s_, ju, YZ[0][0][0] == 1, labS), {})[k] = (F, tuple(labs), Cs, e)
for kk in sorted(st, key=str): print("  ", kk, st[kk])
print("FAILS", fails[:5])
# chain step: how does FV[D_{k+1}] arise from FV[D_k]? find the rotation used and check it is constant along each chain
def rotations(v):
    v21, v32, v13 = v
    return [(v21, v32, v13), (v32, v13, v21), (v13, v21, v32)]
def step(b): b21, b32, b13 = b; return (fsub(b21, fi(b32)), b32, fa(b13, fi(b32)))
chains = {}
for C in quads:
    if isdia(C):
        par = [P for P in quads[C].P if isdia(P)]
        chains[C] = par[0] if par else None
rot_used = Counter()
for C, Pd in chains.items():
    if Pd is None: continue
    hits = [r for r, b in enumerate(rotations(FV[Pd][1])) if step(b) == FV[C][1]]
    rot_used[(C[1][0] > C[0], tuple(hits))] += 1
print("rotation used for D_k -> D_{k+1}, per chain:", dict(rot_used))

# per pattern key: descent labels (all Diamond levels the same label?), circle C(S_i) and e constant in k, and the
# formal coefficients of F an exact quadratic in k
def fitq(vals):
    ks = sorted(vals); k0, k1, k2 = ks[:3]
    # Lagrange through 3 points, check all
    def L(kk):
        tot = Fr(0)
        for (a, b, c) in ((k0, k1, k2), (k1, k0, k2), (k2, k0, k1)):
            tot += vals[a] * Fr((kk - b) * (kk - c), (a - b) * (a - c))
        return tot
    return all(L(kk) == vals[kk] for kk in ks)
okk = Counter()
for key, byk in REC.items():
    ks = sorted(byk)
    labsets = {byk[kk][1][:-1] for kk in ks}       # Diamond levels (all but the c = 4 level)
    lab_const = all(len(set(byk[kk][1][:-1])) <= 1 for kk in ks) and len({byk[kk][1][:-1][:1] for kk in ks if len(byk[kk][1]) > 1}) <= 1
    Ce_const = len({(byk[kk][2], byk[kk][3]) for kk in ks}) == 1
    comps = []
    for c in range(2):          # al, be
        for r in range(2):      # re, im
            comps.append(fitq({kk: byk[kk][0][1 + c][r] for kk in ks}))
    okk[("pattern keys", "descent label constant over Diamond levels", lab_const, "C, e constant", Ce_const, "F quadratic in k", all(comps), "k values", len(ks) >= 4)] += 1
for kk in sorted(okk, key=str): print("  ", kk, okk[kk])

# M and N^2 = 0, exactly (on formal triples): M = step o rotation 0
def apply_step(v): return step(v)
N_ok = True
N_count = 0
for C, Pd in chains.items():
    if Pd is None: continue
    if chains.get(Pd) is None: continue
    N_count += 1
    PPd = chains[Pd]
    # D_{k+1} - 2 D_k + D_{k-1} = 0 (formal), i.e. N^2 = 0 along the chain
    lhs = [fa(fsub(FV[C][1][j], fk(2, FV[Pd][1][j])), FV[PPd][1][j]) for j in range(3)]
    if any(any(z != (0, 0) for z in f) for f in lhs): N_ok = False
G = {}
G["formal forest = annals_odo (numeric part)"] = ok_forest
G["tau(formal v) = numeric a"] = tw
G["chain step is rotation 0 everywhere"] = set(k[1] for k in rot_used) == {(0,)}
G["N^2 = 0: D_{k+1} - 2 D_k + D_{k-1} = 0 formally (witnessed)"] = N_ok and N_count > 0
# N1-N4 (R28 referee_29 sec. 5)
G["N1 every Def. 9.3 child: formal offset's numeric part = actual offset (witnessed)"] = CHILD[True] > 0 and CHILD[False] == 0
skT4 = [k for k in st if k[0] == "skip: no unique common vertex" and k[1] == "T4"]
G["N2 no T4 instance skipped; skipped T5 instances never at a touching triple (witnessed count)"] = not skT4 and all(k[5] == 0 for k in st if k[0] == "skip: no unique common vertex")
print("N2 skipped (no common vertex) instances, good parity:", sum(v for k, v in st.items() if k[0] == "skip: no unique common vertex" and k[2]))
G["N3 no good-parity descent ends without a two-piece split"] = sum(v for k, v in st.items() if k[0] == "descent ends without a two-piece split" and k[2]) == 0
nbs = sum(v for k, v in st.items() if k[0] == "bottom split" and k[1] is True)
G["N4 good-parity bottom splits witnessed (count > 0)"] = nbs > 0
print("N4 witness counts: chain triples for N^2:", N_count, " good-parity bottom splits:", nbs)
G["partners found, unique (witnessed)"] = st[("partner found (unique)", True)] > 0 and st[("partner found (unique)", False)] == 0
G["SLOPE tau(F) = A_C(e) exactly (witnessed)"] = st[("SLOPE: tau(F) = A_C(e) exactly", True)] > 0 and st[("SLOPE: tau(F) = A_C(e) exactly", False)] == 0
G["good-parity bottom splits are c = 4 same-sign"] = all(k[2] == "circle c=4" and k[3] == "same-sign" for k in st if k[0] == "bottom split" and k[1] is True)
G["pattern keys: label constant, C/e constant, F quadratic, >= 4 k values"] = len(okk) == 1 and all(k[2] and k[4] and k[6] and k[8] for k in okk)
for g, v in G.items(): print("GATE", g, v)
print("RESULT", "PASS" if all(G.values()) else "FAIL")
if not all(G.values()): sys.exit(1)
