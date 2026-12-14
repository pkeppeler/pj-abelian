import L33Topology.G3
import L33Topology.GraphArc

/-!
# C2. The seam as a continuous graph (L10 NOTES 1.2, Theorem 1 (b)-(d)); discharges L33's `SeamInput`

L10 NOTES 1.2, Theorem 1:
"(b) X and Y extend from the Farey points to continuous, strictly increasing functions [...]
(c) S_xi = (X + Y)/2 is strictly increasing, and for all c < c': |S_eta(c') - S_eta(c)| < S_xi(c') - S_xi(c).
(d) Hence the seam is the graph eta = f(xi) of a function f [...]."

We work in L33's model of the Stern-Brocot tree of one unit interval (L33 `G3.lean`): a node state
`St = (Xa, Ya, r, dX, dY)` (left endpoint `(X(a), Y(a))`, ratio `r = k_b/k_a`, increments), the mediant step
`gStep t` (`false` = `[a, m]`, `true` = `[m, b]`, with the mediant rule `sX`, `sY`), `gNode t p` = the node at path
`p`. The seam point of an endpoint `(X, Y)` is `((X + Y)/2, (X - Y)/2)`.

Results (for any `t > 1` and any valid root, i.e. `r, dX, dY > 0`; L10 uses `t = tau`):
* `comonoX`, `comonoY`: the endpoints of all nodes are comonotone in `(X, Y)` (L10 Thm 1 (b)-(c) at Farey points).
* `seamF root ξ = X̂(ξ) - ξ`, where `X̂(ξ) = sup {X(P) : P a node endpoint with ξ(P) ≤ ξ}` (a definition, not an
  input).
* `seamF_continuousOn`: `seamF` is continuous on the root's ξ-range (L10 Thm 1 (b)/(d): continuity).
* `seamF_S`, `seamF_Sb`: every node seam point `S`, `Sb` is on the graph.
* `seamF_rect`: over a node's ξ-range the graph lies in the node's seam rectangle.
* `seamInput_fields`: the three facts in the exact form of the fields `cont`, `onS`, `onSb`, `rect` of L33's
  `Package.SeamInput` (applied with `Fl.f = seamF t root`).
-/

namespace L36.SeamGraph

open Set Filter Topology L33 L33.G3 L33.Seam

/-- X coordinate of the left (`false`) or right (`true`) endpoint of a node. -/
noncomputable def eX (s : St) (e : Bool) : ℝ := if e then s.Xa + s.dX else s.Xa
/-- Y coordinate of an endpoint. -/
noncomputable def eY (s : St) (e : Bool) : ℝ := if e then s.Ya + s.dY else s.Ya
/-- ξ coordinate of an endpoint, `(X + Y)/2`. -/
noncomputable def eXi (s : St) (e : Bool) : ℝ := (eX s e + eY s e) / 2

@[simp] lemma eX_false (s : St) : eX s false = s.Xa := rfl
@[simp] lemma eX_true (s : St) : eX s true = s.Xa + s.dX := rfl
@[simp] lemma eY_false (s : St) : eY s false = s.Ya := rfl
@[simp] lemma eY_true (s : St) : eY s true = s.Ya + s.dY := rfl

variable {t : ℝ}

lemma gNode_nil (s : St) : gNode t [] s = s := rfl
lemma gNode_cons (b : Bool) (q : List Bool) (s : St) : gNode t (b :: q) s = gNode t q (gStep t s b) := rfl

lemma valid_gStep (ht : 1 < t) {s : St} (hs : Valid s) (b : Bool) : Valid (gStep t s b) :=
  (step_valid_sub ht hs b).1

/-- Every endpoint of every descendant lies in the closed box of the node. -/
lemma box (ht : 1 < t) {s : St} (hs : Valid s) (p : List Bool) (e : Bool) :
    s.Xa ≤ eX (gNode t p s) e ∧ eX (gNode t p s) e ≤ s.Xa + s.dX ∧
    s.Ya ≤ eY (gNode t p s) e ∧ eY (gNode t p s) e ≤ s.Ya + s.dY := by
  obtain ⟨⟨_, hx, hy⟩, h1, h2, h3, h4⟩ := node_valid_sub ht p s hs
  cases e <;> simp only [eX_false, eX_true, eY_false, eY_true] <;>
    refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

lemma step_false_Xa (s : St) : (gStep t s false).Xa = s.Xa := rfl
lemma step_false_Ya (s : St) : (gStep t s false).Ya = s.Ya := rfl
lemma step_false_dX (s : St) : (gStep t s false).dX = sX s.r t * s.dX := rfl
lemma step_false_dY (s : St) : (gStep t s false).dY = sY s.r t * s.dY := rfl
lemma step_true_Xa (s : St) : (gStep t s true).Xa = s.Xa + sX s.r t * s.dX := rfl
lemma step_true_Ya (s : St) : (gStep t s true).Ya = s.Ya + sY s.r t * s.dY := rfl
lemma step_true_dX (s : St) : (gStep t s true).dX = (1 - sX s.r t) * s.dX := rfl
lemma step_true_dY (s : St) : (gStep t s true).dY = (1 - sY s.r t) * s.dY := rfl

/-- **Comonotonicity in X** (L10 Thm 1 (b)-(c) at the Farey points): if one endpoint has smaller X than another,
it also has smaller-or-equal Y. -/
theorem comonoX (ht : 1 < t) : ∀ (p : List Bool) (s : St), Valid s → ∀ (p' : List Bool) (e e' : Bool),
    eX (gNode t p s) e < eX (gNode t p' s) e' → eY (gNode t p s) e ≤ eY (gNode t p' s) e' := by
  intro p
  induction p with
  | nil =>
    intro s hs p' e e' hlt
    rw [gNode_nil] at hlt ⊢
    obtain ⟨b1, b2, b3, b4⟩ := box ht hs p' e'
    cases e
    · rw [eY_false]; exact b3
    · rw [eX_true] at hlt; linarith
  | cons b q ih =>
    intro s hs p' e e' hlt
    obtain ⟨c1, c2, c3, c4⟩ := box ht hs (b :: q) e
    cases p' with
    | nil =>
      rw [gNode_nil] at hlt ⊢
      cases e'
      · rw [eX_false] at hlt; linarith
      · rw [eY_true]; exact c4
    | cons b' q' =>
      rw [gNode_cons] at hlt ⊢
      rw [gNode_cons] at hlt ⊢
      have hv := valid_gStep ht hs
      by_cases hbb : b = b'
      · subst hbb; exact ih _ (hv b) q' e e' hlt
      · obtain ⟨hr, hx, hy⟩ := hs
        obtain ⟨⟨a1, a2⟩, ⟨a3, a4⟩, ⟨a5, a6⟩, ⟨a7, a8⟩⟩ := seam_bounds hr ht
        obtain ⟨d1, d2, d3, d4⟩ := box ht (hv b) q e
        obtain ⟨d1', d2', d3', d4'⟩ := box ht (hv b') q' e'
        cases b <;> cases b'
        · exact absurd rfl hbb
        · rw [step_false_Ya, step_false_dY] at d4
          rw [step_true_Ya] at d3'
          linarith
        · rw [step_true_Xa] at d1
          rw [step_false_Xa, step_false_dX] at d2'
          linarith
        · exact absurd rfl hbb

/-- **Comonotonicity in Y.** -/
theorem comonoY (ht : 1 < t) : ∀ (p : List Bool) (s : St), Valid s → ∀ (p' : List Bool) (e e' : Bool),
    eY (gNode t p s) e < eY (gNode t p' s) e' → eX (gNode t p s) e ≤ eX (gNode t p' s) e' := by
  intro p
  induction p with
  | nil =>
    intro s hs p' e e' hlt
    rw [gNode_nil] at hlt ⊢
    obtain ⟨b1, b2, b3, b4⟩ := box ht hs p' e'
    cases e
    · rw [eX_false]; exact b1
    · rw [eY_true] at hlt; linarith
  | cons b q ih =>
    intro s hs p' e e' hlt
    obtain ⟨c1, c2, c3, c4⟩ := box ht hs (b :: q) e
    cases p' with
    | nil =>
      rw [gNode_nil] at hlt ⊢
      cases e'
      · rw [eY_false] at hlt; linarith
      · rw [eX_true]; exact c2
    | cons b' q' =>
      rw [gNode_cons] at hlt ⊢
      rw [gNode_cons] at hlt ⊢
      have hv := valid_gStep ht hs
      by_cases hbb : b = b'
      · subst hbb; exact ih _ (hv b) q' e e' hlt
      · obtain ⟨hr, hx, hy⟩ := hs
        obtain ⟨⟨a1, a2⟩, ⟨a3, a4⟩, ⟨a5, a6⟩, ⟨a7, a8⟩⟩ := seam_bounds hr ht
        obtain ⟨d1, d2, d3, d4⟩ := box ht (hv b) q e
        obtain ⟨d1', d2', d3', d4'⟩ := box ht (hv b') q' e'
        cases b <;> cases b'
        · exact absurd rfl hbb
        · rw [step_false_Xa, step_false_dX] at d2
          rw [step_true_Xa] at d1'
          linarith
        · rw [step_true_Ya] at d3
          rw [step_false_Ya, step_false_dY] at d4'
          linarith
        · exact absurd rfl hbb

/-- Smaller-or-equal ξ forces smaller-or-equal X. -/
lemma eX_le_of_eXi_le (ht : 1 < t) {s : St} (hs : Valid s) {p p' : List Bool} {e e' : Bool}
    (h : eXi (gNode t p' s) e' ≤ eXi (gNode t p s) e) : eX (gNode t p' s) e' ≤ eX (gNode t p s) e := by
  by_contra hlt
  push Not at hlt
  have := comonoX ht p s hs p' e e' hlt
  unfold eXi at h
  linarith

/-! ## The seam function -/

/-- The set of X values of the endpoints with ξ at most `ξ`. -/
def lowSet (t : ℝ) (root : St) (ξ : ℝ) : Set ℝ :=
  {x | ∃ (p : List Bool) (e : Bool), eXi (gNode t p root) e ≤ ξ ∧ x = eX (gNode t p root) e}

/-- `X̂(ξ)`: supremum of the X values of the endpoints with ξ-coordinate at most `ξ`. -/
noncomputable def Xh (t : ℝ) (root : St) (ξ : ℝ) : ℝ := sSup (lowSet t root ξ)

/-- **The seam function** `f(ξ) = X̂(ξ) - ξ` (L10 Thm 1 (d): `η = (X - Y)/2 = X - ξ` on the seam). -/
noncomputable def seamF (t : ℝ) (root : St) (ξ : ℝ) : ℝ := Xh t root ξ - ξ

variable {root : St}

lemma lowSet_bdd (ht : 1 < t) (hr : Valid root) (ξ : ℝ) : BddAbove (lowSet t root ξ) :=
  ⟨root.Xa + root.dX, by rintro x ⟨p, e, -, rfl⟩; exact (box ht hr p e).2.1⟩

lemma lowSet_nonempty {ξ : ℝ} (h : eXi root false ≤ ξ) : (lowSet t root ξ).Nonempty :=
  ⟨eX (gNode t [] root) false, [], false, h, rfl⟩

/-- At an endpoint, `X̂` returns its X. -/
theorem Xh_pt (ht : 1 < t) (hr : Valid root) (p : List Bool) (e : Bool) :
    Xh t root (eXi (gNode t p root) e) = eX (gNode t p root) e := by
  apply le_antisymm
  · refine csSup_le ⟨_, p, e, le_rfl, rfl⟩ ?_
    rintro x ⟨p', e', h, rfl⟩
    exact eX_le_of_eXi_le ht hr h
  · exact le_csSup (lowSet_bdd ht hr _) ⟨p, e, le_rfl, rfl⟩

theorem Xh_mono (ht : 1 < t) (hr : Valid root) {ξ ξ' : ℝ} (h0 : eXi root false ≤ ξ) (h : ξ ≤ ξ') :
    Xh t root ξ ≤ Xh t root ξ' :=
  csSup_le_csSup (lowSet_bdd ht hr ξ') (lowSet_nonempty h0) fun _ ⟨p, e, hp, hx⟩ => ⟨p, e, hp.trans h, hx⟩

/-- `X̂` on a node's ξ-range stays within the node's X-range. -/
theorem Xh_bracket (ht : 1 < t) (hr : Valid root) (σ : List Bool) {ξ : ℝ}
    (h1 : eXi (gNode t σ root) false ≤ ξ) (h2 : ξ ≤ eXi (gNode t σ root) true) :
    eX (gNode t σ root) false ≤ Xh t root ξ ∧ Xh t root ξ ≤ eX (gNode t σ root) true := by
  have h0 : eXi root false ≤ eXi (gNode t σ root) false := by
    have := box ht hr σ false
    have hX := eX_le_of_eXi_le (p := σ) (p' := []) (e := false) (e' := false) ht hr
    unfold eXi; simp only [eX_false, eX_true, eY_false, eY_true, gNode_nil] at this hX ⊢; linarith
  constructor
  · rw [← Xh_pt ht hr σ false]; exact Xh_mono ht hr h0 h1
  · rw [← Xh_pt ht hr σ true]; exact Xh_mono ht hr (h0.trans h1) h2

/-! ## Descent and shrinking -/

lemma mid_eq (s : St) : eXi (gStep t s false) true = eXi (gStep t s true) false := by
  simp only [eXi, eX, eY, if_true, Bool.false_eq_true, if_false, step_false_Xa, step_false_Ya, step_false_dX,
    step_false_dY, step_true_Xa, step_true_Ya]

lemma left_eq (s : St) : eXi (gStep t s false) false = eXi s false := rfl

lemma right_eq (s : St) : eXi (gStep t s true) true = eXi s true := by
  simp only [eXi, eX, eY, if_true, step_true_Xa, step_true_Ya, step_true_dX, step_true_dY]; ring

/-- Half-open descent `[ξL, ξR)`: a point of a node's half-open range lies in the half-open range of a descendant at
every depth. -/
theorem descendR : ∀ (d : ℕ) (s : St) (ξ : ℝ), eXi s false ≤ ξ → ξ < eXi s true →
    ∃ q : List Bool, q.length = d ∧ eXi (gNode t q s) false ≤ ξ ∧ ξ < eXi (gNode t q s) true := by
  intro d
  induction d with
  | zero => intro s ξ h1 h2; exact ⟨[], rfl, h1, h2⟩
  | succ d ih =>
    intro s ξ h1 h2
    by_cases hm : ξ < eXi (gStep t s false) true
    · obtain ⟨q, hq, h3, h4⟩ := ih (gStep t s false) ξ (by rw [left_eq]; exact h1) hm
      exact ⟨false :: q, by simp [hq], h3, h4⟩
    · push Not at hm
      rw [mid_eq] at hm
      obtain ⟨q, hq, h3, h4⟩ := ih (gStep t s true) ξ hm (by rw [right_eq]; exact h2)
      exact ⟨true :: q, by simp [hq], h3, h4⟩

/-- Half-open descent `(ξL, ξR]`. -/
theorem descendL : ∀ (d : ℕ) (s : St) (ξ : ℝ), eXi s false < ξ → ξ ≤ eXi s true →
    ∃ q : List Bool, q.length = d ∧ eXi (gNode t q s) false < ξ ∧ ξ ≤ eXi (gNode t q s) true := by
  intro d
  induction d with
  | zero => intro s ξ h1 h2; exact ⟨[], rfl, h1, h2⟩
  | succ d ih =>
    intro s ξ h1 h2
    by_cases hm : ξ ≤ eXi (gStep t s false) true
    · obtain ⟨q, hq, h3, h4⟩ := ih (gStep t s false) ξ (by rw [left_eq]; exact h1) hm
      exact ⟨false :: q, by simp [hq], h3, h4⟩
    · push Not at hm
      rw [mid_eq] at hm
      obtain ⟨q, hq, h3, h4⟩ := ih (gStep t s true) ξ hm (by rw [right_eq]; exact h2)
      exact ⟨true :: q, by simp [hq], h3, h4⟩

/-- Increments shrink geometrically: `dX ≤ κ^d dX_root`, `dY ≤ κ^d dY_root` (L33 `node_bounds`). -/
theorem shrink (ht : 1 < t) {s : St} (hs : Valid s) (q : List Bool) :
    (gNode t q s).dX ≤ kap t ^ q.length * s.dX ∧ (gNode t q s).dY ≤ kap t ^ q.length * s.dY := by
  obtain ⟨hr, hx, hy⟩ := hs
  have h := node_bounds ht q s.r s.dX s.dY hr hx hy
  have e := tri_gNode t q s
  simp only [St.tri] at e
  have e1 : (gNode t q s).dX = (sbNode t q (s.r, s.dX, s.dY)).2.1 := by rw [← e]
  have e2 : (gNode t q s).dY = (sbNode t q (s.r, s.dX, s.dY)).2.2 := by rw [← e]
  rw [e1, e2]
  exact ⟨h.2.2.1, h.2.2.2.2⟩

lemma kap_pos (ht : 1 < t) : 0 < kap t := by
  have := seam_bounds (r := 1) one_pos ht
  linarith [this.1.1, this.1.2]

lemma le_of_forall_kap {a b c : ℝ} (ht : 1 < t) (hc : 0 ≤ c) (h : ∀ d : ℕ, a ≤ b + kap t ^ d * c) : a ≤ b := by
  have hlim : Tendsto (fun d : ℕ => b + kap t ^ d * c) atTop (𝓝 (b + 0 * c)) :=
    tendsto_const_nhds.add ((tendsto_pow_atTop_nhds_zero_of_lt_one (kap_pos ht).le (kap_lt_one ht)).mul_const c)
  rw [zero_mul, add_zero] at hlim
  exact ge_of_tendsto' hlim h

/-! ## Continuity (L10 Thm 1 (b), (d)) -/

/-- **L10 Thm 1 (b)/(d), continuity.** `seamF` is continuous on the root's ξ-range. -/
theorem Xh_continuousOn (ht : 1 < t) (hr : Valid root) :
    ContinuousOn (Xh t root) (Icc (eXi root false) (eXi root true)) := by
  rw [Metric.continuousOn_iff]
  intro ξ hξ ε hε
  have hx0 : 0 < root.dX := hr.2.1
  obtain ⟨d, hd⟩ : ∃ d : ℕ, kap t ^ d * root.dX < ε := by
    have hlim : Tendsto (fun d : ℕ => kap t ^ d * root.dX) atTop (𝓝 (0 * root.dX)) :=
      (tendsto_pow_atTop_nhds_zero_of_lt_one (kap_pos ht).le (kap_lt_one ht)).mul_const _
    rw [zero_mul] at hlim
    exact (hlim.eventually (gt_mem_nhds hε)).exists
  -- right side
  have right : ∃ δ > 0, ∀ ξ' ∈ Icc (eXi root false) (eXi root true), ξ ≤ ξ' → ξ' - ξ < δ →
      |Xh t root ξ' - Xh t root ξ| < ε := by
    rcases eq_or_lt_of_le hξ.2 with heq | hlt
    · exact ⟨1, one_pos, fun ξ' hξ' h1 _ => by
        have : ξ' = ξ := le_antisymm (heq ▸ hξ'.2) h1
        rw [this, sub_self, abs_zero]; exact hε⟩
    · obtain ⟨q, hq, h1, h2⟩ := descendR (t := t) d root ξ hξ.1 hlt
      refine ⟨eXi (gNode t q root) true - ξ, by linarith, fun ξ' hξ' hle hδ => ?_⟩
      have b1 := Xh_bracket ht hr q h1 h2.le
      have b2 := Xh_bracket ht hr q (h1.trans hle) (by linarith)
      have hs := (shrink ht hr q).1
      rw [hq] at hs
      have hw : eX (gNode t q root) true - eX (gNode t q root) false = (gNode t q root).dX := by
        simp [eX]
      rw [abs_lt]; constructor <;> linarith [b1.1, b1.2, b2.1, b2.2]
  have left : ∃ δ > 0, ∀ ξ' ∈ Icc (eXi root false) (eXi root true), ξ' ≤ ξ → ξ - ξ' < δ →
      |Xh t root ξ' - Xh t root ξ| < ε := by
    rcases eq_or_lt_of_le hξ.1 with heq | hlt
    · exact ⟨1, one_pos, fun ξ' hξ' h1 _ => by
        have : ξ' = ξ := le_antisymm h1 (heq ▸ hξ'.1)
        rw [this, sub_self, abs_zero]; exact hε⟩
    · obtain ⟨q, hq, h1, h2⟩ := descendL (t := t) d root ξ hlt hξ.2
      refine ⟨ξ - eXi (gNode t q root) false, by linarith, fun ξ' hξ' hle hδ => ?_⟩
      have b1 := Xh_bracket ht hr q h1.le h2
      have b2 := Xh_bracket ht hr q (by linarith) (hle.trans h2)
      have hs := (shrink ht hr q).1
      rw [hq] at hs
      have hw : eX (gNode t q root) true - eX (gNode t q root) false = (gNode t q root).dX := by
        simp [eX]
      rw [abs_lt]; constructor <;> linarith [b1.1, b1.2, b2.1, b2.2]
  obtain ⟨δ1, hδ1, h1⟩ := right
  obtain ⟨δ2, hδ2, h2⟩ := left
  refine ⟨min δ1 δ2, lt_min hδ1 hδ2, fun ξ' hξ' hd' => ?_⟩
  rw [Real.dist_eq, abs_lt] at hd'
  rcases le_total ξ ξ' with h | h
  · exact h1 ξ' hξ' h (by linarith [min_le_left δ1 δ2])
  · exact h2 ξ' hξ' h (by linarith [min_le_right δ1 δ2])

theorem seamF_continuousOn (ht : 1 < t) (hr : Valid root) :
    ContinuousOn (seamF t root) (Icc (eXi root false) (eXi root true)) :=
  (Xh_continuousOn ht hr).sub continuousOn_id

/-! ## The graph passes through the node seam points and stays in the seam rectangles -/

theorem seamF_pt (ht : 1 < t) (hr : Valid root) (p : List Bool) (e : Bool) :
    seamF t root (eXi (gNode t p root) e) = (eX (gNode t p root) e - eY (gNode t p root) e) / 2 := by
  unfold seamF; rw [Xh_pt ht hr]; unfold eXi; ring

/-- **The graph over a node's range lies in its seam rectangle** (L10 Thm 1 (c)-(d): the seam point at ξ has
`X ∈ [X(a), X(b)]` and `Y ∈ [Y(a), Y(b)]`). -/
theorem seam_XY_bracket (ht : 1 < t) (hr : Valid root) (σ : List Bool) {ξ : ℝ}
    (h1 : eXi (gNode t σ root) false ≤ ξ) (h2 : ξ ≤ eXi (gNode t σ root) true) :
    (eX (gNode t σ root) false ≤ Xh t root ξ ∧ Xh t root ξ ≤ eX (gNode t σ root) true) ∧
    (eY (gNode t σ root) false ≤ 2 * ξ - Xh t root ξ ∧ 2 * ξ - Xh t root ξ ≤ eY (gNode t σ root) true) := by
  refine ⟨Xh_bracket ht hr σ h1 h2, ?_⟩
  set N := gNode t σ root with hN
  have hvN : Valid N := (node_valid_sub ht σ root hr).1
  rcases eq_or_lt_of_le h2 with heq | hlt
  · rw [heq, hN, Xh_pt ht hr σ true]
    have := box ht hvN [] true
    simp only [gNode_nil] at this
    unfold eXi; constructor <;> simp only [eXi, eX_false, eX_true, eY_false, eY_true] at this ⊢ <;> linarith [hvN.2.1, hvN.2.2]
  · -- descend to depth d inside N, then let d → ∞
    have hdesc : ∀ d : ℕ, eY N false ≤ 2 * ξ - Xh t root ξ + kap t ^ d * N.dX ∧
        2 * ξ - Xh t root ξ ≤ eY N true + kap t ^ d * N.dX := by
      intro d
      obtain ⟨q, hq, h3, h4⟩ := descendR (t := t) d N ξ h1 hlt
      have happ : gNode t q N = gNode t (σ ++ q) root := by rw [hN, gNode_append]
      rw [happ] at h3 h4
      have b := Xh_bracket ht hr (σ ++ q) h3 h4.le
      have bx := box ht hvN q false
      have bx' := box ht hvN q true
      rw [happ] at bx bx'
      have hs := (shrink ht hvN q).1
      rw [hq, happ] at hs
      have hw : eX (gNode t (σ ++ q) root) true - eX (gNode t (σ ++ q) root) false =
          (gNode t (σ ++ q) root).dX := by simp [eX]
      have hwy : eY (gNode t (σ ++ q) root) true - eY (gNode t (σ ++ q) root) false =
          (gNode t (σ ++ q) root).dY := by simp [eY]
      unfold eXi at h3 h4
      simp only [eY_false, eY_true, eX_false, eX_true] at bx bx' hw hwy h3 h4 b ⊢
      constructor <;> nlinarith [b.1, b.2]
    have hc : 0 ≤ N.dX := hvN.2.1.le
    exact ⟨le_of_forall_kap ht hc fun d => by linarith [(hdesc d).1],
      le_of_forall_kap ht hc fun d => (hdesc d).2⟩

/-! ## L10 Thm 1 (c)-(d): Y is monotone too, hence `seamF` is 1-Lipschitz -/

/-- `Yh ξ = 2 ξ - X̂ ξ`, the Y coordinate of the seam point over `ξ`. -/
noncomputable def Yh (t : ℝ) (root : St) (ξ : ℝ) : ℝ := 2 * ξ - Xh t root ξ

/-- An endpoint to the right has larger-or-equal Y (`comonoY`, contrapositive). -/
lemma eY_le_of_eXi_le (ht : 1 < t) {s : St} (hs : Valid s) {p p' : List Bool} {e e' : Bool}
    (h : eXi (gNode t p' s) e' ≤ eXi (gNode t p s) e) : eY (gNode t p' s) e' ≤ eY (gNode t p s) e := by
  by_contra hlt
  push Not at hlt
  have := comonoY ht p s hs p' e e' hlt
  have h2 := eX_le_of_eXi_le ht hs h
  unfold eXi at h
  linarith

/-- The seam's Y at `ξ` is at most the Y of any endpoint to the right of `ξ`. -/
theorem Yh_le_pt (ht : 1 < t) (hr : Valid root) {ξ : ℝ} (hξ : ξ ∈ Icc (eXi root false) (eXi root true))
    (p : List Bool) (e : Bool) (hle : ξ ≤ eXi (gNode t p root) e) :
    Yh t root ξ ≤ eY (gNode t p root) e := by
  rcases eq_or_lt_of_le hξ.2 with heq | hlt
  · -- ξ is the root's right end, so the endpoint is too
    have hb := seam_XY_bracket ht hr [] (ξ := ξ) (by rw [gNode_nil]; exact hξ.1)
      (by rw [gNode_nil]; exact hξ.2)
    have hge : eXi (gNode t [] root) true ≤ eXi (gNode t p root) e := by rw [gNode_nil, ← heq]; exact hle
    have := eY_le_of_eXi_le ht hr hge
    unfold Yh; linarith [hb.2.2]
  · have key : ∀ d : ℕ, Yh t root ξ ≤ eY (gNode t p root) e + kap t ^ d * root.dY := by
      intro d
      obtain ⟨q, hq, h1, h2⟩ := descendR (t := t) d root ξ hξ.1 hlt
      have hb := seam_XY_bracket ht hr q h1 h2.le
      have hs := (shrink ht hr q).2
      rw [hq] at hs
      by_cases hc : eXi (gNode t q root) true ≤ eXi (gNode t p root) e
      · have := eY_le_of_eXi_le ht hr hc
        have hk : 0 ≤ kap t ^ d * root.dY := mul_nonneg (pow_nonneg (kap_pos ht).le _) hr.2.2.le
        unfold Yh; linarith [hb.2.2]
      · push Not at hc
        have hL : eXi (gNode t q root) false ≤ eXi (gNode t p root) e := h1.trans hle
        have := eY_le_of_eXi_le ht hr hL
        simp only [eY_false, eY_true] at this hb ⊢
        unfold Yh; linarith [hb.2.2]
    exact le_of_forall_kap ht hr.2.2.le key

/-- **`Yh` is monotone.** -/
theorem Yh_mono (ht : 1 < t) (hr : Valid root) {ξ ξ' : ℝ} (hξ : ξ ∈ Icc (eXi root false) (eXi root true))
    (hξ' : ξ' ∈ Icc (eXi root false) (eXi root true)) (h : ξ ≤ ξ') : Yh t root ξ ≤ Yh t root ξ' := by
  rcases eq_or_lt_of_le h with heq | hlt
  · rw [heq]
  have h0 : eXi root false < ξ' := lt_of_le_of_lt hξ.1 hlt
  have key : ∀ d : ℕ, Yh t root ξ ≤ Yh t root ξ' + kap t ^ d * root.dY := by
    intro d
    obtain ⟨q, hq, h1, h2⟩ := descendL (t := t) d root ξ' h0 hξ'.2
    have hb := seam_XY_bracket ht hr q h1.le h2
    have hs := (shrink ht hr q).2
    rw [hq] at hs
    by_cases hc : ξ ≤ eXi (gNode t q root) false
    · have := Yh_le_pt ht hr hξ q false hc
      have hk : 0 ≤ kap t ^ d * root.dY := mul_nonneg (pow_nonneg (kap_pos ht).le _) hr.2.2.le
      unfold Yh at this ⊢; linarith [hb.2.1]
    · push Not at hc
      have hb2 := seam_XY_bracket ht hr q hc.le (h.trans h2)
      simp only [eY_false, eY_true] at hb hb2
      unfold Yh; linarith [hb.2.1, hb2.2.2]
  exact le_of_forall_kap ht hr.2.2.le key

/-- **L10 Thm 1 (d), Lipschitz form.** `|f(ξ') - f(ξ)| ≤ |ξ' - ξ|` on the root's ξ-range. -/
theorem seamF_lipschitz (ht : 1 < t) (hr : Valid root) {ξ ξ' : ℝ}
    (hξ : ξ ∈ Icc (eXi root false) (eXi root true)) (hξ' : ξ' ∈ Icc (eXi root false) (eXi root true)) :
    |seamF t root ξ' - seamF t root ξ| ≤ |ξ' - ξ| := by
  have main : ∀ a ∈ Icc (eXi root false) (eXi root true), ∀ b ∈ Icc (eXi root false) (eXi root true),
      a ≤ b → |seamF t root b - seamF t root a| ≤ b - a := by
    intro a ha b hb hab
    have hX := Xh_mono ht hr ha.1 hab
    have hY := Yh_mono ht hr ha hb hab
    unfold Yh at hY
    unfold seamF
    rw [abs_le]; constructor <;> linarith
  rcases le_total ξ ξ' with h | h
  · rw [abs_of_nonneg (by linarith : 0 ≤ ξ' - ξ)]; exact main ξ hξ ξ' hξ' h
  · rw [abs_sub_comm, abs_sub_comm ξ' ξ, abs_of_nonneg (by linarith : 0 ≤ ξ - ξ')]; exact main ξ' hξ' ξ hξ h

/-! ## L33's `SeamInput`, field by field -/

/-- **L33 `Package.SeamInput`, discharged** (for the fill family's seam function `Fl.f := seamF t root`):
`cont`, `onS`, `onSb`, `rect` in the exact form of the structure's fields. -/
theorem seamInput_fields (ht : 1 < t) (hr : Valid root) :
    ContinuousOn (seamF t root) (Icc (S root).re (Sb root).re) ∧
    (∀ σ, (S (gNode t σ root)).im = seamF t root (S (gNode t σ root)).re) ∧
    (∀ σ, (Sb (gNode t σ root)).im = seamF t root (Sb (gNode t σ root)).re) ∧
    (∀ σ, L33.graphOn (seamF t root) (S (gNode t σ root)).re (Sb (gNode t σ root)).re ⊆
      seamRect (gNode t σ root)) := by
  have hSre : ∀ s : St, (S s).re = eXi s false := fun s => by
    simp [S, eXi, eX, eY]
  have hSbre : ∀ s : St, (Sb s).re = eXi s true := fun s => by
    simp [Sb, eXi, eX, eY]
  refine ⟨?_, ?_, ?_, ?_⟩
  · rw [hSre, hSbre]; exact seamF_continuousOn ht hr
  · intro σ
    rw [hSre, seamF_pt ht hr σ false]
    simp [S, eX, eY]
  · intro σ
    rw [hSbre, seamF_pt ht hr σ true]
    simp [Sb, eX, eY]
  · intro σ w hw
    obtain ⟨⟨hw1, hw2⟩, hwim⟩ := hw
    rw [hSre] at hw1; rw [hSbre] at hw2
    obtain ⟨⟨x1, x2⟩, ⟨y1, y2⟩⟩ := seam_XY_bracket ht hr σ hw1 hw2
    refine ⟨Xh t root w.re, ⟨by simpa [eX] using x1, by simpa [eX] using x2⟩,
      2 * w.re - Xh t root w.re, ⟨by simpa [eY] using y1, by simpa [eY] using y2⟩, ?_⟩
    apply Complex.ext
    · simp
    · simp only [hwim, seamF]; ring

end L36.SeamGraph
