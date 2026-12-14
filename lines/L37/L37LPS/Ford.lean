import L37LPS.Packing

/-!
# Ford circles of the band packing

The Ford circles tangent to a band line `x = L` from the side `s = ±1`, in our coordinates:
`fordC L s p q = circ (L + s/q², 2p/q) (1/q²)` for coprime `p, q`, `q ≥ 1`. They are tangent to `x = L` at
`(L, 2p/q)`. For `q = 1` they are the unit circles at `(L + s, 2p)`.

Main result: `fordC_mem`: for `k : ℤ`, `fordC (2k) 1 p q ∈ B_k` and `fordC (2k + 2) (-1) p q ∈ B_k`; hence all of
them are in `bandPacking`. These are the Hessian circles of L10's Ford families (seam `P_c`, `Y_c` tangent to
`x = 0`; walls tangent to `x = ±2`).
-/

namespace L37

open Complex GCircle Set Metric

noncomputable section

/-! ## Geometry of tangency -/

theorem mem_sphere_iff_sq {c z : ℂ} {r : ℝ} (hr : 0 ≤ r) :
    z ∈ sphere c r ↔ (z.re - c.re) ^ 2 + (z.im - c.im) ^ 2 = r ^ 2 := by
  rw [mem_sphere, dist_eq_norm, ← sq_eq_sq₀ (norm_nonneg _) hr, ← Complex.normSq_eq_norm_sq,
    Complex.normSq_apply]
  simp only [sub_re, sub_im]
  constructor <;> intro h <;> nlinarith [h]

theorem line_one_pts (d : ℝ) : (line 1 d).pts = {z : ℂ | z.re = d} := by
  ext z; simp [pts]

