# L28 final record: formula classes for c(W)

c(W) = capC W, the last nonzero row of v_inf; H_switch = 2c + 3 [Lean]. L = W + 1, h = 0.681397... (2h root of
13x^3 + 23x^2 - 21x - 47), beta = sqrt(1/2 - h^2) = (1 + 16 tau - 8 tau^2)/26 in Q(tau) [proved, check_beta_field.py].
**Data:** data/c_W.tsv, every W = 1..3800, hs.c-certified (L16 NOTES sec. 2). 1..2963 from L16 (cross-checked
by L28 on 2078 widths); 2964..3800 from L28's chains (164/164 overlap). Plus data/c_W_4779_4830.tsv.
**Every [cert] is conditional on these c(W) values.** It rules out the stated class ON THE STATED RANGE only: no
finite certificate can rule out a formula that starts agreeing after the data ends. Rerun: `bash run_all.sh`
(about 5 min; numpy, sympy, cypari2 for check_field_pari.py). Recompute data: `bash verify_data.sh W1 W2`.

| class | rules out (certified) | does NOT rule out | certificate |
|---|---|---|---|
| K1 floor(aW + b) | every real a, b on [W0, 3800] for W0 <= 3794 (balanced-word violation) | a Beatty formula valid only beyond the data | check_k1k2k4k8.py, certs/k1k2k4k8.json |
| K2 floor(a_r W + b_r), r = W mod m | every m <= 60, slopes may depend on r, on [W0, 3800] for every W0 <= 2814 | m > 60 | same |
| K3 floor(polynomial deg <= 4), floor(aW + b + g/W) | all real coefficients, on all W and on each parity class (from W0 ~ 2600-2990) | degree >= 5; other algebraic families | check_k3.py, k3lib.py, certs/k3.json |
| K4 c - floor(hW + b) P-periodic (h exact) | every P <= 1000 except P = 982, every real b (exact h enclosure) | P = 982 (no violating pair even with W = 4779..4830, 19200, 24000); P > 1000 | check_k1k2k4k8.py |
| K5 linear recurrence, constant coefficients | order <= 1500 on [1, 3800] (Hankel nonsingular mod 2^31 - 1); every order [proved, given c/W -> h] | - (all orders out, conditional on c/W -> h) | check_k5.py |
| K6 k-automatic / k-regular correction, k = 2, 3 | for every b: 2-kernel of c - floor(hW + b) >= 200, 3-kernel >= 113; c not 2-regular with rank < 63, not 3-regular with rank < 45 | larger automata; other bases | check_k6.py [W0] [base] |
| K7, internal circle, frequency t = a h + b beta, abs(a) + abs(b) <= 3 | windows with < 57 arcs per class (every b, s, parity or not), on [200, 3800] | more arcs; other t | check_k7_1d.py |
| K7, internal 2-torus ({hL}, {beta L}, W mod 2) | partitions into < 28 convex pieces (exact Q(tau) orientations), on [200, 3800] | >= 28 pieces. **Disfavoured** [measured, pre-registered]: T4 FAIL, K7-3b' FAIL (near-return disagreement 0.0615 on unseen W) | check_k7_2d.py, certs/k7_2d_blocking.json, NOTES.md |
| K7, substitutive / self-similar with inflation tau or 1/lambda | all [cited, WALLS F4: not algebraic integers; Meyer] | self-similarity under the unit eps = 470.9 of Q(tau) (untestable at W <= 3800) | check_field_pari.py |
| K8 u(W) = c(W) - c(W-1) = F(u(W-1..W-r), W mod m) | memory r <= 142 (m = 1, 2), r <= 79 (all m <= 12); every r [proved, given c/W -> h] | - (all out, conditional) | check_k1k2k4k8.py |
| K8 on absolute values F(c(W-1..W-r), W mod m) | r = 1 only | r >= 2: degenerate class (inputs never repeat, a lookup table fits); no content | - |
| K9 k-synchronized DFA on (W, c(W)), k = 2, 3 | DFAs with < 222 states (base 2), < 218 (base 3); N(1900) = 145, 126 | larger automata; other bases | k9.py check, certs/k9.json |
| Ladder data (L31: a1, b1, Y_k, P_k, yd, MY, b) | residue-class Beatty for every m <= 12 on L31's W = 200..1210 (except P0_a = -(W+1)) | L31 cell-choice artefacts not fully excluded | check_ladder_beatty.py |

Conditional proofs (condition: c(W)/W -> h, PROOF.md; h irrational [proved]). K8 increments: a finite-memory rule makes
the state sequence eventually periodic, so the slope would be rational. K5: Fatou + Kronecker make an integer
linear-recurrent sequence of linear growth a quasi-polynomial, so again the slope would be rational.

Positive evidence: the spectrum of delta = c - hL has peaks at a h + b beta + e/2, in Q(tau). This was pre-registered
and confirmed out of sample (PREREG_K7.md, T1 PASS 4/5); T2 and T3 failed. No formula class was found that fits.

Grid side [measured indication, NOT a certificate; floats]: L15 contact points violate every rule
z = N(L z_cont + F(Hessian pair, W mod m)) for m = 1..12 and several divisors of 4800 (grid_collisions.py). An exact
version needs exact continuum contacts.

Open: P = 982 (needs about 1000 more contiguous widths); 2-torus classes with >= 28 pieces; any class with a
third coordinate (needs a continuum formula for the defect-crossing phase; passed to L31). New tests are stopped
unless such a formula arrives. Full test log: NOTES.md; pre-registrations PREREG_*.md with scores.
