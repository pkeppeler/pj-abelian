# FORMALIZATIONS: what our proof cites, and whether it is formalized

Librarian note, 2026-12-14. This follows `PROTOCOL.md`. Every repository below was cloned fresh (read-only, shallow) and **grepped, not built**. Sorry counts exclude comments and the `sorry` holes in Comparator/lean-eval *challenge* files, which are deliberate statement templates. "Verified" means I read it in the source. No third-party code is vendored here; statements are quoted short, for identification only.

## 1. Jordan curve theorem, theta-curve / cross-cut lemma, arc non-separation (Lean)

### Verdict

- **We do not need to formalize the Jordan curve theorem (JCT) ourselves.** At least six independent, sorry-free Lean 4 proofs of the general (continuous) JCT exist, all Apache-2.0 except TuriMath. Two of them also prove Schoenflies.
- **Arc non-separation** is proved in five of them.
- **The gap is the theta-curve / cross-cut lemma for a *general* arc.**
  - The only Lean cross-cut theorem (`schoenflies-lean`) requires the cross-cut to be **polygonal**. Our cross-cuts are circle arcs and de Rham curves.
  - Isabelle and HOL Light have exactly the general statement (`split_inside_simple_closed_curve` / `SPLIT_INSIDE_SIMPLE_CLOSED_CURVE`), proved from Janiszewski's theorem plus the JCT. TauCeti already has both of those in Lean.
  - So the gap is a port of about 380 HOL Light lines. That is not a from-scratch JCT.
- **Mathlib itself still has no JCT.** Issue #35222 "Jordan Curve Theorem (JCT)" is open (2026-02-13). PR #36770 "invariance of domain via Brouwer's fixed point theorem" is open (2026-03-17). Both are metadata only, since mathlib4 is outside this session's GitHub API scope.

### What our assembly needs, and where it already exists

| need (L10 NOTES §§7.4, 9.2, 11.3) | Lean, sorry-free | other provers |
|---|---|---|
| JCT for a continuous injective loop: two components, bounded inside, frontier = curve | jordan_pick; alok; epfl HOLLight-Lean; TuriMath; schoenflies-lean; TauCeti; MovingSofa (wraps jordan_pick) | HOL Light `JORDAN_CURVE_THEOREM` (paths.ml); Isabelle `Jordan_curve`, `Jordan_inside_outside`; Mizar `JORDAN` (Korniłowicz 2005); Hales, HOL Light `Jordan/` |
| An arc does not separate the plane | jordan_pick `arc_not_separates`; schoenflies-lean `arc_complement`; TauCeti `Path.isConnected_compl_range_of_injective`; epfl `simple_arc_conn_complement`; TuriMath `Proof/Arc.lean` | HOL Light `PATH_CONNECTED_ARC_COMPLEMENT` / `CONNECTED_ARC_COMPLEMENT` (degree.ml) |
| Theta-curve / cross-cut: an arc across a Jordan domain, endpoints on the boundary, splits it into exactly two Jordan domains | **only polygonal cross-cuts**: schoenflies-lean `crosscut_theorem` | **general arcs**: HOL Light `THETA_CURVE_INSIDE_CASES` + `SPLIT_INSIDE_SIMPLE_CLOSED_CURVE` (moretop.ml); Isabelle `split_inside_simple_closed_curve` (HOL-Analysis/Jordan_Curve.thy) |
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
| [TauCetiProject/TauCeti](https://github.com/TauCetiProject/TauCeti) @ `36c3a6a` (2026-12-14) | v4.37.0-rc2 / `a7bad5ae` | On ℂ: `IsJordanCurve.natCard_connectedComponents_compl_eq_two`, `frontier_connectedComponentIn`, `filledHull` inside/outside API, `Path.isConnected_compl_range_of_injective` (arc non-separation), `IsJordanCurve.isConnected_compl_of_ne` (proper subcontinuum), **`janiszewski`**, Carathéodory for Jordan domains, Schoenflies with prescribed boundary map. `HasJordanSeparation` class with instances for ℂ, `EuclideanSpace ℝ (Fin 2)` and the sphere | 0 real in the whole library (6 hits are prose) | Apache-2.0. **Actively maintained** (pushed today), incubated by the Lean FRO and the Mathlib Initiative. AI-written, human-reviewed roadmap. | A large library (1.1 GB checkout). The JCT import chain pulls in `AlgebraicTopology.Singular.JordanBrouwer`, so extracting a subset is non-trivial. Best long-term dependency if we move to a recent toolchain. |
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

### The theta-curve gap: best reference and an honest size estimate

**Best reference: HOL Light `THETA_CURVE_INSIDE_CASES` + `SPLIT_INSIDE_SIMPLE_CLOSED_CURVE`.** It is about 376 lines of tactic proof (Isabelle's port is 234 lines). Its only inputs are:
- the JCT in inside/outside form;
- Janiszewski's theorem;
- arc non-separation;
- elementary connectedness facts.

**Route A (recommended): on top of TauCeti's ℂ API.** TauCeti provides `janiszewski`, JCT/`filledHull` and arc non-separation, so the port is close to line-by-line.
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

*Pending (Part C).*
