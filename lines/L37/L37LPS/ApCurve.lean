import Mathlib

/-!
# The standard Apollonian curve (LPS GAFA sec. 6, circle-free description)

LPS GAFA (arXiv 1208.4839v2) sec. 6: for an Apollonian curve with endpoints `p₁, p₂` whose endpoint tangents
meet at `c`, the splitting point is the centroid `s = (p₁ + p₂ + c)/3`; the tangent at `s` is parallel to
`p₁p₂`; and the procedure recurses on `(p₁, c₁, s)` and `(s, c₂, p₂)`, `c₁ = (2p₁ + c)/3`, `c₂ = (2p₂ + c)/3`.

Here we build the curve this procedure determines, for the standard control triangle, as the fixed point of
the corresponding self-similarity operator. Coordinates: a point `a + x (b − a) + y (c − a)` of the control
triangle `(a, c, b)` (start `a`, control `c`, end `b`) is recorded as `(x, w)` with `y = (3/4) w`. In these
coordinates the two child maps are contractions of ratio `11/12` for the sup norm.
-/

namespace L37

open Set Function
open scoped NNReal ENNReal

noncomputable section

/-- Left child map in `(x, w)` coordinates: `(x, y) ↦ (x/3, (x + y)/3)`. -/
def chL (v : ℝ × ℝ) : ℝ × ℝ := (v.1 / 3, (4 * v.1 + 3 * v.2) / 9)

/-- Right child map in `(x, w)` coordinates: `(x, y) ↦ ((1 + 2x + y)/3, (1 − x)/3)`. -/
def chR (v : ℝ × ℝ) : ℝ × ℝ := (1 / 3 + 2 * v.1 / 3 + v.2 / 4, 4 * (1 - v.1) / 9)

theorem chL_end : chL (1, 0) = (1 / 3, 4 / 9) := by simp [chL]
theorem chR_start : chR (0, 0) = (1 / 3, 4 / 9) := by simp [chR]
theorem chL_start : chL (0, 0) = (0, 0) := by simp [chL]
theorem chR_end : chR (1, 0) = (1, 0) := by simp [chR]; norm_num

theorem dist_chL (u v : ℝ × ℝ) : dist (chL u) (chL v) ≤ (11 / 12) * dist u v := by
  rw [Prod.dist_eq, Prod.dist_eq]
  simp only [chL, Real.dist_eq]
  have h1 := le_max_left (|u.1 - v.1|) (|u.2 - v.2|)
  have h2 := le_max_right (|u.1 - v.1|) (|u.2 - v.2|)
  apply max_le
  · rw [show u.1 / 3 - v.1 / 3 = (u.1 - v.1) / 3 by ring, abs_div]
    norm_num; linarith [abs_nonneg (u.1 - v.1)]
  · rw [show (4 * u.1 + 3 * u.2) / 9 - (4 * v.1 + 3 * v.2) / 9 = (4 * (u.1 - v.1) + 3 * (u.2 - v.2)) / 9 by ring,
      abs_div]
    have := abs_add_le (4 * (u.1 - v.1)) (3 * (u.2 - v.2))
    rw [abs_mul, abs_mul] at this
    norm_num at this ⊢
    rw [div_le_iff₀ (by norm_num)]
    have hm : 0 ≤ max |u.1 - v.1| |u.2 - v.2| := le_max_of_le_left (abs_nonneg _)
    linarith

