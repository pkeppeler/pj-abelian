import TrellisBridge.InteriorCount
import Tablet.BandPeriodicSuperharmonicity
import Tablet.BandTileTopologyApplication

/-!
# L8 bridge: canonical instances

The hypothesis-form bridge theorems (`interior_lower_bound_all`, `maximality_fform`,
`lower_bound_transfer_all`) are applied here to Trellis's canonical data from
`BandPeriodicOdometer C`, with every hypothesis discharged from Trellis. This shows the hypotheses
are jointly satisfiable (the theorems are not vacuous) and gives the statements for every band
circle.

* `canonical_interior_lower_bound`: USES row 12 for the canonical `g` of **every** band circle.
  For `c > 1` the canonical tile odometer decomposes and the bound holds at every interior
  footprint vertex; for `c ≤ 1` (unit or line tile) the tile has no interior footprint vertex, so the
  statement is vacuous there for geometric reasons, not because a hypothesis fails.
* `canonical_maximality_instance` (c > 1): every hypothesis of `maximality_fform` holds for the
  canonical data. For `c = 1` the lattice-tile and tiling facts are proved inline in Trellis's
  `BandOdometerTheorem` and not exported as a node, so no instance is given here; the conclusion for
  `c = 1` is still available from `canonical_maximality`.
* `canonical_transfer_instance` (c > 1): every hypothesis of `lower_bound_transfer_all` holds with
  `g₁` the canonical `g`.
-/

namespace L8Bridge

/-- The domain of a tile odometer is the footprint of its tile (by induction on `TileOdometer`). -/
theorem tileOdometer_domain {c : CircleCoordinates} {U : ProtoTile} {k : PartialOdometer}
    (ho : TileOdometer c U k) : (k.domain : Set GaussianInt) = FootprintVertices U := by
  induction ho with
  | line w x hw k hdom => simp [hdom, FootprintVertices]
  | unit z x U k hU hdom htrans => exact hdom
  | @decompose q hq S U hs k hU hsub hcells hfoot hcentroid hdom hvalue hcompat hslope ih =>
    classical
    ext y
    change y ∈ k.domain ↔ y ∈ FootprintVertices U
    rw [hdom]
    constructor
    · rintro ⟨i, s, hy⟩
      have hy' : y ∈ ((hs i s).domain : Set GaussianInt) := hy
      rw [ih i s] at hy'
      exact hfoot i s hy'
    · intro hy
      have mem (i : Fin 3) (s : Bool) (hy : y ∈ FootprintVertices (S i s)) :
          ∃ i s, y ∈ (hs i s).domain := by
        refine ⟨i, s, ?_⟩
        have : y ∈ ((hs i s).domain : Set GaussianInt) := by rw [ih i s]; exact hy
        exact this
      by_cases hu : U.cells.Nonempty
      · rw [FootprintVertices, if_pos hu] at hy
        obtain ⟨x, hx, hv⟩ := hy
        obtain ⟨i, s, hxs⟩ := (hcells x).mp hx
        apply mem i s
        rw [FootprintVertices, if_pos ⟨x, hxs⟩]
        exact ⟨x, hxs, hv⟩
      · have hs0 : ¬ (S 0 false).cells.Nonempty := fun ⟨x, hx⟩ =>
          hu ⟨x, (hcells x).mpr ⟨0, false, hx⟩⟩
        have hh := hfoot 0 false
        rw [FootprintVertices, if_neg hs0, FootprintVertices, if_neg hu] at hh
        rw [FootprintVertices, if_neg hu] at hy
        apply mem 0 false
        rw [FootprintVertices, if_neg hs0]
        have ha := hh (Set.mem_singleton _)
        rw [Set.mem_singleton_iff] at ha hy
        rw [hy, ← ha]
        exact Set.mem_singleton _

/-- A tile with at most one cell has no interior footprint vertex. -/
theorem no_interior_of_card_le_one (T : ProtoTile) (hT : ∀ a ∈ T.cells, ∀ b ∈ T.cells, a = b)
    (x : GaussianInt) (hx : x ∈ FootprintVertices T) : x ∈ BoundaryFootprintVertices T := by
  by_contra hxb
  have hall := interior_all_incident T x hx hxb
  have h01 := hT _ (hall 0) _ (hall 1)
  simp only [LatticeVertexIncidentCell, Matrix.cons_val_zero, Matrix.cons_val_one] at h01
  have := congrArg Zsqrtd.re h01
  simp only [Zsqrtd.re_sub, Zsqrtd.re_one] at this
  omega

