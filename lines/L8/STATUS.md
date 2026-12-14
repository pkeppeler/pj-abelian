# L8 status: Lean 4 + Mathlib formalization

Toolchain pinned: `leanprover/lean4:v4.21.0`, Mathlib tag `v4.21.0` (`lakefile.toml`, `lake-manifest.json`).
Build: `lake exe cache get && lake build` (green locally, 2026-12-12). Axiom check: `lake env lean AxiomCheck.lean`
lists all 1090 theorems/lemmas of the default target (1071 before the 19 cross-family mutants `XFam.fl*`/`XFam.pt*`, which are theorems that a mutated check computes `false`) (regenerate with `./gen_axiomcheck.sh`); `AxiomCheckYT{0,1,2}.lean` list the 4000 shard theorems (shard 0: 1610, including the 21 `XFamFan`/`XFamAsm` theorems): 3614 generated test instances (3513 at M4, 47 for per-triangle avoidance, 54 strict `Z` orientations), the 9 pieces, the S1-S4 and Lemma Y relation/piece theorems, covering, the two assemblies, the tree theorems (`YTree.lean`) and the cross-interval assembly (`YCrossTree.lean`) the L10 faithfulness theorems (`YFaithL10.lean`) and the fill-level theorem (`YFill.lean`) (shards, separate CI job `instances`; shard 0 imports `YLAssemble`, hence builds every instance, about 95 min). Every one reports `[propext, Classical.choice, Quot.sound]`, or a subset.
No `sorry`, no `native_decide`, no extra axioms. CI (`.github/workflows/lean-l8.yml`) re-checks this on GitHub:
first green run https://github.com/pkeppeler/pj-abelian/actions/runs/48999684646 (commit 081aee8, 91 theorems);
https://github.com/pkeppeler/pj-abelian/actions/runs/49001105985 (commit 0a7aafe, 97 theorems);
https://github.com/pkeppeler/pj-abelian/actions/runs/49001691537 (commit 2d64445, 103 theorems).

**Trellis bridge** (`TrellisBridge/`, separate Lake project, Lean v4.33.0, Trellis pin 45094b2): 42 theorems, not in the
default target; built and axiom-checked by `.github/workflows/lean-trellis.yml` (weekly, on bridge pushes, on demand); first green run
https://github.com/pkeppeler/pj-abelian/actions/runs/49285120764. Details: `TRELLIS_CHECK.md` secs. 5-10.

Legend: **proved** = compiles; `#print axioms` shows only the standard three. **hyp** = the
statement carries an explicit hypothesis that is not proved here.

**L28 certificates** (`SandpileL8/L28Certs.lean`, default target): source `lines/L28/lean/L28Certs.lean` at commit
1b67278 (data to W = 3002), compiled unchanged; details and checks in `L28CERTS.md`.

Local setup note: the GitHub API is gated in this session, so elan cannot resolve toolchains itself. The
Lean v4.21.0 release tarball was downloaded directly and linked with `elan toolchain link`. CI uses plain elan.

## Non-vacuity of the headline theorems

A theorem whose hypotheses contradict each other is true and useless, and CI cannot see that. For each theorem the
README relies on, how its hypotheses are known to be satisfiable: (a) no hypotheses left beyond ranges every instance
meets; (b) the hypotheses are statements about the concrete τ-model, proved in Lean (theorems named); (c) open
hypotheses, so **the theorem says nothing if one of them is false**; (d) arbitrary data.

| theorem(s) | class | why |
|---|---|---|
| grid: `identity_char`, `identity_unique`, `sandpile_identity`, `burns_iff_fscFree`, `e_equiv_zero`, `band_of_twos_iff` | (a) | only `W, H` (with `1 ≤ W, H` where stated); `Ustar` is a definition (`Ustar_isLeast`) |
| `least_action` | (a) | hypothesis `IsLeast {o \| OdoAdm …} o` is met by `exists_least_odo` whenever the class is nonempty |
| `burns_iff_odometer_one` | (a) | hypothesis: `s` stable on the grid (e.g. `s = 0`, or `s = e` by `e_nonneg`, `e_le_three`) |
| `band_rows` / `band_rows'` | (a) | `hB` is discharged by `Ustar_ge_B` (`band_rows'`); `YbOK W yb ∧ 2 yb ≤ H` has a witness for every `W ≥ 0` (`exists_yb_sqrt2`) once `H` is large |
| switch height: `switch_iff`, `band_row_iff`, `sum_formula`, `no_band_row`, `e_values`, `cap_lt_sqrt2` | (a) | only `W, H ≥ 1` and the stated range of `H`; `capC` is a definition (`cap_spec`) |
| Bernstein-checker instances (`YT/`, `YL/`, `YCrossT`, `XFamCert`, `CertPilot.wz_*`) | (a) | each is an unconditional sign statement on a box; mutants (`XFam.fl*`, `pt*`, `wroot_mut`) show the checks are not trivially true |
| `yStrictTheorem`, `lemmaYTheorem`, `cover` | (b) | antecedent `RealParam r q` (L10 Thm 4) holds at every node of every unit-interval tree (`unitRoot_real`, `node_real`; used by `nodeFacts`) |
| `yAll_II`, `yAll_fills`, `l10_II`, `l10_fills`, `crossFamily_certs` | (a) | no hypotheses beyond the index ranges |
| `fill_level` | (c) | `FillRed o F` (LPS Thm 7.1 + the fill reduction) for the actual LPS fills is not proved; it is consistent (`F = ∅` satisfies it), but if it fails for the real fills the theorem does not apply to them |
| `crossFamily_contacts_all n` (L11 4.5, every `n`) | (c) | open: only `pTree` and `pRight`, both about the seam-P contact set `CP`, which is still an arbitrary set here (no Lean P tree yet). They are consistent (`CP = ∅` meets both), so the theorem is not vacuous; it says nothing about the real P contacts until the P tree is in Lean. Everything else (`yTree`, `wTree`, `wBelow`, `wRoot_h`, `wInRoot`, `yAbove`, `lTree`, `lLeft`, `wRootOff`) is proved for the Lean trees |
| seam centre: `switch_ratio_of_seam`, `centre_closure` | (b) | the construction meets every hypothesis: `IX0_eq`, `IY0_eq`, `centre_conditions`; composed with no hypotheses in `switch_ratio_of_construction` (unit-interval moments are the closed forms by definition, see the feasibility note) |
| `tree_unique` | (b) | `t ≡ tau` satisfies `t = F(t_L, t_R)`, `t ≥ 1` (`F_tau`) |
| interval law: `law_param`, `tree_of_intervals` | (b) | the closed form (`A1c`, `Vc`, `σc`) meets every hypothesis on the whole Calkin-Wilf tree: `law_c`, `hm1_c`, `hm2_c`; applied: `law_param_applies` (`t = τ`), `tree_of_intervals_applies` (`SeamWitness.lean`) |
| node law: `node_equation` | (b) | `node_equation_hyps` (`tL = tR = τ`, `σ = σc r`); applied: `node_equation_applies` |
| wall laws: `wall_recursion`, `levels_eq_lam`, `IX_eq_tau` | (b) | `X_n = X0 λ^n`, `ell ≡ λ`, `I_n = τ X_n`, `J_n = (I_n² - X_n²)/2` meet all six hypotheses (`wall_hyps`, from `a1W_lam`, `a2W_lam`); applied: `wall_applies` |
| `switch_ratio_of_walls`, `cross_wall_IY`, `mu_of_cross` | (b) | all hypotheses discharged for the closed form: `switch_ratio_of_walls_applies`, `cross_wall_IY_applies`, `mu_of_cross_applies` |
| `centre_wall` | (b) | `centre_wall_applies` (`R = (h² - 1/4)/2`, from `h_sq_add_beta_sq`) |
| wall rows for the construction's own sums | (b) | `IXs n`, `JXs n` = infinite sums of the construction's unit-interval integrals of `X`, `X²` meet all `wall_recursion` hypotheses, wall law included (`wall_sums_hyps`); applied: `wall_sums_applies` (`I_X(-n) = τ X(-n)`, every `n`) (`WallSums.lean`) |
| all seam rows above, in the strong sense "the τ-model's moments are integrals of an actual curve" | (c) | input E1 (the closed-form unit-interval moments are definitions; see the feasibility note) |
| `L28Certs` | (d) | `c : ℕ → ℤ` arbitrary; satisfiable by the tabulated function (`L28CERTS.md`) |
| Trellis bridge (`TrellisBridge/`) | see `TRELLIS_CHECK.md` sec. 8.3 | undischarged hypotheses are listed there |

## Closed-form scaling for L33 (`Scaling.lean`, default target)

Stated with exact constants so L33 can match them by statement. `X(-k) = Xw k = X0 λ^k`, `Y(-k) = Ys k = Y0 μ^k`,
`w_k = wTouch k = (τ X(-k) - Y(-k)/τ)/2`, `Dw_k = DwT k = w_k - w_(k+1)`.
* `unit_scaling k`: `dX_k = X0 λ^k (1-λ)`, `dY_k = Y0 μ^k (1-μ)`, `Y(-k) ≤ Y0 μ^(k-1)` for `k ≥ 1`, and
  `dX_k + dY_k ≤ (X0 (1-λ) + Y0 (1-μ)) λ^k`.
* `wall_scaling k`: closed form of `Dw_k`; `Dw_k ≤ C0 λ^k`, `C0 = τ X0 (1-λ)/2`; `c0 λ^k ≤ Dw_k` with
  `c0 = τ(τ+1)/((τ²+1)(τ²+τ+1)) > 0` (`gap_pos`: `τ X0 (1-λ) - Y0 (1-μ)/τ = 2 c0`); `Dw_k > 0`.
These are statements about the closed-form data (the same data as the wall-law witness); identifying them with the
limit seam is input E1.

## Feasibility note: moving the seam row of the non-vacuity table to (b)

**What the seam theorems are.** Every Phase C seam theorem is a uniqueness (rigidity) statement over *candidate*
data: arbitrary reals `A1, V` per interval (`law_param`), arbitrary `tL, tR, σ` (`node_equation`), an arbitrary tree
function `t` (`tree_unique`), arbitrary sequences `X, I, J, ell` (`wall_recursion` and its corollaries). None is a
statement about one explicit object. So "(b)" has two separate meanings, and they have very different costs:
* **W (witness):** plug in the τ-model's closed-form values and prove the hypotheses. This makes each theorem
  non-vacuous and shows the τ-model is a solution. It does not show the values are the integrals of an actual curve.
