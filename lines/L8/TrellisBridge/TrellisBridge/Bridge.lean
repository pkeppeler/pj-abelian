import Tablet.SufficientBoundedMaximality
import Tablet.FordExceptionalMaximality
import Tablet.FordLaplacianTable
import Tablet.DiamondExceptionalMaximality
import Tablet.DiamondLaplacianTable
import Tablet.PeriodicBoundaryWebLaplacian
import Tablet.BandPeriodicOdometer
import Tablet.BandOdometerInteriorTable
import Tablet.BandOdometerMaximality
import Tablet.BandOdometerTheorem

/-!
# L8 bridge: the forms our chain uses, stated in Trellis's definitions and proved from Trellis nodes

Trellis = wpegden/superharmonic @ 45094b210503f117502dec51caf737e96da221f8 (Lean v4.33.0). Nothing here is
copied from Trellis: every proof below only *applies* Trellis theorems (named in each docstring).
Paper references are to LPS Annals, arXiv:1309.3267v4; "USES row n" is lines/L23/USES.md.

Checked locally only (see ../TRELLIS_CHECK.md); not in lines/L8's default build or CI.
-/

namespace L8Bridge

/-! ## Prop. 4.3, f-form (Ford and Diamond)

Our form: if `f ≥ g` and `Δ f ≤ 1` then `f - g` is bounded, for the Ford odometer `g_{p,q}` (and the Diamond
odometer). Trellis states the rigidity form (`FordExceptionalMaximality`, `DiamondExceptionalMaximality`); we
compose it with `SufficientBoundedMaximality`, taking the two Laplacian periods from `FordLaplacianTable`
(`(0,q)`, `(q,q₁)`, determinant `-q² ≠ 0`) and `DiamondLaplacianTable` (`(0,2k)`, `(k+1,k)`, determinant
`-2k(k+1) ≠ 0`). -/

/-- Prop. 4.3 in the f-form, Ford circles: from `FordExceptionalMaximality`, `FordLaplacianTable`,
`SufficientBoundedMaximality`. -/
theorem ford_maximality_fform (P : FordFareyParameter) :
    ∀ f : IntegerLatticeFunction, (∀ x, FordOdometer P x ≤ f x) →
      (∀ x, FourNeighborLaplacian f x ≤ 1) → BoundedDifference f (FordOdometer P) := by
  obtain ⟨hlap, -, hrig⟩ := FordExceptionalMaximality P
  have ht := (FordLaplacianTable P).1
  have hq : (0 : ℤ) < (P.q : ℤ) := by exact_mod_cast P.q_pos
  refine SufficientBoundedMaximality (FordOdometer P) hlap
    ⟨⟨0, (P.q : ℤ)⟩, ⟨(P.q : ℤ), (P.q₁ : ℤ)⟩, ?_, fun x => (ht x).1.symm,
      fun x => (ht x).2.symm⟩ hrig
  show (0 : ℤ) * (P.q₁ : ℤ) - (P.q : ℤ) * (P.q : ℤ) ≠ 0
  nlinarith

/-- Prop. 4.3 in the f-form, Diamond circles: from `DiamondExceptionalMaximality`, `DiamondLaplacianTable`,
`SufficientBoundedMaximality`. -/
theorem diamond_maximality_fform (K : DiamondParameter) :
    ∀ f : IntegerLatticeFunction, (∀ x, DiamondOdometer K x ≤ f x) →
      (∀ x, FourNeighborLaplacian f x ≤ 1) → BoundedDifference f (DiamondOdometer K) := by
  obtain ⟨hlap, -, hrig⟩ := DiamondExceptionalMaximality K
  have ht := (DiamondLaplacianTable K).1
  have hk : (0 : ℤ) < (K.1 : ℤ) := by exact_mod_cast K.2
  refine SufficientBoundedMaximality (DiamondOdometer K) hlap
    ⟨⟨0, (2 * K.1 : ℤ)⟩, ⟨(K.1 + 1 : ℤ), (K.1 : ℤ)⟩, ?_, fun x => (ht x).1,
      fun x => (ht x).2⟩ hrig
  show (0 : ℤ) * (K.1 : ℤ) - (2 * K.1 : ℤ) * (K.1 + 1 : ℤ) ≠ 0
  nlinarith

/-! ## Remark after Lemma 10.2 (USES row 13): `Δ g = 1` (so `≥ 1`) on the web

The web is the set of boundary footprint vertices of the translates `T + v`, `v ∈ Λ_C`. -/

