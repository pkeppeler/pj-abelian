# TRELLIS_CHECK: L8's check of the Trellis formalization of LPS Annals (arXiv:1309.3267v4)

Target: https://github.com/wpegden/superharmonic at `45094b210503f117502dec51caf737e96da221f8` (Lean
`leanprover/lean4:v4.33.0`, Mathlib `db584cd6d46c92f209a44c0f1c829460d327499d`, Apache-2.0). Cloned into a new empty
directory outside the repository (session scratchpad). No code from it is vendored here; Lean statements below are
short verbatim quotes for citation. `paper/paper.tex` of that repository (an unofficial editorial revision) is not
cited; references are to Lean nodes or arXiv v4.

## Status of the four tasks

| task | status |
|---|---|
| (1) build at the pin | **DONE.** Toolchain `leanprover/lean4:v4.33.0` from the official release (approved by the user 2026-12-14). `lake exe cache get`: Mathlib cache, 8690 files, 1 min 23 s. `lake build`: **success, 4544 jobs, 0 errors** (warnings only, e.g. unused simp arguments), wall 28 min 36 s on 4 cores (user 99 min 42 s, sys 7 min 54 s), in an isolated scratch directory outside the repository. |
| (2) `#print axioms` | **DONE.** The 5 roots (`IntegerSuperharmonicCharacterization`, `BandOdometerTheorem`, `IntegralityTiling`, `LambdaTiling`, `BandLatticeEquality`) and all 32 mapped theorem nodes named below: every one `[propext, Classical.choice, Quot.sound]`. Also every one of the 949 `theorem`/`lemma` declarations in `Tablet/`: 941 `[propext, Classical.choice, Quot.sound]`, 7 `[propext, Quot.sound]`, 1 no axioms; **0 `sorryAx`, 0 other axioms**. The README's root-axiom claim is reproduced. |
| (3) statement mapping | **DONE, by reading; reconcile items settled in sec. 6; bridge theorems in sec. 5** (verdicts below are about statements; their proofs are kernel-checked by (1)/(2)). |
| (4) CI workflow `lean-trellis.yml` | **DONE**: `.github/workflows/lean-trellis.yml` (added by the orchestrator on the integration branch, 3b2dab2, after user approval). Runs Mondays 04:41 UTC, on pushes touching `lines/L8/TrellisBridge/**`, and on demand. It checks: Trellis = 45094b2 and Mathlib = db584cd exactly, toolchains match; no escape hatch (sorry, axiom, native_decide, implemented_by, unsafe, ofReduceBool) in the bridge or in the 1232 `Tablet/*.lean`; `lake build Tablet` then the bridge; Trellis's five roots and every bridge theorem use only propext, Classical.choice, Quot.sound; every declared bridge theorem is listed in `TrellisBridge/AxiomCheck.lean`. First green run: https://github.com/pkeppeler/pj-abelian/actions/runs/49285120764 (head 3b2dab2: 4544 Tablet jobs, 42 = 42 bridge theorems). |

