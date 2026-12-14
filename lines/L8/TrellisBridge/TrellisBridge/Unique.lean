import TrellisBridge.Bridge
import Tablet.TileOdometerTranslationUniqueness
import Tablet.GaussianTranslation
import Tablet.TileOdometerBandPrototile

/-!
# L8 bridge: the global odometer is determined by its tile odometer and its Λ-cocycle

Reconcile item 4 (../TRELLIS_CHECK.md sec. 6): any `g` that extends a Trellis `TileOdometer` of `C` and satisfies
the Λ_C-cocycle equals Trellis's canonical `g` (from `BandPeriodicOdometer`) up to translation plus an affine
function. Hence it has the same Laplacian up to translation, and the web value (USES row 13) and the Lemma 10.3
lower bound (row 12, k ≤ 4) hold for it. The proofs below use only the definitions and
`TileOdometerTranslationUniqueness`; nothing is copied from Trellis.
-/

namespace L8Bridge

/-- A weak cocycle: `g (x + v) = g x + ⟨x, a_v⟩ + K` with `a_v` determined by `A_C v = a_v`. -/
def WeakCocycle (C : BandCircle) (g : IntegerLatticeFunction) : Prop :=
  ∀ v, v ∈ TilingLattice C → ∃ a : GaussianInt,
    Matrix.mulVec (CircleMatrix C) ![(v.re : ℝ), (v.im : ℝ)] = ![(a.re : ℝ), (a.im : ℝ)] ∧
    ∃ K : ℤ, ∀ x, g (x + v) = g x + x.re * a.re + x.im * a.im + K

lemma weakCocycle_of_cocycle (C : BandCircle) (g : IntegerLatticeFunction)
    (hc : ∀ v, v ∈ TilingLattice C → ∃ a : GaussianInt,
      Matrix.mulVec (CircleMatrix C) ![(v.re : ℝ), (v.im : ℝ)] = ![(a.re : ℝ), (a.im : ℝ)] ∧
      ∀ x, g (x + v) = g x + x.re * a.re + x.im * a.im + g v) : WeakCocycle C g := by
  intro v hv
  obtain ⟨a, ha, hx⟩ := hc v hv
  exact ⟨a, ha, g v, hx⟩

/-- Two cocycle vectors for the same `v` coincide (both equal `A_C v`). -/
lemma cocycle_vec_eq (C : BandCircle) (v a b : GaussianInt)
    (ha : Matrix.mulVec (CircleMatrix C) ![(v.re : ℝ), (v.im : ℝ)] = ![(a.re : ℝ), (a.im : ℝ)])
    (hb : Matrix.mulVec (CircleMatrix C) ![(v.re : ℝ), (v.im : ℝ)] = ![(b.re : ℝ), (b.im : ℝ)]) :
    a = b := by
  have h := ha.symm.trans hb
  have h0 := congrFun h 0
  have h1 := congrFun h 1
  simp only [Matrix.cons_val_zero, Matrix.cons_val_one] at h0 h1
  exact Zsqrtd.ext (by exact_mod_cast h0) (by exact_mod_cast h1)

lemma covers_of_tiling (C : BandCircle) (T : ProtoTile)
    (htile : ExactTileTiling (RegularTileFamily T (TilingLattice C))) :
    ∀ x : GaussianInt, ∃ v, v ∈ TilingLattice C ∧ x - v ∈ T.cells := by
  intro x
  obtain ⟨U, ⟨u, hu, rfl⟩, hx, -⟩ := htile.2 x
  refine ⟨u, hu, ?_⟩
  simp only [TileTranslation, Finset.mem_image, GaussianTranslation] at hx
  obtain ⟨y, hy, rfl⟩ := hx
  simpa using hy

