import TrellisBridge.Canonical

/-!
# L8 bridge: rows 12 and 13 for an arbitrary tile odometer (our g_C)

Referee R29 (docs/referee_30.md, sec. 3.5) noted that the transfer theorems
(`lap_eq_canonical`, `lower_bound_transfer(_all)`) state the bounds at points of a canonical tile
`T + u`, not at our tile `T₁` with our subtiles. This file takes the direct route (R29's fix (ii)):
the hypothesis-form theorems apply to *any* `TileOdometer` `(T₁, h₁)` of `C` and any `g₁` extending
it, with `T₁`'s own decomposition data. No cocycle, domain or tiling hypothesis is needed for row 12;
row 13 needs only the weak Λ_C-cocycle (the strong form holds for `g₁ - g₁ 0`).

The premise "our recursive odometer `h_0` is a `TileOdometer` of `C`" is not proved here; it is
checked to c = 1500 (TRELLIS_CHECK sec. 6, item 4).
-/

namespace L8Bridge

/-- **Row 12 for any tile odometer, every k ≥ 2.** If `(T₁, h₁)` is a `TileOdometer` of the band
circle `C` and `g₁` extends `h₁`, then either `h₁` is a decomposition of `T₁` into the six
occurrences `S i s` (with sub-odometers `hs i s`, all extended by `g₁`) and
`Δ g₁(x) ≥ 3 - k - 1[x = centroid T₁]` at every interior footprint vertex `x` of `T₁` with `k ≥ 2`,
`k` counted on these `S i s`; or `c ≤ 1` and `T₁` has no interior footprint vertex. -/
theorem own_interior_lower_bound (C : BandCircle)
    (T₁ : ProtoTile) (h₁ : PartialOdometer) (g₁ : IntegerLatticeFunction)
    (hodo : TileOdometer C.1.1 T₁ h₁) (hext : GlobalOdometerExtends g₁ h₁) :
    (∃ (q : Fin 4 → CircleCoordinates) (S : Fin 3 → Bool → ProtoTile)
        (hs : Fin 3 → Bool → PartialOdometer),
        ProperBandQuadruple q ∧ q 0 = C.1.1 ∧
        (∀ i s, BandSubtileOccurrence q T₁ i s (S i s)) ∧
        (∀ x, x ∈ T₁.cells ↔ ∃ i s, x ∈ (S i s).cells) ∧
        (∀ i s, TileOdometer (q i.succ) (S i s) (hs i s)) ∧
        (∀ i s, GlobalOdometerExtends g₁ (hs i s)) ∧
        ∀ x, x ∈ FootprintVertices T₁ → x ∉ BoundaryFootprintVertices T₁ →
          let k := Nat.card {is : Fin 3 × Bool //
            x ∈ BoundaryFootprintVertices (S is.1 is.2)}
          2 ≤ k →
            (3 : ℤ) - k - (if GaussianRealPoint x = TileCentroid T₁ then 1 else 0) ≤
              FourNeighborLaplacian g₁ x) ∨
      (C.1.1.1 ≤ 1 ∧ ∀ x, x ∈ FootprintVertices T₁ → x ∈ BoundaryFootprintVertices T₁) := by
  obtain ⟨cg, hcg⟩ := hext
  generalize hcC : C.1.1 = cc at hodo
  cases hodo with
  | line w x hw k hdom =>
    right
    refine ⟨by simp, fun y hy => ?_⟩
    simp only [FootprintVertices, Finset.not_nonempty_empty, if_false] at hy
    simp [BoundaryFootprintVertices, hy]
  | unit z x U k hU hdom htrans =>
    right
    refine ⟨by simp, no_interior_of_card_le_one T₁ ?_⟩
    intro a ha b hb
    rw [hU, Finset.mem_singleton] at ha hb
    rw [ha, hb]
  | @decompose q hq S U hs k hU hsub hcells hfoot hcentroid hdom hvalue hcompat hslope =>
    left
    have hS : ∀ i s, BandSubtileOccurrence q T₁ i s (S i s) := fun i s =>
      ⟨TileOdometerBandPrototile _ _ _ (hsub i s), hfoot i s, hcentroid i s⟩
    have hrest : ∀ i s, GlobalOdometerExtends g₁ (hs i s) := fun i s =>
      ⟨cg, fun x hx => by rw [hcg x ((hdom x).2 ⟨i, s, hx⟩), hvalue i s x hx]⟩
    refine ⟨q, S, hs, hq, rfl, hS, hcells, hsub, hrest, fun x hx hxb => ?_⟩
    exact interior_lower_bound_all q hq T₁ S h₁ hs g₁ hU
      (TileOdometer.decompose hq hU hsub hcells hfoot hcentroid hdom hvalue hcompat hslope)
      ⟨cg, hcg⟩ hS hcells hsub hrest x hx hxb

/-- Normalising by a constant turns a weak cocycle into Trellis's strong cocycle. -/
theorem strong_cocycle_of_weak (C : BandCircle) (g : IntegerLatticeFunction)
    (hc : WeakCocycle C g) :
    ∀ v, v ∈ TilingLattice C → ∃ a : GaussianInt,
      Matrix.mulVec (CircleMatrix C) ![(v.re : ℝ), (v.im : ℝ)] = ![(a.re : ℝ), (a.im : ℝ)] ∧
      ∀ x, (fun y => g y - g 0) (x + v) =
        (fun y => g y - g 0) x + x.re * a.re + x.im * a.im + (fun y => g y - g 0) v := by
  intro v hv
  obtain ⟨a, ha, K, hK⟩ := hc v hv
  refine ⟨a, ha, fun x => ?_⟩
  have h0 := hK 0
  have r0 : (0 : GaussianInt).re = 0 := rfl
  have i0 : (0 : GaussianInt).im = 0 := rfl
  simp only [zero_add] at h0
  simp only [hK x, h0, r0, i0]
  ring

/-- **Row 13 for any tile odometer.** If `(T₁, h₁)` is a `TileOdometer` of `C`, `g₁` extends `h₁` and
satisfies the weak Λ_C-cocycle, then `Δ g₁ = 1` at every boundary footprint vertex of every
translate `T₁ + v`, `v ∈ Λ_C` (the web of our own tiling). -/
theorem own_web_lap_eq_one (C : BandCircle)
    (T₁ : ProtoTile) (h₁ : PartialOdometer) (g₁ : IntegerLatticeFunction)
    (hodo : TileOdometer C.1.1 T₁ h₁) (hext : GlobalOdometerExtends g₁ h₁)
    (hc : WeakCocycle C g₁) :
    ∀ x, (∃ v, v ∈ TilingLattice C ∧ x ∈ BoundaryFootprintVertices (TileTranslation T₁ v)) →
      FourNeighborLaplacian g₁ x = 1 := by
  intro x hx
  obtain ⟨cg, hcg⟩ := hext
  have hext' : GlobalOdometerExtends (fun y => g₁ y - g₁ 0) h₁ :=
    ⟨cg - g₁ 0, fun y hy => by simp only [hcg y hy]; ring⟩
  have hlap : FourNeighborLaplacian (fun y => g₁ y - g₁ 0) x = FourNeighborLaplacian g₁ x := by
    simp only [FourNeighborLaplacian]; ring
  rw [← hlap]
  exact web_lap_eq_one C T₁ h₁ _ (TileOdometerBandPrototile _ _ _ hodo) hodo hext'
    (strong_cocycle_of_weak C g₁ hc) x hx

end L8Bridge
