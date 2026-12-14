import TrellisBridge.Bridge
import TrellisBridge.Unique
import Tablet.BandOdometerInteriorTable
import Tablet.P4339_T1_PrecursorSupportGeometry
import Tablet.P4194_T1_DiamondBoundaryLedger
import Tablet.P4194_T1_DiamondVertexIncidence
import Tablet.LatticeTileGridStructure

/-!
# L8 bridge: interior points of a band tile meet at most four subtile boundaries

USES row 12 (Lemma 10.3 lower bound) is stated for every `k ≥ 2`; Trellis's
`BandOdometerInteriorTable` gives the values for `k ∈ {2,3,4}` and otherwise a descent
alternative. Here we prove `k ≤ 4` at every interior footprint vertex of every proper band tile,
so the table covers every `k ≥ 2` and `interior_lower_bound_all` holds with no restriction on `k`.

Route (`P4120_T1_RootNormalization` splits into three regimes, preserving `k`):
* Ford root: `k = FordBoundaryMultiplicity`, a filter of `Fin 4` (`P4120_T1_FordGeometry`).
* Diamond root: `P4194_T1_DiamondBoundaryLedger` pins `k` except on the row `im = m`, and there
  the incident cells lie in `DiamondCellDomain m`, which forces `|re| ≤ m - 1`.
* Ordered general: `P4120_T1_GeneralDescent` gives `k ∈ {2,3,4}` or `x` interior to one parent
  `cert.P i s`; then all four cells at `x` lie in `cert.P i s`, every parent whose boundary
  contains `x` owns one of those cells, and the disjointness clause of
  `P4339_T1_PrecursorSupportGeometry` leaves at most the partner `(0, !s)`, so `k ≤ 1`.
  The layout certificate is obtained exactly as in Trellis's own proof of
  `BandOdometerInteriorTable` (`BandOrderedGeneralLayout` + `BandTileSimultaneousInduction`).
-/

namespace L8Bridge

/-- Planar lemma, footprint side: a footprint vertex of a nonempty tile has an incident cell in it. -/
theorem footprint_incident_cell (U : ProtoTile) (hne : U.cells.Nonempty) (x : GaussianInt)
    (hx : x ∈ FootprintVertices U) :
    ∃ j : Fin 4, LatticeVertexIncidentCell x j ∈ U.cells := by
  rw [FootprintVertices, if_pos hne] at hx
  rcases hx with ⟨y, hy, rfl | rfl | rfl | rfl⟩
  · exact ⟨0, by simpa [LatticeVertexIncidentCell] using hy⟩
  · exact ⟨1, by simpa [LatticeVertexIncidentCell] using hy⟩
  · exact ⟨3, by simpa [LatticeVertexIncidentCell] using hy⟩
  · refine ⟨2, ?_⟩
    simpa [LatticeVertexIncidentCell, sub_eq_add_neg,
      add_assoc, add_comm, add_left_comm] using hy

/-- Planar lemma, boundary side: a boundary vertex of a nonempty tile has an incident cell in it. -/
theorem boundary_incident_cell (U : ProtoTile) (hne : U.cells.Nonempty) (x : GaussianInt)
    (hB : x ∈ BoundaryFootprintVertices U) :
    ∃ j : Fin 4, LatticeVertexIncidentCell x j ∈ U.cells := by
  simp only [BoundaryFootprintVertices, if_pos hne, Set.mem_ofPred_eq] at hB
  obtain ⟨e, ⟨z, ⟨rfl, hs⟩ | ⟨rfl, hs⟩⟩, hxe⟩ := hB
  · simp only [Finset.mem_insert, Finset.mem_singleton] at hxe
    rcases hxe with rfl | rfl
    · rcases hs with ⟨h, _⟩ | ⟨_, h⟩
      · exact ⟨0, by simpa [LatticeVertexIncidentCell] using h⟩
      · exact ⟨3, by simpa [LatticeVertexIncidentCell] using h⟩
    · rcases hs with ⟨h, _⟩ | ⟨_, h⟩
      · exact ⟨1, by simpa [LatticeVertexIncidentCell] using h⟩
      · refine ⟨2, ?_⟩
        have e : z + 1 - 1 - (⟨0, 1⟩ : GaussianInt) = z - ⟨0, 1⟩ := by ring
        simpa [LatticeVertexIncidentCell, e] using h
  · simp only [Finset.mem_insert, Finset.mem_singleton] at hxe
    rcases hxe with rfl | rfl
    · rcases hs with ⟨h, _⟩ | ⟨_, h⟩
      · exact ⟨0, by simpa [LatticeVertexIncidentCell] using h⟩
      · exact ⟨1, by simpa [LatticeVertexIncidentCell] using h⟩
    · rcases hs with ⟨h, _⟩ | ⟨_, h⟩
      · exact ⟨3, by simpa [LatticeVertexIncidentCell] using h⟩
      · refine ⟨2, ?_⟩
        have e : z + (⟨0, 1⟩ : GaussianInt) - 1 - ⟨0, 1⟩ = z - 1 := by ring
        simpa [LatticeVertexIncidentCell, e] using h

