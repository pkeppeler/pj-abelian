"""R17 (task 2), symbolic half [proved, sympy, exact; POLY degree 1 in v21, v32 (v13 = -v21 - v32)].
Conjugation kappa(z) = conj(z) reverses the clockwise order of the parents, so the conjugate of the quadruple
(C0; C1, C2, C3) is labelled (C0'; C1', C2', C3') = (conj C0; conj C1, conj C3, conj C2), i.e. slots 2 <-> 3.
Hypothesis VEC (eps = +-1): v'21 = eps i conj(v13), v'32 = eps i conj(v32), v'13 = eps i conj(v21).
Checks:
  (S1) VEC is inherited by every child (the successor rule of sec. 5.3 / enumerate_quads, child at each slot, with the
       conjugate child at the corresponding slot), with the same eps. So VEC on the first generation gives VEC on the
       whole forest (first generation: cert, r17_conj.py ALL).
  (S2) Def. 7.1 offsets: kappa(+-(v_kj - i v_kj)/2 at slot m) = eps * (offset at slot m') with m' = (1,3,2)[m]; i.e.
       T_m^+- -> T_m'^(+-eps).
  (S3) child vectors: kappa(v_i0) = eps v'_{i'0}, kappa(v_0i) = -eps v'_{0i'}.
  (S4) e.leftdecomp: kappa(offset of R_i^t) = offset of R_{i'}^{t'} with t' = (1,0,3,2)[t] (eps = +1) and
       t' = (3,2,1,0)[t] (eps = -1), i.e. L23's mren, or sigma o mren.
Usage: python3 r17_conj_sym.py"""
import sys
import sympy as sp
a, b, c, d = sp.symbols('a b c d', real=True); I = sp.I
def cj(z): return sp.conjugate(z)
def eq(x, y): return sp.simplify(sp.expand(x - y)) == 0
ok = True
v21 = a + I * b; v32 = c + I * d; v13 = -v21 - v32
SW = {1: 1, 2: 3, 3: 2}
for eps in (1, -1):
    w21, w32, w13 = eps * I * cj(v13), eps * I * cj(v32), eps * I * cj(v21)
    assert eq(w21 + w32 + w13, 0)
    # (S1) children. enumerate_quads: rotation s of (P0,P1,P2) with (b21,b32,b13); child replaces the first slot,
    # new P = (C0, A1, A2), new v = (b21 - i b32, b32, b13 + i b32).
    rq = [(v21, v32, v13), (v32, v13, v21), (v13, v21, v32)]
    rr = [(w21, w32, w13), (w32, w13, w21), (w13, w21, w32)]
    child = lambda t: (t[0] - I * t[1], t[1], t[2] + I * t[1])
    # q's rotation s replaces q.P[s]; the conjugate slot is SW[s+1]-1, r's rotation with that first slot:
    s1 = True
    for s in range(3):
        sr = SW[s + 1] - 1
        n21, n32, n13 = child(rq[s]); m21, m32, m13 = child(rr[sr])
        s1 &= eq(m21, eps * I * cj(n13)) and eq(m32, eps * I * cj(n32)) and eq(m13, eps * I * cj(n21))
    print("S1 eps=%+d: VEC inherited by all 3 children: %s" % (eps, s1)); ok &= s1
    # (S2) Def 7.1 offsets, slot m uses v_kj: slot1 v32, slot2 v13, slot3 v21
    offq = {1: v32, 2: v13, 3: v21}; offr = {1: w32, 2: w13, 3: w21}
    s2 = all(eq(cj((offq[m] - I * offq[m]) / 2), eps * (offr[SW[m]] - I * offr[SW[m]]) / 2) for m in (1, 2, 3))
    print("S2 eps=%+d: kappa(Def 7.1 offset, slot m) = eps * offset(slot m'): %s" % (eps, s2)); ok &= s2
    # (S3)
    vi0 = {1: v13 - I * v21, 2: v21 - I * v32, 3: v32 - I * v13}
    wi0 = {1: w13 - I * w21, 2: w21 - I * w32, 3: w32 - I * w13}
    s3 = all(eq(cj(vi0[m]), eps * wi0[SW[m]]) and eq(cj(I * vi0[m]), -eps * I * wi0[SW[m]]) for m in (1, 2, 3))
    print("S3 eps=%+d: kappa(v_i0) = eps v'_i'0, kappa(v_0i) = -eps v'_0i': %s" % (eps, s3)); ok &= s3
    # (S4) R offsets relative to cent T0
    def Roffs(vkj, v0):
        out = {}
        for (i, j, k) in ((1, 2, 3), (2, 3, 1), (3, 1, 2)):
            w = (vkj[i] - I * vkj[i]) / 2
            out[i] = [w + v0[k], w - v0[j], -w - v0[k], -w + v0[j]]
        return out
    Rq = Roffs(offq, {m: I * vi0[m] for m in vi0}); Rr = Roffs(offr, {m: I * wi0[m] for m in wi0})
    perm = (1, 0, 3, 2) if eps == 1 else (3, 2, 1, 0)
    s4 = all(eq(cj(Rq[i][t]), Rr[SW[i]][perm[t]]) for i in (1, 2, 3) for t in range(4))
    print("S4 eps=%+d: kappa(R_i^t) = R_{i'}^{%s[t]}: %s" % (eps, perm, s4)); ok &= s4
    # mutant: the other index map must fail
    perm2 = (0, 1, 2, 3)
    m4 = all(eq(cj(Rq[i][t]), Rr[SW[i]][perm2[t]]) for i in (1, 2, 3) for t in range(4))
    print("  mutant (identity R index map) accepted: %s (expected False)" % m4); ok &= not m4
print("# RESULT", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
