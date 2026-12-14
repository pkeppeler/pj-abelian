import TauCeti.Analysis.Complex.Conformal.PrimeEnd.Crosscut.Decomposition

/-!
# C1 (Lemma T (i), lines/L10/NOTES.md sec. 7.4): a countable concatenation of arcs is an arc

Let `γ n` be arcs (injective paths) from `p n` to `p (n+1)` in a metric space, with
* consecutive arcs meeting exactly in their common endpoint `p (n+1)`,
* non-consecutive arcs disjoint,
* diameters tending to `0`,
* `p n → q` with `q` on none of the arcs.

Then there is an injective path from `p 0` to `q` whose range is `{q} ∪ ⋃ n, range (γ n)`, and
this set is the closure of `⋃ n, range (γ n)`.

The parametrisation: `concatR γ s` runs through `γ n` on `s ∈ [n, n+1]`; the path is
`t ↦ concatR γ (t / (1 - t))` for `t < 1`, and `q` at `t = 1`. (NOTES uses the dyadic intervals
`[1 - 2^{1-j}, 1 - 2^{-j}]`; any homeomorphism `[0,1) → [0,∞)` does the same job.)
-/

open Set Function Filter Topology Metric

namespace L33

variable {X : Type*} [MetricSpace X] {p : ℕ → X} (γ : ∀ n, Path (p n) (p (n + 1)))

/-- The `n`-th arc, read on `[n, n+1]` (clamped outside). -/
noncomputable def seg (n : ℕ) (s : ℝ) : X := (γ n).extend (s - n)

/-- The concatenation on `ℝ`: on `[n, n+1]` it is the `n`-th arc. -/
noncomputable def concatR (s : ℝ) : X := seg γ ⌊s⌋₊ s

theorem continuous_seg (n : ℕ) : Continuous (seg γ n) :=
  (γ n).continuous_extend.comp (continuous_id.sub continuous_const)

theorem seg_self (n : ℕ) : seg γ n n = p n := by
  simp [seg]

theorem seg_succ (n : ℕ) : seg γ n (n + 1) = p (n + 1) := by
  simp [seg]

theorem concatR_eq_seg {n : ℕ} {s : ℝ} (h₁ : (n : ℝ) ≤ s) (h₂ : s ≤ n + 1) :
    concatR γ s = seg γ n s := by
  rcases h₂.lt_or_eq with h₂ | rfl
  · have : ⌊s⌋₊ = n := (Nat.floor_eq_iff ((Nat.cast_nonneg n).trans h₁)).mpr ⟨h₁, h₂⟩
    simp [concatR, this]
  · have : ⌊(n : ℝ) + 1⌋₊ = n + 1 := by exact_mod_cast Nat.floor_natCast (n + 1)
    rw [concatR, this, seg_succ]
    have := seg_self γ (n + 1)
    push_cast at this
    exact this

theorem concatR_eq_seg_zero {s : ℝ} (h : s ≤ 1) : concatR γ s = seg γ 0 s := by
  rcases le_or_gt 0 s with h0 | h0
  · exact concatR_eq_seg γ (by simpa using h0) (by simpa using h)
  · simp [concatR, Nat.floor_of_nonpos h0.le]