/-- Planar lemma: a footprint vertex not on the tile boundary has all four incident cells in the
tile (via `P3161_T2_IncidentBoundary`). -/
theorem interior_all_incident (U : ProtoTile) (x : GaussianInt)
    (hx : x ∈ FootprintVertices U) (hxb : x ∉ BoundaryFootprintVertices U) :
    ∀ j : Fin 4, LatticeVertexIncidentCell x j ∈ U.cells := by
  have hne : U.cells.Nonempty := by
    by_contra hn
    simp only [FootprintVertices, if_neg hn, Set.mem_singleton_iff] at hx
    exact hxb (by simp [BoundaryFootprintVertices, hn, hx])
  intro j
  by_contra hj
  exact hxb (P3161_T2_IncidentBoundary U x (footprint_incident_cell U hne x hx) ⟨j, hj⟩)

/-- Every cell of `DiamondCellDomain m` has real part in `[-m, m-1]`. -/
theorem diamond_cell_re (m : Nat) (c : GaussianInt) (hc : c ∈ DiamondCellDomain m) :
    -(m : Int) ≤ c.re ∧ c.re ≤ (m : Int) - 1 := by
  simp only [DiamondCellDomain, Finset.mem_biUnion, Finset.mem_range,
    Finset.mem_image] at hc
  obtain ⟨y, hy, j, hj, rfl⟩ := hc
  have hr : Nat.min (y + 1) (2 * m - y) ≤ m := by
    rcases Nat.lt_or_ge y m with h | h
    · exact (Nat.min_le_left _ _).trans (by omega)
    · exact (Nat.min_le_right _ _).trans (by omega)
  simp only
  omega

/-! ## Ordered general regime -/