Static escape-hatch grep over all 1232 `Tablet/*.lean` (ours, reproducing the librarian's): 0 hits for `sorry`,
`axiom ` declarations, `native_decide`, `implemented_by`, `unsafe`, `ofReduceBool`; the 6 `extern` hits are ordinary
identifiers. All 1232 nodes are in the import closure of `Tablet.lean`'s five roots. Only the five root statements
were human-approved before proof work; intermediate nodes (and definitions such as `TileOdometer`, `BandPrototile`,
`FordOdometer`) were checked here by reading.

## Summary (details, verbatim statements and definition bodies in the sections that follow)

| our use (Annals v4) | Trellis node | verdict vs the form our chain uses | key caveat |
|---|---|---|---|
| Thm 1.1 | `IntegerSuperharmonicCharacterization` | EXACT | growth two-sided o(\|x\|²); B includes the 2ℤ[i]-periodic band family |
| Thm 1.2 | `BandOdometerTheorem` | EXACT | existential g; link to our g_C via `BandPeriodicOdometer` + `TileOdometerTranslationUniqueness` |
| Thm 1.3 / 7.4 | `IntegralityTiling`, `LambdaTiling`, `BandTileTopologyApplication` | EXACT | neighbours share an edge (`TileBordering`); "no vertex in 4 tiles" only as a composite of two nodes |
| Thm 10.6 | `BandLatticeEquality` | EXACT | |
| Lemma 10.5 | `BandOdometerMaximality` | EXACT, all circles | hypotheses discharged for the canonical g; proof does not use the Prop. 4.3 Claim |
| Prop. 4.3 | `FordExceptionalMaximality`, `DiamondExceptionalMaximality` | DIFFERENT SHAPE | rigidity form ("only X = ℤ²"); the f-form is a short corollary, no single node |
| remark after Lemma 10.2 (USES row 13, BLOCKING for us) | `PeriodicBoundaryWebLaplacian` | STRONGER (Δg = 1 on the web, every BandCircle, no (M)/N̄ hypothesis) | would close row 13 |
| Lemma 10.2, 2nd clause | `OdometerWeb` | DIFFERENT SHAPE (corrected: subtile case Δg = 1 − 1_{U_R}) | matches our Appendix A.2 finding; not used by us |
| Lemma 10.3 lower bound (USES row 12, BLOCKING for us) | `BandOdometerInteriorTable` | STRONGER for k ∈ {2,3,4} (exact values) | silent for k ≥ 5; **k ≤ 4 proved in the bridge (sec. 7.3)**, so every k ≥ 2 is covered |
| Lemma 10.1 | `BandPeriodicOdometer`, `CircleMatrixIncomingVector`, `TilingLatticeCocycleExtension` | EXACT / STRONGER | Λ-periodicity of Δg is a one-line consequence |
| Lemma 6.1 | `FinitePatchTopology` (deviation 1) | DIFFERENT SHAPE, = our fix (edges) | |
| Lemma 7.3 T1–T6 | `BandTileSimultaneousInduction`, `FordBaseT6`, `TileT1`–`T5` | T1–T5 EXACT; T6 = our edge reading | c.applytop, c.isolatetwin, "five tilde tiles" have no counterpart nodes |
| Lemma 8.1 | `BoundaryStringConcatenation` (deviation 2) | DIFFERENT SHAPE (corrected) | offsets: reconcile item 1 |
| Lemma 9.6 | `OdometerAdjacencyInduction` | DIFFERENT SHAPE, covers our use | corner contacts handled, as in our finding |
| Def. 9.3 (base value), restriction | `TileOdometer`, `CurvatureOneOdometer`, `AncestorOdometer…`, `TileOdometerTranslationUniqueness` | base value EXACT = Im z (our correction); restriction DIFFERENT SHAPE | |
| Sec. 4 Lemmas 4.1/4.2/4.6 | `FordLaplacianTable`, `DiamondLaplacianTable`, … | EXACT | Diamond boundary clause for all k (we only have CERT, k ≤ 26) |
| Lemma 5.1 | `RecursiveVectorSystem`, … | EXACT / STRONGER | base a-vectors are the negatives of ours: reconcile item 3 |

**Items to reconcile before citing Trellis in place of our re-proofs:** (1) Lemma 8.1 string offsets (sign of
`v_ji`; `i·v_ik` vs `±v_ki` by genealogy) against our REPORT 10.7 / `annals_fig.py`; (2) the unit-string diagonal choice
(their deviation 2 says no rule depending only on the unit circle works; check whether our "per-circle δ" is per unit
circle or per occurrence); (3) the sign convention of the sec. 5 base a-vectors (theirs = −ours); (4) to use the
10.2-remark / 10.3 / 10.5 nodes for our own g_C, our tile odometers must meet `TileOdometer` (or transfer from their
canonical g by `TileOdometerTranslationUniqueness`).

Since (1) and (2) are done, the statements below are kernel-checked by us at the pin with standard axioms only;
the verdicts (EXACT / STRONGER / ...) are our reading of those statements against our uses.

---

# Detailed mapping (static audit)

# Trellis (LPS formalization) vs. the forms our chain uses: static mapping

Repo audited: `/tmp/claude-0/s/330465636937/scratchpad/trellis/superharmonic` at commit
`45094b210503f117502dec51caf737e96da221f8`. This was a read-only, text-only audit: nothing was built and no repo code
was run. `paper/paper.tex` was not read. Targets come from `FETCH_HEAD:lines/L23/USES.md` (sec. 2, column "exact form
used"), `docs/paper/paper.md` App. A, and `README.md` (Proof status and "Smaller items"), on branch
claude/sleepy-newton-ik980m.

## 0. Global facts

- **Root closure.** `Tablet.lean` imports the five roots and `Preamble`. A transitive `import Tablet.X` closure computed
  from the text reaches **all 1232/1232** `Tablet/*.lean` nodes. Every node named below is therefore compiled and lies in
  the root closure. There are 1233 `.tex` files; the extra one is `header.tex`.
- **Semantic closure vs. proof closure.** `semantic-closure.json` and `formalization.yaml` list the definitions that the
  five root statements depend on. Only these were human-approved ("statements were fixed and human-approved before proof
  work began").
  - The root closure contains: BandCircle, CircleMatrix, FourNeighborLaplacian, IntegerSuperharmonicRepresentative,
    QuadraticGrowthAtInfinity, IntegralityLattice, TilingLattice, BandVectors, RecursiveVectorSystem, ProtoTile, LatticeTile,
    ExactTileTiling, RegularTileFamily, TileBordering, QuarterTurnSymmetric, TileCentroid, BoundedDifference, and others.
  - It does **not** contain `TileOdometer`, `BandPrototile`, `GlobalOdometerExtends`, `FordOdometer`, `DiamondOdometer`,
    `OdometerWeb`'s adjacency notions, `TileString`, and so on. Every intermediate node below is kernel-checked, but whether
    it means the paper's lemma depends on these non-root definitions. Their only reviewers were Trellis's
    "paper-faithfulness" verifier lanes (GPT models, `formalization.yaml`: "Not independently peer-reviewed by a human
    mathematician"). Sec. 2 checks the ones we need.
- **Escape-hatch grep** over `Tablet/*.lean` (1232 files):

  | pattern | hits |
  |---|---|
  | `sorry` | 0 |
  | `axiom ` | 0 |
  | `native_decide` | 0 |
  | `implemented_by` | 0 |
  | `unsafe` | 0 |
  | `ofReduceBool` | 0 |
  | `extern` | 6 hits in 2 files, all ordinary identifiers (`have external ...` in BandTwelveParentSurround.lean, `externalProjection` in P5050_T1_OmittedHullSeparation.lean). No `@[extern]` attribute. |
  | `admit` | 0 real hits (3 lines with the identifier `admitted` in PSDQuadraticIntegerApproximation.lean) |
  | `debug.skipKernelTC`, `import Lean`, `macro`/`elab`/`run_cmd`/`#eval` | 0 |
  | `@[extern`, `@[implemented_by`, `unsafe def`, `partial def` | 0 |

  Only `set_option maxHeartbeats`/`maxRecDepth` occur. `APPROVED_AXIOMS.json` is empty. The README claims that
  `#print axioms` on the roots gives exactly `[propext, Classical.choice, Quot.sound]`; we did not re-run it.
- **Numbering.** `formalization.yaml` labels the roots: IntegerSuperharmonicCharacterization = Thm 1.1,
  BandOdometerTheorem = Thm 1.2, IntegralityTiling = Thm 1.3, LambdaTiling = Thm 7.4, BandLatticeEquality = Thm 10.6.
- **Deviation affected-node lists**, verbatim from `reference/*.tex`. The README counts (13 and 46) are larger than these
  lists; they presumably include transitive nodes. The node `.tex` files do not name either deviation.
  - D1 (edge-supported interfaces and isolated corners), 8 nodes: PeriodicTileComplex, BandModifiedPeriodicComplex,
    PeriodicTileIntersectionClassification, PeriodicTileIntersectionPaths, FinitePatchTopology,
    BandOriginalOccurrenceIntersectionClassification, FordBaseT6, BandTileSimultaneousInduction.
  - D2 (occurrence-oriented unit strings), 13 nodes: UnitTriangularStep, TileString, UnitOccurrenceOrientation,
    UnitOccurrenceOrientationUnique, BoundaryString, BandOrientedBoundaryOccurrenceGenealogy, TileStringCoordinateTransport,
    TileStringExists, TileStringUnique, BoundaryStringConcatenation, OdometerStringRespect, LeftLatticeAdjacent,
    BoundaryStringOdometerRespect.
  - Exposure of each target, computed from imports and the semantic closure, is given per row: "self" means the node is
    on a list; "stmt" means its statement uses an affected definition; "proof" means an affected node is in its import
    closure.

## 1. Mapping, target by target

### 1.1 Thm 1.1 (characterization): `IntegerSuperharmonicCharacterization`, Tablet/IntegerSuperharmonicCharacterization.lean
```lean
theorem IntegerSuperharmonicCharacterization
    (A : Matrix (Fin 2) (Fin 2) Real) (hA : A.IsSymm) :
    (Exists fun g : IntegerLatticeFunction =>
      IntegerSuperharmonicRepresentative A g) <->
      Or (Exists fun C : BandCircle =>
          (CircleMatrix C - A).PosSemidef)
        (Matrix.trace A <= 0) := by
```
- **Verdict: EXACT**, given the definitions in sec. 2. A <= A_C is written as (A_C - A) PSD. "Integer superharmonic"
  means: some g : Z[i] -> Z with two-sided o(|x|^2) growth about (1/2)x^T A x and Lap g <= 1.
- Deviations: none in the statement. The proof closure contains both D1 and D2. The D1 doc states that the analytic branch
  does not use them.

### 1.2 Thm 1.2 (odometer theorem): `BandOdometerTheorem`, Tablet/BandOdometerTheorem.lean
```lean
theorem BandOdometerTheorem : ∀ C : BandCircle,
    ∃ g : IntegerLatticeFunction,
      IntegerSuperharmonicRepresentative (CircleMatrix C) g ∧
      (∀ v, v ∈ IntegralityLattice C → ∃ a : GaussianInt,
        Matrix.mulVec (CircleMatrix C) ![(v.re : ℝ), (v.im : ℝ)] =
          ![(a.re : ℝ), (a.im : ℝ)] ∧
        ∀ x, g (x + v) = g x + x.re * a.re + x.im * a.im + g v) ∧
      ∀ f : IntegerLatticeFunction, (∀ x, g x ≤ f x) →
        (∀ x, FourNeighborLaplacian f x ≤ 1) → BoundedDifference f g := by
```
- **Verdict: EXACT** for the paper's statement: existence, L_C-quasi-periodicity with a_v = A_C v integral, and maximality
  in the form f >= g, Lap f <= 1 implies sup|f - g| < infinity.
- Caveat: the theorem asserts only that *some* g exists. It does not identify g with our tile-built g_C. The bridge is
  BandPeriodicOdometer (1.6) plus TileOdometerTranslationUniqueness (1.17).
- Deviations: proof closure only (D1 and D2).

### 1.3 Thm 1.3 (tiling, L_C) and Thm 7.4 (tiling, Lambda_C): `IntegralityTiling`, `LambdaTiling`
```lean
theorem IntegralityTiling : ∀ C : BandCircle, ∃ T : ProtoTile,
    LatticeTile T ∧ QuarterTurnSymmetric T ∧
      ExactTileTiling (RegularTileFamily T (IntegralityLattice C)) ∧
      (C.1.1.1 ≠ 1 →
        Nat.card {U : ProtoTile //
          U ∈ RegularTileFamily T (IntegralityLattice C) ∧ U ≠ T ∧
            TileBordering T U} = 6) := by

theorem LambdaTiling : ∀ C : BandCircle, ∃ T : ProtoTile,
    LatticeTile T ∧ QuarterTurnSymmetric T ∧
      ExactTileTiling (RegularTileFamily T (TilingLattice C)) ∧
      (C.1.1.1 ≠ 1 →
        Nat.card {U : ProtoTile //
          U ∈ RegularTileFamily T (TilingLattice C) ∧ U ≠ T ∧
            TileBordering T U} = 6) := by
```
- **Our form (USES row 10):** T_C + Lambda a tiling by discs; exactly 6 neighbours; no vertex in 4 tiles (T3, c > 1);
  web connectivity; covering.
- **Verdict: EXACT for "tiling by discs, covering, 90-degree symmetry, exactly 6 neighbours"**, with "neighbour" read as
  sharing a positive-length edge.
  - `TileBordering` means disjoint cells and a common boundary edge. An isolated corner is not a neighbour; this is
    deviation D1's adjacency rule.
  - `ExactTileTiling` means every cell lies in exactly one tile and every tile is a `LatticeTile` (a homeomorph of the
    closed unit disc).
- The roots do not state the other clauses. They are separate nodes:
  - **Web connectivity: `PeriodicBoundaryWebConnected` (EXACT).**
    ```lean
    theorem PeriodicBoundaryWebConnected (C : BandCircle) (T : ProtoTile)
        (hT : BandPrototile C.1.1 T) (hlat : LatticeTile T)
        (htile : ExactTileTiling (RegularTileFamily T (TilingLattice C))) :
        let W : Set GaussianInt := {x | ∃ v, v ∈ TilingLattice C ∧
          x ∈ BoundaryFootprintVertices (TileTranslation T v)}
        FourNeighborConnected W ∧
          ∀ X : Set GaussianInt, FourNeighborConnected X → Disjoint X W →
            ∃ v, v ∈ TilingLattice C ∧
              X ⊆ FootprintVertices (TileTranslation T v) \ W := by
    ```
    Its hypotheses are discharged by BandTileTopologyApplication (1.12) and CurvatureOneTileBase.
  - **No vertex in 4 tiles: composite, no single node.** `BandRegularTranslatePeriodicComplex` builds
    `P : PeriodicTileComplex (TilingLattice C)` with tiles `TileTranslation T u`, triangular adjacency by the
    ±v_j0, and `Nonempty (AffineTriangularComplexChart P ...)`. `AffineTriangularNoFourfoldCellOwners` then gives:
    ```lean
    theorem AffineTriangularNoFourfoldCellOwners {ι : Type}
        (P : PeriodicTileComplex ι) (tileAt : (Int × Int) → ProtoTile)
        (chart : AffineTriangularComplexChart P tileAt)
        (x : GaussianInt) (a0 a1 a2 a3 : ι)
        (h0 : x ∈ (P.tile a0).cells)
        (h1 : x - 1 ∈ (P.tile a1).cells)
        (h2 : x - 1 - ⟨0, 1⟩ ∈ (P.tile a2).cells)
        (h3 : x - ⟨0, 1⟩ ∈ (P.tile a3).cells) :
        a0 = a1 ∨ a0 = a2 ∨ a0 = a3 ∨
          a1 = a2 ∨ a1 = a3 ∨ a2 = a3 := by
    ```
    PeriodicBoundaryWebLaplacian's proof composes the two (line 281). The statement uses PeriodicTileComplex, which is a
    D1 node.
  - **T3 touching triples:** BandTileSimultaneousInduction (1.11).
- Deviations: tiling proof closure has D1 only (no D2).

### 1.4 Thm 10.6: `BandLatticeEquality`
```lean
theorem BandLatticeEquality : ∀ C : BandCircle,
    IntegralityLattice C = TilingLattice C := by
```
- **Verdict: EXACT.** Its proof closure (78 nodes) contains neither deviation.

### 1.5 Lemma 10.5 (maximality, general circles): `BandOdometerMaximality`, Tablet/BandOdometerMaximality.lean
```lean
theorem BandOdometerMaximality (C : BandCircle)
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
      (∀ x, FourNeighborLaplacian f x ≤ 1) → BoundedDifference f g := by
```
- **Verdict: EXACT, for every band circle.** Its proof chain is PeriodicBoundaryWebLaplacian, then
  PeriodicOdometerIndicatorRigidity, then SufficientBoundedMaximality. It does not use the Prop. 4.3 Claim scheme.
- Every hypothesis is discharged for the canonical odometer, inside BandOdometerTheorem's proof:
  - (T, h, g, hT, hodo, hext, hcocycle) from BandPeriodicOdometer;
  - hdom by induction on TileOdometer;
  - hlat and htile from BandTileTopologyApplication (c > 1) or CurvatureOneTileBase (c = 1);
  - hrep from BandPeriodicSuperharmonicity.
- To apply it to *our* g_C we must supply: TileOdometer for our tile odometer (Def. 9.3 match, sec. 2), GlobalOdometerExtends,
  and the Lambda cocycle (our Lemma 10.1). Alternatively, use the root's g directly.
- Supporting node (EXACT compactness criterion):
  ```lean
  theorem SufficientBoundedMaximality (g : IntegerLatticeFunction)
      (hlap : ∀ x, FourNeighborLaplacian g x ≤ 1)
      (hperiod : ∃ u v : GaussianInt,
        u.re * v.im - u.im * v.re ≠ 0 ∧
        (∀ x, FourNeighborLaplacian g (x + u) = FourNeighborLaplacian g x) ∧
        ∀ x, FourNeighborLaplacian g (x + v) = FourNeighborLaplacian g x)
      (hrigid : ∀ X : Set GaussianInt, X.Infinite → FourNeighborConnected X →
        (∀ x, FourNeighborLaplacian
          (fun y => g y + Set.indicator X (fun _ => (1 : ℤ)) y) x ≤ 1) →
        X = Set.univ) :
      ∀ f : IntegerLatticeFunction, (∀ x, g x ≤ f x) →
        (∀ x, FourNeighborLaplacian f x ≤ 1) → BoundedDifference f g := by
  ```
- Deviations: proof closure only (D1 and D2).

### 1.6 Prop. 4.3 (Ford maximality): `FordExceptionalMaximality`; also `DiamondExceptionalMaximality`
```lean
theorem FordExceptionalMaximality (P : FordFareyParameter) :
    (∀ x, FourNeighborLaplacian (FordOdometer P) x <= 1) ∧
    (∀ v, v ∈ FordExceptionalLattice P -> ∃ a : GaussianInt,
      Matrix.mulVec (FordPeakMatrix P.p P.q P.q_pos P.reduced)
        ![(v.re : Real), (v.im : Real)] =
          ![(a.re : Real), (a.im : Real)] ∧
      ∀ x, FordOdometer P (x + v) = FordOdometer P x +
        x.re * a.re + x.im * a.im + FordOdometer P v) ∧
    (∀ X : Set GaussianInt, X.Infinite -> FourNeighborConnected X ->
      (∀ x, FourNeighborLaplacian
        (fun y => FordOdometer P y +
          Set.indicator X (fun _ => (1 : Int)) y) x <= 1) ->
      X = Set.univ) := by

theorem DiamondExceptionalMaximality (K : DiamondParameter) :
    (∀ x, FourNeighborLaplacian (DiamondOdometer K) x <= 1) ∧
    (∀ v, v ∈ DiamondExceptionalLattice K -> ∃ a : GaussianInt,
      Matrix.mulVec (DiamondPeakMatrix K)
        ![(v.re : Real), (v.im : Real)] =
          ![(a.re : Real), (a.im : Real)] ∧
      ∀ x, DiamondOdometer K (x + v) = DiamondOdometer K x +
        x.re * a.re + x.im * a.im + DiamondOdometer K v) ∧
    (∀ X : Set GaussianInt, X.Infinite -> FourNeighborConnected X ->
      (∀ x, FourNeighborLaplacian
        (fun y => DiamondOdometer K y +
          Set.indicator X (fun _ => (1 : Int)) y) x <= 1) ->
      X = Set.univ) := by
```
- **Verdict: DIFFERENT-SHAPE, equivalent after a three-line composition.**
  - The nodes prove the rigidity form ("the only infinite connected X with Lap(g + 1_X) <= 1 is Z^2"), not "f >= g,
    Lap f <= 1 implies f - g bounded".
  - To get the f-form, feed clauses 1 and 3 into SufficientBoundedMaximality, with Laplacian periods taken from
    FordLaplacianTable ((0,q) and (q,q_1); det = -q^2 ≠ 0) or from DiamondLaplacianTable ((0,2k) and (k+1,k)).
  - No node states this composition, but it is purely formal.
  - Alternatively, the f-form follows from BandOdometerMaximality, using FordTileOdometerRestriction and
    FordExceptionalMatrixLatticeIdentification.
- The Ford proof (`.tex`) does **not** use the Prop. 4.3 Claim induction that we found false at q = 3. It uses a web
  argument: W is connected, Lap = 1 on W, and every path off W stays in one translate of D_q; this is
  P5442_T1_WebGeometry. Together with an orientation taken from FordTileOdometerRestriction, this is consistent with our
  App. A.1.
- Deviations: Ford has D1 in its proof closure, no D2. Diamond has none.

### 1.7 Lemma 10.2 (marked odometer web), second clause: `OdometerWeb`
The statement is about 50 lines; header and conclusions are verbatim, the rest is summarized.
```lean
theorem OdometerWeb :
    (∀ (C : BandCircle) (T₁ T₂ : ProtoTile) (h₁ h₂ : PartialOdometer)
        (g : IntegerLatticeFunction) (x : GaussianInt),
      OdometerCompatibility h₁ h₂ →
      GlobalOdometerExtends g h₁ → GlobalOdometerExtends g h₂ →
      x ∈ h₁.domain → x ∈ h₂.domain →
      (∀ y, y = x ∨ y = x + 1 ∨ y = x - 1 ∨
          y = x + ⟨0, 1⟩ ∨ y = x - ⟨0, 1⟩ →
        y ∈ h₁.domain ∨ y ∈ h₂.domain) →
      (LeftLatticeAdjacent C T₁ T₂ h₁ h₂ →
        FourNeighborLaplacian g x = 1) ∧
      (RightLatticeAdjacent C T₁ T₂ h₁ h₂ →
        ((∀ s, ... → s ∈ T₁.cells ∨ s ∈ T₂.cells) → FourNeighborLaplacian g x = 1) ∧
        (¬ (∀ s, ... ) → FourNeighborLaplacian g x = 0))) ∧
    ∀ (C₀ Cᵢ ...) ..., ProperBandQuadruple q → ... SubtileLatticeAdjacent C₀ Cᵢ T₀ Tᵢ h₀ hᵢ → ... →
      let uR := (⟨0, 1⟩ : GaussianInt) ^ s.val *
        (if Even s.val then BandVectors.1 (q 0) (q i.succ)
          else BandVectors.1 (q i.succ) (q 0))
      let UR := TileTranslation T₀ uR
      (x ∈ FootprintVertices UR → FourNeighborLaplacian g x = 0) ∧
      (x ∉ FootprintVertices UR → FourNeighborLaplacian g x = 1) := by
```
- **Verdict: DIFFERENT-SHAPE (corrected).**
  - Left adjacency gives Lap = 1.
  - Right adjacency gives 1 or 0 according to whether all four incident squares are covered.
  - **Subtile adjacency gives Lap g(x) = 1 - 1_{U_R}(x), for a marked companion U_R.** The node's `.tex` adds: "a
    missing incident square alone does not imply zero Laplacian in the subtile case".
  - This agrees with our App. A.2 finding that the printed second clause fails at the curvature-12 diamond. We do not use
    the R/S half (USES Q3), so we need no match.
- Deviations: the statement uses `LeftLatticeAdjacent` and `UnitTriangularStep` (D2 definitions); the proof closure has
  D1 and D2.

### 1.8 Remark after Lemma 10.2 (Lap = 1 on the web): `PeriodicBoundaryWebLaplacian` (USES row 13, our BLOCKING row)
```lean
theorem PeriodicBoundaryWebLaplacian (C : BandCircle)
    (T : ProtoTile) (h : PartialOdometer) (g : IntegerLatticeFunction)
    (hT : BandPrototile C.1.1 T) (hodo : TileOdometer C.1.1 T h)
    (hext : GlobalOdometerExtends g h)
    (hcocycle : ∀ v, v ∈ TilingLattice C → ∃ a : GaussianInt,
      Matrix.mulVec (CircleMatrix C) ![(v.re : ℝ), (v.im : ℝ)] =
        ![(a.re : ℝ), (a.im : ℝ)] ∧
      ∀ x, g (x + v) = g x + x.re * a.re + x.im * a.im + g v) :
    ∀ x, (∃ v, v ∈ TilingLattice C ∧
      x ∈ BoundaryFootprintVertices (TileTranslation T v)) →
      FourNeighborLaplacian g x = 1 := by
```
- **Verdict: STRONGER than our form (Lap >= 1 on the web); EXACT for LAP's "= 1".**
  - It holds for every BandCircle, including c = 1, Ford, Diamond and unit-parent circles. It has no (M) or N-bar
    hypothesis.
  - The web is the set of boundary footprint vertices of all translates T + v, v in Lambda_C, which matches ours.
- Hypotheses (hT, hodo, hext, hcocycle) are exactly BandPeriodicOdometer's outputs. For our g_C we must supply the same
  four (sec. 2 and 1.10).
- This would close USES row 13 (the "diagonal lemma (S2)" dependency). We did **not** audit the 1021-line Lean proof
  beyond the escape-hatch grep; it is kernel-checked.
- Deviations: none in the statement; the proof closure has D1 and D2.

### 1.9 Lemma 10.3, lower bound (USES row 12, our BLOCKING row): `BandOdometerInteriorTable`
```lean
theorem BandOdometerInteriorTable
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
    let k := Nat.card {is : Fin 3 × Bool //
      x ∈ BoundaryFootprintVertices (S is.1 is.2)}
    (k = 2 → GaussianRealPoint x ≠ TileCentroid T →
      FourNeighborLaplacian g x = 1) ∧
    (k = 2 → GaussianRealPoint x = TileCentroid T →
      FourNeighborLaplacian g x = 0) ∧
    (k = 3 → FourNeighborLaplacian g x = 0) ∧
    (k = 4 → GaussianRealPoint x ≠ TileCentroid T →
      FourNeighborLaplacian g x = -1) ∧
    (k = 4 → GaussianRealPoint x = TileCentroid T →
      FourNeighborLaplacian g x = -2) ∧
    ((k = 2 ∨ k = 3 ∨ k = 4) ∨
      ∃ i : Fin 3, ∃ s : Bool,
        0 < (q i.succ).1 ∧
        x ∈ FootprintVertices (S i s) ∧
        x ∉ BoundaryFootprintVertices (S i s)) := by
```
- **Our form:** Lap g_P >= 3 - k - 1[cent] at points of int T_P lying on k >= 2 subtile boundaries, for every P.
- **Verdict: STRONGER (exact values) for k in {2, 3, 4}.** Each value meets our bound:

  | case | Trellis value | our bound 3 - k - 1[cent] |
  |---|---|---|
  | k = 2, not cent | 1 | 1 |
  | k = 2, cent | 0 | 0 |
  | k = 3 | 0 | 0 or -1 |
  | k = 4, not cent | -1 | -1 |
  | k = 4, cent | -2 | -2 |

  It holds for every proper quadruple, so for every circle with c > 1 (generic, Ford, Diamond and unit parents).
- **Caveat 1 (k >= 5).** The statement says nothing about k >= 5.
  - Its "moreover" clause only says: if k is not in {2,3,4}, then x is an interior footprint vertex of some
    positive-curvature occurrence S_i^s.
  - Excluding k >= 5 then needs cell-disjointness of distinct occurrences, apart from the paired T_i^+/T_i^- overlap.
    All four incident cells lie in S_i^s, and any other occurrence with x on its boundary must own one of them.
  - Trellis has pieces of this, but no single statement for all circles:
    - BandOriginalPairSeparation (A.cells ∩ B.cells = O.cells);
    - BandOriginalOccurrenceIntersectionClassification;
    - P4590_T1_SixLabelBoundaryCount (k <= 3 under its non-edge hypotheses);
    - BandOrderedGeneralInteriorStarClassification ("No ordered-general interior point has k = 4").
  - Our USES row 8 ("subtiles overlap only in Q") supplies this. **Check that our chain does not need k >= 5.**
- **Caveat 2 (counting convention).** k counts the six labelled occurrences `BandSubtileOccurrence q T i s`.
  - A curvature-0 parent is an empty anchored prototile, whose `BoundaryFootprintVertices` is `{anchor}`, so line
    "subtiles" count when x is the anchor.
  - The paired T_1^± both count.
  - Confirm that our k is defined the same way.
- **Hypotheses.**
  - hS, hcells, hsub and hrest all come from `cases` on the `TileOdometer.decompose` constructor of the canonical h.
    hvalue gives equal values, so g extends each hs with the same constant; BandPeriodicSuperharmonicity does exactly this.
  - For our g_P we need our odometer to be a `TileOdometer` (Def. 9.3 match, sec. 2) and g_P to extend it.
- Deviations: none in the statement; the proof closure has D1 and D2.

### 1.10 Lemma 10.1 (periodicity, a_i0 = A_C v_i0, growth): `BandPeriodicOdometer` (+ `CircleMatrixIncomingVector`, `TilingLatticeCocycleExtension`)
```lean
theorem BandPeriodicOdometer (C : BandCircle) :
    ∃ (T : ProtoTile) (h : PartialOdometer) (g : IntegerLatticeFunction),
      BandPrototile C.1.1 T ∧ TileOdometer C.1.1 T h ∧
      GlobalOdometerExtends g h ∧
      (∀ v, v ∈ TilingLattice C → ∃ a : GaussianInt,
        Matrix.mulVec (CircleMatrix C) ![(v.re : ℝ), (v.im : ℝ)] =
          ![(a.re : ℝ), (a.im : ℝ)] ∧
        ∀ x, g (x + v) = g x + x.re * a.re + x.im * a.im + g v) ∧
      ∃ b : ℝ × ℝ, ∀ v, v ∈ TilingLattice C → ∀ x,
        (g (x + v) : ℝ) - LatticeQuadraticForm (CircleMatrix C) (x + v) -
            (b.1 * (x + v).re + b.2 * (x + v).im) =
          (g x : ℝ) - LatticeQuadraticForm (CircleMatrix C) x -
            (b.1 * x.re + b.2 * x.im) := by

theorem CircleMatrixIncomingVector (C : BandCircle)
    (q : Fin 4 → CircleCoordinates) (hq : SemiProperQuadruple q)
    (hchild : q 0 = C.1.1) (j : Fin 3) :
    Matrix.mulVec (CircleMatrix C)
        ![((BandVectors.1 (q j.succ) (q 0)).re : ℝ),
          ((BandVectors.1 (q j.succ) (q 0)).im : ℝ)] =
      ![((BandVectors.2 (q j.succ) (q 0)).re : ℝ),
        ((BandVectors.2 (q j.succ) (q 0)).im : ℝ)] := by
```
- **Verdict: EXACT or STRONGER.**
  - Quasi-periodicity on Lambda_C holds with a = A_C v. By CircleMatrixIncomingVector this a equals a_{j0} for the
    generators, i.e. our "a_i0 = A_C v_i0".
  - The Laplacian is Lambda-periodic. This is a one-line consequence, written out as eq. (1) in BandOdometerMaximality.tex;
    it is not a separate node.
  - Growth: BandPeriodicSuperharmonicity turns the periodic remainder into two-sided
    `QuadraticGrowthAtInfinity`, which is stronger than our g <= q_A + o(|x|^2).
- Same caveat as 1.2: this is about Trellis's canonical g. Our g_C agrees with it up to translation and affine terms,
  via TileOdometerTranslationUniqueness.
- Deviations: proof closure only. CircleMatrixIncomingVector has none.

### 1.11 Lemma 7.3 (T1–T6): `BandTileSimultaneousInduction` (all proper q); generic pieces `TileT1DiskArea` … `TileT5ParentTouching`; Ford T6 base `FordBaseT6`
- `BandTileSimultaneousInduction` (D1 self). Header and all conclusions verbatim; the T6 block is the last conjunct.
```lean
theorem BandTileSimultaneousInduction (q : Fin 4 → CircleCoordinates)
    (hq : ProperBandQuadruple q) (T : ProtoTile)
    (hT : BandPrototile (q 0) T) :
    LatticeTile T ∧ TileArea T = Int.toNat (q 0).1 ∧
    (∀ (S : Fin 3 → Bool → ProtoTile),
      (∀ i s, BandSubtileOccurrence q T i s (S i s)) →
      (∀ x, x ∈ T.cells ↔ ∃ i s, x ∈ (S i s).cells) →
      ∀ i s, LatticeTile (TileCellComplement T (S i s)) ∧
        TileTouching (TileCellComplement T (S i s)) (S i s)) ∧
    QuarterTurnSymmetric T ∧
    (1 < (q 0).1 → ∀ i : Fin 3,
      TouchingTriple T
        (TileTranslation T (BandVectors.1 (q i.succ) (q 0)))
        (TileTranslation T
          (-BandVectors.1 (q ((i + 1).succ)) (q 0)))) ∧
    (1 < (q 0).1 → ∀ (i : Fin 3) (U : ProtoTile),
      BandPrototile (q i.succ) U →
      TileCentroid U - TileCentroid T = (1 / 2 : Real) •
        (GaussianRealPoint (BandVectors.1 (q i.succ) (q 0)) +
          GaussianRealPoint (BandVectors.1 (q 0) (q i.succ))) →
      TouchingTriple T
        (TileTranslation T (BandVectors.1 (q i.succ) (q 0))) U) ∧
    (∀ (i : Fin 3) (U V : ProtoTile), ... → TouchingTriple T U V) ∧
    (∀ (r : Fin 4 → CircleCoordinates), ProperBandQuadruple r →
      r 0 = q 1 → r 2 = q 2 → r 3 = q 3 →
      (q 2).1 ≤ (q 1).1 → (q 3).1 ≤ (q 2).1 →
      1 < (q 2).1 →
      ∀ (P Q S : Fin 3 → Bool → ProtoTile), ... →
      (let u := BandVectors.1 (q 0) (q 1)
       let v := BandVectors.1 (q 0) (q 2)
       (∀ a b : PeriodicSubtileIndex, a ≠ b →
         ((FootprintEdges (SubtileOccurrenceInterpretation P u v a) ∩
             FootprintEdges
               (SubtileOccurrenceInterpretation P u v b)).Nonempty →
           AllowedSubtileIncidence a b) ∧
         (¬ AllowedSubtileIncidence a b →
           FootprintVertices (SubtileOccurrenceInterpretation P u v a) ∩
               FootprintVertices
                 (SubtileOccurrenceInterpretation P u v b) = ∅ ∨
             (FootprintVertices
                  (SubtileOccurrenceInterpretation P u v a) ∩
                FootprintVertices
                  (SubtileOccurrenceInterpretation P u v b)).Subsingleton)) ∧
       FootprintVertices (P 0 true) ∩ FootprintVertices (P 1 true) ⊆
         FootprintVertices (Q 1 true) ∩ FootprintVertices (P 1 true) ∧
       FootprintVertices (P 0 true) ∩ FootprintVertices (P 0 false) ⊆
         (FootprintVertices (Q 1 true) ∩ FootprintVertices (S 2 false)) ∪
           FootprintVertices (Q 0 false) ∪
           (FootprintVertices (Q 2 true) ∩
             FootprintVertices (S 1 false)))) := by
```
- **Verdicts against USES rows 1, 2, 5, 8, 10 and 15:**
  - **T1: EXACT.** Every tile is a disc of area c, and for every six-piece decomposition T_0 \ T_i^± is a disc touching
    T_i^±. Our "A = T_1^+ \ Q_4^- a disc" is this applied at C_1 with r = (C_1, C_4, C_2, C_3).
  - **T2: EXACT.**
  - **T3 / T4 / T5: EXACT** (touching triples). `TileTouching` requires the common boundary-vertex set to be a simple grid
    path whose edges are exactly the common boundary edges.
  - **T6: DIFFERENT-SHAPE, equal to our corrected EDGE reading.**
    - Clause (E): a common footprint *edge* implies an allowed (ledger) pair.
    - Clause (C): a non-ledger pair has an empty or singleton footprint intersection. This is the isolated Ford corner, D1.
    - The two raw containments are verbatim. The indices check out: Q 0 false = Q_4^- because r 1 = C_4.
    - The hypotheses c_1 >= c_2 > 1 and c_2 >= c_3 match the paper's scope. Unit second parents are not covered by T6,
      the same as our M21 scope point.
    - This is exactly our "T6 at Ford read as sharing an edge". The D1 document even uses a Ford corner witness, (q, q1, q2) = (5,3,2).
  - Our row 2 ("union of five tilde tiles is a disc") and c.applytop / c.isolatetwin have no standalone node. They are
    internal to Trellis's proofs, which use FinitePatchTopology and the twelve-parent surround.
- `FordBaseT6` (D1 self) is the same T6 block for `FordRecursiveQuadruple P` with `1 < P.q`. Ford and Diamond T1–T5
  bases are FordBaseT1/T2/Touching and DiamondBaseT1/T2/Touching. We did not quote them.
- The generic `TileT1DiskArea` … `TileT5ParentTouching` take a `BandOrderedGeneralConfiguration`: proper, no line,
  at most one unit, c_0 > 4, c_1 > c_2 >= 4, c_2 >= c_3. They are the inductive step.

### 1.12 Thm 7.4 assembly: `BandTileTopologyApplication`
```lean
theorem BandTileTopologyApplication (C : BandCircle)
    (q : Fin 4 → CircleCoordinates) (hq : ProperBandQuadruple q)
    (hqC : q 0 = C.1.1) (T : ProtoTile) (hT : BandPrototile (q 0) T) :
    ExactTileTiling (RegularTileFamily T (TilingLattice C)) ∧
      Nat.card {U : ProtoTile //
        U ∈ RegularTileFamily T (TilingLattice C) ∧ U ≠ T ∧
          TileBordering T U} = 6 := by
```
- **Verdict: EXACT**, for *every* BandPrototile T of C, not only an existential one, which is useful for our T_C.
- Deviations: proof closure has D1.

### 1.13 Lemma 6.1 (tiling criterion): `FinitePatchTopology` (D1 self); helper `FinitePolyominoDiskCriterion`
```lean
theorem FinitePatchTopology {ι : Type}
    (G : PlaneTriangulation ι) (tile : ι → ProtoTile)
    (hexact : ExactTileTiling (Set.range tile))
    (hindexed : ∀ x : LatticeCell, ∃! a : ι, x ∈ (tile a).cells)
    (hadjacency : ∀ a b, a ≠ b → G.adjacent a b →
      (FootprintEdges (tile a) ∩ FootprintEdges (tile b)).Nonempty)
    (K : FiniteInducedTilePatch G tile) :
    LatticeTile K.unionTile := by

theorem FinitePolyominoDiskCriterion (T : ProtoTile)
    (hinside : FourNeighborConnected (T.cells : Set LatticeCell))
    (houtside : FourNeighborConnected ((T.cells : Set LatticeCell)ᶜ))
    (hchecker : NoCheckerboardCellVertex (T.cells : Set LatticeCell)) :
    LatticeTile T := by
```
- **Verdict: DIFFERENT-SHAPE, matching our correction.**
  - Graph edges must be supported by a common *footprint edge*; this is our "paths along square edges".
  - The conclusion is diskness only. The `.tex` says: "No conclusion about an outside tile, an aggregate interface, or
    boundary order is part of this theorem".
  - The D1 document says the first conclusion of l.topological as printed is false (the Ford (5,3,2) corner).
- We use 6.1 only inside 7.3, which Trellis proves directly (1.11), so we do not need a match here.

### 1.14 Lemma 8.1 (string concatenation): `BoundaryStringConcatenation` (D2 self)
Header and conclusion verbatim; the hypotheses are summarized.
```lean
theorem BoundaryStringConcatenation
    (q : Fin 4 → CircleCoordinates) (hq : ProperBandQuadruple q)
    (C₀ Cᵢ : BandCircle) (i : Fin 3)
    (hC₀ : q 0 = C₀.1.1) (hCᵢ : q i.succ = Cᵢ.1.1)
    (orientation leftOrientation rightOrientation : Bool)
    (horientation : (q i.succ).1 = 1 → UnitOccurrenceOrientation q i orientation)
    (hleftOrientation : ...) (hrightOrientation : ...)
    (T₀ base Tminus Rminus Rplus : ProtoTile) (left right : List ProtoTile)
    (hT₀ : BandPrototile (q 0) T₀) (hTminus : BandPrototile (q i.succ) Tminus)
    (hminus : <cent Tminus - cent T₀ = -(1/2)(v_kj - i v_kj)>)
    (hRminus : TileCentroid Rminus - TileCentroid T₀ =
      (1 / 2 : ℝ) • GaussianRealPoint
        (BandVectors.1 (q i.succ) (q 0) - BandVectors.1 (q 0) (q i.succ)))
    (hRplus : TileCentroid Rplus - TileCentroid T₀ =
      (1 / 2 : ℝ) • GaussianRealPoint
        (BandVectors.1 (q i.succ) (q 0) + BandVectors.1 (q 0) (q i.succ)))
    (hleft : TileString Cᵢ leftOrientation base Rminus Tminus left)
    (hright : TileString Cᵢ rightOrientation base Tminus Rplus right) :
    TileCentroid Rplus - TileCentroid Tminus =
        GaussianRealPoint
          ((⟨0, 1⟩ : GaussianInt) *
            BandVectors.1 (q i.succ) (q ((i + 2).succ))) ∧
    TileCentroid Tminus - TileCentroid Rminus =
        GaussianRealPoint
          (BandVectors.1 (q ((i + 1).succ)) (q i.succ)) ∧
    BoundaryString C₀ Cᵢ i orientation T₀ base Rminus Rplus
      (left.dropLast ++ right) := by
```
- **Verdict: DIFFERENT-SHAPE (corrected, D2).**
  - The concatenation conclusion is the paper's.
  - For c_i = 1, strings use one oriented six-step graph (diagonal steps), selected per **occurrence (q, i)** by
    `UnitOccurrenceOrientation`. This agrees with our "unit-parent case needs diagonal steps".
  - For c_i > 1, string adjacency is `TileTouching` (edge path).
- **Discrepancy to reconcile (1): offsets.**
  - Trellis proves cent(R_i^+) - cent(T_i^-) = i·v_ik and cent(T_i^-) - cent(R_i^-) = **+v_ji**.
  - D2 says the printed "v_ki, -v_ji" must be replaced. i·v_ik = ±v_ki depending on genealogy, and the printed minus sign
    is a typo for the displacement T_i^- -> R_i^-.
  - USES sec. 3 says "cent(R_i^+) - cent(T_i^-) = v_ki and cent(T_i^-) - cent(R_i^-) = -v_ji: I re-derived them ... they
    agree". Either our index or orientation conventions differ from Trellis's, or our re-derivation inherited the typo.
    Check REPORT 10.7 and the `annals_fig.py` R-tile formulas.
- **Discrepancy to reconcile (2): unit-string orientation.**
  - D2 states that "no function of the circle coordinate alone can make the required choice", with the root
    ((4,1+4i),(1,1+2i),(1,1),(0,-1)) as witness. The choice is forced by the literal restriction conclusion of Lemma 9.7.
  - Our c_i = 1 fix uses a "per-circle δ" (USES row 15, REPORT 10.8/10.15). Check whether our δ is per unit circle; if
    so, check it against this witness. It may instead be per child/occurrence, in which case there is no conflict.

### 1.15 Lemma 9.6 (adjacency induction, Ford/Diamond): `OdometerAdjacencyInduction`
```lean
theorem OdometerAdjacencyInduction :
    (∀ (C : BandCircle),
      (¬ ((∃ (g : BandPackingSymmetry) (P : FordFareyParameter),
              BandPackingSymmetryCircleAction g
                (FordCircleCoordinate P.p P.q) = C.1.1) ∨
            (∃ (g : BandPackingSymmetry) (K : DiamondParameter),
              BandPackingSymmetryCircleAction g
                (DiamondRecursiveQuadruple K 0) = C.1.1))) →
      (∀ (T T₀ : ProtoTile) (h h₀ : PartialOdometer),
        RightLatticeAdjacent C T T₀ h h₀ →
        ∀ (C' : BandCircle) (T' : ProtoTile) (h' : PartialOdometer),
          TileSubodometer C.1.1 C'.1.1 T T' h h' →
          (FootprintEdges T' ∩ FootprintEdges T₀).Nonempty →
          SubtileLatticeAdjacent C C' T₀ T' h₀ h') ∧
      (∀ (Cᵢ : BandCircle) (T T₀ : ProtoTile)
          (h h₀ : PartialOdometer),
        SubtileLatticeAdjacent C Cᵢ T₀ T h₀ h →
        ∀ (C' : BandCircle) (T' : ProtoTile) (h' : PartialOdometer),
          TileSubodometer C.1.1 C'.1.1 T₀ T' h₀ h' →
          (∃ x, x ∈ h'.domain ∧ x ∈ h.domain) →
          (((h'.domain : Set GaussianInt) ∩
              (h.domain : Set GaussianInt)).Subsingleton ∨
            (C' = Cᵢ ∧ LeftLatticeAdjacent Cᵢ T T' h h') ∨
            SubtileLatticeAdjacent Cᵢ C' T T' h h' ∨
            SubtileLatticeAdjacent C' Cᵢ T' T h' h))) ∧
    (∀ (C : BandCircle),
      (<C in a Ford or diamond orbit>) →
      (∀ (T T' : ProtoTile) (h h' : PartialOdometer),
        RightLatticeAdjacent C T T' h h' →
        OdometerCompatibility h h') ∧
      ∀ (Cᵢ : BandCircle) (T Tᵢ : ProtoTile)
          (h hᵢ : PartialOdometer),
        SubtileLatticeAdjacent C Cᵢ T Tᵢ h hᵢ →
        OdometerCompatibility h hᵢ) := by
```
- **Verdict: DIFFERENT-SHAPE (corrected), and it covers our use.**
  - Generic circles:
    - pairs sharing an edge are subtile-lattice adjacent;
    - the subtile case allows a **subsingleton (corner) intersection** alternative;
    - "left adjacent" is taken with the unit convention (R14-5 analogue).
  - Ford and Diamond orbits: compatibility is asserted **directly**, and the `.tex` says "No classification of all
    exceptional subodometer intersections is asserted".
  - This is the same shape as our finding: 9.6 as printed is false at Ford/Diamond, corner contacts are irrelevant, and
    only compatibility is needed (USES row 15).
- Deviations: the statement uses LeftLatticeAdjacent (D2); the proof closure has D1 and D2.

### 1.16 Def. 9.3 (subodometers, restriction, unit base value): definitions `TileOdometer`, `CurvatureOneOdometer`, `TileSubodometer`, `AncestorOdometer`; theorem `AncestorOdometerRestriction`
- **Unit base value (verbatim):**
  ```lean
  def CurvatureOneOdometer (z : GaussianInt) : PartialOdometer :=
    { domain := {0, 1, ⟨0, 1⟩, 1 + ⟨0, 1⟩}
      value := fun x => if x = 1 + ⟨0, 1⟩ then z.im else 0
  ```
  It is used for the circle `(1, 1 + 2 * z)`, through `TileOdometer.unit ... (htrans : OdometerTranslation h
  (CurvatureOneOdometer z)) : TileOdometer (1, 1 + 2 * z) T h`.
  - The value at 1+i is **Im z**, for C = (1, 1+2z). This is our corrected value (annals_minimal_checks D: "(A_C)_12 = Im(z)").
  - Hand check: center 1+2z and r = 1 give A_C = [[1+Re z, Im z],[Im z, -Re z]]. The mixed second difference
    h(1+i) - h(1) - h(i) + h(0) = Im z. ✓ **EXACT match with our corrected base, not the printed Im(z)/2.**
- **Restriction (USES row 11):** "Lap g_C at int of an iterated subtile = that subtile's own Lap; g_C on foot(S) =
  g_P(. - t) + affine".
  - `TileOdometer.decompose` requires `hvalue : ∀ i s x, x ∈ (hs i s).domain → h.value x = (hs i s).value x`, i.e. exact
    equality on sub-footprints.
  - `AncestorOdometer` / `AncestorOdometerRestriction` (`theorem AncestorOdometerRestriction (C C₀ ...) (ha :
    AncestorOdometer C C₀ T T₀ h h₀) : TileOdometer C T h := by`) give the iterated restriction.
  - `TileOdometerTranslationUniqueness` gives "= canonical parent odometer translated + affine" (1.17).
  - **Verdict: DIFFERENT-SHAPE, with all ingredients present.** "Lap at an interior point of an iterated subtile = parent's
    Lap" is not a standalone node. It is proved inline (induction (6)) in BandPeriodicSuperharmonicity and is a one-line
    corollary.
- The TileOdometer decomposition clauses are:
  - centroid offsets cent(T_i^±) - cent(T_0) = ±(1/2)(v_kj - i v_kj);
  - slope offsets ±(1/2)(a_kj + i a_kj);
  - pairwise `OdometerCompatibility`: disjoint domains, or a constant difference on the overlap;
  - footprints of the pieces inside the footprint of T_0.
  These are consistent with D2's displayed conventions. We did not compare them to the printed Def. 9.3 text, which we did
  not open.

### 1.17 Uniqueness of tile odometers up to translation (USES rows 9, 20): `TileOdometerTranslationUniqueness`
```lean
theorem TileOdometerTranslationUniqueness
    (C : CircleCoordinates) (T U : ProtoTile) (h g : PartialOdometer)
    (hC : 0 < C.1) (hT : TileOdometer C T h)
    (hU : TileOdometer C U g) :
    ∃! u : GaussianInt,
      T.cells = (TileTranslation U u).cells ∧
      (T.cells = ∅ → T.anchor = (TileTranslation U u).anchor) ∧
      ∃ a : GaussianInt, ∃ b : ℤ,
        (∀ x, x ∈ h.domain ↔ x - u ∈ g.domain) ∧
        ∀ x, x ∈ h.domain →
          h.value x = g.value (x - u) +
            a.re * x.re + a.im * x.im + b := by
```
- **Verdict: EXACT.**

### 1.18 Sec. 4, Lemmas 4.1/4.2/4.6 (Ford and Diamond odometers, Lap = 1 on the tile boundary): `FordLaplacianTable`, `DiamondLaplacianTable`; identification `FordTileOdometerRestriction`, `DiamondTileOdometerRestriction`, `Ford/DiamondExceptionalMatrixLatticeIdentification`
```lean
theorem FordLaplacianTable (P : FordFareyParameter) :
    (∀ x, FourNeighborLaplacian (FordOdometer P) x =
      FourNeighborLaplacian (FordOdometer P) (x + ⟨0, (P.q : Int)⟩) ∧
      FourNeighborLaplacian (FordOdometer P) x =
      FourNeighborLaplacian (FordOdometer P)
        (x + ⟨(P.q : Int), (P.q₁ : Int)⟩)) ∧
    (∀ x, x ∈ LatticeVertexBoundary (FordVertexDomain P.q) ->
      FourNeighborLaplacian (FordOdometer P) x = 1) ∧
    (1 < P.q -> ∀ x,
      1 <= x.re -> x.re <= (P.q : Int) - 1 ->
      1 <= x.im -> x.im <= (P.q : Int) - 1 ->
      let n := FordBoundaryMultiplicity P x
      (n = 2 -> FourNeighborLaplacian (FordOdometer P) x = 1) ∧
      (n = 3 -> FourNeighborLaplacian (FordOdometer P) x = 0) ∧
      (n = 4 -> FourNeighborLaplacian (FordOdometer P) x = -2)) := by

theorem DiamondLaplacianTable (K : DiamondParameter) :
    (∀ x, FourNeighborLaplacian (DiamondOdometer K)
        (x + ⟨0, (2 * K.1 : Int)⟩) =
          FourNeighborLaplacian (DiamondOdometer K) x ∧
      FourNeighborLaplacian (DiamondOdometer K)
        (x + ⟨(K.1 + 1 : Int), (K.1 : Int)⟩) =
          FourNeighborLaplacian (DiamondOdometer K) x) ∧
    (∀ x, x ∈ DiamondVertexDomains K false ->
      x ∉ DiamondVertexDomains K true ->
      FourNeighborLaplacian (DiamondOdometer K) x = 1) ∧
    (∀ x, x ∈ DiamondVertexDomains K true ->
      FourNeighborLaplacian (DiamondOdometer K) x =
        (if Even (x.re + x.im) then 1 else -1) -
          (if x.re = 0 then 1 else 0)) := by

theorem FordTileOdometerRestriction (P : FordFareyParameter) :
    exists h : PartialOdometer,
      TileOdometer (FordCircleCoordinate P.p P.q) (FordTile P.q) h /\
      (h.domain : Set GaussianInt) = FordVertexDomain P.q /\
      forall x, x ∈ h.domain -> h.value x = FordOdometer P x := by

theorem DiamondTileOdometerRestriction (K : DiamondParameter) :
    ∃ h : PartialOdometer,
      TileOdometer ((DiamondRecursiveQuadruple K) 0)
          (DiamondTile K.1) h /\
      (h.domain : Set GaussianInt) = DiamondVertexDomains K false /\
      FootprintVertices (DiamondTile K.1) =
        DiamondVertexDomains K false /\
      PartialOdometerSquares h = DiamondCellDomain K.1 /\
      (∀ x, x ∈ h.domain → h.value x = DiamondOdometer K x) /\
      PartialOdometerSlope h =
        some (((K.1 : Real) / 2), -((K.1 : Real) / 2)) := by

theorem FordExceptionalMatrixLatticeIdentification (P : FordFareyParameter)
    (C : BandCircle) (hC : C.1.1 = FordCircleCoordinate P.p P.q) :
    CircleMatrix C = FordPeakMatrix P.p P.q P.q_pos P.reduced ∧
      IntegralityLattice C = FordExceptionalLattice P := by

theorem DiamondExceptionalMatrixLatticeIdentification (K : DiamondParameter)
    (C : BandCircle) (hC : C.1.1 = (DiamondRecursiveQuadruple K) 0) :
    CircleMatrix C = DiamondPeakMatrix K ∧
      IntegralityLattice C = DiamondExceptionalLattice K := by
```
- **Verdicts:**
  - **Ford "W base" (Lap = 1 on ∂[0,q]^2): EXACT.**
  - **Ford 10.3 base:** n = 2, 3, 4 give 1, 0, -2, for every q. This covers our L13 values. Our App. A.2 "Ford base case
    with c4 > 0" open item should be compared against this table. Here n counts how many of the 4 boundaries ∂E_i
    contain x.
  - **Diamond W base:** Lap = 1 on T_k \ T'_k. We marked this CERT only (k <= 26); **Trellis proves it for all k**.
    - T_k = FootprintVertices(DiamondTile) by DiamondTileOdometerRestriction.
    - We did not separately check that T_k \ T'_k equals the boundary footprint vertices.
    - PeriodicBoundaryWebLaplacian (1.8) gives Lap = 1 on the boundary of every translate in any case.
  - **sec. 4 = sec. 9 identification** (our REPORT 9.6/9.7, not independently refereed): **EXACT**, via
    Ford/DiamondTileOdometerRestriction.
  - `FordOdometer` and `DiamondOdometer` are `Classical.choose` of uniqueness theorems; definitions are in sec. 2.
- Deviations: FordLaplacianTable, DiamondLaplacianTable and both TileOdometerRestriction nodes have no deviation in their
  closure.

### 1.19 Lemma 5.1 (lattice rules, base a-vectors): definition `RecursiveVectorSystem`; theorems `RecursiveVectorsExistUnique`, `IncomingSuperbasisRelation`, `VectorDeterminant`, `BandVectorOrientationDichotomy`, `ParentVectorsInTilingLattice`, `CircleMatrixIncomingVector`
```lean
def RecursiveVectorSystem
    (s : (CircleCoordinates → CircleCoordinates → GaussianInt) ×
      (CircleCoordinates → CircleCoordinates → GaussianInt)) : Prop :=
  let v := s.1
  let a := s.2
  let ii : GaussianInt := ⟨0, 1⟩
  (∀ C D, ¬ BandTangency C D → v C D = 0 ∧ a C D = 0) ∧
  (∀ z : GaussianInt,
    let q : Fin 4 → CircleCoordinates :=
      ![(1, 1 + 2 * z), (1, 1 + 2 * z + 2 * ii), (0, 1), (0, -1)]
    v (q 3) (q 2) = 0 ∧ v (q 2) (q 1) = -1 ∧ v (q 1) (q 3) = 1 ∧
    a (q 3) (q 2) = 1 ∧ a (q 2) (q 1) = -1 - z - ii ∧
    a (q 1) (q 3) = z + ii) ∧
  (∀ q : Fin 4 → CircleCoordinates, SemiProperQuadruple q →
    v (q 2) (q 0) = v (q 2) (q 1) - ii * v (q 3) (q 2) ∧
    v (q 0) (q 3) = v (q 1) (q 3) + ii * v (q 3) (q 2) ∧
    a (q 2) (q 0) = a (q 2) (q 1) + ii * a (q 3) (q 2) ∧
    a (q 0) (q 3) = a (q 1) (q 3) - ii * a (q 3) (q 2)) ∧
  (∀ C D : CircleCoordinates, PrimitiveVectorOrientation C D →
    v D C = ii * v C D ∧ a D C = -ii * a C D)

theorem IncomingSuperbasisRelation (q : Fin 4 → CircleCoordinates)
    (hq : ProperBandQuadruple q) :
    (∑ j : Fin 3, BandVectors.1 (q j.succ) (q 0)) = 0 ∧
    (∑ j : Fin 3, BandVectors.2 (q j.succ) (q 0)) = 0 := by

theorem VectorDeterminant (q : Fin 4 → CircleCoordinates)
    (hq : SemiProperQuadruple q) (hc : 0 < (q 1).1) :
    star (BandVectors.1 (q 1) (q 3)) * BandVectors.1 (q 2) (q 1) +
        BandVectors.1 (q 1) (q 3) * star (BandVectors.1 (q 2) (q 1)) =
      (-2 * (q 1).1 : ℤ) ∧
    Int.natAbs
        ((BandVectors.1 (q 3) (q 1)).re *
          (BandVectors.1 (q 2) (q 1)).im -
        (BandVectors.1 (q 3) (q 1)).im *
          (BandVectors.1 (q 2) (q 1)).re) =
      (q 1).1.natAbs := by
```
- **Verdict: EXACT or STRONGER for the rules we use.**
  - Recursion and superbasis.
  - |det| = c (e.lattice.determinant), in absolute value.
  - The genealogy sign: v_DC = ±i v_CD, from BandVectorOrientationDichotomy.
  - Parent vectors lie in Lambda_{C_i}.
  - a_{j0} = A_C v_{j0} for every semi-proper quadruple (CircleMatrixIncomingVector), which is the property the corrected
    base must satisfy.
- **Base-data note.**
  - Trellis's base (0-based, q = ((1,1+2z),(1,1+2z+2i),(0,1),(0,-1))) is a(q2,q1) = -1-z-i, a(q1,q3) = z+i,
    a(q3,q2) = 1, with v(q2,q1) = -1.
  - Hand check: A_{q1}·(-1,0) = -1-z-i, consistent with a = A v.
  - Under a literal reading "paper C_j = Trellis q j", these are the **negatives** of our corrected values
    (annals_minimal_checks D: 1+z+i, -z-i, -1).
  - Most likely this is a v-sign or indexing convention difference, since our v_21 is presumably +1. It is not a
    contradiction: both systems satisfy a = A v. Reconcile before quoting Trellis numbers next to ours.
  - The only entry of the form a(circle, child) with a positive-curvature child is (q2 -> q1). The other base entries
    involve lines, where A_C v is undefined.

## 2. Definition check (bodies verbatim, short)

| Definition | Body (verbatim, abbreviated where marked) | Matches paper / our usage? |
|---|---|---|
| FourNeighborLaplacian | `f (x + 1) + f (x - 1) + f (x + ⟨0, 1⟩) + f (x - ⟨0, 1⟩) - 4 * f x` (ℤ-valued) | Yes: Σ_{y~x}(f(y) - f(x)), the standard sign. |
| IntegerSuperharmonicRepresentative | `A.IsSymm ∧ QuadraticGrowthAtInfinity A g ∧ ∀ x, FourNeighborLaplacian g x ≤ 1` | Yes: the paper's convention is Lap g <= 1. |
| QuadraticGrowthAtInfinity | `∀ ε > 0, ∃ R, ∀ x, R ≤ |x|² → |(g x : ℝ) - LatticeQuadraticForm A x| ≤ ε * |x|²`, with `LatticeQuadraticForm A x = (1/2) vᵀ A v` | Yes: two-sided g = (1/2)xᵀAx + o(\|x\|²). Stronger than our one-sided growth use. |
| BoundedDifference | `∃ B : ℕ, ∀ x, Int.natAbs (f x - g x) ≤ B` | Yes: sup\|f - g\| < ∞. |
| BandCircle | `{C : BandGeneralCircle // 0 < C.1.1}`. BandGeneralCircle is a pair (c,w) ∈ ℤ×ℤ[i] occurring in a `SemiProperQuadruple` with c > 0, or (0,±1). The base is `![(1, 1 + 2 * z), (1, 1 + 2 * z + 2 * ⟨0, 1⟩), (0, 1), (0, -1)]` for all z ∈ ℤ[i], closed under rotate and successor. | Curvature-center coordinates (c, c·center). Because the base ranges over all z ∈ ℤ[i], B is the 2ℤ[i]-periodic family of band packings. This is consistent with the characterization: adding x1(x1-1)/2 - x2(x2-1)/2 or x1x2 preserves integer superharmonicity. Not checked against the printed definition of B. |
| CircleMatrix | `(2 : ℝ)⁻¹ • ![![E.radius + E.center.re, E.center.im], ![E.center.im, E.radius - E.center.re]]`, with center = w/c and radius = 1/c | Yes: A_C = (1/2)[[r+x1, x2],[x2, r-x1]]. Hand-checked against FordPeakMatrix (1/q²)[[1,pq],[pq,0]] and against DiamondPeakMatrix at k = 1, i.e. (4,1+4i). |
| IntegralityLattice | `carrier := {u \| ∀ i : Fin 2, ∃ n : ℤ, (A_C *ᵥ u) i = n}` | Yes: L_C = {v : A_C v ∈ ℤ²}. |
| TilingLattice | `if C.1.1.1 = 1 then ⊤ else AddSubgroup.closure {u \| ∃ q, SemiProperQuadruple q ∧ q 0 = C.1.1 ∧ (∀ j, (q j.succ).1 < C.1.1.1) ∧ ∃ j : Fin 3, u = BandVectors.1 (q j.succ) (q 0)}` | Yes: Lambda_C is generated by the incoming parent vectors v_i0, and is ℤ² for c = 1. |
| ProtoTile | `structure ProtoTile where cells : FiniteTile; anchor : GaussianInt` | The anchor only matters for the empty (line) prototile. |
| FootprintVertices | if cells nonempty: `{v \| ∃ x ∈ T.cells, v = x ∨ v = x + 1 ∨ v = x + ⟨0, 1⟩ ∨ v = x + 1 + ⟨0, 1⟩}`, else `{T.anchor}` | Yes: corners of closed unit squares. |
| BoundaryFootprintVertices | if nonempty: `{v \| ∃ e ∈ BoundaryFootprintEdges T, v ∈ e}`, else `{T.anchor}`. BoundaryFootprintEdges are unit edges with exactly one adjacent cell in T. | Yes: vertices on the topological boundary. Line parents contribute {anchor} (see the 1.9 caveat). |
| LatticeTile / TopologicalDisk | `TopologicalDisk (TileRealization T)` = `Nonempty (closedBall 0 1 ≃ₜ S)`, with the realization a union of closed unit squares | Yes: "tile = disc". |
| ExactTileTiling | `(∀ T ∈ F, LatticeTile T) ∧ ∀ x : LatticeCell, ∃ T ∈ F, x ∈ T.cells ∧ ∀ U ∈ F, x ∈ U.cells → U = T` | Yes. |
| TileBordering (adjacency, roots) | `Disjoint T.cells U.cells ∧ (BoundaryFootprintEdges T ∩ BoundaryFootprintEdges U).Nonempty` | Edge adjacency (D1). Matches our EDGE reading; a corner contact is not adjacency. |
| TileTouching (strings, T3–T5) | Nonempty disjoint cells ∧ `SimpleGridPath (BoundaryFootprintVertices T ∩ BoundaryFootprintVertices U) (BoundaryFootprintEdges T ∩ BoundaryFootprintEdges U)`, or an anchored empty tile on the other's boundary | The paper's "touching = simple path" (l.1083), made strict: a stray corner in the vertex intersection breaks the simple path. |
| TileOdometer | Inductive: `line` (singleton domain); `unit` (`OdometerTranslation h (CurvatureOneOdometer z)` on `(1, 1 + 2*z)`); `decompose` (ProperBandQuadruple q, BandPrototile, six sub-odometers, cell union, footprint inclusion, centroid ±½(v_kj - i v_kj), equal values, pairwise `OdometerCompatibility`, slope ±½(a_kj + i a_kj)) | Def. 9.3 with the **corrected base Im z**. Compatibility is `Disjoint domains ∨ ∃ c, ∀ x ∈ both, h₂ x - h₁ x = c`. |
| BandPrototile | The same inductive skeleton without odometers | Def. 7.1. |
| GlobalOdometerExtends | `∃ c : ℤ, ∀ x, x ∈ h.domain → g x = h.value x + c` | As used. |
| PartialOdometerSlope | Average over the domain's squares of the discrete gradient `((h(x+1)-h(x)+h(x+1+i)-h(x+i))/2, ...)` | We did not compare it with the paper's slope definition. It is used only in adjacency notions. |
| FordFareyParameter | p, q > 0, coprime; Farey parents (p1,q1), (p2,q2) with p = p1+p2, q = q1+q2, p1 q - q1 p = 1, p2 q - q2 p = -1, q1 < q, q2 > 0; for q = 1, the parents (1,0) and (p-1,1) | Yes. Ford circle coordinate `((q*q), ⟨1, 2*p*q⟩)`. |
| FordOdometer | `Classical.choose FordOdometerFamilyExistsUnique P`. The unique family with: g = x1(x1-1)/2 + p x1 x2 for q = 1; g = ⌈p x1 x2 / q⌉ on `FordDoubledBoundary` (vertices of [0,q]² outside [2,q-2]²); three quasi-periodicity laws; and the Farey recursion on four vertex domains | Our "Ford formula g_{p,1} = x1(x1-1)/2 + p x1x2" matches. For q = 3 the doubled boundary is all of [0,3]², which matches our App. A.1 table ⌈x1x2/3⌉. |
| FordExceptionalLattice | `AddSubgroup.closure {v \| v = ⟨0, -q⟩ ∨ v = ⟨q, q₁⟩}` | Identified with L_C by FordExceptionalMatrixLatticeIdentification. |
| DiamondOdometer / Lattice / PeakMatrix | Unique g with three cocycle laws and an explicit formula on T_k; lattice `closure {⟨0,-2k⟩, ⟨k+1,k⟩}`; matrix `(1/2)•[[k/(k+1),1],[1,(1-k)/k]]`. The diamond circle is `(2k(k+1), (2k²-1) + 2k(k+1)i)`. | k = 1 gives (4,1+4i), k = 2 gives (12, 7+12i). Our curvature-12 example w = 17+12i is presumably a symmetry image; Trellis handles symmetry orbits via BandPackingSymmetry. |
| Unit-circle base value | `value := fun x => if x = 1 + ⟨0, 1⟩ then z.im else 0` for C = (1, 1+2z) | **= Im z (our corrected value), not Im(z)/2.** |

## 3. Targets not found as a single node

- "No vertex in 4 tiles" for T_C + Lambda_C: there is no standalone statement. It is the composite of
  BandRegularTranslatePeriodicComplex and AffineTriangularNoFourfoldCellOwners (1.3).
- Prop. 4.3 in the f-form for g_{p,q}: there is no standalone node. It is the composite of FordExceptionalMaximality,
  FordLaplacianTable and SufficientBoundedMaximality (1.6).
- Lambda-periodicity of Lap g as a standalone node: none; it is a one-line consequence of the cocycle.
- Laplacian locality under the sec. 9 restriction (USES row 11) as a standalone node: none; it is proved inline in
  BandPeriodicSuperharmonicity.
- c.isolatetwin, c.applytop, c.doubledecomp (Q_4^- = S_4^+), and "union of five tilde tiles is a disc" (USES rows 2–7):
  no node with these names or shapes. They are internal to Trellis's own (different) T1–T6 proof.
- Lemma 5.1(d) in the form "2 v·a = …": not located as a separate statement. The determinant and a = A v are present.
- k <= 4 at interior points of T_P for all circles: not found as one statement (see the 1.9 caveat).

## 4. Items to reconcile before citing Trellis

1. **Lemma 8.1 offsets.** Trellis proves cent(T_i^-) - cent(R_i^-) = +v_ji and cent(R_i^+) - cent(T_i^-) = i v_ik.
   Our USES sec. 3 states -v_ji and v_ki, "re-derived". Check our conventions in REPORT 10.7 and `annals_fig.py`.
2. **Unit strings.** Trellis says no per-unit-circle choice of diagonal is compatible with Lemma 9.7's restriction
   conclusion; its witness is the root ((4,1+4i),(1,1+2i),(1,1),(0,-1)). Check our "per-circle δ" (REPORT 10.8/10.15).
3. **Sec. 5 base a-vectors.** Trellis's values are the negatives of ours under naive index matching. Most likely a
   convention difference; both satisfy a = A_C v.
4. **Lemma 10.3 bound.** Trellis's table is silent for k >= 5. Make sure our k <= 4, or the cell-disjointness of distinct
   subtiles, is cited. *Resolved:* k <= 4 is proved (sec. 7.3).
5. **Hypotheses for our own g_C.** Using Trellis's 10.2-remark, 10.3 and 10.5 for our g_C requires our tile odometers to
   satisfy Trellis's `TileOdometer` (Def. 9.3 with base Im z and Trellis's centroid/slope sign conventions; cf. item 1),
   plus `GlobalOdometerExtends` and the Lambda cocycle.
   - The simpler route: cite the statements for Trellis's canonical g (BandPeriodicOdometer). Then transfer to our g_C by
     TileOdometerTranslationUniqueness, or argue directly in Trellis's objects.

## 5. Machine-checked bridge (`TrellisBridge/`, in CI via `lean-trellis.yml`)

`TrellisBridge/` is a separate Lake project (`require tablet` at the pin, Lean v4.33.0). It is not in lines/L8's
default target; it is built and axiom-checked by `.github/workflows/lean-trellis.yml`, which fetches Trellis at the pin through the `git` require
(first green run https://github.com/pkeppeler/pj-abelian/actions/runs/49285120764). It was first compiled locally with `lean` against the pinned clone's build. Each theorem only applies Trellis nodes; nothing is copied.

| bridge theorem (`L8Bridge.`) | our use | proved from | axioms |
|---|---|---|---|
| `ford_maximality_fform`, `diamond_maximality_fform` | Prop. 4.3 f-form | `Ford/DiamondExceptionalMaximality` + periods from `Ford/DiamondLaplacianTable` + `SufficientBoundedMaximality` | standard 3 |
| `web_lap_eq_one`, `web_lap_ge_one`, `canonical_web` | remark after 10.2 (USES row 13): Lap g = 1 (>= 1) on the web; existence for every band circle | `PeriodicBoundaryWebLaplacian`, `BandPeriodicOdometer` | standard 3 |
| `interior_lower_bound` | Lemma 10.3 lower bound (USES row 12), k in {2,3,4}: Lap g >= 3 - k - 1[cent] | `BandOdometerInteriorTable` | standard 3 |
| `interior_count_le_four`, `interior_lower_bound_all`, `lower_bound_transfer_all` | **row 12 for every k >= 2** (k <= 4 at every interior point; sec. 7.3) | `P4120_T1_RootNormalization` + Ford/Diamond/general nodes, sec. 7.3 | standard 3 |
| `maximality_fform`, `canonical_maximality` | Lemma 10.5, f-form | `BandOdometerMaximality`, `BandOdometerTheorem` | standard 3 |

"standard 3" = `[propext, Classical.choice, Quot.sound]` (`#print axioms`, `TrellisBridge/AxiomCheck.lean`).

**k >= 5 is closed in Lean** (sec. 7.3, `InteriorCount.lean`). The earlier note here ("no Trellis statement gives
cell-disjointness") was superseded by the sec. 7.2 search, which found it in `P4339_T1_PrecursorSupportGeometry`.

**Scope caveat.** The hypothesis-form theorems apply to *Trellis's* `TileOdometer`; using them for our g_C needs
reconcile item 4 below (sec. 4/6).

## 6. Reconcile items: verdicts (supersedes the open items of secs. 1.14, 1.15 and 4)

Scripts and logs: `tools/trellis_recon/` (run against lines/L23; reproduced in this session).

**Correction (orchestrator review, after merging integration at 1e47718).** An earlier version of this section said
"REPORT 10.7 / 10.8 / 10.15 and the per-circle δ are dangling". That was wrong. REPORT 10.3 (S81), 10.7 (M10), 10.8 (M11)
and 10.15 (M24) exist, and 10.15 (2)-(3) defines δ = ±v(U, C_i) by the unit circle's **role** in C0's gap. That is per
occurrence, and it matches the witness below.
- **Cause of the miss:** the reconcile search (grep over `lines/L23/REPORT.md` and `USES.md`) ran on the working tree of
  `claude/line-L8-lean`. That tree still had the L23 files from an old merge (REPORT.md at 05a6de8, 593 lines; 3545 lines
  on the integration branch).
- **Rule from now on:** before auditing another line's files, run `git fetch` and fast-forward to the integration branch
  (or read through `git show origin/claude/sleepy-newton-ik980m:<path>`), and record the commit read.
- **What was stale in L23:** the M6 bullet in REPORT 9.4. L23 has since marked it superseded (9d36e57).

| item | verdict | one-line reason |
|---|---|---|
| 1. Lemma 8.1 offsets | **CONVENTION ONLY** (plus offset); **our USES sec. 3 text is stale** (minus offset) | Trellis's i·v_ik and +v_ji are exactly what our symbolic computation gives; USES l.91 still has the paper's -v_ji typo |
| 2. unit-string diagonal | **AGREES**: our δ (REPORT 10.15) is per occurrence (role in C0's gap), like Trellis's `UnitOccurrenceOrientation` | the witness confirms the choice must be per occurrence; only the superseded M6 text in REPORT 9.4/9.5 treated 8.1 at c_i = 1 as a pure planar lemma |
| 3. sec. 5 base a-vectors | **CONVENTION ONLY**: (v, a)_ours = -(v, a)_Trellis, same indices | the global sign flip only swaps the T_i^+ / T_i^- labels |
| 4. TileOdometer transfer | **route chosen: cite Trellis's canonical g**; our h_0 meets `TileOdometer` clause by clause to c <= 1500 | general c is Trellis's `BandPeriodicOdometer`; transfer by `TileOdometerTranslationUniqueness` |

**1. Offsets.**
- **Trellis** (`BoundaryStringConcatenation`), with `i : Fin 3` = paper index i+1, `q 0` = C_0 and `BandVectors.1 X Y` = v_XY:
  - cent(R_i^+) - cent(T_i^-) = i·v_ik;
  - cent(T_i^-) - cent(R_i^-) = v_ji.
- **Hypotheses:** its `hminus`, `hRminus` and `hRplus` are literally ours (`endpoints()` in L23 `annals_strings_sym.py`).
- **Our basis** (`o81sign.py`, L23 `annals_96sym.py`) gives exactly these for i = 1, 2, 3.
  - Against v_ki, the plus offset is +v_ki for i = 2, 3 and -v_ki for i = 1.
  - This is the genealogy sign: v(child, parent) = i·v(parent, child), the same rule as Trellis `RecursiveVectorSystem`.
  - REPORT 9.4 ("v_ki up to the common sign", "+v_ji, typo e.rioffset") and USES row 15 are right.
- **Fixes for L23 (not edited by L8; L23 has applied them, 9d36e57):**
  - USES sec. 3, l.91, still reads "v_ki ... -v_ji ... they agree". This is pre-M6 text that inherited the paper's typo.
    It should read "+v_ji; i·v_ik (= ±v_ki by genealogy)".
  - USES also says `annals_fig.py` builds its R tiles "from these formulas". It does not: it uses the e.leftdecomp shifts
    by v_i0 (annals_fig.py l.32-37).

**2. Unit strings.**
- **Trellis:** `UnitOccurrenceOrientation` is a relation on an occurrence (q, i, side), not on a circle.
  `UnitOccurrenceOrientationUnique` gives existence and uniqueness.
- **Ours:** REPORT 10.15 (M24) (2)-(3): the string graph of a unit circle C_i is the grid plus ±δ, with δ = ±v(U, C_i),
  where U is the other unit circle bounding C0's gap. "Lower/upper" is the **role** of C_i in that gap (δ = 1+i or
  1-i), and each unit circle plays both roles.
  - So δ is per occurrence, not per circle.
  - Lemma 8.1 at c_i = 1 under δ is [proved], with [cert] on 1,432 instances to 1500 (REPORT 10.15 (3)); see also 10.8 (M11).
  - `annals_odo.py` glues the six subodometers directly and never builds strings.
- **Witness** (`witness.py`, root (4,1+4i)):
  - our string steps give a diagonal in E_+ for the U_0 string ((0,1), then (1,1));
  - they give E_- for the U_i string ((1,-1), then (0,-1));
  - the other diagonal would pass through the sibling's square.
  - Since the v's do not depend on z, the same circle (1,1+2i) plays U_0 in another root, so a per-circle rule fails.
    That half is inferred, not run.
- **Consequence:** none for our current record. The pure-planar reading of 8.1 at c_i = 1 was in REPORT 9.4/9.5's M6 text,
  which 10.8/10.15 already corrected. That text is now marked superseded.
  - Trellis's `BoundaryStringConcatenation` (`horientation` hypotheses) + `UnitOccurrenceOrientationUnique` is an
    independent Lean proof of the same corrected form.
  - Row 15 is not blocking, and existence for all c is Trellis's `BandPeriodicOdometer` anyway (item 4).

**3. Base a-vectors.**
- **Same base and indices.** Our `annals_odo.py` base ((1,1+2z),(1,1+2z+2i),(0,1),(0,-1)) is literally Trellis's `q 0..3`.
- **The values are exact negatives:**
  - ours: v21 = 1, v32 = 0, v13 = -1; a21 = 1+z+i, a32 = -1, a13 = -z-i;
  - Trellis: v(q2,q1) = -1, v(q3,q2) = 0, v(q1,q3) = 1; a = -1-z-i, 1, z+i.
- **The negation propagates:** our quadruple moves are exactly Trellis's `rotate` and `successor`, and the recursions and
  reversal rule are the same linear maps, so the sign flip holds on every quadruple.
- **Effect on what we use:**
  - a = A_C v: linear, so it still holds.
  - Lemma 5.1(d) and the determinant: quadratic, so unchanged.
  - Lambda_C: unchanged.
  - Def. 9.3 base Im z: independent of v.
  - Centroid and slope offsets ±½(v - iv), ±½(a + ia): they flip together, which swaps the labels T_i^+ and T_i^-. The
    labels are existential in `TileOdometer.decompose`.
- **No statement of ours changes.**

**4. TileOdometer transfer.**
- **Uniqueness** (`TileOdometerTranslationUniqueness`, verbatim core): for `0 < C.1`, two `TileOdometer C` pairs (T, h)
  and (U, g) give a unique u with T.cells = (U + u).cells and h(x) = g(x - u) + affine on the domain.
- **Our h_0 against `TileOdometer (q 0) T_0 h_0`** (dictionary: piece i ↔ our idx i+1; `S i true` ↔ our (i+1, −)):
  - unit clause: our `unit_quad` is `CurvatureOneOdometer z`;
  - cells, footprint, and equal values: by construction and gluing;
  - centroid, line-point and slope clauses: `tocheck.py`, **0 failures over 4,024 circles (one vertical period), c ≤ 1500,
    1,796 line pieces**.
- **For all c:** we cite Trellis's canonical (T, h, g) from `BandPeriodicOdometer`, so the bridge's hypothesis forms
  apply to it.
- **Our g_C is a cross-check to 1500.** Lap is affine-invariant, so the web, 10.3 and 10.5 statements transfer to any g
  that equals Trellis's g up to translation plus affine.
- **Not written:** "same tile odometer + same Lambda-cocycle ⇒ same g up to affine". This is a short argument using
  T_0 + Lambda covering Z² and `GlobalOdometerExtends`. It is needed only if we insist on our own g_C rather than
  Trellis's.

**What this changes for our chain (USES rows):**
- **Row 13 (web):** closed in Lean (`L8Bridge.canonical_web`) for Trellis's g, every band circle.
- **Row 12 (10.3 lower bound):** closed in Lean for k ∈ {2,3,4} (`L8Bridge.interior_lower_bound`). k ≥ 5 rests on
  row 8. *Update (sec. 7.3):* k ≤ 4 is proved, so row 12 holds for every k ≥ 2 (`interior_lower_bound_all`).
- **Prop. 4.3 f-form and Lemma 10.5:** in Lean.
- CI: since run https://github.com/pkeppeler/pj-abelian/actions/runs/49285120764, everything in this section is built and axiom-checked by `.github/workflows/lean-trellis.yml`.

## 7. Uniqueness lemma (item 4) and the cell-disjointness search (orchestrator task after b556428)

### 7.1 Same tile odometer + same Lambda-cocycle ⇒ same g up to affine: **PROVED** (`TrellisBridge/TrellisBridge/Unique.lean`; CI: `lean-trellis.yml`)

| theorem (`L8Bridge.`) | statement | axioms |
|---|---|---|
| `extension_unique` | two g extending the same h (domain = footprint of T), both weak Lambda_C-cocycles (g(x+v) = g x + ⟨x, a_v⟩ + K_v, A_C v = a_v), with T + Lambda_C covering Z²: g₁ = g₂ + const | standard 3 |
| `odometer_unique_affine` | (T₁,h₁,g₁), (T₂,h₂,g₂) any two `TileOdometer`s of one band circle with cocycle extensions, T₁ + Lambda_C an exact tiling: g₁ x = g₂(x - u) + ⟨a, x⟩ + c (via `TileOdometerTranslationUniqueness`) | standard 3 |
| `lap_translate_affine` | Lap(g(· - u) + affine)(x) = Lap g(x - u) | propext, Quot.sound |
| `lap_eq_canonical` | **row 13 for our g:** any such g₁ has Lap g₁(x) = Lap g(x - u) for Trellis's canonical g, and Lap g₁ = 1 on the u-translate of the web | standard 3 |
| `lower_bound_transfer` | **row 12 (k ∈ {2,3,4}) for our g, c > 1:** Lap g₁(x + u) ≥ 3 - k - 1[cent] at interior points of the canonical tile, k counted over its six occurrences (decomposition data from the canonical `TileOdometer.decompose`) | standard 3 |
| helpers `weakCocycle_of_cocycle`, `cocycle_vec_eq`, `covers_of_tiling` | | standard 3 |

**Proof idea.**
- d = g₁ - g₂ is constant on the footprint of T.
- d(y + v) = d(y) + D_v for v ∈ Λ_C, since the cocycle vectors agree (both equal A_C v).
- Every cell x lies in some T + v, so x, x+1 and x+i are all corners of that translate. Hence d(x+1) = d(x) = d(x+i), and
  d is constant.
- This needs no adjacency or generation facts about Λ_C.

**What our g_C must satisfy to inherit rows 12 and 13:** extend some Trellis `TileOdometer` of C (with domain =
footprint), have T + Λ_C an exact tiling, and satisfy the Λ_C-cocycle. *Correction after R29 (sec. 9):* the transfer
theorems of this section put the bounds at points of a canonical tile T + u, not at our tile's points with our
subtiles. Rows 12 and 13 for our g_C at our own tile are given by `own_interior_lower_bound` and `own_web_lap_eq_one`
(sec. 9), which need only "our h_0 is a `TileOdometer`", "g_C extends it" and, for row 13, the weak cocycle.
- Our tile odometers meet `TileOdometer` clause by clause to c ≤ 1500 (sec. 6, item 4).
- For general c, the identification of our recursive construction with a `TileOdometer` is the remaining
  statement-level match. It is checked to 1500, not proved.

### 7.2 Cell-disjointness of the six subtile occurrences (needed to exclude k ≥ 5): **PARTIALLY FOUND, not proved in the bridge**

Searches run over Trellis's 1232 `Tablet/*.lean` at the pin, on theorem *statements* (text from `theorem` to `:= by`):
1. Statements mentioning `BandSubtileOccurrence` and `Disjoint` or a count bound: **none**.
2. Statements with an intersection of the two paired occurrences (`(P 0 true).cells ∩`, etc.): one hit,
   `P4339_T1_PrecursorSupportGeometry`.
3. Statements mentioning `TileArea` (19 nodes, read): `BandModifiedOrbitArea` and `BandModifiedCellPartition` give
   area counting and a unique-owner partition for the *periodic* modified interpretation. They do not apply directly
   to the six occurrences.
4. The interior-point geometry nodes used by `BandOdometerInteriorTable` (`P4120_T1_RootNormalization`,
   `P4120_T1_FordGeometry`, `P4120_T1_DiamondGeometry`, `P4120_T1_GeneralDescent`): read in full.

Findings:
- **Reduction exists.** `P4120_T1_RootNormalization` maps every interior point of every proper quadruple to one of three
  cases, preserving k, the centroid flag and Lap:
  - a Ford root with q > 1;
  - a Diamond root with k > 1;
  - an ordered general configuration (`BandOrderedGeneralConfiguration`).
- **Ford: k ≤ 4 is in Trellis.** `P4120_T1_FordGeometry` gives k = `FordBoundaryMultiplicity P y`, the cardinality of a
  filter of `Fin 4`, so k ≤ 4. Its hypotheses are T = FordTile + u plus the occurrence hypotheses.
- **Ordered general: disjointness is in Trellis.**
  - `P4339_T1_PrecursorSupportGeometry` gives `Disjoint (cert.P i s).cells (cert.P j t).cells` for (i,s) ≠ (j,t),
    not both i = j = 0, and `(cert.P 0 true).cells ∩ (cert.P 0 false).cells = cert.O.cells`.
  - Any occurrence family S has `(S i s).cells = (cert.P i s).cells`, by `BandPrototileCentroidUnique`. The occurrence
    hypothesis fixes the centroid.
  - A certificate exists by `BandOrderedGeneralLayout`. Its smaller-circle hypotheses are discharged by
    `BandTileSimultaneousInduction`, as in Trellis's own proof of `BandOdometerInteriorTable`.
  - With one further planar lemma, this would give k ≤ 1 outside {2,3,4} in this case. The lemma: a footprint vertex not
    on the tile boundary has all four incident cells in the tile.
- **Diamond (k > 1): not found.** `P4120_T1_DiamondGeometry` gives k ≠ 3 and the k = 2 and k = 4 data, but no bound and
  no disjointness.

**Status (superseded by sec. 7.3).** The search above set the route; sec. 7.3 carries it out, including Diamond.

### 7.3 k ≤ 4 at every interior point; row 12 for every k ≥ 2: **PROVED** (`TrellisBridge/TrellisBridge/InteriorCount.lean`; CI: `lean-trellis.yml`)

Orchestrator task after 7a3991b. All theorems `[propext, Classical.choice, Quot.sound]` (`AxiomCheck.lean`), no `sorry`.
Compiled against the pin (Lean v4.33.0, Mathlib db584cd), locally and in CI (`lean-trellis.yml`).

| theorem (`L8Bridge.`) | statement | from |
|---|---|---|
| `footprint_incident_cell`, `boundary_incident_cell` | a footprint (resp. boundary) vertex of a nonempty tile has one of its 4 incident cells in the tile | definitions of `FootprintVertices`, `BoundaryFootprintEdges` |
| `interior_all_incident` | **planar lemma:** a footprint vertex not on the boundary has all 4 incident cells in the tile | `P3161_T2_IncidentBoundary` |
| `diamond_cell_re` | every cell of `DiamondCellDomain m` has re in [-m, m-1] | definition |
| `general_descent_count_le_one` | ordered general: x interior to `cert.P i s` ⇒ at most one parent has x on its boundary (only (0, !s) can) | planar lemma + disjointness clause of `P4339_T1_PrecursorSupportGeometry`; nonempty parents from `LatticeTileGridStructure` |
| `general_count_le_four` | ordered general regime: k ≤ 4 | `BandOrderedGeneralLayout` (side conditions discharged by `BandTileSimultaneousInduction`, as in Trellis's proof of `BandOdometerInteriorTable`), occurrence ↔ parent transfer by `BandPrototileCentroidUnique`, `P4120_T1_GeneralDescent` |
| `diamond_count_le_four` | Diamond regime (K > 1): k ≤ 4 | `P4194_T1_DiamondBoundaryLedger`: im ≠ m ⇒ k ≤ 1; on im = m, k = 0 / 2 / 4 for \|re\| ≤ m-3 / = m-2 / = m-1, and `diamond_cell_re` on the incident cells y, y-1 rules out \|re\| ≥ m |
| `interior_count_le_four` | **every proper band tile, every interior footprint vertex: k ≤ 4** | `P4120_T1_RootNormalization` (k preserved); Ford: k = `FordBoundaryMultiplicity` = a filter of `Fin 4` (`P4120_T1_FordGeometry`) |
| `interior_lower_bound_all` | **row 12, every k ≥ 2:** Lap g ≥ 3 - k - 1[cent] | `interior_count_le_four` + `interior_lower_bound` |
| `lower_bound_transfer_all` | row 12, every k ≥ 2, for any g₁ extending a `TileOdometer` of C (c > 1) with the Λ_C-cocycle | as `lower_bound_transfer` (sec. 7.1) |

**Diamond search (as asked):** files matching `*Diamond*{Geometry,Multiplicity,Boundary}*` at the pin are
`DiamondOpposingBoundaryStarLocalization`, `DiamondTileGeometry`, `P4120_T1_DiamondGeometry`,
`P4194_T1_DiamondBoundaryLedger`, `P4261_T2_DiamondBoundary`, `P4564_T2_DiamondGeometry`,
`P5491_T1_DiamondParentBoundary`, `P5491_T1_DiamondRightBoundary`. `P4194_T1_DiamondBoundaryLedger` (used internally
by `P4120_T1_DiamondGeometry`, whose statement drops its `k ≤ 1` and `k = 0` clauses) is the one needed; the others were
not read. No direct DiamondTile argument and no use of our row 8 was needed.

**Consequences.**
- USES row 12 for Trellis's `TileOdometer`s holds for every k ≥ 2, with no input from our row 8 ("subtiles overlap only in
  Q"). Row 8 is no longer needed for the k ≥ 5 exclusion on the Trellis side.
- For our g_C the same holds through `own_interior_lower_bound` (sec. 9; not through `lower_bound_transfer_all`,
  see R29), with the same scope caveat as sec. 7.1: our recursive
  construction is identified with a `TileOdometer` to c = 1500 (checked), not for all c.
- Row 8 as a statement about *cells* (all six occurrences disjoint except the (0,±) pair) is proved here only in the
  ordered general regime (`P4339_T1_PrecursorSupportGeometry`). The count bound does not need it in the Ford or Diamond
  regimes.

## 8. Complete bridge theorem table, with canonical instances (for the referee)

All theorems are in `TrellisBridge/TrellisBridge/*.lean`, namespace `L8Bridge`. They are built and
axiom-checked in CI by `.github/workflows/lean-trellis.yml` (Lean v4.33.0, Mathlib db584cd, Trellis pin 45094b2; first green run https://github.com/pkeppeler/pj-abelian/actions/runs/49285120764).
`AxiomCheck.lean` lists all 42; the workflow fails if a declared theorem is missing from it. Every
theorem depends on exactly [propext, Classical.choice, Quot.sound], except `lap_translate_affine`, which depends on
[propext, Quot.sound]. No file contains `sorry`.

Notation:
- "canonical data of C" means `(T, h, g)` from Trellis's `BandPeriodicOdometer C`.
- "cocycle" means: for every v ∈ Λ_C there is an a with A_C v = a and g(x+v) = g x + ⟨x, a⟩ + g v.
- k(x) = #{(i,s) : x ∈ ∂S_{i,s}}, the number of subtile boundaries through x.
- "interior" means a footprint vertex of T that is not a boundary footprint vertex.

### 8.1 Main statements

| theorem | file | Lean statement, in words | replaces | canonical instance |
|---|---|---|---|---|
| `ford_maximality_fform P` | Bridge | for every f ≥ FordOdometer P with Δf ≤ 1, f - FordOdometer P is bounded | Annals Prop. 4.3 f-form, Ford circles | none needed: no hypotheses beyond P |
| `diamond_maximality_fform K` | Bridge | the same for DiamondOdometer K | Prop. 4.3 f-form, Diamond circles | none needed |
| `web_lap_eq_one C T h g …` | Bridge | if T is a band prototile of C, h a `TileOdometer` on T, g extends h, and g is a cocycle, then Δg = 1 on ∂(T + v) for every v ∈ Λ_C | USES row 13 (remark after Lemma 10.2) | `canonical_web` |
| `web_lap_ge_one` | Bridge | the same with Δg ≥ 1 | USES row 13, the form our chain cites | `canonical_web` (its = 1 implies ≥ 1) |
| `canonical_web C` | Bridge | every band circle C has canonical data, satisfying all hypotheses of `web_lap_eq_one`, with Δg = 1 on the web | row 13 for every band circle | is the canonical instance |
| `interior_lower_bound …` | Bridge | for T with a `TileOdometer` and any decomposition data (q, S, hs) with the occurrence, cell-union, sub-odometer and restriction hypotheses: at interior x with k ∈ {2,3,4}, Δg(x) ≥ 3 - k - 1[x = centroid] | USES row 12, k ≤ 4 | via `canonical_interior_lower_bound` |
| `interior_count_le_four …` | InteriorCount | the same hypotheses without hs and hsub: k(x) ≤ 4 at every interior x | Annals' implicit k ≤ 4 in Lemma 10.3; our row 8's use for k ≥ 5 | via `canonical_interior_lower_bound` |
| `interior_lower_bound_all …` | InteriorCount | the hypotheses of `interior_lower_bound`, with k ≥ 2 in place of k ∈ {2,3,4}: same bound | **USES row 12, every k ≥ 2** | `canonical_interior_lower_bound` |
| `canonical_interior_lower_bound C` | Canonical | for every band circle C, the canonical data satisfies the base hypotheses, and either (a) or (b) holds. (a) there are (q, S, hs) with q proper, q 0 = C, and every hypothesis of `interior_lower_bound_all` discharged, and the bound holds at every interior x with k ≥ 2. (b) c ≤ 1 and T has no interior footprint vertex. | **row 12 for every band circle** (Trellis's g) | is the canonical instance |
| `canonical_decomposes C (1 < c) T h hodo` | Canonical | if c > 1, every `TileOdometer` of C comes from a proper quadruple q with q 0 = C, so case (a) above applies | non-vacuity of (a) for c > 1 | n/a |
| `maximality_fform C T h g …` | Bridge | if T is a lattice prototile, h is a `TileOdometer` with domain = footprint, g extends h, T + Λ_C tiles exactly, g is a superharmonic representative, and g is a cocycle: every f ≥ g with Δf ≤ 1 has f - g bounded | Annals Lemma 10.5, f-form | `canonical_maximality_instance` for c > 1. For c = 1 there is none, because the c = 1 lattice-tile and tiling facts are proved inline in `BandOdometerTheorem` and not exported as a node. `canonical_maximality` gives the conclusion for every c. |
| `canonical_maximality C` | Bridge | for every band circle there is a superharmonic representative g that is an Λ^int-cocycle and is maximal in the f-form | Lemma 10.5 / Thm 1.2 existence, every band circle | is an instance (`BandOdometerTheorem`) |
| `canonical_maximality_instance C (1 < c)` | Canonical | the canonical data satisfies every hypothesis of `maximality_fform` (lattice tile, domain, exact tiling, representative, cocycle, weak cocycle) and its conclusion | Lemma 10.5, c > 1, all hypotheses discharged | is the canonical instance |
| `extension_unique` | Unique | two g's extending the same h (domain = footprint of T), both weak Λ_C-cocycles, with T + Λ_C covering ℤ²: they differ by a constant | reconcile item 4 (our g_C vs Trellis's g) | n/a (uniqueness) |
| `odometer_unique_affine` | Unique | any two `TileOdometer`s of C with cocycle extensions (the first with domain = footprint and exact tiling): there are u, a, c with T₁.cells = (T₂ + u).cells (and the anchors agree if empty) and g₁(x) = g₂(x - u) + ⟨a, x⟩ + c | item 4 | n/a |
| `lap_eq_canonical` | Unique | any such g₁ has Δg₁(x) = Δg(x - u) for the canonical (T, g), with T₁.cells = (T + u).cells, and Δg₁ = 1 on the u-translate of the canonical web | comparison of our g_C with Trellis's g (row 13 for our tile is `own_web_lap_eq_one`) | n/a |
| `lower_bound_transfer` | Unique | for c > 1 and any g₁ with the hypotheses of `odometer_unique_affine`: there are canonical decomposition data (q, T, S) and u with T₁.cells = (T + u).cells and Δg₁(x + u) ≥ 3 - k - 1[cent T] at interior x of T, k ∈ {2,3,4} counted on S | comparison only; row 12 at our tile is `own_interior_lower_bound` | hypotheses satisfiable by `canonical_transfer_instance` |
| `lower_bound_transfer_all` | InteriorCount | the same with k ≥ 2 | comparison only (see `own_interior_lower_bound`) | `canonical_transfer_instance` |
| `canonical_transfer_instance C (1 < c)` | Canonical | the canonical data satisfies every hypothesis of `lower_bound_transfer(_all)` with g₁ = g | non-vacuity | is the canonical instance |
| `own_interior_lower_bound C T₁ h₁ g₁` | Own | for any `TileOdometer` (T₁, h₁) of C and any g₁ extending h₁, one of two cases holds. (a) h₁ is a decomposition of T₁ into six occurrences S i s, with sub-odometers extended by g₁, and Δg₁(x) ≥ 3 - k - 1[x = centroid T₁] at every interior x of T₁ with k ≥ 2, where k is counted on these S i s. (b) c ≤ 1 and T₁ has no interior vertex. | **USES row 12 for our g_C at our tile, every k ≥ 2** (premise: h_0 is a `TileOdometer`, sec. 10) | `canonical_interior_lower_bound` (same proof, canonical input) |
| `own_web_lap_eq_one C T₁ h₁ g₁` | Own | for any `TileOdometer` (T₁, h₁) of C and any g₁ extending h₁ with the weak Λ_C-cocycle: Δg₁ = 1 on ∂(T₁ + v), v ∈ Λ_C | **USES row 13 for our g_C on our web** (same premise) | `canonical_web` |
| `band_no_strictly_larger C` | A2 | Take Trellis's g from the root `BandOdometerTheorem C`: a superharmonic representative of A_C and a cocycle on L_C. For every δ > 0, no f : ℤ² → ℤ has both Δf ≤ 1 and f ≥ ½xᵀ(A_C + δI)x − o(\|x\|²). | conclusion of Lemma BR' (LEMMA_BR.md), every band circle, no Lemma 10.3 input | is an instance (root theorem) |
| `Gamma3`, `mC` (defs) | A2 | Γ₃ = {A symmetric : ∃ w : ℤ² → ℤ, Δw ≤ 3, w ≥ ½xᵀAx − o(\|x\|²)}; m(C) = A_C + I | paper.md l.158-164, LEMMA_BR Corollary (m(C) = A_C + I) | n/a |
| `mC_circle C` | A2 | m(C), read as the triple (a, b, c) = (m₁₁, m₂₂, m₁₂), has centre (a − b, 2c) = Trellis's centre of C and radius a + b − 2 = Trellis's radius of C | paper.md l.159-164 convention for m(C) | n/a |
| `mC_add_not_mem_Gamma3 C δ` | A2 | for every band circle and every δ > 0, m(C) + δI ∉ Γ₃ | LEMMA_BR.md Corollary (l.40-44), its δ form | n/a |
| `A2 C` | A2 | **for every band circle C, there is no open U ∋ m(C) with U ∩ {symmetric} ⊆ Γ₃**, i.e. m(C) ∉ int Γ₃, with the interior taken in the symmetric matrices | **paper.md (A2), l.168: "For every circle C of the band packing, m(C) is not in the interior of Γ₃."** | n/a |

### 8.2 Helpers

| theorem | file | statement |
|---|---|---|
| `weakCocycle_of_cocycle`, `cocycle_vec_eq`, `covers_of_tiling` | Unique | cocycle ⇒ weak cocycle; the vector a is determined by v; an exact tiling covers every cell |
| `lap_translate_affine` | Unique | Δ(g(· - u) + affine)(x) = Δg(x - u) |
| `footprint_incident_cell`, `boundary_incident_cell` | InteriorCount | a footprint (resp. boundary) vertex of a nonempty tile has an incident cell in the tile |
| `interior_all_incident` | InteriorCount | an interior footprint vertex has all 4 incident cells in the tile |
| `diamond_cell_re` | InteriorCount | cells of `DiamondCellDomain m` have re ∈ [-m, m-1] |
| `general_descent_count_le_one`, `general_count_le_four`, `diamond_count_le_four` | InteriorCount | the regime cases of `interior_count_le_four` (sec. 7.3) |
| `tileOdometer_domain` | Canonical | every `TileOdometer` has domain = footprint of its tile (induction) |
| `no_interior_of_card_le_one` | Canonical | a tile with at most one cell has no interior footprint vertex |
| `strong_cocycle_of_weak` | Own | weak cocycle ⇒ g − g(0) satisfies Trellis's strong cocycle |
| `quadForm_add_smul_one` | A2 | ½xᵀ(A + δI)x = ½xᵀAx + (δ/2)\|x\|² |
| `eShift`, `two_eShift`, `lap_eShift` | A2 | e(x) = x₁(x₁−1)/2 + x₂(x₂−1)/2 (integer valued), 2e = x₁(x₁−1) + x₂(x₂−1), Δe = 2 |

### 8.3 Hypotheses not discharged for some circles

- **c ≤ 1, all row 12 theorems.** The unit and line tiles have no interior footprint vertex
  (`no_interior_of_card_le_one`, and the line tile's footprint = boundary = {anchor}). Row 12 is therefore vacuous
  there for geometric reasons; no hypothesis fails.
- **c = 1, `maximality_fform`.** As stated in the table: the conclusion is still covered by `canonical_maximality`.
- **c = 1, `lower_bound_transfer(_all)`.** These need c > 1 by hypothesis, and row 12 is vacuous for c = 1 anyway.
- **Our g_C.** Every theorem above is about Trellis's `TileOdometer`. Applying them to our g_C (directly, sec. 9) needs
  our recursive tile odometers to be `TileOdometer`s, which is checked to c = 1500 only (sec. 6, item 4).

## 9. R29 fixes: rows 12/13 at our own tile; (A2) from the root theorem

Referee R29 (docs/referee_30.md on the integration branch, read at 5ce47fc) found one MISMATCH: `lap_eq_canonical` and
`lower_bound_transfer(_all)` existentially quantify u, T, S with no link to our tile T₁, so they do not give rows
12/13 *at our tile*. Fixed both ways:
- **(i) Link exported.** `odometer_unique_affine`, `lap_eq_canonical`, `lower_bound_transfer` and `lower_bound_transfer_all`
  now also conclude T₁.cells = (T + u).cells. `odometer_unique_affine` also concludes the empty-tile anchor clause.
  These remain comparison statements: they bound Δg₁ at x + u for x interior to the canonical T, with k counted on the
  canonical subtiles.
- **(ii) Direct route (the one to cite).** File `Own.lean`:

Theorems `own_interior_lower_bound`, `own_web_lap_eq_one` and `strong_cocycle_of_weak`. Their statements are in sec. 8 (the single theorem table).

The only remaining premise for our g_C is that our recursive odometer h_0 is a `TileOdometer` of C (built by
`decompose` from our six subtiles). It is checked to c = 1500, not proved (sec. 6, item 4).

**(A2), optional item from R29 sec. 3.7: PROVED** (`A2.lean`).

Theorems `quadForm_add_smul_one` and `band_no_strictly_larger`. Their statements are in sec. 8.

Proof (R29's three lines):
- g's growth clause gives g ≤ ½xᵀA_Cx + o(\|x\|²), so f − g ≥ (δ/4)\|x\|² outside a ball.
- Inside the ball (a finite box) f − g is bounded below, so f + M ≥ g for some M.
- The f-form maximality makes f + M − g bounded. This contradicts the growth along the real axis.

The step from this statement to (A2) itself is LEMMA_BR.md's Corollary. *Now in Lean too (sec. 10): `A2`.*

At ec2aa34, all 37 bridge theorems (`AxiomCheck.lean`): [propext, Classical.choice, Quot.sound], except `lap_translate_affine`
[propext, Quot.sound]. No `sorry`. (Now in CI: `lean-trellis.yml`.)

## 10. (A2) in the paper's form, and the TileOdometer premise for our h_0

### 10.1 LEMMA_BR Corollary ⇒ (A2): **PROVED** (`A2.lean`)

Source lines matched (integration branch at 4daec7a):
- **docs/paper/paper.md l.158-159 (Γ₃):** "the set of real symmetric 2×2 matrices A for which there is an integer
  function w on ℤ² with Δw ≤ 3 and w(x) ≥ x·Ax/2 − o(\|x\|²)."
- **docs/paper/paper.md l.159-164 (m(C)):** the triple (a,b,c) = (A₁₁, A₂₂, A₁₂) maps to the circle with centre
  (a−b, 2c) and radius a+b−2, and m(C) is "the corresponding matrix".
- **docs/paper/paper.md l.168 ((A2)):** "For every circle C of the band packing, m(C) is not in the interior of Γ₃."
- **analysis/recurrence/LEMMA_BR.md l.40-44 (Corollary):** "m(C) = A_C + I is not in int Γ₃", proved by
  f = w − e, e(x) = x₁(x₁−1)/2 + x₂(x₂−1)/2.

How the Lean statement matches:
- **Γ₃:** `Gamma3` transcribes it, with o(\|x\|²) in Trellis's ε–R form, exactly as `QuadraticGrowthAtInfinity` writes it.
- **m(C):** `mC C = CircleMatrix C + 1`. `mC_circle` checks it against the paper's convention: centre and radius
  equal Trellis's `BandCircleEuclideanData C`.
- **"Interior":** taken in the space of symmetric matrices. Γ₃ consists of symmetric matrices, so its interior among all
  2×2 matrices is empty and that reading would make (A2) trivial. `A2` states: no open U ∋ m(C) has U ∩ S² ⊆ Γ₃.
- **"Circle of the band packing":** Trellis's `BandCircle`. That this is the paper's band packing is the Thm 1.1/1.2
  mapping of sec. 1 (EXACT there), not re-proved here.

**Proof.**
- `mC_add_not_mem_Gamma3`: a witness w for m(C) + δI gives f = w − e, with Δf ≤ 1 and
  f ≥ ½xᵀ(A_C + δI)x − o(\|x\|²). The linear term −(x₁+x₂)/2 is absorbed by −t ≤ (ε/4)t² + 1/ε.
  This contradicts `band_no_strictly_larger`.
- `A2`: t ↦ m(C) + tI is continuous, so U contains some m(C) + δI with δ > 0. That matrix is symmetric because A_C is
  (`IntegerSuperharmonicRepresentative`).

**Inputs.** Only Trellis's root `BandOdometerTheorem`. No Lemma 10.3, no stable-set argument, and nothing about our g_C.
This proves (A2) for every band circle, conditional only on the trust base of Trellis's root statement. Built and axiom-checked in
CI by `.github/workflows/lean-trellis.yml` (run https://github.com/pkeppeler/pj-abelian/actions/runs/49285120764).

### 10.2 "h_0 is a TileOdometer of C" for all c: **not provable in Lean as things stand; the gap is a code-correctness statement**

- **What Trellis proves for its own construction:**
  - `TileOdometerExists C` builds a `TileOdometer` for every band circle by recursive gluing, the formal version of
    Annals Lemma 9.10.
  - `TileOdometerReindexedDecomposition` exports the decomposition clauses for c > 1.
  - `TileOdometerTranslationUniqueness` shows any two `TileOdometer`s of C agree up to translation and an affine term.
- **What our h_0 is:** the output of `lines/L23/annals_odo.py`. It has no Lean definition, so no Lean theorem can say
  anything about it.
- **The reduction:** "h_0 is a `TileOdometer`" is equivalent to "annals_odo's gluing satisfies the `decompose` clauses
  (cells, footprints, centroids, domain, values, compatibility, slopes) at every level, with the Ford/Diamond/unit/line
  bases". By uniqueness, that is the same as "annals_odo computes `TileOdometerExists`'s object up to translation and
  affine".
- **Gap, one line:** annals_odo.py has no Lean definition, so the premise is a correctness statement about our code. It
  is checked clause by clause to c = 1500 (`tools/trellis_recon/tocheck.py`) and is not otherwise provable without
  porting the recursion to Lean.
- **Effect:** none if we cite Trellis's g throughout, which `canonical_*`, `band_no_strictly_larger` and `A2` do.
  Porting the recursion would be a multi-day job. It is not attempted.

