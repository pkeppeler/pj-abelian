import L37LPS.Prop28
import L37LPS.Packing
import TauCeti.Topology.FilledHull

/-!
# LPS GAFA sec. 5 and 7: definitions, and the statements C1(b), C1(d)-(f) as named Props

Source: Levine-Pegden-Smart, "Apollonian structure in the abelian sandpile", arXiv 1208.4839**v2**,
secs. 2.2, 4, 5, 7. Circles here are proper circles (centre `c`, radius `r > 0`). Every circle that Defs 5.1-5.8
and Thms 7.1-7.2 attach a matrix `m(C)` or a centre to is proper; lines enter LPS's packings only as generators,
and m(C) is defined for proper circles only. "Region enclosed by" a closed curve is TauCeti's `filledHull`, as in L33.

Every definition below follows the printed text. The places where we had to choose a reading are marked READING
and listed in STATUS.md for the referee.
-/

namespace L37

open Complex Set Metric Matrix

noncomputable section

/-- A proper circle (validity `0 < r` is part of every predicate below). -/
structure PC where
  c : ℂ
  r : ℝ

/-- External tangency of proper circles. -/
def ExtTan (A B : PC) : Prop := 0 < A.r ∧ 0 < B.r ∧ dist A.c B.c = A.r + B.r

/-- Pairwise externally tangent triple. -/
def PairExt (A B C : PC) : Prop := ExtTan A B ∧ ExtTan B C ∧ ExtTan C A

/-- **Successor** (GAFA sec. 4): the Soddy circle of a pairwise externally tangent triple that lies in the
bounded region. READING: it is the smallest circle externally tangent to all three. The other Soddy circle
lies in the unbounded region and is larger, or is a line, or is internally tangent; circles through a contact
point cannot be externally tangent to both circles there. -/
def IsSucc (A B C D : PC) : Prop :=
  ExtTan D A ∧ ExtTan D B ∧ ExtTan D C ∧ ∀ E : PC, ExtTan E A → ExtTan E B → ExtTan E C → D.r ≤ E.r

/-- The **downward Apollonian packing** `A⁻(C₁, C₂, C₃)`: least set containing the triple and closed under
adding successors of its pairwise (externally) tangent triples. -/
inductive InDown (C₁ C₂ C₃ : PC) : PC → Prop
  | one : InDown C₁ C₂ C₃ C₁
  | two : InDown C₁ C₂ C₃ C₂
  | three : InDown C₁ C₂ C₃ C₃
  | succ {A B C D : PC} : InDown C₁ C₂ C₃ A → InDown C₁ C₂ C₃ B → InDown C₁ C₂ C₃ C →
      PairExt A B C → IsSucc A B C D → InDown C₁ C₂ C₃ D

