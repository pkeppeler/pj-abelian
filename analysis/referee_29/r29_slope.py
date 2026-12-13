"""R28 (docs/referee_29.md): independent check of L27 PCHAIN sec. 9, the post-Diamond (EF-4) SLOPE.

Written from the statements, not from L27's scripts. Only the model (L23 annals_odo: enumerate_quads, build, vi0, AC,
Av, unit_quad) is shared.

PART N (numeric, no tau, no formal forest).  For every Diamond Q = D_k <= K and every T4/T5 instance of SINST sec. 0's
table (all s, all i, j; both parities):
  - members are placed at Q's doubled centroid + the table's doubled position offset; their slopes RELATIVE to X are
    the table's slope column, computed from annals_odo's a_i0 (SINST H_n, as proved);
  - x = the unique common vertex (instances without one are counted, not dropped silently);
  - U = the Diamond member owning two of the four squares at x (either role: Q copy or Q's Diamond parent);
  - U's tower is descended through annals_odo's actual Def. 9.3 children (t, al) to the first split;
  - the partner of S_i is searched as ANY piece (depth <= 2 below any other member, members included) of circle C(S_i)
    at translation t(S_i) + e_i; it must be unique;
  - check slope(P_i) - slope(S_i) = A_C(e_i) with slopes from the actual al shifts (Lemma T is not invoked).
PART L (Lemma T on the data used): every Def. 9.3 child of every Diamond and c = 4 tile has doubled-centroid offset
  +-(w - i w) and slope offset +-(a + i a)/2 from its parent (w, a the slot's pair vectors).
PART X (the all-k step, under case constancy): from the data at k <= kmax, read each pattern's recipe (member indices,
  descent labels, partner member and label). Rebuild F(k) in my own formal arithmetic (Gaussian-rational coefficients
  of the root symbols V21, V32) with D_k's formal vectors from the affine law D_k = D_2 + (k - 2)(D_3 - D_2), for
  k = 2..KX, and check num(F) = e and tau(F) = A_C(e). This checks the algebra of the all-k step; it assumes the recipe
  is constant in k (that is the case-constancy hypothesis, not proved here).
Mutants (each must make RESULT FAIL): --mutR-otherC (compare with A of the other split piece's circle),
  --mutR-dropchild (partner slope without its own Def. 9.3 shift), --mutR-T3 (Def. 9.3 slope offset +-(a - i a)/2 in
  the tau-free descent).
Usage: python3 r29_slope.py L23_DIR K [KX] [--mutR-...]
"""
import sys, os
from fractions import Fraction as Fr
from collections import Counter, defaultdict
L23 = sys.argv[1]; K = int(sys.argv[2]); KX = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3].isdigit() else 200
MUT = [a for a in sys.argv if a.startswith("--mutR")]
sys.path.insert(0, L23); sys.argv = ["x", "--unit"]
import annals_odo as AO

# ---------- Gaussian rationals ----------
def G(x, y=0): return (Fr(x), Fr(y))
def add(a, b): return (a[0] + b[0], a[1] + b[1])
def sub(a, b): return (a[0] - b[0], a[1] - b[1])
def mul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def cj(a): return (a[0], -a[1])
def sc(k, a): return (k * a[0], k * a[1])
I = G(0, 1); MI = G(0, -1)
def pw(z, s):
    r = G(1)
    for _ in range(s): r = mul(r, z)
    return r
def g(a): return (Fr(a[0]), Fr(a[1]))

quads = AO.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
def isdia(C): return C in quads and all(p[0] > 0 for p in quads[C].P) and sum(p[0] == 1 for p in quads[C].P) >= 2
def chain_id(C):
    """the chain's D_2 (c = 12): follow Diamond parents down"""
    while True:
        par = [p for p in quads[C].P if isdia(p)]
        if not par: return C
        C = par[0]
need = sorted([C for C in quads if isdia(C) or C[0] == 4], key=lambda c: c[0])
for C in need: AO.build(quads[C], get, Counter())
st = Counter(); bad = []

