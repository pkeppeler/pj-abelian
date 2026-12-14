import L35Convergence.Barriers

/-!
# Half-relaxed limits (NOTES 2.2)

On `K = cl Ω_ρ`, with the filter `F_z = (n → ∞) × (z' → z within K)` on `ℕ × P2`:
`uUp ρ z = limsup_{F_z} u_n(z')` (`u^*`) and `uLo ρ z = liminf_{F_z} u_n(z')` (`u_*`).

* bounds `-1/2 ≤ u_* ≤ u^* ≤ 0`; `uUp` is usc on `K`, `uLo` is lsc on `K`;
* `barrier ρ ≤ u_*` on `K`; both vanish on `K \ Ω` (`uUp_boundary`, `uLo_boundary`);
* sequence tools: `tendsto_Fz`, `exists_seq_uLo`, `exists_seq_uUp`.
-/

namespace L35

open SandpileL8.Grid Filter Topology

/-- The filter `(n → ∞, z' → z in cl Ω_ρ)`. -/
def Fz (ρ : ℝ) (z : P2) : Filter (ℕ × P2) := atTop ×ˢ 𝓝[closure (rect ρ)] z

/-- `u^*(z) = limsup_{n → ∞, z' → z} u_n(z')`. -/
noncomputable def uUp (ρ : ℝ) (z : P2) : ℝ := limsup (fun p : ℕ × P2 => un ρ p.1 p.2) (Fz ρ z)

/-- `u_*(z) = liminf_{n → ∞, z' → z} u_n(z')`. -/
noncomputable def uLo (ρ : ℝ) (z : P2) : ℝ := liminf (fun p : ℕ × P2 => un ρ p.1 p.2) (Fz ρ z)

variable {ρ : ℝ}

lemma Fz_neBot {z : P2} (hz : z ∈ closure (rect ρ)) : (Fz ρ z).NeBot := by
  haveI : (𝓝[closure (rect ρ)] z).NeBot := mem_closure_iff_nhdsWithin_neBot.1
    (subset_closure hz)
  unfold Fz; infer_instance

lemma bdd_le (F : Filter (ℕ × P2)) : IsBoundedUnder (· ≤ ·) F (fun p => un ρ p.1 p.2) :=
  isBoundedUnder_of ⟨0, fun p => (un_bounds ρ p.1 p.2).2⟩

lemma bdd_ge (F : Filter (ℕ × P2)) : IsBoundedUnder (· ≥ ·) F (fun p => un ρ p.1 p.2) :=
  isBoundedUnder_of ⟨-(1/2), fun p => (un_bounds ρ p.1 p.2).1⟩

lemma cobdd_le {z : P2} (hz : z ∈ closure (rect ρ)) :
    IsCoboundedUnder (· ≤ ·) (Fz ρ z) (fun p => un ρ p.1 p.2) := by
  haveI := Fz_neBot hz; exact (bdd_ge _).isCoboundedUnder_le

lemma cobdd_ge {z : P2} (hz : z ∈ closure (rect ρ)) :
    IsCoboundedUnder (· ≥ ·) (Fz ρ z) (fun p => un ρ p.1 p.2) := by
  haveI := Fz_neBot hz; exact (bdd_le _).isCoboundedUnder_ge

lemma uLo_le_uUp {z : P2} (hz : z ∈ closure (rect ρ)) : uLo ρ z ≤ uUp ρ z := by
  haveI := Fz_neBot hz
  exact liminf_le_limsup (bdd_le _) (bdd_ge _)

lemma uUp_le_zero {z : P2} (hz : z ∈ closure (rect ρ)) : uUp ρ z ≤ 0 :=
  limsup_le_of_le (cobdd_le hz) (Eventually.of_forall fun p => (un_bounds ρ p.1 p.2).2)

lemma uLo_ge {z : P2} (hz : z ∈ closure (rect ρ)) : -(1 / 2 : ℝ) ≤ uLo ρ z :=
  le_liminf_of_le (cobdd_ge hz) (Eventually.of_forall fun p => (un_bounds ρ p.1 p.2).1)

lemma eventually_lt_of_uUp_lt {z : P2} {c : ℝ} (h : uUp ρ z < c) :
    ∀ᶠ p in Fz ρ z, un ρ p.1 p.2 < c :=
  eventually_lt_of_limsup_lt h (bdd_le _)

lemma eventually_gt_of_lt_uLo {z : P2} {c : ℝ} (h : c < uLo ρ z) :
    ∀ᶠ p in Fz ρ z, c < un ρ p.1 p.2 :=
  eventually_lt_of_lt_liminf h (bdd_ge _)

