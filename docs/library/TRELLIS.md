# TRELLIS: the Lean formalization of LPS Annals (arXiv 1309.3267)

Librarian note. This file holds URLs, pins, short verbatim Lean statements (for citation) and my reading of the repository. No code, `.tex` or paper text from the repository is vendored here. I did not build or run anything: I read and grepped a fresh shallow clone made in a new empty directory.

## 1. Where it lives

- Official page, linked from the "Trellis" item in the nav bar of Pegden's home page (https://www.math.cmu.edu/~wes/): https://www.math.cmu.edu/~wes/trellis.php
- Code: https://github.com/wpegden/superharmonic
- Pinned commit, HEAD at clone time: `45094b210503f117502dec51caf737e96da221f8` (2026-11-09T19:20:00-05:00). Commit message: "Add formalization.yaml, Apache-2.0 license, semantic closure and deviation files". There was no tag.
- The README says the export is pinned to Trellis source commit `cd0903ce530b25958b185db870be15ecc299b723`: checkpoint 014705, cycle 1459, Cleanup phase, 1231/1231 nodes closed.
- Interactive viewer (node statements and proofs): https://www.math.cmu.edu/~wes/trellis/superharmonic-viewer/
- Trellis system:
  - Paper: https://arxiv.org/abs/2606.09674
  - Code: https://github.com/wpegden/trellis
- The page's description of the run:
  - Produced "completely autonomously by Trellis".
  - "a complete formalization of the paper's main result".
  - 1,232 nodes (~950 theorem-like, 282 definitions), ~234,000 lines of Lean.
  - "no sorry placeholders and only the standard axioms".
  - Ran Sept 16 to Nov 8 2026, about 1,460 supervisor cycles.

## 2. Pins, license, size

| item | value |
|---|---|
| Lean toolchain | `leanprover/lean4:v4.33.0` (`lean-toolchain`) |
| Mathlib | rev `db584cd6d46c92f209a44c0f1c829460d327499d` (`lake-manifest.json`, mirrored in `formalization.yaml`) |
| License | Apache-2.0, "Copyright 2026 Wesley Pegden". It explicitly does **not** apply to `paper/`. |
| Axiom gate | `APPROVED_AXIOMS.json` is empty (no project axioms) |
| Size | working tree 23 MB, `.git` 4.9 MB (shallow clone) |
| Lean | 1232 `.lean` files under `Tablet/`, 242,947 lines total |
| NL nodes | 1233 `.tex` files under `Tablet/`, about 4.19 MB |
| Metadata | `formalization.yaml` (v0.3 schema); `semantic-closure.json` (445 KB) |

## 3. Statements (verbatim Lean, for citation)

### Root theorems

The paper labels come from `formalization.yaml`. In `IntegerSuperharmonicCharacterization`, `<->` and `<=` appear in ASCII form, as in the source.

**Thm 1.1, the classification** (this is the "classification" target):
```lean
theorem IntegerSuperharmonicCharacterization
    (A : Matrix (Fin 2) (Fin 2) Real) (hA : A.IsSymm) :
    (Exists fun g : IntegerLatticeFunction =>
      IntegerSuperharmonicRepresentative A g) <->
      Or (Exists fun C : BandCircle =>
          (CircleMatrix C - A).PosSemidef)
        (Matrix.trace A <= 0)
```

**Thm 1.2** (odometer with periodicity and maximality):
```lean
theorem BandOdometerTheorem : ∀ C : BandCircle,
    ∃ g : IntegerLatticeFunction,
      IntegerSuperharmonicRepresentative (CircleMatrix C) g ∧
      (∀ v, v ∈ IntegralityLattice C → ∃ a : GaussianInt,
        Matrix.mulVec (CircleMatrix C) ![(v.re : ℝ), (v.im : ℝ)] =
          ![(a.re : ℝ), (a.im : ℝ)] ∧
        ∀ x, g (x + v) = g x + x.re * a.re + x.im * a.im + g v) ∧
      ∀ f : IntegerLatticeFunction, (∀ x, g x ≤ f x) →
        (∀ x, FourNeighborLaplacian f x ≤ 1) → BoundedDifference f g
```

**Thm 1.3 and Thm 7.4** (tilings). `LambdaTiling` is identical except that it uses `TilingLattice C` in place of `IntegralityLattice C`.
```lean
theorem IntegralityTiling : ∀ C : BandCircle, ∃ T : ProtoTile,
    LatticeTile T ∧ QuarterTurnSymmetric T ∧
      ExactTileTiling (RegularTileFamily T (IntegralityLattice C)) ∧
      (C.1.1.1 ≠ 1 →
        Nat.card {U : ProtoTile //
          U ∈ RegularTileFamily T (IntegralityLattice C) ∧ U ≠ T ∧
            TileBordering T U} = 6)
```

