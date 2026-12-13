import SandpileL8.YWedge

/-!
# Lemma Y (ii)/(iii): geometric layer

Pieces are given by vertex lists. `Hull τ` is the set of points on the nonnegative side of every line functional that
is nonnegative at all vertices of `τ`; it contains `convexHull ℝ τ` and every fan triangle with vertices in `τ`.

* (ii) containment: `sepCert_of` packages a line certificate (vertex inequalities, a nondegenerate vertex triple of the
  piece, distinct line points) into `SepCert`, the hypothesis of `subset_InU_of_certs` (`YWedge.lean`).
* (iii) disjointness: two pieces separated by a line through two distinct points have disjoint interiors; finite unions
  of pairwise separated pieces have disjoint interiors (`interior_inter_empty_of_sep`), because the intersection lies in a
  finite union of lines, which is nowhere dense.
-/

namespace SandpileL8.YSide

open SandpileL8.CertPilot (orient)

/-- Generalised hull of a vertex list (intersection of the closed half-planes of line functionals nonnegative on it). -/
def Hull (τ : List Pt) : Set Pt := {y | ∀ a b : Pt, ∀ sg : ℝ, (∀ p ∈ τ, 0 ≤ lf a b sg p) → 0 ≤ lf a b sg y}

theorem lf_combo (a b : Pt) (sg : ℝ) (x y : Pt) (α β : ℝ) (h : α + β = 1) :
    lf a b sg (α • x + β • y) = α * lf a b sg x + β * lf a b sg y := by
  have : α = 1 - β := by linarith
  subst this
  simp only [lf, orient, Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]; ring

theorem convex_Hull (τ : List Pt) : Convex ℝ (Hull τ) := by
  intro x hx y hy α β hα hβ hab a b sg h
  rw [lf_combo a b sg x y α β hab]
  have := hx a b sg h; have := hy a b sg h
  positivity

theorem mem_Hull_of_mem {τ : List Pt} {p : Pt} (hp : p ∈ τ) : p ∈ Hull τ := fun _ _ _ h => h p hp

theorem convexHull_subset_Hull (τ : List Pt) : convexHull ℝ {p | p ∈ τ} ⊆ Hull τ :=
  convexHull_min (fun _ hp => mem_Hull_of_mem hp) (convex_Hull τ)

theorem fanTri_subset_Hull {τ : List Pt} {v a b : Pt} (hv : v ∈ τ) (ha : a ∈ τ) (hb : b ∈ τ) {y : Pt}
    (hy : FanTri v a b y) : y ∈ Hull τ := by
  obtain ⟨α, β, γ, hα, hβ, hγ, hs, rfl⟩ := hy
  intro p q sg h
  have e : lf p q sg (α * v.1 + β * a.1 + γ * b.1, α * v.2 + β * a.2 + γ * b.2) =
      α * lf p q sg v + β * lf p q sg a + γ * lf p q sg b := by
    have : α = 1 - β - γ := by linarith
    subst this; simp only [lf, orient]; ring
  rw [e]
  have := h v hv; have := h a ha; have := h b hb
  positivity

/-- Centroid of three points. -/
noncomputable def c3 (p q r : Pt) : Pt := ((p.1 + q.1 + r.1) / 3, (p.2 + q.2 + r.2) / 3)

theorem lf_c3 (a b : Pt) (sg : ℝ) (p q r : Pt) :
    lf a b sg (c3 p q r) = (lf a b sg p + lf a b sg q + lf a b sg r) / 3 := by
  simp only [lf, orient, c3]; ring

theorem c3_mem_Hull {τ : List Pt} {p q r : Pt} (hp : p ∈ τ) (hq : q ∈ τ) (hr : r ∈ τ) : c3 p q r ∈ Hull τ := by
  intro a b sg h
  rw [lf_c3]
  have := h p hp; have := h q hq; have := h r hr
  positivity

/-- Three zeros of a line functional through two distinct points are collinear (Cramer). -/
theorem lf_pos_c3 {a b p q r : Pt} {sg : ℝ} (hsg : sg ≠ 0) (hab : a ≠ b) (hD : 0 < orient p q r)
    (hp : 0 ≤ lf a b sg p) (hq : 0 ≤ lf a b sg q) (hr : 0 ≤ lf a b sg r) : 0 < lf a b sg (c3 p q r) := by
  rw [lf_c3]
  by_contra hc
  push_neg at hc
  have hp0 : lf a b sg p = 0 := by linarith
  have hq0 : lf a b sg q = 0 := by linarith
  have hr0 : lf a b sg r = 0 := by linarith
  simp only [lf, mul_eq_zero, hsg, false_or] at hp0 hq0 hr0
  have e1 : orient a b p * (q.1 - r.1) + orient a b q * (r.1 - p.1) + orient a b r * (p.1 - q.1) =
      (a.1 - b.1) * orient p q r := by simp only [orient]; ring
  have e2 : orient a b p * (q.2 - r.2) + orient a b q * (r.2 - p.2) + orient a b r * (p.2 - q.2) =
      (a.2 - b.2) * orient p q r := by simp only [orient]; ring
  rw [hp0, hq0, hr0] at e1 e2
  have h1 : a.1 - b.1 = 0 := by
    rcases mul_eq_zero.mp (by linarith : (a.1 - b.1) * orient p q r = 0) with h | h
    · exact h
    · exact absurd h hD.ne'
  have h2 : a.2 - b.2 = 0 := by
    rcases mul_eq_zero.mp (by linarith : (a.2 - b.2) * orient p q r = 0) with h | h
    · exact h
    · exact absurd h hD.ne'
  exact hab (Prod.ext (by linarith) (by linarith))