theorem continuous_concatR : Continuous (concatR γ) := by
  refine continuous_iff_continuousAt.mpr fun s => ?_
  rcases lt_or_ge s 1 with hs | hs
  · refine (continuous_seg γ 0).continuousAt.congr ?_
    filter_upwards [Iio_mem_nhds hs] with u hu
    exact (concatR_eq_seg_zero γ (le_of_lt hu)).symm
  set n := ⌊s⌋₊ with hn
  have hns : (n : ℝ) ≤ s := Nat.floor_le (zero_le_one.trans hs)
  have hsn : s < n + 1 := Nat.lt_floor_add_one s
  rcases hns.lt_or_eq with hlt | heq
  · refine (continuous_seg γ n).continuousAt.congr ?_
    filter_upwards [Ioo_mem_nhds hlt hsn] with u hu
    exact (concatR_eq_seg γ hu.1.le hu.2.le).symm
  · have hn1 : 1 ≤ n := by
      have : (1 : ℝ) ≤ n := heq ▸ hs
      exact_mod_cast this
    obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
    refine continuousAt_iff_continuous_left_right.mpr ⟨?_, ?_⟩
    · refine ((continuous_seg γ m).continuousWithinAt).congr_of_eventuallyEq ?_ ?_
      · filter_upwards [Ioc_mem_nhdsLE (show s - 1 < s by linarith)] with u hu
        refine concatR_eq_seg γ ?_ ?_
        · push_cast at heq; linarith [hu.1]
        · push_cast at heq; linarith [hu.2]
      · refine concatR_eq_seg γ ?_ ?_
        · push_cast at heq; linarith
        · push_cast at heq; linarith
    · refine ((continuous_seg γ (m + 1)).continuousWithinAt).congr_of_eventuallyEq ?_ ?_
      · filter_upwards [Ico_mem_nhdsGE (show s < s + 1 by linarith)] with u hu
        exact concatR_eq_seg γ (heq ▸ hu.1) (by rw [← heq]; linarith [hu.2])
      · exact concatR_eq_seg γ heq.le (by rw [← heq]; linarith)