/-- Two circles at distance `r₁ + r₂` meet exactly at `c₁ + r₁/(r₁+r₂) (c₂ − c₁)`. -/
theorem sphere_inter_sphere {c₁ c₂ : ℂ} {r₁ r₂ : ℝ} (h₁ : 0 < r₁) (h₂ : 0 < r₂)
    (hd : (c₂.re - c₁.re) ^ 2 + (c₂.im - c₁.im) ^ 2 = (r₁ + r₂) ^ 2) :
    sphere c₁ r₁ ∩ sphere c₂ r₂ = {c₁ + ((r₁ / (r₁ + r₂) : ℝ) : ℂ) * (c₂ - c₁)} := by
  have hs : 0 < r₁ + r₂ := by linarith
  set t : ℝ := r₁ / (r₁ + r₂) with ht
  have ht1 : 1 - t = r₂ / (r₁ + r₂) := by rw [ht]; field_simp; ring
  ext z
  simp only [mem_inter_iff, mem_singleton_iff, mem_sphere_iff_sq h₁.le, mem_sphere_iff_sq h₂.le]
  constructor
  · rintro ⟨hz1, hz2⟩
    -- |u − t v|² = 0 with u = z − c₁, v = c₂ − c₁
    have key : (z.re - c₁.re - t * (c₂.re - c₁.re)) ^ 2 + (z.im - c₁.im - t * (c₂.im - c₁.im)) ^ 2 = 0 := by
      have huv : (z.re - c₁.re) * (c₂.re - c₁.re) + (z.im - c₁.im) * (c₂.im - c₁.im) = r₁ * (r₁ + r₂) := by
        nlinarith [hz1, hz2, hd]
      have expand : (z.re - c₁.re - t * (c₂.re - c₁.re)) ^ 2 + (z.im - c₁.im - t * (c₂.im - c₁.im)) ^ 2 =
          ((z.re - c₁.re) ^ 2 + (z.im - c₁.im) ^ 2) - 2 * t * ((z.re - c₁.re) * (c₂.re - c₁.re) +
            (z.im - c₁.im) * (c₂.im - c₁.im)) + t ^ 2 * ((c₂.re - c₁.re) ^ 2 + (c₂.im - c₁.im) ^ 2) := by
        ring
      rw [expand, hz1, huv, hd, ht]
      field_simp
      ring
    have h1 : z.re - c₁.re - t * (c₂.re - c₁.re) = 0 := by nlinarith [sq_nonneg (z.re - c₁.re - t * (c₂.re - c₁.re)), sq_nonneg (z.im - c₁.im - t * (c₂.im - c₁.im))]
    have h2 : z.im - c₁.im - t * (c₂.im - c₁.im) = 0 := by nlinarith [sq_nonneg (z.re - c₁.re - t * (c₂.re - c₁.re)), sq_nonneg (z.im - c₁.im - t * (c₂.im - c₁.im))]
    apply Complex.ext <;> simp <;> linarith
  · rintro rfl
    simp only [add_re, add_im, mul_re, mul_im, ofReal_re, ofReal_im, sub_re, sub_im, zero_mul, sub_zero,
      add_zero]
    constructor
    · have : (t * (c₂.re - c₁.re)) ^ 2 + (t * (c₂.im - c₁.im)) ^ 2 = t ^ 2 * (r₁ + r₂) ^ 2 := by
        rw [← hd]; ring
      have e : c₁.re + t * (c₂.re - c₁.re) - c₁.re = t * (c₂.re - c₁.re) := by ring
      have e' : c₁.im + t * (c₂.im - c₁.im) - c₁.im = t * (c₂.im - c₁.im) := by ring
      rw [e, e', this, ht]; field_simp
    · have e : c₁.re + t * (c₂.re - c₁.re) - c₂.re = -((1 - t) * (c₂.re - c₁.re)) := by ring
      have e' : c₁.im + t * (c₂.im - c₁.im) - c₂.im = -((1 - t) * (c₂.im - c₁.im)) := by ring
      rw [e, e', neg_sq, neg_sq]
      have : ((1 - t) * (c₂.re - c₁.re)) ^ 2 + ((1 - t) * (c₂.im - c₁.im)) ^ 2 = (1 - t) ^ 2 * (r₁ + r₂) ^ 2 := by
        rw [← hd]; ring
      rw [this, ht1]; field_simp

/-- A circle at distance `r` from the vertical line `x = d` meets it exactly at `(d, c.im)`. -/
theorem sphere_inter_vline {c : ℂ} {r d : ℝ} (hr : 0 < r) (hd : |c.re - d| = r) :
    sphere c r ∩ {z : ℂ | z.re = d} = {(⟨d, c.im⟩ : ℂ)} := by
  ext z
  simp only [mem_inter_iff, mem_singleton_iff, mem_sphere_iff_sq hr.le, mem_ofPred_eq]
  constructor
  · rintro ⟨h1, h2⟩
    rw [h2] at h1
    have : (d - c.re) ^ 2 = r ^ 2 := by rw [← hd, sq_abs]; ring
    have : (z.im - c.im) ^ 2 = 0 := by linarith
    have : z.im = c.im := by nlinarith [sq_nonneg (z.im - c.im)]
    apply Complex.ext <;> simp [h2, this]
  · rintro rfl
    simp only [sub_self, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow, add_zero, and_true]
    rw [← hd, sq_abs]; ring

theorem sphere_two_pts {c : ℂ} {r : ℝ} (hr : 0 < r) :
    c + r ∈ sphere c r ∧ c - r ∈ sphere c r ∧ c + r ≠ c - r := by
  refine ⟨by simp [abs_of_pos hr], by simp [abs_of_pos hr], fun h => ?_⟩
  have := congrArg Complex.re h
  simp at this
  linarith

theorem vline_two_pts (d : ℝ) :
    (⟨d, 0⟩ : ℂ) ∈ {z : ℂ | z.re = d} ∧ (⟨d, 1⟩ : ℂ) ∈ {z : ℂ | z.re = d} ∧
      (⟨d, 0⟩ : ℂ) ≠ ⟨d, 1⟩ := by
  refine ⟨rfl, rfl, fun h => ?_⟩
  have := congrArg Complex.im h
  simp at this

/-- If `A ∩ B = {p}` and `A` has two distinct points, then `A ≠ B`. -/
theorem ne_of_inter_singleton {A B : Set ℂ} {p a b : ℂ} (h : A ∩ B = {p}) (ha : a ∈ A) (hb : b ∈ A)
    (hab : a ≠ b) : A ≠ B := by
  rintro rfl
  rw [inter_self] at h
  rw [h] at ha hb
  exact hab (ha.trans hb.symm)

theorem tangentAt_circ_circ {c₁ c₂ : ℂ} {r₁ r₂ : ℝ} (h₁ : 0 < r₁) (h₂ : 0 < r₂)
    (hd : (c₂.re - c₁.re) ^ 2 + (c₂.im - c₁.im) ^ 2 = (r₁ + r₂) ^ 2) :
    TangentAt (circ c₁ r₁) (circ c₂ r₂) (some (c₁ + ((r₁ / (r₁ + r₂) : ℝ) : ℂ) * (c₂ - c₁))) := by
  have hI := sphere_inter_sphere h₁ h₂ hd
  obtain ⟨a1, a2, a3⟩ := sphere_two_pts (c := c₁) h₁
  refine ⟨⟨h₁, h₂, ne_of_inter_singleton hI a1 a2 a3, Or.inr ⟨fun h => h.1, _, hI⟩⟩,
    Or.inr ⟨fun h => h.1, _, hI, rfl⟩⟩

theorem tangentAt_circ_line {c : ℂ} {r d : ℝ} (hr : 0 < r) (hd : |c.re - d| = r) :
    TangentAt (circ c r) (line 1 d) (some ⟨d, c.im⟩) := by
  have hI : (circ c r).pts ∩ (line 1 d).pts = {(⟨d, c.im⟩ : ℂ)} := by
    rw [line_one_pts]; exact sphere_inter_vline hr hd
  obtain ⟨a1, a2, a3⟩ := sphere_two_pts (c := c) hr
  refine ⟨⟨hr, by simp [Valid], ne_of_inter_singleton hI a1 a2 a3, Or.inr ⟨fun h => h.1, _, hI⟩⟩,
    Or.inr ⟨fun h => h.1, _, hI, rfl⟩⟩

theorem tangentAt_line_circ {c : ℂ} {r d : ℝ} (hr : 0 < r) (hd : |c.re - d| = r) :
    TangentAt (line 1 d) (circ c r) (some ⟨d, c.im⟩) := by
  have hI : (line 1 d).pts ∩ (circ c r).pts = {(⟨d, c.im⟩ : ℂ)} := by
    rw [inter_comm, line_one_pts]; exact sphere_inter_vline hr hd
  obtain ⟨a1, a2, a3⟩ := vline_two_pts d
  refine ⟨⟨by simp [Valid], hr, ?_, Or.inr ⟨fun h => h.2.elim, _, hI⟩⟩,
    Or.inr ⟨fun h => h.2.elim, _, hI, rfl⟩⟩
  rw [line_one_pts] at hI ⊢
  exact ne_of_inter_singleton hI a1 a2 a3

theorem tangentAt_line_line {d₁ d₂ : ℝ} (h : d₁ ≠ d₂) : TangentAt (line 1 d₁) (line 1 d₂) none := by
  have hdisj : Disjoint (line 1 d₁).pts (line 1 d₂).pts := by
    rw [line_one_pts, line_one_pts, Set.disjoint_left]
    intro z h1 h2; exact h (h1.symm.trans h2)
  have hne : (line 1 d₁).pts ≠ (line 1 d₂).pts := by
    rw [line_one_pts, line_one_pts]
    intro he
    have : (⟨d₁, 0⟩ : ℂ) ∈ {z : ℂ | z.re = d₂} := he ▸ rfl
    exact h this
  exact ⟨⟨by simp [Valid], by simp [Valid], hne, Or.inl ⟨trivial, trivial, hdisj⟩⟩,
    Or.inl ⟨trivial, trivial, rfl⟩⟩

theorem TangentAt.symm_circ {A B : GCircle} {o : Option ℂ} (h : TangentAt A B o) : TangentAt B A o := by
  obtain ⟨⟨hA, hB, hne, hor⟩, ho⟩ := h
  refine ⟨⟨hB, hA, hne.symm, ?_⟩, ?_⟩
  · rcases hor with ⟨a, b, c⟩ | ⟨a, p, hp⟩
    · exact Or.inl ⟨b, a, c.symm⟩
    · exact Or.inr ⟨fun h => a ⟨h.2, h.1⟩, p, by rw [inter_comm]; exact hp⟩
  · rcases ho with ⟨a, b, c⟩ | ⟨a, p, hp, hpo⟩
    · exact Or.inl ⟨b, a, c⟩
    · exact Or.inr ⟨fun h => a ⟨h.2, h.1⟩, p, by rw [inter_comm]; exact hp, hpo⟩

theorem tangentAt_circ_circ' {c₁ c₂ p : ℂ} {r₁ r₂ : ℝ} (h₁ : 0 < r₁) (h₂ : 0 < r₂)
    (hd : (c₂.re - c₁.re) ^ 2 + (c₂.im - c₁.im) ^ 2 = (r₁ + r₂) ^ 2)
    (hp : p = c₁ + ((r₁ / (r₁ + r₂) : ℝ) : ℂ) * (c₂ - c₁)) :
    TangentAt (circ c₁ r₁) (circ c₂ r₂) (some p) := hp ▸ tangentAt_circ_circ h₁ h₂ hd

/-! ## Ford circles -/

/-- Ford circle tangent to `x = L` from side `s`, at height `2p/q` (real parameters). -/
def fordR (L s p q : ℝ) : GCircle := circ ⟨L + s / q ^ 2, 2 * p / q⟩ (1 / q ^ 2)

/-- The tangency point of `fordR L s a b` and `fordR L s c d` (Farey neighbours). -/
def fordT (L s a b c d : ℝ) : ℂ := ⟨L + 2 * s / (b ^ 2 + d ^ 2), 2 * (a * b + c * d) / (b ^ 2 + d ^ 2)⟩

theorem abs_of_sq_eq_one {s : ℝ} (hs : s ^ 2 = 1) : |s| = 1 := by
  have h := sq_abs s
  rw [hs] at h
  nlinarith [abs_nonneg s, sq_nonneg (|s| - 1)]

theorem ford_line (L s p q : ℝ) (hs : s ^ 2 = 1) (hq : q ≠ 0) :
    TangentAt (line 1 L) (fordR L s p q) (some ⟨L, 2 * p / q⟩) := by
  apply tangentAt_line_circ (c := ⟨L + s / q ^ 2, 2 * p / q⟩) (r := 1 / q ^ 2) (d := L)
    (by positivity)
  show |L + s / q ^ 2 - L| = 1 / q ^ 2
  rw [add_sub_cancel_left, abs_div, abs_of_sq_eq_one hs, abs_of_nonneg (sq_nonneg q)]

theorem ford_tangent (L s a b c d : ℝ) (hs : s ^ 2 = 1) (hb : 0 < b) (hd : 0 < d)
    (hf : b * c - a * d = 1) :
    TangentAt (fordR L s a b) (fordR L s c d) (some (fordT L s a b c d)) := by
  apply tangentAt_circ_circ' (by positivity) (by positivity)
  · show (L + s / d ^ 2 - (L + s / b ^ 2)) ^ 2 + (2 * c / d - 2 * a / b) ^ 2 = (1 / b ^ 2 + 1 / d ^ 2) ^ 2
    have e1 : L + s / d ^ 2 - (L + s / b ^ 2) = s * (b ^ 2 - d ^ 2) / (b ^ 2 * d ^ 2) := by
      field_simp; ring
    have e2 : 2 * c / d - 2 * a / b = 2 * (b * c - a * d) / (b * d) := by field_simp
    rw [e1, e2, hf, div_pow, div_pow, mul_pow, hs]
    field_simp
    ring
  · apply Complex.ext
    · simp only [fordT, add_re, mul_re, ofReal_re, ofReal_im, sub_re, sub_im, zero_mul, sub_zero]
      field_simp
      ring
    · simp only [fordT, add_im, mul_im, ofReal_re, ofReal_im, sub_re, sub_im, zero_mul, add_zero]
      field_simp
      ring

theorem ne_of_re_ne {z w : ℂ} (h : z.re ≠ w.re) : z ≠ w := fun e => h (congrArg Complex.re e)
theorem ne_of_im_ne {z w : ℂ} (h : z.im ≠ w.im) : z ≠ w := fun e => h (congrArg Complex.im e)

theorem div_ne_div_of_ne {s X Y : ℝ} (hs : s ≠ 0) (hX : 0 < X) (hY : 0 < Y) (h : X ≠ Y) :
    2 * s / X ≠ 2 * s / Y := by
  intro e
  rw [div_eq_div_iff hX.ne' hY.ne'] at e
  exact h (by
    have : 2 * s * (Y - X) = 0 := by linarith
    rcases mul_eq_zero.mp this with h1 | h1
    · exact absurd h1 (by positivity)
    · linarith)

theorem ne_shift {L s X : ℝ} (hs : s ≠ 0) (hX : 0 < X) : L ≠ L + 2 * s / X := by
  intro e
  have : 2 * s / X = 0 := by linarith
  rcases div_eq_zero_iff.mp this with h | h
  · exact hs (by linarith)
  · exact hX.ne' h

/-- **Farey step**: the mediant Ford circle is a Soddy circle of (line, two Farey-neighbour Ford circles). -/
theorem ford_soddy (L s a b c d : ℝ) (hs : s ^ 2 = 1) (hb : 0 < b) (hd : 0 < d)
    (hf : b * c - a * d = 1) :
    PairwiseTangent (line 1 L) (fordR L s a b) (fordR L s c d) ∧
      IsSoddy (line 1 L) (fordR L s a b) (fordR L s c d) (fordR L s (a + c) (b + d)) := by
  have hs0 : s ≠ 0 := by rintro rfl; norm_num at hs
  have hbd : 0 < b + d := by linarith
  have t1 := ford_line L s a b hs hb.ne'
  have t2 := ford_tangent L s a b c d hs hb hd hf
  have t3 := TangentAt.symm_circ (ford_line L s c d hs hd.ne')
  have t4 := TangentAt.symm_circ (ford_line L s (a + c) (b + d) hs hbd.ne')
  have t5 := TangentAt.symm_circ (ford_tangent L s a b (a + c) (b + d) hs hb hbd (by linarith))
  have t6 := ford_tangent L s (a + c) (b + d) c d hs hbd hd (by linarith)
  -- the six points
  have Pa : ∀ x y : ℝ, (⟨L, x⟩ : ℂ) ≠ fordT L s a b c d ∧ (⟨L, x⟩ : ℂ) ≠ fordT L s a b (a + c) (b + d) ∧
      (⟨L, x⟩ : ℂ) ≠ fordT L s (a + c) (b + d) c d := by
    intro x _
    exact ⟨ne_of_re_ne (ne_shift hs0 (by positivity)), ne_of_re_ne (ne_shift hs0 (by positivity)),
      ne_of_re_ne (ne_shift hs0 (by positivity))⟩
  have hX12 : b ^ 2 + d ^ 2 ≠ b ^ 2 + (b + d) ^ 2 := by nlinarith
  have hX13 : b ^ 2 + d ^ 2 ≠ (b + d) ^ 2 + d ^ 2 := by nlinarith
  have hT12 : fordT L s a b c d ≠ fordT L s a b (a + c) (b + d) := by
    apply ne_of_re_ne; simp only [fordT]; intro e
    exact div_ne_div_of_ne hs0 (by positivity) (by positivity) hX12 (by linarith)
  have hT13 : fordT L s a b c d ≠ fordT L s (a + c) (b + d) c d := by
    apply ne_of_re_ne; simp only [fordT]; intro e
    exact div_ne_div_of_ne hs0 (by positivity) (by positivity) hX13 (by linarith)
  have hT23 : fordT L s a b (a + c) (b + d) ≠ fordT L s (a + c) (b + d) c d := by
    by_cases hbdq : b = d
    · subst hbdq
      apply ne_of_im_ne; simp only [fordT]; intro e
      have hX : 0 < b ^ 2 + (b + b) ^ 2 := by positivity
      have hX' : (b + b) ^ 2 + b ^ 2 = b ^ 2 + (b + b) ^ 2 := by ring
      rw [hX', div_eq_div_iff hX.ne' hX.ne'] at e
      have : a * b = c * b := by nlinarith
      have : a = c := mul_right_cancel₀ hb.ne' this
      subst this
      nlinarith
    · apply ne_of_re_ne; simp only [fordT]; intro e
      have hne : b ^ 2 + (b + d) ^ 2 ≠ (b + d) ^ 2 + d ^ 2 := by
        intro h
        have : (b - d) * (b + d) = 0 := by nlinarith
        rcases mul_eq_zero.mp this with h | h
        · exact hbdq (by linarith)
        · linarith
      exact div_ne_div_of_ne hs0 (by positivity) (by positivity) hne (by linarith)
  have hP12 : (⟨L, 2 * a / b⟩ : ℂ) ≠ ⟨L, 2 * c / d⟩ := by
    apply ne_of_im_ne; simp only; intro e
    rw [div_eq_div_iff hb.ne' hd.ne'] at e; nlinarith
  have hP13 : (⟨L, 2 * a / b⟩ : ℂ) ≠ ⟨L, 2 * (a + c) / (b + d)⟩ := by
    apply ne_of_im_ne; simp only; intro e
    rw [div_eq_div_iff hb.ne' hbd.ne'] at e; nlinarith
  have hP23 : (⟨L, 2 * c / d⟩ : ℂ) ≠ ⟨L, 2 * (a + c) / (b + d)⟩ := by
    apply ne_of_im_ne; simp only; intro e
    rw [div_eq_div_iff hd.ne' hbd.ne'] at e; nlinarith
  obtain ⟨a1, a2, a3⟩ := Pa (2 * a / b) 0
  obtain ⟨c1, c2, c3⟩ := Pa (2 * c / d) 0
  obtain ⟨m1, m2, m3⟩ := Pa (2 * (a + c) / (b + d)) 0
  refine ⟨⟨_, _, _, t1, t2, t3, ?_, ?_, ?_⟩, ⟨_, _, _, _, _, _, t1, t2, t3, t4, t5, t6, ?_⟩⟩
  · simpa using a1
  · simpa using c1.symm
  · simpa using hP12.symm
  · simp only [List.nodup_cons, List.mem_cons, List.not_mem_nil, List.nodup_nil,
      Option.some.injEq, or_false, not_or]
    refine ⟨⟨a1, hP12, hP13, a2, a3⟩, ⟨c1.symm, m1.symm, hT12, hT13⟩, ⟨hP23, c2, c3⟩,
      ⟨m2, m3⟩, hT23, by simp⟩

/-- **Unit step**: `circ (m, 2n + 2e) 1` (`e = ±1`) is a Soddy circle of `(x = L₀, x = L₂, circ (m, 2n) 1)`,
`L₀ = m − 1`, `L₂ = m + 1`. -/
theorem unit_soddy (m n e : ℝ) (he : e ^ 2 = 1) :
    PairwiseTangent (line 1 (m - 1)) (line 1 (m + 1)) (circ ⟨m, 2 * n⟩ 1) ∧
      IsSoddy (line 1 (m - 1)) (line 1 (m + 1)) (circ ⟨m, 2 * n⟩ 1) (circ ⟨m, 2 * n + 2 * e⟩ 1) := by
  have he0 : e ≠ 0 := by rintro rfl; norm_num at he
  have h01 : m - 1 ≠ m + 1 := by intro h; linarith
  have t1 := tangentAt_line_line h01
  have t2 := tangentAt_line_circ (c := ⟨m, 2 * n⟩) (r := 1) (d := m + 1) one_pos
    (by simp only; rw [show m - (m + 1) = -1 by ring]; norm_num)
  have t3 := tangentAt_circ_line (c := ⟨m, 2 * n⟩) (r := 1) (d := m - 1) one_pos
    (by simp only; rw [show m - (m - 1) = 1 by ring]; norm_num)
  have t4 := tangentAt_circ_line (c := ⟨m, 2 * n + 2 * e⟩) (r := 1) (d := m - 1) one_pos
    (by simp only; rw [show m - (m - 1) = 1 by ring]; norm_num)
  have t5 := tangentAt_circ_line (c := ⟨m, 2 * n + 2 * e⟩) (r := 1) (d := m + 1) one_pos
    (by simp only; rw [show m - (m + 1) = -1 by ring]; norm_num)
  have t6 := tangentAt_circ_circ' (c₁ := ⟨m, 2 * n + 2 * e⟩) (c₂ := ⟨m, 2 * n⟩) (r₁ := 1) (r₂ := 1)
    (p := ⟨m, 2 * n + e⟩) one_pos one_pos (by simp only; nlinarith [he]) (by
      apply Complex.ext <;>
        simp only [add_re, add_im, mul_re, mul_im, ofReal_re, ofReal_im, sub_re, sub_im] <;> norm_num <;>
        ring)
  simp only at t2 t3 t4 t5
  have hm0 : m ≠ m - 1 := by intro h; linarith
  have hm2 : m ≠ m + 1 := by intro h; linarith
  have hn : 2 * n ≠ 2 * n + 2 * e := by intro h; exact he0 (by linarith)
  refine ⟨⟨_, _, _, t1, t2, t3, by simp, ?_, by simp⟩, ⟨_, _, _, _, _, _, t1, t2, t3, t4, t5, t6, ?_⟩⟩
  · simp only [ne_eq, Option.some.injEq]
    exact ne_of_re_ne (fun h => by simp only at h; linarith)
  · simp only [List.nodup_cons, List.mem_cons, List.not_mem_nil, List.nodup_nil, Option.some.injEq,
      or_false, not_or, reduceCtorEq, not_false_eq_true, true_and, and_true]
    repeat' apply And.intro
    all_goals first
      | exact ne_of_re_ne (fun h => by simp only at h; linarith)
      | exact ne_of_im_ne (fun h => he0 (by simp only at h; linarith))

theorem bandK_gen_eq (k : ℤ) : circ (2 * (k : ℂ) + 1) 1 = circ ⟨2 * k + 1, 2 * (0 : ℝ)⟩ 1 := by
  congr 1; apply Complex.ext <;> simp

theorem bandK_lines (k : ℤ) :
    (line 1 (2 * (k : ℝ)) = line 1 ((2 * k + 1) - 1)) ∧ line 1 (2 * (k : ℝ) + 2) = line 1 ((2 * k + 1) + 1) := by
  constructor <;> congr 1 <;> ring

/-- Every unit circle `circ (2k+1, 2n) 1` is in `B_k`. -/
theorem unit_mem (k n : ℤ) : circ ⟨2 * k + 1, 2 * (n : ℝ)⟩ 1 ∈ bandK k := by
  have hA : InApollonian (line 1 (2 * k)) (line 1 (2 * k + 2)) (circ (2 * k + 1) 1)
      (line 1 ((2 * k + 1) - 1)) := by rw [← (bandK_lines k).1]; exact InApollonian.base₁
  have hB : InApollonian (line 1 (2 * k)) (line 1 (2 * k + 2)) (circ (2 * k + 1) 1)
      (line 1 ((2 * k + 1) + 1)) := by rw [← (bandK_lines k).2]; exact InApollonian.base₂
  induction n using Int.induction_on with
  | zero => simpa [bandK, bandK_gen_eq] using (InApollonian.base₃ :
      InApollonian (line 1 (2 * k)) (line 1 (2 * k + 2)) (circ (2 * k + 1) 1) (circ (2 * k + 1) 1))
  | succ n ih =>
    obtain ⟨h1, h2⟩ := unit_soddy (2 * k + 1) n 1 (by norm_num)
    have := InApollonian.soddy hA hB ih h1 h2
    simpa [bandK, mul_add] using this
  | pred n ih =>
    obtain ⟨h1, h2⟩ := unit_soddy (2 * k + 1) (-(n : ℝ)) (-1) (by norm_num)
    have ih' : circ ⟨2 * k + 1, 2 * (-(n : ℝ))⟩ 1 ∈ bandK k := by simpa using ih
    have := InApollonian.soddy hA hB ih' h1 h2
    simpa [bandK, mul_add, mul_sub, sub_eq_add_neg] using this

/-- Every reduced `p/q`, `q ≥ 2`, is the mediant of Farey neighbours with smaller denominators. -/
theorem farey_split (p q : ℤ) (hq : 2 ≤ q) (hcop : Int.gcd p q = 1) :
    ∃ a b c d : ℤ, 1 ≤ b ∧ 1 ≤ d ∧ b + d = q ∧ a + c = p ∧ b * c - a * d = 1 := by
  have hbez : (1 : ℤ) = p * Int.gcdA p q + q * Int.gcdB p q := by
    have := Int.gcd_eq_gcd_ab p q
    rw [hcop] at this; exact_mod_cast this
  set x := Int.gcdA p q
  set y := Int.gcdB p q
  have hq0 : q ≠ 0 := by omega
  set d := (-x) % q with hd
  have hd0 : 0 ≤ d := Int.emod_nonneg _ hq0
  have hdq : d < q := Int.emod_lt_of_pos _ (by omega)
  have hsplit : (-x) % q + q * ((-x) / q) = -x := Int.emod_add_mul_ediv (-x) q
  have hdx : d + x = q * (-((-x) / q)) := by rw [hd]; linarith
  have hdne : d ≠ 0 := by
    intro h0
    rw [h0, zero_add] at hdx
    generalize -((-x) / q) = t at hdx
    have : q ∣ 1 := ⟨p * t + y, by rw [hbez, hdx]; ring⟩
    have := Int.le_of_dvd one_pos this
    omega
  obtain ⟨c, hc⟩ : q ∣ d * p + 1 := ⟨p * (-((-x) / q)) + y, by
    have : d * p + 1 = p * (d + x) + q * y := by rw [hbez]; ring
    rw [this, hdx]; ring⟩
  refine ⟨p - c, q - d, c, d, by omega, by omega, by ring, by ring, ?_⟩
  linarith [hc]

theorem int_gcd_of_farey {a b c d : ℤ} (h : b * c - a * d = 1) : Int.gcd a b = 1 := by
  apply Int.isCoprime_iff_gcd_eq_one.mp
  exact ⟨-d, c, by linarith⟩

theorem int_gcd_of_farey' {a b c d : ℤ} (h : b * c - a * d = 1) : Int.gcd c d = 1 := by
  apply Int.isCoprime_iff_gcd_eq_one.mp
  exact ⟨b, -a, by linarith⟩

/-- The Ford circle `fordR L s p q` is in `B_k` for every reduced `p/q`, `q ≥ 1`, when the line `x = L` and
the unit circles `fordR L s n 1` are (`L = 2k, s = 1` or `L = 2k + 2, s = −1`). -/
theorem ford_mem_of (k : ℤ) (L s : ℝ) (hs : s ^ 2 = 1)
    (hL : InApollonian (line 1 (2 * k)) (line 1 (2 * k + 2)) (circ (2 * k + 1) 1) (line 1 L))
    (hunit : ∀ n : ℤ, fordR L s n 1 ∈ bandK k) :
    ∀ (q : ℕ) (p : ℤ), 1 ≤ q → Int.gcd p q = 1 → fordR L s p q ∈ bandK k := by
  intro q
  induction q using Nat.strong_induction_on with
  | _ q ih =>
    intro p hq hcop
    rcases Nat.lt_or_ge q 2 with hq2 | hq2
    · have : q = 1 := by omega
      subst this
      simpa using hunit p
    · obtain ⟨a, b, c, d, hb, hd, hbd, hac, hf⟩ := farey_split p q (by exact_mod_cast hq2) hcop
      have hbn : b.toNat < q := by omega
      have hdn : d.toNat < q := by omega
      have hA := ih b.toNat hbn a (by omega) (by
        rw [Int.toNat_of_nonneg (by omega)]; exact int_gcd_of_farey hf)
      have hC := ih d.toNat hdn c (by omega) (by
        rw [Int.toNat_of_nonneg (by omega)]; exact int_gcd_of_farey' hf)
      rw [show ((b.toNat : ℕ) : ℝ) = (b : ℝ) by exact_mod_cast Int.toNat_of_nonneg (by omega)] at hA
      rw [show ((d.toNat : ℕ) : ℝ) = (d : ℝ) by exact_mod_cast Int.toNat_of_nonneg (by omega)] at hC
      obtain ⟨h1, h2⟩ := ford_soddy L s a b c d hs (by exact_mod_cast hb) (by exact_mod_cast hd)
        (by exact_mod_cast hf)
      have := InApollonian.soddy hL hA hC h1 h2
      have hp : ((a : ℝ) + c) = (p : ℝ) := by exact_mod_cast hac
      have hqq : ((b : ℝ) + d) = (q : ℝ) := by exact_mod_cast hbd
      rw [hp, hqq] at this
      exact this

/-- **Ford circles of the band packing.** For `k : ℤ`, reduced `p/q` (`q ≥ 1`):
`fordR (2k) 1 p q ∈ B_k` (tangent to `x = 2k` from the right) and `fordR (2k+2) (−1) p q ∈ B_k`
(tangent to `x = 2k + 2` from the left). -/
theorem fordR_one (L s : ℝ) (n : ℤ) : fordR L s n 1 = circ ⟨L + s, 2 * (n : ℝ)⟩ 1 := by
  simp [fordR]

theorem ford_mem (k : ℤ) (q : ℕ) (p : ℤ) (hq : 1 ≤ q) (hcop : Int.gcd p q = 1) :
    fordR (2 * k) 1 p q ∈ bandK k ∧ fordR (2 * k + 2) (-1) p q ∈ bandK k := by
  constructor
  · refine ford_mem_of k (2 * k) 1 (by norm_num) InApollonian.base₁ (fun n => ?_) q p hq hcop
    rw [fordR_one]; exact unit_mem k n
  · refine ford_mem_of k (2 * k + 2) (-1) (by norm_num) InApollonian.base₂ (fun n => ?_) q p hq hcop
    rw [fordR_one, show (2 * (k : ℝ) + 2 + -1) = 2 * k + 1 by ring]; exact unit_mem k n

theorem ford_mem_bandPacking (k : ℤ) (q : ℕ) (p : ℤ) (hq : 1 ≤ q) (hcop : Int.gcd p q = 1) :
    fordR (2 * k) 1 p q ∈ bandPacking ∧ fordR (2 * k + 2) (-1) p q ∈ bandPacking :=
  ⟨⟨k, (ford_mem k q p hq hcop).1⟩, ⟨k, (ford_mem k q p hq hcop).2⟩⟩

end

end L37