lemma frequently_gt_of_lt_uUp {z : P2} (hz : z ∈ closure (rect ρ)) {c : ℝ} (h : c < uUp ρ z) :
    ∃ᶠ p in Fz ρ z, c < un ρ p.1 p.2 :=
  frequently_lt_of_lt_limsup (cobdd_le hz) h

lemma frequently_lt_of_uLo_lt {z : P2} (hz : z ∈ closure (rect ρ)) {c : ℝ} (h : uLo ρ z < c) :
    ∃ᶠ p in Fz ρ z, un ρ p.1 p.2 < c :=
  frequently_lt_of_liminf_lt (cobdd_ge hz) h

/-- Neighbourhoods in `Fz` are inherited by nearby base points. -/
lemma eventually_Fz_nearby {z : P2} {P : ℕ × P2 → Prop} (h : ∀ᶠ p in Fz ρ z, P p) :
    ∀ᶠ z' in 𝓝[closure (rect ρ)] z, ∀ᶠ p in Fz ρ z', P p := by
  unfold Fz at h
  rw [Filter.eventually_prod_iff] at h
  obtain ⟨pa, hpa, pb, hpb, hP⟩ := h
  rw [eventually_nhdsWithin_iff, eventually_nhds_iff] at hpb
  obtain ⟨V, hV, hVo, hzV⟩ := hpb
  rw [eventually_nhdsWithin_iff, eventually_nhds_iff]
  refine ⟨V, fun z' hz'V _ => ?_, hVo, hzV⟩
  unfold Fz
  rw [Filter.eventually_prod_iff]
  refine ⟨pa, hpa, fun y => y ∈ V ∧ y ∈ closure (rect ρ), ?_, fun {a} ha {b} hb => hP ha (hV b hb.1 hb.2)⟩
  rw [eventually_nhdsWithin_iff]
  filter_upwards [hVo.mem_nhds hz'V] with y hy hyK using ⟨hy, hyK⟩

theorem uUp_usc : UpperSemicontinuousOn (uUp ρ) (closure (rect ρ)) := by
  intro z _ c hc
  obtain ⟨c', hc1, hc2⟩ := exists_between hc
  have h := eventually_Fz_nearby (eventually_lt_of_uUp_lt hc1)
  filter_upwards [h, self_mem_nhdsWithin] with z' hz' hz'K
  exact lt_of_le_of_lt (limsup_le_of_le (cobdd_le hz'K) (hz'.mono fun p hp => hp.le)) hc2

theorem uLo_lsc : LowerSemicontinuousOn (uLo ρ) (closure (rect ρ)) := by
  intro z _ c hc
  obtain ⟨c', hc1, hc2⟩ := exists_between hc
  have h := eventually_Fz_nearby (eventually_gt_of_lt_uLo hc2)
  filter_upwards [h, self_mem_nhdsWithin] with z' hz' hz'K
  exact lt_of_lt_of_le hc1 (le_liminf_of_le (cobdd_ge hz'K) (hz'.mono fun p hp => hp.le))

/-- Sequences converging in `Fz`. -/
lemma tendsto_Fz {n : ℕ → ℕ} {z : ℕ → P2} {zh : P2} (hn : Tendsto n atTop atTop)
    (hz : Tendsto z atTop (𝓝 zh)) (hzK : ∀ k, z k ∈ closure (rect ρ)) :
    Tendsto (fun k => (n k, z k)) atTop (Fz ρ zh) :=
  hn.prodMk (tendsto_nhdsWithin_iff.2 ⟨hz, Eventually.of_forall hzK⟩)

lemma tendsto_rd {z : P2} (i : Fin 2) :
    Tendsto (fun p : ℕ × P2 => rd p.1 (p.2 i)) (Fz ρ z) (𝓝 (z i)) := by
  have h1 : Tendsto (fun p : ℕ × P2 => p.2 i) (Fz ρ z) (𝓝 (z i)) :=
    ((continuous_apply i).tendsto z).comp
      (tendsto_snd.mono_left (by unfold Fz; exact prod_mono le_rfl nhdsWithin_le_nhds))
  have h2 : Tendsto (fun p : ℕ × P2 => rd p.1 (p.2 i) - p.2 i) (Fz ρ z) (𝓝 0) := by
    have hfst : Tendsto (fun p : ℕ × P2 => p.1) (Fz ρ z) atTop := tendsto_fst
    have hb : Tendsto (fun p : ℕ × P2 => 1 / (2 * (p.1 : ℝ))) (Fz ρ z) (𝓝 0) := by
      have : Tendsto (fun p : ℕ × P2 => 2 * (p.1 : ℝ)) (Fz ρ z) atTop :=
        (tendsto_natCast_atTop_atTop.comp hfst).const_mul_atTop (by norm_num)
      exact tendsto_const_nhds.div_atTop this
    rw [tendsto_zero_iff_abs_tendsto_zero]
    refine squeeze_zero' (Eventually.of_forall fun p => abs_nonneg _) ?_ hb
    filter_upwards [hfst.eventually (eventually_ge_atTop 1)] with p hp
    exact abs_rd_sub p.1 hp _
  simpa using h1.add h2

lemma tendsto_ceil_div : Tendsto (fun n : ℕ => (⌈ρ * n⌉ : ℝ) / n) atTop (𝓝 ρ) := by
  have h : Tendsto (fun n : ℕ => (⌈ρ * n⌉ : ℝ) / n - ρ) atTop (𝓝 0) := by
    rw [tendsto_zero_iff_abs_tendsto_zero]
    refine squeeze_zero' (Eventually.of_forall fun n => abs_nonneg _) ?_
      (tendsto_one_div_atTop_nhds_zero_nat)
    filter_upwards [eventually_ge_atTop 1] with n hn
    have hn' : (0 : ℝ) < n := by exact_mod_cast hn
    have h1 := Int.le_ceil (ρ * n)
    have h2 := Int.ceil_lt_add_one (ρ * n)
    show |(⌈ρ * (n : ℝ)⌉ : ℝ) / n - ρ| ≤ 1 / n
    rw [abs_le]
    constructor
    · rw [le_sub_iff_add_le, le_div_iff₀ hn']
      have : (-(1 / (n : ℝ)) + ρ) * n = ρ * n - 1 := by field_simp; ring
      rw [this]; linarith
    · rw [sub_le_iff_le_add, div_le_iff₀ hn']
      have : (1 / (n : ℝ) + ρ) * n = ρ * n + 1 := by field_simp; ring
      rw [this]; linarith
  simpa using h.add_const ρ

lemma tendsto_lowB {z : P2} :
    Tendsto (fun p : ℕ × P2 => lowB ρ p.1 p.2) (Fz ρ z) (𝓝 (min 0 (barrier ρ z))) := by
  have h0 := tendsto_rd (ρ := ρ) (z := z) 0
  have h1 := tendsto_rd (ρ := ρ) (z := z) 1
  have hc : Tendsto (fun p : ℕ × P2 => ((⌈ρ * (p.1 : ℝ)⌉ : ℤ) : ℝ) / (p.1 : ℝ)) (Fz ρ z) (𝓝 ρ) :=
    tendsto_ceil_div.comp tendsto_fst
  unfold lowB barrier bx byρ
  exact tendsto_const_nhds.min (((tendsto_const_nhds.mul h0).mul (h0.sub tendsto_const_nhds)).max
    ((tendsto_const_nhds.mul h1).mul (h1.sub hc)))

theorem barrier_le_uLo (hρ : 0 < ρ) {z : P2} (hz : z ∈ closure (rect ρ)) :
    barrier ρ z ≤ uLo ρ z := by
  have hb := barrier_le_zero hρ hz
  have hm : min 0 (barrier ρ z) = barrier ρ z := min_eq_right hb
  by_contra hcon
  push Not at hcon
  obtain ⟨c, hc1, hc2⟩ := exists_between hcon
  rw [← hm] at hc2
  have hev := (tendsto_lowB (ρ := ρ) (z := z)).eventually (lt_mem_nhds hc2)
  have hfst : ∀ᶠ p in Fz ρ z, 1 ≤ p.1 := tendsto_fst.eventually (eventually_ge_atTop 1)
  have := le_liminf_of_le (cobdd_ge hz) ((hev.and hfst).mono fun p hp =>
    (hp.1.trans_le (un_ge_lowB ρ p.1 hp.2 p.2)).le)
  exact absurd (lt_of_le_of_lt this hc1) (lt_irrefl _)

theorem uLo_boundary (hρ : 0 < ρ) {z : P2} (hz : z ∈ closure (rect ρ)) (hzΩ : z ∉ rect ρ) :
    uLo ρ z = 0 := by
  have h1 := barrier_le_uLo hρ hz
  rw [barrier_eq_zero_of_boundary hρ ⟨hz, hzΩ⟩] at h1
  exact le_antisymm ((uLo_le_uUp hz).trans (uUp_le_zero hz)) h1

theorem uUp_boundary (hρ : 0 < ρ) {z : P2} (hz : z ∈ closure (rect ρ)) (hzΩ : z ∉ rect ρ) :
    uUp ρ z = 0 :=
  le_antisymm (uUp_le_zero hz) ((uLo_boundary hρ hz hzΩ).symm.le.trans (uLo_le_uUp hz))

end L35