/-- **Core uniqueness.** Two functions extending the same tile odometer (domain = footprint of `T`), both weak
Λ_C-cocycles, where `T + Λ_C` covers `ℤ²`, differ by a constant. -/
theorem extension_unique (C : BandCircle) (T : ProtoTile) (h : PartialOdometer)
    (g₁ g₂ : IntegerLatticeFunction)
    (hdom : (h.domain : Set GaussianInt) = FootprintVertices T)
    (hcover : ∀ x : GaussianInt, ∃ v, v ∈ TilingLattice C ∧ x - v ∈ T.cells)
    (hext₁ : GlobalOdometerExtends g₁ h) (hext₂ : GlobalOdometerExtends g₂ h)
    (hc₁ : WeakCocycle C g₁) (hc₂ : WeakCocycle C g₂) :
    ∃ c : ℤ, ∀ x, g₁ x = g₂ x + c := by
  set d : GaussianInt → ℤ := fun x => g₁ x - g₂ x with hd
  obtain ⟨c₁, hc₁'⟩ := hext₁
  obtain ⟨c₂, hc₂'⟩ := hext₂
  -- d is constant on the footprint
  have hfoot : ∀ y, y ∈ FootprintVertices T → d y = c₁ - c₂ := by
    intro y hy
    have hy' : y ∈ h.domain := by
      have : y ∈ (h.domain : Set GaussianInt) := by rw [hdom]; exact hy
      exact_mod_cast this
    simp only [hd, hc₁' y hy', hc₂' y hy']; ring
  -- d is additive along Λ, up to a constant per v
  have hshift : ∀ v, v ∈ TilingLattice C → ∃ D : ℤ, ∀ y, d (y + v) = d y + D := by
    intro v hv
    obtain ⟨a, ha, K₁, hK₁⟩ := hc₁ v hv
    obtain ⟨b, hb, K₂, hK₂⟩ := hc₂ v hv
    have hab := cocycle_vec_eq C v a b ha hb
    subst hab
    exact ⟨K₁ - K₂, fun y => by simp only [hd, hK₁ y, hK₂ y]; ring⟩
  -- unit steps preserve d
  have hstep : ∀ x, d (x + 1) = d x ∧ d (x + ⟨0, 1⟩) = d x := by
    intro x
    obtain ⟨v, hv, hx⟩ := hcover x
    obtain ⟨D, hD⟩ := hshift v hv
    have hne : T.cells.Nonempty := ⟨_, hx⟩
    have mem : ∀ w, (w = x - v ∨ w = x - v + 1 ∨ w = x - v + ⟨0, 1⟩) →
        w ∈ FootprintVertices T := by
      intro w hw
      simp only [FootprintVertices, if_pos hne, Set.mem_ofPred_eq]
      rcases hw with rfl | rfl | rfl
      · exact ⟨x - v, hx, Or.inl rfl⟩
      · exact ⟨x - v, hx, Or.inr (Or.inl rfl)⟩
      · exact ⟨x - v, hx, Or.inr (Or.inr (Or.inl rfl))⟩
    have e0 : d x = c₁ - c₂ + D := by
      have := hD (x - v); rw [sub_add_cancel] at this
      rw [this, hfoot _ (mem _ (Or.inl rfl))]
    have e1 : d (x + 1) = c₁ - c₂ + D := by
      have := hD (x - v + 1)
      rw [show x - v + 1 + v = x + 1 by ring] at this
      rw [this, hfoot _ (mem _ (Or.inr (Or.inl rfl)))]
    have e2 : d (x + ⟨0, 1⟩) = c₁ - c₂ + D := by
      have := hD (x - v + ⟨0, 1⟩)
      rw [show x - v + ⟨0, 1⟩ + v = x + ⟨0, 1⟩ by ring] at this
      rw [this, hfoot _ (mem _ (Or.inr (Or.inr rfl)))]
    exact ⟨e1.trans e0.symm, e2.trans e0.symm⟩
  -- hence d is constant
  have hre : ∀ x (n : ℤ), d (x + ⟨n, 0⟩) = d x := by
    intro x n
    induction n using Int.induction_on with
    | zero => congr 1; ext <;> simp
    | succ n ih =>
        rw [← ih, show x + (⟨(n : ℤ) + 1, 0⟩ : GaussianInt) = x + ⟨n, 0⟩ + 1 by ext <;> simp; ring]
        exact (hstep _).1
    | pred n ih =>
        rw [← ih, show x + (⟨(-(n : ℤ)), 0⟩ : GaussianInt) = x + ⟨-(n : ℤ) - 1, 0⟩ + 1 by ext <;> simp <;> ring]
        exact ((hstep _).1).symm
  have him : ∀ x (n : ℤ), d (x + ⟨0, n⟩) = d x := by
    intro x n
    induction n using Int.induction_on with
    | zero => congr 1; ext <;> simp
    | succ n ih =>
        rw [← ih, show x + (⟨0, (n : ℤ) + 1⟩ : GaussianInt) = x + ⟨0, n⟩ + ⟨0, 1⟩ by ext <;> simp; ring]
        exact (hstep _).2
    | pred n ih =>
        rw [← ih, show x + (⟨0, (-(n : ℤ))⟩ : GaussianInt) = x + ⟨0, -(n : ℤ) - 1⟩ + ⟨0, 1⟩ by ext <;> simp <;> ring]
        exact ((hstep _).2).symm
  refine ⟨d 0, fun x => ?_⟩
  have : d x = d 0 := by
    have hx : x = 0 + ⟨x.re, 0⟩ + ⟨0, x.im⟩ := by ext <;> simp
    rw [hx, him, hre]
  simp only [hd] at this
  linarith

