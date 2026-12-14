# FORMALIZATIONS: what our proof cites, and whether it is formalized

Librarian note, 2026-12-14. This follows `PROTOCOL.md`. Every repository below was cloned fresh (read-only, shallow) and **grepped, not built**. Sorry counts exclude comments and the `sorry` holes in Comparator/lean-eval *challenge* files, which are deliberate statement templates. "Verified" means I read it in the source. No third-party code is vendored here; statements are quoted short, for identification only.

## 1. Jordan curve theorem, theta-curve / cross-cut lemma, arc non-separation (Lean)

### Verdict

- **We do not need to formalize the Jordan curve theorem (JCT) ourselves.** At least six independent, sorry-free Lean 4 proofs of the general (continuous) JCT exist, all Apache-2.0 except TuriMath. Two of them also prove Schoenflies.
- **Arc non-separation** is proved in five of them.
- **CORRECTION (2026-12-14): there is no theta-curve gap.**
  - **TauCeti @ `36c3a6a` already proves the cross-cut decomposition for *general* injective cross-cuts of a bounded Jordan domain**, in `TauCeti/Analysis/Complex/Conformal/PrimeEnd/Crosscut/Decomposition.lean`. Found by L33; re-verified by me from the source at that commit. Details in §1a below.
  - The earlier text said "only polygonal cross-cuts in Lean" and planned a ~380-line HOL Light port. That was wrong. I surveyed TauCeti only at the level of `PlaneSeparation/` and `Topology/JordanCurve/` and never opened `Conformal/PrimeEnd/`.
  - The port is unnecessary. HOL Light and Isabelle (`SPLIT_INSIDE_SIMPLE_CLOSED_CURVE` / `split_inside_simple_closed_curve`) remain as cross-checks only.
- **Mathlib itself still has no JCT.** Issue #35222 "Jordan Curve Theorem (JCT)" is open (2026-02-13). PR #36770 "invariance of domain via Brouwer's fixed point theorem" is open (2026-03-17). Both are metadata only, since mathlib4 is outside this session's GitHub API scope.

### What our assembly needs, and where it already exists

| need (L10 NOTES §§7.4, 9.2, 11.3) | Lean, sorry-free | other provers |
|---|---|---|
| JCT for a continuous injective loop: two components, bounded inside, frontier = curve | jordan_pick; alok; epfl HOLLight-Lean; TuriMath; schoenflies-lean; TauCeti; MovingSofa (wraps jordan_pick) | HOL Light `JORDAN_CURVE_THEOREM` (paths.ml); Isabelle `Jordan_curve`, `Jordan_inside_outside`; Mizar `JORDAN` (Korniłowicz 2005); Hales, HOL Light `Jordan/` |
| An arc does not separate the plane | jordan_pick `arc_not_separates`; schoenflies-lean `arc_complement`; TauCeti `Path.isConnected_compl_range_of_injective`; epfl `simple_arc_conn_complement`; TuriMath `Proof/Arc.lean` | HOL Light `PATH_CONNECTED_ARC_COMPLEMENT` / `CONNECTED_ARC_COMPLEMENT` (degree.ml) |
| Theta-curve / cross-cut: an arc across a Jordan domain, endpoints on the boundary, splits it into exactly two Jordan domains | **general injective cross-cuts: TauCeti `Path.IsCrosscut.disjoint_and_union_filledHull_sdiff`, `filledHull_union_filledHull_eq_closure`, `filledHull_inter_filledHull_eq_range`, `connectedComponentIn_eq_filledHull_sdiff`** (§1a); polygonal only: schoenflies-lean `crosscut_theorem` | **general arcs**: HOL Light `THETA_CURVE_INSIDE_CASES` + `SPLIT_INSIDE_SIMPLE_CLOSED_CURVE` (moretop.ml); Isabelle `split_inside_simple_closed_curve` (HOL-Analysis/Jordan_Curve.thy) |
| Janiszewski (the tool for the theta lemma) | TauCeti `janiszewski` (and a second Janiszewski theorem) | HOL Light `JANISZEWSKI`, `_GEN`, `_CONNECTED`, `_DUAL`; Isabelle `Janiszewski`, `_weak`, `_connected` |
| Schoenflies / Carathéodory (optional, stronger) | schoenflies-lean `jordan_schoenflies_of_homeomorph`; TauCeti `Homeomorph.exists_homeomorph_sphere_eq`, `exists_homeomorph_closedBall_closure_of_isJordanCurve_frontier` | not found in HOL Light (`grep SCHOENFLIES`: 0 hits) |
| Our curves (circle arcs, segments, de Rham curves) are Jordan curves | **project-side**: we must prove that each concatenated parametrization is continuous and injective | n/a |

### Lean repositories (all verified from a fresh clone)