theorem dist_chR (u v : ℝ × ℝ) : dist (chR u) (chR v) ≤ (11 / 12) * dist u v := by
  rw [Prod.dist_eq, Prod.dist_eq]
  simp only [chR, Real.dist_eq]
  have h1 := le_max_left (|u.1 - v.1|) (|u.2 - v.2|)
  have h2 := le_max_right (|u.1 - v.1|) (|u.2 - v.2|)
  apply max_le
  · rw [show 1 / 3 + 2 * u.1 / 3 + u.2 / 4 - (1 / 3 + 2 * v.1 / 3 + v.2 / 4) =
      2 * (u.1 - v.1) / 3 + (u.2 - v.2) / 4 by ring]
    have := abs_add_le (2 * (u.1 - v.1) / 3) ((u.2 - v.2) / 4)
    rw [abs_div, abs_div, abs_mul] at this
    norm_num at this
    linarith
  · rw [show 4 * (1 - u.1) / 9 - 4 * (1 - v.1) / 9 = -(4 * (u.1 - v.1) / 9) by ring, abs_neg, abs_div,
      abs_mul]
    norm_num
    linarith [abs_nonneg (u.1 - v.1)]

theorem continuous_chL : Continuous chL := by unfold chL; fun_prop
theorem continuous_chR : Continuous chR := by unfold chR; fun_prop

/-- Curves on `[0,1]` (as functions on ℝ through `projIcc`) with the standard endpoints. -/
def CurveSpace : Set C(unitInterval, ℝ × ℝ) := {f | f 0 = (0, 0) ∧ f 1 = (1, 0)}

theorem isClosed_curveSpace : IsClosed CurveSpace := by
  show IsClosed ({f : C(unitInterval, ℝ × ℝ) | f 0 = (0, 0)} ∩ {f | f 1 = (1, 0)})
  apply IsClosed.inter
  · exact isClosed_eq (continuous_eval_const 0) continuous_const
  · exact isClosed_eq (continuous_eval_const 1) continuous_const

/-- `t ↦ 2t` and `t ↦ 2t − 1`, clamped to `[0,1]`. -/
def dbl (t : unitInterval) : unitInterval := projIcc 0 1 zero_le_one (2 * (t : ℝ))
def dbl' (t : unitInterval) : unitInterval := projIcc 0 1 zero_le_one (2 * (t : ℝ) - 1)

theorem continuous_dbl : Continuous dbl :=
  continuous_projIcc.comp (continuous_const.mul continuous_subtypeVal)
theorem continuous_dbl' : Continuous dbl' :=
  continuous_projIcc.comp ((continuous_const.mul continuous_subtypeVal).sub continuous_const)