/-- **Row 12, canonical instance, every band circle.** Trellis's canonical `(T, h, g)` from
`BandPeriodicOdometer C`; either its tile odometer decomposes (always the case for `c > 1`) and the
Lemma 10.3 lower bound holds at every interior footprint vertex with all hypotheses of
`interior_lower_bound_all` discharged, or `c ≤ 1` and `T` has no interior footprint vertex. -/
theorem canonical_interior_lower_bound (C : BandCircle) :
    ∃ (T : ProtoTile) (h : PartialOdometer) (g : IntegerLatticeFunction),
      BandPrototile C.1.1 T ∧ TileOdometer C.1.1 T h ∧ GlobalOdometerExtends g h ∧
      (∀ v, v ∈ TilingLattice C → ∃ a : GaussianInt,
        Matrix.mulVec (CircleMatrix C) ![(v.re : ℝ), (v.im : ℝ)] =
          ![(a.re : ℝ), (a.im : ℝ)] ∧
        ∀ x, g (x + v) = g x + x.re * a.re + x.im * a.im + g v) ∧
      ((∃ (q : Fin 4 → CircleCoordinates) (S : Fin 3 → Bool → ProtoTile)
          (hs : Fin 3 → Bool → PartialOdometer),
          ProperBandQuadruple q ∧ q 0 = C.1.1 ∧
          (∀ i s, BandSubtileOccurrence q T i s (S i s)) ∧
          (∀ x, x ∈ T.cells ↔ ∃ i s, x ∈ (S i s).cells) ∧
          (∀ i s, TileOdometer (q i.succ) (S i s) (hs i s)) ∧
          (∀ i s, GlobalOdometerExtends g (hs i s)) ∧
          ∀ x, x ∈ FootprintVertices T → x ∉ BoundaryFootprintVertices T →
            let k := Nat.card {is : Fin 3 × Bool //
              x ∈ BoundaryFootprintVertices (S is.1 is.2)}
            2 ≤ k →
              (3 : ℤ) - k - (if GaussianRealPoint x = TileCentroid T then 1 else 0) ≤
                FourNeighborLaplacian g x) ∨
        (C.1.1.1 ≤ 1 ∧ ∀ x, x ∈ FootprintVertices T → x ∈ BoundaryFootprintVertices T)) := by
  obtain ⟨T, h, g, hT, hodo, hext, hcoc, -⟩ := BandPeriodicOdometer C
  refine ⟨T, h, g, hT, hodo, hext, hcoc, ?_⟩
  obtain ⟨cg, hcg⟩ := hext
  have hodo' := hodo
  have hT' := hT
  generalize hcC : C.1.1 = cc at hT' hodo'
  cases hodo' with
  | line w x hw k hdom =>
    right
    refine ⟨by simp, fun y hy => ?_⟩
    simp only [FootprintVertices, Finset.not_nonempty_empty, if_false] at hy
    simp [BoundaryFootprintVertices, hy]
  | unit z x U k hU hdom htrans =>
    right
    refine ⟨by simp, no_interior_of_card_le_one T ?_⟩
    intro a ha b hb
    rw [hU, Finset.mem_singleton] at ha hb
    rw [ha, hb]
  | @decompose q hq S U hs k hU hsub hcells hfoot hcentroid hdom hvalue hcompat hslope =>
    left
    have hS : ∀ i s, BandSubtileOccurrence q T i s (S i s) := fun i s =>
      ⟨TileOdometerBandPrototile _ _ _ (hsub i s), hfoot i s, hcentroid i s⟩
    have hrest : ∀ i s, GlobalOdometerExtends g (hs i s) := fun i s =>
      ⟨cg, fun x hx => by rw [hcg x ((hdom x).2 ⟨i, s, hx⟩), hvalue i s x hx]⟩
    refine ⟨q, S, hs, hq, rfl, hS, hcells, hsub, hrest, fun x hx hxb => ?_⟩
    exact interior_lower_bound_all q hq T S h hs g hU
      (TileOdometer.decompose hq hU hsub hcells hfoot hcentroid hdom hvalue hcompat hslope)
      ⟨cg, hcg⟩ hS hcells hsub hrest x hx hxb

