# L28: formula classes for c(W): fit or certified exclusion

Labels: [proved] argument given here; [cert] exact-arithmetic certificate with a standalone checker; [measured];
[conjecture]; [cited]. Rerun everything: `bash run_all.sh` (about 5 min; numpy, sympy). Data recompute:
`bash verify_data.sh W1 W2`.

## Data (milestone 1)
* `data/c_W.tsv`: c(W), MY, R = g(xc) - MY, ydef, pdef for **every W = 1..3800** (contiguous; 2964..3800 from L28's own hs.c chains, which match L16 on 2800..2963, 164/164), plus
  `data/c_W_4779_4830.tsv`. Source: L16's table `lines/L16/cW.tsv` (L16 515e163, hs.c blob 4d8b637), every row
  self-certified by hs.c (peeling lemma + row-D-zero, L16 NOTES sec. 2).
* Independent rerun by L28 (same hs.c, own chains, `L28_rerun` = 1): 2078 widths (1..1863 contiguous and pieces of
  1600..2579). Agreement on c, MY, ydef, pdef: **2078/2078**. L16's exact rule T(c) < R <= T(c+1) rechecked on every row.
* **Data dependency of every [cert] below:** "if the c(W) in data/c_W.tsv are the values of capC W" (each row is
  certified by hs.c; Lean `capC` = c by L16 NOTES sec. 1).

## Verdict table (run_all.sh rerun on W = 1..3002: ALL CERTIFICATES VERIFIED; numbers below hold on 1..3002, some quoted from the 1..2963 run where unchanged)

| class | verdict | certificate / checker | statement |
|---|---|---|---|
| K1 floor(aW + b) | **excluded** [cert] | certs/k1k2k4k8.json, check_k1k2k4k8.py | for all real a, b; not even on [W0, 2963] for any W0 <= 2943 (balanced-word violation, e.g. W = 2943, 2946, 2949) |
| K2 floor(aW + b_r), r = W mod m | **excluded for every m <= 60** [cert] | same | even with the slope depending on r; on [W0, 2963] for every W0 <= 1948 (W0 per m in the checker output; m <= 12: W0 >= 2814) |
| K3 floor(poly deg <= 4) | **excluded** [cert] | certs/k3.json, check_k3.py, k3lib.py | deg 1..4 on all W and on each parity class; e.g. deg 4 from W0 = 2874 (5th difference = 16 >= 2^4) |
| K3 floor(aW + b + g/W) | **excluded** [cert] | same | from W0 = 2940; also on the odd class from W0 = 2909 |
| K4 c - floor(hW + b) P-periodic, h exact | **excluded for every P <= 981** and P = 983..1000 on W <= 3800 [cert]; only **P = 982 open** | k1k2k4k8.json | residue class with spread of c - hW > 1 (exact, via a 2^-120 enclosure of h). **Not excluded** with this data (W <= 3002): P in {734, 828, 850, 872, 894, 928, 982} (988 closed by the extension to 3002) (each class has only ~4 members). The start W0(P) of the excluded range is small for some P (min 10); per-P values are in the json |
| K5 linear recurrences | **excluded up to order 1500** on [1, 3002]; 1401 on [200, 3002] [cert] | check_k5.py | nonsingular Hankel matrix mod p = 2^31 - 1; with a constant term (Hankel of the differences) the same orders minus one |
| K5, all orders | **excluded** [proved, conditional on c(W)/W -> h] | below | |
| K6 2-/3-automatic, 2-/3-regular correction | on W <= 3800, for every b: 2-kernel >= 200, 3-kernel >= 113 [cert]; c not 2-regular with kernel rank < 63, not 3-regular with rank < 45 [cert] (`check_k6.py 1 2`, `check_k6.py 1 3`) | check_k6.py | e takes <= 3 values, so no msd-first DFAO with < 5 states |
| K7, internal space a circle | **excluded below 47 arcs per class** [cert] | check_k7_1d.py | every t = a h + b beta, |a|+|b| <= 3, m in {1, 2}, every b, s, on [200, 2963] |
| K7, internal 2-torus ({hL}, {beta L}) x Z/2, convex/polygon pieces | **>= 28 convex pieces needed** [cert]; few-polygon window **disfavoured** [measured]; forward test T4 **FAILED** | check_k7_2d.py (verifies certs/k7_2d_blocking.json deterministically; the sets came from `check_k7_2d.py search 200 0 300`), PREREG_K7_2.md, PREREG_K7_2_score.txt | exact triangle-blocking bound (Q(tau) orientation signs by enclosure); 1-NN error does not shrink with density (exponent ~ -0.1, polygon predicts -0.5); far widths 3001..24000: 2-D 5-NN 5/71 errors vs phi-only 2/71. Near-return test PREREG_K7_3: INCONCLUSIVE as designed (one rotation orbit, few close returns); post hoc, disagreement vs shift has intercept 0.042 +- 0.0125 (finite boundary predicts 0); forward test K7-3b' (pairs touching unseen W = 3003..3500, pre-registered in d6662a1 before those widths were computed): 1741 pairs, rate 0.0615 >= 0.03 -> **FAIL for K7_2** [measured]; K7_3b_score.txt. K7-4 (099f44a, unseen W = 3501..3800): is ydef/b a function of the 2-torus point? F = 0.4875 on 1200 near-return pairs, thresholds PASS <= 0.2 / FAIL >= 0.5 -> **INCONCLUSIVE** (just below FAIL; far from PASS); c-disagreement on the same pairs 0.0517 |
| K7 self-similar / substitutive with inflation tau or 1/lambda | **excluded** [cited] | docs/library/WALLS.md F4 | tau and lambda are not algebraic integers; Meyer's theorem needs Pisot/Salem |
| K9 k-synchronized (finite automaton reading msd-first (W, c(W)) digit pairs) | **>= 222 states (base 2), >= 218 (base 3)** on W <= 3800; 145 / 126 on W <= 1900 [cert] | certs/k9.json, `k9.py check`, PREREG_K9.md | Myhill-Nerode: pairwise-separated prefixes, one decided separating suffix per pair (24531 / 23653 pairs) |
| K8 increments u(W) = F(u(W-1..W-r), W mod m) | **excluded for every r <= 142 (m = 1, 2), r <= 79 for all m <= 12** [cert] | k1k2k4k8.json | collision pairs |
| K8, increments, all r | **excluded** [proved, conditional on c(W)/W -> h] | below | |
| K8 on absolute values F(c(W-1..W-r), W mod m) | **degenerate**, cannot be excluded by collisions | | for r >= 2 the input tuple never repeats (increments are 0/1 with no two consecutive 0s on the data), so a lookup table fits; no content. r = 1 is excluded (collision) |

Lean: `lean/L28Certs.lean` (generated by gen_lean.py): K1, K2 (m = 2), K3 deg 1..4 as "no reals a_i with
c W = floor(F W) at these W", hypotheses = the c values. Proof: Int.floor_eq_iff + linarith. **Not compiled here**
(no Lean toolchain in this container); sent to the orchestrator for L8's CI.

## Proofs of the conditional statements
Condition (C): c(W)/W -> h (PROOF.md, conditional there). h is irrational [proved: check_k1k2k4k8.py, the rational
root test on 13x^3 + 23x^2 - 21x - 47].
* **K8, all r [proved | (C)].** If u(W) = F(u(W-1), ..., u(W-r), W mod m) for all W >= W0, the state
  (u(W-1..W-r), W mod m) lives in a finite set and determines the next state, so it is eventually periodic with some
  period P. Then c(W+P) - c(W) = k is constant for large W, so c(W)/W -> k/P, rational, contradicting (C).
* **K5, all orders [proved | (C)].** If c satisfies a linear recurrence over C from some W0 on, it satisfies one
  over Q (minimal recurrence of a rational sequence), so sum c(W) x^W is rational; by Fatou's lemma it is P/Q with
  P, Q in Z[x], Q(0) = 1. The roots alpha of the characteristic polynomial (reciprocal of Q) are algebraic integers
  with all conjugates also roots. c(W) = O(W) forces |alpha| <= 1 for every root with nonzero coefficient (the
  radius of convergence of a rational series is set by its poles), so by Kronecker every such alpha is 0 or a root
  of unity. Then c is a quasi-polynomial of degree <= 1 for large W: c(W + M) - c(W) = (constant integer) for a
  common period M, so the slope is rational, contradicting (C).
* K1-K4, K6 are not excluded asymptotically by these arguments; their exclusions are data certificates only.

## K7: the spectrum (milestone 2 item, done early)
* [proved, check_beta_field.py] **beta = sqrt(1/2 - h^2) is in Q(tau):** beta = (1 + 16 tau - 8 tau^2)/26, minimal
  polynomial 104x^3 + 60x^2 + 22x - 7; h = (-21 + 2 tau + 12 tau^2)/26; 1, h, beta are Q-independent.
* [cert, PARI, check_field_pari.py] Q(tau) = Q(2tau): field discriminant -431, Z[2tau] of index 4, class number 1
  (bnfcertify), fundamental unit u = 25 + 3x - 3x^2 (x = 2tau) with real embedding 0.0021235..., so the Pisot unit
  eps = 470.917... Self-similarity of delta under eps cannot be tested on W <= 2963 (it maps W <= 6 into range).
* [measured] Raw periodogram of delta = c - hL: peaks at h, 1/2, h + 1/2, 2h + 1/2 (automatic for any integer
  sequence near hL). After removing a function of ({hL}, W mod 2) (40 bins), the residual's top peaks on
  W = 150..1364 sit at a h + b beta + e/2 mod 1.
* **Pre-registered test (PREREG_K7.md, 5088601 + addendum a8e541a, before any test data was analysed); scored on
  W = 1365..2963 (PREREG_K7_score.txt):**
  - T1 (>= 3 of the top 5 peaks within 5e-4 of S7 = {h+beta+1/2, 2h+beta+1/2, 3h+beta, 4h+beta, beta, 1/2-beta, h-beta}):
    **PASS, 4/5** (0.37035, 0.05169, 0.23312, 0.08553 match to <= 6e-5; null probability < 3e-5).
  - T2 (all top 10 in the module |a|+|b| <= 4): **FAIL, 4/10** (already failed in-sample; mis-designed, kept as written).
  - T3 (all top 6 in the module |a|+|b| <= 5): **FAIL, 5/6.** Peak #5 at 0.14777 is outside.
* Reading: the four strongest residual frequencies of the training range reappear out of sample at the predicted
  values in Z h + Z beta + Z/2, inside Q(tau). That is evidence for a pure-point component tied to Q(tau). It is
  **not** evidence that the whole spectrum lies in that small module. Stable peaks at 0.14777 and 0.17092 (present in
  both ranges; their sum is 1 - h to 1e-4) and new test-range peaks at 0.28504, 0.39636, 0.46641 (each 0.026 from an
  S7 member: sidebands of an unexplained frequency of about 0.026) need |a| + |b| >= 6..10 to match, which at this
  resolution is numerology, not a match. So either a further generator or a non-pure-point part. K7 on the 2-torus
  stays open: next step is a window/consistency test in ({hL}, {beta L}, parity) and a search for the generator
  behind 0.14777 / 0.026.
* Mechanism (from L16 NOTES 3.2) [proved identity + measured]: c is a monotone function of R = g(xc) - MY, and
  MY = T(b) - ydef. b - floor(beta L) is NOT a function of {beta L} (230 runs per parity on 200..1364), and ydef/b is
  spread over (0, 1). So the internal coordinate that decides c is the moment-weighted end of the Y0 block, which
  depends on sub-piece integer data (defect-line crossings). A K7 window, if any, would encode those.

## Grid side (radius certificates) [measured indication, NOT a certificate]
`grid_collisions.py`: for L15's exact contact points z (19 verified widths, 3001..16800), offsets z - L z_cont with
z_cont from L10's closed-form continuum pieces (P/Y families; floats, so only collisions with offsets differing by
>= 1 cell are counted). In the continuum the Hessian pair fixes the contact and its whole neighbourhood **at every
radius**, so every W-independent local rule of any radius r in the continuum data, plus W mod m, rounded to
(1/2 Z)^2, has the form z = N(L z_cont + F(pair, W mod m)). Collisions (same pair, same W mod m, offsets differing by
> 1/2) exclude it: found for **every m = 1..12** and m = 60, 120, 600, 1200, 2400, 4800 (e.g. (Y[0], Y[-1/5]),
W = 8400 vs 16800, offsets (-0.45, -0.44) vs (0.56, -0.68)).
* So the smallest radius not excluded is **none, for W-independent inputs**: radius does not help. The open class is rules
  whose inputs include W-dependent phases (fractional parts of L times continuum quantities, e.g. L z_cont mod
  lattice, for the contact and its neighbours within radius r). Real phases never repeat exactly, so excluding those
  needs a regularity assumption (Lipschitz F); not done.
* To upgrade to [cert]: exact continuum contact points (algebraic, in Q(tau)?) instead of L10 floats.

## Open / next
1. K7: the 2-torus model fails its forward test; next is to find the extra generator (0.14777, 0.026) or the hidden variable (ydef/defect-line phase), then retest. The polygon lower bound (28) is weak; an LP cover bound would be stronger.
2. K4 for P in {734, ..., 988}: needs W beyond 2963 (the E chain is extending past 3000).
3. Grid side with phase inputs; exact z_cont.
4. Lean compile of lean/L28Certs.lean (L8).