**Thm 10.6:**
```lean
theorem BandLatticeEquality : ∀ C : BandCircle,
    IntegralityLattice C = TilingLattice C
```

`BandCircle` is defined as `{C : BandGeneralCircle // 0 < C.1.1}`.

### Prop 4.3, Lemma 10.2, Lemma 10.3: no labelled nodes

The node files carry no paper numbering: grepping the node `.tex` files for "Proposition 4.3" and similar strings finds nothing. The `formalization.yaml` source list maps definitions and lemmas by name, not by paper number. The nodes below are therefore **my identification by content**, not a mapping the repository states.

**Prop 4.3 analog (Ford circles: Δ ≤ 1, lattice cocycle, maximality):**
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
      X = Set.univ)
```

**Lemma 10.2 analog (the "web": boundary vertices of lattice translates have Δ = 1):**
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
      FourNeighborLaplacian g x = 1
```

**Lemma 10.3 analog (interior Laplacian table indexed by k, the number of subtile boundaries through x):**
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
        x ∉ BoundaryFootprintVertices (S i s))
```

**Lemma 10.5 analog (maximality for band circles):** `BandOdometerMaximality (C : BandCircle) ...`. Its hypotheses are an exact lattice tiling, `IntegerSuperharmonicRepresentative (CircleMatrix C) g` and the `TilingLattice` cocycle. Its conclusion is `∀ f, (∀ x, g x ≤ f x) → (∀ x, FourNeighborLaplacian f x ≤ 1) → BoundedDifference f g`. See `Tablet/BandOdometerMaximality.lean` in the repo.

**Subtile-lattice adjacency, as a definition** (`Tablet/SubtileLatticeAdjacent.lean`). Two tile odometers for C₀ and Cᵢ are subtile-lattice adjacent iff, for some proper quadruple q with q 0 = C₀ and q i.succ = Cᵢ and some rotation index s : Fin 4:
- centroid difference = ½ · i^s · (v_{i0} + v_{0i});
- slope difference = ½ · (−i)^s · (a_{i0} + a_{0i}).

Here v and a are `BandVectors.1` and `BandVectors.2`. Related nodes:
- `OdometerAdjacencyInduction` (the Lemma 9.6 analog) adds an alternative where the intersection is a subsingleton.
- `LatticeAdjacentInterfacePath`.
- `FordLaplacianTable`.
- `BandOrderedGeneralInteriorStarClassification`, which excludes k = 4 in the ordered general case.

**Faithfulness caveat.** These statements are machine-checked. However, `FordOdometer`, `TileOdometer`, `BandSubtileOccurrence` and the other definitions are Trellis's own, and I have **not** audited whether they match the paper's definitions. Before citing any node as "LPS Lemma X, formally verified", someone should read the definitions it transitively uses.
- The repository supplies the relevant criteria in `CORRESPONDENCE.md` (Lean statement vs node `.tex`) and `FAITHFULNESS.md` (node `.tex` vs paper).
- `formalization.yaml` says the root statements "were fixed and human-approved before proof work began". That claim covers only the five roots, not intermediate nodes like the ones above.

## 4. What the repository says about corrections

The README contains a "Deviations from the printed paper" section listing **two authorized deviations**. Each has its own file under `reference/` giving the defect, the repair and a locality argument.

1. **edge-supported-interfaces-and-isolated-corners** (13 nodes).
   - Defect: the raw-contact ⇒ adjacency implication used in the topological lemma (`l.topological`, step T6, and the `P.threes` path selection) is false.
   - Witness: Ford (q, q1, q2) = (5, 3, 2). There the footprints of A and D_{-1,0} meet in the single point (3, 0) but share no edge.
   - Repair: adjacency requires a common edge. A raw contact with an empty common-edge set is not promoted to adjacency. The same corrected rule is used in the simultaneous induction (`BandTileSimultaneousInduction`).
2. **occurrence-oriented-unit-strings** (46 nodes).
   - Defect 1: the paper's global ±(1+i) unit-tiling choice conflicts with the boundary-string lemma (`l.odomboundarystring`) at the root configuration ((4, 1+4i), (1, 1+2i), (1, 1), (0, −1)).
   - Defect 2: the endpoint pairs in the string offsets and slopes (`e.rioffset`, `e.string-slopes`) are wrong, with the minus-endpoint signs reversed ("the correct minus-endpoint conclusion is positive, not negative").
   - Repair: an occurrence-oriented selector with corrected centroid and slope pairs. This feeds `LeftLatticeAdjacent` and `OdometerStringRespect`.

On the specific points in the request:
- **Base cases.** The README's deviation list does not address base cases explicitly. Deviation 2 is the closest: the root unit-string configuration is where the ±(1+i) choice fails.
- **Subtile-lattice adjacency rule.** It is **not** listed as a README deviation. However, `paper/paper.tex` restates it.
  - `l.web` now carries a "right companion tile" construction and a marked/unmarked star distinction for subtile-lattice pairs.
  - Its proof says "discarding that information would give an incorrect rule".
  - A later proof says "The corrected rule in \lref{web} gives Δg_{C_0}=0" at three-tile junctions.
  - So the web rule was changed in the editorial revision, not via the formal deviation mechanism.
- **Prop 4.3.** There is no README deviation. In `paper/paper.tex`, the proof of `p.ford` (around line 1936) is rewritten. Maximality is argued via an acyclic orientation with indegree σ(x) = 2 + Δg(x) on a finite set D, with sinks giving the witness. This is not the printed v4 Claim, which this project found false at q = 3.
  - The Lean `FordExceptionalMaximality` proves the **conclusion** (Δ ≤ 1, cocycle, maximality against infinite connected X), not the Claim.
  - So, modulo the faithfulness caveat above, the Prop 4.3 conclusion is machine-checked even though the printed proof's Claim is false.

**Status of `paper/paper.tex`, per its own banner and the README:**
- "Unofficial editorial revision, September 15, 2026", based on arXiv:1309.3267v4.
- Explicitly "not an author-approved replacement" and "not ... a Lean-checked proof".
- It contains an appendix, "Coverage before deletion: complete incidence certificate". The README says this appendix identifies itself as an editorial supplement by ChatGPT.
- It is **not** under the Apache license.

## 5. Grep audit (fresh clone, nothing built or run)

Patterns searched over all `.lean` files:

| pattern | hits |
|---|---|
| `sorry` (word) | 0 |
| `sorryAx` | 0 |
| `axiom` declarations | 0 |
| `native_decide` | 0 |
| `implemented_by` | 0 |
| `@[extern]` | 0 |
| `ofReduceBool` | 0 |
| `unsafe` | 0 |

This agrees with the README's claim of an independent isolated `lake build` where `#print axioms` on all five roots gives exactly `[propext, Classical.choice, Quot.sound]`, and with `formalization.yaml` (`sorry_count: 0`). I did not reproduce the build.

