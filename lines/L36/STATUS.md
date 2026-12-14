# L36 status: Step D in Lean (identification u = u*, top(u* - b) = h)

Base: L33's pin. TauCeti @ `36c3a6a1a733119b5df3dc6028e26d69ecca6a8c` (Apache-2.0), Lean `v4.37.0-rc2`, Mathlib
`a7bad5ae42e320dcf36ebf887120108d5239c727` (from TauCeti's manifest; `lake-manifest.json` is L33's, unchanged).
Build: `lake build` in this directory. Axioms: `lake env lean AxiomCheck.lean` (every listed theorem
`[propext, Classical.choice, Quot.sound]`; output in `axioms.txt`). No `sorry`, no `axiom` declarations, no
`native_decide` / `implemented_by` / `unsafe` / `ofReduceBool` in `L36StepD/`.
In this sandbox `lake exe cache get` works (cache.mathlib.org reachable), so Mathlib is not built from source.

Source of truth: `lines/L9/PROOF.md` sec. 4 (Theorem I, P1-P6, 4.3-4.6), `lines/L9/NOTES.md` sec. 4,
`lines/L10/NOTES.md` secs. 1-4.

## Proved (Lean, this pin)

### Layer A: construction-free analysis

| item | source text | Lean | status |
|---|---|---|---|
| A1 one-dimensional fact | L9 NOTES 4.3: "if f is continuous on [a, b] and D^+f(t) <= 0 for all t outside a countable set E, then f is nonincreasing" | `L36.antitoneOn_of_dini` (usual `∀ᶠ` form), `L36.antitoneOn_of_frequently_dini` (weaker `∃ᶠ` hypothesis), core `L36.le_of_frequently_dini`; Lipschitz form `L36.sub_le_of_dini` | **proved** |
| A2 Lemma R | L9 NOTES 4.3 (statement quoted in `LemmaR.lean`) | `L36.lemmaR_pg`; one-dimensional step `L36.segment_bound`; a.e. line to every line `L36.forall_of_ae_of_closed`; hypothesis (i) in the NOTES form gives the local form `L36.hloc_of_pieces` | **proved** |
| A3 C3 applied | PROOF.md 4.1 step 1: "P5 + Eilenberg's inequality (Federer 2.10.25): a.e. line meets N' cap K countably" | `L36.ae_countable_line`, `L36.ae_countable_line_restrict` | **proved**, from TauCeti |
| A5 Lemma B1 | L9 NOTES 4.12 (Lipschitz route) | `L36.lemmaB1`, `L36.lemmaB1_continuousOn`; `L36.lipschitzOnWith_of_deriv_bound` (Mathlib restated) | **proved** |
| A6 corner rays | PROOF.md 4.5 step 2 (quoted in `CornerRay.lean`) | `L36.ray_bound` (Dini bound with continuous variable constant β ⟹ `‖g r0 - g ρ‖ ≤ ∫_ρ^{r0} β`), `L36.integral_one_sub_log_le`, `L36.ray_bound_log` (β = C(1 - log t): `‖g r0 - g ρ‖ ≤ C r0 (2 - log r0)` uniformly in ρ ∈ (0, r0], r0 ≤ 1) | **proved** |
| A7 C¹ gluing (P2) | L10 NOTES 2.4 "Du* extends continuously to the seam", 3.2; used to pass from piecewise C¹ data plus one continuous gradient field to u* ∈ C¹ | `L36.hasFDerivAt_of_off_thin`; FTC on every segment `L36.segment_ftc_e`, `L36.segment_ftc_f` (Mathlib FTC off a countable set, then a.e. line → every line by continuity) | **proved** |
| A8 regularity part of Theorem I | L9 NOTES 4.0 proof: "P5 and Lemma R (any two directions) with P4 and P2 give u* in C^{1,1}_loc on the open quadrant" | `L36.regularity` (on `P2 = Fin 2 → ℝ`, L35's plane, sup norm, coordinate directions); `L36.ae_mem_pieces` and `L36.volume_curve_eq_zero` (the residual is Lebesgue-null); helpers `coord_decomp`, `pgram_eq_closedBall`, `lines_of_curves` | **proved** |
| B0 second-order condition | L9 NOTES 4.1: "At that local max, D^2u(x) <= D^2phi(x)" | `L36.hess_nonpos_of_isLocalMax`: `g` differentiable near `x`, local max at `x`, `Dg` differentiable at `x` with derivative `H` ⟹ `H h h ≤ 0` (only `C^{1}` near `x` and a derivative of `Dg` at `x` are assumed, as at a Rademacher point of a `C^{1,1}` function) | **proved** |

Statement details a referee must check:

* `lemmaR_pg` (parallelogram form of Lemma R). `G : V → W` (any real normed spaces; in the application `G = Du*`),
  parallelogram `Pgram p e f r = {p + a e + b f : |a|, |b| ≤ r}`, `r > 0`, `C ≥ 0`. Hypotheses:
  - `hG`: `G` continuous on the parallelogram (this is "u in C^1");
  - `hlocE`, `hlocF`: at every point `x` of the parallelogram off `N`, for every `ε > 0`, eventually for `s → 0⁺`,
    `‖G (x + s e) - G x‖ ≤ (C + ε) s`, and the same along `f`. This is the local content of NOTES (i);
    `hloc_of_pieces` derives it (with `C ‖v‖`) from (i) as written: `x` in an open piece `D`, `G` `C`-Lipschitz along
    segments in `D ∩ K`, `K` a neighbourhood of `x`;
  - `hlineE`: for a.e. `b ∈ [-r, r]`, `{a ∈ [-r, r] : p + a e + b f ∈ N}` is countable; `hlineF` the same with the
    roles swapped. This is NOTES (ii) restricted to the parallelogram.
  Conclusion: `‖G (pg a b) - G (pg a' b')‖ ≤ C (|a - a'| + |b - b'|)` for all parameters in `[-r, r]`. With
  `e`, `f` linearly independent the right side is `≤ C κ ‖x - y‖`, κ the norm of the coordinate map: this is NOTES'
  "Lipschitz on every compact parallelogram with constant κ C_P".
* `ae_countable_line`. Hypotheses: `N ⊆ ⋃ n, γ n '' [0, 1]` with each `γ n` Lipschitz on `[0, 1]` (P5: "countably
  many rectifiable curves", Lipschitz-parametrised); lines `a ↦ line a b` labelled by a Lipschitz `coord` with
  `coord (line a b) = b`, each line injective. Conclusion: for a.e. `b`, `{a | line a b ∈ N}` is countable. Proof:
  TauCeti `LipschitzOnWith.ae_hausdorffMeasure_inter_preimage_lt_top` with `t = 0` (counting measure). TauCeti's
  constant is `μ (ball 0 1)`, not Federer's sharp constant; only a.e. finiteness is used, so the constant does not
  matter (FORMALIZATIONS sec. 2 item 2: answered).
* `regularity` (A8). Hypotheses: `Ω` open; `u`, `G` continuous on `Ω`; pieces `D i ⊆ Ω` open with
  `HasFDerivAt u (G x) x` on each piece; for each compact `K ⊆ Ω` a `C ≥ 0` with `‖G x - G y‖ ≤ C ‖x - y‖` whenever
  `segment x y ⊆ D i ∩ K` (NOTES Lemma R (i), i.e. P4 on the pieces); `Ω \ ⋃ D i ⊆ ⋃ n, γ n '' [0, 1]` with `γ n`
  Lipschitz (P5). Conclusions: `HasFDerivAt u (G x) x` at every `x ∈ Ω`, and `G` Lipschitz on a closed ball around
  every point (`u ∈ C^{1,1}_loc`). The directions are the coordinate axes: A3 gives a.e.-line countability in every
  direction for Lipschitz curves, so NOTES' steep directions (needed there for "the seam meets each line once") are
  not needed. This also answers R32 C6: the parameter-form bound of `lemmaR_pg` is converted to `LipschitzOnWith`
  inside `regularity` (constant `2C`, from `|h 0| + |h 1| ≤ 2‖h‖`).
* R32 C5 (`hlocE` at boundary points of the parallelogram): in `regularity` the parallelogram of radius `r` sits
  inside a ball of radius `2r` in `Ω`, which is the compact `K` of (i); `hloc_of_pieces` then supplies `hlocE`,
  `hlocF` at every point of the smaller parallelogram off `N`, boundary points included.
* `lemmaB1`. `u` `G`-Lipschitz on `S ∪ D`, `u = 0` on `D`, `B ⊆ closure D`, `u = 0` on `B` ⟹ `u` `G`-Lipschitz on
  `S ∪ B`. In the application `S = Q ∩ Ω`, `D` = the wall touches (dense in the walls, L10 6.6), `B` = the walls
  and corner, where u* is defined as 0. R32 C7: `L36.lipschitzOnWith_union_of_tendsto` takes NOTES' hypothesis shape
  (`u` Lipschitz on `S`, `u → 0` at the points of `D ⊆ closure S`, `u = 0` on `D`) and gives `lemmaB1`'s.

### Layer C: the seam (L10 Theorem 1 (b)-(d)) in L33's model; discharges L33's `SeamInput`

`L36StepD/SeamGraph.lean`, namespace `L36.SeamGraph`. Uses L33 (`lakefile.toml` requires `../L33` by path; the
manifest's git pins are unchanged). The tree model is L33's (`L33.G3`): node state `St = (Xa, Ya, r, dX, dY)`,
`gStep t s false/true` = the children `[a, m]`, `[m, b]` with the mediant rule `sX`, `sY`, `gNode t p` = node at path
`p`, `Valid s := 0 < r ∧ 0 < dX ∧ 0 < dY`. Everything holds for any `t > 1` and any valid root.

| L10 NOTES 1.2 | Lean | status |
|---|---|---|
| (b)-(c) at the Farey points: X and Y increase together | `comonoX`, `comonoY` (endpoints of all nodes: `X < X' ⟹ Y ≤ Y'` and `Y < Y' ⟹ X ≤ X'`) | **proved** |
| definition of the seam over ξ | `seamF t root ξ := X̂(ξ) - ξ`, `X̂(ξ) := sSup {X(P) : P a node endpoint, ξ(P) ≤ ξ}` (`Xh`); a definition, not an input | def |
| X̂ at the Farey points | `Xh_pt`: `X̂(ξ(P)) = X(P)` | **proved** |
| (b) continuity | `Xh_continuousOn`, `seamF_continuousOn` on `[ξ(a), ξ(b)]` (half-open descent `descendR`/`descendL` + `shrink`: `dX, dY ≤ κ^d ·` root's, from L33 `node_bounds`) | **proved** |
| (c)-(d) the seam point over ξ is in every node rectangle containing ξ | `seam_XY_bracket` | **proved** |
| (c) Y also increasing along the seam | `Yh_le_pt`, `Yh_mono` (`Yh ξ = 2ξ - X̂ ξ`) | **proved** |
| (d) 1-Lipschitz graph | `seamF_lipschitz`: `|f(ξ') - f(ξ)| ≤ |ξ' - ξ|` (non-strict form; the strict form and "meets steep lines once" are not needed: A3 needs only Lipschitz curves) | **proved** |
| L33 `Package.SeamInput` fields `cont`, `onS`, `onSb`, `rect` | `seamInput_fields`: the four fields verbatim, for `Fl.f := seamF t root` | **proved** |

Consequence for L33: `SeamInput root Fl` (L33's tag (a), source L10 Theorem 1) holds for any fill family whose seam
function is `seamF t root`; it no longer needs to be an input. The statement is about L33's own `St`/`gNode`/`S`/`Sb`/
`seamRect`/`graphOn`, imported, not restated.

### Layer C: exact seam moments (L10 NOTES 2.0)

`L36StepD/Moments.lean` (generic), `L36StepD/SeamMoments.lean` (instantiated). L8's `Construction.lean` takes the
unit-interval moments as the *definition* of the construction's integrals and says "The Riemann-sum limit is not
[proved]". This closes that: the limit profile is defined and its moments are proved.

Generic setting: a node `(c, ℓ, x, d, r)` (left end of the parameter interval, length, left value, increment, ratio);
mediant split `[a, m] = (c, ℓ r/(1+r), x, σ(r) d, 1 + r)`, `[m, b] = (c + ℓ r/(1+r), ℓ/(1+r), x + σ(r) d,
(1 - σ(r)) d, r/(1+r))` (lengths from `|[a, m]| = 1/(k_a k_m)`); `SplitOK σ κ`: `κ < 1`, `0 < σ r ≤ κ`, `1 - σ r ≤ κ`.

| item | Lean | status |
|---|---|---|
| the profile, defined | `prof σ root c := sSup {x(P) : P a node endpoint, c(P) ≤ c}` | def |
| it passes through every Farey endpoint, is monotone, and is bracketed on every node | `prof_pt`, `prof_mono`, `prof_bracket`; order of the endpoint data `mono_le` (with `minimal`, `maximal`, `box`) | **proved** |
| mean of a node | `integral_prof`: `∫_c^{c+ℓ} prof = ℓ (x + θ(r) d)` given `0 ≤ θ ≤ 1` and the additivity identity `hadd` | **proved** |
| second moment of a node | `integral_prof_sq`: `∫ prof² = ℓ ((x + θ d)² + v(r) d²)` given `x_root ≥ 0`, `0 ≤ v ≤ θ(1-θ)`, `hadd`, `hadd2` | **proved** |
| X, Y means (any `t > 1`) | `moment1_X`, `moment1_Y` with L8's `sX`, `sY`, `thX`, `thY`; identities `hadd_X`, `hadd_Y` | **proved** |
| X, Y second moments (at tau) | `moment2_X`, `moment2_Y` with `vX`, `vY`; the additivity defect is `r t (t+1) p(t) / (2 (r+t)² K²)` (`hadd2_X_gen`, `hadd2_Y_gen`, exact for every `t > 1`), zero at tau (`tau_root'`); `vX ≤ thX(1-thX)` needs `t² ≤ 2t + 1` (true at tau) | **proved** |

Proof: the closed forms `F1`, `F2` are additive under the split (`F1_add`, `F2_add`); the integral is additive
(adjacent intervals); both lie in `[ℓ x, ℓ (x+d)]` (resp. `[ℓ x², ℓ (x+d)²]`), so the error of a node is at most
`ℓ d` (resp. `2 M ℓ d`); by induction it is at most `κ^k` times that for every `k`, hence 0. This is NOTES' Riemann
sum argument with the error carried node by node.

### Layer C: the L8 construction algebra, re-checked at this pin

`L36StepD/L8/*.lean` are lines/L8/SandpileL8/{Algebra, Seam, Tree, SeamCurve, Contact, ContactY, Lambda, Construction,
Hexagon, Hexagon2, Wall, Pieces}.lean (L8, Lean v4.21) re-checked at this pin. **Every name and every statement is
unchanged** (namespace `SandpileL8`, so a referee script can compare them with L8 directly). Only proof lines
changed, for Mathlib drift: `div_add_div_same` → `← add_div` (Algebra `h_sq_add_beta_sq_general`), the
`linear_combination` coefficient in `halfDir_ford`, `right_angles` (Hexagon), `halfDir_fordY` (Hexagon2), one
added `≠ 0` fact (Seam `GW_mul`), and trailing `ring` calls that `field_simp` now closes. The diff against L8 is
exactly these lines (`diff` of each file, import lines rewritten `SandpileL8.` → `L36StepD.L8.`).
All 111 theorems are in `AxiomCheck.lean`.

## Hypothesis-only items (named inputs, with sources)

None yet in the Lean: no theorem proved so far takes a named external input. Planned, after the agreement with L37
(docs/lines.md, L37 brief): C1(a) enters as L37's single named input `AnnalsThm12` (Trellis `BandOdometerTheorem`
restated), through L37's theorems `C1a1` (upper half) and `C1a2` (lower half), combined with L35's Γ₃ by R32's bridge
(`analysis/referee_32/R32Bridge.lean`: `C1a1_L35`, `C1a2_L35`). The fill enters through L37's Theorem F (L13
C11_extension.md) and GAFA Thm 5.5 / Defs 5.6-5.8 / Thm 7.1 / Sec. 7.2 statements, by L37's names. Jensen's lemma is
not an input: willmfeldman's library proves it (`JensenContactSetPositiveMeasureOnClosedBallTheorem.proof`).
L33's modelling-package Props are passed through.

## Not done yet

* Lemma S (L9 NOTES 4.13) is planned to be avoided: on Ω the axis pieces P0, Y0 and the band are symmetric
  quadratics, so reflected they are single pieces with no interface on the axes (NOTES 4.13, "sufficient piece
  condition"); only the point S(0) needs a separate C¹ argument.
* Layer B: Lemma V (needs L35's Γ₃, `IsViscSuper`/`IsViscSub`, and willmfeldman's Jensen lemma
  `JensenContactSetPositiveMeasureOnClosedBallTheorem.proof`, which L35 imports; so the Jensen input H-J of the plan
  is not needed). Waiting for L35's merge into the integration branch.
* Layer C: layer C beyond L8 (seam extension to real c, exact moments,
  piece Hessians as band-packing circles), layer D (assembly, P1-P6, top theorems).
