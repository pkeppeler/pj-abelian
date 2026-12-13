"""M2: the 19 band-0 leaves as checker certificates."""
import pickle, sympy as sp
t,s,w=sp.symbols('t s w')
D=pickle.load(open("ys_leaves.pkl","rb"))
out=[]
names=[]
for (lab,pnt,cont),(fan,recs) in D["OUT"].items():
    for idx,r in enumerate(recs):
        P=sp.Poly(sp.sympify(r["p"].replace('^','**')),t,s,w)
        L=sp.ilcm(*[sp.Rational(c).q for c in P.coeffs()])
        ds=P.degree(s); dw=P.degree(w)
        rows=[]
        for i in range(ds+1):
            row=[]
            for j in range(dw+1):
                c=[int(P.coeff_monomial(t**k*s**i*w**j)*L) for k in range(3)]
                row.append("⟨%d, %d, %d⟩"%tuple(c))
            rows.append("["+", ".join(row)+"]")
        nm=f"k0_{lab}_{pnt}_{cont}_{idx}"
        names.append(nm)
        out.append(f"""/-- {lab}: `{pnt}` vs `U_{cont}`, band 0, strict test {idx} (`ys0_{lab}_{pnt}_{cont}_{idx}` scaled by {L}). -/
def {nm}_P : List (List QT) := [{(','+chr(10)+'  ').join(rows)}]

theorem {nm}_check : checkBox {ds} {dw} {nm}_P true true true false .leaf = true := by decide +kernel

theorem {nm} {{s w : ℝ}} (hs0 : 0 < s) (hs1 : s < 1) (hw0 : 0 < w) (hw1 : w ≤ 1) : 0 < eval2 {nm}_P s w :=
  band0_pos {nm}_check hs0 hs1 hw0 hw1
""")
head='''import SandpileL8.Checker

/-!
# L8 M2: the 19 band-0 Y-side leaves of `YLeaves.lean`, re-proved with the reflective checker

Same polynomials as `YLeaves.lean` (each scaled by a positive integer to integer coefficients), as checker data
`List (List QT)` (`Σ_i s^i Σ_j (a + b tau + c tau^2) w^j`). Each `*_check` is one kernel computation
(`decide +kernel`): the strict Bernstein criterion on `[0,1]^2` with `s = 0`, `s = 1`, `w = 0` open (band 0 of
`ystrict_proof.py`: `s ∈ (0,1)`, `q = 0` excluded, top curve included). `checkBox_sound` turns it into positivity.
-/

namespace SandpileL8.YLeavesK

open SandpileL8.Checker

theorem band0_pos {ds dw : Nat} {P : List (List QT)} (h : checkBox ds dw P true true true false .leaf = true)
    {s w : ℝ} (hs0 : 0 < s) (hs1 : s < 1) (hw0 : 0 < w) (hw1 : w ≤ 1) : 0 < eval2 P s w :=
  checkBox_sound h hs0.le hs1.le hw0.le hw1 (fun _ => hs0.ne') (fun _ => hs1.ne) (fun _ => hw0.ne')
    (fun h => by simp at h)

'''
open("SandpileL8/YLeavesK.lean","w").write(head+"\n".join(out)+"\nend SandpileL8.YLeavesK\n")
print(len(names))
