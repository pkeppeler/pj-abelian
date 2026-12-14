import L36StepD.OneDim

/-!
# A2. Lemma R (L9 NOTES sec. 4.3): Lipschitz gradient from a piece decomposition

L9 NOTES 4.3: "Let u in C^1(Omega). Suppose Omega = (union of disjoint open sets D_j) union N', and fix two linearly
independent directions e1, e2. Assume for every compact K in Omega there is C_K with:
(i) |Du(x) - Du(y)| <= C_K |x - y| whenever the segment [x, y] lies in D_j cap K for one j;
(ii) for i = 1, 2 and a.e. line l in direction e_i, N' cap l cap K is countable.
Then Du is Lipschitz on every compact parallelogram P in Omega with sides parallel to e1, e2, with constant
kappa C_P (kappa depends only on the angle between e1 and e2)."

Lean form. Nothing here is specific to gradients: `G : V → W` is any map (in the application `G = Du`), `V`, `W`
real normed spaces. A parallelogram is `pg p e f '' (Icc (-r) r ×ˢ Icc (-r) r)`, `pg p e f a b = p + a • e + b • f`.
* `segment_bound`: the one-dimensional step (A1 applied to `ℓ ∘ g` for a norming functional `ℓ`).
* `lemmaR_pg`: hypothesis (i) is used in its local form `hloc` (forward difference quotients along `e` and `f` at
  points off `N` are at most `C`); hypothesis (ii) is `hlineE`, `hlineF` (a.e. line of the parallelogram meets `N`
  in a countable set). Conclusion: `‖G x - G y‖ ≤ C (|a - a'| ‖e‖ + |b - b'| ‖f‖)` in parallelogram coordinates.
* `hloc_of_pieces`: (i) in the NOTES' form (segments inside one open piece) implies `hloc`.
-/

namespace L36

open Set Filter Topology MeasureTheory

section Segment

variable {W : Type*} [NormedAddCommGroup W] [NormedSpace ℝ W]

/-- One-dimensional step of Lemma R, vector-valued. -/
theorem segment_bound {g : ℝ → W} {a b C : ℝ} (hab : a ≤ b) (hg : ContinuousOn g (Icc a b))
    {E : Set ℝ} (hE : E.Countable)
    (hD : ∀ t ∈ Ico a b, t ∉ E → ∀ ε > 0, ∀ᶠ s in 𝓝[>] t, ‖g s - g t‖ ≤ (C + ε) * (s - t)) :
    ‖g b - g a‖ ≤ C * (b - a) := by
  obtain ⟨ℓ, hℓ, hℓx⟩ := exists_dual_vector'' ℝ (g b - g a)
  have hcont : ContinuousOn (fun t => ℓ (g t)) (Icc a b) := ℓ.continuous.comp_continuousOn hg
  have key := sub_le_of_dini (C := C) hcont hE (by
    intro t ht htE ε hε
    filter_upwards [hD t ht htE ε hε] with s hs
    have h1 : ℓ (g s) - ℓ (g t) = ℓ (g s - g t) := by simp
    have h2 : ℓ (g s - g t) ≤ ‖ℓ‖ * ‖g s - g t‖ := (le_abs_self _).trans (ℓ.le_opNorm _)
    have h3 : ‖ℓ‖ * ‖g s - g t‖ ≤ ‖g s - g t‖ := by
      nlinarith [norm_nonneg (g s - g t), norm_nonneg ℓ]
    linarith) (left_mem_Icc.2 hab) (right_mem_Icc.2 hab) hab
  have : ℓ (g b) - ℓ (g a) = ‖g b - g a‖ := by
    have := hℓx; simp only [map_sub] at this; exact_mod_cast this
  linarith

end Segment

section Parallelogram

variable {V W : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] [NormedAddCommGroup W] [NormedSpace ℝ W]

/-- Parallelogram coordinates. -/
def pg (p e f : V) (a b : ℝ) : V := p + a • e + b • f

/-- The closed parallelogram of half-width `r`. -/
def Pgram (p e f : V) (r : ℝ) : Set V := (fun q : ℝ × ℝ => pg p e f q.1 q.2) '' (Icc (-r) r ×ˢ Icc (-r) r)

lemma pg_mem {p e f : V} {r a b : ℝ} (ha : a ∈ Icc (-r) r) (hb : b ∈ Icc (-r) r) : pg p e f a b ∈ Pgram p e f r :=
  ⟨(a, b), ⟨ha, hb⟩, rfl⟩