/-- The self-similarity operator on curves with the standard endpoints. -/
def stepFun (f : C(unitInterval, ℝ × ℝ)) (t : unitInterval) : ℝ × ℝ :=
  if (t : ℝ) ≤ 1 / 2 then chL (f (dbl t)) else chR (f (dbl' t))

theorem dbl_half : dbl ⟨1 / 2, by norm_num, by norm_num⟩ = 1 := by
  apply Subtype.ext; simp [dbl, projIcc]
theorem dbl'_half : dbl' ⟨1 / 2, by norm_num, by norm_num⟩ = 0 := by
  apply Subtype.ext; simp [dbl', projIcc]

theorem continuous_stepFun (f : C(unitInterval, ℝ × ℝ)) (hf : f ∈ CurveSpace) :
    Continuous (stepFun f) := by
  apply Continuous.if_le
  · exact continuous_chL.comp (f.continuous.comp continuous_dbl)
  · exact continuous_chR.comp (f.continuous.comp continuous_dbl')
  · exact continuous_subtypeVal
  · exact continuous_const
  · intro t ht
    have : t = ⟨1 / 2, by norm_num, by norm_num⟩ := Subtype.ext ht
    subst this
    rw [dbl_half, dbl'_half, hf.1, hf.2, chL_end, chR_start]

def step (f : CurveSpace) : CurveSpace :=
  ⟨⟨stepFun f.1, continuous_stepFun f.1 f.2⟩, by
    constructor
    · show stepFun f.1 0 = (0, 0)
      have : dbl 0 = 0 := by apply Subtype.ext; simp [dbl, projIcc]
      simp [stepFun, this, f.2.1, chL_start]
    · show stepFun f.1 1 = (1, 0)
      have : dbl' 1 = 1 := by apply Subtype.ext; simp [dbl', projIcc]; norm_num
      simp only [stepFun]
      rw [if_neg (by simp; norm_num), this, f.2.2, chR_end]⟩

theorem step_contracting : ContractingWith (11 / 12 : NNReal) step := by
  constructor
  · rw [← NNReal.coe_lt_coe]; norm_num
  · apply LipschitzWith.of_dist_le_mul
    intro f g
    show dist (step f).1 (step g).1 ≤ _
    rw [ContinuousMap.dist_le (by positivity)]
    intro t
    show dist (stepFun f.1 t) (stepFun g.1 t) ≤ _
    have hfg : ∀ s, dist (f.1 s) (g.1 s) ≤ dist f g := fun s => ContinuousMap.dist_apply_le_dist s
    simp only [stepFun]
    split_ifs
    · exact (dist_chL _ _).trans (by push_cast; nlinarith [hfg (dbl t)])
    · exact (dist_chR _ _).trans (by push_cast; nlinarith [hfg (dbl' t)])

instance : CompleteSpace CurveSpace := isClosed_curveSpace.completeSpace_coe

instance : Nonempty CurveSpace :=
  ⟨⟨⟨fun t => ((t : ℝ), 0), by fun_prop⟩, by simp, by simp⟩⟩

/-- **The standard Apollonian curve** in `(x, w)` coordinates. -/
def stdCurve : CurveSpace := ContractingWith.fixedPoint step step_contracting

theorem stdCurve_fixed : step stdCurve = stdCurve := ContractingWith.fixedPoint_isFixedPt step_contracting

/-- Self-similarity: `σ(t) = L(σ(2t))` for `t ≤ 1/2` and `σ(t) = R(σ(2t − 1))` for `t ≥ 1/2`. -/
theorem stdCurve_eq (t : unitInterval) :
    stdCurve.1 t = stepFun stdCurve.1 t := by
  conv_lhs => rw [← stdCurve_fixed]
  rfl

theorem stdCurve_zero : stdCurve.1 0 = (0, 0) := stdCurve.2.1
theorem stdCurve_one : stdCurve.1 1 = (1, 0) := stdCurve.2.2

/-! ## Containment in the control triangle -/

/-- The closed standard control triangle in `(x, w)` coordinates (`y = 3w/4`): `x ≥ 0, y ≥ 0, x + y ≤ 1`. -/
def Tri : Set (ℝ × ℝ) := {v | 0 ≤ v.1 ∧ 0 ≤ v.2 ∧ v.1 + 3 / 4 * v.2 ≤ 1}

/-- Left child triangle `(a, c₁, s)`: `0 ≤ x ≤ y ≤ 1/3`. -/
def TriL : Set (ℝ × ℝ) := {v | 0 ≤ v.1 ∧ v.1 ≤ 3 / 4 * v.2 ∧ 3 / 4 * v.2 ≤ 1 / 3}

/-- Right child triangle `(s, c₂, b)`: `y ≤ 1/3, x + y ≤ 1, x + 2y ≥ 1`. -/
def TriR : Set (ℝ × ℝ) := {v | 3 / 4 * v.2 ≤ 1 / 3 ∧ v.1 + 3 / 4 * v.2 ≤ 1 ∧ 1 ≤ v.1 + 2 * (3 / 4 * v.2)}

theorem chL_mem {v : ℝ × ℝ} (h : v ∈ Tri) : chL v ∈ TriL := by
  obtain ⟨h1, h2, h3⟩ := h
  refine ⟨?_, ?_, ?_⟩ <;> simp only [chL] <;> linarith

theorem chR_mem {v : ℝ × ℝ} (h : v ∈ Tri) : chR v ∈ TriR := by
  obtain ⟨h1, h2, h3⟩ := h
  refine ⟨?_, ?_, ?_⟩ <;> simp only [chR] <;> linarith

theorem TriL_sub : TriL ⊆ Tri := fun v ⟨h1, h2, h3⟩ => ⟨h1, by linarith, by linarith⟩
theorem TriR_sub : TriR ⊆ Tri := fun v ⟨h1, h2, h3⟩ => ⟨by linarith, by linarith, h2⟩

theorem TriL_inter_TriR {v : ℝ × ℝ} (h1 : v ∈ TriL) (h2 : v ∈ TriR) : v = (1 / 3, 4 / 9) := by
  obtain ⟨a1, a2, a3⟩ := h1
  obtain ⟨b1, b2, b3⟩ := h2
  have e1 : v.2 = 4 / 9 := by linarith
  have e2 : v.1 = 1 / 3 := by linarith
  exact Prod.ext e2 e1

theorem isClosed_Tri : IsClosed Tri := by
  show IsClosed ({v : ℝ × ℝ | 0 ≤ v.1} ∩ ({v | 0 ≤ v.2} ∩ {v | v.1 + 3 / 4 * v.2 ≤ 1}))
  exact (isClosed_le continuous_const continuous_fst).inter
    ((isClosed_le continuous_const continuous_snd).inter (isClosed_le (by fun_prop) continuous_const))

/-- Curves with values in `Tri`. -/
def InTri : Set CurveSpace := {f | ∀ t, f.1 t ∈ Tri}

theorem isClosed_InTri : IsClosed InTri := by
  have : InTri = ⋂ t, {f : CurveSpace | f.1 t ∈ Tri} := by ext f; simp [InTri]
  rw [this]
  exact isClosed_iInter fun t => isClosed_Tri.preimage
    ((continuous_eval_const t).comp continuous_subtypeVal)

theorem step_InTri {f : CurveSpace} (hf : f ∈ InTri) : step f ∈ InTri := by
  intro t
  show stepFun f.1 t ∈ Tri
  simp only [stepFun]
  split_ifs
  · exact TriL_sub (chL_mem (hf _))
  · exact TriR_sub (chR_mem (hf _))

/-- The standard curve lies in the closed control triangle. -/
theorem stdCurve_mem_Tri (t : unitInterval) : stdCurve.1 t ∈ Tri := by
  have line : (⟨⟨fun t => ((t : ℝ), 0), by fun_prop⟩, by simp, by simp⟩ : CurveSpace) ∈ InTri := by
    intro t; exact ⟨t.2.1, le_refl _, by simp; exact t.2.2⟩
  have hlim := ContractingWith.tendsto_iterate_fixedPoint step_contracting
    (⟨⟨fun t => ((t : ℝ), 0), by fun_prop⟩, by simp, by simp⟩ : CurveSpace)
  have hmem : ∀ n, (step^[n] ⟨⟨fun t => ((t : ℝ), 0), by fun_prop⟩, by simp, by simp⟩) ∈ InTri := by
    intro n
    induction n with
    | zero => exact line
    | succ n ih => rw [Function.iterate_succ_apply']; exact step_InTri ih
  exact isClosed_InTri.mem_of_tendsto hlim (Filter.Eventually.of_forall hmem) t

theorem stdCurve_left {t : unitInterval} (ht : (t : ℝ) ≤ 1 / 2) :
    stdCurve.1 t = chL (stdCurve.1 (dbl t)) := by
  rw [stdCurve_eq]; simp only [stepFun, if_pos ht]

theorem stdCurve_right {t : unitInterval} (ht : 1 / 2 ≤ (t : ℝ)) :
    stdCurve.1 t = chR (stdCurve.1 (dbl' t)) := by
  rw [stdCurve_eq]
  by_cases h : (t : ℝ) ≤ 1 / 2
  · have : (t : ℝ) = 1 / 2 := le_antisymm h ht
    have ht' : t = ⟨1 / 2, by norm_num, by norm_num⟩ := Subtype.ext this
    subst ht'
    simp only [stepFun, h, if_true, dbl_half, dbl'_half, stdCurve_zero, stdCurve_one, chL_end, chR_start]
  · simp only [stepFun, if_neg h]

/-! ## Injectivity -/

theorem chL_injective : Injective chL := by
  intro u v h
  simp only [chL, Prod.mk.injEq] at h
  exact Prod.ext (by linarith [h.1]) (by linarith [h.1, h.2])

theorem chR_injective : Injective chR := by
  intro u v h
  simp only [chR, Prod.mk.injEq] at h
  have e1 : u.1 = v.1 := by linarith [h.2]
  exact Prod.ext e1 (by rw [e1] at h; linarith [h.1])

theorem dbl_val {t : unitInterval} (ht : (t : ℝ) ≤ 1 / 2) : ((dbl t : unitInterval) : ℝ) = 2 * t := by
  simp only [dbl]
  rw [projIcc_of_mem _ ⟨by linarith [t.2.1], by linarith⟩]

theorem dbl'_val {t : unitInterval} (ht : 1 / 2 ≤ (t : ℝ)) : ((dbl' t : unitInterval) : ℝ) = 2 * t - 1 := by
  simp only [dbl']
  rw [projIcc_of_mem _ ⟨by linarith, by linarith [t.2.2]⟩]

theorem not_end_TriL : ((1 : ℝ), (0 : ℝ)) ∉ TriL := fun ⟨_, h, _⟩ => by norm_num at h
theorem not_start_TriR : ((0 : ℝ), (0 : ℝ)) ∉ TriR := fun ⟨_, _, h⟩ => by norm_num at h

theorem stdCurve_ne_end_aux (n : ℕ) : ∀ u : unitInterval, (1 / 2 : ℝ) ^ n ≤ 1 - u →
    stdCurve.1 u ≠ (1, 0) := by
  induction n with
  | zero =>
    intro u hu h
    have hu0 : (u : ℝ) ≤ 1 / 2 := by simp at hu; linarith [u.2.1]
    rw [stdCurve_left hu0] at h
    exact not_end_TriL (h ▸ chL_mem (stdCurve_mem_Tri _))
  | succ n ih =>
    intro u hu h
    by_cases hu0 : (u : ℝ) ≤ 1 / 2
    · rw [stdCurve_left hu0] at h
      exact not_end_TriL (h ▸ chL_mem (stdCurve_mem_Tri _))
    · push Not at hu0
      rw [stdCurve_right hu0.le, ← chR_end] at h
      apply ih (dbl' u) _ (chR_injective h)
      rw [dbl'_val hu0.le]
      rw [pow_succ] at hu
      linarith

theorem stdCurve_ne_start_aux (n : ℕ) : ∀ u : unitInterval, (1 / 2 : ℝ) ^ n ≤ u →
    stdCurve.1 u ≠ (0, 0) := by
  induction n with
  | zero =>
    intro u hu h
    have hu0 : 1 / 2 ≤ (u : ℝ) := by simp at hu; linarith [u.2.2]
    rw [stdCurve_right hu0] at h
    exact not_start_TriR (h ▸ chR_mem (stdCurve_mem_Tri _))
  | succ n ih =>
    intro u hu h
    by_cases hu0 : 1 / 2 ≤ (u : ℝ)
    · rw [stdCurve_right hu0] at h
      exact not_start_TriR (h ▸ chR_mem (stdCurve_mem_Tri _))
    · push Not at hu0
      rw [stdCurve_left hu0.le, ← chL_start] at h
      apply ih (dbl u) _ (chL_injective h)
      rw [dbl_val hu0.le]
      rw [pow_succ] at hu
      linarith

theorem exists_pow_le {ε : ℝ} (hε : 0 < ε) : ∃ n : ℕ, (1 / 2 : ℝ) ^ n ≤ ε := by
  obtain ⟨n, hn⟩ := exists_pow_lt_of_lt_one hε (by norm_num : (1 / 2 : ℝ) < 1)
  exact ⟨n, hn.le⟩

theorem stdCurve_ne_end {u : unitInterval} (hu : (u : ℝ) < 1) : stdCurve.1 u ≠ (1, 0) := by
  obtain ⟨n, hn⟩ := exists_pow_le (by linarith : (0 : ℝ) < 1 - u)
  exact stdCurve_ne_end_aux n u hn

theorem stdCurve_ne_start {u : unitInterval} (hu : 0 < (u : ℝ)) : stdCurve.1 u ≠ (0, 0) := by
  obtain ⟨n, hn⟩ := exists_pow_le hu
  exact stdCurve_ne_start_aux n u hn

theorem stdCurve_inj_aux (n : ℕ) : ∀ t₁ t₂ : unitInterval, (1 / 2 : ℝ) ^ n ≤ (t₂ : ℝ) - t₁ →
    stdCurve.1 t₁ ≠ stdCurve.1 t₂ := by
  -- spanning case, used at every level
  have span : ∀ t₁ t₂ : unitInterval, (t₁ : ℝ) < t₂ → (t₁ : ℝ) ≤ 1 / 2 → 1 / 2 ≤ (t₂ : ℝ) →
      stdCurve.1 t₁ ≠ stdCurve.1 t₂ := by
    intro t₁ t₂ h12 h1 h2 h
    have m1 : stdCurve.1 t₁ ∈ TriL := by rw [stdCurve_left h1]; exact chL_mem (stdCurve_mem_Tri _)
    have m2 : stdCurve.1 t₂ ∈ TriR := by rw [stdCurve_right h2]; exact chR_mem (stdCurve_mem_Tri _)
    have hs := TriL_inter_TriR m1 (h ▸ m2)
    rcases lt_or_eq_of_le h1 with h1' | h1'
    · rw [stdCurve_left h1, ← chL_end] at hs
      exact stdCurve_ne_end (by rw [dbl_val h1]; linarith) (chL_injective hs)
    · have h2' : 1 / 2 < (t₂ : ℝ) := by linarith
      rw [h, stdCurve_right h2, ← chR_start] at hs
      exact stdCurve_ne_start (by rw [dbl'_val h2]; linarith) (chR_injective hs)
  induction n with
  | zero =>
    intro t₁ t₂ h
    simp at h
    exact span t₁ t₂ (by linarith) (by linarith [t₂.2.2]) (by linarith [t₁.2.1])
  | succ n ih =>
    intro t₁ t₂ h
    have hpos : (0 : ℝ) < (1 / 2) ^ (n + 1) := by positivity
    by_cases h1 : (t₁ : ℝ) ≤ 1 / 2
    · by_cases h2 : 1 / 2 ≤ (t₂ : ℝ)
      · exact span t₁ t₂ (by linarith) h1 h2
      · push Not at h2
        intro e
        rw [stdCurve_left h1, stdCurve_left h2.le] at e
        apply ih (dbl t₁) (dbl t₂) _ (chL_injective e)
        rw [dbl_val h1, dbl_val h2.le, pow_succ] at *
        linarith
    · push Not at h1
      have h2 : 1 / 2 ≤ (t₂ : ℝ) := by linarith
      intro e
      rw [stdCurve_right h1.le, stdCurve_right h2] at e
      apply ih (dbl' t₁) (dbl' t₂) _ (chR_injective e)
      rw [dbl'_val h1.le, dbl'_val h2, pow_succ] at *
      linarith

/-- **The standard Apollonian curve is injective.** -/
theorem stdCurve_injective : Injective stdCurve.1 := by
  intro t₁ t₂ h
  by_contra hne
  rcases lt_or_gt_of_ne (fun e : (t₁ : ℝ) = t₂ => hne (Subtype.ext e)) with hlt | hlt
  · obtain ⟨n, hn⟩ := exists_pow_le (by linarith : (0 : ℝ) < t₂ - t₁)
    exact stdCurve_inj_aux n t₁ t₂ hn h
  · obtain ⟨n, hn⟩ := exists_pow_le (by linarith : (0 : ℝ) < t₁ - t₂)
    exact stdCurve_inj_aux n t₂ t₁ hn h.symm

end

end L37