Caveat: a textual grep cannot rule out tactics that are expensive but sound, such as `decide` or kernel reduction. These do not affect trust; they only affect rebuild cost.

## 6. Where the natural-language proof lives

- **Per-node NL proofs:**
  - One LaTeX `.tex` file per Lean node under `Tablet/`: 1233 files, about 4.19 MB total.
  - Each holds the node's NL statement and a "line-by-line checkable" proof citing dependencies with `\noderef{...}`, per `SOUNDNESS.md`.
  - This is the real proof of record for the formalization. It is a DAG of nodes, not a linear paper.
  - The viewer at https://www.math.cmu.edu/~wes/trellis/superharmonic-viewer/ renders the same material.
- **Linear paper:** `paper/paper.tex`, a single LaTeX file of 883,556 bytes. It is the editorial revision described above, with drawings and the incidence-certificate appendix inline.
- **Deviation write-ups:** `reference/edge-supported-interfaces-and-isolated-corners.tex` (11,985 bytes) and `reference/occurrence-oriented-unit-strings.tex` (16,444 bytes).
- **Process criteria:** `CORRESPONDENCE.md`, `FAITHFULNESS.md`, `SOUNDNESS.md` and `SUBSTANTIVENESS.md`, each about 0.4 to 1.9 KB.

## Reading: what this means for the project

- The LPS **main classification (Thm 1.1)** and the band odometer theorem now have a sorry-free, standard-axiom Lean proof. Its statements were human-approved before the proofs. It is citable as "formally verified (Trellis, wpegden/superharmonic @ 45094b2)", with the caveat that the build was not independently reproduced by us.
- The **published proof has known defects**: two formal deviations plus silent rewrites in the editorial `paper.tex` of the `p.ford` proof and the `l.web` rule. The project's own finding on the Prop 4.3 Claim is consistent with this: the Claim is bypassed, not repaired.
- The project should cite the **Lean node or the arXiv v4 statement**, never `paper/paper.tex`, as the source of a lemma. `paper.tex` is not author-issued and not license-cleared.
- **Not covered here:** any statement about circles outside `BandCircle`'s scope beyond what Thm 1.1 asserts. Also not covered: switch ratios, cap constants or anything else from this project's own lines.
