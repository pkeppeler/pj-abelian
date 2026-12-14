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
* `lemmaB1`. `u` `G`-Lipschitz on `S ∪ D`, `u = 0` on `D`, `B ⊆ closure D`, `u = 0` on `B` ⟹ `u` `G`-Lipschitz on
  `S ∪ B`. In the application `S = Q ∩ Ω`, `D` = the wall touches (dense in the walls, L10 6.6), `B` = the walls
  and corner, where u* is defined as 0.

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

None yet in the Lean: no theorem proved so far takes a named external input. The planned list (sent to the
orchestrator with the plan) is H-a1 `C1a_a1`, H-a2 `C1a_a2` (lower half only), H-b `C1b_Thm5_5`, H-e `C1e_Thm7_2`,
H-f `C1f_Sec7_2`, possibly H-J `CIL_LemmaA3` (Jensen), plus L33's modelling-package Props passed through.

## Not done yet

* A6 (PROOF.md 4.5 step 2, ray integration at the corners).
* Lemma S (L9 NOTES 4.13) is planned to be avoided: on Ω the axis pieces P0, Y0 and the band are symmetric
  quadratics, so reflected they are single pieces with no interface on the axes (NOTES 4.13, "sufficient piece
  condition"); only the point S(0) needs a separate C¹ argument.
* Layer B (needs L35's Γ_3 and viscosity definitions), layer C beyond L8 (seam extension to real c, exact moments,
  piece Hessians as band-packing circles), layer D (assembly, P1-P6, top theorems).