# ---------- PART L: Lemma T (T3) on every child of every Diamond / c = 4 tile ----------
for C in need:
    q = quads[C]; v21, v32, v13 = q.v; a21, a32, a13 = q.a
    slot = {1: (v32, a32), 2: (v13, a13), 3: (v21, a21)}
    for u in q.subs:
        if u["deg"]: continue
        i_, sg = u["lab"]; w, a = (g(slot[i_][0]), g(slot[i_][1])); s = 1 if sg == "+" else -1
        P = get(u["C"])
        dpos = sub(add(sc(2, g(u["t"])), g(P.D)), g(q.D))             # doubled centroid offset child - parent
        dslo = sub(add(g(P.S), g(u["al"])), g(q.S))                    # slope(child) - slope(parent), al = shift
        okp = dpos == sc(s, sub(w, mul(I, w)))
        oks = dslo == sc(Fr(s, 2), add(a, mul(I, a)))
        st[("L: Def. 9.3 child offset = +-(w - i w), slope offset = +-(a + i a)/2", okp and oks)] += 1
    vs, as_ = AO.vi0(q)
    # tau(v_i0) = a_i0 needs a10 = a13 + i a21 etc. (SINST T1); check vi0's a-side is the conjugate rule
    ok = all(g(as_[j]) == add(g(q.a[(j + 2) % 3]), mul(I, g(q.a[j]))) and g(vs[j]) == sub(g(q.v[(j + 2) % 3]), mul(I, g(q.v[j]))) for j in range(3))
    st[("L: vi0 = (v13 - i v21, ...), a_i0 = (a13 + i a21, ...)", ok)] += 1

# ---------- PART N ----------
def sqs(C, t): return {(a + t[0], b + t[1]) for (a, b) in get(C).sq}
def verts(S):
    out = set()
    for (x, y) in S: out |= {(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)}
    return out
def kids(pc):
    """actual Def. 9.3 children of piece pc = (C, t, slope_rel); slope via the actual al shift."""
    C, t, srel = pc
    if C[0] == 1: return []
    q = quads[C]; out = []
    for u in q.subs:
        if u["deg"]: continue
        P = get(u["C"])
        ds = sub(add(g(P.S), g(u["al"])), g(q.S))
        if "--mutR-T3" in MUT:
            v21, v32, v13 = q.a; a = g({1: v32, 2: v13, 3: v21}[u["lab"][0]]); s = 1 if u["lab"][1] == "+" else -1
            ds = sc(Fr(s, 2), sub(a, mul(I, a)))
        out.append((u["C"], (t[0] + u["t"][0], t[1] + u["t"][1]), add(srel, ds), u["lab"]))
    return out
