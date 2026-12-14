import Mathlib

/-!
# A1. The one-dimensional fact behind Lemma R (L9 NOTES sec. 4.3)

L9 NOTES 4.3: "if f is continuous on [a, b] and D^+f(t) := limsup_{s -> t+} (f(s) - f(t))/(s - t) <= 0 for all t
outside a countable set E, then f is nonincreasing."

We state the Dini hypothesis in the weakest form the proof uses: for every `ε > 0` there are points `s > t`
arbitrarily close to `t` with `f s - f t ≤ ε (s - t)` (`∃ᶠ`). The usual form `D^+ f(t) ≤ 0` (`∀ᶠ`) implies it
(`antitoneOn_of_dini`).
-/

namespace L36

open Set Filter Topology

/-- Core: `f b ≤ f a`. -/
theorem le_of_frequently_dini {f : ℝ → ℝ} {a b : ℝ} (hab : a ≤ b) (hf : ContinuousOn f (Icc a b))
    {E : Set ℝ} (hE : E.Countable)
    (hD : ∀ t ∈ Ico a b, t ∉ E → ∀ ε > 0, ∃ᶠ s in 𝓝[>] t, f s - f t ≤ ε * (s - t)) :
    f b ≤ f a := by
  by_contra hlt
  push Not at hlt
  have hab' : a < b := by
    rcases eq_or_lt_of_le hab with h | h
    · subst h; exact absurd hlt (lt_irrefl _)
    · exact h
  set δ := f b - f a with hδ
  have hδpos : 0 < δ := by linarith
  set ε := δ / (2 * (b - a)) with hε
  have hεpos : 0 < ε := by positivity
  set F : ℝ → ℝ := fun t => f t - f a - ε * (t - a) with hF
  have hFc : ContinuousOn F (Icc a b) := by
    apply ContinuousOn.sub (ContinuousOn.sub hf continuousOn_const)
    exact (continuous_const.mul (continuous_id.sub continuous_const)).continuousOn
  have hFa : F a = 0 := by simp [hF]
  have hFb : F b = δ / 2 := by
    simp only [hF]
    have : ε * (b - a) = δ / 2 := by
      rw [hε]; field_simp
    rw [this]; linarith
  -- choose a level `y ∈ (0, δ/2)` that is not a value of `F` on `E`
  have hcnt : (F '' E).Countable := hE.image F
  have hy : ∃ y ∈ Ioo (0 : ℝ) (δ / 2), y ∉ F '' E := by
    by_contra hcon
    push Not at hcon
    have hsub : Ioo (0 : ℝ) (δ / 2) ⊆ F '' E := hcon
    have : (Ioo (0 : ℝ) (δ / 2)).Countable := hcnt.mono hsub
    exact absurd this (by rw [Cardinal.Real.Ioo_countable_iff]; push Not; linarith)
  obtain ⟨y, ⟨hy0, hy1⟩, hyE⟩ := hy
  -- t* = sup { t ∈ [a,b] : F t ≤ y }
  set S := {t ∈ Icc a b | F t ≤ y} with hS
  have hSclosed : IsClosed S := by
    have := hFc.preimage_isClosed_of_isClosed isClosed_Icc (isClosed_Iic (a := y))
    convert this using 1
    ext t; simp [hS]
  have hSne : S.Nonempty := ⟨a, ⟨le_refl a, hab⟩, by rw [hFa]; exact hy0.le⟩
  have hSbdd : BddAbove S := ⟨b, fun t ht => ht.1.2⟩
  set ts := sSup S with hts
  have htsS : ts ∈ S := hSclosed.csSup_mem hSne hSbdd
  have hts_ab : ts ∈ Icc a b := htsS.1
  have hFts : F ts ≤ y := htsS.2
  have hts_lt_b : ts < b := by
    rcases eq_or_lt_of_le hts_ab.2 with h | h
    · exfalso; rw [h, hFb] at hFts; linarith
    · exact h
  -- F > y on (ts, b]
  have habove : ∀ s ∈ Ioc ts b, y < F s := by
    intro s hs
    by_contra hle; push Not at hle
    have : s ∈ S := ⟨⟨le_trans hts_ab.1 hs.1.le, hs.2⟩, hle⟩
    have := le_csSup hSbdd this
    linarith [hs.1]
  -- F ts = y, by the intermediate value theorem on [ts, b]
  have hFts_eq : F ts = y := by
    rcases eq_or_lt_of_le hFts with h | h
    · exact h
    · exfalso
      have hsub : Icc ts b ⊆ Icc a b := Icc_subset_Icc hts_ab.1 le_rfl
      have hivt := intermediate_value_Icc hts_lt_b.le (hFc.mono hsub)
      have hy' : y ∈ Icc (F ts) (F b) := ⟨h.le, by rw [hFb]; exact hy1.le⟩
      obtain ⟨s, hs, hFs⟩ := hivt hy'
      rcases eq_or_lt_of_le hs.1 with h1 | h1
      · rw [← h1] at hFs; linarith
      · have := habove s ⟨h1, hs.2⟩; linarith
  have htsE : ts ∉ E := by
    intro h; exact hyE ⟨ts, h, hFts_eq⟩
  have hfreq := hD ts ⟨hts_ab.1, hts_lt_b⟩ htsE (ε / 2) (by positivity)
  -- but on (ts, b], f s - f ts > ε (s - ts)
  have hev : ∀ᶠ s in 𝓝[>] ts, s ∈ Ioc ts b := by
    have : Ioc ts b ∈ 𝓝[>] ts := Ioc_mem_nhdsGT hts_lt_b
    exact this
  obtain ⟨s, hs1, hs2⟩ := (hfreq.and_eventually hev).exists
  have hgt := habove s hs2
  have hspos : 0 < s - ts := by linarith [hs2.1]
  have : f s - f ts > ε * (s - ts) := by
    simp only [hF] at hgt hFts_eq
    nlinarith
  nlinarith