* **E (meaning):** the closed-form values are the moments/integrals of the explicit limit seam. This is one input
  shared by every row: L10 sec. 2.0's Riemann-sum limit (`Construction.lean` and `YFaithL10.lean` call it E1). Today
  the unit-interval moments are *definitions* (`unitIntX`, `unitIntY`, `FD`'s `I`), with mediant additivity proved
  (`tree_of_intervals`, `integral_consistent`).
* Neither W nor E says the *sandpile's* seam obeys the laws. That is the physics input of the headline result, outside
  Lean in any form; the uniqueness theorems are exactly what turns it into the value of the ratio.

Ranked by cost (W unless stated):

| law / hypothesis (theorems) | reduces to, for the closed form | already in L8 | cost |
|---|---|---|---|
| centre conditions (`centre_closure`, `switch_ratio_of_seam`) | geometric series + Q(τ) identity | **done**: `IX0_eq`, `IY0_eq`, `centre_conditions`, `switch_ratio_of_construction` | 0 |
| tree fixed point (`tree_unique`) | `F(τ, τ) = τ`, Q(τ) | **done**: `F_tau` | 0 |
| interval law (H1) (`law_param`, `tree_of_intervals`) | `A1 = τ/(τ+r)`, `V = r(τ²-1)/(2(τ+r)²)`: rational identity in `r, τ` (no cubic) plus the ranges | `child_L`, `child_R`, `sigma_closed` | < 1 h |
| node law (`node_equation`) | parent law at `tL = tR = τ`, `σ = sX(r, τ)`: rational identity in `r`, uses the cubic | `sigma_closed` (same `linear_combination`), `sX_tau` | 1-2 h |
| wall laws (`wall_recursion`, `levels_eq_lam`, `IX_eq_tau`) | witness `X_n = X0 λ^n`, `ell ≡ λ`, `I_n = τ X_n`, `J_n = (I_n² - X_n²)/2`; `hI` ⇔ `a1W(λ) = τ(1-λ)`, `hJ` ⇔ a quadratic identity in Q(τ) | `psi_lam`, `wall_key`, `GW`, `lam_mul_K`, `lam_ratio_eq` | 2-3 h |
| cross wall, Y mode (`cross_wall_IY`, `mu_of_cross`, `switch_ratio_of_walls`) | `I_Y = Y/τ`, `Y_{n+1} = μ Y_n`: Q(τ) identities | `mu_mul`, `mu_ratio_eq`, `IY0_eq` | 1-2 h |
| `centre_wall` | `R := (Ixi² - 1/4)/2` with the construction's values; second law ⇔ `h² + β² = 1/2` | `h_sq_add_beta_sq` | < 1 h |
| **E for the wall rows**: `I_n`, `J_n` as `tsum`s of the construction's unit-interval integrals for all `n`, and `hI`, `hJ`, `hwall` for them | geometric series in λ, μ (exact) | `IX0` (`n = 0` only), `unitIntX`, `unitIntY` | 0.5-1 day |
| **E itself** (E1): closed-form unit-interval moments = integrals of the limit profile | analytic: a continuous seam as the limit of the Farey tree (uniform convergence from `node_bounds`), Riemann sums over the tree, `intervalIntegral` | `node_bounds` (`κ^d` increments), `seam_tau`, `children_add`, `FD`/`fdNode` | 1-2 weeks; Mathlib has the integrals, not the self-similar curve |

Conclusion: all W items together are about one day (mostly Q(τ) and rational identities, the same kind as
`sigma_closed`), after which every seam row is (b) in the witness sense. E is the one analytic gap, shared by all rows.

**W done (`SeamWitness.lean`, default target):** every row above except E. Two identities needed the cubic
(`hm2_c`: the numerator is `r τ (r+1)(τ+1)(rτ+r+τ)² · (2τ³-τ²-3τ-2)`; `a2W_lam`: `-τ(τ+1)(2τ³-τ²-3τ-2)`); the rest
are rational identities. `hm2_c` is checked by the reflective checker (`hm2_chk`: with `r = w/(1-w)` the reified
difference has numerator exactly 0 in `Z[σ][w]`; mutant `hm2_mut`), because a `field_simp; ring` proof peaked at about
13 GB and killed a CI runner. Build cost now about 15 s.

**E for the wall rows done (`WallSums.lean`):** `unitIntX2` (unit-interval integral of `X²`, same closed-form status as
`unitIntX`), `IXs n`, `JXs n` as `tsum`s for every `n` (`IXs_zero : IXs 0 = IX0`), closed forms `IXs_closed`,
`JXs_closed`, and `wall_sums_hyps` / `wall_sums_applies`. What remains of E is E1 itself (closed-form unit-interval
moments = integrals of the limit profile).

**Lower priority, the L11 4.5 (c) items:**
* `yAbove` (Y contacts of `I_n` have `η ≥ Dw_(m-1)`): all Y contacts are in the root container hull (`zc_desc`,
  `Uset_sub_hull`), so this is 8 vertex signs of `YP e`, or the exact identity `S_η(m) = Dw_(m-1)` plus the bottom edge;
  kernel-checkable like `XFamCert`. A few hours.
* `wRootOff`: the root contact of the wall node `[m-1, m]` equals the Y root contact of `I_(n+1)`, and L8's `yAll_II`
  already says contacts of different intervals differ. It needs the two normalisations (`n`, `n+1`) put in one frame
  (`zcY_unitRoot`, `oN`) and the identity `wC (rtW' e) =` that contact. About half a day.
* `CrossHypPL`: left wall = coordinate swap of the top wall, so `lTree`, `lLeft` reuse `XFamW` (hours). `pTree`,
  `pRight` need the P-side tree with Minkowski containers and a Lemma WZ analogue for the X and Y pentagons
  (`pside_proof.py`, `alphaP_proof.py`, about the size of `CertPilot`) plus a hull-of-Minkowski-sum lemma: 1-3 days.

## Phase A (`SandpileL8/Algebra.lean`): unconditional, all proved

| theorem | content |
|---|---|
| `tau_existsUnique`, `tau_unique` | `2t^3 - t^2 - 3t - 2` has exactly one real root (IVT on [1,2]; `p < 0` on `(-inf,1]`; strictly increasing on `[1,inf)`) |
| `tau_mem` | `1.7148059167 < tau < 1.7148059168` |
| `ratio_poly`, `ratio_cubic` | `ratio = (tau^2+2tau-1)/(tau^2+1)` is a root of `13x^3+23x^2-21x-47` |
| `ratio_mem` | `1.3627941 < ratio < 1.3627942` |
| `beta_poly`, `beta_cubic` | `beta = (1+2tau-tau^2)/(2(1+tau^2)) = (1+16tau-8tau^2)/26`, root of `104x^3+60x^2+22x-7` |
| `sum_sq_identity` | `2(1+t^2)^2 = (1+2t-t^2)^2 + (t^2+2t-1)^2` |
| `h_sq_add_beta_sq_general`, `h_sq_add_beta_sq` | `h^2 + beta^2 = 1/2`, identically in t |
| `ratio_eq_two_h`, `ratio_eq_two_sqrt` | `ratio = 2h = 2 sqrt(1/2 - beta^2)` |
| `lam_cubic`, `lam_wall` | `lambda = (6tau^2-7tau-2)/7`: root of `7l^3-10l^2+11l-4` and of the wall quadratic |
| `mu_cubic`, `mu_mul`, `mu_eq_inv` | `mu = (13-4tau^2)/7 = 1/(tau^2+tau+1)`, root of `7m^3-26m^2+27m-4` |
| `F_diag_fixed_iff`, `F_tau` | node map `F(t,t) = t` iff `p(t) = 0` (t >= 0) |
| `pillar_wall`, `pillar_square`, `pillar_width_linear`, `pillar_height_linear`, `pillar_death`, `pillar_death_tau` | L7 Lemma 12: c=0 wall identity, square side `1 - 1/t`, slopes `-(1+t^2)/(2t)` and `1+(t^2-1)/(2t)`, width = 0 iff rho = ratio |

## Phase B (`SandpileL8/Grid.lean`): finite grid, all proved

| theorem | content | hyp |
|---|---|---|
| `admissible_min` | admissible potentials (U = 0 off grid, Lap U <= 3 on grid) are closed under min | |
| `phi_le` | admissible U >= 2x(x-W-1) on the grid (discrete maximum principle) | |
| `exists_least`, `least_unique`, `Ustar_isLeast` | a unique least admissible integer potential `Ustar` exists | |
| `T_sd`, `tri_nonneg`, `two_mul_tri` | triangle profile facts | |
| `lbr_admissible` | LB-R `V = B + T(y) + T(H+1-y)` is admissible if `2 yb <= H` and `tri yb >= x(W+1-x)` | |
| `band_rows` | `Ustar = B` on rows `yb <= y <= H+1-yb` | **hyp: `Ustar >= B` on the grid** (Le Borgne-Rossin) |
| `ybOK_of_sq`, `exists_yb_sqrt2` | a valid `yb < (W+1)/sqrt 2 + 1` exists (the sqrt 2 bound) | |
| `integrality_lemma` | L6 sec. 5.1: `Phi <= U` | **hyp: `U >= B` on the grid** |

### Le Borgne-Rossin `Ustar >= B` (`SandpileL8/Identity.lean`): proved, unconditional (L9 NOTES sec. 1.1)

| theorem | content |
|---|---|
| `le_of_fscFree` | Lemma A: `V = 0` off grid and `Lap V` FSC-free => `V <= U` for every admissible `U` |
| `fscFree_of_two_le` | any configuration `>= 2` on the grid is FSC-free (replaces L9's Lemma C; `w = Lap_0(B 1_G) >= 2`) |
| `fscFree_topple`, `ind_erase` | Lemma B(ii): toppling an unstable site preserves FSC-freeness |
| `odoAdm_min`, `exists_least_odo` | the least odometer `o` (`o >= 0`, `w + Lap o <= 3`) exists |
| `loop` | toppling loop from `u = 0`: invariant `0 <= u <= o`, FSC-free; it ends at `u = o`, so `w + Lap o` is FSC-free |
| `B_nonpos`, `Bg_ge`, `lap_Bg_ge_two` | `w = Lap_0(B 1_G) >= 2` on the grid |
| **`Ustar_ge_B`** | **`B(x) <= Ustar(x, y)` on the grid, for every W, H** |
| `band_rows'`, `integrality_lemma'` | `band_rows` and the L6 integrality lemma with the LB-R hypothesis discharged |

Phase B has no remaining hypotheses: see `sandpile_identity` and `band_of_twos_iff` below.

### T4, the exact switch theorem (`SandpileL8/Switch.lean`): proved, unconditional (L9 NOTES secs. 1.2-1.4)

| theorem | content |
|---|---|
| `vH_mem`, `vH_le`, `vH_off`, `lap_vH` | the odometer `vH = Ustar - B` lies in the half-strip class `HalfAdm` (data `g` on row 0, 0 on the sides, `>= 0`, `Lap <= 1`) |
| `Ustar_symm`, `vH_symm` | reflection symmetry `y -> H+1-y` |
| `vinf_le`, `vinf_attained`, `vinf_mem`, `vinf_off` | `vinf` (per-site minimum over `HalfAdm`) is the least element of the class |
| `trunc_mem` | Lemma D: truncation at a zero row stays in the class |
| `rowsZero_of_ybOK`, `exists_rowsZero`, `cap_spec`, `cap_min` | the cap `c(W)` (`capC`): last nonzero row of `vinf` |
| `vinf_row_nonzero` | (D1) no zero row of `vinf` in `1..c` |
| `cap_lt_zero_row` | (D2) a zero row `y0` of the odometer has `c <= y0 - 1` |
| `vinf_le_vH` | Lemma E |
| **`sum_formula`** | `H >= 2c+2` => `Ustar = B + vinf(y) + vinf(H+1-y)` on the grid (caps frozen) |
| **`no_band_row`** | `H <= 2c+1` => no grid row has `Ustar = B` |
| **`switch_iff`** | `W, H >= 1`: some row has `Ustar = B` **iff** `H >= 2c(W) + 2` |
| **`band_row_iff`** | for `H >= 2c+2`, row `y` has `Ustar = B` iff `c+1 <= y <= H-c` |
| `cap_lt_sqrt2` | `c(W) < (W+1)/sqrt 2 + 1` |
| `Ustar_eq_formula`, `e_formula` | the formula holds at sink neighbours too; `e = 2 + Lap vinf(y) + Lap vinf(H+1-y)` |
| **`e_values`** | T4 (iii): for `H >= 2c+2`, `e = 2` on rows `c+2..H-c-1`; on row `c+1`, `e = 2 + vinf(x,c) in {2,3}`, with `e = 3` somewhere. So the full-width band of 2s exists iff `H >= 2c+3`, and `cap_rows = c+1` |
So "switch ratio = 2 lim c(W)/W" is a theorem about `Ustar`, and only the link `Ustar` = identity potential stays informal.

### `e = Lap Ustar` is the identity, tier 1 (`SandpileL8/Recurrent.lean`): proved, unconditional

| theorem | content |
|---|---|
| `e_nonneg`, `e_le_three` | `e` is stable: `0 <= e <= 3` on the grid |
| `e_fscFree` | `e` has no forbidden subconfiguration |
| `identity_unique` | any integer `V`, zero off the grid, with `Lap V <= 3` and `Lap V` FSC-free, equals `Ustar` |
| **`identity_char`** | `e` is the unique stable FSC-free configuration of the form `Lap V` (V integer, 0 off grid), i.e. in the class of 0 |

### Tier 2, Dhar's burning test (`SandpileL8/Burning.lean`): proved, unconditional

| theorem | content |
|---|---|
| `beta`, `LegalFrom`, `Burns` | burning test: some ordering of all grid sites, each toppling exactly once, is legal for `s + beta` (each site has value `>= 4` when it topples) |
| `burn_returns` | after the burn the configuration is `s` again (`s + beta + Lap 1_G = s`) |
| `legal_no_fsc`, `fsc_legal`, **`burns_iff_fscFree`** | Dhar's theorem (grid): `Burns s <=> FSCFree s` |
| `identity_burns` | `e = Lap Ustar` passes the burning test |
| `redLap`, **`e_equiv_zero`** | `e = redLap Ustar` on the grid: `e` is in the image of the reduced Laplacian over Z (equivalent to 0) |
| **`sandpile_identity`** | `e` is stable, passes the burning test, and is equivalent to 0. It is the unique such configuration: any stable `Lap V` (V integer, 0 off grid) passing the burning test equals `e` |
| `lap_Ustar_symm`, **`band_of_twos_iff`** | in the identity, a band row (`Ustar = B`) made of 2s exists iff `H >= 2c(W) + 3` |

So the grid side is now a formal statement about the identity of the sandpile group of the `W x H` grid, with c(W)
the cap of the least half-strip function.

Least action (`SandpileL8/LeastAction.lean`), which closes the definitional caveat:

| theorem | content |
|---|---|
| `LegalSeq`, `legal_le_odo` | a legal toppling sequence (sites may repeat) keeps the odometer below the least odometer `o` (`o >= 0`, `c + Lap o <= 3`) |
| **`least_action`** | a legal sequence from 0 that ends stable has odometer exactly `o`: every stabilisation has the same odometer |
| `legalFrom_to_seq` | a burning order is a legal sequence for `s + beta` from 0 to `1_G` |
| **`burns_iff_odometer_one`** | for stable `s`: `Burns s` iff the stabilisation odometer of `s + beta` is `1_G`, i.e. stabilising `s + beta` topples every site exactly once |

Not formalized: the existence of a terminating stabilisation for arbitrary `c` as a sequence. It is not needed: the
odometer `o` exists (`exists_least_odo`), and any legal sequence that ends stable reaches it.

Not formalized:
* Markov-chain recurrence (skipped on request).
* Le Borgne-Rossin `U >= B`: no longer a hypothesis for `Ustar` (`Ustar_ge_B`, `band_rows'`, `integrality_lemma'`).

## Phase C (`SandpileL8/Seam.lean`): local seam statements, all proved; seam laws are hypotheses

| theorem | content | hyp |
|---|---|---|
| `X_family_law`, `Y_family_law`, `cross_law`, `thY_mirror` | L7 Lemma 4: interval families solve the separated laws; shared t <=> cross law; Y = mirrored X | |
| `law_param` | L3c 8.1 step 1: law + `A1 in (0,1)` + `Var >= 0` => `t := r A1/(1-A1) >= 1`, `A1 = t/(t+r)`, `Var = r(t^2-1)/(2(t+r)^2)` | law as input |
| `a1L_eq`, `a1R_eq` | children's means are the family at `r_L = 1+r`, `r_R = r/(1+r)` | |
| `nodeP1_frac`, `nodeP2_frac`, `law_abstract`, `node_law_factor` | L3c step 2: the parent law equals `r f1 (E sigma - N)/((tL+1+r)^2 (tR(1+r)+r)^2)` exactly | |
| `node_equation` | L3c steps 2-3: if `tL, tR >= 1`, `sigma in [0,1]` and the parent law holds, then `sigma = N/E` (unique) and `t_parent = F(tL, tR)` (independent of r) | law as input |
| `F_symm`, `F_sub_left`, `F_lip_left`, `F_lip`, `F_lt` | `|F(a,b)-F(c,d)| <= 3/8|a-c| + 3/8|b-d|` on `[1,inf)^4`; `F < 5/2` | |
| `tree_unique` | any tree with `t_i >= 1` and `t_i = F(t_Li, t_Ri)` has `t_i = tau` everywhere | node equation |
| `psi_den_ge`, `psi_sub`, `psi_lip`, `psi_lam`, `lam_mem` | wall map: contraction 1/2 on `(-inf,1]`, `psi(lambda) = lambda`, `0.51 < lambda < 0.53` | |
| `wall_unique` | every `ell : N -> [0,1]` with `ell_n = psi(ell_{n+1})` is constantly lambda | level recursion |
| `a1W`, `a2W`, `GW`, `wall_key`, `GW_mul`, `GA_mul`, `a1W_pos` | unit-interval moments of the tau profile (r = 1); key identity holds for every tau | |
| `wall_recursion` | L3c sec. 9: symmetric wall laws `J = (I^2 - X^2)/2` at all integers + unit-interval moment additivity => `ell_n = psi(ell_{n+1})` | wall laws, tau profile on unit intervals |
| `levels_eq_lam` | the same hypotheses => every level ratio is lambda (root of `7l^3-10l^2+11l-4`) | same |
| `sigma_closed` | mediant rule at the fixed point: `N/E = tau^2 (r+tau+1)/((r+tau)(tau^2+tau+1))` | |
| `cross_wall_IY` | cross wall `I_X I_Y = X Y` and `I_X = tau X` => `tau I_Y = Y` | cross wall |
| `mu_of_cross` | Y-mode level ratio is `mu = 1/(tau^2+tau+1)` | `tau I_Y = Y` at consecutive integers; **separation (S5)**: mirrored profile on unit intervals |
| `IX_eq_tau` | `I_X = tau X` at every integer, including c = 0 | wall laws, tau profile on unit intervals |
| `switch_ratio_of_walls` | **composed:** X-mode wall hypotheses + cross wall at 0 + centre conditions => `S_eta(0) = beta`, `2 I_xi(0) = ratio`, cubic, enclosure | all listed in the docstring |
| `centre_closure` | `I_X = t X0`, `t I_Y = Y0`, `S_xi(0) = 1/2`, `I_eta(0) = 1/2`  =>  closed forms of beta, h | all four |
| `centre_wall` | c = 0 wall law + centre conditions => `h^2 + beta^2 = 1/2` | wall law, centre |
| `switch_ratio_of_seam` | corner closure at tau + centre conditions => `S_eta(0) = beta`, `2 I_xi(0) = ratio`, cubic, enclosure | corner + centre |

How it chains (symmetric corner, L3c 8.1). Assume (H1) the law on every interval, (H2) `A1 in (0,1)` with
`Var >= 0`, and the mediant moment recursion. `law_param` puts every node on the manifold with `t >= 1`. `node_equation`
gives `t = F(t_L, t_R)`. `tree_unique` gives `t = tau` everywhere. This is now a machine-checked proof for all
admissible solutions; `t < 1` is excluded by `law_param`, not assumed away. The composition into a single
"tree of intervals" theorem is not yet written as one Lean statement. The three pieces are proved separately.

## Certificate pilot (`SandpileL8/CertPilot.lean`): L11 Lemma WZ (wall hexagons), proved

Port of `lines/L11/wall_hex_proof.py` (L11 NOTES 1.5). Objects (all Lean definitions; faithfulness lemmas link them to
L10/L11):
* `hexW s` = `z_ab + H(r)/(3(1+r))`, with `r = s/(1-s)` and L10 Theorem 5's `H(r)` (`hexW_eq`, in the frame of
  `wall_triangle`);
* `contW s` = L11's container `Pi_Z(s)`, with `A`, `B` the line intersections at `x = 0, 1` (`contW_A_B`,
  `contW_vertices`);