/-- For `s ≥ 0`, `concatR γ s` is the value of the `⌊s⌋₊`-th arc at the parameter `s - ⌊s⌋₊`,
which lies in `[0, 1)`. -/
theorem concatR_eq_apply {s : ℝ} (hs : 0 ≤ s) :
    concatR γ s = γ ⌊s⌋₊ ⟨s - ⌊s⌋₊, sub_nonneg.mpr (Nat.floor_le hs),
      (sub_lt_iff_lt_add'.mpr (Nat.lt_floor_add_one s)).le⟩ := by
  rw [concatR, seg, Path.extend_extends]

theorem concatR_mem_range {s : ℝ} (hs : 0 ≤ s) : concatR γ s ∈ range (γ ⌊s⌋₊) := by
  rw [concatR_eq_apply γ hs]; exact mem_range_self _

variable {γ}

/-- Injectivity of the concatenation on `[0, ∞)`. -/
theorem injOn_concatR (hinj : ∀ n, Injective (γ n))
    (hcons : ∀ n, range (γ n) ∩ range (γ (n + 1)) = {p (n + 1)})
    (hfar : ∀ m n, m + 2 ≤ n → Disjoint (range (γ m)) (range (γ n))) :
    InjOn (concatR γ) (Ici 0) := by
  -- the key case: `⌊s⌋₊ ≤ ⌊s'⌋₊`
  have key : ∀ s s' : ℝ, 0 ≤ s → 0 ≤ s' → ⌊s⌋₊ ≤ ⌊s'⌋₊ → concatR γ s = concatR γ s' → s = s' := by
    intro s s' hs hs' hle heq
    set n := ⌊s⌋₊ with hn
    set n' := ⌊s'⌋₊ with hn'
    have hv := concatR_eq_apply γ hs
    have hv' := concatR_eq_apply γ hs'
    rcases hle.lt_or_eq with hlt | hEq
    · exfalso
      rcases Nat.lt_or_ge (n + 1) n' with hfar' | hnext
      · exact (hfar n n' (by omega)).ne_of_mem (concatR_mem_range γ hs)
          (concatR_mem_range γ hs') heq
      · have hn'eq : n' = n + 1 := by omega
        have hmem : concatR γ s ∈ range (γ n) ∩ range (γ (n + 1)) :=
          ⟨concatR_mem_range γ hs, hn'eq ▸ heq ▸ concatR_mem_range γ hs'⟩
        rw [hcons n, mem_singleton_iff, hv] at hmem
        have h1 := hinj n (hmem.trans (γ n).target.symm)
        have h2 : s - n = 1 := congrArg Subtype.val h1
        have : s < n + 1 := Nat.lt_floor_add_one s
        linarith
    · rw [hv, hv'] at heq
      have h3 : (⌊s⌋₊ : ℕ) = ⌊s'⌋₊ := hEq
      have hs3 : γ n = γ n' ∧ True := ⟨by rw [hEq], trivial⟩
      clear hs3
      -- transport along `n = n'`
      revert heq
      generalize hm : ⌊s'⌋₊ = m at *
      subst h3
      intro heq
      have := congrArg Subtype.val (hinj _ heq)
      simp only at this
      linarith
  intro s hs s' hs' heq
  rcases le_total ⌊s⌋₊ ⌊s'⌋₊ with h | h
  · exact key s s' hs hs' h heq
  · exact (key s' s hs' hs h heq.symm).symm

/-- The concatenation on `[0, ∞)` covers every arc. -/
theorem range_subset_image_concatR (n : ℕ) : range (γ n) ⊆ concatR γ '' Ici 0 := by
  rintro _ ⟨u, rfl⟩
  refine ⟨n + u, by positivity, ?_⟩
  rw [concatR_eq_seg γ (by linarith [u.2.1]) (by linarith [u.2.2]), seg]
  simp [Path.extend_extends]

theorem image_concatR_subset : concatR γ '' Ici 0 ⊆ ⋃ n, range (γ n) := by
  rintro _ ⟨s, hs, rfl⟩
  exact mem_iUnion.mpr ⟨_, concatR_mem_range γ hs⟩

/-- The reparametrisation `[0, 1) → [0, ∞)`. -/
noncomputable def stretch (t : ℝ) : ℝ := t / (1 - t)

theorem stretch_nonneg {t : ℝ} (h0 : 0 ≤ t) (h1 : t < 1) : 0 ≤ stretch t :=
  div_nonneg h0 (by linarith)

theorem stretch_injOn : InjOn stretch (Ico 0 1) := by
  intro t ht t' ht' h
  have h1 : 1 - t ≠ 0 := by linarith [ht.2]
  have h2 : 1 - t' ≠ 0 := by linarith [ht'.2]
  unfold stretch at h
  rw [div_eq_div_iff h1 h2] at h
  linarith

theorem stretch_surj {s : ℝ} (hs : 0 ≤ s) : stretch (s / (1 + s)) = s := by
  have h : (1 + s) ≠ 0 := by linarith
  unfold stretch
  rw [one_sub_div h]
  field_simp
  ring

theorem lt_stretch {N t : ℝ} (hN : 0 ≤ N) (ht : N / (N + 1) < t) (ht1 : t < 1) : N < stretch t := by
  have h1 : 0 < 1 - t := by linarith
  unfold stretch
  rw [lt_div_iff₀ h1]
  rw [div_lt_iff₀ (by linarith)] at ht
  linarith

/-- The concatenated function on `[0, 1]`. -/
noncomputable def concatFun (q : X) (t : unitInterval) : X :=
  if (t : ℝ) < 1 then concatR γ (stretch t) else q

variable {q : X}

theorem concatFun_lt {t : unitInterval} (ht : (t : ℝ) < 1) :
    concatFun (γ := γ) q t = concatR γ (stretch t) := if_pos ht

theorem continuous_concatFun (hdiam : Tendsto (fun n => diam (range (γ n))) atTop (𝓝 0))
    (hp : Tendsto p atTop (𝓝 q)) : Continuous (concatFun (γ := γ) q) := by
  refine continuous_iff_continuousAt.mpr fun t => ?_
  rcases lt_or_eq_of_le (unitInterval.le_one' t) with ht | ht
  · -- away from `1`: a composition of continuous maps
    have hopen : IsOpen {u : unitInterval | (u : ℝ) < 1} :=
      isOpen_lt continuous_subtype_val continuous_const
    have hc : ContinuousAt (fun u : unitInterval => concatR γ (stretch u)) t := by
      refine (continuous_concatR γ).continuousAt.comp ?_
      refine ContinuousAt.div continuous_subtype_val.continuousAt
        (continuous_const.sub continuous_subtype_val).continuousAt ?_
      have : (t : ℝ) < 1 := ht
      linarith
    refine hc.congr ?_
    filter_upwards [hopen.mem_nhds ht] with u hu
    exact (concatFun_lt hu).symm
  · -- at `1`: the tail estimate
    have ht1 : t = 1 := Subtype.ext ht
    subst ht1
    have hval : concatFun (γ := γ) q 1 = q := if_neg (by simp)
    rw [ContinuousAt, hval, Metric.tendsto_nhds]
    intro ε hε
    have hd := (Metric.tendsto_nhds.mp hdiam) (ε / 2) (by linarith)
    have hpq := (Metric.tendsto_nhds.mp hp) (ε / 2) (by linarith)
    obtain ⟨N, hN⟩ := (hd.and hpq).exists_forall_of_atTop
    have hmem : {u : unitInterval | (N : ℝ) / (N + 1) < u} ∈ 𝓝 (1 : unitInterval) := by
      refine (isOpen_lt continuous_const continuous_subtype_val).mem_nhds ?_
      show (N : ℝ) / (N + 1) < 1
      rw [div_lt_one (by positivity)]; linarith
    filter_upwards [hmem] with u hu
    rcases lt_or_eq_of_le (unitInterval.le_one' u) with hu1 | hu1
    · rw [concatFun_lt hu1]
      have hs0 : 0 ≤ stretch u := stretch_nonneg (unitInterval.nonneg' u) hu1
      have hNs : (N : ℝ) < stretch u := lt_stretch (Nat.cast_nonneg N) hu hu1
      set k := ⌊stretch u⌋₊ with hk
      have hNk : N ≤ k := Nat.le_floor hNs.le
      obtain ⟨hdk, hpk⟩ := hN k hNk
      have hbdd : Bornology.IsBounded (range (γ k)) := (isCompact_range (γ k).continuous).isBounded
      have h1 : dist (concatR γ (stretch u)) (p k) ≤ diam (range (γ k)) :=
        dist_le_diam_of_mem hbdd (concatR_mem_range γ hs0) (γ k).source_mem_range
      have h2 : diam (range (γ k)) < ε / 2 := by
        have := hdk; rw [Real.dist_eq, sub_zero] at this
        exact lt_of_abs_lt this
      calc dist (concatR γ (stretch u)) q
          ≤ dist (concatR γ (stretch u)) (p k) + dist (p k) q := dist_triangle _ _ _
        _ < ε / 2 + ε / 2 := by linarith
        _ = ε := by ring
    · have : u = 1 := Subtype.ext hu1
      subst this; rw [hval, dist_self]; exact hε

/-- **C1 (Lemma T (i)).** A countable concatenation of arcs, consecutive ones meeting exactly in
their common endpoint, non-consecutive ones disjoint, diameters tending to `0`, with endpoints
converging to a point `q` on none of them, is a simple arc from `p 0` to `q`; its range is
`{q} ∪ ⋃ n, range (γ n)`, which is the closure of `⋃ n, range (γ n)`. -/
theorem concat_arc (hinj : ∀ n, Injective (γ n))
    (hcons : ∀ n, range (γ n) ∩ range (γ (n + 1)) = {p (n + 1)})
    (hfar : ∀ m n, m + 2 ≤ n → Disjoint (range (γ m)) (range (γ n)))
    (hdiam : Tendsto (fun n => diam (range (γ n))) atTop (𝓝 0))
    (hp : Tendsto p atTop (𝓝 q)) (hq : ∀ n, q ∉ range (γ n)) :
    ∃ Γ : Path (p 0) q, Injective Γ ∧ range Γ = insert q (⋃ n, range (γ n)) ∧
      closure (⋃ n, range (γ n)) = insert q (⋃ n, range (γ n)) := by
  have hcont := continuous_concatFun (γ := γ) hdiam hp
  have h0 : concatFun (γ := γ) q 0 = p 0 := by
    rw [concatFun_lt (by simp)]
    simp [stretch, concatR_eq_seg_zero γ (show (0 : ℝ) ≤ 1 by norm_num), seg]
  have h1 : concatFun (γ := γ) q 1 = q := if_neg (by simp)
  let Γ : Path (p 0) q := ⟨⟨concatFun (γ := γ) q, hcont⟩, h0, h1⟩
  have hΓ : ∀ t, Γ t = concatFun (γ := γ) q t := fun _ => rfl
  have hinjΓ : Injective Γ := by
    intro t t' h
    rw [hΓ, hΓ] at h
    rcases lt_or_eq_of_le (unitInterval.le_one' t) with ht | ht <;>
      rcases lt_or_eq_of_le (unitInterval.le_one' t') with ht' | ht'
    · rw [concatFun_lt ht, concatFun_lt ht'] at h
      have hs := injOn_concatR hinj hcons hfar
        (mem_Ici.mpr (stretch_nonneg (unitInterval.nonneg' t) ht))
        (mem_Ici.mpr (stretch_nonneg (unitInterval.nonneg' t') ht')) h
      exact Subtype.ext (stretch_injOn ⟨unitInterval.nonneg' t, ht⟩
        ⟨unitInterval.nonneg' t', ht'⟩ hs)
    · exfalso
      rw [concatFun_lt ht, show t' = 1 from Subtype.ext ht', h1] at h
      exact hq _ (h ▸ concatR_mem_range γ (stretch_nonneg (unitInterval.nonneg' t) ht))
    · exfalso
      rw [concatFun_lt ht', show t = 1 from Subtype.ext ht, h1] at h
      exact hq _ (h ▸ concatR_mem_range γ (stretch_nonneg (unitInterval.nonneg' t') ht'))
    · exact Subtype.ext (ht.trans ht'.symm)
  have hrange : range Γ = insert q (⋃ n, range (γ n)) := by
    apply Subset.antisymm
    · rintro _ ⟨t, rfl⟩
      rw [hΓ]
      rcases lt_or_eq_of_le (unitInterval.le_one' t) with ht | ht
      · rw [concatFun_lt ht]
        exact Or.inr (image_concatR_subset
          ⟨_, mem_Ici.mpr (stretch_nonneg (unitInterval.nonneg' t) ht), rfl⟩)
      · rw [show t = 1 from Subtype.ext ht, h1]; exact Or.inl rfl
    · rintro x (rfl | hx)
      · exact ⟨1, h1⟩
      · obtain ⟨n, hn⟩ := mem_iUnion.mp hx
        obtain ⟨s, hs, rfl⟩ := range_subset_image_concatR n hn
        have hs0 : (0 : ℝ) ≤ s := hs
        have ht0 : 0 ≤ s / (1 + s) := div_nonneg hs0 (by linarith)
        have ht1 : s / (1 + s) < 1 := by rw [div_lt_one (by linarith)]; linarith
        refine ⟨⟨s / (1 + s), ht0, ht1.le⟩, ?_⟩
        rw [hΓ, concatFun_lt ht1]
        simp only
        rw [stretch_surj hs0]
  refine ⟨Γ, hinjΓ, hrange, ?_⟩
  apply Subset.antisymm
  · rw [← hrange]
    exact closure_minimal (hrange ▸ subset_insert _ _) (isCompact_range Γ.continuous).isClosed
  · refine insert_subset ?_ subset_closure
    exact mem_closure_of_tendsto hp (Eventually.of_forall fun n =>
      mem_iUnion.mpr ⟨n, (γ n).source_mem_range⟩)

end L33