/-- **A1 (L9 NOTES 4.3, one-dimensional fact).** If `f` is continuous on `[a, b]` and, at every `t ∈ [a, b)`
outside a countable set, `f s - f t ≤ ε (s - t)` holds for `s > t` arbitrarily close to `t` (every `ε > 0`),
then `f` is nonincreasing on `[a, b]`. -/
theorem antitoneOn_of_frequently_dini {f : ℝ → ℝ} {a b : ℝ} (hf : ContinuousOn f (Icc a b))
    {E : Set ℝ} (hE : E.Countable)
    (hD : ∀ t ∈ Ico a b, t ∉ E → ∀ ε > 0, ∃ᶠ s in 𝓝[>] t, f s - f t ≤ ε * (s - t)) :
    AntitoneOn f (Icc a b) := by
  intro x hx y hy hxy
  refine le_of_frequently_dini hxy (hf.mono (Icc_subset_Icc hx.1 hy.2)) hE ?_
  intro t ht htE ε hε
  exact hD t ⟨le_trans hx.1 ht.1, lt_of_lt_of_le ht.2 hy.2⟩ htE ε hε

/-- The same with the usual Dini form `D^+ f(t) ≤ 0` (an `∀ᶠ` hypothesis). -/
theorem antitoneOn_of_dini {f : ℝ → ℝ} {a b : ℝ} (hf : ContinuousOn f (Icc a b))
    {E : Set ℝ} (hE : E.Countable)
    (hD : ∀ t ∈ Ico a b, t ∉ E → ∀ ε > 0, ∀ᶠ s in 𝓝[>] t, f s - f t ≤ ε * (s - t)) :
    AntitoneOn f (Icc a b) :=
  antitoneOn_of_frequently_dini hf hE fun t ht htE ε hε => (hD t ht htE ε hε).frequently

/-- **Lipschitz form** used by Lemma R: if `g` is continuous on `[a, b]` and at every `t ∈ [a, b)` off a
countable set `g s - g t ≤ (C + ε) (s - t)` for `s > t` near `t`, then `g y - g x ≤ C (y - x)` for `x ≤ y`. -/
theorem sub_le_of_dini {g : ℝ → ℝ} {a b C : ℝ} (hg : ContinuousOn g (Icc a b))
    {E : Set ℝ} (hE : E.Countable)
    (hD : ∀ t ∈ Ico a b, t ∉ E → ∀ ε > 0, ∀ᶠ s in 𝓝[>] t, g s - g t ≤ (C + ε) * (s - t))
    {x y : ℝ} (hx : x ∈ Icc a b) (hy : y ∈ Icc a b) (hxy : x ≤ y) :
    g y - g x ≤ C * (y - x) := by
  have hcont : ContinuousOn (fun t => g t - C * t) (Icc a b) :=
    hg.sub ((continuous_const.mul continuous_id).continuousOn)
  have hanti := antitoneOn_of_dini hcont hE (by
    intro t ht htE ε hε
    filter_upwards [hD t ht htE ε hε] with s hs
    nlinarith)
  have := hanti hx hy hxy
  simp only at this
  linarith

end L36