/-- **Uniqueness up to translation and affine terms.** If `(T₁,h₁,g₁)` and `(T₂,h₂,g₂)` are tile odometers of the
same band circle with extensions satisfying the Λ_C-cocycle, and `T₁ + Λ_C` tiles, then
`g₁ x = g₂ (x - u) + ⟨a, x⟩ + c`. Uses `TileOdometerTranslationUniqueness` and `extension_unique`. -/
theorem odometer_unique_affine (C : BandCircle)
    (T₁ T₂ : ProtoTile) (h₁ h₂ : PartialOdometer) (g₁ g₂ : IntegerLatticeFunction)
    (hodo₁ : TileOdometer C.1.1 T₁ h₁) (hodo₂ : TileOdometer C.1.1 T₂ h₂)
    (hdom₁ : (h₁.domain : Set GaussianInt) = FootprintVertices T₁)
    (htile₁ : ExactTileTiling (RegularTileFamily T₁ (TilingLattice C)))
    (hext₁ : GlobalOdometerExtends g₁ h₁) (hext₂ : GlobalOdometerExtends g₂ h₂)
    (hc₁ : WeakCocycle C g₁)
    (hc₂ : ∀ v, v ∈ TilingLattice C → ∃ a : GaussianInt,
      Matrix.mulVec (CircleMatrix C) ![(v.re : ℝ), (v.im : ℝ)] = ![(a.re : ℝ), (a.im : ℝ)] ∧
      ∀ x, g₂ (x + v) = g₂ x + x.re * a.re + x.im * a.im + g₂ v) :
    ∃ (u a : GaussianInt) (c : ℤ),
      T₁.cells = (TileTranslation T₂ u).cells ∧
      (T₁.cells = ∅ → T₁.anchor = (TileTranslation T₂ u).anchor) ∧
      ∀ x, g₁ x = g₂ (x - u) + a.re * x.re + a.im * x.im + c := by
  obtain ⟨u, ⟨hcellu, hanchu, a, b, hdomu, hval⟩, -⟩ :=
    TileOdometerTranslationUniqueness C.1.1 T₁ T₂ h₁ h₂ C.2 hodo₁ hodo₂
  set g' : IntegerLatticeFunction := fun x => g₂ (x - u) + a.re * x.re + a.im * x.im with hg'
  have hext' : GlobalOdometerExtends g' h₁ := by
    obtain ⟨c₂, hc₂'⟩ := hext₂
    refine ⟨c₂ - b, fun x hx => ?_⟩
    have hx2 : x - u ∈ h₂.domain := (hdomu x).1 hx
    simp only [hg', hc₂' _ hx2, hval x hx]; ring
  have hcw : WeakCocycle C g' := by
    intro v hv
    obtain ⟨av, hav, hx⟩ := hc₂ v hv
    refine ⟨av, hav, g₂ v - u.re * av.re - u.im * av.im + a.re * v.re + a.im * v.im, fun x => ?_⟩
    have := hx (x - u)
    simp only [hg', show x + v - u = x - u + v by ring, this]
    simp only [Zsqrtd.re_add, Zsqrtd.im_add, Zsqrtd.re_sub, Zsqrtd.im_sub]
    ring
  obtain ⟨c, hc⟩ := extension_unique C T₁ h₁ g₁ g' hdom₁ (covers_of_tiling C T₁ htile₁)
    hext₁ hext' hc₁ hcw
  exact ⟨u, a, c, hcellu, hanchu, fun x => by rw [hc x]⟩

/-- Affine terms and translations do not change the Laplacian. -/
lemma lap_translate_affine (g : IntegerLatticeFunction) (u a : GaussianInt) (c : ℤ) (x : GaussianInt) :
    FourNeighborLaplacian (fun y => g (y - u) + a.re * y.re + a.im * y.im + c) x =
      FourNeighborLaplacian g (x - u) := by
  simp only [FourNeighborLaplacian]
  rw [show x + 1 - u = x - u + 1 by ring, show x - 1 - u = x - u - 1 by ring,
    show x + ⟨0, 1⟩ - u = x - u + ⟨0, 1⟩ by ring, show x - ⟨0, 1⟩ - u = x - u - ⟨0, 1⟩ by ring]
  simp only [Zsqrtd.re_add, Zsqrtd.im_add, Zsqrtd.re_sub, Zsqrtd.im_sub, Zsqrtd.re_one, Zsqrtd.im_one]
  ring

/-- **Transfer to our g_C (rows 13 and 12, k ≤ 4).** Any `g` extending *some* Trellis tile odometer of `C` and
satisfying the Λ_C-cocycle has, up to the translation `u`, the Laplacian of Trellis's canonical odometer. In
particular `Δ g = 1` on the translate by `u` of the canonical web. -/
theorem lap_eq_canonical (C : BandCircle)
    (T₁ : ProtoTile) (h₁ : PartialOdometer) (g₁ : IntegerLatticeFunction)
    (hodo₁ : TileOdometer C.1.1 T₁ h₁)
    (hdom₁ : (h₁.domain : Set GaussianInt) = FootprintVertices T₁)
    (htile₁ : ExactTileTiling (RegularTileFamily T₁ (TilingLattice C)))
    (hext₁ : GlobalOdometerExtends g₁ h₁) (hc₁ : WeakCocycle C g₁) :
    ∃ (T : ProtoTile) (h : PartialOdometer) (g : IntegerLatticeFunction) (u : GaussianInt),
      BandPrototile C.1.1 T ∧ TileOdometer C.1.1 T h ∧ GlobalOdometerExtends g h ∧
      T₁.cells = (TileTranslation T u).cells ∧
      (∀ x, FourNeighborLaplacian g₁ x = FourNeighborLaplacian g (x - u)) ∧
      ∀ x, (∃ v, v ∈ TilingLattice C ∧
          x - u ∈ BoundaryFootprintVertices (TileTranslation T v)) →
        FourNeighborLaplacian g₁ x = 1 := by
  obtain ⟨T, h, g, hT, hodo, hext, hcoc, -⟩ := BandPeriodicOdometer C
  obtain ⟨u, a, c, hcellu, -, hu⟩ := odometer_unique_affine C T₁ T h₁ h g₁ g hodo₁ hodo hdom₁ htile₁
    hext₁ hext hc₁ hcoc
  have hfun : g₁ = fun y => g (y - u) + a.re * y.re + a.im * y.im + c := funext hu
  have hlap : ∀ x, FourNeighborLaplacian g₁ x = FourNeighborLaplacian g (x - u) := by
    intro x; rw [hfun]; exact lap_translate_affine g u a c x
  refine ⟨T, h, g, u, hT, hodo, hext, hcellu, hlap, fun x hx => ?_⟩
  rw [hlap]
  exact PeriodicBoundaryWebLaplacian C T h g hT hodo hext hcoc (x - u) hx

/-- **Transfer of the Lemma 10.3 lower bound (row 12, k ∈ {2,3,4}) to any g.** For `c > 1`, any `g₁` extending a
Trellis tile odometer of `C` with the Λ_C-cocycle satisfies `Δ g₁(x + u) ≥ 3 - k - 1[cent]` at interior points of
the canonical tile `T` (decomposed into the six occurrences `S i s`), with `u` the translation of
`odometer_unique_affine`. The decomposition data come from the `decompose` constructor of the canonical odometer. -/
theorem lower_bound_transfer (C : BandCircle) (hC : 1 < C.1.1.1)
    (T₁ : ProtoTile) (h₁ : PartialOdometer) (g₁ : IntegerLatticeFunction)
    (hodo₁ : TileOdometer C.1.1 T₁ h₁)
    (hdom₁ : (h₁.domain : Set GaussianInt) = FootprintVertices T₁)
    (htile₁ : ExactTileTiling (RegularTileFamily T₁ (TilingLattice C)))
    (hext₁ : GlobalOdometerExtends g₁ h₁) (hc₁ : WeakCocycle C g₁) :
    ∃ (q : Fin 4 → CircleCoordinates) (T : ProtoTile) (S : Fin 3 → Bool → ProtoTile) (u : GaussianInt),
      ProperBandQuadruple q ∧ q 0 = C.1.1 ∧ BandPrototile (q 0) T ∧
      T₁.cells = (TileTranslation T u).cells ∧
      (∀ i s, BandSubtileOccurrence q T i s (S i s)) ∧
      (∀ x, x ∈ T.cells ↔ ∃ i s, x ∈ (S i s).cells) ∧
      ∀ x, x ∈ FootprintVertices T → x ∉ BoundaryFootprintVertices T →
        let k := Nat.card {is : Fin 3 × Bool // x ∈ BoundaryFootprintVertices (S is.1 is.2)}
        (k = 2 ∨ k = 3 ∨ k = 4) →
          (3 : ℤ) - k - (if GaussianRealPoint x = TileCentroid T then 1 else 0) ≤
            FourNeighborLaplacian g₁ (x + u) := by
  obtain ⟨T, h, g, hT, hodo, hext, hcoc, -⟩ := BandPeriodicOdometer C
  obtain ⟨u, a, c, hcellu, -, hu⟩ := odometer_unique_affine C T₁ T h₁ h g₁ g hodo₁ hodo hdom₁ htile₁
    hext₁ hext hc₁ hcoc
  have hfun : g₁ = fun y => g (y - u) + a.re * y.re + a.im * y.im + c := funext hu
  have hlap : ∀ x, FourNeighborLaplacian g₁ (x + u) = FourNeighborLaplacian g x := by
    intro x; rw [hfun, lap_translate_affine g u a c (x + u), add_sub_cancel_right]
  obtain ⟨cg, hcg⟩ := hext
  generalize hcC : C.1.1 = cc at hT hodo
  cases hodo with
  | line w x hw k hdom => rw [hcC] at hC; simp at hC
  | unit z x U k hU hdom htrans => rw [hcC] at hC; simp at hC
  | @decompose q hq S U hs k hU hsub hcells hfoot hcentroid hdom hvalue hcompat hslope =>
    have hS : ∀ i s, BandSubtileOccurrence q T i s (S i s) := fun i s =>
      ⟨TileOdometerBandPrototile _ _ _ (hsub i s), hfoot i s, hcentroid i s⟩
    have hrest : ∀ i s, GlobalOdometerExtends g (hs i s) := fun i s =>
      ⟨cg, fun x hx => by rw [hcg x ((hdom x).2 ⟨i, s, hx⟩), hvalue i s x hx]⟩
    refine ⟨q, T, S, u, hq, rfl, hU, hcellu, hS, hcells, fun x hx hxb => ?_⟩
    intro kk hk
    rw [hlap x]
    exact interior_lower_bound q hq T S h hs g hU (TileOdometer.decompose hq hU hsub hcells hfoot hcentroid hdom hvalue hcompat hslope) ⟨cg, hcg⟩ hS hcells hsub hrest
      x hx hxb hk

end L8Bridge