* `childL`, `childR` = `A_L Pi_Z(s_L)`, `A_R Pi_Z(s_R)`, with `sW = (2-s)/3` (`sW_eq`), `s_L = 1/(2-s)`,
  `s_R = s/(1+s)` (`sL_sR_eq`), and shared contacts `z_am = A_L z_ab(child)`, `z_mb = A_R z_ab(child)` (`shared_contacts`).

| theorem | content |
|---|---|
| `bern`, `bern_nonneg`, `bern_pos` | Bernstein-type sums `Σ q_k s^k (1-s)^(n-k)`: coefficients `>= 0` give a value `>= 0` on `[0,1]` (`> 0` on `(0,1)` if one coefficient is `> 0`) |
| `wz_*` (219 lemmas, generated by `tools/gen_wz.py`) | one per check of `wall_hex_proof.py`: expression `= bern N / bern D` (`field_simp; ring`), signs by `norm_num` |
| **`lemma_WZ`** | Lemma WZ for all `s ∈ (0,1)` (all `r > 0`): `Pi_Z` convex; `Z`, both child containers inside `Pi_Z`; tangent-line separation at `z_am`, `z_mb`, with the exact incidences and strict margins; children on either side of `x = sW`; `0 < x < 1` and `y >= 1/3` on `Z` |

Not formalised: the topological consequences (1a), (1b), (2) of L11 NOTES 1.5 (paper argument from Lemma WZ).
Cost: about 3 min of the full build (≈0.8 s per certificate lemma), plus about 3 min in the axiom check.

## Y-side strict point statements S1-S4 (`YSide.lean`, `YLeaves.lean`, `YFaith.lean`): objects and statements; band-0 pilot leaves proved

Port target: `lines/L11/ystrict_proof.py` (L10 NOTES 12.5, L11 `yside_hex_proof.py` containers).

**Objects (`YSide.lean`, all definitions):** `Spt`; `zY` (the Y contact, `zY_eq`: literally `zYx`, `zYy` of
`ContactY.lean`); `hexY` = `Z = z_ab + c Λ_Y swap(H(r))`; `contY` = the octagon `[S(a), A, c_a, z_ab, c_b, B, S(b), Ap]`;
children `contL`, `contR`, `hexL`, `hexR` (CW mediant rule `sX`, `sY`); grandchild contacts `gLam`, `gLmb`, `gRam`,
`gRmb`; `bandQ` (band reparametrisation); `RealParam` (`Q = ρ0 tau^(2j)`, L10 Thm 4); `FanTri` (closed triangle as a
convex hull, so degenerate fans are not the whole plane), `InU`, `fanOf`; **`ValidFan3`** (referee 3b's three-arc fan
test, `analysis/referee3b/arc_fan_test.py`, replaces the old pair test); `StrictIn`; **`YStrict`** (S1-S4 plus fan validity
for chosen fans); **`YStrictTheorem`** (stated, NOT proved: for every real parameter `(r, q)` some fan choices
satisfy `YStrict`). **Updated to L11 NOTES 3.7/3.8 (251745f) and `docs/referee_3b_degenerate.md`:** `ValidFan3` now
requires every fan-triangle orientation and the exterior-wedge orientation STRICTLY `> 0` plus the three-arc test;
fans are over vertex lists (`polyOf` drops one coincident vertex, so the heptagons on `j = -3, -2, -1` are covered),
and a fan choice is `FanSpec` = (dropped vertex, centre). `FanTri` stays the convex hull.

| theorem | content |
|---|---|
| `zY_eq`, `zYx_shift`, `zYy_shift` | `zY` is `zYx`/`zYy` of `ContactY.lean`; the contact is translation-covariant |
| `contY_A`, `contY_B`, `contY_Ap` | `A` on the side line of `Z` through `z_am, c_a` at height `S_η(a)`; `B` on the line through `c_b, z_mb` at height `S_η(b)`; `Ap` the slope ±1 apex |
| `child_endpoints` | `S_a(L) = S(a)`, `S_b(L) = S(m) = S_a(R)`, `S_b(R) = S(b)` |
| `hexY_child_contacts` | at tau: the hexagon's `z_am`, `z_mb` are the children's `z_ab` (from `contact_triangle_Y_tau`) |
| `not_InU_of_line` | a line with `x` strictly on one side and all fan vertices on the other closed side puts `x` outside `U` |
| `ys0_*` (19 lemmas, `YLeaves.lean`) | band 0 (the 2D real region `j ≤ -3`): every strict test polynomial that `ystrict_proof.py` uses for S1 (`Z` vs `U_L`) and all four S3 relations is `> 0` on `0 < s < 1, 0 < w ≤ 1`. Each is the reduced `p(tau, s, w)`; proof: `p = bern 2 [bern N R0 s, bern N R1 s, bern N R2 s] w` by `ring`, coefficient signs from `tau_mem` (`qt_lb`). All 19 have the factor `s^2` (`s^4` for three `gRmb` tests): the S3 corner coefficients vanish exactly and positivity is on the open edge `s > 0` |
| **`ys0_S3_gLmb_P_0_geom`** (`YFaith.lean`) | one leaf **end to end**: `orient(S(b), S(a), gLmb) > 0` for the actual Lean objects at tau, `r = s/(1-s)`, `q = w g1(s)` (band-0 top curve `R4`). Chain: `zY_child`, `scY_child` (explicit fractions), `gLmb0_rq` (`orient = Nrq/Drq`), `Nrq_red`, `bc0_red`, `bc1_red` (reduce mod the cubic first), `Nrq_band0` (band substitution), `Mx_red` (`= p/2`, `linear_combination`), `bc1_pos` |

