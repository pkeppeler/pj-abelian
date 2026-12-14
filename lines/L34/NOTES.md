# L34 notes: solver scaling

Brief: `docs/SOLVER_SCALING.md`. Labels: [measured], [extrapolated], [inferred], [decided] (by the project owner in this
line's session, 2026-12-14). This line writes only under `lines/L34/`. L1 and L14 code is untouched and is the reference.

## 0. Status

* `qid34.c`: L14's `qidc.c` plus a built-in certificate, a streamed seed, a 2-byte burning test and wider indices.
  Byte-identical to L14 `qidc` on every test so far, at about half the peak memory (sec. 2).
* Exploratory checks on the c(W) word are in (sec. 6): no sign of a substitution with a small inflation factor; no
  power at eps.
* A W to W+1 step for c(W) costs as much as a fresh solve (sec. 5.1), so the contiguous-window test fails its cost gate.
* Open measurements (running, not yet in these notes): synchronous-sweep counts at 14400 to 24000; contention of
  several serial solvers on one box.
* Written, waiting for a referee session: `VERIFIER_SPEC.md`.
* Not started: tiled multicore toppler, 16-bit layout, streamed seed builder, pre-registration for the
  self-similarity test.

## 1. Decisions [decided]

| | Decision |
|---|---|
| Targets | Phase 1: 47,000, 67,200 and one width near 94,200 (H = 1.5 W). Further widths wait for a pre-registered test |
| Objective | Dollars per verified width, on CPU. A GPU port is decided after the larger-width sweep data (sec. 3) |
| Budget | $100 for phase 1, $300 for phases A and B. A written estimate before every run; job wall-clock kill at 2x estimate |
| Operation | A session launches jobs on a capped account from a runbook. CPU: small vCPU quota, self-terminating jobs, budget alert |
| Acceptance | An independent CPU verifier on the potential replaces "second run reproduces byte for byte" for new sizes, plus a one-time byte-for-byte match against the stored 19200 to 33600 identities. The verifier is written by a referee session from the mathematical statement, without seeing the toppler |
| Seed | In scope: margins, peeling, a streamed builder, and a time-boxed look at non-legal region firing. The continuum solution stays with the main project |
| Outputs | c(W), log, sha256 and the compressed identity for every verified width. Identities go to release assets in phase 1 |
| "Tier C" | "One identity at 471,000" is dropped. The self-similarity class (L28 K7, unit eps = 470.9) gets a contiguous-window test near 471 x base, gated on: exploratory checks not negative, the W to W+1 scan cost fitting a separately agreed budget, and a reviewed pre-registration |

## 2. `qid34.c`

Changes against `lines/L14/qidc.c` (same command line, same checkpoint format, same output files):

1. **Certificate.** After the last toppling, U0 is re-read and h == Lap(U0 + odometer) is checked on every cell, in a
   code path separate from the toppling loop. A result is accepted only if this and the burning test both pass.
   * Why: the burning test proves "recurrent". "In the zero class" was true only by construction, i.e. only if every
     chip transfer in the toppling loop happened. A threaded or GPU toppler can break that silently.
   * [measured] Fault injection (`regress.py` part B): one lost chip transfer, 42 trials on 6 grids from 16 x 24 to
     100 x 150. The certificate rejected 42 of 42. The burning test and range check alone would have accepted 41 of 42.
2. **Streamed seed.** Lap needs rows y-1, y, y+1 (the mirror row is y or y-1), so U0 is read with a three-row window
   and never held in memory.
3. **Burning test in 2 bytes per cell** (int8 heights, uint8 counts), breadth-first. From a stable configuration no cell
   topples twice (the first to do so would have received at most 4 chips), so heights stay below 8 and a cell with
   h < 0 never topples; negative heights are clamped. The old depth-first test touched the whole 4 B/cell stack plus
   two int32 arrays and a mask, and was the memory peak.
4. **Indices.** 64-bit arithmetic; stored indices uint32 (quarter grid below 2^32 cells, W up to about 107,000 at
   H = 1.5 W) or uint64 with `-DIDX64`. L14's limit was 2^31 cells, W about 75,600.
5. Overflow checks on heights and odometer (int32) in the toppling loop; `out.raw` written in chunks.

Regression (`python regress.py BUILD_DIR`, about 15 s; `--big` adds stored seeds) [measured]:

* Part A, 155 grid sizes (all W, H in 1..12, plus sizes up to 101 x 151, both parities). `qid34`, `qid34 -DIDX64` and
  L14 `qidc` agree byte for byte on exit code, out.raw and out.U for: the band-bound seed (155 verified, all equal to
  `solver/brute.c`), random undershoot (155), overshoot recovered by peeling with k = 1 and 3 (75), overshoot rejected
  without peeling (75).
* Part C, production seed (margin 0.02 W, 0.6 env5), reference outputs from L14 `qidc`:

| W x H | topplings | out.raw, out.U vs L14 | kill and resume | cpu qid34 / qidc | peak RSS qid34 |
|---|---|---|---|---|---|
| 4800 x 7200 | 4.120e9 | identical | identical | 38.5 s / 55.1 s | 11.7 B/cell |
| 9600 x 14400 | 1.818e10 | identical | identical | 168.0 s / 190.3 s | 10.4 B/cell |

  * The machine was shared with other jobs during these runs, and the L14 reference binary carried an extra pop
    counter, so the cpu column shows "not slower", not a speedup.
  * L14 measured about 21 B/cell peak (`lines/L14/NOTES.md`). [extrapolated] At 10.5 to 12 B/cell: 47,000 needs
    about 9 to 10 GB, 67,200 about 18 to 20 GB, 94,200 about 35 to 40 GB.
* Not yet rerun: 19200 to 33600 against the stored identities (waiting for a quiet machine).

## 3. Synchronous sweeps (the GPU question) [measured, widths 2400 to 9600]

A GPU would topple every unstable cell at once, sweep after sweep. Its cost is sweeps x cells touched, not topplings.
A scratch OpenMP sweep toppler, byte-identical to `qidc` in final configuration and odometer at every size:

| W | 2400 | 4800 | 7200 | 9600 |
|---|---|---|---|---|
| quarter cells | 2.16e6 | 8.64e6 | 1.944e7 | 3.456e7 |
| topplings T | 3.41e8 | 4.120e9 | 1.105e10 | 1.818e10 |
| T / cells | 158 | 477 | 569 | 526 |
| serial pops; mean topplings per pop | 3.39e8; 1.006 | 4.112e9; 1.0019 | 1.103e10; 1.0018 | 1.814e10; 1.0023 |
| sweeps to stability | 25,276 | 133,587 | 44,496 | 44,790 |
| cell-updates per toppling, whole grid | 160 | 280 | 78 | 85 |
| cell-updates per toppling, active 32 x 32 tiles | 35 | 97 | 22 | 24 |
| bulk odometer max | 416 | 1006 | 1411 | 1360 |

* The serial solver does about one cell visit per toppling. Sweeps do 80 to 280, active tiles 22 to 97.
* The cause is a long sparse tail. Unstable fraction at 4800: 16.9% (sweep 1), 7.7% (100), 4.4% (1000), 1.08% (10,000),
  0.16% (100,000). After sweep 20,016, 40% of T remained, spread over 69% of all cells.
* Sweep counts are erratic in W; no exponent should be read off four points.
* Relaxing tiles to local stability costs 3x to 13x more work than a fixed cap of 16 inner sweeps.
* Value ranges: apart from at most three spike cells near a corner (initial h up to 4.4e6, odometer up to 1.1e6; they
  are gone after sweep 1), h stays within int16 and the bulk odometer is below 1500 at 9600. [extrapolated] 16-bit h and
  odometer hold through about W = 150,000 if the spikes are pre-toppled; beyond that the odometer needs 32 bits.
* CPU sweep kernel, 4 threads: 1.5e9 to 1.7e9 cell-updates/s cache-blocked. Full sync runs took 381 s (4800) and 395 s
  (9600) against 55 s and 192 s for serial `qidc`.
* [inferred] With a bit-packed GPU kernel at 1e11 to 1e12 raw cell-updates/s (figures for similar stencils in the
  literature, none for sandpiles), useful throughput is about 4e8 to 1e10 topplings/s, i.e. 6 to 190 cores of the
  serial solver. Not a clear win at these widths. Whether the ratio improves with W is the open measurement.
* The measurement code lived in session scratch and is not committed yet.

## 4. Cost model inputs

* Serial solver: about 6.5e7 topplings/s per core [measured, L14]. T is about 0.06 to 0.074 x (W+1) x quarter cells
  with the corrected seed [measured to 33600], so about W^3; the constant moves by about 20% between widths.
* [extrapolated] Core-hours per width at that rate: 47,000 about 13; 67,200 about 38; 94,200 about 103; 141,000 about 350.
* Prices seen 2026-12-14 (sources in the session report, not rechecked here): spot CPU with 32 vCPU and 256 GB at
  $0.40 to $0.64 per hour, i.e. about $0.025 per physical-core-hour; A100 80 GB $0.87 to $1.19; H100 about $2;
  H200 $3.30 to $3.60. RunPod and Hyperstack stop at a zero prepaid balance; AWS and GCP have no enforced cap on compute.
* [extrapolated] Phase 1 (three widths) is about 150 core-hours, under $10 of compute.
* Published record found: 16384 x 16384 (March 2026). No published GPU sandpile throughput or sweep counts.

## 5. The self-similarity test (L28 K7, unit eps) [inferred; to be pre-registered]

* A substitution with inflation eps replaces each letter by a block of about 471 consecutive increments of c(W). Two
  base positions with the same local context must then give identical blocks near 471 x their positions. This needs
  runs of consecutive widths (two blocks or more, so 1,000 to 2,000 widths), not isolated pairs (W, 471 W).
* With a base of 200 or more the window sits near W = 94,000 to 100,000. From scratch that is 100,000 to 200,000
  core-hours. It is feasible only if a W to W+1 step (L16 Lemma M) is far cheaper than a fresh solve.
* The half-strip route (`lines/L16/hs.c`) needs about 0.34 W^2 cells against 0.375 W^2 for the quarter grid.

### 5.1 Cost of a W to W+1 step [measured 600 to 4800, one thread; scratch copy of `hs.c` with counters]

`hs scan` carries only the previous solution: guess v(x) = max(v_W(x), v_W(x-1)) (Lemma M), legal topplings, certificate.

| W | fresh, `scale` guess from W/2 | scan step, mean (min to max) | topplings per step | step / fresh |
|---|---|---|---|---|
| 600 | 0.18 s | 0.143 s (0.10 to 0.18) | 1.95e7 = 0.085 L^3 | 0.78 |
| 1200 | 2.9 s | 1.13 s (0.43 to 1.56) | 1.51e8 = 0.085 L^3 | 0.39 |
| 2400 | 39 s | 11.1 s (4.6 to 16.6) | 1.22e9 = 0.087 L^3 | 0.28 |
| 4800 | 291 s | 107.5 s (42 to 161) | 9.44e9 = 0.085 L^3 | 0.37 |

* A step costs 0.0857 W^3.000 topplings (se of the exponent 0.007). All 1,290 c values produced match the tables.
* Why there is no saving: the toppling count is sum v(W+1) minus sum of the guess, whatever the solver. sum v =
  0.0350 L^4, so it grows by 0.140 L^3 per width, and the shifted guess recovers only 0.054 L^3 of that. Linear
  extrapolation from two widths leaves a signed residual of 0.02 to 0.08 L^3.
* [extrapolated] At W = 94,000 a step is 7.1e13 topplings, 140 to 415 CPU-hours, against about 100 for a fresh
  quarter-grid solve with the L14 seed. 1,000 consecutive widths cost at least 100,000 core-hours either way.
* `hs.c` limits: 17 to 21 B/cell with no mirror symmetry; int32 cell indices overflow near W = 53,500; int32 v
  overflows near W = 92,680.
* **Consequence.** The contiguous-window test costs thousands of dollars at a base of 200 and several hundred at a
  base of 100. The gate of sec. 1 fails on cost. Recommendation to the owner: shelve it and record the unit-eps class
  as untestable at reasonable cost with present methods.

## 6. Exploratory checks on the c(W) word [post hoc, not pre-registered; files in `prior/`]

Question: is a substitution with inflation in K = Q(tau) plausible enough to pay for the window test of sec. 5?

* **Arithmetic [PARI, bnfcertify].** K has one real place, discriminant -431, class number 1, unit rank 1.
  eps = 470.9172 has minimal polynomial x^3 - 471 x^2 + 39 x - 1 and conjugate modulus 0.0461.
  * O_K has 909 Pisot integers below 3000 and **30 below 100**, none of them a unit. The smallest is 2 tau + 1 =
    4.4296 (norm 4). 25 of the 30 are units outside the primes above 2 and 7.
  * tau and lambda are ratios of Pisot integers: 7.5959 = tau (2 tau + 1), 13.0255 = lambda pi_7 with pi_7 = 25.051.
  * No earlier line tested non-unit Pisot inflation factors: L31 RECURSION 3.5 covered lambda, mu, tau and their
    inverses, 2 tau and the powers of eps; L28 K7 covered tau, 1/lambda and eps.
* **Factor complexity [measured, W in 200..3800].** p(n) for u: 5, 11, 19, 31, 47, 65, 87, 119 at n = 2, 4, ..., 16
  (trustworthy to n of about 12). A quadratic fits (rms 1.2), a line does not (rms 8.7). Polygon codings of the
  (h, beta) torus rotation behave the same way; Tribonacci and a substitution with inflation 2 tau + 1 stay linear.
* **Repetition [measured].** The longest repeated factor of u has length 142 (at W = 848 and 1234). Only 3.8% of
  factors of length 100 recur, and none of length 200. Polygon torus nulls recur more (63% at length 100), the
  substitution words almost always.
* **Dilation scan [measured].** For s from 1.2 to 700: do two base positions with the same local context give the
  same block near s times their position? No signal at any Pisot integer of K, at 1/lambda or at 1/lambda^2. The
  calibration substitutions give z-scores of +44 to +118 at their inflation factors.
  * Power: a substitution with inflation up to about 40 and letters fixed by a context of radius up to 6 would be
    unmissable; from 45 to 135 only a strong exact effect would show; above about 210 nothing would.
  * The peaks u does have sit at Moebius images of h, (a + b h)/(3 - 4 h), and at odd integers. Rotation nulls show
    the same peaks. That is the known rotation-plus-parity structure, not self-similarity.
* **At eps.** The seven level-1 slots in W <= 3800 share no long block beyond chance (longest common factor 59 for
  same-letter pairs, 62 for different-letter pairs, 65.5 for random controls). Only an exact few-letter block
  substitution acting on u itself would have shown.
* **Reading [inferred].** u looks like a coding of the rotation by h with parity plus defects that do not recur. The
  prior for a substitution with a small inflation factor in K is down sharply. For eps it is unchanged: these data
  cannot see it. A substitution on a large alphabet could also mimic quadratic complexity at n <= 16.
* **The increment of 2 at W = 3119 is real [measured, certified by `hs.c`].** c(3117..3120) = 2124, 2124, 2126, 2126
  from fresh solves seeded from W = 1200 and again from W = 2400 with the unmodified repo binary, and from scan steps
  seeded at 3116; solutions byte-identical across routes; a separately written admissibility-plus-burning checker
  passes all four. c never takes the value 2125. So "increments are 0 or 1" (L16 NOTES sec. 5, true on 1..3000) fails
  at 3119, and `lines/L16/build_table.py` line 38, which asserts it, aborts on this pair. For the orchestrator: check
  any argument that assumes u(W) is in {0, 1}.

## 7. Cloud account and spend cap [read on vendor pages 2026-12-14 unless marked]

No session holds a cloud credential. The owner launches from a template written here; the
instance uses a role limited to its own bucket and terminates itself. (This replaces decision
Q4; the owner agreed in Q31.) [decided]

Capping, AWS:

- Accounts made through the new sign-up flow ("Sign up for AWS (new)", September 2026, still
  rolling out) organise resources into projects. On the Paid plan a project can carry a monthly
  spend limit (minimum $20). At the limit AWS pauses the project and stops its resources; data is
  kept 90 days. Source: docs.aws.amazon.com/accounts/latest/reference/create-spend-limit.html
- The managed policy on those accounts denies Spot on both plans. Spot needs "advanced
  features", and activating them removes the spend limit and cannot be reversed. So the choice
  is capped On-Demand or uncapped Spot.
  Source: .../accounts/latest/reference/scps-and-rcps-for-projects.html, activate-advanced-features.html
- Not documented: how quickly the pause follows the limit, whether overshoot is billed, and
  whether the limit counts usage before or after credits.
- Free plan: never charged, closes when the $100 to $200 of credits run out or after 6 months.
  Whether it can launch a 64 GB instance is not verified on a primary page; forum reports say no.
- Classic accounts have no enforced cap. Budgets data refreshes about three times a day.
- Region is assigned by country (us-east-2 for a US address).
- Default quotas: 5 vCPUs On-Demand standard, 5 vCPUs Spot standard, per region. A 2xlarge
  needs 8, a 4xlarge 16. Approval time for a new account is not documented.

Prices, us-east-2 On-Demand, AWS price list published 2026-12-11:

| instance | vCPU / GB | $/h | 110 h |
|---|---|---|---|
| r7i.2xlarge | 8 / 64 | 0.5292 | $58 |
| r7i.4xlarge | 16 / 128 | 1.0584 | $116 |
| r8g.2xlarge (ARM) | 8 / 64 | 0.4713 | $52 |
| r6a.2xlarge | 8 / 64 | 0.4536 | $50 |

gp3 disk $0.08 per GB-month (250 GB for 110 h is about $3). Spot for the same shapes was
$0.15 to $0.21/h (64 GB) and $0.30 to $0.46/h (128 GB) on a third-party tracker the same day.

Prepaid alternative: Runpod CPU pods, 8 vCPU / 64 GB at $0.44/h, 16 / 128 at $0.88/h. Balance
is prepaid, billed every 5 minutes, pods stop at $0. A pod without a network volume loses its
data at that point.

Consequence for phase 1 [extrapolated]: the earlier figure of $20 to $35 assumed Spot. Under a
spend limit the run is On-Demand: about $55 to $65 on a 64 GB instance for about 110 h, before
the $100 sign-up credit. Memory on 64 GB: 94,200 (about 36 GB) and 47,000 (about 9 GB) run
together, then 67,200 (about 19 GB) takes the freed core. The seed for 94,200 (about 33 GB in the
Python builder) must be built before the solves start.

## 8. Independent verifier (referee RV1) [reported by the referee; F1 re-checked here on a small grid]

Report `docs/referee_V1.md`, code `lines/L34/verifier/`, commit cb471e2 on `claude/referee-v1-verifier`. The referee
did not read any solver source.

- `verify W H V.int64 E` checks 0 <= e <= 3, e = Lap V, and recurrence. V is streamed; peak memory 1.09 bytes per
  quarter cell at 9600 x 14400, 1.8 s.
- 95,940 test cases, 0 failures; 25 of 25 mutants of the verifier caught; 1,500 small qid34 runs, 0 disagreements.
- 4800 x 7200 and 9600 x 14400: qid34 VERIFIED and verifier PASS; the 4800 identity equals the stored one.
  19200 x 28800 was still running when the report was written.
- F1: (V, E) does not determine H (H and H-1 share the quarter when the middle is a band of 2s). Result records
  must carry W and H. Other corrections to the specification are in the addendum of `VERIFIER_SPEC.md`.
- The orchestrator reran the referee's test suite from a clean copy with 0 failures.
