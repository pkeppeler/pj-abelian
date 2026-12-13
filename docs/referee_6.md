# Referee 6: L19 (Kaiser's open question): THEOREM.md (K1, K2) and rho1_continuum.md (R1)

Scope: `lines/L19/THEOREM.md`, `lines/L19/rho1_continuum.md`, `kaiser_check.py`, `rho1_checks.py`, `gen_ids.sh` and
their logs, on branch `claude/line-L19-kaiser` at 05afd19, plus the follow-up a5eb9fb (sec. 6 below). C1(a)(a2) (the LPS maximality gap) is treated as an explicit
hypothesis and is out of scope. Classes as in `docs/referee_3a.md`: A = invalidates a claim, B = gap that is fixable
or needs work, C = presentation.

Kaiser = R. Kaiser, arXiv 2612.11003v1. I fetched the PDF and the TeX source into a fresh scratch directory outside
the repo and read the TeX. Nothing from it is committed beyond short quotes.

Scripts (all mine, no repo imports): `analysis/referee6/ident.c` (identity generator), `analyse.py` (Kaiser's
statements, r_m, L_m), `density.py` (K2 mechanism), logs `*.log` next to them.

## Verdict

**No class A finding.** Within the stated hypotheses (C2 for T1; for K2 also R1, i.e. PROOF.md's trust base including
C1(a) in full):

* **K1 is correct.** I checked every Kaiser lemma it uses against the paper (hypotheses, index ranges, coordinates),
  every step of secs. 3-4, and the upper-bound unique-continuation step. The step from uniform convergence (Step B) to
  the liminf/limsup statements is sound as written.
* **K2 is correct given R1.** sigma >= kappa and sigma <= kappa both follow as written. The exact margins check out,
  and `rho1_checks.py` reruns identically from a clean `git archive`.
* **R1's new written steps hold up.** That covers Lemma G1 Step 0 and the start cut, the homothety transfer (checked
  concretely for alpha_P at m = -1, including a rerun of both certificates), and Theorem I1. I could not break them.
  R1 still rests on L10/L11's refereed band machinery "verbatim". I spot-checked that dependence but did not re-referee
  it.
* **The numerics are confirmed by independent code** at every even 2m in 2..160 and 200, 240, 280, 300, 400, 500, 600,
  700, 800. r_m and L_m agree with `kaiser_check.log` wherever both exist, and L_m = 2r_m - 2 for every 2m >= 8. I found
  no failure of any Kaiser statement. One more check, not in L19: on R1's P_0 rectangle the identity is all 3s, apart from
  a single one-cell column of 2s at 2m = 700 and at 2m = 800. That fits Delta u_1 = 3 there.

Findings: no A; two minor B (B1, B2: missing short arguments, both closable in a few lines); C1-C8 presentation and
bookkeeping.