REC = defaultdict(dict)       # pattern -> k -> recipe and results
for C in sorted([C for C in quads if isdia(C)], key=lambda c: c[0]):
    Q = quads[C]; k = [m for m in range(1, 1000) if 2 * m * (m + 1) == C[0]][0]
    chain = chain_id(C)
    vs, as_ = AO.vi0(Q); vs = [g(v) for v in vs]; as_ = [g(a) for a in as_]
    insts = []
    for s in range(4):
        R, Rb = pw(I, s), pw(MI, s)
        for i in range(3):
            vi, ai = vs[i], as_[i]
            insts.append(("T4", s, (i,), [(C, G(0), G(0)), (C, mul(R, sc(2, vi)), mul(Rb, ai)),
                                          (Q.P[i], mul(R, add(vi, mul(I, vi))), mul(Rb, sc(Fr(1, 2), sub(ai, mul(I, ai)))))]))
            for j in range(3):
                if j == i: continue
                vj, aj = vs[j], as_[j]
                insts.append(("T5", s, (i, j), [(C, G(0), G(0)), (Q.P[i], mul(R, add(vi, mul(I, vi))), mul(Rb, sc(Fr(1, 2), sub(ai, mul(I, ai))))),
                                                (Q.P[j], mul(R, sub(vj, mul(I, vj))), mul(Rb, sc(Fr(1, 2), add(aj, mul(I, aj)))))]))
    for kind, s, ij, mem0 in insts:
        good = (kind == "T4" and s % 2 == 1) or (kind == "T5" and s % 2 == 0)
        mem = []
        for (Cm, doff, soff) in mem0:
            Dm = add(g(Q.D), doff); d = sub(Dm, g(get(Cm).D))
            assert d[0].denominator == 1 and d[1].denominator == 1 and d[0] % 2 == 0 and d[1] % 2 == 0, ("placement", C, kind, s)
            mem.append((Cm, (int(d[0]) // 2, int(d[1]) // 2), soff))
        com = set.intersection(*[verts(sqs(m[0], m[1])) for m in mem])
        if len(com) != 1:
            st[("N: instance without a unique common vertex", kind, "good" if good else "off")] += 1; continue
        (x,) = tuple(com)
        sq4 = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
        own = [sum(s4 in sqs(m[0], m[1]) for s4 in sq4) for m in mem]
        Us = [j for j, m in enumerate(mem) if isdia(m[0]) and own[j] == 2]
        if not Us: st[("N: no Diamond two-square member", kind, "good" if good else "off")] += 1; continue
        assert len(Us) == 1
        ju = Us[0]; U = mem[ju]; role = "Q copy" if U[0] == C else "parent D_{k-1}"
        sqU = {s4 for s4 in sq4 if s4 in sqs(U[0], U[1])}
        cur = U; labs = []
        while True:
            ch = [c for c in kids(cur) if sqU & sqs(c[0], c[1])]
            if len(ch) == 1: cur = ch[0][:3]; labs.append(ch[0][3]); continue
            break
        if len(ch) != 2:
            st[("N: descent ends without a two-piece split", good)] += 1
            if good: bad.append(("nosplit", C, kind, s)); continue
            continue
        samesign = ch[0][3][1] == ch[1][3][1]
        st[("N: bottom split", "good" if good else "off", "c=4" if cur[0][0] == 4 else "c=%d" % cur[0][0], "same" if samesign else "opp")] += 1
        if not good: continue
        st[("N: in-scope split", role, kind)] += 1
        res = []
        for idx, Sp in enumerate(ch):
            (si,) = tuple(sqU & sqs(Sp[0], Sp[1]))
            (sp,) = [s4 for s4 in sq4 if s4 not in sqU and abs(s4[0] - si[0]) + abs(s4[1] - si[1]) == 1]
            e = (sp[0] - si[0], sp[1] - si[1])
            want_t = (Sp[1][0] + e[0], Sp[1][1] + e[1])
            cand = []
            for j, M in enumerate(mem):
                if j == ju: continue
                lvl = [(M, None)]
                for c1 in kids(M): lvl.append((c1[:3], (c1[3],)))
                for c1 in kids(M):
                    for c2 in kids(c1[:3]): lvl.append((c2[:3], (c1[3], c2[3])))
                for (P, plab) in lvl:
                    if P[0] == Sp[0] and P[1] == want_t:
                        cand.append((j, plab, P))
            st[("N: partner unique (depth <= 2, any member)", len(cand) == 1)] += 1
            if len(cand) != 1: bad.append(("partner", C, kind, s, len(cand))); continue
            j, plab, P = cand[0]
            if "--mutR-dropchild" in MUT and plab is not None:
                P = (P[0], P[1], add(mem[j][2], sub(g(get(P[0]).S), g(get(mem[j][0]).S))))
            st[("N: partner owns s_i' (unit)", sqs(P[0], P[1]) == {sp})] += 1
            Cw = ch[1 - idx][0] if "--mutR-otherC" in MUT else Sp[0]
            want = AO.Av(AO.AC(Cw), e); want = (Fr(want[0]), Fr(want[1]))
            d = sub(P[2], Sp[2])
            st[("N: A_C(e) = 0 (identity reads slope(P) = slope(S))", want == (0, 0))] += 1
            ok = d == want
            st[("N: SLOPE slope(P) - slope(S) = A_C(e)", ok)] += 1
            if not ok: bad.append(("slope", C, kind, s, d, want))
            st[("N: partner depth", 0 if plab is None else len(plab))] += 1
            res.append((Sp[3], Sp[0], e, j, plab))
        pat = (chain, kind, s, ij, ju)
        assert k not in REC[pat]
        REC[pat][k] = (tuple(labs), tuple(res), role)
for kk in sorted(st, key=str): print("  ", kk, st[kk])
print("BAD", len(bad), bad[:4])

# ---------- per-pattern constancy (my key includes i, j) ----------
cons = Counter()
for pat, byk in REC.items():
    ks = sorted(byk)
    lab_dia = {byk[k][0][:-1] and frozenset(byk[k][0][:-1]) for k in ks if len(byk[k][0]) > 1}
    lab_dia_ok = all(len(set(byk[k][0][:-1])) <= 1 for k in ks) and len({byk[k][0][:-1][:1] for k in ks if len(byk[k][0]) > 1}) <= 1
    lastlab = len({byk[k][0][-1] for k in ks}) == 1
    resc = len({byk[k][1] for k in ks}) == 1
    roles = {byk[k][2] for k in ks}
    cons[("pattern", list(roles)[0], "Diamond-level label constant", lab_dia_ok, "c4-level label constant", lastlab,
          "S labels/circles/e/partner member/label constant", resc, "n_k>=4", len(ks) >= 4)] += 1
for kk in sorted(cons, key=str): print("  ", kk, cons[kk])
print("patterns", len(REC), "kmax", max(k for b in REC.values() for k in b))

# ---------- PART X: all-k extrapolation in my own formal arithmetic ----------
# formal vector = (num, c21, c32): Gaussian rationals; meaning num-value, formal c21 V21 + c32 V32
def fadd(x, y): return tuple(add(p, q) for p, q in zip(x, y))
def fsub(x, y): return tuple(sub(p, q) for p, q in zip(x, y))
def fmul(z, x): return tuple(mul(z, p) for p in x)
def fsc(k, x): return tuple(sc(k, p) for p in x)
FZ = (G(0), G(0), G(0))
FV = {}
base = ((1, (1, 0)), ((1, (1, 2)), (0, (1, 0)), (0, (-1, 0))),
        ((G(1), G(1), G(0)), (G(0), G(0), G(1)), (G(-1), G(-1), G(-1))))
todo = [base]
while todo:
    C0, P, v = todo.pop()
    for r in range(3):
        A = (P[r], P[(r + 1) % 3], P[(r + 2) % 3]); b21, b32, b13 = (v[r], v[(r + 1) % 3], v[(r + 2) % 3])
        N = AO.soddy(A[0], C0, A[1], A[2])
        if N[0] <= 1 or N[0] > K: continue
        nv = (fsub(b21, fmul(I, b32)), b32, fadd(b13, fmul(I, b32)))
        FV[N] = ((C0, A[1], A[2]), nv); todo.append((N, (C0, A[1], A[2]), nv))
A21, A32 = G(1, 1), G(-1)
def tau(f): return add(mul(cj(f[1]), A21), mul(cj(f[2]), A32))
okfv = all(FV[C][0] == quads[C].P and all((f[0] == g(n)) for f, n in zip(FV[C][1], quads[C].v)) and
           all(tau(f) == g(a) for f, a in zip(FV[C][1], quads[C].a)) for C in need)
print("X: my formal forest: P, numeric v and tau(v) = a on every Diamond / c = 4 quadruple:", okfv)
# Diamond chains: D_2 (c = 12) per chain, D_3; affine law
dia = defaultdict(dict)
for C in quads:
    if isdia(C):
        k = [m for m in range(1, 1000) if 2 * m * (m + 1) == C[0]][0]
        assert k not in dia[chain_id(C)]; dia[chain_id(C)][k] = C
def Dform(ch, m):
    d2, d3 = FV[dia[ch][2]][1], FV[dia[ch][3]][1]
    return tuple(fadd(d2[j], fsc(m - 2, fsub(d3[j], d2[j]))) for j in range(3))
okaff = all(Dform(ch, m) == FV[C][1] for ch in dia for m, C in dia[ch].items())
print("X: affine law D_m = D_2 + (m - 2)(D_3 - D_2) on every Diamond to K:", okaff)
# v32 is constant along the chain (so the two D_{m-1} pieces of D_m sit at a fixed relative offset)
okv32 = all(FV[C][1][1] == FV[dia[ch][2]][1][1] for ch in dia for C in dia[ch].values())
print("X: formal v32 constant along each Diamond chain:", okv32)
def fvi0(v): v21, v32, v13 = v; return (fsub(v13, fmul(I, v21)), fsub(v21, fmul(I, v32)), fsub(v32, fmul(I, v13)))
def slotw(v, i_): v21, v32, v13 = v; return {1: v32, 2: v13, 3: v21}[i_]
def off(v, lab): w = slotw(v, lab[0]); d = fsub(w, fmul(I, w)); return d if lab[1] == "+" else fsc(-1, d)
xs = Counter(); xbad = []
for pat, byk in REC.items():
    chain, kind, s, ij, ju = pat
    ks = sorted(byk); kref = ks[-1]; labs, res, role = byk[kref]
    if not (len({byk[k][1] for k in ks}) == 1 and len({byk[k][0][-1] for k in ks}) == 1): xs["X: pattern skipped (recipe not constant)"] += 1; continue
    ch = chain; D2 = dia[ch][2]; c4 = quads[D2].P[0]; assert c4[0] == 4
    dlab = labs[0] if len(labs) > 1 else None; lastlab = labs[-1]
    for k in range(ks[0], KX + 1):
        R = pw(I, s); vs = fvi0(Dform(ch, k))
        if kind == "T4":
            (i,) = ij
            moff = [FZ, fmul(R, fsc(2, vs[i])), fmul(R, fadd(vs[i], fmul(I, vs[i])))]
            mcirc = [("D", k), ("D", k), ("P", i)]
        else:
            i, j = ij
            moff = [FZ, fmul(R, fadd(vs[i], fmul(I, vs[i]))), fmul(R, fsub(vs[j], fmul(I, vs[j])))]
            mcirc = [("D", k), ("P", i), ("P", j)]
        def lvl(cd): return cd[1] if cd[0] == "D" else (k - 1 if cd[1] == 0 else None)
        def form_level(m): return FV[c4][1] if m == 1 else Dform(ch, m)
        # descent from U
        Fs = moff[ju]; m = lvl(mcirc[ju]); assert m is not None
        while m >= 3:
            Fs = fadd(Fs, off(Dform(ch, m), dlab)); m -= 1
        Fs = fadd(Fs, off(Dform(ch, 2), lastlab))          # D_2 -> c = 4 tile
        for (labS, Cs, e, jp, plab) in res:
            Fsi = fadd(Fs, off(FV[c4][1], labS))
            Fp = moff[jp]
            if plab is not None:
                cd = mcirc[jp]; mm = lvl(cd)
                assert mm is not None and len(plab) == 1
                Fp = fadd(Fp, off(form_level(mm), plab[0]))
            F = fsub(Fp, Fsi); F = fsc(Fr(1, 2), F)
            want = AO.Av(AO.AC(Cs), e); want = (Fr(want[0]), Fr(want[1]))
            ok = F[0] == (Fr(e[0]), Fr(e[1])) and tau(F) == want
            xs[("X: num F = e and tau(F) = A_C(e)", "k <= kmax" if k <= kref else "k > kmax", ok)] += 1
            if not ok: xbad.append((pat, k))
for kk in sorted(xs, key=str): print("  ", kk, xs[kk])
print("XBAD", len(xbad), xbad[:3])
G_ = {
    "L: Lemma T (T3) and vi0 rule on every Diamond / c = 4 child (witnessed)": not any(k_[0].startswith("L:") and k_[-1] is False for k_ in st) and any(k_[0].startswith("L:") for k_ in st),
    "N partners unique, slope identity, witnessed": not bad and st[("N: SLOPE slope(P) - slope(S) = A_C(e)", True)] > 0,
    "N both roles in scope": st[("N: in-scope split", "Q copy", "T4")] > 0 and st[("N: in-scope split", "parent D_{k-1}", "T5")] > 0,
    "N off-parity control: splits are not c = 4 same-sign": not any(k_[0] == "N: bottom split" and k_[1] == "off" and k_[2] == "c=4" and k_[3] == "same" for k_ in st),
    "constancy per pattern": all(k_[3] and k_[5] and k_[7] and k_[9] for k_ in cons),
    "X forest, affine law": okfv and okaff and okv32,
    "X extrapolation k > kmax all pass, witnessed": not xbad and xs[("X: num F = e and tau(F) = A_C(e)", "k > kmax", True)] > 0,
}
for k_, v in G_.items(): print("GATE", k_, v)
print("RESULT", "PASS" if all(G_.values()) else "FAIL")
sys.exit(0 if all(G_.values()) else 1)