Not done: faithfulness for the other 18 leaves (each needs its own `*_rq`, band and reduction lemmas; mechanical, same
generator); fan validity (`ValidFan3`) leaves; S2, S4, the other bands and curves; the geometric lemma "valid fan ⇒ simple
star polygon" (paper). `YStrictTheorem` stays a statement.

Cost (local, 4 cores, 15 GB): 19 sign leaves ≈ 8.7 min CPU (3.5 min wall), i.e. ≈ 25 s CPU per 2-D `Q(tau)` leaf of
Bernstein degree (12-24, 2); the one faithfulness chain ≈ 3 min CPU and 8.6 GB peak RSS (kernel type checking 45 s,
`ring` 15 s, linting 16 s). Without the early reduction mod the cubic it was 4 min and 11 GB.

## Reflective checker (`SandpileL8/Checker/`): M1, core proved

A verified certificate checker that runs by kernel reduction (`decide +kernel` on `Int`/`Nat` data; GMP-backed `Nat`
arithmetic in the kernel; no `native_decide`, no new axioms). Soundness is proved once; each certificate is then a
`Bool` computation.

| file | content |
|---|---|
| `QT.lean` | `QT` = `a + b tau + c tau^2` (integers); enclosure `Ln/Dn < tau < Un/Dn` of width `10^-40` (`tau_lo`, `tau_hi`, from the sign of the cubic); `QT.pos_sound`, `QT.ok_sound` (sign decided from an integer lower bound) |
| `Bern.lean` | `bt n c`: integer transform from monomial to Bernstein-type coefficients (`Σ q_k s^k (1-s)^(n-k)`, no binomials); **`bt_correct`**; `bv_pos`, `bv_nonneg`, partition of unity |
| `Biv.lean` | bivariate `Σ_i s^i Σ_j P_ij w^j`; **`bern2_correct`** (tensor transform); **`checkPos_sound`**: L11 `Cert2.positive` criterion on a cell (all `>= 0` with exact zeros, one `> 0`, positive edge row and corner on every REQUIRED edge) gives `P > 0` off the non-required edges; `checkNN_sound` (`Cert2.nonneg`) |
| `Box.lean` | dyadic cells `[a/2^k,(a+1)/2^k] × [b/2^l,(b+1)/2^l]` by an integer Taylor shift (`cellPoly_correct`); certificate trees of `s`/`w` bisections; an edge is required unless it lies on a global open edge; **`checkBox_sound`**, `checkBoxNN_sound` |
| `Ring.lean` | `QS` = `a + bσ + cσ^2`, `σ = 2 tau` (an algebraic integer, `σ^3 = σ^2 + 6σ + 8`): exact reduction mod the cubic in integers (`val_mul`); dense bivariate polynomials `P2` over `Z[σ]` with `add`, `neg`, `mul`, `pow`; **`ev` is a ring homomorphism** (`ev_add`, `ev_mul`, ...); `isZeroP_sound`; `eval2_toQT` (bridge to the Bernstein checker) |
| `Reify.lean` | `RE`: syntax of rational expressions in `s`, `w`, `tau`, integers; `RE.norm` = (numerator, denominator) in `Z[σ][s,w]`; **`norm_sound`**: if every divisor numerator (`RE.divs`) is nonzero, `eval = N/D`; `P2.ne_zero_of_check` (a divisor of certified constant sign is nonzero) |
| `Examples.lean` | kernel-run sanity tests: a box needing one bisection, a `Z[tau]` sign, a polynomial identity through `RE.norm` |
| `RENotation.lean` | `+ - * / ^`, numerals on `RE` with `eval` simp lemmas (mirrors can be written with the definitions' text) |
| `Glue.lean` | `step_sound` / `stepOK_sound` (an expression equals a claimed fraction: identity, divisors and denominator certified of constant sign); `subst2` (substitute `w := Qn/Qd`, `ev_subst2`); `posBox`, `posOpen`, `sgnOpen`, `samesign`; `crossP` (the script's `crossdiff`); `band_cross_pos`; `band_pos` |

### M2: the 19 band-0 leaves with the checker (`YLeavesK.lean`): proved

Same polynomials as `YLeaves.lean`, as integer data; each is one `decide +kernel` (`k0_*_check`) plus `checkBox_sound`.
Kernel time per leaf 0.21-0.85 s (mean 0.49 s); whole file 17.5 s wall on one thread including about 3 s of imports;
peak RSS 5.9 GB against a 5.1 GB import baseline. The `ring`-based `YLeaves.lean`: about 25 s CPU per leaf.

### M3: faithfulness through the checker (`YReify.lean`, `YFaithK.lean`): one test proved end to end

* `YReify.lean`: reified mirrors (`zYR`, `scYR`, `hexYR`, `contYR`, `SmR`, `contLR`, `contRR`, `hexLR`, `hexRR`,
  `orientR`) with the same text as the definitions; `evalP_*` lemmas: the mirror evaluates to the Lean object.
  `orient_frac`: the orientation of three points `(X/W, Y/W)` is `crossP / (W_a^2 W_b W_x)`.
* `YFaithK.lean`: point lemmas `pt_Sa`, `pt_Sb`, `pt_gLmb` (the actual objects at `r = s/(1-s)`, `dX = 1-q`, `dY = q`
  equal `ystrict_proof.py`'s homogeneous forms `(X/W, Y/W)`, checked by `stepOK` against the mirrors, with fraction
  arguments for the child); **`gLmb0_geom`**: `orient(S(b), S(a), gLmb) > 0` on band 0 (`0 < s < 1`, `0 < w ≤ 1`,
  `q = qb0 s w`), via `1 · Qd^2 (-crossP)(s, q) = 8 · L` (`t_id`, a normalised polynomial identity in the checker), the
  leaf `L > 0` (`t_leaf`) and `-W_b W_x > 0` (`t_w`).
* Cost (kernel, one thread): shared point lemmas `S(b)` 0.8 s, `gLmb` 9.2 s; per test: identity 1.75 s, leaf sign
  0.27 s, rest < 0.2 s. File 20 s wall including imports; peak RSS 6.55 GB (1.4 GB over the import baseline). The
  `ring`-based chain (`YFaith.lean`): about 3 min and about 3.5 GB over the baseline.
* `qb0` is the band parametrisation as polynomials (`Qn/Qd = w g1(s)`, the same curve as `YFaith.lean`'s `w * g1 s`).


Design note: polynomials are dense in the two variables `(s, w)` that every Y-side test reduces to (tau is a
coefficient), rather than sparse multivariate; this keeps the kernel arithmetic simple and covers all of ystrict.
First measurement: the largest band-0 leaf (Bernstein degree (24, 2)) checks in about 1 s of kernel time, against 35 s
with `ring`-based certificates.

## M4: every test of `ystrict_proof.py` on the 9 real pieces (`YPoints.lean`, `YTest.lean`, `YT/`, `YGeom.lean`): proved

* `YPoints.lean`: 34 roles of the 26 named points (container vertices of P, L, R; hexagon vertices; grandchild
  contacts). `pt_eq`: the actual Lean object at `r = s/(1-s)`, `dX = 1-q`, `dY = q` equals the script's homogeneous form
  `(X/W, Y/W)` (`roleOK`, one kernel check per role); `wsg_pos`: each `W` has a certified constant sign.
* `YTest.lean`: `TestP` / `TestN` (`sg · cross(b - a, d - c) > 0` / `≥ 0` for the actual objects on a dyadic sub-box of
  a piece `q = Qn/Qd`, with the script's open edges); `testP_of`, `testN_of` (soundness: points, cross polynomial,
  substitution `subst2q` with the piece's certified powers, Bernstein tree); `piece_facts` (`0 < q < 1` on the piece).
* `YT/Piece*.lean` (9 pieces: band 0, last band, curves `j = -3..3`) and `YT/T*.lean`: **3513 theorems**, every test
  instance the script's certificates use (recorded by re-running the script, `tools/checker/m4_extract.py`):
  400 strict, 3113 nonnegative; S1-S4 (108 relation-pieces), fan tests (27 three-arc, 27 strict), Lemma Y (ii)/(iii)
  (1237). Each is `testP_of`/`testN_of` + one `decide +kernel`. The flint leaf polynomials are not used: the kernel
  computes each test polynomial from the verified point forms.
* `YWedge.lean` (step 3, no angles): `fan_cover` (W2-cover: for a strictly positive fan with strictly positive wrap,
  every point is in `U`, strictly beyond the outer edge of a closed sector, or in the closed exterior wedge; key step
  `not_all_pos`: cyclically positive directions are not in an open half-plane, since `dot(u,d)/cross(u,d)` strictly
  decreases along the cycle); `isClosed_InU`; `lf_nonpos_E`, `lf_nonpos_W` (semantics of the `cands_region` /
  `cands_region_lines` line certificates: vertex plus recession-direction inequalities bound the line functional on the
  whole closed region); `subset_InU_of_certs` (**Lemma Y (ii) semantic form**: a convex piece with a witness point `c`,
  separated from every closed `E_i` and from `W` by a line functional that is `≥ 0` on the piece and `> 0` at `c`, lies
  in `U`). Not needed: W1 (winding exactly 1), the three-arc test, `Real.Angle`. Each certificate instantiation must also
  supply `f(c) > 0` (e.g. `c` = centroid: follows from the vertex inequalities once the piece is nondegenerate and the
  certificate line has two distinct points; a line through two numerically coincident named points is vacuous).
* `YGeom.lean`: `fanTri_of_orient`, `strictIn_of_tri` (S3 "one triangle" certificates); with `not_InU_of_line` (S1, S2,
  S4 "line" certificates) these cover 81 of the 108 S1-S4 relation-pieces at the geometric level.
* CI: the default target excludes `YT/`; job `instances` builds `SandpileL8/YTShard{0,1,2}.lean` and checks
  `AxiomCheckYT{0,1,2}.lean` (27-36 min per shard). Kernel time per instance about 1-2.5 s; the floor is kernel integer
  arithmetic (about 35-100 µs per `Int` operation). The generated files set `Elab.async false` (asynchronous elaboration
  kept about 100 MB per kernel-reduction theorem alive).

Not done: the relation-level statements (assembling the tests into `YStrict` components; 16 S3 "two triangles"
certificates need one more lemma; 11 S1-S4 certificates of type `W` / `E_i` / near-centre and Lemma Y's region-type
containment rest on "valid fan ⇒ winding 1", a paper lemma); the covering `RealParam ⇒` one of the 9 pieces.
`YStrictTheorem` stays a statement.

### `yStrictTheorem` (`YAssemble.lean`): proved; scope

**`yStrictTheorem : YStrictTheorem` states:** for every `r > 0` and `0 < q < 1` with `RealParam r q` (L10 Thm 4:
`Qf tau r (q/(1-q)) = rho0 tau^(2j)` for some integer `j`), there are fan choices for the three containers (the octagons
`contY`, `contL`, `contR` of `YSide.lean` at `(tau, r, dX = 1-q, dY = q)`, with one coincident vertex dropped on the
curves `j = -3, -2, -1`) such that `YStrict` holds: the three fans are valid (`ValidFan3`: every fan-triangle and the
exterior orientation strictly positive, plus the three-arc test), and S1-S4 hold, stated as `¬ InU` / `StrictIn` for the
union `InU` of the fan triangles (convex hulls). It takes no hypotheses beyond `RealParam`; its content rests on the
definitions of the objects (`zY`, `hexY` = L10 Thm 5's hexagon, the containers, the child rule `sX`, `sY`, `Qf`,
`rho0`), whose faithfulness to L10 is covered by `zY_eq`, `contY_A/B/Ap`, `child_endpoints`, `hexY_child_contacts`,
`unit_rho`; it does not include the identification of `InU` with the polygon's interior ("valid fan ⇒ winding 1", the
note below) nor the paper step from S1-S4 to contact injectivity (II). Axioms: `[propext, Classical.choice, Quot.sound]`.

### Lemma Y (ii)/(iii) on the real set (`YWedge.lean`, `YLemmaY.lean`, `YLBridge.lean`, `YL/`, `YLAssemble.lean`): proved

**`lemmaYTheorem : LemmaYTheorem` states:** for every `r > 0`, `0 < q < 1` with `RealParam r q` there are fan choices
(the same as for `yStrictTheorem`) such that `YStrict` holds **and** `LemmaY` holds: `U_L ⊆ U_P`, `U_R ⊆ U_P`,
`conv(hexY) ⊆ U_P` (ii), and `U_L`, `U_R`, `conv(hexY)` have pairwise disjoint interiors (iii); `U_*` is `InU` of the
fan, `conv(hexY)` is Mathlib's `convexHull` of the six vertices of the fill hexagon `Z`. Hypotheses: none beyond
`RealParam`; same object definitions as `yStrictTheorem`. Axioms: `[propext, Classical.choice, Quot.sound]`.

**How (no winding number, no angles).**
* `fan_cover` (`YWedge.lean`): for a strictly positive fan with strictly positive wrap, every point is in `U`, or in a
  closed sector strictly beyond its outer edge (`E_i`), or in the closed exterior wedge `W`. Key step `not_all_pos`:
  cyclically positive directions are not contained in an open half-plane `{d | cross(u, d) > 0}`, since
  `dot(u, d)/cross(u, d)` strictly decreases along the cycle. This is the covering half of the winding lemma; the
  disjointness half (W1) and the three-arc test are not used.
* `subset_InU_of_certs`: a convex piece with a witness point `c`, separated from every closed `E_i` and from `W` by a
  line functional `≥ 0` on the piece and `> 0` at `c`, lies in `U` (points near `c` avoid all regions, so are in `U` by
  `fan_cover`; `U` is closed, `isClosed_InU`). `lf_nonpos_E/W`: the script's region certificates (vertex plus
  recession-direction inequalities, `cands_region` "d" tests) bound the functional on the whole closed region.
* Pieces are `Hull τ` (intersection of the closed half-planes of line functionals nonnegative on the vertex list `τ`;
  contains `convexHull` and every fan triangle on `τ`); the witness is the centroid of a strictly oriented vertex triple
  and `lf_pos_c3` (Cramer) gives `f(c) > 0` from the vertex inequalities once the line has two distinct points.
* (iii): two pieces on opposite closed sides of a line through two distinct points; the union of all pairwise
  intersections lies in finitely many lines, closed with empty interior (`interior_iUnion_empty`), hence
  `interior U_A ∩ interior U_B = ∅` (`interior_inter_empty_of_sep`, `fans_disjoint`, `piece_fan_disjoint`).
* Distinct line points: every certificate line is an edge of a strictly oriented triangle (child fan triangle, or a
  parent region's boundary, both from strict fan validity) or an edge of `Z`. For `Z`: 54 new strict test instances
  `orient(Z_i, Z_(i+1), Z_(i+2)) < 0` on all 9 pieces (`YT/TZ*.lean`, `tools/checker/m5_zstrict.py`); `Z` is strictly
  convex (clockwise) on every piece, so `Λ_Y ≠ 0` there.

**Certificates used.** All 1210 Lemma Y relations that `ystrict_proof.py` re-certifies on the real pieces: 798
containment (660 half-plane, 138 edge-line; no "line through two arbitrary named points" fallback) and 412
disjointness (all edge-of-piece lines); 3 relations are split into dyadic boxes (case split on `s`, `w` in the
generated proof). Every test is an existing kernel-checked instance (`YT/`). Generated by
`tools/checker/m5_ly_emit.py` (`YL/L*.lean`, `ly*_ii_*`, `ly*_iii_*`) and `m5_ly_assemble.py` (`YLAssemble.lean`).

### Contact injectivity (II) and interior-disjoint fills, Y side, one unit interval (`YAffine.lean`, `YTree.lean`): proved

**Scope in one line: `yUnit_II`, `yUnit_fills`, `yTree_II`, `yTree_fills` are about ONE unit interval's tree of
these Lean objects. They do NOT include: (1) the fill reduction (fills meet ∂Z only at contacts), (2) different unit
intervals / cross-interval pairs, (3) cross-family contacts (L11 sec. 4.5), (4) faithfulness of the objects to L10.**

**Statements (machine-checked end to end, axioms `[propext, Classical.choice, Quot.sound]`):**
* `yUnit_II n o : ∀ p p' : List Bool, p ≠ p' → zcY (unitRoot n o) p ≠ zcY (unitRoot n o) p'`: in the Y-side tree of
  the unit interval `[-n-1, -n]` (root `r = 1`, increments `X0 λ^n (1-λ)`, `(1-X0) μ^n (1-μ)` (L10), root origin `o`
  arbitrary; node `p` reached by Stern-Brocot steps, `false` = left child `(1+r, sX dX, sY dY, o)`, `true` = right
  child `(r/(1+r), (1-sX) dX, (1-sY) dY, S(m))`), the contacts `z_ab` (`hexY · 0`, = `zY`) of distinct nodes are
  distinct points. This is L11 NOTES 3.8's (II) within one unit interval.
* `yUnit_fills n o : ∀ p p', p ≠ p' → interior (ZY p) ∩ interior (ZY p') = ∅`, `ZY p = convexHull (range hexY)` of
  node `p`: the fill hexagons `Z` (L10 Thm 5) of distinct nodes have disjoint interiors.
* General forms `yTree_II`, `yTree_fills` for any root with `RealRoot rt j0` (`r > 0`, positive increments,
  `Q = rho0 tau^(2 j0)`); `unitRoot_real` discharges it for the unit interval with `j0 = -n` (`unit_rho`).

**Proof structure.** `node_real`: every node is real, `Q(node) = rho0 tau^(2 (j0 + #right - #left))` (`Q_left`,
`Q_right`). `nodeFactsJ`: with the script's fans as a function of `j` (`fanP j`, children `fanP (j ∓ 1)`; this
consistency of the script's choices along the tree is checked by the proof), `YStrict` and `LemmaY` hold at the
normalised node. `NF_aff`/`nodeFacts`: transport to every node in general position (`YAffine.lean`: every object is
the image of the normalised one under `x ↦ o + (dX+dY) x`; `InU`, `StrictIn`, interiors, closures, convex hulls are
invariant). The tree argument (`list_cases` on two paths): ancestor/descendant by S1 and nesting (`sub_desc`, Lemma Y
(ii)); diverging at `u`: depth 1 by S2, depth 2 by S4, deeper by S3 at the grandparent plus
`interior U_L ∩ U_R = ∅` (Lemma Y (iii) with `U = closure (interior U)` for strict fans,
`InU_subset_closure_interior`). Fills: Lemma Y (ii) nesting `Z ⊆ U` and (iii). No new kernel certificates.

**Still assumed / not covered here:** (1) different unit intervals, `n ≠ n'`: now covered by the next section
(`yAll_II`, `yAll_fills`); (2) cross-family contacts (L11 sec. 4.5); (3) the fill reduction "fills meet ∂Z
only at their contacts", which turns (II) plus interior-disjointness into fill-level (1a)/(1b) (a paper argument
about the sandpile fills, not about these objects); (4) faithfulness of the objects to L10 (as for `yStrictTheorem`).

### (II) and interior-disjoint fills across all unit intervals `n ≥ 0`, Y side (`YCross.lean`, `YCrossT.lean`, `YCrossGeo.lean`, `YCrossTree.lean`): proved

**Scope in one line: `yAll_II`, `yAll_fills` (and `yCross_II`, `yCross_fills` for `n ≠ m`) cover every pair of
nodes of the Y-side trees of all unit intervals `[-n-1, -n]`, `n ≥ 0`, placed consistently. They do NOT include:
(1) the fill reduction (fills meet ∂Z only at contacts), (2) cross-family contacts (L11 sec. 4.5), (3) faithfulness of
the objects to L10 (now `YFaithL10.lean`, below, modulo its external inputs E1-E3), (4) intervals with `n < 0` (yside_hex Part 4 treats `n ≥ 0` only; not formalised here).**

**Statements (machine-checked end to end, axioms `[propext, Classical.choice, Quot.sound]`):**
* Roots `rootN o n = unitRoot n (oN o n)`: `oN o 0 = o = S(-1)`, `oN o (n+1) = oN o n - Sp(dX_(n+1), dY_(n+1))`, so
  `S(b)` of `I_(n+1)` is `S(a)` of `I_n` (`oN_six`).
* `yAll_II o n m p p' : (n, p) ≠ (m, p') → zcY (rootN o n) p ≠ zcY (rootN o m) p'`.
* `yAll_fills o n m p p' : (n, p) ≠ (m, p') → interior (ZY (rootN o n) p) ∩ interior (ZY (rootN o m) p') = ∅`.
  Same interval: `yUnit_II`/`yUnit_fills`; different intervals: `yCross_II`/`yCross_fills`.

**Proof structure** (yside_hex Part 4, but per triangle, so no polygon/Jordan step). `C = {η > 0, ξ + η > 0}`,
`coneO o = o + C`, `coneK o` its closure. (a) `crossA`: every container vertex of `I_n` is in `coneK (S(-n-1))`, so
every fan triangle and `U(I_n)` is (`fan_coneK`), and `interior U(I_n) ⊆ coneO (S(-n-1))` (`interior_coneK`).
Contacts (`zc_cone`): the root contacts `z_ab, z_am, z_mb` (hexagon vertices 0, 2, 4) are in `coneO (S(-n-1))`; the
deeper ones are interior to `U(I_n)` (`zc_deep`). (b) `crossB`: each fan triangle of `U(I_(n+1))` has its three
vertices in `{η ≤ η(S(-n-1))}` or all in `{ξ + η ≤ (ξ+η)(S(-n-1))}` (`OutTri`, `fan6_out`, `fan55_out`, `fan5_out`
for the fans `fanP (-(n+1))`: `(none, 6)` at `j ≤ -3`, `(some 5, 5)` at `j = -2`, `(none, 5)` at `j = -1`), so
`U(I_(n+1))` misses `coneO (S(-n-1))`. This replaces the script's edge certificate "no edge meets C, hence (simple
polygon) no point does", which would need a boundary argument. (c) `coneO_step`: `S(-n-1) - S(-n-2) ∈ C` (`dY < dX`),
so the open cones increase with `n` and `U(I_m)` misses `coneO (S(-n-1))` for every `m > n` (`crossU`).
Line choice per triangle (all three vertices on the SAME closed outer side; vertices `C i` of `I_(n+1)`'s container,
`C 6 = S(-n-1)`): fan `(none, 6)` (`j ≤ -3`): `(6,7,0)`, `(6,0,1)`, `(6,1,2)` by `ξ + η`; `(6,2,3)`, `(6,3,4)`, `(6,4,5)`
by `η`. Fan `(some 5, 5)` (`j = -2`): its five triangles are the first five of `(none, 6)`, same lines. Fan
`(none, 5)` (`j = -1`): `(5,6,7)`, `(5,7,0)` by `ξ + η` (needs `C 5` on that side, which holds for `q ≥ 0.0823`; this
fan occurs only at `q = q_1`, and `qC` proves `q_1 ≥ 1/8`); `(5,0,1)`, `(5,1,2)`, `(5,2,3)`, `(5,3,4)` by `η`.
Boundary contact: `U(I_m)` is only shown to miss the OPEN cone and `U(I_n)` lies in the CLOSED cone, so the two
may touch along the cone boundary. The statements proved are exactly what this gives: disjoint interiors of fills,
and distinct contacts (every contact of `I_n` is in the open cone, strictly).
Vertex signs: 31 kernel-checked tests (`YCrossT.lean`, generated by `tools/checker/m6_cross.py`), each the sign of
`ℓ(a) - ℓ(c)` for `ℓ ∈ {η, ξ + η}` and two roles of `YPoints.lean` at `r = 1` (`s = 1/2` collapsed, `half`), with
`q = (c/d) w` (`lin`), one Bernstein leaf each (the forms are linear in `q` at `r = 1`). Soundness `LP_sound`,
`LN_sound` (`YCross.lean`). Ranges: (a) and contacts on `0 < q ≤ 15/32`, (b) on `0 < q ≤ 1/4`, the one extra vertex of
the `j = -1` fan on `1/8 ≤ q ≤ 1/4`; `qA` (`q_n ≤ 15/32`), `qB` (`q_n ≤ 1/4`, `n ≥ 1`), `qC` (`q_1 ≥ 1/8`) are proved
from `tau_mem` (`lam_b`, `mu_b`, `X0_b`, `μ^n ≤ λ^n`).

### Faithfulness of the Y-side tree objects to L10's construction (`YFaithL10.lean`): proved, with stated external inputs

**Scope in one line: F1-F4 identify `nodeY`, `zcY`, `ZY` (hexagon) of the trees of `yAll_II`/`yAll_fills`, with base
point `S(-1)`, with L10's construction (NOTES 1.1, 2.0, 2.1, 8.1; `l10core.py`) defined in Lean from Farey data. They
take as given, not proved: (E1) the closed-form interval moments are the integrals of the limit profile (L10 2.0's
Riemann-sum limit, the same gap as in `Construction.lean`); (E2) LPS's tangent rule (Thm 5.5; a definition here, as in
`Hexagon.lean`); (E3) LPS Thm 7.1 (an acute gap's fill lies in its hexagon `Z`), which is what makes `ZY` the fill's
hull. The fill reduction and the cross-family contacts are not touched.**

L10's construction in Lean: `FD` (`p_a/k_a`, `p_b/k_b`, `X, Y` at both ends, `I_X, I_Y` at `a`), root `fdRoot n`
(`[-n-1, -n]`, `X0 λ^c`, `Y0 μ^c`; base integrals free), `FD.step` (mediant, `X(m) = X(a) + sX dX`, `Y(m) = Y(a) + sY dY`,
`I(m) = I(a) + (m - a)·mean`), `fdNode n p`; pieces `yPiece k c S I R = (1, 1 + 1/k², c, -I_η, -I_ξ - S_η/k², ·)`
(l10core's `Yp`), quadratics `Quad` with `grad` (`Quad.hasDeriv`: it is the gradient).

| theorem | content | status |
|---|---|---|
| `fd_inv` | Farey invariant `p_b k_a - p_a k_b = 1`, `k > 0` at every node, so `b - a = 1/(k_a k_b)` (`cb_sub_ca`) | proved, new |
| **`node_faithful`** (F1) | `nodeY (rootN S(-1) n) p = (k_b/k_a, X(b) - X(a), Y(b) - Y(a), S(a))` of L10's interval at address `p`; `oN_seam`: `oN S(-1) n = S(-n-1)` | proved, new |
| **`integral_consistent`** (F2) | at every node `I(m)` and `I(b)` agree whether computed on `[a, b]` or through the children (closed-form mean additivity, `mean_add`, `mean_addY`, true for every `t`), so L10's cumulative integral is a function on the Farey points | proved, new |
| **`contact_faithful`** (F3) | `zcY (rootN S(-1) n) p` is the unique critical point of `Y_a - Y_b` for L10's pieces at the interval's endpoints (any base integrals, any constants `R`) | proved, new |
| **`hexagon_faithful`**, `hexagon_faithful_node` (F4) | the node's hexagon `hexY` (= `ZY`'s vertex list): each apex `c_a, c_m, c_b` lies on its piece's two LPS tangent lines (`tangentDirY`) at its two contacts | proved, new (transport of `apexY_a/m/b`) |
| `hexY_child_contacts` | child contacts are hexagon vertices 2, 4 | proved earlier (`YSide.lean`) |
| `contact_triangle_Y_tau`, `unit_rho`, `sX_tau` | contact triangle shape; `Q` on unit intervals; the mediant rule is `tree_of_intervals`' | proved earlier |

| **`l10_II`**, **`l10_fills`**, `ZL_eq` | the chain with no gap: for L10's own objects (critical points of `Y_a - Y_b`; hexagons `ZL` with LPS-tangent apexes), distinct Farey intervals `(n, p) ≠ (m, p')` of all unit intervals `n, m ≥ 0` have distinct contacts and interior-disjoint hexagons | proved, new |

Parameter range: F1-F4 hold at every node of every unit interval `n ≥ 0` (all addresses `p`), i.e. exactly the nodes
of `yAll_II`/`yAll_fills`; the latter are proved for every base point, in particular `S(-1)`. The certificates'
ranges are not a separate restriction: the per-node certificates cover the whole real set (`RealParam`, which every
node satisfies, `node_real`), and the cross-interval tests cover `q ≤ 15/32`, `q ≤ 1/4`, `q ∈ [1/8, 1/4]`, which contain
the actual `q_n = dY_n/(dX_n + dY_n)` of L10's roots (`qA`, `qB`, `qC`). So: L10 objects = Lean objects at these
nodes (F1-F4), and the Lean objects satisfy (II) and interior-disjointness there.

Not L10 objects: the containers `contY`, fans and `U = InU` are proof devices. Their only roles are `Z ⊆ U` (Lemma Y
(ii), part of `NF`, proved at every node for `ZY`, which IS the F4-faithful hexagon by `ZL_eq`) and the cone/nesting
arguments. So they need no faithfulness; the dependency is exactly that `Z ⊆ U` is proved for the hexagon of F4.

### Fill-level (1a)/(1b), Y side, all unit intervals `n ≥ 0`, from the fill reduction (`YFill.lean`): proved, hyp `FillRed`

**Scope in one line: `fill_level` proves "fills of distinct nodes meet only at points that are contacts of both"
for every pair of nodes of all unit intervals `n ≥ 0`, ASSUMING `FillRed` (each fill lies in its hexagon `Z` and meets
`∂Z` only at its three contacts; LPS Thm 7.1 plus L10 8 / L11 3.8, a statement about LPS's fills, not formalised).
Cross-family contacts and `n < 0` are not covered.**

* `FillRed o F : Prop` (**hyp**): `∀ n p, F n p ⊆ ZY (rootN o n) p ∧ F n p ∩ frontier (ZY …) ⊆ contacts (rootN o n) p`,
  `contacts rt p = {zcY rt p, zcY rt (p ++ [false]), zcY rt (p ++ [true])}` (`z_ab, z_am, z_mb`).
* **`fill_level (hF : FillRed o F) (h : (n, p) ≠ (m, p')) : F n p ∩ F m p' ⊆ contacts … p ∩ contacts … p'`**. With
  `yAll_II` the right side is at most the one shared contact (e.g. parent/child).
* Proof: a common point not on `∂Z` of one hexagon would be interior to it and, by `yAll_fills` and
  `contacts_closure`, give interior points of both hexagons. `contacts_closure`: the contact triangle of a real node is
  strictly oriented (`contact_orient`: `orient = scY² (4r² + 4r + 4)`, `scY ≠ 0` since `Q = ρ0 τ^(2j) ≠ 1`,
  `rho_pow_ne_one`, `lam_ratio`), so every contact is in the closure of the hexagon's interior.

### Cross-family contact certificates, L11 sec. 4.5 (`XSign.lean`, `XFam.lean`, `XFamCert.lean`, `XFamFan.lean`, `XFamAsm.lean`): certificates proved; 4.5 proved from named hypotheses

**Scope in one line: every check of `lines/L11/crosscontacts.py` (log f49074c) is kernel-checked for Lean
definitions of the objects it uses, for every unit interval `n ≥ 0`. NOT included: the wall trees (top, left) and the P
tree as Lean trees; "containers of different families meet only on the separating lines" (L11 4.3, `alpha_proof.py`,
`alphaP_proof.py`); "wall contacts lie strictly inside the open strips of their nodes" (`wall_hex_proof.py` (v)); the
faithfulness of the wall and P objects to L10. The assembly into "contacts of different families coincide only at the
shared `z_(n,n+1)`" is proved from these as named hypotheses (`CrossHyp`, `CrossHyp0`, below).**

* `XSign.lean`: `posRE e` (strict sign of a reified expression on the unit box): every divisor strictly signed, and
  `N · D > 0` for `(N, D) = RE.norm e`; bisection trees found by a search (`findCert`) and re-checked by the existing
  `checkTree`, so soundness (`posRE_sound`) rests on `checkTree_sound` only. `nnRE` (`XFamCert.lean`): non-strict,
  allowing an exactly zero numerator.
* `XFam.lean`: the objects, same text as `crosscontacts.py`, in its normalisation of `I_n` (divided by `lam^n`, parameter
  `e = (mu/lam)^n = tau^(-2n)`, `eN`, `mu_div_lam`): top-wall heptagon `wCont` (L11 sec. 1.5), P container `pCont`
  (Minkowski sum of the X and Y pentagons, 49 vertices), left wall (`swap` of the heptagon), positions `wvP`, `vvP`, the
  child split `sW`; the seam Y containers are L8's own `contY`, `contL`, `contR` at `r = 1`. Each object has a reified
  mirror and an evaluation lemma (`evalP_*`).

| theorem | content (L11 4.5 bullet) | range | status |
|---|---|---|---|
| `topWall_side` | (Y m, wall m), `(1,1)` line `l` through `z = zYe e`: both top-wall child containers strictly on the wall side, both Y child containers strictly on the seam side (30 vertex signs) | `0 < e ≤ tau^-2` (`n ≥ 1`) | proved |
| `topWall_m1_root`, `topWall_m1_L`, `topWall_m1_R` (`XFamFan`) | same pair at `n = 0` (`e = 1`): the Y root's `U` (L8's fan `fanP 0`) misses both wall child hulls; each Y child's `U` (`fanP (-1)`, `fanP 1`) misses the wall root hull; one strict separating line per fan triangle, through Y-root vertices (`chkRoot_ok`, `chkYL_ok`, `chkYR_ok`) | `e = 1` | proved |
| `LeftWallSide`, `leftWall_side1`, `leftWall_side2` | (P m, left wall m), line `l` through `zPe e`: both left-wall child containers strictly on the wall side, both P child containers (49 vertices each) strictly on the seam side; (P m, left wall m-1): `Dv_(m-1) < S_ξ(m)`; and `Dw_(m-1) > 0` | `e = 1` and `0 < e ≤ tau^-2` | proved |
| `wallStep` | (Y m, wall m-1): child wall heights `sW Dw`, `(1 - sW) Dw` are `< Dw_(m-1)` (`sW 1 = 1/2`) | both | proved |
| `crossFamily_certs n` (`XFamFan`) | all of the above at `e = eN n`, every `n : ℕ` | all `n` | proved |

The script's fan for `n = 0` is its own first valid centre. Here the fans are L8's (`fanP`), the ones `yAll_II` uses,
and the separators were re-found for them (`tools/checker/m7_xfam_sep.py`; listed in `sepYL`, `sepYR`). The `(Y m, wall m-1)` root
contact fact ("`z_(m-1,m)` is the root Y contact of `I_(m-1)`, strictly outside `U(I_m)`") is the script's citation of
`alpha_proof.py` and `yunit_contacts.py`; the second half is L8's `zc_cone` plus `crossU` (`YCrossGeo.lean`), the first
half is not formalised. Transport from the script's normalisation to L8's placement `rootN o n` is a positive homothety
(`lam^n`) plus a translation, under which all these signs are invariant; it is not stated as a Lean theorem.
**4.5 as a conditional theorem (`XFamAsm.lean`, shard 0).** `crossFamily_contacts` (`n ≥ 1`) and `crossFamily_contacts0`
(`n = 0`): for arbitrary contact sets `CY` (seam Y of `I_n`), `CW`, `CW'` (top wall nodes `[m, m+1]`, `[m-1, m]`), `CP`
(seam P), `CL`, `CL'` (left wall nodes), `CY ∩ CW ⊆ {z}`, `CY ∩ CW' = ∅`, `CL ∩ CP ⊆ {z_P}`, `CP ∩ CL' = ∅`. Containers are
convex hulls of their vertex lists (they contain the fan unions `U`). **hyp** fields of `CrossHyp e wr ...`:

| field | statement | L11 source |
|---|---|---|
| `yTree` | every Y contact is the root contact or lies in a child container's hull | **proved** for L8's Y tree, `yTree_holds` (`XFamY.lean`) |
| `wTree` | every top-wall contact is the root contact (`= zYe e`) or lies in a child container's hull | **proved**, `wTree_holds` (`XFamW.lean`) |
| `lTree` | every left-wall contact is the root contact (`= zPe e`) or in a child container hull | **proved**, `lTree_holds` (`XFamL.lean`) |
| `pTree` | every P contact is the node's root contact or lies in one of its two child containers | open: `alphaP_proof.py`, `pside_proof.py` |
| `yAbove` | Y contacts of `I_n` have `η ≥ Dw_(m-1)` | **proved**, `yAbove_holds` (`XFamA.lean`) |
| `wRoot_h`, `wBelow` | the root contact `wr` of `[m-1, m]` has height `Dw_(m-1)`; non-root ones are at most their child container's height | **proved**, `wBelow_holds` (`XFamW.lean`) |
| `wRootOff` | `wr` is not a Y contact of `I_n` | **proved**, `wRootOff_holds` (`XFamR.lean`) |
| `lLeft` | left-wall contacts of `[m-1, m]` have `ξ ≤ Dv_(m-1)` | **proved**, `lLeft_holds` (`XFamL.lean`) |
| `pRight` | P contacts have `ξ ≥ S_ξ(m)` | open: 4.3, `alphaP_proof.py` |
| `yTree0` (`CrossHyp0`, `n = 0`) | non-root Y contacts in the children's `U` (L8's fans) | **proved**, `yTree0_holds` (`XFamY.lean`) |
| `wInRoot` (`CrossHyp0`, `n = 0`) | top-wall contacts in the root wall hull | **proved**, `wInRoot_holds` (`XFamW.lean`) |