| # | class | where | one line |
|---|---|---|---|
| B1 | B (minor) | THEOREM.md 1, 3 (Lemma 3.1) | T1 is a statement about Ustar (the least integer U with Lap U <= 3, zero off the grid). L19 uses it for Kaiser's u_m (the identity potential, Lap u_m = e_m). Ustar = u_m is true but is not stated or proved anywhere I could find. Proof below (5 lines). |
| B2 | B (minor) | THEOREM.md 2.3, 4 ("sigma > 0") | Using Kaiser's argument for sigma > 0 needs -2 <= Delta H <= 1 in D' for the T1 limit H. L19 says Kaiser's Prop. 5.1 "is replaced by T1", but T1 does not give these bounds. The second half of Prop. 5.1 (summation by parts, elementary, the same computation as Lemma 3.2 (d)) must still be cited or repeated. Also, liminf r_m/m > 0 is Kaiser's eq. (3.4) / sec. 6 proof, not the statement of his Thm 1.1 (which is e_m = 2 on Q_{floor(cm)}). |
| C1 | C | THEOREM.md 2.2 | "82 of 82" should read 85 of 85 (every 2m >= 8 in the 88-file log). Overall 86 of 88: 2m = 4 also satisfies L = 2r - 2. |
| C2 | C | THEOREM.md 2.1; `kaiser_check.py` | The script checks only e = Lap U with U integer (class of 0, via `exact_U`). Stability and recurrence (needed for "e is the identity") are asserted from `solver/verify` runs that are not in any log. Harmless for 2m <= 800 (my independent run checks all three), but the 1200-4800 rows rest on unlogged checks. |
| C3 | C | THEOREM.md 7 | "reproduced independently here from fresh identities": the identities come from the repo's own `solver/brute` and `sandpile.identity from-coarse`, so they are fresh but not independent. My `ident.c` is independent up to 800. |
| C4 | C | THEOREM.md 7 | "decays like 1/m, as Lemma 3.1 requires": Lemma 3.1 requires only o(1). The 1/m decay is an observation, not a consequence. |
| C5 | C | rho1_continuum 4.3 | Same as B2's second half: "Kaiser's Theorem 1.1 gives ... r_m >= cm" is his proof (eq. (3.4)), not his theorem. |
| C6 | C | THEOREM.md 4 | s_1 := sup{t in [0, 1) : H(t,0) = 0} and "{t : H(t,0) = 0} = [0, s_1]" fails literally if s_1 = 1 (it is [0, 1)). Irrelevant here, since s_1 = kappa < 1 under R1, and K1 alone does not exclude it but does not need the closed form. |
| C7 | C | rho1_continuum 1.4, 5 | The homothety argument is stated generically ("checked per row"), but the ledger only records "contains eps = 0". For alpha_P I confirmed the mechanism in the script (sec. 3.2 below). Recording, per certificate, that its eps = 0 data are linear in X0 (Y terms vanish) and that every test is a sign of a degree-1 quantity would make the row auditable. |
| C8 | C | a5eb9fb, rho1_continuum 4.3; THEOREM.md 0.1 | The shift lemma is correct (sec. 6). But "I is on dGamma_3, modulo C2 only" understates the inputs: row 1a also uses Step A (Lean) and the half-strip identification T4 (L9 NOTES 2.7, written). The new "82 of 82" text lists 77 + 8 = 85 sizes (C1 persists). |

---------------------------------------------------------------------------------------------------------------------

## 1. Kaiser's lemmas against the paper (Task 1)

Conventions. Kaiser: Q_m = {-m..m-1}^2, wired boundary, Delta f(x) = sum_{y~x}(f(y) - f(x)), u_m integer with
Delta u_m = e_m on Q_m and u_m = 0 off Q_m, q(i, j) = i(i+1)/2 + j(j+1)/2, h_m = u_m - q, centre (-1/2, -1/2),
symmetries (i,j) -> (-i-1, j), (i, -j-1), (j, i). A_i = h(i,0), B_i = h(i,i), C_i = h(i+1,i), G_i = A_i - B_i,
r_m = min({i : G_i > 0} u {m}). These all match THEOREM.md sec. 1 and `kaiser_check.py`. Mapping to our grid,
X = i + m + 1 in {1..2m}: correct, and u_m = our U (with B1).