/-- The web value, hypothesis form (all four hypotheses are outputs of `BandPeriodicOdometer`): from
`PeriodicBoundaryWebLaplacian`. -/
theorem web_lap_eq_one (C : BandCircle)
    (T : ProtoTile) (h : PartialOdometer) (g : IntegerLatticeFunction)
    (hT : BandPrototile C.1.1 T) (hodo : TileOdometer C.1.1 T h)
    (hext : GlobalOdometerExtends g h)
    (hcocycle : ∀ v, v ∈ TilingLattice C → ∃ a : GaussianInt,
      Matrix.mulVec (CircleMatrix C) ![(v.re : ℝ), (v.im : ℝ)] =
        ![(a.re : ℝ), (a.im : ℝ)] ∧
      ∀ x, g (x + v) = g x + x.re * a.re + x.im * a.im + g v) :
    ∀ x, (∃ v, v ∈ TilingLattice C ∧ x ∈ BoundaryFootprintVertices (TileTranslation T v)) →
      FourNeighborLaplacian g x = 1 :=
  PeriodicBoundaryWebLaplacian C T h g hT hodo hext hcocycle

/-- The lower-bound form our chain cites (USES row 13: `Δ g_C ≥ 1` on the web). -/
theorem web_lap_ge_one (C : BandCircle)
    (T : ProtoTile) (h : PartialOdometer) (g : IntegerLatticeFunction)
    (hT : BandPrototile C.1.1 T) (hodo : TileOdometer C.1.1 T h)
    (hext : GlobalOdometerExtends g h)
    (hcocycle : ∀ v, v ∈ TilingLattice C → ∃ a : GaussianInt,
      Matrix.mulVec (CircleMatrix C) ![(v.re : ℝ), (v.im : ℝ)] =
        ![(a.re : ℝ), (a.im : ℝ)] ∧
      ∀ x, g (x + v) = g x + x.re * a.re + x.im * a.im + g v) :
    ∀ x, (∃ v, v ∈ TilingLattice C ∧ x ∈ BoundaryFootprintVertices (TileTranslation T v)) →
      1 ≤ FourNeighborLaplacian g x := fun x hx =>
  (web_lap_eq_one C T h g hT hodo hext hcocycle x hx).ge

/-- Existence form: every band circle has a tile odometer, extended to a Λ_C-quasi-periodic `g`, with
`Δ g = 1` on its web. From `BandPeriodicOdometer` and `PeriodicBoundaryWebLaplacian`. -/
theorem canonical_web (C : BandCircle) :
    ∃ (T : ProtoTile) (h : PartialOdometer) (g : IntegerLatticeFunction),
      BandPrototile C.1.1 T ∧ TileOdometer C.1.1 T h ∧ GlobalOdometerExtends g h ∧
      (∀ v, v ∈ TilingLattice C → ∃ a : GaussianInt,
        Matrix.mulVec (CircleMatrix C) ![(v.re : ℝ), (v.im : ℝ)] =
          ![(a.re : ℝ), (a.im : ℝ)] ∧
        ∀ x, g (x + v) = g x + x.re * a.re + x.im * a.im + g v) ∧
      ∀ x, (∃ v, v ∈ TilingLattice C ∧ x ∈ BoundaryFootprintVertices (TileTranslation T v)) →
        FourNeighborLaplacian g x = 1 := by
  obtain ⟨T, h, g, hT, hodo, hext, hcocycle, -⟩ := BandPeriodicOdometer C
  exact ⟨T, h, g, hT, hodo, hext, hcocycle,
    PeriodicBoundaryWebLaplacian C T h g hT hodo hext hcocycle⟩

/-! ## Lemma 10.3, lower bound (USES row 12), for `k ∈ {2, 3, 4}`

Our form: `Δ g_P(x) ≥ 3 - k - 1[x = cent T_P]` at points `x` of the interior of `T_P` lying on the boundaries of
`k ≥ 2` of the six labelled subtile occurrences. Trellis's `BandOdometerInteriorTable` gives exact values for
`k ∈ {2,3,4}`; each meets the bound. For `k ∉ {2,3,4}` it only says that `x` is an interior footprint vertex of
some positive-curvature occurrence; excluding `k ≥ 5` needs cell-disjointness of distinct occurrences (apart from
the paired overlap), which no Trellis node states for the six occurrences (see ../TRELLIS_CHECK.md). -/