**`yTree` discharged (`XFamY.lean`, shard 0).** The seam-Y contacts of `I_n` are `range (zcY (rtN n))`, L8's Y tree with
the normalised root `rtN n = (1, dXe, dYe (eN n), Sa (eN n))`. `rtN_real`: it is real at level `-n` (same `dY/dX` as
`unitRoot n`). `zcY_unitRoot`: L8's placed tree `unitRoot n O'` has contacts `O' - lam^n Sa + lam^n ·` of these, node by
node (`stepY_aff`, `nodeY_aff`, `zcY_aff`). `yTree_holds n` and `yTree0_holds` follow from L8's Lemma Y nesting
(`zc_desc`) and `Uset_sub_hull` (a fan union lies in its container's vertex hull). `CrossHypRest` is `CrossHyp` without
`yTree`; **`crossFamily_contacts_Y`** (`n ≥ 1`) and **`crossFamily_contacts0_Y`** (`n = 0`, extra hypothesis only
`wInRoot`) state 4.5 for these actual Y contacts. No new hypothesis was needed.

**Top-wall tree in Lean; `wTree`, `wRoot_h`, `wBelow`, `wInRoot` discharged (`XFamW.lean`, shard 0).** The wall tree:
node `(s, w_a, Dw)`, children `(1/(2-s), w_a, Dw sW)`, `(s/(1+s), w_a + Dw sW, Dw (1-sW))`, `sW = (2-s)/3`; container
`Pi_Z(s)` (`CertPilot.contW`) placed by `(x, y) ↦ (w_a + Dw x, Dw y)`, contact its vertex 4. New geometric facts, both
proved: `in_tri` (barycentric coordinates) and `in_hept` (a point on the inner side of all seven edges of a heptagon whose
fan triangles from vertex 0 have positive area is in its hull; fan areas of `Pi_Z(s)` are `s/3`, `2(s^2+3)/9`,
`(s^2-s+1)/3`, `(s-1)^2/3`, `2(s-1)^2/9`). With Lemma WZ (ii) (`CertPilot.lemma_WZ`, already in L8) this gives hull
nesting (`childL_hull`, `childR_hull`) and `wc_desc` (every contact of a subtree lies in its root's hull).
`wNorm_eq`: XFam's wall heptagon is `Pi_Z(r/(1+r))`; `WP`, `WL`, `WR` are the root `(1/2, wvP e 1, Dw)` and its children.
`wroot_eq_zY`: the top-wall root contact equals the seam-Y root contact `zYe e` for `0 < e ≤ 1` (kernel-checked identity
in `e`, `wroot_chk`; mutant `wroot_mut`). **`crossFamily_contacts_YW`** (`n ≥ 1`) and **`crossFamily_contacts0_YW`**
(`n = 0`): 4.5 for L8's Y tree and the Lean top-wall trees (`CWe`, `CWe'`); remaining hypotheses `CrossHypPL` (`pTree`,
`lTree`, `pRight`, `lLeft`), `yAbove`, `wRootOff`.

**`yAbove`, `lTree`, `lLeft`, `wRootOff` discharged (`XFamA.lean`, `XFamL.lean`, `XFamR.lean`, shard 0).**
* `yAbove_holds`: all Y contacts are in `conv(YP e)` (`zc_in_YP`); every vertex of `YP e` has `η ≥ Dw_(m-1)` (8 kernel
  checks per case, `above1_ok`, `above2_ok`; mutant `yAbove_mut`).
* Left wall = top-wall tree swapped (`swap_hull`, root `rtL e`); `lroot_eq_zP`: its root contact is `zPe e` (identity
  in `e`, `lroot_chk`, mutant `lroot_mut`); `lTree_holds`, `lLeft_holds` (from `wc_desc`, `wK_height`, `Dv_pos`).
* `wRootOff_holds`: `wroot_next` (identity in `e`, `wnext_chk`, mutant `wnext_mut`) says the root contact of the wall
  node `[m-1, m]` is `λ ·` the Y root contact of `I_(n+1)` in its normalisation (`e ↦ e/τ²`, `eN_succ`). With the
  placement `o₀ = S(-1)` both normalisations are the absolute frame scaled by `λ^(-n)` (`oN_scale`, `zc_rootN`), so it
  is L8's `zcY (rootN o₀ (n+1)) []`, which differs from every contact of `I_n` by `yAll_II`.
* **`crossFamily_contacts_all n`**: 4.5 for every `n` with only `pTree`, `pRight` (about `CP`) as hypotheses.

Proved inputs used: `topWall_side`, `topWall_m1_L`, `topWall_m1_R`, `LeftWallSide` (`leftWall_side1/2`), `wallStep`.

Mutants (`XFamCert.lean`, 19 theorems `fl*`, `pt*`): for every container check, the same check with one inequality
flipped, or with a moved contact/vertex, or with a wrong separating line, is computed `false` by the kernel, so none of
the checks is vacuous.
`XFamFan.lean` imports `YTree`, so it is built and axiom-checked in the `instances` job (shard 0); the rest is in the
default target.

### Note: the winding lemma (superseded: only the covering half is needed, proved without angles in `YWedge.lean`)

**W1 (winding number exactly 1, i.e. the sectors have disjoint interiors) is NOT formalised and is not needed for
Lemma Y (ii)/(iii)**: containment uses only the covering half (`fan_cover`), disjointness only separating lines. The
nondegeneracy of each piece `τ` is an explicit hypothesis of `sepCert_of` (`0 < orient p q r` for a vertex triple of
`τ`), discharged per piece and per parameter point by strict kernel tests (child fan triangles: the fan-validity
instances; `Z`: `YT/TZ*.lean`). The text below is the original analysis, kept for the record.

**Statement needed.** For a fan `(v; V_0, ..., V_m)` with every `orient(v, V_i, V_(i+1)) > 0`, `orient(v, V_m, V_0) > 0`
and the three-arc test: (W1) the closed sectors `C_i = {x : orient(v, V_i, x) ≥ 0, orient(v, V_(i+1), x) ≤ 0}` and the
closed exterior wedge `W̄` cover the plane and have pairwise disjoint interiors (winding number 1). Consequences used by
the script: (W2) `U = ∪ T_i` has complement `int W ∪ ⋃ E_i` up to boundary, where `E_i = C_i` beyond the outer edge;
hence "x strictly in open `E_i` or open `W`" gives `x ∉ U` (the `out:W`, `out:E_i` certificates), and "x strictly
inside every outer edge and not in closed `W`" gives `x ∈ int U` (`in:near-centre`); (W3) the region-type containment
certificates of Lemma Y (ii) (`cands_region`, `cands_region_lines`: a piece avoids every open complement region `E_i`,
`W`, described by vertices plus recession directions), which need (W2) plus "every sector angle < 180°".

**Which results depend on it.** In S1-S4 only 11 of 108 relation-pieces (6 `out:W`, 3 `out:E_i`, 2 `in:near-centre`),
and **none need it after re-certification**: re-running the script's own engine (`tools/checker/m4_alt` experiment)
certifies all 11 without winding: the 2 near-centre ones by the one-/two-triangle candidates on the whole box (the
script had merely ranked near-centre first), and the 9 outside ones by **per-triangle avoidance**: for every fan triangle
`T_j`, `x` is strictly beyond one of its three edges (`orient(e_0, e_1, x) < 0`), and `T_j` lies on the closed inner side
of that edge (strict fan validity). This is a purely half-plane argument (`x ∉ ⋃ T_j` iff `x ∉ T_j` for all `j`), decidable
from cross products we already compute. So S1-S4 can be completed with no winding lemma (cost: about 9 × 7 extra test
instances plus a 20-line Lean lemma; half a day). The winding lemma is then needed only for **Lemma Y (ii) region-type
containment (798 relations)**, i.e. interior-disjointness FI-Y, which is outside the `YStrict` statement.

**Mathlib.** No winding numbers and no argument principle for polygons (no hit for "winding" in Mathlib v4.21.0). It has
oriented angles: `Complex.arg`, `Real.Angle` (angles mod 2π), `Orientation.oangle` with `oangle_add`
(`∡ x y + ∡ y z = ∡ x z`), and the sign of `oangle` equals the sign of the area form (our cross product). A proof of (W1):
`θ_i = ∡ d_i d_(i+1) ∈ (0, π)` (positive cross product), `Σ θ_i + θ_ext ≡ 0 (mod 2π)` by `oangle_add`; lift to reals
(each `θ ∈ (0, π)`, so the real sum is `2πk`); the three-arc test bounds each arc sum by `π` (partial sums inside an arc
stay in `[0, π]`), hence total `< 4π`, so `k = 1`; then each direction lies in exactly one sector (partial sums are a
strictly increasing parametrisation of `[0, 2π)`). (W2) follows by convexity of each `T_i` within its sector.

**Combinatorial alternative for Lemma Y (ii).** Replace region-type containment by "each child fan triangle lies in the
union of one or two adjacent fan triangles of `U_P`" (vertex tests only, plus `strictIn_of_two`-style lemma in closed
form). Unknown success rate; needs a new certificate search.

**Estimate.** (W1)+(W2) via Mathlib oriented angles: 2-3 days, mainly the real-lift of the angle sum and the sector
uniqueness. The combinatorial alternative for Lemma Y (ii): about 1 day of search + 1 day of Lean, if certificates exist.

## Phase C, the construction's corner integrals (`SandpileL8/Construction.lean`): proved; answers referee_2 issue 6

| theorem | content |
|---|---|
| `unitIntX`, `unitIntY` (definitions) | integral of X (Y) over `[-n-1, -n]`: `X(-n-1) + th_X(1) dX` with `th_X(1) = tau/(tau+1)` (`th_Y(1) = 1/(1+tau)`), `X(-n) = X0 λ^n`, `Y(-n) = Y0 μ^n` |
| `lam_mul_K`, `lam_ratio_eq`, `mu_ratio_eq` | `λK = tau^2`; `λ/(1-λ) = tau^2/(tau+1)`; `μ/(1-μ) = 1/(tau(tau+1))` (`μK = 1` is `mu_mul`) |
| `IX0`, `IY0` (definitions) | `I_X(0)`, `I_Y(0)` as infinite sums (`tsum`) over the unit intervals |
| `IX0_eq`, `IY0_eq` | **`I_X(0) = tau X0`** and **`tau I_Y(0) = Y0`** (geometric series; equivalent to `λK = tau^2`, `μK = 1`) |
| `centre_conditions` | `S_xi(0) = 1/2` and `I_eta(0) = 1/2` hold for the construction |
| **`switch_ratio_of_construction`** | **no hypotheses**: `S_eta(0) = beta`, `2 I_xi(0) = ratio`, cubic, enclosure |

What is taken as given (stated in the file): the unit-interval moments are the closed-form ones (`th_X(1)`, `th_Y(1)`).
That is L10 sec. 2.0. Mediant additivity is proved here (`tree_of_intervals`), but the Riemann-sum limit that identifies the
closed-form moments with integrals of the limit profile is not. So `unitIntX`/`unitIntY` are the construction's
definitions of the unit-interval integrals. The infinite sum over unit intervals is a genuine `tsum`, evaluated exactly.

## Phase C, composed (`SandpileL8/Tree.lean`): proved

| theorem | content | hyp |
|---|---|---|
| `child_L`, `child_R` | the children's law-manifold moments at `r_L = 1+r`, `r_R = r/(1+r)` are `a1L`, `m2L`, `a1R`, `m2R` | |
| `tree_of_intervals` | **any family of intervals** (index type, Calkin-Wilf children) with the interval law, `0 < A1 < 1`, `V >= 0`, `σ ∈ [0,1]` and mediant moment additivity has, on every interval, `A1 = tau/(tau+r)`, `V = r(tau^2-1)/(2(tau+r)^2)`, `σ = tau^2(r+tau+1)/((r+tau)(tau^2+tau+1))` | (H1) law, (H2) ranges, moment additivity |

This is L3c sec. 8.1 in one statement: existence of `t ≥ 1` (`law_param`), the node equation (`node_equation`), and
global uniqueness (`tree_unique`). It applies to the symmetric corner (Y = 0), equivalently the separated X law.

## Phase C, seam regularity (`SandpileL8/SeamCurve.lean`): L10 Theorem 1 (a)-(c), finite depth, proved

| theorem | content |
|---|---|
| `one_sub_sX`, `one_sub_sY`, `kap_sub_*` | positive-coefficient forms of `sX`, `1-sX`, `sY`, `1-sY` and their gaps to `κ = 1 - 1/K` |
| **`seam_bounds`** | (a): for `r > 0`, `t > 1`, each of `sX, 1-sX, sY, 1-sY` lies in `(0, κ)` |
| `kap_tau`, `lam_eq`, `sX_tau` | `κ(tau) = 1 - mu`; `lambda = tau^2/(tau^2+tau+1)`; `sX(r, tau)` = the mediant rule of `tree_of_intervals` |
| `sbStep`, `sbNode`, **`node_bounds`** | (b) at finite depth: on the Stern-Brocot tree, every depth-`d` increment of X and Y is `> 0` and `<= κ^d` times the root increment |
| `children_add` | children's increments sum to the parent's |
| **`dS_eta_lt`**, **`seam_tau`** | (c) at finite depth: `|dS_eta| < dS_xi` on every Stern-Brocot interval; the `tau` specialisation with `(1-mu)^d` |

Not formalized from L10 Theorem 1: the continuous extension and Hoelder modulus (b, second half), the graph/Lipschitz
statement (d), and sharpness (e).

## Phase C, contact triangles (`SandpileL8/Contact.lean`): L10 Theorem 2, P side, proved

| theorem | content |
|---|---|
| `zPx`, `zPy`, `zPx_lin`, `zPy_lin` | P_a/P_b contact point with tau-profile means (parameter `t`); affine in `(Xa, Ya)`, linear in `(dX, dY)` |
| `E_*_eq` (8 lemmas), `contact_defects` | for general `t`, each component defect of `z_am - z_ab - c Λ_P (-2, -(2r+1))` and `z_mb - z_ab - c Λ_P (2r, -(r+2))` is `dX·q1·p(t)/Den + dY·q2·p(t)/Den` |
| **`contact_triangle_tau`** | at `t = tau`, for every `r > 0` and all data: `z_am - z_ab = c Λ_P (-2, -(2r+1))`, `z_mb - z_ab = c Λ_P (2r, -(r+2))` |
| **`rigidity`** | for `t > 0`: the first identity at `r = 1`, `dX = 1`, `dY = 0` forces `p(t) = 0`, i.e. `t = tau`. The cubic is exactly what makes the contact triangles rigid |
| **`T_angles`** | every angle of `T(r)` has cosine in `[5/13, 3/5]` (angles in `[53.13°, 67.38°]`) for all `r > 0`: uniformly acute |

| `zYx`, `zYy`, `E_y*_eq`, `contact_defects_Y`, **`contact_triangle_Y_tau`** (`ContactY.lean`) | Y side: `z_am - z_ab = c Λ_Y (-(2r+1), -2)`, `z_mb - z_ab = c Λ_Y (-(r+2), 2r)` at tau (coordinate swap of `T(r)`) |

### L10 Theorem 4, the invariant Q and `Λ_Y ≠ 0` (`SandpileL8/Lambda.lean`): proved

| theorem | content |
|---|---|
| `Q_left`, `Q_right` | `Q = ρ(r+t)/(rt+1)`: `Q(left) = Q/t^2`, `Q(right) = t^2 Q` for every `t > 1` |
| `Q_node` | on the Stern-Brocot tree: `Q(node) · tau^(2 #left) = Q(root) · tau^(2 #right)` |
| `lam_ratio` | `Λ_Y = dX(rt+1)(1-Q)`, `Λ_P = dX(rt+1)(1+Q)` |
| `rho0_eq`, `rho0_mem` | `ρ0 = Y0(1-μ)/(X0(1-λ)) = 2 + tau - tau^2`; `tau^{-2} < ρ0 < 1` |
| `unit_rho` | on the unit interval `[-n-1, -n]`: `Q · tau^(2n) = ρ0` |
| **`lamY_ne_zero`** | from a unit interval, every node has `Q ≠ 1`, hence `Λ_Y ≠ 0` |

### L10 Theorem 5, the LPS hexagon (`SandpileL8/Hexagon.lean`): proved, with the LPS tangent rule as a DEFINITION

Definition (from LPS Thm 5.5, not derived here): the tangent of piece i at its contact with j has direction
`halfDir(C_j - C_i)`, with `C = (A - B, 2C)` and `halfDir(p,q) = (|(p,q)| + p, q)`.

| theorem | content |
|---|---|
| `halfDir_ford` | for Farey neighbours the tangent direction is `(2/k_j^2, ±2/(k_i k_j))`: rational |
| `apex_a`, `apex_m`, `apex_b` | in Theorem 2's frame (scale `s`): `c_a = s(-1,-r)`, `c_m = s(r-1,-2(r+1))`, `c_b = s(r,-1)` lie on both end tangents of their piece |
| `right_angles` | the two tangents at each contact are perpendicular |
| `hexagon_area` | shoelace: `area H(r) = 3(r^2+r+1) = (3/2) area T(r)` |

### L10 Theorem 5 (Y side, walls) and Theorem 6, the chord rule (`SandpileL8/Hexagon2.lean`): proved

| theorem | content |
|---|---|
| `wall_tangentDir` | wall centres `(1/k^2 - 2, 2c)` are the P centres shifted, so the tangent directions coincide (apexes: `apex_a/m/b` with `s = Dw/(3(1+r))`, frame of `wall_triangle`) |
| `halfDir_fordY`, `apexY_a`, `apexY_m`, `apexY_b` | Y side: directions `(2/k_i^2, ±2/(k_i k_j))`; the apexes are the coordinate-swapped P apexes, for any real scale `s` (`Λ_Y` of either sign) |
| **`chord_rule_P`**, **`chord_rule_Y`** | Theorem 6: the inner Soddy circle (centre `(±7/(4K), (2r+1)/K)`, radius `1/(4K)`, `K = r^2+r+1`) is tangent to the three Ford circles, and each edge of the contact triangle is parallel to the half-angle line of `c_G - c_i` |

Not formalized from Theorem 5: the disc bound on Z.

### L10 Theorem 3, the wall family (`SandpileL8/Wall.lean`): proved

| theorem | content |
|---|---|
| `wall_form` | a quadratic with Hessian `(1/k^2, 2, c)` vanishing to first order at `(w, 0)` along the wall is `W = η(η + cξ + g) + (ξ - w)^2/(2k^2)` |
| `wall_contact` | for Farey neighbours, if `g_a - g_b = (b-a) ξ*` with `ξ* = (k_b w_a + k_a w_b)/(k_a + k_b)`, then `(ξ*, w_b - w_a)` is a critical point of `W_a - W_b` with value 0 (no constant or linear term) |
| `wall_child` | the mediant touch is forced: `w_m = w_a + (2+r)/(3(1+r)) (w_b - w_a)` (tau-free) |
| `wall_triangle` | the wall contact triangle is `Dw/(3(1+r)) · T(r)`, the same universal triangle as on the seam |

| `wall_branch` | branch selection in (a): a zero-gap critical point with ordered touches and `η* >= 0` is the branch-'-' contact; branch '+' gives `η* = w_a - w_b < 0` |

Not formalized from Theorem 3: (d)-(e).

## Phase C, piece level (`SandpileL8/Pieces.lean`): L7 Lemmas 1-3, all proved, unconditional identities

| theorem | content |
|---|---|
| `ford_formula`, `ford_crit`, `qP_hessian` | L7 Lemma 1: `s = (k^2(h1-g1), k^2(g2-h2))` is the critical point of `P_c - Y_c`. `P - (ξ-s_ξ)^2/2k^2` and `Y - (η-s_η)^2/2k^2` differ by the constant gap, and both have Hessian `H(c)` |
| `q_diff` | `q_a - q_b = -D((ξ - m_ξ)(η - m_η) + C)` under the `(m, C)` reparametrisation |
| `farey_gap` | L7 Lemma 2: `z = (m_ξ, η_z)` is the critical point of `P_a - P_b` (the expansion has no linear term), and **gap = +law/(2 k_a^2 k_b^2)** |
| `cross_sum` | L7 Lemma 3: `law_ξ - law_η` = cross law, `2(law_ξ + law_η)` = sum law |

**Sign typo in L7 (reported):** `lines/L7/derivation.md` Lemma 4 and the assert message in `algebra.py` say
`gap = -1/(2 k_a^2 k_b^2) [law]`. The script's own computed ratio (printed in `algebra.log`) is `+1/(2 k_a^2 k_b^2)`, and
`farey_gap` proves `+`. This is harmless for `gap = 0 <=> law = 0`, which is all that is used.

Statement-only (not yet in Lean):
* Linking `tree_of_intervals` (moments of every Farey interval) to `wall_recursion`'s unit-interval inputs `a1W`, `a2W`.
  At `r = 1` the tree gives `A1 = tau/(tau+1)` and `V = (tau-1)/(2(tau+1))`, which are exactly the constants in `a1W`,
  `a2W`. The identification of the unit-interval profile with the X seam on `[-n-1, -n]` (geometric scaling of
  amplitudes) is modelling, not a Lean statement.
* L7 Lemma 5 (mediant additivity: split residual divisible by the tau cubic), and Lemma 8 (envelope).
* The asymmetric (coupled) problem. L3c shows separation is a genuine selection (S5); nothing here bears on that.

Which node map: `F` is L3c's map for the symmetric corner (Y = 0), equivalently the X law under separation.
It is not the unseparated coupled relation of L3.

Gaps found in L7/L3c: no substantive gap; one sign typo (above). All algebra used by L3c 8.1 steps 1-7 and sec. 9's uniqueness step checks out. My
contraction constant (3/4 for F, 1/2 for psi) is cruder than L3c's (0.1998, 0.1098), but it needs no interval arithmetic.