/-- For `c > 1` the canonical tile odometer is a decomposition (the first alternative above). -/
theorem canonical_decomposes (C : BandCircle) (hC : 1 < C.1.1.1)
    (T : ProtoTile) (h : PartialOdometer) (hodo : TileOdometer C.1.1 T h) :
    ∃ (q : Fin 4 → CircleCoordinates), ProperBandQuadruple q ∧ q 0 = C.1.1 ∧
      BandPrototile (q 0) T := by
  generalize hcC : C.1.1 = cc at hodo
  cases hodo with
  | line w x hw k hdom => rw [hcC] at hC; simp at hC
  | unit z x U k hU hdom htrans => rw [hcC] at hC; simp at hC
  | @decompose q hq S U hs k hU hsub hcells hfoot hcentroid hdom hvalue hcompat hslope =>
    exact ⟨q, hq, rfl, hU⟩

/-- **`maximality_fform`, canonical instance (c > 1):** all its hypotheses hold for Trellis's
canonical data, discharged by `BandTileSimultaneousInduction` (lattice tile),
`tileOdometer_domain`, `BandTileTopologyApplication` (exact tiling) and
`BandPeriodicSuperharmonicity` (superharmonic representative). -/
theorem canonical_maximality_instance (C : BandCircle) (hC : 1 < C.1.1.1) :
    ∃ (T : ProtoTile) (h : PartialOdometer) (g : IntegerLatticeFunction),
      BandPrototile C.1.1 T ∧ LatticeTile T ∧ TileOdometer C.1.1 T h ∧
      (h.domain : Set GaussianInt) = FootprintVertices T ∧
      GlobalOdometerExtends g h ∧
      ExactTileTiling (RegularTileFamily T (TilingLattice C)) ∧
      IntegerSuperharmonicRepresentative (CircleMatrix C) g ∧
      (∀ v, v ∈ TilingLattice C → ∃ a : GaussianInt,
        Matrix.mulVec (CircleMatrix C) ![(v.re : ℝ), (v.im : ℝ)] =
          ![(a.re : ℝ), (a.im : ℝ)] ∧
        ∀ x, g (x + v) = g x + x.re * a.re + x.im * a.im + g v) ∧
      WeakCocycle C g ∧
      ∀ f : IntegerLatticeFunction, (∀ x, g x ≤ f x) →
        (∀ x, FourNeighborLaplacian f x ≤ 1) → BoundedDifference f g := by
  obtain ⟨T, h, g, hT, hodo, hext, hcoc, hrem⟩ := BandPeriodicOdometer C
  obtain ⟨q, hq, hq0, hqT⟩ := canonical_decomposes C hC T h hodo
  have hlat := (BandTileSimultaneousInduction q hq T hqT).1
  have htile := (BandTileTopologyApplication C q hq hq0 T hqT).1
  have hdom := tileOdometer_domain hodo
  have hrep := BandPeriodicSuperharmonicity C T h g hT hodo hext hcoc hrem
  exact ⟨T, h, g, hT, hlat, hodo, hdom, hext, htile, hrep, hcoc,
    weakCocycle_of_cocycle C g hcoc,
    maximality_fform C T h g hT hlat hodo hdom hext htile hrep hcoc⟩

/-- **`lower_bound_transfer_all`, canonical instance (c > 1):** its hypotheses hold with `g₁` the
canonical `g`, so the transfer theorem is not vacuous. -/
theorem canonical_transfer_instance (C : BandCircle) (hC : 1 < C.1.1.1) :
    ∃ (T₁ : ProtoTile) (h₁ : PartialOdometer) (g₁ : IntegerLatticeFunction),
      TileOdometer C.1.1 T₁ h₁ ∧
      (h₁.domain : Set GaussianInt) = FootprintVertices T₁ ∧
      ExactTileTiling (RegularTileFamily T₁ (TilingLattice C)) ∧
      GlobalOdometerExtends g₁ h₁ ∧ WeakCocycle C g₁ := by
  obtain ⟨T, h, g, -, -, hodo, hdom, hext, htile, -, -, hw, -⟩ :=
    canonical_maximality_instance C hC
  exact ⟨T, h, g, hodo, hdom, htile, hext, hw⟩

end L8Bridge