| repo @ commit (date) | Lean / Mathlib | proves | sorry / axioms | license, upkeep | port notes |
|---|---|---|---|---|---|
| [rkirov/jordan_pick](https://github.com/rkirov/jordan_pick) @ `7905cd4` (2026-11-14) | v4.35.0 / `56a00585` | `JordanCurve.jordan_curve`: `Nat.card (ConnectedComponents (range r)ᶜ) = 2` (the lean-eval statement); `arc_not_separates : IsConnected Aᶜ` for `A ≃ₜ unitInterval`; `component_boundary_eq` (frontier of a component = curve); 2D Brouwer built from π₁(S¹); also the polygonal JCT `Pick.compl_boundary_atMost_two` | 0 real (13 in comments/challenge); README: axioms = standard 3 | Apache-2.0; active (Nov 2026). Human-directed, agent-written Lean. | JCT part is about 3.7k lines and depends only on Mathlib. **Most self-contained portable JCT plus arc non-separation.** Uses the Lean `module` / `public import` syntax. |
| [alok/JordanCurveTheorem](https://github.com/alok/JordanCurveTheorem) @ `36864fb` (2026-11-04) | v4.35.0 / v4.35.0 (`56a00585`) | `Reeken.jordanCurveTheorem` (Kanovei–Reeken nonstandard proof). Strongest statement: inside and outside nonempty, open, path-connected; inside bounded and **simply connected**; frontier of each = curve | 0 real (13 in `Verification/*Challenge.lean`); 0 axiom declarations; CI runs Comparator, Nanoda and `leanchecker --fresh` | Apache-2.0; active | About 35k lines, including vendored nonstandard-analysis foundations. Heavy dependency for us. |
| [epfl-lara/jordan-curve-theorem](https://github.com/epfl-lara/jordan-curve-theorem) @ `e442525` (2026-06-26) | `HOLLight-Lean`: v4.29.0 / `8a178386`. `Mizar-Lean`: v4.30.0-rc2 / `a7c945e0` | HOL Light→Lean: `jordan_curve_theorem` (A, B open, connected, disjoint, `A ∪ B ∪ C = univ`) and `simple_arc_conn_complement`. Mizar→Lean: Korniłowicz's proof. Also HOL Light→Agda. Paper: [arXiv 2607.01734](https://arxiv.org/abs/2607.01734) | HOLLight-Lean 0. Mizar-Lean 1 (`scc_empty_interior`, defined but referenced nowhere else) | Apache-2.0; one commit, June 2026 | About 30.6k lines (HOL Light route), 13k (Mizar route). Grid/rectagon proof; not a good base for arcs. |
| [alonamaloh/schoenflies-lean](https://github.com/alonamaloh/schoenflies-lean) @ `05a43d2` (2026-08-06) + blueprint [alonamaloh/jordan-schoenflies](https://github.com/alonamaloh/jordan-schoenflies) (TeX, CC-BY-4.0) | **v4.32.2** / `905b9581` | `jordan_curve_theorem : IsJordanCurve C → IsSeparating C` (inside and outside connected, frontier of each = C); `arc_complement`; **`crosscut_theorem`** (polygonal P: `inside C \ P = inside (A₁ ∪ P) ∪ inside (A₂ ∪ P)`, disjoint, nonempty, exactly these two components, `closure (inside (Aᵢ ∪ P)) ∩ C = Aᵢ`); `jordan_schoenflies_of_homeomorph` | 0 real; the `axiom` hit is in prose; `formalization.yaml` sorry_count 0 | Apache-2.0; Aug 2026; human-directed, written by Claude agents | About 77k lines. **Closest to the Trellis pin** (v4.32.2 vs v4.33.0). Its cross-cut statement is the shape we want, but `IsCrosscut.polygonal` is a hypothesis. |
| [TauCetiProject/TauCeti](https://github.com/TauCetiProject/TauCeti) @ `36c3a6a` (2026-12-14) | v4.37.0-rc2 / `a7bad5ae` | On ℂ: `IsJordanCurve.natCard_connectedComponents_compl_eq_two`, `frontier_connectedComponentIn`, `filledHull` inside/outside API, `Path.isConnected_compl_range_of_injective` (arc non-separation), `IsJordanCurve.isConnected_compl_of_ne` (proper subcontinuum), **`janiszewski`**, Carathéodory for Jordan domains, Schoenflies with prescribed boundary map. `HasJordanSeparation` class with instances for ℂ, `EuclideanSpace ℝ (Fin 2)` and the sphere. **Also, missed in the first survey: general cross-cut decomposition (`PrimeEnd/Crosscut/Decomposition.lean`), at most / exactly two sides of a cross-cut, prime ends, and the Jordan-curve-from-two-arcs gluing (§1a).** | 0 real in the whole library (6 hits are prose) | Apache-2.0. **Actively maintained** (pushed today), incubated by the Lean FRO and the Mathlib Initiative. AI-written, human-reviewed roadmap. | A large library (1.1 GB checkout). The JCT import chain pulls in `AlgebraicTopology.Singular.JordanBrouwer`, so extracting a subset is non-trivial. Best long-term dependency if we move to a recent toolchain. |
| [TuriMath/jordan-curve-theorem](https://github.com/TuriMath/jordan-curve-theorem) @ `7036580` (2026-12-02) | v4.36.0 / `fc4f59e5` | Statement A: two components, U bounded with `frontier U = C`, V unbounded, every path from U to V meets C. Proof via Maehara with a 2D Poincaré–Miranda crossing lemma, plus `Proof/Arc.lean` (arc non-separation) | 0 | **No LICENSE file**, so all rights reserved. Do not copy. AI-agent lab. | Only about 2.1k lines. The most compact proof, usable as a reading reference only. |
| [deancureton/MovingSofa](https://github.com/deancureton/MovingSofa) @ `4d55691` (2026-09-21) | v4.35.0-rc1 | `MovingSofa.jordan_separation` (bounded/unbounded, frontiers, components), built on jordan_pick and TauCeti | 3 hits, not inspected | Apache-2.0 | Consumer, not a source. |
| [kim-em/isoperimetric](https://github.com/kim-em/isoperimetric) @ `919aa52` (2026-10-13) | v4.35.0-rc1 / `c32e1ec0` | Isoperimetric inequality for rectifiable Jordan curves, via MovingSofa's Jordan API | 0 | Apache-2.0 | Consumer. |
| [Jun2M/JordanCurve](https://github.com/Jun2M/JordanCurve) @ `52acb2d` (2025-03-25) | v4.18.0-rc1 | Scaffolding only | 8 | none; stale | Ignore. |

Also in the search results:
- `veridiscoverLab/boundary-occupation` and `my-other-github-account/mo-247198-proof`: Lean, Jordan-curve-adjacent, not inspected.
- `EonMath/curve-complex`, which vendors schoenflies-lean (web-search snippet only).
- The lean-eval `jordan_curve` problem, which jordan_pick solves.

### Other provers (porting references)

| system | item | size | status |
|---|---|---|---|
| HOL Light (`jrh13/hol-light` @ `18bf208`, 2026-12-12) | `Multivariate/paths.ml`: `JORDAN_CURVE_THEOREM_GEN`, `JORDAN_CURVE_THEOREM` (nonempty, open, connected ins/out; bounded/unbounded; frontier = path image), `JORDAN_INSIDE_OUTSIDE` | paths.ml is 28.7k lines overall; the JCT block sits at lines 28145–28420 on top of Borsuk/degree machinery | verified (grep) |
| HOL Light | `Multivariate/moretop.ml`: `JANISZEWSKI` (+ `_GEN`, `_CONNECTED`, `_DUAL`) at lines 7306–7475; **`THETA_CURVE_INSIDE_CASES`** at 7475–7603 (128 lines); **`SPLIT_INSIDE_SIMPLE_CLOSED_CURVE`** at 7603–7851 (248 lines) | about 545 lines for Janiszewski plus theta | verified |
| HOL Light | `Multivariate/degree.ml`: `PATH_CONNECTED_ARC_COMPLEMENT`, `CONNECTED_ARC_COMPLEMENT` (any dimension ≥ 2) | short, using `PATH_CONNECTED_COMPLEMENT_HOMEOMORPHIC_CONVEX_COMPACT` | verified |
| HOL Light | `Jordan/jordan_curve_theorem.ml` (Hales 2007, grid proof) | 75k lines in `Jordan/` | verified (file present) |
| Isabelle/HOL | [`HOL-Analysis/Jordan_Curve.thy`](https://isabelle.in.tum.de/library/HOL/HOL-Analysis/Jordan_Curve.html) (Paulson, from HOL Light): `Janiszewski_weak` / `Janiszewski` / `Janiszewski_connected`, `exists_double_arc`, `Jordan_curve`, `Jordan_inside_outside`, **`split_inside_simple_closed_curve`** (234 lines) | about 810 lines; imports `Arcwise_Connected` and `Further_Topology` | verified |
| Mizar | MML `JORDAN` (Korniłowicz, *Formalized Mathematics* 13(4) 2005, 481–491), plus the JORDAN* article series | cited from the epfl Mizar-Lean README | metadata (not opened) |
| Coq/Rocq | [rocq-archive/jordan-curve-theorem](https://github.com/rocq-archive/jordan-curve-theorem): "Hypermaps, planarity and discrete Jordan curve theorem" (2019) | discrete only | metadata (GitHub search) |

The theta lemma in HOL Light and Isabelle, verbatim shape:
- **Hypotheses:** three simple paths c₁, c₂, c from a to b, with a ≠ b; pairwise intersections exactly {a, b}; and `path_image c ∩ inside(c₁ ∪ c₂) ≠ ∅`.
- **Conclusion:**
  - `inside(c₁ ∪ c) ∩ inside(c₂ ∪ c) = ∅`, and
  - `inside(c₁ ∪ c) ∪ inside(c₂ ∪ c) ∪ (path_image c \ {a, b}) = inside(c₁ ∪ c₂)`.

This is exactly our cross-cut lemma, for arbitrary arcs.

### Porting to our pins

- **L8 is on `leanprover/lean4:v4.21.0`. Every candidate is v4.29–v4.37.**
  - jordan_pick and TauCeti use the Lean `module` / `public import` / `@[expose]` syntax. I believe v4.21 predates it, but I did not verify which release introduced it.
  - A downgrade to v4.21 means rewriting against Mathlib APIs from mid-2025 across thousands of lines. I estimate weeks, and I do not recommend it.
  - **Recommendation:** move the topology part of L8 onto the Trellis pin (v4.33.0, Mathlib `db584cd`) or newer.
- **Trellis pin (v4.33.0 / `db584cd`):**
  - **schoenflies-lean (v4.32.2):** one minor version up. Likely light porting (days, mostly deprecations). It brings JCT, arc non-separation, the polygonal cross-cut and Schoenflies.
  - **jordan_pick (v4.35.0):** two versions *down*. Moderate (a few days to two weeks). Risk: lemmas it uses may not exist yet at `db584cd`.
  - **TauCeti (v4.37.0-rc2):** four versions down, and a large dependency closure. Heavy unless we follow TauCeti's toolchain instead.

### 1a. TauCeti at `36c3a6a`: what bears on Lemmas T and G (file-level survey, verified 2026-12-14)

All files below are Apache-2.0 and Lean v4.37.0-rc2 / Mathlib `a7bad5ae`. The library has 0 real `sorry` (all 6 hits are prose). Everything is stated on ℂ; `HasJordanSeparation` transfers to `EuclideanSpace ℝ (Fin 2)`.

**Cross-cuts** (`Conformal/PrimeEnd/Crosscut/`, about 1.25k lines):
- **`Basic.lean`** (252 lines): `Path.IsCrosscut γ U := Injective γ ∧ x ∈ frontier U ∧ y ∈ frontier U ∧ MapsTo γ (Ioo 0 1) U`. Also `range_inter_frontier`, `range_inter_range_eq_pair`, `range_subset_closure`, `symm`.
- **`Decomposition.lean`** (444 lines). Hypotheses throughout: `hUo : IsOpen U`, `hUb : IsBounded U`, `hUJ : IsJordanCurve (frontier U)`, and injective frontier paths α, β between the endpoints with `range α ∩ range β = {x, y}`.
  - `isJordanCurve_range_union_range`: `range τ ∪ range α` is a Jordan curve.
  - `filledHull_range_union_range_subset_closure` and `filledHull_sdiff_subset`: each hull ⊆ closure U, and each inside ⊆ U \ range τ.
  - `filledHull_range_union_range_inter_frontier`: `filledHull (range τ ∪ range α) ∩ frontier U = range α`.
  - `connectedComponentIn_eq_filledHull_sdiff`: each inside is a full component of `U \ range τ`.
  - **`disjoint_and_union_filledHull_sdiff`**: the two insides are disjoint and their union is `U \ range τ`. This is the theta-curve lemma.
  - **`filledHull_union_filledHull_eq_closure`** and **`filledHull_inter_filledHull_eq_range`**: the closed cells cover `closure U` and meet exactly in `range τ`.
  - `exists_filledHull_union_filledHull_eq_closure`: existence of the boundary arcs. `…_eq_closedBall`: the disc case.
  - `eq_filledHull_and_eq_filledHull_or_of_union_eq_closure` and `exists_eq_filledHull_of_union_eq_closure`: uniqueness, i.e. the two hulls are the only such pieces.
  - The docstring cites Pommerenke ch. 2 and Newman ch. V, and says "Schoenflies identifies each cell with a closed disc".
- **`TwoSides.lean`** (154 lines): `enatCard_connectedComponents_sdiff_range_le_two` (a cross-cut of a connected open set leaves at most two components) and `natCard_connectedComponents_sdiff_range_eq_two` (exactly two for simply connected U).
- **`SimplyConnected.lean`** (123 lines): `not_isPreconnected_sdiff_range` (a cross-cut of a simply connected open set disconnects it) and `exists_separatesIn`.
- **`Separation.lean`** (99 lines): the `Path.SeparatesIn` API. **`Chord.lean`** (180 lines): chords of the unit disc.

**Prime ends** (`Conformal/PrimeEnd/`, about 1.7k lines):
- `Basic.lean`: null chains and prime ends.
- `Compactification.lean`: the prime-end compactification with Carathéodory's topology.
- `Impression.lean`: impressions.
- `UnitDisc.lean`: the prime ends of the disc are the circle points.
- `JordanDomain.lean`: the prime ends of a Jordan domain are the circle points, via Carathéodory.
- `Transport.lean`: transport along maps injective on the closure.

**Carathéodory and boundary behaviour** (`Conformal/`):
- **`Caratheodory.lean`**: `exists_continuousOn_closedBall_eqOn_iff_locallyConnectedSpace_frontier` (continuous extension iff the frontier is locally connected) and `exists_continuousOn_closedBall_bijOn_ball_of_isJordanCurve_frontier` (the homeomorphic extension for Jordan domains).
- `BoundaryCorrespondence.lean`: `image_frontier_eq_frontier_image`, `bijOn_closure_closure_image`, `bijOn_sphere_frontier`.
- `LocallyConnectedBoundary.lean`: local and uniform local connectedness of image frontiers.
- `Jordan/Approach.lean`: `exists_homeomorph_closedBall_closure_of_isJordanCurve_frontier`.
- `Jordan/Schoenflies.lean`: Schoenflies with a prescribed boundary map.
- `Conformal/Crosscut/*.lean` and `ShortCrosscut.lean`: *circular* cross-cuts of a disc and their conformal images (Wolff's lemma, finite-length image cross-cuts end in two points and close to arcs, small Jordan curves through image cross-cuts). This is the machinery behind Carathéodory, not a general cross-cut API.

**Plane separation** (`Analysis/Complex/PlaneSeparation/`, about 2.8k lines):
- `JordanCurve.lean`: JCT; `Path.isConnected_compl_range_of_injective` (an arc does not separate); `IsJordanCurve.isConnected_compl_of_ne` (a proper subcontinuum does not separate); `frontier_connectedComponentIn`.
- `Inside.lean`: the `filledHull` inside/outside API and `natCard_connectedComponents_compl_eq_two`.
- `Basic.lean`: `janiszewski` and Janiszewski's second theorem.
- `LocalSeparation.lean`: `IsJordanCurve.mem_filledHull_iff_notMem_filledHull_of_locally_eq_line`, i.e. sides across a locally straight piece of the curve. Useful at segment pieces.
- `RiemannSphere.lean`: the JCT on `OnePoint ℂ`.
- `Sides.lean`: the `HasJordanSeparation` instances.

**Building Jordan curves from arcs** (`Topology/JordanCurve/Path.lean`):
- `isJordanCurve_range_union_range_of_inter_eq_pair`: two injective paths meeting only at their endpoints form a Jordan curve.
- `IsJordanCurve.exists_injective_path_range_union_eq_and_inter_eq_pair`: every Jordan curve splits into two such arcs at any two points.

These are the gluing steps our circle-arc / segment / de Rham curves need.

**Mapping to Lemmas T and G** (my reading of the names above; L33 holds the details):
- **JCT:** `PlaneSeparation/JordanCurve` + `Inside`.
- **Arc non-separation:** `Path.isConnected_compl_range_of_injective`.
- **Theta / cross-cut:** `PrimeEnd/Crosscut/Decomposition`.
- **Gluing arcs into Jordan curves:** `Topology/JordanCurve/Path`.
- **Carathéodory / Schoenflies, if a lemma needs a disc model:** `Conformal/Caratheodory`, `Jordan/Schoenflies`.
- **Still project-side:** that each of our pieces is an injective `Path`, and the hypotheses `IsJordanCurve (frontier U)` and `IsBounded U`.

### The theta-curve gap: best reference and an honest size estimate (SUPERSEDED by §1a; kept for the record)

**Best reference: HOL Light `THETA_CURVE_INSIDE_CASES` + `SPLIT_INSIDE_SIMPLE_CLOSED_CURVE`.** It is about 376 lines of tactic proof (Isabelle's port is 234 lines). Its only inputs are:
- the JCT in inside/outside form;
- Janiszewski's theorem;
- arc non-separation;
- elementary connectedness facts.

**Route A (superseded: TauCeti already has the result, §1a). On top of TauCeti's ℂ API.** TauCeti provides `janiszewski`, JCT/`filledHull` and arc non-separation, so the port is close to line-by-line.
- My estimate: **1,500 to 4,000 Lean lines**, or roughly 1 to 3 weeks of agent-assisted work. The big multiplier is HOL Light's `inside`/`outside` set algebra, which must be restated through `filledHull` and `connectedComponentIn`.
- Then derive our stated form, "an arc across a Jordan domain splits it into exactly two Jordan domains", from it plus the JCT for each new loop. That adds another 300 to 800 lines.

**Route B:** on top of jordan_pick or schoenflies-lean. They provide the JCT and arc non-separation, but Janiszewski would have to be ported too (about 170 HOL Light lines). Estimate **2,500 to 6,000 lines**.

**Route C (not recommended):** generalize schoenflies-lean's polygonal `crosscut_theorem` to general arcs by polygonal approximation. Its proof uses cellulations, so the approximation argument is real new mathematics in Lean. I cannot give a confident size.

**Formalizing the JCT ourselves from scratch** (only if every dependency were ruled out): the smallest existing proof is TuriMath's, at about 2.1k lines including the crossing lemma and arc non-separation; jordan_pick's is about 3.7k. So expect **3,000 to 8,000 lines**, plus the theta port above.

Either way, the project-side work of proving that our concatenated circle-arc / segment / de Rham parametrizations are continuous and injective is separate. It does not depend on which library we choose.

### Sources checked for Part B

- **GitHub repository search:** "jordan curve", "jordan curve theorem lean", "jordan_curve", "JordanCurve", "jordan-curve", "jordan language:lean", "schoenflies" (with and without language:lean), "theta curve", "planar topology lean".
- **mathlib4 search:** pull-request titles ("jordan curve", "schoenflies", "simple closed curve", "winding number", "brouwer", "jordan"); PR and issue bodies ("Jordan curve", "jordan curve theorem", "Brouwer fixed point", "invariance of domain").
- **Clones** (all grepped): the 9 Lean repos above, plus `jrh13/hol-light`.
- **Isabelle:** HOL-Analysis `Jordan_Curve` HTML.
- **Web search** (extended): "Lean Zulip Jordan curve theorem formalization 2026 theta curve crosscut Schoenflies". No Zulip thread surfaced.
- **Reservoir:** the package page for jordan_pick exists (HTTP 200). The search API path I tried returned 404, so Reservoir search is **blocked**.
- **Not checked:**
  - the Lean Zulip archive directly (no search endpoint reachable);
  - the Mizar MML text;
  - the Coq repository contents;
  - Metamath (set.mm, which has no JCT to my knowledge; not verified).

## 2. Other cited results not in Mathlib

All repositories were fresh shallow clones, grepped only. Mathlib was checked via Loogle on 2026-12-14. These names have **0 hits**: `coarea`, `Coarea`, `viscosity`, `Viscosity`, `sandpile`, `Sandpile`, `chipFiring`, `Aleksandrov`, `questionMark`, `Whitney`. `Eilenberg` hits only category theory and homology, and `deRham` hits only `BDeRham` (p-adic Hodge theory). So none of the items below is in Mathlib.

| # | item | what we use | formalization found (link, system, status) | porting estimate | verdict |
|---|---|---|---|---|---|
| 1 | Viscosity solutions (Crandall–Ishii–Lions, User's Guide 1992) | Lemma 3.1, Thm 3.2, §2 jets, Jensen's lemma A.3 | **[willmfeldman/viscosity-solution-theory](https://github.com/willmfeldman/viscosity-solution-theory) @ `e34fe7e` (2026-11-24)**. Lean v4.36.0, Apache-2.0, about 44k lines, 0 real sorry (17 in `challenges/`), 0 axioms. README: follows the User's Guide. It has:<br>• semijets (§2);<br>• `QuadraticPenaltyIshiiLemmaOn.of_aleksandrov`. Its challenge docstring: "Ishii's lemma (CIL User's Guide, Theorem 3.2) specialized to the coordinate quadratic penalty".<br>• `JensenContactSetPositiveMeasureOnClosedBallTheorem.proof` (localized Jensen lemma);<br>• compact comparison.<br>It depends on [willmfeldman/aleksandrov-differentiability](https://github.com/willmfeldman/aleksandrov-differentiability) @ `058378f` (v4.36.0, Apache, about 24k lines, 0 real sorry). **Verified (README and grep).** **CIL Lemma 3.1 (penalization) not located by grep** ("Lemma 3.1", "penaliz"). It may exist under another name. | Our use is 2D, with a specific F. Their statements are for general degenerate elliptic F on ℝⁿ.<br>• Port v4.36 → v4.33: moderate, about 1–2 weeks for the closure we need.<br>• Thm 3.2 is only the quadratic-penalty specialization. Check that this is the form we invoke.<br>• If Lemma 3.1 is missing, it is short (CIL proof < 1 page): about 200–500 lines. | **Use it.** Verify the Thm 3.2 form and supply Lemma 3.1 if absent. |
| 2 | Eilenberg's inequality (Federer 2.10.25) | ∫* H^k(A ∩ f⁻¹y) dL^m(y) ≤ C·Lip(f)^m·H^{k+m}(A) | **[TauCeti](https://github.com/TauCetiProject/TauCeti) `TauCeti/MeasureTheory/Function/Coarea/Eilenberg.lean`** @ `36c3a6a` (v4.37.0-rc2, Apache, 0 sorry).<br>• `LipschitzOnWith.lintegral_hausdorffMeasure_inter_preimage_le_of_measure_closedBall_le`: `∫⁻ y, μH[t] (A ∩ f ⁻¹' {y}) ∂μ ≤ C * K ^ α * μH[α + t] A`. No measurability of A is assumed (upper integral via a measurable majorant).<br>• Haar specializations, a.e.-null and a.e.-finite fibres, Marstrand slicing.<br>• File docstring: "The constant is not sharp", i.e. μ(ball 0 1) rather than Federer's α(k)α(m)/α(k+m).<br>The same directory has the full Lipschitz coarea formula (`Coarea/Lipschitz.lean`, `Basic.lean`; about 4.9k lines). **Verified.**<br>Also: willmfeldman/gmt-foundations (v4.36.0, Apache, about 61k lines, 0 real sorry) has the BV coarea formula (Evans–Gariepy) but no Eilenberg (grep: 0). ZhengyangZhang06/gmt-formalize (Simon's GMT): metadata only. | If our argument only needs *some* constant (a.e.-finiteness or nullity of fibres, or an O(Lip) bound), TauCeti's statement suffices as is. If it needs Federer's sharp constant, the isodiametric inequality is the missing piece; I have no estimate for it.<br>Extraction from TauCeti, or a toolchain bump: see §1 pins. | **Use TauCeti.** Check whether the sharp constant matters. |
| 3 | LPS, GAFA 2016 (arXiv 1208.4839) | Thm 5.5 (Apollonian arcs), Prop 2.8, Defs 5.6–5.8, Thm 7.1, Thm 7.2 (C^{1,1} extension), §7.2 (area shrinks) | **Not found.**<br>• Pegden's Trellis page lists 10 formalized papers (superharmonic = Annals, SPGT, Goldberg–Seymour, twobites, offdiagonal(-luna), simplex, extremal, crossing-consequences, dec2flt). None is GAFA or Pegden–Smart.<br>• `trellis-community.php` lists 5 community runs, none sandpile.<br>• GitHub: `user:wpegden` has 12 repos, none GAFA. Repo search for the GAFA title: 0. Code search "1208.4839": only README mentions and this repo.<br>• For Thm 7.2: [urkud/WhitneyExtension](https://github.com/urkud/WhitneyExtension) (v4.24.0) is a 28-line stub with 2 sorries, no license. No Lean C^{1,1}/Whitney extension exists.<br>• Closest relatives: Trellis `superharmonic` (Annals Γ classification, which may cover GAFA Prop 2.8 content; not mapped) and `nitromannitol/f-lattice-lean` (see below). | From scratch. No estimate without the L-line breakdown. Thm 7.2 alone (Wells / Le Gruyer C^{1,1} extension) is likely 1–3k lines on Mathlib. | **Formalize ourselves.** Check Trellis `superharmonic` for anything Prop 2.8 needs. |
| 4 | Pegden–Smart, "Convergence of the Abelian sandpile" (arXiv 1105.0111) | (as cited by the project) | **No direct formalization found.** Partial overlap, from my reading of the statements:<br>• **[nitromannitol/Random-Abelian-Sandpile](https://github.com/nitromannitol/Random-Abelian-Sandpile)** @ `a110fdb` (2026-12-09). v4.35.0-rc2 / Mathlib `06535612`, Apache, about 76k lines, 0 real sorry (5 in the audit challenges).<br>• It formalizes Bou-Rabee, Ann. Probab. 2021. That includes `pegdenSmartRegularity_final`, whose docstring cites "Pegden-Smart, Proposition 2.5 and Lemma 4.1". It holds only under the paper's high-density random hypothesis.<br>• It also has `singleSourceTheoremD2_final`: single-source convergence in d = 2 for random backgrounds with `ηmax = 2`, so it covers the constant background η ≡ 2 but **not η ≡ 0**. The README says the recurrent and plain operators differ at η ≡ 0. | Port v4.35-rc2 → v4.33: moderate. The Pegden–Smart theorem itself in our form is still to be done. Their infrastructure (least action, burning, F̄₀) cuts the work substantially. | **Partial. Reuse the infrastructure; prove what we cite.** |
| 5 | de Rham curves (and Minkowski ?) | the trisection curves, their C¹ regularity, the Stern–Brocot / ? parametrization | **Not found** in any system:<br>• GitHub repo search ("de rham curve", "minkowski question", "question mark function lean"): only visualizers.<br>• Loogle `questionMark`: 0.<br>• AFP entry names: no match.<br>• Web search for de Rham / Minkowski ? with Lean/Isabelle/Coq: 0.<br>Nearest: [AprilZingher/SternBrocot](https://github.com/AprilZingher/SternBrocot) (Lean, "Stern-Brocot reals as subsets of P(ω+1)"); metadata only, likely irrelevant. | From scratch. The IFS / limit-curve definition, continuity, injectivity and C¹ are probably 2–5k lines; the curvature facts we cite add more. | **Formalize ourselves.** |
| 6 | Sandpile basics (sandpile group, Dhar burning test, least action) | group structure on recurrents; Dhar burning test; least-action principle | **Three Lean sources, all verified by grep:**<br>• **[nitromannitol/laplacian-growth-lean](https://github.com/nitromannitol/laplacian-growth-lean)** @ `0ea263a` (2026-12-14). v4.32.0, Apache. Formalizes Bou-Rabee–Levine–Peres, *Discrete Laplacian Growth* Vol. I, all 436 items, including the chapter "Combinatorics of the Abelian Sandpile" (43 items + 18 exercises). Has `isRecurrent_iff_burn` (Dhar burning test, on Eulerian digraphs with a sink) and `Sandpile/LeastAction.lean`, `Stabilization.lean`, `EulerianSinkGroup.lean`. 0 real sorry (all 537 hits are in `LaplacianGrowthAudit/` challenge files).<br>• **Random-Abelian-Sandpile** (above): `leastAction_final` (Prop 3.1), `burning_final` (Prop 3.3: maximum and comparison principles via Dhar's burning algorithm), `recurrentOfToppled_final` (Prop 3.4), on ℤ^d.<br>• [DhyeyMavani2003/chip-firing-with-lean](https://github.com/DhyeyMavani2003/chip-firing-with-lean) @ `b24ecdb` (v4.35.0, Apache; arXiv 2606.16679). Chip-firing and graph Riemann–Roch; 2 sorries, not located.<br>• Low-value: phillipnesb/PhilClaudeBTW (no license, toy) and tretoef-estrella/coloured-sand-theorem (sandpile group of Hamming graphs).<br>Other provers: no AFP entry name matches sandpile or chip. | laplacian-growth-lean is **v4.32.0**, one step from the Trellis pin: light port. | **Use laplacian-growth-lean** for the finite-graph group and burning; Random-Abelian-Sandpile for ℤ^d least action. |

### Related finds (not asked for, relevant to the project)

- **[nitromannitol/f-lattice-lean](https://github.com/nitromannitol/f-lattice-lean)** @ `9622b63` (2026-12-13).
  - Lean v4.32.0 / Mathlib `81a5d257`.
  - Formalizes Bou-Rabee, *Integer superharmonic matrices on the F-lattice* (arXiv 2110.07556): Thms 1.1 (circle packing), 1.2 (hyperbola), 1.3 (odometers), 9.10.
  - Size and checks: about 753k lines; 0 sorry in the library (only the two Comparator challenge holes); CI axiom check.
  - **No LICENSE file**, so all rights reserved. Reading reference only.
  - Its README says the statements follow a corrected "final edition" of the paper in `paper/`.
  - Cited in `WALLS.md` (F-lattice). Worth a line in any comparison with Trellis.
  - **Coverage compared with Trellis and with our uses** (from `SOURCE-MAP.md` and grep):
    - It is independent of Trellis. It never imports or mentions LPS, Apollonian or Pegden. Its own `Graph.lean` defines the oriented F-lattice `Site`, `laplacian` and `Superharmonic`.
    - It proves nothing about the square-lattice Γ or the Apollonian packing. So it does not cover LPS GAFA or Annals content, and adds nothing to item 3.
    - What it does have is a parallel toolkit for Farey-recursive tile odometers. That includes:
      - Farey/rotation lattice lemmas (§3);
      - tiling criteria (Prop 4.1), "almost square" tilings and pseudo-squares;
      - boundary words and strings with offset constants (§5, Lemmas 5.1–5.5);
      - gluing via `exists_compatible_iff_walkSum_eq_zero`;
      - Section 6 base cases;
      - extension to ℤ² (Thm 9.10).
    - The boundary-string machinery is the closest Lean analogue to the string/kink and adjacency bookkeeping in Trellis's deviation (b) and our `KINKS.md`. It is a **reading reference only**: there is no license file, so its code cannot be reused.
    - Pin: Lean v4.32.0, Mathlib `81a5d257`, one step from the Trellis pin.
- `nitromannitol` (Bou-Rabee) has about 25 other Lean formalizations pushed in Dec 2026. Examples: `Exploding-Sandpiles` (Ann. Appl. Probab. 2024), `Divisible-Sandpile-*`, `finite-avalanche`, `Lattice-Probability`.
- The same account has Julia sandpile code, `sandpiles` and `arbitrarydim_sandpiles` ("following the algorithm in 'Dynamic Dimensional Reduction'"). This is a lead **missed by `IDENTITY_RECORDS.md` §2 (fast sandpile computation)**; not yet read.

### Sources checked for Part C

- **GitHub repository search:**
  - Topics: "viscosity solution lean", "viscosity solutions", "viscosity language:lean", "crandall ishii lions", "jensen lemma semiconvex", "eilenberg inequality", "coarea" (with and without language:lean).
  - Sandpile: "sandpile", "chip firing", "chip-firing lean", "abelian sandpile lean", "dhar burning", "sandpile group lean", "convergence abelian sandpile", "sandpile obstacle lean", "sandpile scaling limit lean", "Apollonian structure in the abelian sandpile" (quoted), "convergence of the abelian sandpile" (quoted).
  - Curves and packings: "de rham curve", "minkowski question mark", "question mark function lean", "apollonian", "apollonian lean", "stern brocot lean", "farey lean".
  - People and titles: "pegden", "trellis autoformalization", "Pegden Smart", "levine pegden smart", "integer superharmonic", "f-lattice".
  - Extension theorems: "whitney extension", "whitney extension lean", "C11 extension", "kirszbraun lean", "obstacle problem", "obstacle problem lean".
- **Users:** `user:nitromannitol` (46 repos), `user:willmfeldman` (10), `user:wpegden` (12), `user:lionellevine` (6), `user:charlessmart` (2, unrelated). `user:cksmart` is invalid.
- **Code search:** "1208.4839", "1105.0111", "pegdenSmart", "Pegden Smart sandpile". The code index is incomplete: `pegdenSmart` returned 0 even though it occurs in Random-Abelian-Sandpile.
- **Clones grepped:** willmfeldman/{viscosity-solution-theory, gmt-foundations, aleksandrov-differentiability}; nitromannitol/{Random-Abelian-Sandpile, f-lattice-lean, laplacian-growth-lean, Exploding-Sandpiles}; DhyeyMavani2003/chip-firing-with-lean; phillipnesb/PhilClaudeBTW_WTF_Is_This; urkud/WhitneyExtension; TauCeti (Coarea directory).
- **Pegden's site:** `trellis.php` (project list) and `trellis-community.php`.
- **Loogle:** the names listed at the top of this section.
- **AFP:** entry names on the isa-afp.org front page (1065 entries).
- **Web search (extended):**
  - Isabelle/Coq/HOL Light × {viscosity, Eilenberg, coarea, sandpile, chip-firing, Minkowski ?}: nothing relevant.
  - "Lean Mathlib coarea / Eilenberg": TauCeti PRs #27658 (Lipschitz coarea) and #19528 (BV coarea, merged).
  - "de Rham curve / Minkowski question mark" with Lean/Isabelle/Coq: nothing.
- **Blocked or not checked:**
  - the Lean Zulip archive (no search endpoint);
  - Reservoir search (API 404);
  - Coq opam index, Mizar MML and Metamath for items 1–6;
  - the full Pegden–Smart / GAFA citation lists ("cited by"). OpenAlex is the next step if needed.