/-- GAFA sec. 5: the family `𝒞` for `(C₀, C₁, C₂)`: least set containing `C₁, C₂` with `s(C, C') ∈ 𝒞` for
tangent `C, C' ∈ 𝒞`, where `s(C, C')` is the successor of `(C₀, C, C')`. -/
inductive InFam (C₀ C₁ C₂ : PC) : PC → Prop
  | one : InFam C₀ C₁ C₂ C₁
  | two : InFam C₀ C₁ C₂ C₂
  | succ {C C' D : PC} : InFam C₀ C₁ C₂ C → InFam C₀ C₁ C₂ C' → ExtTan C C' → IsSucc C₀ C C' D →
      InFam C₀ C₁ C₂ D

/-- `ℓ^{1/2}(C)` w.r.t. `C₀`: the real line spanned by a complex square root of `v(C) = c − c₀`. -/
def halfLine (C₀ C : PC) : Set ℂ := {z | ∃ w : ℂ, w ^ 2 = C.c - C₀.c ∧ ∃ t : ℝ, z = t * w}

/-- **Def. 5.1** (Apollonian curve for `(C₀, C₁, C₂)`). `α` gives the angle `α(C)` of `v(C) = c − c₀`, as a real
lift; `γ` is the curve on `[α(C₁), α(C₂)]`.
READING: LPS write the domain as `[α(C₁), α(C₂)]`. We allow either order (`uIcc`). We require
`|α(C₂) − α(C₁)| < π`, because the tangency points of `𝒞` on `C₀` lie on the arc between those of `C₁` and `C₂`
that faces the interstice, and that arc subtends the angle at `c₀` of the triangle of centres, which is `< π`.
We also require `α(C)` for `C ∈ 𝒞` to lie in that interval. -/
def IsApCurve (C₀ C₁ C₂ : PC) (α : PC → ℝ) (γ : ℝ → ℂ) : Prop :=
  PairExt C₀ C₁ C₂ ∧ |α C₂ - α C₁| < Real.pi ∧
  (∀ C, InFam C₀ C₁ C₂ C →
    α C ∈ uIcc (α C₁) (α C₂) ∧ ((‖C.c - C₀.c‖ : ℝ) : ℂ) * exp (α C * I) = C.c - C₀.c) ∧
  ContinuousOn γ (uIcc (α C₁) (α C₂)) ∧
  ∀ C C' D, InFam C₀ C₁ C₂ C → InFam C₀ C₁ C₂ C' → ExtTan C C' → IsSucc C₀ C C' D →
    γ (α C) - γ (α C') ∈ halfLine C₀ D

/-- `γ` has, at the parameter `a`, a tangent line at angle `θ` (secant directions converge to `e^{iθ}ℝ`). -/
def HasTangentAngle (γ : ℝ → ℂ) (S : Set ℝ) (a θ : ℝ) : Prop :=
  ∀ ε > 0, ∃ δ > 0, ∀ b ∈ S, 0 < |b - a| → |b - a| < δ →
    γ b ≠ γ a ∧ |((γ b - γ a) * exp (-(θ * I))).im| ≤ ε * ‖γ b - γ a‖

/-- **C1(b): LPS GAFA Thm. 5.5.** "The image of an Apollonian curve γ corresponding to `(C₀, C₁, C₂)` has a
unique tangent line at each point `γ(α)`. This line is at angle `α/2` to the positive x-axis."
(The sentence "In particular, γ is a convex curve" is a consequence and is not part of this Prop.) -/
def GAFA_Thm_5_5 : Prop :=
  ∀ (C₀ C₁ C₂ : PC) (α : PC → ℝ) (γ : ℝ → ℂ), IsApCurve C₀ C₁ C₂ α γ →
    ∀ a ∈ uIcc (α C₁) (α C₂), HasTangentAngle γ (uIcc (α C₁) (α C₂)) a (a / 2)

/-- The image of an Apollonian curve. -/
def curveImg (α : PC → ℝ) (γ : ℝ → ℂ) (C₁ C₂ : PC) : Set ℂ := γ '' uIcc (α C₁) (α C₂)

/-- **Def. 5.6** (Apollonian triangle). `T` is the Apollonian triangle for the externally tangent triple
`C₁, C₂, C₃` and the circle `C₀` externally tangent to each of them, with vertices `v₁, v₂, v₃`
(`vₖ` is the common endpoint at `Cₖ`). It is the region enclosed by the images of the Apollonian curves
`γ₁₂, γ₂₃, γ₃₁` for `(C₀, C₁, C₂)`, `(C₀, C₂, C₃)`, `(C₀, C₃, C₁)`, with `γᵢⱼ(α(Cⱼ)) = γⱼₖ(α(Cⱼ))`.
READING: "the bounded region enclosed by" is `filledHull` of the union of the three images (closed, boundary
included). -/
def IsApTri (C₀ C₁ C₂ C₃ : PC) (T : Set ℂ) (v₁ v₂ v₃ : ℂ) : Prop :=
  ∃ (α₁₂ α₂₃ α₃₁ : PC → ℝ) (γ₁₂ γ₂₃ γ₃₁ : ℝ → ℂ),
    IsApCurve C₀ C₁ C₂ α₁₂ γ₁₂ ∧ IsApCurve C₀ C₂ C₃ α₂₃ γ₂₃ ∧ IsApCurve C₀ C₃ C₁ α₃₁ γ₃₁ ∧
    γ₁₂ (α₁₂ C₁) = v₁ ∧ γ₃₁ (α₃₁ C₁) = v₁ ∧ γ₁₂ (α₁₂ C₂) = v₂ ∧ γ₂₃ (α₂₃ C₂) = v₂ ∧
    γ₂₃ (α₂₃ C₃) = v₃ ∧ γ₃₁ (α₃₁ C₃) = v₃ ∧
    T = TauCeti.filledHull (curveImg α₁₂ γ₁₂ C₁ C₂ ∪ curveImg α₂₃ γ₂₃ C₂ C₃ ∪ curveImg α₃₁ γ₃₁ C₃ C₁)

/-- `d ≠ 0` is a tangent direction of `γ` at the parameter `a` (secants from `γ(a)` converge to `ℝd`). -/
def TangentDir (γ : ℝ → ℂ) (S : Set ℝ) (a : ℝ) (d : ℂ) : Prop :=
  d ≠ 0 ∧ ∀ ε > 0, ∃ δ > 0, ∀ b ∈ S, 0 < |b - a| → |b - a| < δ →
    γ b ≠ γ a ∧ |((γ b - γ a) * (starRingEnd ℂ) d).im| ≤ ε * ‖γ b - γ a‖ * ‖d‖

/-- **Def. 5.7** (degenerate Apollonian triangle) for the pairwise tangent `(C₁, C₂, C₃)`: the compact region
enclosed by the image of the Apollonian curve `γ` for `(C₁, C₂, C₃)` and the tangent lines to `γ` at its
endpoints `p₂ = γ(α(C₂))`, `p₃ = γ(α(C₃))`. They meet at `q`, so the region is bounded by the curve and the
segments `[p₂, q]`, `[q, p₃]`. Its vertices are `p₂, p₃`. -/
def IsDegTri (C₁ C₂ C₃ : PC) (V : Set ℂ) (p₂ p₃ : ℂ) : Prop :=
  ∃ (α : PC → ℝ) (γ : ℝ → ℂ) (q : ℂ) (d₂ d₃ : ℂ) (t₂ t₃ : ℝ),
    IsApCurve C₁ C₂ C₃ α γ ∧ γ (α C₂) = p₂ ∧ γ (α C₃) = p₃ ∧
    TangentDir γ (uIcc (α C₂) (α C₃)) (α C₂) d₂ ∧ TangentDir γ (uIcc (α C₂) (α C₃)) (α C₃) d₃ ∧
    q = p₂ + t₂ * d₂ ∧ q = p₃ + t₃ * d₃ ∧
    V = TauCeti.filledHull (curveImg α γ C₂ C₃ ∪ segment ℝ p₂ q ∪ segment ℝ q p₃)

/-- Membership in `A⁻(C₁, C₂, C₃) \ {C₁, C₂, C₃}`. -/
def InDownProper (C₁ C₂ C₃ C : PC) : Prop := InDown C₁ C₂ C₃ C ∧ C ≠ C₁ ∧ C ≠ C₂ ∧ C ≠ C₃

/-- **Def. 5.8** (Apollonian triangulation for the externally tangent triple `{C₁, C₂, C₃}`).
- `T C` is the piece of circle `C`, and `vtx C` is its set of vertices.
- For `C ∈ A⁻ \ {C₁, C₂, C₃}`, `T C` is the (proper) Apollonian triangle of the triple `{A, B, D} ⊆ A⁻` whose
  successor is `C`, taken with `C₀ = C`.
- For `C = Cᵢ`, `T C` is the degenerate triangle of `(Cᵢ, Cⱼ, Cₖ)`.
- Disjoint circles have disjoint pieces.
- For tangent `C, C'` with `r(C') ≤ r(C)`, `T C' ∩ T C` is a single vertex of `T C'`, and the boundary curves meet
  at right angles.
- `S` is the union of the pieces.
READING (right angles): we use LPS's Remark 5.9 form. The common point is `γ(α(C'))` for a boundary curve `γ` of
`T C` with respect to `C` (an Apollonian curve for some `(C, A, B)` whose family contains `C'`). -/
def IsApTriangulation (C₁ C₂ C₃ : PC) (T : PC → Set ℂ) (vtx : PC → Set ℂ) (S : Set ℂ) : Prop :=
  PairExt C₁ C₂ C₃ ∧
  (∀ C, InDownProper C₁ C₂ C₃ C → ∃ A B D : PC, InDown C₁ C₂ C₃ A ∧ InDown C₁ C₂ C₃ B ∧
      InDown C₁ C₂ C₃ D ∧ PairExt A B D ∧ IsSucc A B D C ∧
      ∃ v₁ v₂ v₃, IsApTri C A B D (T C) v₁ v₂ v₃ ∧ vtx C = {v₁, v₂, v₃}) ∧
  (∃ a b : ℂ, IsDegTri C₁ C₂ C₃ (T C₁) a b ∧ vtx C₁ = {a, b}) ∧
  (∃ a b : ℂ, IsDegTri C₂ C₃ C₁ (T C₂) a b ∧ vtx C₂ = {a, b}) ∧
  (∃ a b : ℂ, IsDegTri C₃ C₁ C₂ (T C₃) a b ∧ vtx C₃ = {a, b}) ∧
  (∀ C C', InDown C₁ C₂ C₃ C → InDown C₁ C₂ C₃ C' →
      Disjoint (sphere C.c C.r) (sphere C'.c C'.r) → Disjoint (T C) (T C')) ∧
  (∀ C C', InDown C₁ C₂ C₃ C → InDown C₁ C₂ C₃ C' → ExtTan C C' → C'.r ≤ C.r →
      ∃ v ∈ vtx C', T C ∩ T C' = {v} ∧
        ∃ (A B : PC) (α : PC → ℝ) (γ : ℝ → ℂ), IsApCurve C A B α γ ∧ InFam C A B C' ∧
          curveImg α γ A B ⊆ T C ∧ γ (α C') = v) ∧
  S = ⋃ C ∈ {C | InDown C₁ C₂ C₃ C}, T C

/-- **C1(d): LPS GAFA Thm. 7.1.** "To any mutually externally tangent circles `C₁, C₂, C₃` in an Apollonian
circle packing A, there exists a corresponding Apollonian triangulation S. Moreover, the closure of S is
convex." (Any three mutually externally tangent circles generate an Apollonian packing, so "in A" is no extra
condition.) -/
def GAFA_Thm_7_1 : Prop :=
  ∀ C₁ C₂ C₃ : PC, PairExt C₁ C₂ C₃ →
    ∃ (T : PC → Set ℂ) (vtx : PC → Set ℂ) (S : Set ℂ),
      IsApTriangulation C₁ C₂ C₃ T vtx S ∧ Convex ℝ (closure S)

/-- `u ∈ C^{1,1}(K)` on a set: a derivative field that is Lipschitz on `K` and is a derivative of `u` within `K`
at every point of `K`. -/
def IsC11On (u : ℂ → ℝ) (K : Set ℂ) : Prop :=
  ∃ (Du : ℂ → ℂ →L[ℝ] ℝ) (L : NNReal), LipschitzOnWith L Du K ∧ ∀ x ∈ K, HasFDerivWithinAt u (Du x) K x

/-- **C1(e): LPS GAFA Thm. 7.2.** "For any Apollonian triangulation S there is a piecewise quadratic C^{1,1}
map `u : S̄ → ℝ` such that for each Apollonian triangle `T_C` comprising S, the Hessian `D²u` is constant and
equal to `m(C)` in the interior of `T_C`."
READING: "piecewise quadratic, with `D²u = m(C)` in the interior of `T_C`" means `u` agrees on `interior (T C)`
with a quadratic polynomial whose Hessian matrix is `m(C)`. -/
def GAFA_Thm_7_2 : Prop :=
  ∀ (C₁ C₂ C₃ : PC) (T : PC → Set ℂ) (vtx : PC → Set ℂ) (S : Set ℂ),
    IsApTriangulation C₁ C₂ C₃ T vtx S →
    ∃ u : ℂ → ℝ, IsC11On u (closure S) ∧
      ∀ C, InDown C₁ C₂ C₃ C → ∃ (b : ℂ →L[ℝ] ℝ) (k : ℝ),
        ∀ x ∈ interior (T C),
          u x = (1 / 2 : ℝ) * (![x.re, x.im] ⬝ᵥ (mC C.c C.r *ᵥ ![x.re, x.im])) + b x + k

/-- **C1(f): LPS GAFA sec. 7.2.** "S is a full-measure subset of its convex closure Z." -/
def GAFA_Sec_7_2 : Prop :=
  ∀ (C₁ C₂ C₃ : PC) (T : PC → Set ℂ) (vtx : PC → Set ℂ) (S : Set ℂ),
    IsApTriangulation C₁ C₂ C₃ T vtx S → MeasureTheory.volume (closure S \ S) = 0

end

end L37