lemma continuous_pg (p e f : V) : Continuous fun q : ℝ × ℝ => pg p e f q.1 q.2 := by
  unfold pg; fun_prop

lemma pg_add_e (p e f : V) (a b s : ℝ) : pg p e f (a + s) b = pg p e f a b + s • e := by
  unfold pg; rw [add_smul]; abel

lemma pg_add_f (p e f : V) (a b s : ℝ) : pg p e f a (b + s) = pg p e f a b + s • f := by
  unfold pg; rw [add_smul]; abel

/-- Transport of a forward-difference bound from `𝓝[>] 0` to `𝓝[>] t`. -/
lemma eventually_nhdsGT_shift {P : ℝ → Prop} {t : ℝ} (h : ∀ᶠ s in 𝓝[>] (0 : ℝ), P s) :
    ∀ᶠ s in 𝓝[>] t, P (s - t) := by
  have hmap : Tendsto (fun s => s - t) (𝓝[>] t) (𝓝[>] 0) := by
    refine tendsto_nhdsWithin_of_tendsto_nhds_of_eventually_within _ ?_ ?_
    · have : Tendsto (fun s => s - t) (𝓝 t) (𝓝 (t - t)) := tendsto_id.sub tendsto_const_nhds
      rw [sub_self] at this
      exact this.mono_left nhdsWithin_le_nhds
    · filter_upwards [self_mem_nhdsWithin] with s hs
      exact sub_pos.2 (mem_Ioi.1 hs)
  exact hmap.eventually h

