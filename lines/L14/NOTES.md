# L14: continuum-seeded exact generator

Branch `claude/line-L14-generator`. Labels: **[proved]** (argument given or cited), **[certified]** (burning-test PASS on
Lap of an integer U, i.e. an exact identity), **[measured]** (exact arithmetic on verified data, no claim beyond the
widths named), **[conjecture]**.

## SUMMARY (read this first)

* **Evaluator.** `ueval.py` + `fill.py` evaluate V = L^2 u*((x+1)/L, (y+1)/L), L = W + 1, on every cell of the quarter.
  * They use L6's construction (vdfull) for Ford pieces, seam gaps, wall trees and the band.
  * New here: **LPS's recursive Apollonian fill of every acute gap** (P, Y, both wall families), down to hexagons of
    W/1200 cells (about 370k gaps, 0 solve failures).
  * Deeper seam gaps (Farey depth 6), and wall trees refined adaptively until each wall gap is < 1e-3.
  * Coverage is the whole quarter except 3-9 corner cells. Those get the band value x(x - L), which is a proved lower
    bound of U*.
* **Error U_exact - V** [measured, W = 4800, 9600, 12000, 14400, 16800, 19200]:
  * **V <= U_exact on every cell at every width tested** (integer min of U - floor(V) is 0). The continuum potential is
    a lower bound, so **margin 0 works**.
  * E = U - V is a smooth positive tent of size O(L). Its mean E/L is 0.126, 0.081, 0.094, 0.089, 0.099, 0.117 and its
    max is about 0.2-0.28.
  * E is zero on the band (exact) and on the walls, and rises about 1.5 per cell from each wall. In P_0 it is exactly
    the P_0 vertex offset, E = delta (hL - y').
  * delta is lattice rounding: it is erratic in W (1.11 at 4800, 0.53 at 9600), like the cap offset. So **E/L does not
    converge in W**, and it is not removable by a correction learned at other widths.
* **Seeded solver.** U0 = floor(V) - margin, no margin on the band rows, run by `qidc.c` (L1's qid plus checkpoints).
  * Every run PASSES at margin 0 and is identical cell for cell to L1's identity.
  * Topplings vs L1 (all tries): 2.0x fewer at 4800, 5.3x at 9600, 2.9x at 16800.
  * Wall time: 2.3x faster at 16800, including about 6 min of evaluator time.
  * Best simple correction: + 0.6 x (pointwise minimum of E/L over the other widths) x L, with margin 0.02 L.
    * Leave-one-out over 5 widths, it never overshoots: worst residual -0.0154 L, at 9600.
    * At 16800 it cuts the topplings by a further 1.37x (4.0x vs L1 in total) and PASSES.
* **New identities** [certified]: W = 19200 (cap 13084, beta 0.188870), W = 24000 (cap 16355, beta 0.188888) ,
  W = 28800 (cap 19625, beta 0.188934) and W = 33600 (cap 22896, beta 0.188908), at H = 1.5 W. 24000 and 28800 used the corrected seed, which did not overshoot
  (max(U0 - U) = 0 at 28800): mean odometer 0.060 L and 0.061 L.
  * All four caps equal the pre-registered predictions (`PREDICTIONS.md`; 24000, 28800, 33600 are the clean ones).
    cap - h(W+1) = +0.50, +0.79, +0.09, +0.38, inside L1's band [-0.12, 0.93]. (beta_model - beta)(W+1) = +1.32, +1.23,
    +0.13, +1.04 cells, inside L1's [-0.3, 1.8]. At 33600 the crease row (6346) was also pre-registered, and it hit the
    narrow three-width prediction. No drift: consistent with the proved h and beta, and not a new test of them at this
    precision.
* **Verdict on "how far can the grid come from the equations".**
  * The continuum solution is a safe seed with zero margin, worth a constant factor of about 3 (up to about 4 with the
    correction) over doubling.
  * It does not make the exact grid "computable from the equations". What separates them is an O(L) lattice term with an
    erratic amplitude. It is fixed by where each piece's lattice pattern lands, i.e. by the same rounding that makes the
    cap offset noisy.
  * The leading-order effect is the P_0 vertex offset delta_W. The seed would become O(1)-accurate only if one could
    predict delta_W, and the per-piece offsets that follow from it, before solving.

## 1. Evaluator (`ueval.py`, `fill.py`)

* Pieces: l10core (L10) for the seam Ford pieces P_c, Y_c, their contacts and S(c), at any c <= 0 through the corner
  self-similarity. L6's exact-branch wall solver (`wallexact.py`, run here with nx = 201; same roots as nx = 4001 to 1e-13
  on a depth-5 test) for both wall Ford families.
* Domains (as vdfull, L6 NOTES sec. 15):
  * contact-chain polygons for Ford pieces at Farey depth <= 6 (chains of 4 contacts);
  * the integer pieces, closed through their wall contacts and wall touch (P_0 also through the band corner (0, h));
  * seam-gap polygons at depth 6 with min(P_a, P_b, Y_a, Y_b);
  * wall pieces as (touch, contact, contact) triangles;
  * wall gaps (touch, contact, touch) with min of the two pieces;
  * band x(x - L) on eta >= h.
* **Acute-gap fill (new).** Every Farey contact triangle (P side, Y side to depth 10; each wall tree triple) is filled by
  LPS's recursion:
  * child Hessian = inner Soddy circle of the three Hessian circles (centre (a - b, 2c), radius a + b - 2, so P_{p/k} is
    the Ford circle (1/k^2, 2p/k; 1/k^2));
  * child affine part = the root of gap(child, outer_i) = 0, i = 1..3. Parametrised by its contact z0 with outer_0, the
    gradient conditions make the other contacts affine in z0, and the two value conditions are two conics. All 4 roots
    come from the resultant quartic plus Newton. **Exactly one root had all three contacts in the hexagon, in every one of
    the about 370k solves.** The solve is done in a local frame (centroid origin, outer_0's tangent plane removed) so the
    root test is not lost to cancellation.
  * hexagon Z = conv(contacts, apexes); apex_i = intersection of piece i's tangent lines; tangent of i at its contact with j
    at angle arg(C_j - C_i)/2 (LPS Thm 5.5). Agrees with L10 Theorem 5's closed form to 1e-14 on 8 test triples.
  * Rasterisation per hexagon: the outer triangle (x_ij, apex_i, x_ik) gets piece i, the contact triangle gets the child,
    and the sub-hexagons override recursively. An unrefined leaf's contact triangle gets min(3 outer pieces), with
    overshoot about 0.09 d^2 cells for a d-cell leaf.
* Value on a cell = min over the domains containing it.
* Cost: the base (wall trees) about 70 s, cached. Fills about 70-135 s on 4 processes, rasterisation about 230 s, at
  every W (the fill threshold scales with W).
* Defects found while building, recorded because they matter for any seed of this type [measured]:
  * Depth-3 seam gaps (L6's choice) overshoot U by 0.17 L (4800) and 0.58 L (9600): min(P_a, P_b, Y_a, Y_b) is far above
    the deeper Ford pieces. Depth 6 removes it.
  * Painting min(outer pieces, child) over the whole hexagon undercuts by up to 2 L: the child extends past its patch.
    The outer-triangle rule removes it.
  * Fixed wall depth 4: the wall gaps overshoot by 2.3e-6 L^2 (54 cells at 4800, 223 at 9600, growing like L^2). Adaptive
    wall depth removes it.

## 2. Error distribution (`errdist.py`, `results/errdist_*.json`, `results/errdist_table.md`)

(U_exact - V)/L by region: min / mean / max (all widths with the final parameters):

| W | all cells | band | P_0..P_-n | Ford P | P fills | wall pieces | wall fills | wall gaps |
|---|---|---|---|---|---|---|---|---|
| 4800 | 0 / 0.126 / 0.278 | 0 | 0 / 0.138 / 0.257 | 0.001 / 0.246 / 0.278 | 0 / 0.233 / 0.278 | 0 / 0.053 / 0.157 | 0 / 0.100 / 0.267 | 0 / 0.001 / 0.002 |
| 9600 | 0 / 0.081 / 0.223 | 0 | 0 / 0.071 / 0.207 | 0.001 / 0.174 / 0.219 | 0 / 0.147 / 0.219 | 0 / 0.041 / 0.126 | 0 / 0.063 / 0.220 | 0 / 0.000 / 0.002 |
| 12000 | 0 / 0.094 / 0.199 | 0 | 0 / 0.107 / 0.171 | 0 / 0.170 / 0.199 | 0 / 0.162 / 0.198 | 0 / 0.043 / 0.126 | 0 / 0.081 / 0.191 | 0 / 0.000 / 0.002 |
| 14400 | 0 / 0.089 / 0.241 | 0 | 0 / 0.088 / 0.240 | 0 / 0.187 / 0.221 | 0 / 0.168 / 0.221 | 0 / 0.039 / 0.136 | 0 / 0.068 / 0.210 | 0 / 0.000 / 0.002 |
| 16800 | 0 / 0.099 / 0.227 | 0 | 0 / 0.099 / 0.221 | 0 / 0.189 / 0.225 | 0 / 0.169 / 0.225 | 0 / 0.053 / 0.141 | 0 / 0.082 / 0.218 | 0 / 0.000 / 0.002 |
| 19200 | mean 0.117 (from the solver's odometer) | | | | | | | |

Area fractions of the quarter: band 0.091, integer pieces 0.33, Ford 0.06, seam fills 0.13, wall pieces 0.12, wall
fills 0.26. Full per-kind table in `results/errdist_table.md`.

Structure of E [measured]:
* E >= 0 everywhere: the lattice potential is above the continuum one. No region is a guess-error hot spot. The error is
  a global tent, not dominated by any one region; the large-E area is the centre of the cap (Ford pieces and seam fills,
  E/L about 0.2).
* Near each wall, E grows linearly with distance from the wall at about 1.4-1.5 lattice units per cell (4800). The slope
  is lower near the band corner.
* In P_0 (above the band): E = delta (hL - y') + O(1). delta = 1.11 at 4800 and 0.53 at 9600, i.e. the lattice P_0 vertex
  sits at hL + delta. With L1's convention that vertex is cap +- 0.5, so delta is set by the cap's rounding residual.
* E/L across W is non-monotone (0.126, 0.081, 0.094, 0.089, 0.099, 0.117). 9600 is pointwise below 4800 almost
  everywhere. This is the erratic-amplitude picture, not a 1/W expansion.
* Tried and rejected as global fits on 4800:
  * an eta-shift E = a(-L u_eta) (residual std 0.10 L);
  * eta + xi shifts plus a constant (residual std 0.078 L).
  E is piecewise affine with per-piece offsets, not a smooth shift of u*.

### 2.1 Corrections

* Constant or uniform shift: useless. E is 0 on the band and the walls, and the band alone is 9% of the area.
* Envelope correction: corr = s x min_{other widths} E_W/L (resampled on a 300 x 450 continuum grid, bilinear).
  Leave-one-out over 5 widths, residual mean / min in units of L:

| target | s = 0.5 | s = 0.6 | s = 0.8 |
|---|---|---|---|
| 4800 | 0.088 / 0.000 | 0.081 / 0.000 | 0.066 / 0.000 |
| 9600 | 0.042 / -0.016 | 0.034 / -0.015 | 0.018 / -0.014 |
| 12000 | 0.055 / 0.000 | 0.047 / 0.000 | 0.031 / -0.014 |
| 14400 | 0.051 / 0.000 | 0.043 / -0.001 | 0.028 / -0.007 |
| 16800 | 0.062 / 0.000 | 0.055 / 0.000 | 0.040 / 0.000 |

  Chosen rule: s = 0.6 with margin 0.02 L (30% above the worst leave-one-out overshoot). For new widths the envelope is
  over all 5 (`results/env5.npy`, built by `make_env5.py`). Provenance: the 12000-16800 inputs come from the final
  evaluator; the 4800 and 9600 inputs come from the earlier depth-6 run with fixed depth-4 wall trees, which undershoots
  in some wall gaps (E/L down to -0.011 and -0.022). So env5 is lower (safer) there than a rebuild from the final
  evaluator would be. Rerunning that recipe reproduces the committed file to 1e-9. Mean cost about 0.05-0.07 L vs 0.08-0.13 L plain, i.e. a 1.3-1.8x gain, at a small
  risk of overshoot. Overshoot is detected only at the end, and costs the run.
* Per-piece affine corrections fitted on the target itself would remove most of E. But they need the answer:
  delta_W is not known before the solve. L1 found the cap noise is not a Beatty sequence (+-0.55 cells), so delta_W
  cannot be predicted to better than about 1 cell.

## 3. Solver changes (`qidc.c`)

Copy of lines/L1/qid.c (L1's file unchanged) with:
* checkpoint of (h, odometer, topplings) every QID_CKPT_SEC seconds (checked every 2^26 pops; write tmp, fsync, rename),
  and resume from it. By the abelian property, any intermediate state of a legal toppling sequence leads to the same
  final configuration and odometer. Test at 4800: a run killed at 2e8 topplings and resumed gives a configuration and U
  identical to the uninterrupted run.
* the odometer is always kept; U = U0 + odometer is written even on failure (then it is an upper bound of U*), and on
  failure the unburnt mask is written;
* U0 is freed after the Laplacian and re-read in chunks to write U. Peak is about 16 bytes/cell (h, stack, odometer, then
  burning arrays), so 33600 x 50400 (4.2e8 quarter cells) fits in 15 GB.
* An attempted "local repair after overshoot" idea does not work [measured, 4800]: a 50 x 50 bump of +200 above U* raised
  U_f above U* on 2.7M cells (the whole cap), and left negative cells. Overshoots are not local; margins must be safe.

### 3.1 Two-sided correction: peeling (after FL sec. 4 and L16's Lemma P; orchestrator's literature note)

* **[proved]** After stabilisation, U = U0 + odometer is admissible (Lap U <= 3, 0 off the grid), hence U >= U*, because
  U* is the least admissible function. Take A = the cells left unburnt by the burning test. The burning rule says p burns
  iff #unburnt neighbours <= c(p), so every p in A has deg_A(p) >= c(p) + 1.
  * Then U - 1_A is admissible (on A: c + 4 - deg_A <= 3; elsewhere c only drops), hence still >= U*.
  * Iterating "untopple A, burn again" terminates with U = U*. Each pass lowers max(U - U*) by >= 1, because the set
    {U - U* = max} is removable (Lemma P's (=>) argument), so the passes are <= max(U0 - U*)+.
  * The final burning PASS is the certificate, exactly as before. The seed no longer has to be a lower bound.
* `qidc.c` with `QID_PEEL=N` (max passes). Tests at 4800, all identical to L1's identity:
  * uniform +50 overshoot: 0 topplings, 50 passes, 4 s;
  * the local +200 bump that plain toppling could not repair: 200 passes, 55 s.
* `QID_PEEL_K=k` (lower by k, then re-topple) is implemented but useless in practice: on the bump test it still took
  200 passes. The re-toppling lifts A back up to U - 1_A.
* Cost model [measured]: undershoot volume (topplings) + (max overshoot) x (one burning pass, about one toppling per cell).
  The peel cost is set by the maximum overshoot, not its volume, so it behaves like a margin that adapts to the run.
  9600 (leave-one-out envelope of the other 4 widths, margin 0):

| correction | topplings | peel passes | solver time | vs plain V (2.70e10, 262 s) |
|---|---|---|---|---|
| 0.8 x env | 7.8e9 + 1.9e9 untopplings | 122 | 137 s | 1.9x faster |
| 1.0 x env | 6.0e9 | 354 | 242 s | 1.1x |

  19200 (0.8 x env5, out of sample: env5 contains no 19200; margin 0): overshoot max 21 cells, so 21 peel passes.
  1.54e11 topplings + 1.0e9 untopplings, 2570 s (sharing the machine with the 28800 run), vs plain V 3.11e11 / 5357 s.
  2.0x fewer topplings; identical to the margin-0 identity.

  So the best scale stays around 0.6-0.8. The gain of peeling is safety: an overshooting seed costs extra passes
  instead of a lost run.

## 4. Timings (`results/seed_runs.jsonl`, logs in `results/seed_w*.log`)

1 core per solver run. Evaluator = Python seed construction. L1 numbers from lines/L1/results/*.json.

| W | L1 margin, tries | L1 topplings | L1 solver time | seed | margin | topplings | mean odometer | solver wall | evaluator | speedup (topplings) |
|---|---|---|---|---|---|---|---|---|---|---|
| 4800 | 1440, 1 | 1.05e10 | 88 s | V | 0 | 5.22e9 | 604 | 52 s | 304 s | 2.0x |
| 9600 | 2880 fail + 4032, 2 | 1.43e11 | 1371 s | V | 0 | 2.70e10 | 781 | 262 s | 260 s | 5.3x |
| 16800 | 5400, 1 | 5.10e11 | 5884 s | V | 0 | 1.76e11 | 1667 | 2201 s | 346 s | 2.9x |
| 16800 | | | | V + 0.6 env4 (LOO) | 336 | 1.29e11 | 1221 | 1524 s | 376 s | 4.0x |
| 19200 | 6900 fail (8.5e11) + lost retry | > 8.5e11 | > 3.2 h + lost | V | 0 | 3.11e11 | 2250 | 5357 s* | 377 s | > 2.7x |
| 24000 | - | (doubling-seed estimate about 0.29 W mean odometer: about 1.5e12) | - | V + 0.6 env5 | 480 | 3.13e11 | 1449 | 4658 s* | 391 s | about 4.8x (est.) |

\* 19200 and 24000 ran concurrently (2 solver processes sharing memory bandwidth). The 19200 rate was 5.8e7
topplings/s vs about 8.5e7 alone.

Topplings are the machine-independent measure. The evaluator's fixed cost (about 5-6 min) dominates at small W.

## 5. New identities (`data/*.q.2bit.xz`, L1's format: quarter, 2-bit packed, xz)

| W x H | cap | cap - h(W+1) | beta_crease | (beta_model - beta)(W+1) | exact P0/Y0 contact | file |
|---|---|---|---|---|---|---|
| 19200 x 28800 | 13084 (pred. 13084) | +0.50 | 0.188870 | +1.32 | yes, gap 2.7e-7 lattice, S_lattice(0) = (9599.5, 3625.5) | 2.4 MB |
| 24000 x 36000 | 16355 (pred. 16355) | +0.79 | 0.188888 | +1.23 | yes, gap -5.0e-7 lattice, S_lattice(0) = (11999.5, 4532.5) | 3.5 MB |
| 28800 x 43200 | 19625 (pred. 19625) | +0.09 | 0.188934 | +0.13 | yes, gap -3.5e-8 lattice, S_lattice(0) = (14398.5, 5440.5) | 4.7 MB |
| 33600 x 50400 | 22896 (pred. 22896) | +0.38 | 0.188908 | +1.04 (y = 6346, pred. 6346) | yes, gap -8.3e-7 lattice, S_lattice(0) = (16799.5, 6346.5) | `data/w33600_h50400.q.2bit.xz.part00` + `.part01` (6.1 MB, 2 parts) |

* Model values: h = 0.681397, beta = 0.188939. L1's bands: cap offset [-0.12, 0.93]; beta offset [-0.3, 1.8].
* 19200 and 24000 independently re-verified from the stored file: exact U by quarter Poisson + rint (Lap U == e checked exactly),
  then L1's unmodified `qid` on U0 = U: burning test PASS, identical output.
* 28800 (quarter Poisson does not fit in memory there): the solver's U satisfies lap_quarter(U) == stored file exactly, and
  L1's unmodified `qid` (fresh build) on U0 = U does 0 topplings, burning test PASS, output identical to the stored file.
  sha256 bd4a4972...baec4ec76 (full hash in `results/seed_runs.jsonl`), 4,670,364 bytes.
* 28800 run: corrected seed (0.6 env5, margin 576 = 0.02 L), 5.44e11 topplings, solver 8126 s wall alone, seed build 418 s.
  `seed.py` was OOM-killed afterwards inside L1's `measure()` (about 14 GB peak at this size). The measurement was redone
  with `measure_lean.py` (10.7 GB, 162 s): same cells and same least-squares problems, solved by chunked QR.
  * Check vs L1's measure.py at 9600 and 16800 [measured]: cap, crease rows, beta_crease, S(0), beta_fit and the P0/Y0
    fits agree to about 1e-15 (all fields at 9600).
  * At 16800 the S(-1), S(-2) pairings differ: several P1/Y1 (P2/Y2) components fit their pieces exactly
    (|gap| about 1e-8 lattice), and L1's "smallest |gap|" rule picks among them by rounding. So S(-1), S(-2) from either
    script locate *a* contact, not a canonical one. Only the n = 0 quantities are quoted above.
* 33600 [certified by qidc's burning test]: corrected seed (0.6 env5, margin 672 = 0.02 L), no overshoot
  (max(U0 - U) = 0). 1.056e12 topplings, 16378 s solver wall alone, seed build 426 s (peak 7.5 GB); solver peak 9.4 GB.
  The .q.2bit.xz is 6,128,536 B > 5 MB, so it is in the repo as two parts, `data/w33600_h50400.q.2bit.xz.part00` and
  `.part01` (reassembly and `sha256sum -c` in `data/README.md`). `results/w33600_summary.json` has its sha256
  (b3723c01...c721f6f8), the sha256 of the raw quarter, value counts and sum. The xz round-trips to the solver output.
  Independent rerun [certified by L1's unmodified `qid`]: same seed recipe from scratch, L1's `qid` (freshly compiled) as
  the solver, tag `_l1qid` in `seed_runs.jsonl`. Burning test PASS, 1055973474302 topplings (identical count), 15964 s
  solver wall, cpu 15794 s. `--compare` against the stored .q.2bit.xz: cell-for-cell True. Its raw output is
  byte-identical to the first run's (sha256 a0674f48...41b31a8b both). cap 22896, y = 6346, same measure values.
  A third, independent rerun by the orchestrator (clean copy at 539e88c, qidc) was byte-identical too. The parts
  were committed by the orchestrator at 73bfff6; their concatenation has sha256 b3723c01...c721f6f8 (checked here).
* 28800: the centre column again has a long non-P0 dyy = 1 segment (rows 5441-7677); beta_crease equals S_eta(0).
* 19200: the centre column has a long non-P0 dyy = 1 segment between the contact (row 3625) and the P0 run (from row 8221),
  as L1 saw at 14400. beta_crease equals the exact contact S_eta(0) here.

## 7. The generator: guarantees and cost curve

**What is guaranteed [proved].** The output of `seed.py` + `qidc.c` with peeling (`QID_PEEL` > 0) is the identity of the
W x H sandpile group whenever the run ends with "VERIFIED IDENTITY", for ANY integer seed U0.
* The final configuration is Lap(U) for an integer U that is 0 off the grid, hence equivalent to 0 in the group; the
  burning test certifies it recurrent; the recurrent element equivalent to 0 is the identity.
* This holds whatever U0 is; the seed affects only the running time.
* With peeling, every run terminates with a PASS: toppling makes U admissible (U >= U*), and each peel pass lowers
  max(U - U*) by >= 1 while keeping U admissible (sec. 3.1). So the seed need not be a lower bound, no margin is needed,
  and no run is ever lost to an overshoot.
* Cost bound: topplings <= sum(U* - U0)+ (the undershoot), plus at most max(U0 - U*)+ peel passes of about one toppling
  per cell each.
* 33600, first try: the seed builder was OOM-killed (about 14 GB) while rasterising the big polygon pieces, whose
  bbox-sized float64 temporaries span most of the quarter. Those polygons are now rasterised in 512-row strips
  (`ueval.rasterize`; V and K bit-identical to the old code at 4800). Seed-builder peak at 33600: 7.5 GB.
* Memory is the limit on board size: about 21 B per quarter cell, plus the Python seed builder (about 10 B/cell).
  15 GB allows about 33600 x 50400. L1's measure.py needs about 14 GB at 28800 and was OOM-killed there;
  `measure_lean.py` needs 10.7 GB.

**Cost curve [measured]** (1 core; seed = evaluator V plus correction; topplings are machine-independent):

| W | quarter cells | L1 doubling (topplings, all tries) | V seed, margin 0 | V + 0.6 env, margin 0.02 L | V + 0.8 env + peeling | seed build |
|---|---|---|---|---|---|---|
| 4800 | 8.6e6 | 1.05e10 | 5.2e9 | - | - | 304 s |
| 9600 | 3.5e7 | 1.43e11 | 2.70e10 | - | 9.7e9 (incl. 1.9e9 peel; 137 s) | 260 s |
| 16800 | 1.06e8 | 5.10e11 | 1.76e11 | 1.29e11 (LOO) | - | 346 s |
| 19200 | 1.38e8 | > 8.5e11 (failed try only) | 3.11e11 | - | 1.55e11 (2570 s, shared) | 345 s |
| 24000 | 2.16e8 | - | - | 3.13e11 | - | 391 s |
| 28800 | 3.11e8 | - | - | 5.44e11 (8126 s alone) | - | 418 s |
| 33600 | 4.23e8 | - | - | 1.056e12 (16378 s alone) | - | 426 s |

* Mean odometer / L: 0.126, 0.081, 0.099, 0.117 (plain V); 0.073 (16800, LOO corrected), 0.060 (24000 corrected),
  0.061 (28800 corrected), 0.058 (19200, 0.8 env + peel).
* Corrected runs: 3.13e11 at 24000, 5.44e11 at 28800, 1.056e12 at 33600. Ratios 1.74 and 1.94 vs W^3 ratios 1.73 and
  1.59: 33600 cost more than W^3 (mean odometer 0.074 L vs 0.061 L at 28800). The odometer is the O(L) lattice term,
  whose amplitude is erratic in W (sec. 2), so the per-width constant moves by about +-20%.
* So the cost is about c x L x (quarter cells) = c x W^3 / 4 topplings, with c about 0.06-0.12. For comparison,
  L1's doubling is about 0.25-0.3 W^3/4, and a single pass over the grid is W^2 / 4.
* Measured: 28800 took 2.3 h of solver time alone (6.7e7 topplings/s), 33600 took 4.5 h (6.4e7/s). Peak RAM at 33600:
  9.4 GB solver, 11.8 GB lean measure. [extrapolated] 38400 would need about 12 GB for the solver, and the lean measure would not fit
  in 15 GB without further work.
* The W^3 law is the floor for any seed with an O(L) error, so it holds for every continuum seed. A cheaper generator
  needs the O(L) lattice term (sec. 2) predicted per piece. Nothing in hand predicts it.

## 6. Files

* `ueval.py` evaluator (domains, rasterisation); `fill.py` LPS recursive fill; `errdist.py` error distribution;
  `table_err.py`; `exactU.py` exact quarter potential from a stored identity; `seed.py` driver; `qidc.c` solver;
  `measure_lean.py` memory-lean L1 measure (check: `results/measure_lean_check.txt`).
* `results/`: `measure_w28800.json`, errdist JSONs and table, `seed_runs.jsonl`, run logs, `env5.npy` (correction field, 300 x 450 float32,
  E/L envelope over 4800..16800).
* `data/`: new verified identities. `PREDICTIONS.md`: cap predictions committed before the runs finished.
* Reproduce: `gcc -O3 -march=native -o qidc qidc.c`; `L14_QIDC=./qidc python3 seed.py 19200 --margin 0 --save data`.
  Uses lines/L6/ustar (wall solver, l10core) and lines/L1 (qpipe, measure) read-only.
