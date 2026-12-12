"""Generate Lean leaf lemmas (sign part) for the ystrict band-0 relations recorded in ys_leaves.pkl."""
import pickle, sys
import sympy as sp
from fractions import Fraction as Fr
D = pickle.load(open("ys_leaves.pkl","rb"))
t,s,w,u = sp.symbols('t s w u')
A = sp.Rational(17148059167, 10**10); B = sp.Rational(17148059168, 10**10)
def bcoeffs(p, var, n):
    """q_k with p = sum q_k var^k (1-var)^(n-k)."""
    e = sp.expand(sp.cancel((1+u)**n * p.subs(var, u/(1+u))))
    P = sp.Poly(e, u)
    return [P.coeff_monomial(u**k) for k in range(n+1)]
def lean_q(c):  # rational to Lean literal
    c = sp.Rational(c)
    if c.q == 1: return f"({c.p}:ℝ)"
    return f"({c.p}/{c.q}:ℝ)"
def lean_qt(c0,c1,c2):
    return f"({lean_q(c0)} + {lean_q(c1)} * tau + {lean_q(c2)} * tau ^ 2)"
def lb(c0,c1,c2):
    x = A if c1 >= 0 else B; y = A**2 if c2 >= 0 else B**2
    return c0 + c1*x + c2*y
def ub_neg(c0,c1,c2): return lb(-c0,-c1,-c2)
out = []; stats = []
for (lab, pnt, cont), (fan, recs) in D["OUT"].items():
    for idx, r in enumerate(recs):
        P = sp.Poly(sp.sympify(r["p"].replace('^','**')), t, s, w)
        ds = P.degree(s); dw = P.degree(w)
        assert dw == 2 and P.degree(t) <= 2
        comps = [sum(c * s**m[1] * w**m[2] for m, c in P.terms() if m[0] == k) for k in range(3)]
        # w-transform then s-transform per component
        Q = [[None]*3 for _ in range(3)]   # Q[k][j] = list over i
        for k in range(3):
            wc = bcoeffs(sp.expand(comps[k]), w, 2)
            for j in range(3):
                Q[k][j] = bcoeffs(sp.expand(wc[j]), s, ds) if wc[j] != 0 else [0]*(ds+1)
        rows = []; ok = True; nz = 0
        for j in range(3):
            row = []
            for i in range(ds+1):
                c = (Q[0][j][i], Q[1][j][i], Q[2][j][i])
                if all(x == 0 for x in c): row.append(("zero", c)); continue
                if lb(*c) > 0: row.append(("pos", c)); nz += 1
                else: ok = False; row.append(("bad", c))
            rows.append(row)
        assert ok, (lab, pnt, idx)
        assert any(k == "pos" for k, _ in rows[2])
        name = f"ys0_{lab}_{pnt}_{cont}_{idx}"
        def hq(a, b, c):
            return f"({lean_q(a)} + tau * ({lean_q(b)} + tau * {lean_q(c)}))"
        def horner(cs, var):
            e = cs[-1]
            for c in reversed(cs[:-1]): e = f"({c} + {var} * {e})"
            return e
        cf = lambda i, j, k: P.coeff_monomial(t**k * s**i * w**j)
        poly = horner([horner([hq(cf(i, j, 0), cf(i, j, 1), cf(i, j, 2)) for j in range(3)], "w") for i in range(ds + 1)], "s")
        def coef(k, c):
            return "(0:ℝ)" if k == "zero" else lean_qt(*c)
        def lst(row): return "[" + ", ".join(coef(k, c) for k, c in row) + "]"
        def cert(k, c, strict=False):
            if k == "zero": return "le_refl _"
            c0, c1, c2 = c
            hx = "tlo" if c1 >= 0 else "thi"; hy = "t2lo" if c2 >= 0 else "t2hi"
            pr = f"qt_lb _ _ _ _ _ ({hx} (by norm_num)) ({hy} (by norm_num)) (by norm_num)"
            return pr if strict else f"({pr}).le"
        def nnlist(row):
            body = "List.forall_mem_nil _"
            for k, c in reversed(row):
                body = f"List.forall_mem_cons.2 ⟨{cert(k, c)}, {body}⟩"
            return body
        L = ["set_option maxHeartbeats 4000000 in"]
        L.append(f"/-- {lab}: `{pnt}` vs `U_{cont}` (fan {fan[0]}), band 0, strict test {idx}; s-valuation "
                 f"{min(m[1] for m in P.monoms())}; Bernstein degree ({ds}, 2). -/")
        L.append(f"theorem {name} {{s w : ℝ}} (hs0 : 0 < s) (hs1 : s < 1) (hw0 : 0 < w) (hw1 : w ≤ 1) :")
        L.append(f"    0 < {poly} := by")
        L.append(f"  have e : {poly} = bern 2 [bern {ds} {lst(rows[0])} s, bern {ds} {lst(rows[1])} s, bern {ds} {lst(rows[2])} s] w := by")
        L.append(f"    simp only [bern]; ring")
        L.append(f"  rw [e]")
        ip = [i for i,(k,_) in enumerate(rows[2]) if k == "pos"][0]
        L.append(f"  refine bern2_pos_w (bern_nonneg _ _ ({nnlist(rows[0])}) hs0.le hs1.le)")
        L.append(f"    (bern_nonneg _ _ ({nnlist(rows[1])}) hs0.le hs1.le)")
        L.append(f"    (bern_pos _ _ ({nnlist(rows[2])})")
        L.append(f"      ⟨_, List.getElem_mem (l := {lst(rows[2])}) (n := {ip}) (by norm_num), {cert(*rows[2][ip], strict=True)}⟩ hs0 hs1) hw0 hw1")
        out.append("\n".join(L))
        stats.append((name, ds, len(P.terms()), nz))
open("ys_leaves.lean","w").write("\n\n".join(out) + "\n")
for x in stats: print(x)
