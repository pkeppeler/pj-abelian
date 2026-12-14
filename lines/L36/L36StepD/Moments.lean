import Mathlib

/-!
# C3a. The seam profile as a function of `c`, and its exact first moment (L10 NOTES 2.0)

L10 NOTES 2.0: "The closed-form interval moments (mean X = X(a) + thX(r) dX with thX = tau/(tau + r), [...]) are the
true moments of the limit profile on every Farey interval. Proof: they are additive under the mediant split [...].
Summing over the depth-d leaves of [a, b] gives the closed form exactly at every depth; each leaf's closed-form mean
lies in its range [X(a_leaf), X(b_leaf)] (thX in (0, 1)), so the closed form differs from the Riemann sums by at most
(b - a) max_leaf dX -> 0."

L8's `Construction.lean` takes these moments as the *definition* of the construction's integrals ("The Riemann-sum
limit is not [proved]"). Here the limit profile is defined and the moment identity is proved.

Generic setting (any split rule `σ`, any mean rule `θ`): a node is `(c, ℓ, x, d, r)` = left end of the parameter
interval, its length, the profile value at the left end, the increment over the interval, and the Farey ratio
`r = k_b/k_a`. The children of the mediant split are
`[a, m]`: `(c, ℓ r/(1+r), x, σ(r) d, 1 + r)` and `[m, b]`: `(c + ℓ r/(1+r), ℓ/(1+r), x + σ(r) d, (1 - σ(r)) d, r/(1+r))`
(lengths: `|[a, m]| = 1/(k_a k_m) = |[a, b]| · r/(1+r)`, `k_m = k_a + k_b`). For the seam, `σ = sX` (or `sY`) with
`t = tau`, and `θ = thX` (or `thY`).

* `prof σ root c`: the profile, `sup {x(P) : P a node endpoint with c(P) ≤ c}` (a definition).
* `prof_pt`, `prof_mono`: it passes through every endpoint and is monotone.
* `integral_prof`: **`∫_{c}^{c + ℓ} prof = ℓ (x + θ(r) d)` on every node**, given the additivity identity of `θ`
  under the split (`hadd`) and `0 ≤ θ ≤ 1`.
-/

namespace L36.Moments

open Set Filter Topology MeasureTheory intervalIntegral

/-- A node: left end `c`, length `ℓ`, left value `x`, increment `d`, ratio `r`. -/
structure Node where
  c : ℝ
  ℓ : ℝ
  x : ℝ
  d : ℝ
  r : ℝ

variable (σ : ℝ → ℝ)

/-- The mediant split. -/
noncomputable def step (n : Node) (b : Bool) : Node :=
  if b then ⟨n.c + n.ℓ * n.r / (1 + n.r), n.ℓ / (1 + n.r), n.x + σ n.r * n.d, (1 - σ n.r) * n.d, n.r / (1 + n.r)⟩
  else ⟨n.c, n.ℓ * n.r / (1 + n.r), n.x, σ n.r * n.d, 1 + n.r⟩

/-- The node at path `p`. -/
noncomputable def node (p : List Bool) (n : Node) : Node := p.foldl (step σ) n

/-- Valid: positive length, increment, ratio. -/
def Valid (n : Node) : Prop := 0 < n.ℓ ∧ 0 < n.d ∧ 0 < n.r

/-- The split rule stays in `(0, κ]` with `κ < 1`. -/
def SplitOK (κ : ℝ) : Prop := κ < 1 ∧ ∀ r, 0 < r → 0 < σ r ∧ σ r ≤ κ ∧ 1 - σ r ≤ κ

variable {σ}

lemma node_nil (n : Node) : node σ [] n = n := rfl
lemma node_cons (b : Bool) (q : List Bool) (n : Node) : node σ (b :: q) n = node σ q (step σ n b) := rfl
lemma node_append (p q : List Bool) (n : Node) : node σ (p ++ q) n = node σ q (node σ p n) := List.foldl_append ..

lemma step_false_c (n : Node) : (step σ n false).c = n.c := rfl
lemma step_false_x (n : Node) : (step σ n false).x = n.x := rfl
lemma step_false_ℓ (n : Node) : (step σ n false).ℓ = n.ℓ * n.r / (1 + n.r) := rfl
lemma step_false_d (n : Node) : (step σ n false).d = σ n.r * n.d := rfl
lemma step_true_c (n : Node) : (step σ n true).c = n.c + n.ℓ * n.r / (1 + n.r) := rfl
lemma step_true_x (n : Node) : (step σ n true).x = n.x + σ n.r * n.d := rfl
lemma step_true_ℓ (n : Node) : (step σ n true).ℓ = n.ℓ / (1 + n.r) := rfl
lemma step_true_d (n : Node) : (step σ n true).d = (1 - σ n.r) * n.d := rfl

lemma step_valid {κ : ℝ} (hσ : SplitOK σ κ) {n : Node} (hn : Valid n) (b : Bool) : Valid (step σ n b) := by
  obtain ⟨hl, hd, hr⟩ := hn
  obtain ⟨h1, h2, h3⟩ := hσ.2 n.r hr
  have h1r : 0 < 1 + n.r := by linarith
  cases b
  · refine ⟨?_, ?_, ?_⟩
    · rw [step_false_ℓ]; positivity
    · rw [step_false_d]; positivity
    · show 0 < 1 + n.r; linarith
  · have : 0 < 1 - σ n.r := by linarith [hσ.1]
    refine ⟨?_, ?_, ?_⟩
    · rw [step_true_ℓ]; positivity
    · rw [step_true_d]; positivity
    · show 0 < n.r / (1 + n.r); positivity

lemma node_valid {κ : ℝ} (hσ : SplitOK σ κ) (p : List Bool) : ∀ n, Valid n → Valid (node σ p n) := by
  induction p with
  | nil => exact fun n hn => hn
  | cons b q ih => exact fun n hn => ih _ (step_valid hσ hn b)

/-- Endpoints: `false` = left `(c, x)`, `true` = right `(c + ℓ, x + d)`. -/
noncomputable def ec (n : Node) (e : Bool) : ℝ := if e then n.c + n.ℓ else n.c
noncomputable def ex (n : Node) (e : Bool) : ℝ := if e then n.x + n.d else n.x

@[simp] lemma ec_false (n : Node) : ec n false = n.c := rfl
@[simp] lemma ec_true (n : Node) : ec n true = n.c + n.ℓ := rfl
@[simp] lemma ex_false (n : Node) : ex n false = n.x := rfl
@[simp] lemma ex_true (n : Node) : ex n true = n.x + n.d := rfl

lemma split_len (n : Node) (hr : 0 < n.r) : n.ℓ * n.r / (1 + n.r) + n.ℓ / (1 + n.r) = n.ℓ := by
  have : 1 + n.r ≠ 0 := by linarith
  field_simp; ring

/-- Every endpoint of every descendant lies in the node's closed box `[c, c + ℓ] × [x, x + d]`. -/
lemma box {κ : ℝ} (hσ : SplitOK σ κ) (p : List Bool) : ∀ n, Valid n → ∀ e,
    n.c ≤ ec (node σ p n) e ∧ ec (node σ p n) e ≤ n.c + n.ℓ ∧
    n.x ≤ ex (node σ p n) e ∧ ex (node σ p n) e ≤ n.x + n.d := by
  induction p with
  | nil =>
    intro n hn e
    obtain ⟨hl, hd, -⟩ := hn
    cases e <;> simp [node_nil] <;> refine ⟨?_, ?_⟩ <;> linarith
  | cons b q ih =>
    intro n hn e
    obtain ⟨h1, h2, h3, h4⟩ := ih (step σ n b) (step_valid hσ hn b) e
    rw [node_cons]
    obtain ⟨hl, hd, hr⟩ := hn
    obtain ⟨s1, s2, s3⟩ := hσ.2 n.r hr
    have hsl := split_len n hr
    have hpos1 : 0 ≤ n.ℓ * n.r / (1 + n.r) := by positivity
    have hpos2 : 0 ≤ n.ℓ / (1 + n.r) := by positivity
    cases b
    · rw [step_false_c, step_false_ℓ, step_false_x, step_false_d] at *
      refine ⟨h1, by linarith, h3, by nlinarith [hσ.1]⟩
    · rw [step_true_c, step_true_ℓ, step_true_x, step_true_d] at *
      refine ⟨by linarith, by linarith, by nlinarith, by nlinarith⟩

/-- Endpoints at or left of a node's left end carry at most its left value. -/
lemma minimal {κ : ℝ} (hσ : SplitOK σ κ) (q : List Bool) : ∀ n, Valid n → ∀ e,
    ec (node σ q n) e ≤ n.c → ex (node σ q n) e ≤ n.x := by
  induction q with
  | nil =>
    intro n hn e h
    cases e
    · simp [node_nil]
    · simp only [node_nil, ec_true] at h; linarith [hn.1]
  | cons b q ih =>
    intro n hn e h
    rw [node_cons] at h ⊢
    have hv := step_valid hσ hn b
    cases b
    · have := ih _ hv e (by rw [step_false_c]; exact h)
      rwa [step_false_x] at this
    · obtain ⟨b1, -, -, -⟩ := box hσ q _ hv e
      rw [step_true_c] at b1
      have : 0 < n.ℓ * n.r / (1 + n.r) := by
        obtain ⟨hl, -, hr⟩ := hn; have : 0 < 1 + n.r := by linarith
        positivity
      linarith

/-- Endpoints at or right of a node's right end carry at least its right value. -/
lemma maximal {κ : ℝ} (hσ : SplitOK σ κ) (q : List Bool) : ∀ n, Valid n → ∀ e,
    n.c + n.ℓ ≤ ec (node σ q n) e → n.x + n.d ≤ ex (node σ q n) e := by
  induction q with
  | nil =>
    intro n hn e h
    cases e
    · simp only [node_nil, ec_false] at h; linarith [hn.1]
    · simp [node_nil]
  | cons b q ih =>
    intro n hn e h
    rw [node_cons] at h ⊢
    have hv := step_valid hσ hn b
    have hsl := split_len n hn.2.2
    cases b
    · obtain ⟨-, b2, -, -⟩ := box hσ q _ hv e
      rw [step_false_c, step_false_ℓ] at b2
      have : 0 < n.ℓ / (1 + n.r) := by
        obtain ⟨hl, -, hr⟩ := hn; have : 0 < 1 + n.r := by linarith
        positivity
      linarith
    · have := ih _ hv e (by rw [step_true_c, step_true_ℓ]; linarith)
      rw [step_true_x, step_true_d] at this
      linarith

/-- **Monotonicity of the endpoint data**: smaller-or-equal `c` gives smaller-or-equal `x`. -/
theorem mono_le {κ : ℝ} (hσ : SplitOK σ κ) : ∀ (p : List Bool) (n : Node), Valid n →
    ∀ (p' : List Bool) (e e' : Bool),
    ec (node σ p' n) e' ≤ ec (node σ p n) e → ex (node σ p' n) e' ≤ ex (node σ p n) e := by
  intro p
  induction p with
  | nil =>
    intro n hn p' e e' hle
    rw [node_nil] at hle ⊢
    cases e
    · exact minimal hσ p' n hn e' hle
    · rw [ex_true]; exact (box hσ p' n hn e').2.2.2
  | cons b q ih =>
    intro n hn p' e e' hle
    cases p' with
    | nil =>
      rw [node_nil] at hle ⊢
      cases e'
      · rw [ex_false]; exact (box hσ (b :: q) n hn e).2.2.1
      · exact maximal hσ (b :: q) n hn e hle
    | cons b' q' =>
      rw [node_cons, node_cons] at hle ⊢
      have hv := step_valid hσ hn
      by_cases hbb : b = b'
      · subst hbb; exact ih _ (hv b) q' e e' hle
      · obtain ⟨d1, d2, d3, d4⟩ := box hσ q (step σ n b) (hv b) e
        obtain ⟨d1', d2', d3', d4'⟩ := box hσ q' (step σ n b') (hv b') e'
        have hsl := split_len n hn.2.2
        cases b <;> cases b'
        · exact absurd rfl hbb
        · -- P in the left child, P' in the right child, c(P') ≤ c(P): both at the mediant
          have hP := maximal hσ q (step σ n false) (hv false) e (by
            rw [step_false_c, step_false_ℓ]; rw [step_true_c] at d1'; linarith)
          have hP' := minimal hσ q' (step σ n true) (hv true) e' (by
            rw [step_true_c]; rw [step_false_c, step_false_ℓ] at d2; linarith)
          rw [step_false_x, step_false_d] at hP
          rw [step_true_x] at hP'
          linarith
        · rw [step_true_x] at d3
          rw [step_false_x, step_false_d] at d4'
          linarith
        · exact absurd rfl hbb

/-! ## The profile -/

/-- Values at endpoints with parameter `≤ c`. -/
def lowSet (σ : ℝ → ℝ) (root : Node) (c : ℝ) : Set ℝ :=
  {x | ∃ (p : List Bool) (e : Bool), ec (node σ p root) e ≤ c ∧ x = ex (node σ p root) e}

/-- **The profile** `X(c) = sup {x(P) : c(P) ≤ c}` over the endpoints of the tree below `root`. -/
noncomputable def prof (σ : ℝ → ℝ) (root : Node) (c : ℝ) : ℝ := sSup (lowSet σ root c)

variable {root : Node} {κ : ℝ}

lemma lowSet_bdd (hσ : SplitOK σ κ) (hr : Valid root) (c : ℝ) : BddAbove (lowSet σ root c) :=
  ⟨root.x + root.d, by rintro x ⟨p, e, -, rfl⟩; exact (box hσ p root hr e).2.2.2⟩

lemma lowSet_nonempty {c : ℝ} (h : root.c ≤ c) : (lowSet σ root c).Nonempty :=
  ⟨ex (node σ [] root) false, [], false, h, rfl⟩

/-- The profile passes through every endpoint. -/
theorem prof_pt (hσ : SplitOK σ κ) (hr : Valid root) (p : List Bool) (e : Bool) :
    prof σ root (ec (node σ p root) e) = ex (node σ p root) e := by
  apply le_antisymm
  · refine csSup_le ⟨_, p, e, le_rfl, rfl⟩ ?_
    rintro x ⟨p', e', h, rfl⟩
    exact mono_le hσ p root hr p' e e' h
  · exact le_csSup (lowSet_bdd hσ hr _) ⟨p, e, le_rfl, rfl⟩

theorem prof_mono (hσ : SplitOK σ κ) (hr : Valid root) {c c' : ℝ} (h0 : root.c ≤ c) (h : c ≤ c') :
    prof σ root c ≤ prof σ root c' :=
  csSup_le_csSup (lowSet_bdd hσ hr c') (lowSet_nonempty h0) fun _ ⟨p, e, hp, hx⟩ => ⟨p, e, hp.trans h, hx⟩

/-- On a node's parameter interval the profile stays between the node's end values. -/
theorem prof_bracket (hσ : SplitOK σ κ) (hr : Valid root) (p : List Bool) {c : ℝ}
    (h1 : (node σ p root).c ≤ c) (h2 : c ≤ (node σ p root).c + (node σ p root).ℓ) :
    (node σ p root).x ≤ prof σ root c ∧ prof σ root c ≤ (node σ p root).x + (node σ p root).d := by
  have h0 : root.c ≤ (node σ p root).c := (box hσ p root hr false).1
  constructor
  · have := prof_mono hσ hr h0 h1; rwa [← ec_false, prof_pt hσ hr p false] at this
  · have := prof_mono hσ hr (h0.trans h1) h2; rwa [← ec_true, prof_pt hσ hr p true] at this

/-! ## The first moment (L10 NOTES 2.0) -/

/-- The closed-form integral of a node, `ℓ (x + θ(r) d)`. -/
noncomputable def F1 (θ : ℝ → ℝ) (n : Node) : ℝ := n.ℓ * (n.x + θ n.r * n.d)

/-- Additivity of the closed form under the split, given the identity `hadd` for `θ`. -/
lemma F1_add (θ : ℝ → ℝ)
    (hadd : ∀ r, 0 < r → θ r = r / (1 + r) * σ r * θ (1 + r) + 1 / (1 + r) * (σ r + (1 - σ r) * θ (r / (1 + r))))
    (n : Node) (hr : 0 < n.r) : F1 θ n = F1 θ (step σ n false) + F1 θ (step σ n true) := by
  have h1 : 1 + n.r ≠ 0 := by linarith
  simp only [F1, step_false_ℓ, step_false_x, step_false_d, step_true_ℓ, step_true_x, step_true_d]
  have hrf : (step σ n false).r = 1 + n.r := rfl
  have hrt : (step σ n true).r = n.r / (1 + n.r) := rfl
  rw [hrf, hrt, hadd n.r hr]
  field_simp
  ring

lemma kap_nonneg (hσ : SplitOK σ κ) : 0 ≤ κ := ((hσ.2 1 one_pos).1.trans_le (hσ.2 1 one_pos).2.1).le

/-- **L10 NOTES 2.0, first moment.** On every node of the tree, `∫ X = ℓ (X(a) + θ(r) dX)`. -/
theorem integral_prof (hσ : SplitOK σ κ) (hr : Valid root) (θ : ℝ → ℝ)
    (hθ : ∀ r, 0 < r → 0 ≤ θ r ∧ θ r ≤ 1)
    (hadd : ∀ r, 0 < r → θ r = r / (1 + r) * σ r * θ (1 + r) + 1 / (1 + r) * (σ r + (1 - σ r) * θ (r / (1 + r))))
    (p : List Bool) :
    ∫ c in (node σ p root).c..((node σ p root).c + (node σ p root).ℓ), prof σ root c = F1 θ (node σ p root) := by
  -- integrability: monotone on the root interval
  have hmono : MonotoneOn (prof σ root) (Icc root.c (root.c + root.ℓ)) :=
    fun a ha b hb hab => prof_mono hσ hr ha.1 hab
  have hint : ∀ a b, a ∈ Icc root.c (root.c + root.ℓ) → b ∈ Icc root.c (root.c + root.ℓ) →
      IntervalIntegrable (prof σ root) volume a b := by
    intro a b ha hb
    refine (hmono.mono ?_).intervalIntegrable
    rcases le_total a b with h | h
    · rw [uIcc_of_le h]; exact Icc_subset_Icc ha.1 hb.2
    · rw [uIcc_of_ge h]; exact Icc_subset_Icc hb.1 ha.2
  have hin : ∀ q e, ec (node σ q root) e ∈ Icc root.c (root.c + root.ℓ) := fun q e =>
    ⟨(box hσ q root hr e).1, (box hσ q root hr e).2.1⟩
  set err : List Bool → ℝ := fun q =>
    |(∫ c in (node σ q root).c..((node σ q root).c + (node σ q root).ℓ), prof σ root c) - F1 θ (node σ q root)|
    with herr
  -- crude bound on one node
  have crude : ∀ q, err q ≤ (node σ q root).ℓ * (node σ q root).d := by
    intro q
    set n := node σ q root with hn
    have hv : Valid n := node_valid hσ q root hr
    obtain ⟨hl, hd, hrr⟩ := hv
    have hle : n.c ≤ n.c + n.ℓ := by linarith
    have hI : IntervalIntegrable (prof σ root) volume n.c (n.c + n.ℓ) := hint _ _ (hin q false) (hin q true)
    have lo : n.ℓ * n.x ≤ ∫ c in n.c..(n.c + n.ℓ), prof σ root c := by
      have := intervalIntegral.integral_mono_on hle intervalIntegrable_const hI
        (fun c hc => (prof_bracket hσ hr q hc.1 hc.2).1)
      rw [intervalIntegral.integral_const, smul_eq_mul] at this
      have e : n.c + n.ℓ - n.c = n.ℓ := by ring
      rw [e] at this; linarith
    have hi : ∫ c in n.c..(n.c + n.ℓ), prof σ root c ≤ n.ℓ * (n.x + n.d) := by
      have := intervalIntegral.integral_mono_on hle hI intervalIntegrable_const
        (fun c hc => (prof_bracket hσ hr q hc.1 hc.2).2)
      rw [intervalIntegral.integral_const, smul_eq_mul] at this
      have e : n.c + n.ℓ - n.c = n.ℓ := by ring
      rw [e] at this; linarith
    obtain ⟨t0, t1⟩ := hθ n.r hrr
    have f0 : n.ℓ * n.x ≤ F1 θ n := by unfold F1; nlinarith [mul_nonneg t0 hd.le]
    have f1 : F1 θ n ≤ n.ℓ * (n.x + n.d) := by unfold F1; nlinarith [mul_le_mul_of_nonneg_right t1 hd.le]
    simp only [herr]
    rw [abs_le]; constructor <;> nlinarith
  -- splitting one node into its children
  have split : ∀ q, err q ≤ err (q ++ [false]) + err (q ++ [true]) := by
    intro q
    set n := node σ q root with hn
    have hv : Valid n := node_valid hσ q root hr
    have eL : node σ (q ++ [false]) root = step σ n false := by rw [node_append]; rfl
    have eR : node σ (q ++ [true]) root = step σ n true := by rw [node_append]; rfl
    simp only [herr, eL, eR]
    have hsl := split_len n hv.2.2
    have hm : n.c + (step σ n false).ℓ = (step σ n true).c := by
      rw [step_false_ℓ, step_true_c]
    have hend : (step σ n true).c + (step σ n true).ℓ = n.c + n.ℓ := by
      rw [step_true_c, step_true_ℓ]; linarith
    have hI1 : IntervalIntegrable (prof σ root) volume n.c (step σ n true).c := by
      have := hint _ _ (hin q false) (hin (q ++ [true]) false)
      rwa [eR] at this
    have hI2 : IntervalIntegrable (prof σ root) volume (step σ n true).c (n.c + n.ℓ) := by
      have := hint _ _ (hin (q ++ [true]) false) (hin q true)
      rwa [eR] at this
    rw [← integral_add_adjacent_intervals hI1 hI2, F1_add θ hadd n hv.2.2, step_false_c, hm, hend]
    have key : ∀ A B C D : ℝ, |A + B - (C + D)| ≤ |A - C| + |B - D| := fun A B C D => by
      rw [show A + B - (C + D) = (A - C) + (B - D) by ring]; exact abs_add_le _ _
    exact key _ _ _ _
  -- induction on the depth
  have hκ := kap_nonneg hσ
  have ind : ∀ k : ℕ, ∀ q, err q ≤ κ ^ k * ((node σ q root).ℓ * (node σ q root).d) := by
    intro k
    induction k with
    | zero => intro q; simpa using crude q
    | succ k ih =>
      intro q
      set n := node σ q root with hn
      have hv : Valid n := node_valid hσ q root hr
      have eL : node σ (q ++ [false]) root = step σ n false := by rw [node_append]; rfl
      have eR : node σ (q ++ [true]) root = step σ n true := by rw [node_append]; rfl
      have h1 := ih (q ++ [false])
      have h2 := ih (q ++ [true])
      rw [eL] at h1; rw [eR] at h2
      rw [step_false_ℓ, step_false_d] at h1
      rw [step_true_ℓ, step_true_d] at h2
      obtain ⟨s1, s2, s3⟩ := hσ.2 n.r hv.2.2
      have hsl := split_len n hv.2.2
      have hl1 : 0 ≤ n.ℓ * n.r / (1 + n.r) := by have := hv.2.2; have := hv.1; positivity
      have hl2 : 0 ≤ n.ℓ / (1 + n.r) := by have := hv.2.2; have := hv.1; positivity
      have hd := hv.2.1
      have hk : 0 ≤ κ ^ k := pow_nonneg hκ k
      have b1 : κ ^ k * (n.ℓ * n.r / (1 + n.r) * (σ n.r * n.d)) ≤ κ ^ k * (n.ℓ * n.r / (1 + n.r) * (κ * n.d)) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right s2 hd.le) hl1) hk
      have b2 : κ ^ k * (n.ℓ / (1 + n.r) * ((1 - σ n.r) * n.d)) ≤ κ ^ k * (n.ℓ / (1 + n.r) * (κ * n.d)) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right s3 hd.le) hl2) hk
      have hsum : κ ^ k * (n.ℓ * n.r / (1 + n.r) * (κ * n.d)) + κ ^ k * (n.ℓ / (1 + n.r) * (κ * n.d)) =
          κ ^ (k + 1) * (n.ℓ * n.d) := by
        rw [pow_succ]
        have : κ ^ k * (n.ℓ * n.r / (1 + n.r) * (κ * n.d)) + κ ^ k * (n.ℓ / (1 + n.r) * (κ * n.d)) =
            κ ^ k * κ * n.d * (n.ℓ * n.r / (1 + n.r) + n.ℓ / (1 + n.r)) := by ring
        rw [this, hsl]; ring
      linarith [split q]
  -- conclude
  have hzero : err p = 0 := by
    have hlim : Tendsto (fun k : ℕ => κ ^ k * ((node σ p root).ℓ * (node σ p root).d)) atTop (𝓝 0) := by
      have := (tendsto_pow_atTop_nhds_zero_of_lt_one hκ hσ.1).mul_const ((node σ p root).ℓ * (node σ p root).d)
      simpa using this
    exact le_antisymm (ge_of_tendsto' hlim fun k => ind k p) (abs_nonneg _)
  simp only [herr] at hzero
  exact sub_eq_zero.1 (abs_eq_zero.1 hzero)

/-! ## The second moment (L10 NOTES 2.0) -/

/-- The closed-form second moment of a node, `ℓ ((x + θ d)² + v(r) d²)`. -/
noncomputable def F2 (θ v : ℝ → ℝ) (n : Node) : ℝ := n.ℓ * ((n.x + θ n.r * n.d) ^ 2 + v n.r * n.d ^ 2)

/-- Additivity of the second-moment closed form (`hadd` for the mean, `hadd2` for the normalised second moment). -/
lemma F2_add (θ v : ℝ → ℝ)
    (hadd : ∀ r, 0 < r → θ r = r / (1 + r) * σ r * θ (1 + r) + 1 / (1 + r) * (σ r + (1 - σ r) * θ (r / (1 + r))))
    (hadd2 : ∀ r, 0 < r → θ r ^ 2 + v r = r / (1 + r) * σ r ^ 2 * (θ (1 + r) ^ 2 + v (1 + r)) +
      1 / (1 + r) * ((σ r + (1 - σ r) * θ (r / (1 + r))) ^ 2 + (1 - σ r) ^ 2 * v (r / (1 + r))))
    (n : Node) (hr : 0 < n.r) : F2 θ v n = F2 θ v (step σ n false) + F2 θ v (step σ n true) := by
  have h1 : 1 + n.r ≠ 0 := by linarith
  have hrf : (step σ n false).r = 1 + n.r := rfl
  have hrt : (step σ n true).r = n.r / (1 + n.r) := rfl
  simp only [F2, step_false_ℓ, step_false_x, step_false_d, step_true_ℓ, step_true_x, step_true_d, hrf, hrt]
  have e1 := hadd n.r hr
  have e2 := hadd2 n.r hr
  have hl : n.ℓ * n.r / (1 + n.r) = n.ℓ * (n.r / (1 + n.r)) := by ring
  have hl2 : n.ℓ / (1 + n.r) = n.ℓ * (1 / (1 + n.r)) := by ring
  rw [hl, hl2]
  have hsum : n.r / (1 + n.r) + 1 / (1 + n.r) = 1 := by field_simp; ring
  linear_combination (2 * n.ℓ * n.x * n.d) * e1 + (n.ℓ * n.d ^ 2) * e2 + (-(n.ℓ * n.x ^ 2)) * hsum

/-- **L10 NOTES 2.0, second moment.** If the root's left value is `≥ 0`, then on every node
`∫ X² = ℓ ((X(a) + θ(r) dX)² + v(r) dX²)`, given the additivity identities and `0 ≤ v ≤ θ(1 - θ)`. -/
theorem integral_prof_sq (hσ : SplitOK σ κ) (hr : Valid root) (hx0 : 0 ≤ root.x) (θ v : ℝ → ℝ)
    (hθ : ∀ r, 0 < r → 0 ≤ θ r ∧ θ r ≤ 1) (hv : ∀ r, 0 < r → 0 ≤ v r ∧ v r ≤ θ r * (1 - θ r))
    (hadd : ∀ r, 0 < r → θ r = r / (1 + r) * σ r * θ (1 + r) + 1 / (1 + r) * (σ r + (1 - σ r) * θ (r / (1 + r))))
    (hadd2 : ∀ r, 0 < r → θ r ^ 2 + v r = r / (1 + r) * σ r ^ 2 * (θ (1 + r) ^ 2 + v (1 + r)) +
      1 / (1 + r) * ((σ r + (1 - σ r) * θ (r / (1 + r))) ^ 2 + (1 - σ r) ^ 2 * v (r / (1 + r))))
    (p : List Bool) :
    ∫ c in (node σ p root).c..((node σ p root).c + (node σ p root).ℓ), prof σ root c ^ 2 =
      F2 θ v (node σ p root) := by
  set M := root.x + root.d with hM
  have hpos : ∀ c ∈ Icc root.c (root.c + root.ℓ), 0 ≤ prof σ root c := by
    intro c hc
    have := prof_mono hσ hr le_rfl hc.1
    have h0 : prof σ root root.c = root.x := by
      have := prof_pt hσ hr [] false; simpa [node_nil] using this
    linarith
  have hmono : MonotoneOn (fun c => prof σ root c ^ 2) (Icc root.c (root.c + root.ℓ)) := by
    intro a ha b hb hab
    have h1 := prof_mono hσ hr ha.1 hab
    have h2 := hpos a ha
    simp only; nlinarith
  have hint : ∀ a b, a ∈ Icc root.c (root.c + root.ℓ) → b ∈ Icc root.c (root.c + root.ℓ) →
      IntervalIntegrable (fun c => prof σ root c ^ 2) volume a b := by
    intro a b ha hb
    refine (hmono.mono ?_).intervalIntegrable
    rcases le_total a b with h | h
    · rw [uIcc_of_le h]; exact Icc_subset_Icc ha.1 hb.2
    · rw [uIcc_of_ge h]; exact Icc_subset_Icc hb.1 ha.2
  have hin : ∀ q e, ec (node σ q root) e ∈ Icc root.c (root.c + root.ℓ) := fun q e =>
    ⟨(box hσ q root hr e).1, (box hσ q root hr e).2.1⟩
  set err : List Bool → ℝ := fun q =>
    |(∫ c in (node σ q root).c..((node σ q root).c + (node σ q root).ℓ), prof σ root c ^ 2) -
      F2 θ v (node σ q root)| with herr
  have crude : ∀ q, err q ≤ (node σ q root).ℓ * (node σ q root).d * (2 * M) := by
    intro q
    set n := node σ q root with hn
    have hvn : Valid n := node_valid hσ q root hr
    obtain ⟨hl, hd, hrr⟩ := hvn
    have hbx := box hσ q root hr false
    have hbx' := box hσ q root hr true
    simp only [ex_false, ex_true, ← hn] at hbx hbx'
    have hxn : 0 ≤ n.x := le_trans hx0 hbx.2.2.1
    have hxd : n.x + n.d ≤ M := hbx'.2.2.2
    have hle : n.c ≤ n.c + n.ℓ := by linarith
    have hI : IntervalIntegrable (fun c => prof σ root c ^ 2) volume n.c (n.c + n.ℓ) :=
      hint _ _ (hin q false) (hin q true)
    have lo : n.ℓ * n.x ^ 2 ≤ ∫ c in n.c..(n.c + n.ℓ), prof σ root c ^ 2 := by
      have := intervalIntegral.integral_mono_on hle intervalIntegrable_const hI
        (fun c hc => by
          have hb := (prof_bracket hσ hr q hc.1 hc.2).1
          show n.x ^ 2 ≤ prof σ root c ^ 2
          nlinarith)
      rw [intervalIntegral.integral_const, smul_eq_mul] at this
      have e : n.c + n.ℓ - n.c = n.ℓ := by ring
      rw [e] at this; linarith
    have hi : ∫ c in n.c..(n.c + n.ℓ), prof σ root c ^ 2 ≤ n.ℓ * (n.x + n.d) ^ 2 := by
      have := intervalIntegral.integral_mono_on hle hI intervalIntegrable_const
        (fun c hc => by
          have hb := prof_bracket hσ hr q hc.1 hc.2
          show prof σ root c ^ 2 ≤ (n.x + n.d) ^ 2
          nlinarith [hb.1, hb.2])
      rw [intervalIntegral.integral_const, smul_eq_mul] at this
      have e : n.c + n.ℓ - n.c = n.ℓ := by ring
      rw [e] at this; linarith
    obtain ⟨t0, t1⟩ := hθ n.r hrr
    obtain ⟨v0, v1⟩ := hv n.r hrr
    have f0 : n.ℓ * n.x ^ 2 ≤ F2 θ v n := by
      unfold F2
      have : n.x ^ 2 ≤ (n.x + θ n.r * n.d) ^ 2 + v n.r * n.d ^ 2 := by
        nlinarith [mul_nonneg t0 hd.le, mul_nonneg v0 (sq_nonneg n.d)]
      nlinarith
    have f1 : F2 θ v n ≤ n.ℓ * (n.x + n.d) ^ 2 := by
      unfold F2
      have hm : (n.x + θ n.r * n.d) ^ 2 + v n.r * n.d ^ 2 ≤ (n.x + n.d) ^ 2 := by
        have : v n.r * n.d ^ 2 ≤ θ n.r * (1 - θ n.r) * n.d ^ 2 := mul_le_mul_of_nonneg_right v1 (sq_nonneg _)
        nlinarith [mul_nonneg t0 hd.le, mul_nonneg hxn hd.le, mul_nonneg (sub_nonneg.2 t1) hd.le,
          mul_nonneg (mul_nonneg hxn hd.le) (sub_nonneg.2 t1)]
      nlinarith
    have hgap : n.ℓ * (n.x + n.d) ^ 2 - n.ℓ * n.x ^ 2 ≤ n.ℓ * n.d * (2 * M) := by
      have : (n.x + n.d) ^ 2 - n.x ^ 2 = n.d * (2 * n.x + n.d) := by ring
      have h2 : n.d * (2 * n.x + n.d) ≤ n.d * (2 * M) := by
        apply mul_le_mul_of_nonneg_left _ hd.le; linarith
      nlinarith
    simp only [herr]
    rw [abs_le]; constructor <;> linarith
  have split : ∀ q, err q ≤ err (q ++ [false]) + err (q ++ [true]) := by
    intro q
    set n := node σ q root with hn
    have hvn : Valid n := node_valid hσ q root hr
    have eL : node σ (q ++ [false]) root = step σ n false := by rw [node_append]; rfl
    have eR : node σ (q ++ [true]) root = step σ n true := by rw [node_append]; rfl
    simp only [herr, eL, eR]
    have hsl := split_len n hvn.2.2
    have hm : n.c + (step σ n false).ℓ = (step σ n true).c := by rw [step_false_ℓ, step_true_c]
    have hend : (step σ n true).c + (step σ n true).ℓ = n.c + n.ℓ := by
      rw [step_true_c, step_true_ℓ]; linarith
    have hI1 : IntervalIntegrable (fun c => prof σ root c ^ 2) volume n.c (step σ n true).c := by
      have := hint _ _ (hin q false) (hin (q ++ [true]) false); rwa [eR] at this
    have hI2 : IntervalIntegrable (fun c => prof σ root c ^ 2) volume (step σ n true).c (n.c + n.ℓ) := by
      have := hint _ _ (hin (q ++ [true]) false) (hin q true); rwa [eR] at this
    rw [← integral_add_adjacent_intervals hI1 hI2, F2_add θ v hadd hadd2 n hvn.2.2, step_false_c, hm, hend]
    have key : ∀ A B C D : ℝ, |A + B - (C + D)| ≤ |A - C| + |B - D| := fun A B C D => by
      rw [show A + B - (C + D) = (A - C) + (B - D) by ring]; exact abs_add_le _ _
    exact key _ _ _ _
  have hκ := kap_nonneg hσ
  have hM0 : 0 ≤ 2 * M := by have := hr.2.1; linarith
  have ind : ∀ k : ℕ, ∀ q, err q ≤ κ ^ k * ((node σ q root).ℓ * (node σ q root).d * (2 * M)) := by
    intro k
    induction k with
    | zero => intro q; simpa using crude q
    | succ k ih =>
      intro q
      set n := node σ q root with hn
      have hvn : Valid n := node_valid hσ q root hr
      have eL : node σ (q ++ [false]) root = step σ n false := by rw [node_append]; rfl
      have eR : node σ (q ++ [true]) root = step σ n true := by rw [node_append]; rfl
      have h1 := ih (q ++ [false])
      have h2 := ih (q ++ [true])
      rw [eL, step_false_ℓ, step_false_d] at h1
      rw [eR, step_true_ℓ, step_true_d] at h2
      obtain ⟨s1, s2, s3⟩ := hσ.2 n.r hvn.2.2
      have hsl := split_len n hvn.2.2
      have hl1 : 0 ≤ n.ℓ * n.r / (1 + n.r) := by have := hvn.2.2; have := hvn.1; positivity
      have hl2 : 0 ≤ n.ℓ / (1 + n.r) := by have := hvn.2.2; have := hvn.1; positivity
      have hd := hvn.2.1
      have hk : 0 ≤ κ ^ k := pow_nonneg hκ k
      have b1 : κ ^ k * (n.ℓ * n.r / (1 + n.r) * (σ n.r * n.d) * (2 * M)) ≤
          κ ^ k * (n.ℓ * n.r / (1 + n.r) * (κ * n.d) * (2 * M)) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left
          (mul_le_mul_of_nonneg_right s2 hd.le) hl1) hM0) hk
      have b2 : κ ^ k * (n.ℓ / (1 + n.r) * ((1 - σ n.r) * n.d) * (2 * M)) ≤
          κ ^ k * (n.ℓ / (1 + n.r) * (κ * n.d) * (2 * M)) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left
          (mul_le_mul_of_nonneg_right s3 hd.le) hl2) hM0) hk
      have hsum : κ ^ k * (n.ℓ * n.r / (1 + n.r) * (κ * n.d) * (2 * M)) +
          κ ^ k * (n.ℓ / (1 + n.r) * (κ * n.d) * (2 * M)) = κ ^ (k + 1) * (n.ℓ * n.d * (2 * M)) := by
        rw [pow_succ]
        have : κ ^ k * (n.ℓ * n.r / (1 + n.r) * (κ * n.d) * (2 * M)) +
            κ ^ k * (n.ℓ / (1 + n.r) * (κ * n.d) * (2 * M)) =
            κ ^ k * κ * n.d * (2 * M) * (n.ℓ * n.r / (1 + n.r) + n.ℓ / (1 + n.r)) := by ring
        rw [this, hsl]; ring
      linarith [split q]
  have hzero : err p = 0 := by
    have hlim : Tendsto (fun k : ℕ => κ ^ k * ((node σ p root).ℓ * (node σ p root).d * (2 * M))) atTop (𝓝 0) := by
      have := (tendsto_pow_atTop_nhds_zero_of_lt_one hκ hσ.1).mul_const
        ((node σ p root).ℓ * (node σ p root).d * (2 * M))
      simpa using this
    exact le_antisymm (ge_of_tendsto' hlim fun k => ind k p) (abs_nonneg _)
  simp only [herr] at hzero
  exact sub_eq_zero.1 (abs_eq_zero.1 hzero)

end L36.Moments