theorem ne_of_orient_pos {a b z : Pt} (h : 0 < orient a b z) : a ≠ b := by
  intro e; rw [e] at h; simp only [orient, sub_self, zero_mul, mul_zero] at h; exact lt_irrefl 0 h

/-- **Containment certificate** for a piece `τ` with nondegenerate vertex triple `p, q, r`, witness `c3 p q r`. -/
theorem sepCert_of {τ : List Pt} {p q r : Pt} (hp : p ∈ τ) (hq : q ∈ τ) (hr : r ∈ τ) (hD : 0 < orient p q r)
    {R : Pt → Prop} {a b : Pt} {sg : ℝ} (hsg : sg ≠ 0) (hab : a ≠ b) (hτ : ∀ y ∈ τ, 0 ≤ lf a b sg y)
    (hR : ∀ x, R x → lf a b sg x ≤ 0) : SepCert (Hull τ) (c3 p q r) R :=
  ⟨a, b, sg, fun _ hy => hy a b sg hτ, lf_pos_c3 hsg hab hD (hτ p hp) (hτ q hq) (hτ r hr), hR⟩

/-! ## Disjointness -/

/-- A line functional through two distinct points is positive at interior points of a set where it is nonnegative. -/
theorem lf_pos_of_interior {S : Set Pt} {a b : Pt} {sg : ℝ} (hsg : sg ≠ 0) (hab : a ≠ b)
    (hS : ∀ y ∈ S, 0 ≤ lf a b sg y) {y : Pt} (hy : y ∈ interior S) : 0 < lf a b sg y := by
  -- gradient direction g of `lf`; `lf (y - ε g) = lf y - ε |g|²`
  set g : Pt := (-(sg * (b.2 - a.2)), sg * (b.1 - a.1)) with hg
  have hg2 : 0 < g.1 ^ 2 + g.2 ^ 2 := by
    by_contra h0
    push_neg at h0
    have e1 : g.1 = 0 := by nlinarith [sq_nonneg g.1, sq_nonneg g.2]
    have e2 : g.2 = 0 := by nlinarith [sq_nonneg g.1, sq_nonneg g.2]
    simp only [hg, neg_eq_zero, mul_eq_zero, hsg, false_or] at e1 e2
    exact hab (Prod.ext (by linarith) (by linarith))
  have hlin : ∀ ε : ℝ, lf a b sg (y - ε • g) = lf a b sg y - ε * (g.1 ^ 2 + g.2 ^ 2) := by
    intro ε; simp only [lf, orient, hg, Prod.fst_sub, Prod.snd_sub, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]; ring
  have hcont : Continuous (fun ε : ℝ => y - ε • g) := by fun_prop
  have hmem : interior S ∈ nhds (y - (0:ℝ) • g) := by simpa using isOpen_interior.mem_nhds hy
  have hev := (hcont.tendsto 0).eventually_mem hmem
  obtain ⟨ε, hε, hε'⟩ := ((hev.filter_mono nhdsWithin_le_nhds).and self_mem_nhdsWithin).exists
    (f := nhdsWithin (0:ℝ) (Set.Ioi 0))
  have := hS _ (interior_subset hε)
  rw [hlin] at this
  have hε'' : (0:ℝ) < ε := hε'
  nlinarith [mul_pos hε'' hg2]

/-- A line through two distinct points has empty interior. -/
theorem interior_line_empty {a b : Pt} (hab : a ≠ b) : interior {y : Pt | orient a b y = 0} = ∅ := by
  ext y
  simp only [Set.mem_empty_iff_false, iff_false]
  intro hy
  have := lf_pos_of_interior (sg := 1) one_ne_zero hab (S := {y : Pt | orient a b y = 0})
    (fun z hz => by simp only [lf, one_mul]; exact le_of_eq hz.symm) hy
  have h0 : y ∈ {y : Pt | orient a b y = 0} := interior_subset hy
  simp only [Set.mem_setOf_eq] at h0
  simp only [lf, one_mul] at this; linarith

/-- Two sets on opposite closed sides of a line through two distinct points meet only on the line. -/
def Separated (S T : Set Pt) : Prop :=
  ∃ a b : Pt, ∃ sg : ℝ, sg ≠ 0 ∧ a ≠ b ∧ (∀ y ∈ S, 0 ≤ lf a b sg y) ∧ ∀ y ∈ T, lf a b sg y ≤ 0

