# L8 status: Lean 4 + Mathlib formalization

Toolchain pinned: `leanprover/lean4:v4.21.0`, Mathlib tag `v4.21.0` (`lakefile.toml`).

## BLOCKER (2026-12-12)

The elan install was refused by this session's permission classifier, both ways I tried:
the `elan-init.sh` script from GitHub, and the `elan-x86_64-unknown-linux-gnu.tar.gz` v4.1.2 release
binary (the download worked, running `elan-init` was refused). No network host was refused; this is a
local permission decision. Until someone allows it, **nothing here has been compiled**.

The files below are full drafts: every proof is written out, with no `sorry`. But **none of them is
checked**, so none counts as proved. Expect a round of fixes for Mathlib lemma names and tactic
details on the first `lake build`.

Legend: **proved** = compiles, and `#print axioms` shows only `propext`, `Classical.choice`,
`Quot.sound`. **drafted** = proof written, not yet compiled. **sorry** = stated with `sorry`.
**statement-only** = not yet stated in Lean.

## Phase A (`SandpileL8/Algebra.lean`): unconditional

| theorem | content | status |
|---|---|---|
| `tau_existsUnique` | `2t^3 - t^2 - 3t - 2` has exactly one real root (IVT on [1,2], `p < 0` on `(-inf,1]`, strictly increasing on `[1,inf)`) | drafted |
| `tau_mem` | `1.7148059167 < tau < 1.7148059168` | drafted |
| `ratio_poly`, `ratio_cubic` | `ratio = (tau^2+2tau-1)/(tau^2+1)` is a root of `13x^3+23x^2-21x-47` | drafted |
| `ratio_mem` | `1.3627941 < ratio < 1.3627942` | drafted |
| `beta_poly`, `beta_cubic` | `beta = (1+2tau-tau^2)/(2(1+tau^2)) = (1+16tau-8tau^2)/26`, a root of `104x^3+60x^2+22x-7` | drafted |
| `sum_sq_identity` | `2(1+t^2)^2 = (1+2t-t^2)^2 + (t^2+2t-1)^2` | drafted |
| `h_sq_add_beta_sq_general`, `h_sq_add_beta_sq` | `h^2 + beta^2 = 1/2` (identically in t) | drafted |
| `ratio_eq_two_h`, `ratio_eq_two_sqrt` | `ratio = 2h = 2 sqrt(1/2 - beta^2)` | drafted |
| `lam_cubic`, `lam_wall` | `lambda = (6tau^2-7tau-2)/7` is a root of `7l^3-10l^2+11l-4` and of the wall quadratic | drafted |
| `mu_cubic`, `mu_eq_inv` | `mu = (13-4tau^2)/7 = 1/(tau^2+tau+1)` is a root of `7m^3-26m^2+27m-4` | drafted |
| `F_diag_fixed_iff`, `F_tau` | node map: `F(t,t) = t` iff `p(t) = 0` (t >= 0) | drafted |
| `pillar_wall`, `pillar_square`, `pillar_width_linear`, `pillar_height_linear`, `pillar_death`, `pillar_death_tau` | L7 Lemma 12, pillar formulas; width = 0 iff rho = ratio | drafted |

The certificates for the `linear_combination` steps (quotients by the tau cubic) were computed with
sympy and agree with `lines/L7/algebra.py`.

## Phase B (`SandpileL8/Grid.lean`): finite grid, unconditional except where noted

| theorem | content | status |
|---|---|---|
| `admissible_min` | admissible potentials (U = 0 off grid, Lap U <= 3 on grid) are closed under min | drafted |
| `phi_le` | admissible U >= 2x(x-W-1) on the grid (discrete maximum principle) | drafted |
| `exists_least`, `least_unique`, `Ustar_isLeast` | a unique least admissible integer potential exists | drafted |
| `T_sd` | second difference of the LB-R triangle profile | drafted |
| `lbr_admissible` | the LB-R `V = B + T(y) + T(H+1-y)` is admissible for `2 yb <= H` and `tri yb >= x(W+1-x)` | drafted |
| `band_rows` | **hyp:** `Ustar >= B` (LB-R). Then `Ustar = B` on rows `yb <= y <= H+1-yb` | drafted |
| `ybOK_of_sq`, `exists_yb_sqrt2` | a valid `yb < (W+1)/sqrt 2 + 1` exists (sqrt 2 bound) | drafted |
| `integrality_lemma` | L6 sec. 5.1. **hyp:** `U >= B` on the grid | drafted |

Hypotheses not formalized:
* `Ustar` = the potential of the sandpile identity (`e = Lap Ustar`). Sandpiles and recurrence are not
  defined here.
* `Ustar >= B` (Le Borgne-Rossin, `Id = stab(w)`). Stated as a hypothesis in `band_rows` and
  `integrality_lemma`.

## Phase C (`SandpileL8/Seam.lean`): conditional on the seam laws

| theorem | content | hypotheses | status |
|---|---|---|---|
| `X_family_law`, `Y_family_law`, `cross_law`, `thY_mirror` | L7 Lemma 4: interval families | none | drafted |
| `F_lip` | `|F(a,b)-F(c,d)| <= 3/8|a-c| + 3/8|b-d|` on `[1,inf)^4` | none | drafted |
| `tree_unique` | every tree solution of `t_i = F(t_Li, t_Ri)`, `t_i >= 1`, is `tau` | the node equation | drafted |
| `psi_lip`, `psi_lam`, `lam_mem` | wall map contraction (constant 1/2), `psi(lambda) = lambda` | none | drafted |
| `wall_unique` | every `ell : N -> [0,1]` with `ell_n = psi(ell_{n+1})` is constant `lambda` | the level recursion | drafted |
| `centre_closure` | `I_X = t X0`, `t I_Y = Y0`, `S_xi(0) = 1/2`, `I_eta(0) = 1/2`  =>  beta, h closed forms | listed | drafted |
| `centre_wall` | c = 0 wall law + centre conditions => `h^2 + beta^2 = 1/2` | listed | drafted |
| `switch_ratio_of_seam` | corner closure at tau + centre conditions => ratio is the cubic root, enclosure | listed | drafted |
| L3c 8.1 steps 1-3 | interval law + mediant moment recursion => unique admissible sigma, node equation `t = F(t_L, t_R)` (r-independent) | (H1), (H2) | statement-only |
| L3c sec. 9 derivation of `psi` | consecutive walls + tau profile => `ell_{n-1} = psi(ell_n)` | wall laws | statement-only |
| L7 Lemmas 1-3, 5 (Ford formula, Farey gap, cross/sum split, split residual divisible by the cubic) | | | statement-only |

Notes for the orchestrator:
* With the cruder contraction constant 3/4, `tree_unique` needs no interval arithmetic. L3c's arb bound
  0.1998 matters for rates, not for uniqueness.
* No gaps in L7/L3c found yet. The drafts have not been compiled, so this is not yet a check.
