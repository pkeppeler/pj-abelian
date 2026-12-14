# L33 phase A: choice of base library and pin

## Decision

**Base: TauCeti @ `36c3a6a1a733119b5df3dc6028e26d69ecca6a8c` (2026-12-14), Lean `v4.37.0-rc2`, Mathlib
`a7bad5ae42e320dcf36ebf887120108d5239c727` (from TauCeti's own lake-manifest).** Pinned as a lake git dependency in
`lakefile.toml`; nothing vendored, nothing ported.

Why, in order of weight:

1. **TauCeti already proves the cross-cut theorem for general arcs.** The librarian's survey (FORMALIZATIONS.md sec. 1)
   lists Janiszewski and the JCT in TauCeti, and records the general-arc theta lemma as a gap (only HOL Light / Isabelle;
   schoenflies-lean polygonal only). At `36c3a6a`, `TauCeti/Analysis/Complex/Conformal/PrimeEnd/Crosscut/Decomposition.lean`
   contains, for an arbitrary injective crosscut `τ` (no polygonality) of a bounded open set `U ⊆ ℂ` whose frontier is a
   Jordan curve:
   - `Path.IsCrosscut.disjoint_and_union_filledHull_sdiff`: for complementary injective frontier arcs α, β
     (`range α ∩ range β = {x, y}`), the insides of `τ ∪ α` and `τ ∪ β` are disjoint and cover `U \ range τ`;
   - `Path.IsCrosscut.filledHull_union_filledHull_eq_closure`, `..._inter_filledHull_eq_range`: closed form, the two
     filled hulls cover `closure U` and meet exactly in `range τ`;
   - `Path.IsCrosscut.connectedComponentIn_eq_filledHull_sdiff`: each inside is a component of `U \ range τ`;
   - `Path.IsCrosscut.exists_eq_filledHull_of_union_eq_closure`: uniqueness of the two pieces.
   `IsCrosscut τ U` is `Injective τ ∧ τ 0 ∈ frontier U ∧ τ 1 ∈ frontier U ∧ τ (0,1) ⊆ U`, exactly our cross-cut notion.
   So phase B is a restatement, not a 1,500-4,000-line port (the librarian's Route A estimate).
2. It also has everything else C1-C4 need from planar topology: JCT in `filledHull` form with frontier = curve for both
   sides, `isJordanCurve_range_union_range_of_inter_eq_pair` (two arcs glue to a Jordan curve), `janiszewski`, arc
   non-separation, Jordan curve = frontier of a bounded open set ⇒ that set is the inside.
3. Apache-2.0, sorry-free (CI-enforced), actively maintained. Newer than the Trellis pin (v4.33.0), as the brief allows.

Costs and risks, stated plainly:
- **Not the Trellis pin.** v4.37.0-rc2 / Mathlib a7bad5ae vs Trellis v4.33.0 / db584cd. L33's statements are pure
  planar topology on abstract arcs and do not import Trellis or L8, so the two pins never have to meet in one build.
  If a later line needs them together, the bridge is by statement matching (as TrellisBridge does), not by import.
- **Release-candidate toolchain.** TauCeti tracks Mathlib master; we stay at the pin and do not follow it.
- **Mathlib cache in this sandbox.** At Mathlib a7bad5ae the cache tool reads `cache.mathlib.org`, which this
  environment's proxy refuses (HTTP 403). The legacy Azure mirror `lakecache.blob.core.windows.net` is allowed but holds
  none of the 9187 files for this commit (checked with `MATHLIB_CACHE_GET_URL`). So here Mathlib is built from source
  (see the build table). On a GitHub runner `lake exe cache get` should work (cache.mathlib.org is public); the CI
  workflow should do that. The `lean4` toolchain host `release.lean-lang.org` is also refused here; toolchains were
  installed from the GitHub release tarballs (`github.com/leanprover/lean4/releases/download/<tag>/lean-<ver>-linux.tar.zst`).
- **Large dependency.** The TauCeti checkout is about 1.1 GB, but `lake build` of our library builds only the import
  closure of the modules we import (Mathlib part included).

## Candidates checked

| candidate | pin | what it has for us | verdict |
|---|---|---|---|
| TauCeti | `36c3a6a`, v4.37.0-rc2 | JCT (filledHull API), Janiszewski, arc non-separation, **general-arc crosscut decomposition** | **chosen** |
| schoenflies-lean | `05a43d2`, v4.32.2 | JCT, arc complement, crosscut theorem **with `IsCrosscut.polygonal` hypothesis**, Schoenflies | not chosen: theta for general arcs would be a port (Janiszewski + 380 HOL Light lines) |
| epfl-lara/jordan-curve-theorem (HOLLight-Lean) | `e442525`, v4.29.0 | Hales' grid-proof JCT and `simple_arc_conn_complement` | no Janiszewski, no theta (grep for `janiszewski`, `theta`, `split_inside`: 0 hits in 1079 theorems); it is a one-off translation of `Jordan/`, not of `Multivariate/moretop.ml`, and the repository has no translator tooling that could produce moretop.ml's lemmas |

## Build evidence

All in a scratch directory outside the repository, 4 cores, 15 GB RAM.

| step | command | result |
|---|---|---|
| toolchains | `release.lean-lang.org` refused (403); tarballs from `github.com/leanprover/lean4/releases/download/v4.37.0-rc2/` and `.../v4.32.2/`, unpacked into `~/.elan/toolchains/leanprover--lean4---<tag>` | `lean --version`: 4.37.0-rc2 (commit 97c12b4b), 4.32.2 (commit f3b06c70) |
| schoenflies-lean Mathlib cache | `lake exe cache get` (Mathlib v4.32.2 reads `lakecache.blob.core.windows.net`) | 8639 files, **1 min 28 s**, 0 failures |
| TauCeti Mathlib cache | `lake exe cache get` (reads `cache.mathlib.org`) | **refused by proxy (403)**; with `MATHLIB_CACHE_GET_URL=https://lakecache.blob.core.windows.net/mathlib4`: 9187/9187 files not found |
| TauCeti crosscut closure from source | `lake build TauCeti.Analysis.Complex.Conformal.PrimeEnd.Crosscut.Decomposition TauCeti.Analysis.Complex.PlaneSeparation.Basic` | **success, 10900 jobs, 0 errors, wall 53 min 3 s** (user 185 min, sys 21 min), 13:34-14:27 UTC |
| lines/L33 on that base | `lake build` in lines/L33 (packages hard-linked from the scratch build; `lake-manifest.json` pins identical to TauCeti's) | **success, 10907 jobs, 0 warnings, 0 errors**; our 5 files compile in about 1 min |
| axioms | `lake env lean AxiomCheck.lean` | all 9 top theorems `[propext, Classical.choice, Quot.sound]` |
| schoenflies-lean | `lake build Schoenflies.JordanClosed` (imports `crosscut_theorem`, `jordan_curve_theorem`) | **success, 2453 jobs, 0 errors, wall 2 min 28 s** (with the Mathlib cache) |

For CI: `lake exe cache get` in lines/L33 should fetch Mathlib a7bad5ae from cache.mathlib.org on a GitHub runner; the
TauCeti part (a few hundred modules in our closure) is built from source. Not verified from this sandbox.