/-- A relatively open subset of `[-r, r]` (`r > 0`) that is a.e. empty is empty: the form used to pass from a.e.
line to every line. -/
lemma forall_of_ae_of_closed {φ : ℝ → ℝ} {r c : ℝ} (hr : 0 < r) (hφ : ContinuousOn φ (Icc (-r) r))
    (hae : ∀ᵐ b ∂(volume.restrict (Icc (-r) r)), φ b ≤ c) : ∀ b ∈ Icc (-r) r, φ b ≤ c := by
  intro b hb
  by_contra hlt
  push Not at hlt
  -- a neighbourhood of `b` in `[-r, r]` where `φ > c`
  have hopen : ∀ᶠ x in 𝓝[Icc (-r) r] b, c < φ x :=
    (hφ b hb).eventually (lt_mem_nhds hlt)
  obtain ⟨δ, hδ, hball⟩ := Metric.mem_nhdsWithin_iff.1 hopen
  -- the set `Icc (-r) r ∩ ball b δ` contains a nondegenerate interval
  have hsub : ∃ lo hi, lo < hi ∧ Icc lo hi ⊆ Metric.ball b δ ∩ Icc (-r) r := by
    rcases le_or_gt b 0 with h | h
    · refine ⟨b, b + min (δ / 2) r, by have := lt_min (half_pos hδ) hr; linarith, ?_⟩
      intro x hx
      refine ⟨?_, ?_, ?_⟩
      · rw [Metric.mem_ball, Real.dist_eq, abs_lt]
        constructor <;> nlinarith [hx.1, hx.2, min_le_left (δ / 2) r]
      · linarith [hx.1, hb.1]
      · nlinarith [hx.2, min_le_right (δ / 2) r]
    · refine ⟨b - min (δ / 2) r, b, by have := lt_min (half_pos hδ) hr; linarith, ?_⟩
      intro x hx
      refine ⟨?_, ?_, ?_⟩
      · rw [Metric.mem_ball, Real.dist_eq, abs_lt]
        constructor <;> nlinarith [hx.1, hx.2, min_le_left (δ / 2) r]
      · nlinarith [hx.1, min_le_right (δ / 2) r]
      · linarith [hx.2, hb.2]
  obtain ⟨lo, hi, hlohi, hI⟩ := hsub
  have hbad : ∀ x ∈ Icc lo hi, c < φ x := fun x hx => hball ⟨(hI hx).1, (hI hx).2⟩
  rw [ae_restrict_iff' measurableSet_Icc] at hae
  have hnull : volume (Icc lo hi) = 0 := by
    rw [ae_iff] at hae
    refine measure_mono_null ?_ hae
    intro x hx
    simp only [mem_ofPred_eq, not_forall, not_le]
    exact ⟨(hI hx).2, hbad x hx⟩
  rw [Real.volume_Icc] at hnull
  have : (0 : ENNReal) < ENNReal.ofReal (hi - lo) := ENNReal.ofReal_pos.2 (by linarith)
  exact absurd hnull this.ne'

variable {G : V → W} {p e f : V} {r C : ℝ}

/-- Lemma R along one family of lines, for one good line (parameter `b`). -/
lemma line_bound_e (_hC : 0 ≤ C) (hG : ContinuousOn G (Pgram p e f r)) {N : Set V}
    (hloc : ∀ x ∈ Pgram p e f r, x ∉ N → ∀ ε > 0, ∀ᶠ s in 𝓝[>] (0 : ℝ), ‖G (x + s • e) - G x‖ ≤ (C + ε) * s)
    {b : ℝ} (hb : b ∈ Icc (-r) r) (hcount : {a ∈ Icc (-r) r | pg p e f a b ∈ N}.Countable)
    {a a' : ℝ} (ha : a ∈ Icc (-r) r) (ha' : a' ∈ Icc (-r) r) (haa : a ≤ a') :
    ‖G (pg p e f a' b) - G (pg p e f a b)‖ ≤ C * (a' - a) := by
  refine segment_bound (g := fun t => G (pg p e f t b)) haa ?_ hcount ?_
  · have hmaps : MapsTo (fun t => pg p e f t b) (Icc a a') (Pgram p e f r) := fun t ht =>
      pg_mem ⟨le_trans ha.1 ht.1, le_trans ht.2 ha'.2⟩ hb
    exact hG.comp ((continuous_pg p e f).comp (continuous_id.prodMk continuous_const)).continuousOn hmaps
  · intro t ht htE ε hε
    have htr : t ∈ Icc (-r) r := ⟨le_trans ha.1 ht.1, le_trans ht.2.le ha'.2⟩
    have hx : pg p e f t b ∉ N := fun hN => htE ⟨htr, hN⟩
    have h1 := eventually_nhdsGT_shift (t := t) (hloc _ (pg_mem htr hb) hx ε hε)
    filter_upwards [h1] with s hs
    have : pg p e f s b = pg p e f t b + (s - t) • e := by
      rw [← pg_add_e]; congr 1; ring
    simpa [this] using hs

lemma line_bound_f (_hC : 0 ≤ C) (hG : ContinuousOn G (Pgram p e f r)) {N : Set V}
    (hloc : ∀ x ∈ Pgram p e f r, x ∉ N → ∀ ε > 0, ∀ᶠ s in 𝓝[>] (0 : ℝ), ‖G (x + s • f) - G x‖ ≤ (C + ε) * s)
    {a : ℝ} (ha : a ∈ Icc (-r) r) (hcount : {b ∈ Icc (-r) r | pg p e f a b ∈ N}.Countable)
    {b b' : ℝ} (hb : b ∈ Icc (-r) r) (hb' : b' ∈ Icc (-r) r) (hbb : b ≤ b') :
    ‖G (pg p e f a b') - G (pg p e f a b)‖ ≤ C * (b' - b) := by
  refine segment_bound (g := fun t => G (pg p e f a t)) hbb ?_ hcount ?_
  · have hmaps : MapsTo (fun t => pg p e f a t) (Icc b b') (Pgram p e f r) := fun t ht =>
      pg_mem ha ⟨le_trans hb.1 ht.1, le_trans ht.2 hb'.2⟩
    exact hG.comp ((continuous_pg p e f).comp (continuous_const.prodMk continuous_id)).continuousOn hmaps
  · intro t ht htE ε hε
    have htr : t ∈ Icc (-r) r := ⟨le_trans hb.1 ht.1, le_trans ht.2.le hb'.2⟩
    have hx : pg p e f a t ∉ N := fun hN => htE ⟨htr, hN⟩
    have h1 := eventually_nhdsGT_shift (t := t) (hloc _ (pg_mem ha htr) hx ε hε)
    filter_upwards [h1] with s hs
    have : pg p e f a s = pg p e f a t + (s - t) • f := by
      rw [← pg_add_f]; congr 1; ring
    simpa [this] using hs

/-- **Lemma R (L9 NOTES 4.3), parallelogram form.** On the closed parallelogram `Pgram p e f r` (`r > 0`), let `G`
be continuous; at every point off `N` let the forward difference quotients of `G` along `e` and along `f` be at most
`C` (`hlocE`, `hlocF`; hypothesis (i), see `hloc_of_pieces`); and let a.e. line of the parallelogram in direction
`e`, and in direction `f`, meet `N` in a countable set (`hlineE`, `hlineF`; hypothesis (ii)). Then
`‖G (pg a b) - G (pg a' b')‖ ≤ C (|a - a'| + |b - b'|)`: in particular `G` is Lipschitz on the parallelogram
whenever `e`, `f` are linearly independent (`kappa` = the norm of the coordinate map). Here the step lengths
`‖e‖`, `‖f‖` are absorbed into `C` (the hypotheses are stated per unit parameter). -/
theorem lemmaR_pg (hr : 0 < r) (hC : 0 ≤ C) (hG : ContinuousOn G (Pgram p e f r)) {N : Set V}
    (hlocE : ∀ x ∈ Pgram p e f r, x ∉ N → ∀ ε > 0, ∀ᶠ s in 𝓝[>] (0 : ℝ), ‖G (x + s • e) - G x‖ ≤ (C + ε) * s)
    (hlocF : ∀ x ∈ Pgram p e f r, x ∉ N → ∀ ε > 0, ∀ᶠ s in 𝓝[>] (0 : ℝ), ‖G (x + s • f) - G x‖ ≤ (C + ε) * s)
    (hlineE : ∀ᵐ b ∂(volume.restrict (Icc (-r) r)), {a ∈ Icc (-r) r | pg p e f a b ∈ N}.Countable)
    (hlineF : ∀ᵐ a ∂(volume.restrict (Icc (-r) r)), {b ∈ Icc (-r) r | pg p e f a b ∈ N}.Countable)
    {a b a' b' : ℝ} (ha : a ∈ Icc (-r) r) (hb : b ∈ Icc (-r) r) (ha' : a' ∈ Icc (-r) r) (hb' : b' ∈ Icc (-r) r) :
    ‖G (pg p e f a b) - G (pg p e f a' b')‖ ≤ C * (|a - a'| + |b - b'|) := by
  have hcomp : ∀ {φ : ℝ → V}, Continuous φ → MapsTo φ (Icc (-r) r) (Pgram p e f r) →
      ContinuousOn (fun t => G (φ t)) (Icc (-r) r) := fun hφ hm => hG.comp hφ.continuousOn hm
  -- every line in direction e
  have allE : ∀ b ∈ Icc (-r) r, ∀ a ∈ Icc (-r) r, ∀ a' ∈ Icc (-r) r,
      ‖G (pg p e f a b) - G (pg p e f a' b)‖ ≤ C * |a - a'| := by
    intro b hb a ha a' ha'
    have key : ∀ x ∈ Icc (-r) r, ∀ y ∈ Icc (-r) r, x ≤ y →
        ∀ b ∈ Icc (-r) r, ‖G (pg p e f y b) - G (pg p e f x b)‖ ≤ C * (y - x) := by
      intro x hx y hy hxy
      refine forall_of_ae_of_closed hr ?_ ?_
      · refine ContinuousOn.norm (ContinuousOn.sub ?_ ?_)
        · exact hcomp ((continuous_pg p e f).comp (continuous_const.prodMk continuous_id))
            fun t ht => pg_mem hy ht
        · exact hcomp ((continuous_pg p e f).comp (continuous_const.prodMk continuous_id))
            fun t ht => pg_mem hx ht
      · filter_upwards [hlineE, ae_restrict_mem measurableSet_Icc] with b hcnt hbI
        exact line_bound_e hC hG hlocE hbI hcnt hx hy hxy
    rcases le_total a a' with h | h
    · rw [norm_sub_rev, abs_of_nonpos (by linarith)]
      have := key a ha a' ha' h b hb; linarith
    · rw [abs_of_nonneg (by linarith)]
      exact key a' ha' a ha h b hb
  have allF : ∀ a ∈ Icc (-r) r, ∀ b ∈ Icc (-r) r, ∀ b' ∈ Icc (-r) r,
      ‖G (pg p e f a b) - G (pg p e f a b')‖ ≤ C * |b - b'| := by
    intro a ha b hb b' hb'
    have key : ∀ x ∈ Icc (-r) r, ∀ y ∈ Icc (-r) r, x ≤ y →
        ∀ a ∈ Icc (-r) r, ‖G (pg p e f a y) - G (pg p e f a x)‖ ≤ C * (y - x) := by
      intro x hx y hy hxy
      refine forall_of_ae_of_closed hr ?_ ?_
      · refine ContinuousOn.norm (ContinuousOn.sub ?_ ?_)
        · exact hcomp ((continuous_pg p e f).comp (continuous_id.prodMk continuous_const))
            fun t ht => pg_mem ht hy
        · exact hcomp ((continuous_pg p e f).comp (continuous_id.prodMk continuous_const))
            fun t ht => pg_mem ht hx
      · filter_upwards [hlineF, ae_restrict_mem measurableSet_Icc] with a hcnt haI
        exact line_bound_f hC hG hlocF haI hcnt hx hy hxy
    rcases le_total b b' with h | h
    · rw [norm_sub_rev, abs_of_nonpos (by linarith)]
      have := key b hb b' hb' h a ha; linarith
    · rw [abs_of_nonneg (by linarith)]
      exact key b' hb' b hb h a ha
  calc ‖G (pg p e f a b) - G (pg p e f a' b')‖
      ≤ ‖G (pg p e f a b) - G (pg p e f a' b)‖ + ‖G (pg p e f a' b) - G (pg p e f a' b')‖ :=
        norm_sub_le_norm_sub_add_norm_sub _ _ _
    _ ≤ C * |a - a'| + C * |b - b'| := add_le_add (allE b hb a ha a' ha') (allF a' ha' b hb b' hb')
    _ = C * (|a - a'| + |b - b'|) := by ring

/-- **Hypothesis (i) of Lemma R in the NOTES' form gives `hloc`.** If `x` lies in an open set `D` (a piece) and `G`
is `C`-Lipschitz along every segment `[x, y] ⊆ D ∩ K` with `K` a neighbourhood of `x`, then the forward difference
quotients of `G` at `x` along `v` are at most `C ‖v‖`. -/
theorem hloc_of_pieces {D K : Set V} {x v : V} (hD : IsOpen D) (hK : K ∈ 𝓝 x) (hx : x ∈ D) {C : ℝ}
    (hC : 0 ≤ C) (hlip : ∀ y z, segment ℝ y z ⊆ D ∩ K → ‖G y - G z‖ ≤ C * ‖y - z‖) :
    ∀ ε > 0, ∀ᶠ s in 𝓝[>] (0 : ℝ), ‖G (x + s • v) - G x‖ ≤ (C * ‖v‖ + ε) * s := by
  intro ε hε
  have hnhds : D ∩ K ∈ 𝓝 x := Filter.inter_mem (hD.mem_nhds hx) hK
  obtain ⟨δ, hδ, hball⟩ := Metric.mem_nhds_iff.1 hnhds
  have hev : ∀ᶠ s in 𝓝[>] (0 : ℝ), s * ‖v‖ < δ ∧ 0 < s := by
    have h1 : ∀ᶠ s in 𝓝 (0 : ℝ), s * ‖v‖ < δ := by
      have : Tendsto (fun s : ℝ => s * ‖v‖) (𝓝 0) (𝓝 (0 * ‖v‖)) := tendsto_id.mul_const _
      rw [zero_mul] at this
      exact this.eventually (gt_mem_nhds hδ)
    exact (eventually_nhdsWithin_of_eventually_nhds h1).and self_mem_nhdsWithin
  filter_upwards [hev] with s ⟨hs, hs0⟩
  have hseg : segment ℝ (x + s • v) x ⊆ D ∩ K := by
    intro y hy
    apply hball
    rw [segment_symm] at hy
    have hconv : Metric.ball x δ ⊆ Metric.ball x δ := le_rfl
    have hxb : x ∈ Metric.ball x δ := Metric.mem_ball_self hδ
    have hxsb : x + s • v ∈ Metric.ball x δ := by
      rw [Metric.mem_ball, dist_eq_norm, add_sub_cancel_left, norm_smul, Real.norm_eq_abs,
        abs_of_pos hs0]
      exact hs
    exact (convex_ball x δ).segment_subset hxb hxsb hy
  have := hlip _ _ hseg
  rw [add_sub_cancel_left, norm_smul, Real.norm_eq_abs, abs_of_pos hs0] at this
  nlinarith [norm_nonneg v]

end Parallelogram

end L36