theorem separated_of {τ1 τ2 : List Pt} {a b : Pt} {sg : ℝ} (hsg : sg ≠ 0) (hab : a ≠ b)
    (h1 : ∀ y ∈ τ1, 0 ≤ lf a b sg y) (h2 : ∀ y ∈ τ2, 0 ≤ lf a b (-sg) y) : Separated (Hull τ1) (Hull τ2) := by
  refine ⟨a, b, sg, hsg, hab, fun y hy => hy a b sg h1, fun y hy => ?_⟩
  have := hy a b (-sg) h2
  simp only [lf] at this ⊢; linarith

/-- A finite union of closed sets with empty interiors has empty interior. -/
theorem interior_iUnion_empty {ι : Type} [Finite ι] (L : ι → Set Pt) (hc : ∀ i, IsClosed (L i))
    (he : ∀ i, interior (L i) = ∅) : interior (⋃ i, L i) = ∅ := by
  classical
  cases nonempty_fintype ι
  have key : ∀ s : Finset ι, interior (⋃ i ∈ s, L i) = ∅ := by
    intro s
    induction s using Finset.induction_on with
    | empty => simp
    | insert a s _ ih =>
      rw [Finset.set_biUnion_insert, interior_union_isClosed_of_interior_empty (hc a) ih, he a]
  simpa using key Finset.univ

/-- **Interior-disjointness of finite unions** of pairwise separated pieces. -/
theorem interior_inter_empty_of_sep {ι κ : Type} [Finite ι] [Finite κ] (A : ι → Set Pt) (B : κ → Set Pt)
    (h : ∀ i j, Separated (A i) (B j)) : interior (⋃ i, A i) ∩ interior (⋃ j, B j) = ∅ := by
  choose a b sg hsg hab hA hB using h
  have hsub : (⋃ i, A i) ∩ (⋃ j, B j) ⊆ ⋃ ij : ι × κ, {y : Pt | orient (a ij.1 ij.2) (b ij.1 ij.2) y = 0} := by
    rintro y ⟨hy1, hy2⟩
    simp only [Set.mem_iUnion] at hy1 hy2 ⊢
    obtain ⟨i, hi⟩ := hy1; obtain ⟨j, hj⟩ := hy2
    refine ⟨(i, j), ?_⟩
    have e1 := hA i j y hi; have e2 := hB i j y hj
    have : lf (a i j) (b i j) (sg i j) y = 0 := le_antisymm e2 e1
    simp only [lf, mul_eq_zero, hsg i j, false_or] at this
    exact this
  have hint := interior_iUnion_empty (fun ij : ι × κ => {y : Pt | orient (a ij.1 ij.2) (b ij.1 ij.2) y = 0})
    (fun ij => isClosed_eq (continuous_orient _ _) continuous_const)
    (fun ij => interior_line_empty (hab ij.1 ij.2))
  rw [← interior_inter]
  exact Set.subset_eq_empty (interior_mono hsub) hint

/-! ## The statement -/

/-- **Lemma Y (ii)/(iii)** (L11 `yside_hex_proof.py`, re-certified on the real pieces in `ystrict_proof.py`) for the node
`(t, r, q)` with fan choices `fP`, `fL`, `fR` (the same objects as in `YStrict`): with `U_P, U_L, U_R` the fan unions and
`Z = conv(hexY)` the fill hexagon,
(ii) `U_L ⊆ U_P`, `U_R ⊆ U_P`, `Z ⊆ U_P`; (iii) `U_L`, `U_R`, `Z` have pairwise disjoint interiors. -/
def LemmaY (t r q : ℝ) (fP fL fR : FanSpec) : Prop :=
  let o : Pt := (0, 0)
  let dX := 1 - q
  let dY := q
  let P := fanOf (polyOf (contY t r dX dY o) fP.1) fP.2
  let L := fanOf (polyOf (contL t r dX dY o) fL.1) fL.2
  let R := fanOf (polyOf (contR t r dX dY o) fR.1) fR.2
  let Z := convexHull ℝ (Set.range (hexY t r dX dY o))
  (∀ y, InU L.1 L.2 y → InU P.1 P.2 y) ∧ (∀ y, InU R.1 R.2 y → InU P.1 P.2 y) ∧ (∀ y ∈ Z, InU P.1 P.2 y) ∧
  interior {y | InU L.1 L.2 y} ∩ interior {y | InU R.1 R.2 y} = ∅ ∧
  interior Z ∩ interior {y | InU L.1 L.2 y} = ∅ ∧ interior Z ∩ interior {y | InU R.1 R.2 y} = ∅

/-- On the real parameter set there are fan choices satisfying both S1-S4 (`YStrict`) and Lemma Y (ii)/(iii). -/
def LemmaYTheorem : Prop :=
  ∀ r q : ℝ, 0 < r → 0 < q → q < 1 → RealParam r q →
    ∃ fP fL fR, YStrict tau r q fP fL fR ∧ LemmaY tau r q fP fL fR

end SandpileL8.YSide