/-- If `x` is interior to one parent `cert.P i s`, at most one parent has `x` on its boundary. -/
theorem general_descent_count_le_one
    (C : BandCircle) (q : Fin 4 → CircleCoordinates)
    (cfg : BandOrderedGeneralConfiguration q) (T : ProtoTile)
    (cert : BandOrderedGeneralLayoutCertificate q cfg C T)
    (x : GaussianInt) (i : Fin 3) (s : Bool)
    (hf : x ∈ FootprintVertices (cert.P i s))
    (hb : x ∉ BoundaryFootprintVertices (cert.P i s)) :
    Nat.card {a : Fin 3 × Bool // x ∈ BoundaryFootprintVertices (cert.P a.1 a.2)} ≤ 1 := by
  classical
  have hall := interior_all_incident _ x hf hb
  have disj := (P4339_T1_PrecursorSupportGeometry C q cfg T cert).2.2.2.2.2.2.2
  have key : ∀ a : {a : Fin 3 × Bool // x ∈ BoundaryFootprintVertices (cert.P a.1 a.2)},
      a.1 = (0, !s) := by
    rintro ⟨⟨j, t⟩, hB⟩
    have hne := (LatticeTileGridStructure _ (cert.parent_lattice j t)).1.1
    obtain ⟨c, hc⟩ := boundary_incident_cell _ hne x hB
    by_cases hji : (i, s) = (j, t)
    · simp only [Prod.mk.injEq] at hji
      obtain ⟨rfl, rfl⟩ := hji
      exact absurd hB hb
    · by_cases h0 : i = 0 ∧ j = 0
      · obtain ⟨rfl, rfl⟩ := h0
        have hts : t ≠ s := fun h => hji (by rw [h])
        cases s <;> cases t <;> simp_all
      · exact absurd ((Finset.disjoint_left.mp (disj i s j t hji h0)) (hall c) hc) id
  refine (Nat.card_le_card_of_injective (fun _ => ()) ?_).trans (by simp)
  intro a b _
  exact Subtype.ext ((key a).trans (key b).symm)

/-- Ordered general regime: `k ≤ 4` (normalized data, as produced by `P4120_T1_RootNormalization`). -/
theorem general_count_le_four
    (q : Fin 4 → CircleCoordinates) (hq : ProperBandQuadruple q)
    (cfg : BandOrderedGeneralConfiguration q)
    (T : ProtoTile) (S : Fin 3 → Bool → ProtoTile)
    (hT : BandPrototile (q 0) T)
    (hS : ∀ i s, BandSubtileOccurrence q T i s (S i s))
    (x : GaussianInt)
    (hx : x ∈ FootprintVertices T) (hxb : x ∉ BoundaryFootprintVertices T) :
    Nat.card {a : Fin 3 × Bool // x ∈ BoundaryFootprintVertices (S a.1 a.2)} ≤ 4 := by
  classical
  have hpos := (ProperBandCurvatureStructure q hq).1
  let C : BandCircle :=
    ⟨⟨q 0, ⟨Or.inl hpos, ⟨q, hq.1, ⟨0, rfl⟩⟩⟩⟩, hpos⟩
  -- the layout certificate, discharged as in Trellis's proof of `BandOdometerInteriorTable`
  have layout : Nonempty (BandOrderedGeneralLayoutCertificate q cfg C T) := by
    apply BandOrderedGeneralLayout q cfg C rfl T hT
    · intro q' T' S' hq' hT' hocc hcells _
      have hI := BandTileSimultaneousInduction q' hq' T' hT'
      exact ⟨hI.1, hI.2.1, hI.2.2.1 S' hocc hcells⟩
    · intro D U hU _
      cases hU with
      | line w z hw =>
          intro p
          simp [TileRealization, TileCentroid]
      | unit z a anchor =>
          intro p
          have hc : TileCentroid (⟨{a}, anchor⟩ : ProtoTile) =
              (((a.re : Int) : Real) + (1 / 2 : Real),
                ((a.im : Int) : Real) + (1 / 2 : Real)) := by
            simp [TileCentroid]
          rw [hc]
          rcases p with ⟨px, py⟩
          simp only [TileRealization, Finset.mem_singleton, Set.mem_iUnion]
          simp only [ClosedSquareRealization, Set.mem_Icc, Prod.le_def]
          constructor
          · rintro ⟨b, rfl, hlo, hhi⟩
            refine ⟨b, rfl, ?_, ?_⟩ <;> constructor <;>
              linarith [hlo.1, hlo.2, hhi.1, hhi.2]
          · rintro ⟨b, rfl, hlo, hhi⟩
            refine ⟨b, rfl, ?_, ?_⟩ <;> constructor <;>
              linarith [hlo.1, hlo.2, hhi.1, hhi.2]
      | @decompose q' hq' S' U' hS hcells hfoot hcent =>
          exact (BandTileSimultaneousInduction q' hq' U
            (.decompose hq' hS hcells hfoot hcent)).2.2.2.1
    · intro q' T' U hq' hT' _ hlarge i hU hcentU
      exact (BandTileSimultaneousInduction q' hq' T' hT').2.2.2.2.2.1
        hlarge i U hU hcentU
    · intro q' T' U V hq' hT' _ i hU hV hcentU hcentV
      exact (BandTileSimultaneousInduction q' hq' T' hT').2.2.2.2.2.2.1
        i U V hU hV hcentU hcentV
  obtain ⟨cert⟩ := layout
  -- the given occurrences have the observables of the certificate's parents
  have obs : ∀ a : Fin 3 × Bool,
      BoundaryFootprintVertices (S a.1 a.2) = BoundaryFootprintVertices (cert.P a.1 a.2) := by
    rintro ⟨i, s⟩
    have hc : TileCentroid (S i s) = TileCentroid (cert.P i s) :=
      sub_left_injective ((hS i s).2.2.trans (cert.outer_occurrence i s).2.2.symm)
    obtain ⟨hcell, hanchor⟩ := BandPrototileCentroidUnique
      (q i.succ) (S i s) (cert.P i s) (hS i s).1 (cert.outer_occurrence i s).1 hc
    exact (ProtoTileObservableExtensionality _ _ hcell hanchor).2.1
  have hcount :
      Nat.card {a : Fin 3 × Bool // x ∈ BoundaryFootprintVertices (S a.1 a.2)} =
      Nat.card {a : Fin 3 × Bool // x ∈ BoundaryFootprintVertices (cert.P a.1 a.2)} := by
    have hp : (fun a : Fin 3 × Bool => x ∈ BoundaryFootprintVertices (S a.1 a.2)) =
        (fun a : Fin 3 × Bool => x ∈ BoundaryFootprintVertices (cert.P a.1 a.2)) := by
      funext a
      rw [obs a]
    change Nat.card (Subtype _) = Nat.card (Subtype _)
    rw [hp]
  rw [hcount]
  have descent := P4120_T1_GeneralDescent q cfg C T cert x hx hxb
  dsimp only at descent
  rcases descent with hk | ⟨i, s, _, hf, hb⟩
  · omega
  · exact (general_descent_count_le_one C q cfg T cert x i s hf hb).trans (by norm_num)

/-! ## Diamond regime -/

/-- Diamond regime: `k ≤ 4`, from `P4194_T1_DiamondBoundaryLedger` and `diamond_cell_re`. -/
theorem diamond_count_le_four (K : DiamondParameter) (hK : 1 < K.1)
    (T : ProtoTile) (S : Fin 3 → Bool → ProtoTile) (u : GaussianInt)
    (hcells : T.cells = (TileTranslation (DiamondTile K.1) u).cells)
    (hanchor : T.cells = ∅ → T.anchor = (TileTranslation (DiamondTile K.1) u).anchor)
    (hS : ∀ i s, BandSubtileOccurrence (DiamondRecursiveQuadruple K) T i s (S i s))
    (x : GaussianInt) (hx : x ∈ FootprintVertices T)
    (hxb : x ∉ BoundaryFootprintVertices T) :
    Nat.card {a : Fin 3 × Bool // x ∈ BoundaryFootprintVertices (S a.1 a.2)} ≤ 4 := by
  classical
  obtain ⟨y, hy⟩ : ∃ y : GaussianInt, y = x - u := ⟨_, rfl⟩
  have translated_mem (A : Set GaussianInt) :
      x ∈ GaussianTranslation u '' A ↔ y ∈ A := by
    constructor
    · rintro ⟨z, hz, heq⟩
      have hyz : y = z := by rw [hy, ← heq]; simp [GaussianTranslation]
      simpa [hyz] using hz
    · intro h
      exact ⟨y, h, by rw [hy]; simp [GaussianTranslation]⟩
  have rootObs := ProtoTileObservableExtensionality T
    (TileTranslation (DiamondTile K.1) u) hcells hanchor
  have hyFoot : y ∈ FootprintVertices (DiamondTile K.1) := by
    apply (translated_mem _).mp
    rw [← (TileTranslationFormulas (DiamondTile K.1) u).2.2.2.2.2.1, ← rootObs.1]
    exact hx
  have hyNo : y ∉ BoundaryFootprintVertices (DiamondTile K.1) := by
    intro hyb
    apply hxb
    rw [rootObs.2.1, (TileTranslationFormulas (DiamondTile K.1) u).2.2.2.2.2.2.2.1]
    exact (translated_mem _).mpr hyb
  have incidence := P4194_T1_DiamondVertexIncidence K.1 K.2 y
  have rootCells : ∀ j : Fin 4, LatticeVertexIncidentCell y j ∈ DiamondCellDomain K.1 := by
    intro j
    by_contra hj
    exact hyNo (incidence.2.mpr ⟨incidence.1.mp hyFoot, j, hj⟩)
  obtain ⟨_, C, hCocc, _, h00, h01, h10, h11, h2f, h2t⟩ :=
    DiamondTileRecursiveIdentification K
  have childBd (i : Fin 3) (s : Bool) :
      x ∈ BoundaryFootprintVertices (S i s) ↔ y ∈ BoundaryFootprintVertices (C i s) := by
    have hc := (BandSubtileOccurrenceTranslation
      (DiamondRecursiveQuadruple K) (DiamondTile K.1) (C i s) i s u).mp (hCocc i s)
    have hcent : TileCentroid (S i s) = TileCentroid (TileTranslation (C i s) u) := by
      have hoff := (hS i s).2.2.trans hc.2.2.symm
      calc
        TileCentroid (S i s) =
            (TileCentroid (S i s) - TileCentroid T) + TileCentroid T := by abel
        _ = (TileCentroid (TileTranslation (C i s) u) -
              TileCentroid (TileTranslation (DiamondTile K.1) u)) +
              TileCentroid (TileTranslation (DiamondTile K.1) u) := by
          rw [hoff, rootObs.2.2.2.2]
        _ = TileCentroid (TileTranslation (C i s) u) := by abel
    obtain ⟨heq, ha⟩ := BandPrototileCentroidUnique
      ((DiamondRecursiveQuadruple K) i.succ) (S i s)
      (TileTranslation (C i s) u) (hS i s).1 hc.1 hcent
    rw [(ProtoTileObservableExtensionality _ _ heq ha).2.1,
      (TileTranslationFormulas (C i s) u).2.2.2.2.2.2.2.1]
    exact translated_mem _
  have hcount :
      Nat.card {a : Fin 3 × Bool // x ∈ BoundaryFootprintVertices (S a.1 a.2)} =
      Nat.card {a : Fin 3 × Bool // y ∈ BoundaryFootprintVertices (C a.1 a.2)} :=
    Nat.card_congr (Equiv.subtypeEquivRight (fun a => childBd a.1 a.2))
  have L := P4194_T1_DiamondBoundaryLedger K.1 hK C h00 h01 h10 h11 h2f h2t y rootCells
  dsimp only at L
  obtain ⟨htwo, -, hfour, hoff, hzero, -⟩ := L
  rw [hcount]
  have hb0 := diamond_cell_re K.1 _ (rootCells 0)
  have hb1 := diamond_cell_re K.1 _ (rootCells 1)
  simp only [LatticeVertexIncidentCell, Matrix.cons_val_zero, Matrix.cons_val_one,
    Zsqrtd.re_sub, Zsqrtd.re_one] at hb0 hb1
  by_contra hk
  by_cases him : y.im = (K.1 : Int)
  · have hcases : (y.re = (K.1 : Int) - 2 ∨ y.re = -((K.1 : Int) - 2)) ∨
        (y.re = (K.1 : Int) - 1 ∨ y.re = -((K.1 : Int) - 1)) ∨
        (-((K.1 : Int) - 3) ≤ y.re ∧ y.re ≤ (K.1 : Int) - 3) := by omega
    rcases hcases with h2 | h4 | h0
    · have := htwo.mpr ⟨him, h2⟩; omega
    · have := hfour.mpr ⟨him, h4⟩; omega
    · have := (hzero him).mpr h0; omega
  · have := hoff him; omega

/-! ## All regimes -/

/-- **k ≤ 4 at every interior point of every proper band tile.** -/
theorem interior_count_le_four
    (q : Fin 4 → CircleCoordinates) (hq : ProperBandQuadruple q)
    (T : ProtoTile) (S : Fin 3 → Bool → ProtoTile)
    (h : PartialOdometer) (g : IntegerLatticeFunction)
    (hT : BandPrototile (q 0) T) (hodo : TileOdometer (q 0) T h)
    (hext : GlobalOdometerExtends g h)
    (hS : ∀ i s, BandSubtileOccurrence q T i s (S i s))
    (hcells : ∀ x, x ∈ T.cells ↔ ∃ i s, x ∈ (S i s).cells)
    (x : GaussianInt)
    (hx : x ∈ FootprintVertices T) (hxb : x ∉ BoundaryFootprintVertices T) :
    Nat.card {a : Fin 3 × Bool // x ∈ BoundaryFootprintVertices (S a.1 a.2)} ≤ 4 := by
  classical
  obtain ⟨qn, Tn, Sn, hn, gn, xn, e, hqn, hTn, hodon, hextn,
      hSn, hcellsn, hxn, hxbn, -, hcountn, -, -, regimes⟩ :=
    P4120_T1_RootNormalization q hq T S h g hT hodo hext hS hcells x hx hxb
  rw [← hcountn]
  rcases regimes with ⟨P, hP, hqP⟩ | ⟨K, hK, hqK⟩ | ⟨⟨cfg⟩⟩
  · subst qn
    obtain ⟨f, hfodo, _, hfvalue⟩ := FordTileOdometerRestriction P
    obtain ⟨u, hu, ha, -⟩ :=
      P4120_T1_AffineComparison ((FordRecursiveQuadruple P) 0)
        Tn (FordTile P.q) hn f gn (FordOdometer P)
        (ProperBandCurvatureStructure _ hqn).1 hodon hfodo hextn hfvalue
        xn hxn hxbn
    have geometry := P4120_T1_FordGeometry P hP Tn Sn u hu ha hSn xn hxn hxbn
    dsimp only at geometry
    rw [geometry.2.1, FordBoundaryMultiplicity]
    exact (Finset.card_filter_le _ _).trans (by simp)
  · subst qn
    obtain ⟨f, hfodo, _, _, _, hfvalue, _⟩ := DiamondTileOdometerRestriction K
    obtain ⟨u, hu, ha, -⟩ :=
      P4120_T1_AffineComparison ((DiamondRecursiveQuadruple K) 0)
        Tn (DiamondTile K.1) hn f gn (DiamondOdometer K)
        (ProperBandCurvatureStructure _ hqn).1 hodon hfodo hextn hfvalue
        xn hxn hxbn
    exact diamond_count_le_four K hK Tn Sn u hu ha hSn xn hxn hxbn
  · exact general_count_le_four qn hqn cfg Tn Sn hTn hSn xn hxn hxbn

/-- **USES row 12 for every k ≥ 2** (Lemma 10.3 lower bound, no restriction on k). -/
theorem interior_lower_bound_all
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
    2 ≤ k →
      (3 : ℤ) - k - (if GaussianRealPoint x = TileCentroid T then 1 else 0) ≤
        FourNeighborLaplacian g x := by
  intro k hk
  have h4 := interior_count_le_four q hq T S h g hT hodo hext hS hcells x hx hxb
  exact interior_lower_bound q hq T S h hs g hT hodo hext hS hcells hsub hrest x hx hxb
    (by omega)

/-- **Row 12 for our g, every k ≥ 2, c > 1.** As `lower_bound_transfer` (Unique.lean), with the
`k ∈ {2,3,4}` hypothesis replaced by `2 ≤ k` via `interior_count_le_four`. -/
theorem lower_bound_transfer_all (C : BandCircle) (hC : 1 < C.1.1.1)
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
        2 ≤ k →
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
    exact interior_lower_bound_all q hq T S h hs g hU
      (TileOdometer.decompose hq hU hsub hcells hfoot hcentroid hdom hvalue hcompat hslope)
      ⟨cg, hcg⟩ hS hcells hsub hrest x hx hxb hk

end L8Bridge