/-- Lemma 10.3's lower bound for `k ∈ {2,3,4}`, from `BandOdometerInteriorTable`. -/
theorem interior_lower_bound
    (q : Fin 4 → CircleCoordinates) (hq : ProperBandQuadruple q)
    (T : ProtoTile) (S : Fin 3 → Bool → ProtoTile)
    (h : PartialOdometer) (hs : Fin 3 → Bool → PartialOdometer)
    (g : IntegerLatticeFunction)
    (hT : BandPrototile (q 0) T) (hodo : TileOdometer (q 0) T h)
    (hext : GlobalOdometerExtends g h)
    (hS : ∀ i s, BandSubtileOccurrence q T i s (S i s))
    (hcells : ∀ x, x ∈ T.cells ↔ ∃ i s, x ∈ (S i s).cells)
    (hsub : ∀ i s, TileOdometer (q i.succ) (S i s) (hs i s))
    (hrest : ∀ i s, GlobalOdometerExtends g (hs i s))
    (x : GaussianInt)
    (hx : x ∈ FootprintVertices T) (hxb : x ∉ BoundaryFootprintVertices T) :
    let k := Nat.card {is : Fin 3 × Bool // x ∈ BoundaryFootprintVertices (S is.1 is.2)}
    (k = 2 ∨ k = 3 ∨ k = 4) →
      (3 : ℤ) - k - (if GaussianRealPoint x = TileCentroid T then 1 else 0) ≤
        FourNeighborLaplacian g x := by
  have H := BandOdometerInteriorTable q hq T S h hs g hT hodo hext hS hcells hsub hrest x hx hxb
  intro k hk
  obtain ⟨h2, h2c, h3, h4, h4c, -⟩ := H
  rcases hk with hk | hk | hk
  · by_cases hc : GaussianRealPoint x = TileCentroid T
    · rw [if_pos hc, h2c hk hc, hk]; norm_num
    · rw [if_neg hc, h2 hk hc, hk]; norm_num
  · rw [h3 hk, hk]; split_ifs <;> norm_num
  · by_cases hc : GaussianRealPoint x = TileCentroid T
    · rw [if_pos hc, h4c hk hc, hk]; norm_num
    · rw [if_neg hc, h4 hk hc, hk]; norm_num

/-! ## Lemma 10.5 (maximality), f-form, every band circle -/

/-- Lemma 10.5, hypothesis form: from `BandOdometerMaximality` (no Prop. 4.3 Claim used). -/
theorem maximality_fform (C : BandCircle)
    (T : ProtoTile) (h : PartialOdometer) (g : IntegerLatticeFunction)
    (hT : BandPrototile C.1.1 T) (hlat : LatticeTile T)
    (hodo : TileOdometer C.1.1 T h)
    (hdom : (h.domain : Set GaussianInt) = FootprintVertices T)
    (hext : GlobalOdometerExtends g h)
    (htile : ExactTileTiling (RegularTileFamily T (TilingLattice C)))
    (hrep : IntegerSuperharmonicRepresentative (CircleMatrix C) g)
    (hcocycle : ∀ v, v ∈ TilingLattice C → ∃ a : GaussianInt,
      Matrix.mulVec (CircleMatrix C) ![(v.re : ℝ), (v.im : ℝ)] =
        ![(a.re : ℝ), (a.im : ℝ)] ∧
      ∀ x, g (x + v) = g x + x.re * a.re + x.im * a.im + g v) :
    ∀ f : IntegerLatticeFunction, (∀ x, g x ≤ f x) →
      (∀ x, FourNeighborLaplacian f x ≤ 1) → BoundedDifference f g :=
  BandOdometerMaximality C T h g hT hlat hodo hdom hext htile hrep hcocycle

/-- Lemma 10.5, existence form: every band circle has an integer superharmonic representative of `A_C`,
L_C-quasi-periodic, maximal in the f-form. From `BandOdometerTheorem`. -/
theorem canonical_maximality (C : BandCircle) :
    ∃ g : IntegerLatticeFunction,
      IntegerSuperharmonicRepresentative (CircleMatrix C) g ∧
      (∀ v, v ∈ IntegralityLattice C → ∃ a : GaussianInt,
        Matrix.mulVec (CircleMatrix C) ![(v.re : ℝ), (v.im : ℝ)] =
          ![(a.re : ℝ), (a.im : ℝ)] ∧
        ∀ x, g (x + v) = g x + x.re * a.re + x.im * a.im + g v) ∧
      ∀ f : IntegerLatticeFunction, (∀ x, g x ≤ f x) →
        (∀ x, FourNeighborLaplacian f x ≤ 1) → BoundedDifference f g :=
  BandOdometerTheorem C

end L8Bridge