| L19 | Kaiser | checked |
|---|---|---|
| D1 | Lemma 2.1 (comparison) | Hypotheses: f, g integer on D u dD, Delta f in R_D (f's values on dD enter Delta f), Delta g <= 3 on D. Proof correct: integrality gives f - g <= M - 1 off F, hence Delta f <= deg_F - 1 on F. L19's summary is faithful. Recurrence of a restriction (used in 3.2 and 3.5): a forbidden subconfiguration of e restricted to S is one of e, since deg_F does not depend on the ambient set. Correct. |
| D2 | Lemma 3.1, 3.2 | Delta h(0,0) = 2(h(1,0) - h(0,0)) (reflection plus transposition), even, in [-2, 1], so in {-2, 0}. e(0,0) = 0 makes {-1,0}^2 forbidden (deg 2 > 0). Lemma 3.2: S = (j,j) + Q_L, L = m - j; v = q(. - (j,j)) - L(L+1)/2 >= 0 on dS (a coordinate equals -L-1 or L); v(m-1, j) = -L. Correct. |
| D3 | Prop. 3.3 | k = h(i+1, j-1) - h(i, j) on T = {0 <= j <= i <= m-1}. Boundary: k(i, i+1) = 0, k(m-1, j) >= 0 (Lemma 3.2), k(0,0) = 0. Minimiser set F = F+ u mirror. Interior vertices: i <= m-2, so (i+1, j-1) is in Q_m and Delta h <= 1 there. Axis vertices: Delta h(i,0) = a_i - a_{i-1} + b_i (h(i,-1) = h(i,0)), hence e(i,0) = 2 - (a_{i-1} - M) - (k(i,1) - M) <= I_L + I_U <= deg_F - 1. I re-derived each identity. Correct. |
| D4 | Prop. 3.4 | Delta h(i,i) = 2(C_i + C_{i-1} - 2B_i) for i >= 1; off-diagonal bound uses D3 at (i+1, i+1) and (i, i), valid for i <= m-2. Concavity at C_{m-1} is never needed (last term). B_0 = C_0 from D2. Correct. |
| D5 | Prop. 3.5 | dD = {(i,0)} u {(i,i+1), 0 <= i <= m-1} u {(m,j)}. The three boundary values: 0, B_i - C_i >= 0, j. g(i,j) = u(i,j-1) + j, Delta g(i,j) = e(i,j-1) <= 3 since (i,j-1) is in Q_m. Correct. Gives (3.3) B_i <= h(i,j) <= A_i. |
| D6 | Cor. 3.6 | L19's quote matches the paper. If r_m >= 2 then e = 2 on Q_{r_m - 1}, i.e. **L_m >= 2r_m - 2**. Correct. |
| D7 | Lemmas 4.1, 4.2, Prop. 4.3 | F_i excludes the column endpoints (B_i < A_i for i >= r). 4.1 for r <= i <= m-2, 4.2 for r <= i <= m-3 (the right neighbour column i+2 <= m-1 is needed for (3.3)). Induction a_{r-1+l} >= floor(l/2): l = 1 uses 4.1 at i = r; l >= 2 uses 4.2 at i = r - 2 + l <= m - 3. Sum_{l=0}^{N} floor(l/2) = floor(N^2/4), checked for N = 0..4 and by parity. L19's quote matches. Correct. |
| Lemma 5.2, Prop. 5.3 | sec. 5.2 | Barrier (R^2 - \|x\|^2)/2 both ways; the quarter-turn kills degree 1, 2 (trace zero), 3 (half-turn) terms of the harmonic part; iteration M(rho R)/(rho R)^2 <= 1/rho^2 + M(R)/(2R^2). Log-averaging: V_T has the same Laplacian bounds and growth, and \|V_T(lambda x) - lambda^2 V_T(x)\| <= 2C lambda^2 \|x\|^2 \|log lambda\|/T. Angular part: g'' bounded so g in C^{1,1}; g'(0) = g'(pi/4) = 0 by reflection; int (g'' + 4g) sin 2theta = [g' sin 2theta - 2g cos 2theta]_0^{pi/4} = 2g(0) (re-derived). Equality forces g'' + 4g = 1 a.e., so g = 1/4. Correct. |
| Thm 1.1 | sec. 6 | The proof shows liminf r_m/m > 0 (eq. (3.4)) and then e_m = 2 on Q_{floor(cm)}. L19 needs the former (B2/C5). |
| sec. 7 | open question | L19's quote of the open question (determine lim L_m/(2m), "identify its value explicitly") is accurate. L_m is defined there exactly as in THEOREM.md. Kaiser's other open item, odd sides, is not addressed by L19, which says so. |

Coordinate conventions: even sides only; the centre is the corner shared by four cells; the concentric squares are the
Q_s (side 2s); the rescaling x = (z + (1/2,1/2))/m. All as stated in THEOREM.md 1. The 1/m offset between Kaiser's
(x+1)/2 and our zeta = X/(2m+1) is O(1/m) uniformly (checked: (z+m+1)/(2m+1) - (z+m+1/2)/(2m) = O(1/m)).

## 2. K1 line by line (Task 2)

**B1: Ustar = u_m.** T1 (PROOF.md 2) is stated for u_n(zeta) = n^-2 Ustar(round(n zeta)), where Ustar is the least
integer function with Lap <= 3 on the grid and 0 off it (L9 NOTES l. 4). L19 sec. 1 asserts that u_m is "our exact
integer potential U". Proof of Ustar = u_m:
(i) u_m is admissible, so Ustar <= u_m.
(ii) Leastness at x: Ustar - delta_x is not admissible, and only its Laplacian at x increases (by 4), so
Lap Ustar(x) >= 0. Hence c := Lap Ustar is stable and is in the class of 0.
(iii) If c had a forbidden F, then Ustar - 1_F would be admissible: at x in F its Laplacian is c(x) + 4 - deg_F(x) <= 3,
and off F the Laplacian decreases. That contradicts leastness. So c is recurrent, hence c = e (unique recurrent
element of the class of 0), and Ustar = u_m by uniqueness of the Dirichlet problem.
Add this (or a citation) to THEOREM.md 1.

**Lemma 3.1.** u_m(z)/m^2 = (n/m)^2 u_n(X/n) exactly, with round(n X/n) = X. Uniform convergence on cl Omega, uniform
continuity of u_1, and the O(1/m) offset give uniform convergence at all lattice points. The q part is exact:
i(i+1)/2 = ((i+1/2)^2 - 1/4)/2, so q/m^2 = \|x\|^2/2 - 1/(4m^2). Chain rule: D^2 H = 4 (1/2)^2 D^2 u_1 - I = D^2 u_1 - I
and Delta H = Delta u_1 - 2. Half-side s in x is side s in zeta. Correct.

**Lemma 3.2.** (a), (c) are immediate. (b): j = floor(tm) is in [r_m, m-1] eventually (t > rho0 and rho0 < 1). The
lattice point ((j+1/2)/m, 1/(2m)) -> (t, 0) and uniform convergence give the limit. (d): Delta_m H_m(x) = Delta h_m(z)
exactly. Summation by parts is exact for compactly supported phi. If supp phi is in (-s', s')^2 with s' < s, its
lattice points have z in Q_{ceil(s'm)}, which is inside Q_{s_m} for m large. Riemann sums plus uniform convergence on a
neighbourhood of supp phi give int H Delta phi = 0. **Correct: this is exactly the "weak convergence of the Laplacian"
needed, and it is pure summation by parts, no compactness.**

**Sec. 4.**
* lim r_m/m = s_1: both contradictions are valid. The liminf side needs r_m < m along the subsequence, which holds since
  rho0 < s_1 <= 1.
* s_1 = sigma: an affine function with D4 symmetry and H(0) = 0 is 0. Correct. sigma is well defined (a sup of a
  nonempty subset of [0, 1]; "D^2 u_1 = I" can be read classically or in D', which agree since it forces u_1 -
  \|zeta\|^2/2 to be affine).
* liminf L_m/(2m) >= sigma: from D6. Correct.
* limsup: H is harmonic on the open, connected square (-s, s)^2 (Weyl). It vanishes on the nonempty open (-sigma, sigma)^2,
  so it vanishes on (-s, s)^2 (real analyticity), so s_1 >= s > sigma. **The boundary of the square plays no role**:
  everything happens on open squares with s > sigma strict, and sigma > 0 is what makes the vanishing set nonempty.
* "sigma = sup{s : Delta u_1 = 2 in D'}": the same argument. It needs sigma > 0, which K1 has.

**sigma > 0 (B2).** With the unique limit H: if s_1 = 0, then r_m/m -> 0 and D7 gives H(t,0) >= t^2/4 for small t. D4,
D3 give H(t,t) <= 0. To contradict Kaiser's Prop. 5.3 one also needs -2 <= Delta H <= 1 in D'(B_1). That is the
second half of Kaiser's Prop. 5.1: the same summation by parts as Lemma 3.2 (d), with -2 <= Delta h <= 1 in place of
Delta h = 0. It is elementary and holds for the T1 limit verbatim, but THEOREM.md 2.3 says Prop. 5.1 is "replaced by
T1", and T1 does not supply it. Fix: one sentence in 2.3. sigma > 0 only matters for K1 standing alone; K2 gets
sigma >= kappa > 0 from R1 directly.

**Dependencies.** K1 uses T1 (C2), D1-D7, Lemma 5.2/Prop. 5.3 and the summation-by-parts bound. No C1. Confirmed.

## 3. K2 and R1 (Task 3)

### 3.1 K2 given R1
* sigma >= kappa: u_1 = q_0 on [xiL, 1 - xiL]^2, side 1 - 1/tau. Correct.
* sigma <= kappa: a centred square of side s > kappa contains points with xi in (xiL - (s - kappa)/2, xiL) and
  eta close to 1/2. Choosing xi > Dv puts them in the rectangle (Dv, xiL) x (0.38, 1/2), where u_1 = P_0, D^2 = diag(2,1)
  and Delta u_1 = 3. The direct route via Lemma 3.2 (d) is also correct. My own computation gives H(t,0) = (t - kappa)^2/2
  on the axis beyond kappa (4(xi - xiL)^2/2 with xi = (1 - t)/2).
* Exact margins (rerun, sympy mod the cubic): Dv = 0.2400203875 < xiL = 0.2915781868; z^P_{-1,0} = (0.2400203875,
  0.3799898063). Note xi(z) = Dv exactly, as it must be: z is the wall/seam contact, and the wall chain has xi <= Dv.
  eta(z) < 0.38 < 1/2; pillar side 1 - 1/tau = 0.4168436263. `rho1_checks.py` from `git archive 05afd19`: output
  byte-identical to `rho1_checks.log` (it needs sympy installed; the clean checkout otherwise fails on import).

### 3.2 Homothety transfer (rho1 1.4), alpha_P at m = -1
I read `lines/L11/alphaP_proof.py`. The data at level m are normalised so that S(m) = Spt(X0 lam, e Y0 mu),
dX = X0(1 - lam), dY = e Y0 (1 - mu), touches vv(i) = (t X0 lam^(1-i) + e Y0 mu^(1-i)/t)/2, with band X0. At e = 0 every
coordinate is X0 times a function of t only. The rho = 1 data at level -1-k are the same objects with X0 replaced by
lam^k/tau, i.e. a homothety centred at the corner (Spt is linear). Every test is the sign of a difference of two such
coordinates ((A), (B), (C), and the z equality), so it is homothety invariant. Case 2 is a Bernstein certificate in
s = t^2 e on [0, 1], which includes s = 0. So **case 2 at e = 0 covers rho = 1 at every level, m = -1 included.**
The m = -1 label in the band is purely the value eps = 1, not different geometry. I reran `alphaP_proof.py` and L17's
`certs/alphaP_pillar.py` (m = -1, e in [0, 1]) from the clean copy: both logs are identical and end "ALL CHECKS
PASSED". I did not repeat this reading for the other eps-certificates (FI-P, FII-X, G-b3L); see C7.

### 3.3 Lemma G1 Step 0 and the start cut
* Step 0: the pillar edges are cross-cuts. P-side material is in xi < xiL: seam-P in open strips xi < S_xi(b) <= xiL,
  left wall xi <= Dv < xiL. Its transpose is in eta < xiL. So only S(0) touches the closed pillar. Correct.
* Start cut A_0: endpoints are the vertices S(0) and (0, 1/2) of C_P. The relative interior lies in int C_P: seam chain
  xi < xiL, eta > xi (FI-P), eta <= 0.37999; wall chain 0 < xi <= Dv, eta < 1/2 (B1' strips open at v_0 = 1/2). The two
  chains meet only at z (alpha_P). The face containing the axis segment and the pillar edge is P_0 (theta-curve). Correct.
* Rectangle in P_0: it lies in int C_P minus A_0 (connected). An axis point p in its closure lies on dP_0 and not on
  dR_0. Since int R_0 is in int C_P and p is on dC_P, p is not in R_0, so it has positive distance from the closed R_0,
  and nearby rectangle points are in P_0. The text compresses this to one line; it is right.
* Step 2 (induction) is L10 11.3 Step 4 with the inputs named. Step 3 (corner) uses v_n = lam^{-n}/2 -> 0. I did not
  re-referee L10 11.3 itself (refereed by referee 3a).

### 3.4 Theorem I1
Near the axis crossing (1/2, 1/2) only q_0 lives, and q_0 is invariant under both reflections, so Lemma S is trivial
there. Pieces meeting xi = 1/2 inside Omega are only Y_0 (eta in [0, xiL]) and q_0: top-wall material has xi < w_0 = 1/2
(open strips), and seam-Y material has xi <= 0.38. Both have d_xi = xi - 1/2 = 0 there. Y_0(1/2, 0) = 1/8 + k0 + xiL^2/2 = 0
with zero tangential derivative. P_0 - q_0 = (xi - xiL)^2/2 is C^1-flat on xi = xiL. All verified by hand. The
remaining P-items (P2 at S(0), P3 via C1(a)) are as stated. Side result 4.3 (I on dGamma_3 from T1 + Kaiser) is
correct, with C5.

## 4. Numerics (Task 4)

`ident.c` computes e = (6 - (6)°)° by multi-toppling sweeps, recording both odometers. U = v2 - v1 then satisfies
Lap U = e exactly, with no linear solve. It checks 0 <= e <= 3, Lap U == e (recomputed) and recurrence (burning
algorithm). A stable recurrent configuration in the class of 0 is the identity, so each file is certified
independently of the generator. `analyse.py` (no repo imports, run with `-I`) re-checks Lap U = e and tests all
symmetries: D2, D3 (whole triangle), D4, D5 (whole triangle), D6 (h and e), D7 (4.1, 4.2, 4.3 at every index). It also
computes r_m and L_m.

Results (`analyse.log`, `ident.log`, `density.log`):
* Every identity generated is stable and recurrent, with Lap U = e exactly. **0 failures of any Kaiser statement.**
* **r_m and L_m agree with `kaiser_check.log` at all 85 common sizes** (2..160, 200, 240, 280, 300, 600).
* **L_m = 2r_m - 2 at every 2m >= 8** (and 2m = 4): 87 of the 89 sizes. The exceptions are 2m = 2 (L = 2, r = 1) and 2m = 6 (L = 4, r = 2),
  exactly as THEOREM.md 2.2 says (but see C1 for the count).
* New sizes, not in the L19 log:

| 2m | r_m | L_m | L_m/2m | (2m+1) kappa | L_m - (2m+1) kappa |
|---|---|---|---|---|---|
| 400 | 85 | 168 | 0.4200 | 167.15 | +0.85 |
| 500 | 106 | 210 | 0.4200 | 208.84 | +1.16 |
| 700 | 147 | 292 | 0.4171 | 292.21 | -0.21 |
| 800 | 168 | 334 | 0.4175 | 333.89 | +0.11 |

* K2 mechanism (`density.py`). Take the open rectangle (Dv + .01, xiL - .01) x (.39, .49) (units of n = 2m + 1, xi from
  the wall). Mean e there is 3.0000 at 2m = 200..600; every cell is 3. At 2m = 700 it is 2.9545 and at 2m = 800 it is 2.9600. In each case the cause is **a single
  column of 2s (one cell wide) crossing the rectangle**, at xi = 0.2611 and at xi = 0.2522 respectively. A line defect has density O(1/n), so it is
  consistent with Delta u_1 = 3 in D'. The thin strip just outside the pillar edge is all 3, and the pillar is all 2.
  U/n^2 matches R1's closed form P_0 on the rectangle to <= 7e-4 at every size (2.9e-4 to 3.5e-4 for 2m = 400..800). The
  ratio to 1/n is not monotone, so this does not show a rate.
  Remark for L19: this defect shows why K2 cannot be sharpened to "e = 3 on the rectangle" at the discrete level
  without further work. It does not affect K1/K2, which are continuum statements.

Honesty of the comparison with (2m+1) kappa: L_m is always even, so a residual up to about 1 cell is forced by parity.
2m vs 2m+1 shifts the prediction by kappa = 0.42 cell. The reported |L_m - (2m+1) kappa| <= 1.2 (300..4800) and my
values are consistent with L_m = 2 kappa m + O(1). Nothing is proved about the O(1); THEOREM.md 6 says so correctly.
r_m/m approaches kappa from above slowly, consistent with r_m = kappa m + O(1) (r = L/2 + 1).

## 5. What is proved, on what, and what is not (Task 5)

* **Proved (modulo C2 and B1/B2's short additions), even sides 2m only, no LPS input:** lim r_m/m and lim L_m/(2m)
  exist and are equal to sigma > 0, the side of the largest centred square where the T1 limit u_1 has Hessian I,
  equivalently where Delta u_1 = 2.
* **Proved conditional on R1 (hence on PROOF.md's trust base, including C1(a)(a2) for every Ford/gasket circle used, C2,
  C3, the certificates at eps = 0, and R1's written steps, which I found sound):** sigma = 1 - 1/tau = 0.4168436...
* **Not proved:** any rate (L_m = 2 kappa m + o(m) only; the O(1) behaviour is numerical); odd sides (different object:
  no corner centre, the L17 data show the centre cell is not 2); the observation L_m = 2r_m - 2 (numerical only, 2m >= 8);
  anything about r_m for finite m. K2's value is unavailable if C1(a)(a2) fails. K1 survives that.

## 6. The follow-up a5eb9fb

**Shift lemma (rho1_continuum 4.3).** The convention (L9 NOTES 2.0, PROOF.md 2) is: A is in Gamma_3 iff some integer w
has Lap w <= 3 and w >= x.Ax/2 - o(\|x\|^2). Take w0 = (x(x-1) - y(y-1))/2. It is integer-valued, and
Lap w0 = 1 - 1 = 0, since Lap of x(x-1)/2 is 1. Also w0 = x.Dx/2 - (x - y)/2 with D = diag(1, -1), and the linear term
is o(\|x\|^2). So w + w0 witnesses A + D, and w - w0 witnesses A - D. Hence **Gamma_3 + D = Gamma_3 exactly**, and a
translation preserves the closure and the interior. Under LPS's exact convention (w >= q_A, no o-term), the
translation may fail for Gamma itself because of the linear term. Closures and interiors still agree with the o-version
by L9 NOTES 4.11 (a), so the conclusion is about the same sets. **Correct.**

Consequence: I + D = diag(2, 0), which is not in int Gamma_3 by L9 NOTES 4.5 row 1a. Row 1a uses Step A (Lean) + T4 +
T1, and a subsolution touched from above by b; there is no LPS input. I is in cl Gamma_3 by the witness
x(x-1)/2 + y(y-1)/2. So I is on dGamma_3 without C1. **Correct**, with the input list of C8. The LPS cross-check is
consistent: z(I) = (0, 0), z(diag(2,0)) = (2, 0), both with t = 2 = 2 + m(z) (tangency points). This removes C1(a)
from the pillar row of P3 only. R1 still needs (a2) for the Ford pieces, wall pieces and fills, as the text says.

**THEOREM.md, one-sided bounds.** H(t, 0) >= 0 always (Lemma 3.2 (a)), so sigma >= kappa iff H(t, 0) <= 0 for t < kappa.
With u_1 <= u*_1 and u*_1 = q_0 on the pillar, 4(u_1(zeta_t) - u_1(c)) <= t^2/2 + 4(u*_1(c) - u_1(c)), so one needs
u_1(c) >= u*_1(c). Checked: q_0(zeta_t) - q_0(c) = t^2/8. That bound is the (a2)/subsolution side, as stated. The
upper-bound paragraph is a correct explanation of why (a1) alone does not suffice, but it is not a proof of
non-implication, and it does not claim to be one. **Fine.** The "Unconditional corollary" paragraph restates K1
correctly (modulo C2, plus B1/B2).
