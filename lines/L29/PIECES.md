# L29: the exact grid from piece-level equations

Branch `claude/line-L29-pieces`. Labels: **[proved]** (argument given here), **[cert]** (exact integer computation,
every cell compared with a verified identity), **[measured]**, **[conjecture]**.

Conventions as L1/L15: quarter = rows 0..Hq-1, cols 0..Wq-1 of the W x H grid, reflection-symmetric, sink outside;
X = col + 1, Y = row + 1, L = W + 1; Lap U(p) = sum of the 4 neighbours - 4 U(p) (sink = 0); U* is the least integer
function with Lap U <= 3 ("admissible"), and e = Lap U* is the identity.

## SUMMARY (milestone 1)

Status after referee_24 (R23):
* **Proved (sec. 1):**
  - The piece-level system (versions = quadratic + LPS pattern with free integer constant on a domain, plus free
    cells) has a unique least admissible solution theta*. Hypotheses: domains nonempty, A nonempty.
  - The Kleene iteration from any lower bound reaches theta*, with Jacobi or asynchronous safe updates.
  - theta* is the identity iff a checkable criterion holds (Theorem 3).
  - Every component of {F_v < U*} reaches the sink (Lemma 6).
  - The Dhar peel takes any admissible grid to U* (Lemma 7).
  - The least solution is unique (Corollary 5), so integer data are outputs of least action, not inputs.
* **[cert] W = 600, no identity data consumed at solve time (settings tuned on earlier identities; sec. 3f):** continuum map + patterns from LPS's construction + the proved start
  u_R + a fixed rule (K = 3, delta = 3, block = 32). The pre-peel least solution is the identity on every cell. The only
  identity-informed input is L14's continuum constants.
* **[cert] W = 600:** domains from the continuum, K = 2, delta = 3. The least solution, from the proved bound u_R, is
  the identity on every cell, and all 29 sub-patches come out with exact (beta, gamma). Reproduced from a clean copy.
  K and delta were chosen with U* in view.
* **[cert] W = 4800:** blocks of 32, K = 2.5, delta = 3, start V (checked below U* cellwise).
  - The pre-peel least solution is wrong on 51127 cells (0.59%), by at most +10.
  - 471/563 sub-patches (97.7% of sub-patch cells) come out exactly.
  - Inputs tuned on identity data: K, delta, block, the continuum parameters, and the pattern catalogue (taken from
    another width's identity works equally well).
  - The exact final grid after the peel is not evidence about the pieces (sec. 1b).
* **[measured]:** the slope offsets beta - L grad q have a W-stable bulk (99% <= 2.3) and a growing maximum (sec. 3).
  About 35% of cells at 4800 stay cell-level: residue 21%, small pieces 10%, bands 4%.
* **Failures [cert]:**
  - min-of-pieces needs cell-precise domains (dilation certificate);
  - envelope hooks cannot decide c (sec. 3b);
  - L31's generated versions miss split sub-patches and one top-wall family (sec. 3d).
* **Downward locality [cert]:** a ladder level whose P_k, Y_k touch at the rung determines everything below it by one
  local fill (600: k = 0, 1; 3001: k = 0, 1, 3). The rung gap otherwise scales with the level (sec. 3b).

## 1. The system and what is proved about it

**Data.** A *version* v is an integer function F_v on Z^2 (in practice: quadratic + LPS periodic pattern of one
Hessian A, any lattice translate t of the pattern, any integer linear part m) with a *domain* D_v (a set of cells)
and ONE integer unknown k_v (its constant). A set R of *free cells* carries one integer unknown g_p each. Every cell is
covered by some domain or by R. Parameters theta = (k, g); the generated function is

    G_theta(p) = min( { k_v + F_v(p) : p in D_v }  U  { g_p : p in R } ).

theta is *admissible* if G_theta is (Lap G_theta <= 3 everywhere, sink = 0). Sub-patches, kink lines and sub-patch
splits are not separate unknowns: several versions of one piece share a domain and the min decides where each holds.

**Lemma 1 [proved].** G_{theta ^ theta'} = G_theta ^ G_theta' (componentwise min commutes with the min over versions),
and the min of two admissible functions is admissible (at p, if f attains the min, the neighbours of min(f, h) are
<= those of f, so Lap min(f, h)(p) <= Lap f(p)). So the admissible set A is closed under ^.

**Lemma 2 [proved].** theta in A implies G_theta >= U* (least action), hence k_v >= c_v := max_{D_v} (U* - F_v) and
g_p >= U*(p). So A is bounded below. Hypotheses for the least element: (i) every domain D_v is nonempty (otherwise c_v
= -inf and k_v is unbounded below); (ii) A is nonempty. Then A has a least element theta* (take, for each of the
finitely many coordinates, an element of A attaining the coordinate's minimum, and their ^). The code satisfies (i):
`exp_cont.build` skips empty eroded domains, and block groups are nonempty by construction. (ii) is not automatic; in a
run it is witnessed a posteriori by termination (referee_24 sec. 2.1).

**Theorem 3 (exactness criterion) [proved].** Put theta_env = (c, U*|R). Then

    G_{theta*} = U*   <=>   for every cell p not in R:  min_{v : p in D_v} (F_v(p) + c_v) = U*(p),

and in that case theta* = theta_env: every version's constant is k*_v = c_v, the least constant that puts F_v above U*
on its domain. Proof. (<=) G_{theta_env} = U* is admissible, so theta* <= theta_env and G_{theta*} <= U*; Lemma 2
gives >= and theta* >= theta_env. (=>) G_{theta*} = U*, so Lemma 2 gives theta* >= theta_env, hence
G_{theta_env} <= U*; and G_{theta_env} >= U* by the choice of c.
The criterion is evaluated from U* in O(#pairs) operations without solving anything (`psys.criterion`); it is how
domain policies are scanned below. Free cells never violate it, and a version can only fail it on non-free cells.

**Theorem 4 (solving without U*) [proved].** need_theta(p) := ceil((sum_{q~p} G_theta(q) - 3)/4). The map
Phi(theta) = theta v N(theta), N(theta)_p = need_theta(p) on R, N(theta)_v = max_{p in D_v} (need_theta(p) - F_v(p)),
satisfies (a) theta <= theta* => Phi(theta) <= theta*; (b) Phi(theta) = theta <=> theta in A. Hence from any
theta0 <= theta* the iterates increase, stay below theta*, stop after finitely many steps (each non-final step raises a
coordinate by >= 1, all are bounded by theta*), and stop exactly at theta*.
(a): G* := G_{theta*} >= G_theta, so 4 G*(p) >= sum G*(q) - 3 >= sum G_theta(q) - 3, i.e. G*(p) >= need_theta(p); every
term of the min defining G*(p) is >= G*(p). (b): need(p) <= G(p) <=> Lap G(p) <= 3.
A valid start: U* >= u_R, Lap u_R = 3 (reals), u_R = 0 on the sink (U* - u_R is superharmonic and vanishes on the sink),
and theta0 = (max_{D_v} (floor(u_R) - 1 - F_v), floor(u_R) - 1) <= theta_env <= theta*. The continuum V of L14 is also
below U* cellwise at W = 600 and 4800 [cert, referee_24 `vcheck.py`: floor V <= U* on every cell, max(V - U*) = 0, i.e.
tight]. Every `--start V` run now logs `start_max_lb_minus_Ustar`; a positive value would void the claim that the
pre-peel output is theta*.
Asynchronous schedules (lsys2, lsys3, lsys4) [proved]:
* Any update theta <- theta v N' with N' <= N(theta) coordinatewise keeps theta <= theta*, by (a).
* Each such update is monotone and integer, so a run stops.
* It stops only when no cell violates, i.e. Phi(theta) = theta, i.e. theta in A, hence theta = theta*.
* Every kernel update is of this form: need is computed from the current G, which each kernel keeps equal to G_theta.
  This was checked in referee_24 sec. 4.3.
Implementation: `psys.System.solve` (numpy), `lsys.c` (the same Jacobi iteration in C, identical iterates), and
`lsys2.c`, `lsys3.c`, `lsys4.c` (asynchronous, same end point).

**Corollary 5 (no hidden global mode) [proved].** The least solution of the system is unique, and when the
criterion holds it IS the identity. So "the system does not determine the data" cannot occur: two different
admissible data sets can exist, but only one is least, and least action selects it. What can fail is the modelling
(the family does not contain U*), which the criterion detects. In particular the "one global vertical mode tied to
c(W)" of L15 and the +-1-2 sub-patch ambiguity of L18 are not extra information for this system; they are outputs.
They are free only for LOCAL rules (one parent, one cusp), which do not see the global least-action constraint.

**Lemma 6 (undercut sets reach the sink) [proved].** Let F be an integer function with Lap F <= 3 on Z^2 (any
version function). Every 4-connected component C of N_F = {p in grid : F(p) < U*(p)} contains a cell adjacent to the
sink. Proof: otherwise f = F on C, U* elsewhere is admissible (on C its neighbours outside C carry U* <= F; off C its
neighbours in C carry F < U*) and f < U* on C, contradicting minimality.
Consequence: a version's domain must avoid N_F, and N_F is a union of channels running from the piece's boundary to
the sink (the saddle sectors at contacts, continued). A domain one cell too large usually reaches into such a channel.

**Lemma 7 (peel from above) [proved; grid form of L16 Lemma P].** Let G be admissible. Then G = U* iff every cell
burns in Dhar's test on e = Lap G (a cell burns when e(p) >= its number of unburnt neighbours; sink = burnt). If the
unburnt set A is nonempty, G - 1_A is admissible and still >= U*. Proof: G - 1_A is admissible iff deg_A(p) >= e(p) + 1
on A, which is what survival means; if G != U*, A' = {G - U* = max} satisfies it (G - 1_A' = min(G, U* + max - 1)), so
the largest such set is nonempty; and G - 1_A >= U* because G - 1_A is admissible. So repeated peeling from the least
piece solution reaches U* exactly, and its cost (rounds, cells lowered) measures how far the piece system is from
exact. Implementation: `peel.c`.

## 1b. The chain behind "the grid is exact", with hypotheses (for referees)

Setting throughout:
* Finite grid, sink outside, Lap = sum of the 4 neighbours - 4 x centre (sink = 0).
* "Admissible" means integer-valued with Lap <= 3 on every grid cell.
* U* is the least admissible function. It exists:
  - the admissible set is nonempty (the function 0 has Lap 0) and closed under min;
  - it is bounded below by u_R: for G admissible, Lap(G - u_R) <= 0 and G - u_R = 0 on the sink, so G >= u_R by the
    minimum principle;
  - so each coordinate's infimum is an attained integer, and the min of the finitely many attaining functions is the
    least element.

| statement | hypotheses | conclusion | used where |
|---|---|---|---|
| Lemma 2 | G admissible (any G, any origin); for theta*: every D_v nonempty, A nonempty | G >= U*; theta* exists | every run |
| Theorem 4 (a), (b) | the system (versions with domains, free cells, every cell covered); theta <= theta* for (a) | (a) Phi(theta) <= theta*; (b) Phi(theta) = theta iff G_theta admissible | the solvers' stopping rule |
| Theorem 4 (end point) | start theta0 <= theta*; every D_v nonempty; A nonempty; synchronous or asynchronous safe updates | iteration stops, exactly at theta* | identifying the output as THE least solution |
| Lemma 7 | G admissible (G >= U* then follows from Lemma 2); referee_24 sec. 3.2 proves it under G >= U* alone | repeated peeling (Dhar burning on Lap G) ends at U*; each step stays admissible | the final grid |
| Theorem 3 | U* known (diagnostic only) | G(theta*) = U* iff the criterion holds | predicting where a run will be exact |

The chain for "the final grid is U*":
1. The solver stops only when no cell violates Lap <= 3.
   - This is the stopping test of lsys/lsys2/lsys3/lsys4, which is Theorem 4 (b).
   - So the stopped G is admissible.
   - This needs no hypothesis on the start: whatever the start, a run that stops has produced an admissible G.
2. Lemma 2: G >= U*.
3. Lemma 7: peeling G ends at U*.
   - `peel.c` re-checks Lap G <= 3 before every round and aborts if it fails, so the hypothesis is checked by the
     program, not assumed.
4. Independently of the proofs, every [cert] run compares the final grid with a verified identity cell by cell.
   - The identities come from brute force at W <= 600 and from L1's files at 3001 and 4800, which are verified by the
     burning test.
   - This comparison is the certificate. The chain above explains why it had to succeed.

So exactness of the final grid needs only termination. That makes it NO evidence about the piece system: Lemma 7 takes
ANY admissible G to U*, even G = 0 (in about max|U*| rounds). The evidence about the pieces is in the pre-peel numbers:
* `solved_wrong_cells`, `solved_max_excess`;
* the peel cost (`peel_rounds`, `peel_cells_lowered`);
* the sub-patches reproduced by versions.
At 4800 these are:
* 51127 wrong cells, at most +10;
* 10 rounds and 122566 cell-units of peel, against roughly max|U*| ~ 1e7 rounds from a trivial start;
* 471/563 sub-patches.
These numbers are statements about theta* only if the start is below theta*. That holds for u_R [proved], and for V at
600 and 4800 [cert, cellwise check above].

Script and log per [cert]:

| claim | script | log |
|---|---|---|
| W = 600 exact least solution, 29/29 | `exp_cont.py 600 --K 2 --deltas 3 --solve 3 --kernel lsys3` | `results/cont_runs_new.jsonl`; clean-copy rerun in RERUN.md |
| W = 600 start independence | same, `--start V` vs default | `results/cont_runs_new.jsonl` (last W = 600 rows) |
| W = 600 / 300 delta and block tables | `exp_cont.py` (criterion mode) | PIECES.md sec. 3 tables (stdout; rerun per RERUN.md) |
| W = 4800 least solution, 51127 cells over, peel exact, 471/563 | `exp_cont.py 4800 ... --kernel lsys4 --disk --skipcrit --start V` | `results/cont_runs_new.jsonl` (W = 4800 row) |
| W = 4800 criterion tables | `crit_stream.py 4800 ...` | `results/crit_stream_4800.jsonl`, `results/crit_stream_catW.jsonl` |
| dilation certificate | `cert_dilate.py 600` | `results/cert_dilate_600.txt` |
| corner fills, upward fills | `corner_fill.py`, `corner_leak.py`, `up_fill.py` | `results/corner_up_3001.jsonl` (3001); W = 600 lines in PIECES.md sec. 3b |
| binding cells | `binding.py`, `binddist.py` | `results/binding_*.jsonl`, `results/binddist_*.jsonl` |

## 2. Oracle geometry: domains from the true patches (`exp_oracle.py`, `cert_dilate.py`)

Pieces = same-Hessian patches of the segmentation of U* grouped by proximity (`catalog.group_pieces`). Domain = union
of the piece's sub-patches, optionally closed (fills the kink lines between sub-patches, so kink positions are NOT
given) and eroded by e cells (negative e = dilated). Versions: every translate and integer linear part within K = 2 of a
sub-patch's linear part. Constants unknown, free cells elsewhere, solved by Theorem 4 from u_R.

| W | closing | e | criterion fails (cells) | least solution wrong (cells) | sub-patches exact |
|---|---|---|---|---|---|
| 300 | 0 | 0 | 0 | 0 / 33750 | 8/8 |
| 300 | 2 | 0 | | 461 (all +1) | 8/8 |
| 300 | 2 | 1, 3 | 0 | 0 | 8/8 |
| 300 | 0 | -1 | | 19559 (max +7) | |
| 300 | 0 | -3, -6 | | 32893, 33234 (max +38, +114) | |
| 600 | 0 | 0, 1, 2, 4 | 0 | | |
| 600 | 2 | 0 / 1 / 2 | 113 / 14 / 0 | | |
| 600 | 0 or 2 | -1 / -2 | 31205-31271 / 39311-39368 of 135000 | | |

[cert] The criterion and the solves agree wherever both were run.
* **Dilation certificate [cert, `results/cert_dilate_600.txt`].** At W = 600, 17 of the 29 true sub-patch functions
  (exact constant) are strictly below U* at some cell at 4-distance 1 from their patch. Examples: the band X(X - L) at
  (row 408, col 1), the cap edge; (2, 1/4, -1/2) by 2 at (376, 106). Any domain containing such a cell forces that
  version's constant above the true one (Lemma 2). So min-of-true-pieces is exact only with domains that stop at the
  patch, to the cell. The undercut cells are Lemma 6's channels.
* Closing plus erosion by 1-2 cells is exact. Kink lines inside a domain cost at most crease cells (+1), and here
  not even those.

## 3. Continuum geometry: no integer data of the target width (`cont29.py`, `exp_cont.py`, `crit_stream.py`)

Domains come from the continuum piece map. cont29.py wraps L14's evaluator: L10/L6 closed forms, LPS recursive fills,
rasterised with the attaining piece recorded per cell. Each continuum piece region of >= minpiece cells whose Hessian
has a known periodic pattern gets a domain, eroded by delta cells and optionally cut into block x block squares (each
block with its own constants). The versions are all lattice translates and integer linear parts with linear part within
K (sup norm, lattice units) of the continuum slope L grad q. Every other cell is free.
Inputs: the continuum tree, W, the pattern catalogue (Hessian -> LPS pattern; W-independent [L15, certified]; here
read off the segmentation, which uses no integer data beyond the pattern), and the two bounds K and delta. Integer
data (beta, gamma, sub-patch splits, kink lines) are NOT inputs.

**W = 300, 600 (brute-force identities) [cert].**

| W | K | delta | block | free cells | criterion fails | least solution wrong | after peel | sub-patches determined | Kleene iterations |
|---|---|---|---|---|---|---|---|---|---|
| 300 | 2 | 0 | - | 58% | 4 | 4 (+1, one kink line) | 0 (1 round) | 8/8 | 3728 |
| 300 | 2 | 4 | - | 74% | 0 | | | | |
| 600 | 2 | 0 | - | 47% | 1233 | 7961 (max +8) | 0 (8 rounds) | 27/29 | 7860 |
| 600 | 2 | 1 | - | 51% | 119 | 6108 (max +5) | 0 (5 rounds) | 27/29 | 9020 |
| 600 | 2 | 2 | - | 55% | 6 | | | | |
| 600 | 2 | **3** | - | 58% | **0** | **0 / 135000** | - | **29/29 (78449 cells)** | 10686 (Jacobi), 520 outer (lsys2) |
| 600 | 1 | 2-8 | - | | 7945-14803 | | | | |
| 600 | 2 | 0 / 1 / 2 | 16 | | 7 / 7 / 0 | | | | |
| 600 | 2 | 0 / 1 / 2 | 32 | | 63 / 8 / 1 | | | | |

* At W = 600, delta = 3, K = 2, the least solution of the piece system is the identity on all 135000 quarter cells. Its
  versions are the 29 true sub-patches with their exact beta and gamma, so the sub-patch splits and the kink lines come
  out too. Theorem 3 says this was forced once the criterion holds; the solve (from u_R, no U*) confirms it.
* K = 1 fails everywhere and K = 2 is enough at 600. The measured offsets beta - L g of true sub-patches are at most
  1.73 (600) and 2.48 (4800) in sup norm. The 4800 offsets: median 0.82, 90% 1.69, 99% 2.28.
* The cells the criterion rejects at small delta are of two kinds:
  1. crease cells of kink lines (U* below both formulas by 1, every 4th cell along a row at 300 and 600);
  2. channel hits: a domain reaching a cell where the version's formula undercuts U*, which raises that version
     everywhere on its domain.
  Blocks confine the second kind to one block.
* Work: free cells are 47-74% of the quarter at these small W (few pieces are resolved). The Kleene iteration takes
  10686 sweeps against 44297 for pure cell-level relaxation from the same start (`baseline.py`). The event-driven
  kernel `lsys3.c` solves 600 in about 10 s.

**W = 4800 (L1 identity, quarter 3600 x 2400) [cert, criterion].** `crit_stream.py` evaluates Theorem 3's criterion
without holding the system in memory (`results/crit_stream_4800.jsonl`). 284 continuum pieces of >= 500 cells have a
catalogued pattern and cover 5.98M of the 8.64M quarter cells. Sub-patches: 563 in the segmentation, 6.93M cells.

| K | delta | block | pairs | domain cells | criterion fails | sub-patches determined (cells) |
|---|---|---|---|---|---|---|
| 2 | 3 | 32 | 0.72e9 | 5.60M | 72065 | 460 (96.4%) |
| 2.5 | 0 | - | 1.36e9 | 5.98M | 165874 | 411 (94.1%) |
| 2.5 | 3 | - | 1.10e9 | 5.60M | 23784 | 460 (97.2%) |
| 3 | 3 | - | 1.60e9 | 5.60M | 23783 | 460 (97.2%) |
| 2.5 | 0 | 32 | 1.36e9 | 5.98M | 5889 | 476 (97.8%) |
| 2.5 | 3 | 32 | 1.10e9 | 5.60M | 1167 | 477 (97.9%) |

* With one constant per version over a whole continuum piece, exactness fails on whole sub-patches. Diagnosis for the
  largest failures (patches 101, 217, 329): the sub-patch's exact function undercuts U* inside its own continuum piece,
  59-2538 cells away, on cells owned by OTHER sub-patches of the same piece. Depths reach -189, -143 and -1642.
  So at 4800 one piece is not "min of its sub-patch formulas" over its whole region. The sub-patch formulas are tangent
  planes of a curved residual (L15's corrector phi_W), and they undercut far away. Blocks of 32 cells reduce the
  failures to 1167 cells, 0.02% of the domain. Their beta offsets are inside the window (1.07-2.48 < 2.5), so these are
  domain effects, not window misses.
* Sub-patches not determined: 86 of 563, 2.1% of sub-patch cells. These include sub-patches in pieces with no domain
  (below 500 cells or eroded away) as well as failing blocks.

**W = 4800 least solution, computed [cert]** (`exp_cont.py 4800 --K 2.5 --deltas 3 --block 32 --solve 3 --kernel lsys4
--disk --skipcrit --start V --maxpairs 1000000000 --minpiece 500`; `results/cont_runs_new.jsonl`).
* Size: 2,997,150 versions in 32x32 blocks, 1.10e9 version values, 284 continuum pieces, 35.2% free cells.
* Start: L14's continuum V; final result checked against L1's identity.
* Runtime: 8649 s, of which about 3000 bulk passes, then the event-driven tail.
* The least solution is >= U* on every cell, as Lemma 2 requires.
  - It differs from U* on 51127 of 8.64M quarter cells (0.59%), by at most +10.
  - These are the consequences of the 1167 cells where the criterion fails (crease cells and channel hits).
* The peel (Lemma 7) brings it to U* exactly in 10 rounds, lowering 122566 cell-units in total.
* 471 of 563 true sub-patches (6.77M of 6.93M sub-patch cells, 97.7%) come out of the least solution as versions
  with their exact beta and gamma.
* So at 4800 the piece system gives every piece integer it covers except about 2% of sub-patch cells. The cell-level
  remainder (free cells plus a local peel) gives the rest exactly.
* Note: with `--skipcrit` the criterion is not computed and the JSON field criterion_fail_cells is null. The W = 4800
  row was run before that fix and printed a sentinel 0; it is now set to null with a note. The criterion value for this
  system, 1167, is from `crit_stream.py`.

**Window K grows with W [measured].** The true sub-patch slopes sit at sup-norm distance up to 1.73 from the
continuum slope L grad q at W = 600 (29 sub-patches) and up to 2.48 at W = 4800 (508 matched sub-patches). At 4800 the
median is 0.82, the 90% quantile 1.69 and the 99% quantile 2.28. So K = 2 is enough at 600 and not at 4800, and K is
not fixed in W on present data.

Four widths (`offsets.py`, `results/offsets_3001_7801.txt`), sup-norm offset of beta - L grad q:

| W | sub-patches | median | 90% | 99% | max |
|---|---|---|---|---|---|
| 600 | 29 | 0.68 | 1.35 | 1.69 | 1.73 |
| 3001 | 275 | 0.75 | 1.66 | 2.03 | 2.39 |
| 4800 | 508 | 0.82 | 1.69 | 2.28 | 2.48 |
| 7801 | 806 | 0.87 | 1.62 | 2.03 | 3.07 |

The bulk of the distribution is stable in W: from W = 3001 on, the 90% quantile is 1.6-1.7 and the 99% quantile
2.0-2.3. Only the maximum grows, as an extreme over 3x more sub-patches would [measured]. Reading [conjecture]: the
offsets have a W-independent distribution with a tail, so the window needed for ALL sub-patches grows slowly (like the
extreme of #pieces ~ W samples), while a fixed K = 2.5 misses about 0.5%. The R1'/R2' generator relayed from L31 would
remove the window altogether. On two widths alone the growth law could not be read off; see the four-width table below. The cost matters: the number of
versions per piece is about (2K+1)^2 x curvature, so the system stays O(#pieces) only if K = O(log W) or better.
Continuum reading [conjecture]: U* = L^2 u + L phi_W + O(1) with phi_W smooth gives offsets O(sup |grad phi_W|) = O(1).
The tails would then come from local O(1) noise near contacts, which would suggest bounded K. Not tested beyond two
widths.

**Free cells split [measured, `freesplit.py`].**

| W | delta | free | in no patch (residue, creases, boundary layer) | in true patches: pieces without a domain | in true patches: erosion band |
|---|---|---|---|---|---|
| 600 | 3 | 57.9% | 42.2% | 6.5% | 9.2% |
| 4800 | 0 | 30.8% | 20.7% | 10.0% | 0 |
| 4800 | 3 | 35.2% | 21.0% | 10.0% | 4.1% |

At 4800, 88% of the "pieces without a domain" cells sit in continuum pieces below the 500-cell threshold. These are in
principle piece-level. The residue (about 21%, as in L15) is cell-level at this W.

**Binding cells, i.e. what pins a ladder piece's integers [cert, `binding.py`, `results/binding_{300,600}.jsonl`].**
Ladder Hessians in U* convention: P_k = (2, 1, -k), Y_k = (1, 2, -k).
* For every window candidate at its least admissible constant, the cells where it touches U* lie inside the TRUE
  sub-patches of the same ladder piece, or in no-patch cells (Y_2).
* At its least constant a wrong candidate reproduces only 1-268 cells. The true sub-patches reproduce 287-17893.
  The exception is a second true sub-patch: several members of the one-parameter family coexist as sub-patches.
  * P_0 at 600: beta_y = -821/2 (17893 cells) and -819/2 (3521 cells).
  * P_1 at 600: four sub-patches.
  * Y_1 at 600: two sub-patches.
* So minimality does not pick ONE member per ladder level. It keeps every member that touches U* somewhere, and the
  kink lines between them are where they tie. The gap (Ford) pieces do not appear among the binding cells of the ladder
  candidates inside the ladder piece's own domain.

## 3b. L31's blind c(W) hook and the corner fill (W = 600) [cert]

**Envelope hooks cannot decide c (`envelope_test.py`, `hook_envelope.py`, `results/hook_envelope_600.txt`).**
L31's `recursion.py` was run with its solution hook replaced in four ways:

| hook | survivors | c returned | P1 right? |
|---|---|---|---|
| U* (control) | 1 | 409 (true) | yes, (-298, -195) |
| min of the TRUE level-0/1 formulas (P0, P1, Y0, Y1 sub-patches, Q(1/2)) | 1 | 409 | yes |
| min of all 45 exact records of the least solution | 0 | none | - |
| blind, per candidate: min of the candidate's own P0, P1, Y1 formulas | 45 / 45 | 407-413, the whole window | no selection |

* The second row is not blind: the true P0 formula is T(c + 1 - y), so the hook contains c.
* The blind version accepts every candidate. With the candidate's own pieces in the envelope, each test reduces to
  "the candidate piece is the minimum on a 3x3 block". That holds for every candidate, so the test carries no
  information.
* Where the envelope differs from U*:
  - Every one of the 45 exact formulas lies below U* somewhere on the half strip, on 63k-123k cells, by up to 146940
    (P3) or 89779 (the band).
  - The min of all 45 equals U* on NO cell of the half strip.
  - The min of the level-0/1 formulas plus Q(1/2):
    - on P1's triangle: exact on 1652 of 17062 cells, below U* on 14466;
    - on P0's strip: exact on 6130 of 30090 cells, below U* on 17403;
    - the main offender is the Y0 formula, which extends into P1's region.
  So the first thing wrong is not a missing piece or a wrong branch. It is the missing domain cut: Lemma 6's undercut
  channels.
* What discriminates candidates is admissibility (Lap <= 3) plus minimality, i.e. a least-action solve. A blind c(W)
  test must contain one.

**Blind corner fill (`corner_fill.py`, `fill.c`).** Let C_k be the region cut off from the top-left corner by the
level-k ladder pieces P_k, Y_k (all their sub-patches). Fill C_k by least action, with boundary values taken only from
the P_k / Y_k formulas on its outer layer, starting from the proved lower bound. No U* is used inside C_k.
* W = 600, k = 0: C_0 has 95109 cells and holds 25 deeper sub-patches (P1-P3, Y1-Y2 and the Farey webs). The fill
  equals U* on every cell.
* W = 600, k = 1: 22525 cells, exact.
* For k >= 2 the segmented P_k / Y_k do not close off the corner (too small or missing), so the region leaks.
* By the locality lemma (L18 item 6) exactness is guaranteed once the barrier closes, so the test's content is that
  P_k and Y_k do close it [cert].
* W = 3001 (`results/corner_up_3001.jsonl`, start V):

  | k | barrier closes? | corner region | fill |
  |---|---|---|---|
  | 0 | yes | 2.39M cells | exact, 310 deeper sub-patches |
  | 1 | yes | 576k cells | exact, 122 sub-patches |
  | 2 | no | | |
  | 3 | yes | 41k cells | exact, 12 sub-patches |
  | 4 | no | | |

* Where the barrier leaks (`corner_leak.py`):
  - k = 2, W = 600: the hole is exactly the P2-Y2 rung contact zone. It has 69 cells around the critical point
    (117/2, 103/2), closes at radius 5, and none of its cells is in any patch. U* = min(F_P2, F_Y2) on only 9 of the 69
    cells and is below it on 42.
  - k = 2, W = 3001: the gap has 4107 cells and closes at radius 31. Ford-type Farey pieces sit next to it (for
    example (10/9, 7/8, -8/3) and (5/4, 1, -5/2)), but 3272 gap cells are in no patch, and adding the nearby patches
    does not close it.
  - So a level determines everything below it exactly when its P_k and Y_k patches touch at the rung. That happens at
    some levels and not at others (at 3001: yes for k = 0, 1, 3, no for k = 2, 4). The deepest closing level still
    determines the whole corner below it.
* Leak size against the level's scale (`leak_scale.py`, `results/leak_scale.jsonl`, k = 2):

  | W | closing radius | P2 extent | Y2 extent | radius / P2 extent |
  |---|---|---|---|---|
  | 600 | 5 | 91 | 49 | 0.055 |
  | 3001 | 31 | 465 | 376 | 0.067 |

  The radius grows by 6.2x against 5.0x in W and 5.1x in the P2 extent. So the gap scales with the level, i.e. it is
  proportional to W at fixed k [measured, two widths]. It is a continuum-scale interstice at the rung, filled by pieces
  too small to be resolved at that level, not an O(1) lattice defect.
* Upward (`up_fill.py`): fill everything above level 1, with the level-1 formulas as the only boundary data.
  - The fill is exact, and it recovers c = 409 (W = 600) and c = 2045 (W = 3001).
  - The region is 71.9% (600) and 72.2% (3001) of the quarter, i.e. Theta(W^2).
  - Upward least action is correct but is not a reduction.
* Reading: everything below a closing ladder level is determined by that level's formulas and patch geometry, by a
  local least-action fill whose area shrinks geometrically with k. This runs DOWNWARD only. It does not produce c,
  because the level-0 formula P0 = T(c + 1 - y) already contains c.

## 3c. What the runs read, start independence, the peel

**Start independence [proved].**
* By Theorem 4, the Kleene iteration started from ANY theta0 <= theta* ends exactly at theta*, the unique least
  element. The start changes only the run time.
* The start must be a LOWER bound. Phi only raises coordinates, so an upper-bound start cannot descend to theta*.
  Starting from above is the job of the peel (Lemma 7).
* Two starts are used:
  - u_R: the real solution of Lap u = 3, which is a proved lower bound, contains no identity data and no continuum.
  - V: L14's continuum potential, computed from the continuum alone. It lies below U* cellwise at 600 and 4800 [cert,
    referee_24 vcheck: max(floor V - U*) = 0, tight].
  - If V overshot, the run would end at some admissible theta above theta*. The peel and the final comparison would
    still report an exact grid, so NEITHER would detect it.
  - The only check is the start itself, lb <= U* cellwise, which needs U*. It is now logged in every run as
    `start_max_lb_minus_Ustar`.
* Demonstration [cert], W = 600, same system:

  | start | worklist pops | result |
  |---|---|---|
  | u_R | 225,527,416 | identical grid, equal to U* on every cell |
  | V | 18,924,750 | identical grid, equal to U* on every cell |

  At 4800 only V was used, for speed. A u_R start there is admissible but slower; it was not run.

**What the W = 4800 run reads that came from a computed identity (apart from the final comparison).** Stated plainly:
1. **The pattern catalogue: from the 4800 identity's own segmentation.**
   - It supplies, for each Hessian, the LPS periodic pattern and a canonical integer function.
   - It also decides WHICH continuum pieces get a domain: only Hessians present in the catalogue.
   - Patterns are W-independent [L15, certified], and in principle computable from LPS's construction. But this run
     read them from the target identity, so the set of Hessians used is identity-informed.
   - Replacement test, criterion with the catalogue taken from OTHER widths' identities: W = 600 with the 3001
     catalogue gives 48 pieces matched (vs 17), criterion 0, 29/29 sub-patches.
   W = 4800, criterion with K = 2.5, delta = 3, block = 32 (`results/crit_stream_catW.jsonl`):

   | catalogue from | pieces | criterion fails | sub-patches determined | sub-patch cells |
   |---|---|---|---|---|
   | 4800 itself | 284 | 1167 | 477 | 97.9% |
   | 7801 | 367 | 1228 | 476 | 97.8% |
   | 3001 | 175 | 865 | 346 | 92.0% |

   With the 7801 catalogue the result is unchanged, so the target identity's own patterns are not needed.
   The 3001 catalogue lacks Hessians that only appear at larger W, so fewer pieces get domains.
2. **K = 2.5: chosen from offsets measured on the 4800 identity** (max 2.48). Fitted, not derived. The four-width table
   (sec. 3) says K = 2.5 covers 99% at every width; full coverage needs the maximum, which is identity-dependent.
3. **delta = 3, block = 32, minpiece = 500: chosen after criterion scans that evaluate U*.**
   - delta = 3 was also the 600 choice; at 4800 the scan was delta in {0, 3, 6} x block in {0, 16, 32}.
   - These are tuning parameters picked with the identity in view.
   - Exactness of the final grid does not depend on them, but that says nothing about the pieces (sec. 1b). The 97.7%
     figure and the 51127 pre-peel wrong cells do depend on them.
   - At W = 600 too, K = 2 and delta = 3 were chosen after criterion scans that read U* (sec. 3 tables).
     Sec. 4's "inputs that suffice at 600" is true of the inputs, but they were selected with U* in view.
4. **Other knobs:**
   - the continuum parameters `cont29.BASE = (d=6, D=4, WD=4, NL=12, wall_min=1e-3)` and the fill size max(4, W/1200).
     These were taken over unchanged from L14's `seed.py`. L14 chose them while building its evaluator, partly by
     comparing V with identities (its NOTES sec. 1, "defects found while building": seam depth, adaptive wall depth).
     So they are identity-informed;
   - the Hessian match tolerance 1e-7 (`exp_cont.match`);
   - maxpairs (3e7 by default, 1e9 at 4800). Neither of the last two was binding (`pieces_too_many_pairs: 0`).
5. **Not identity-derived as data flow:**
   - the continuum piece map (domains, Hessians, slopes), from L14's evaluator, which is closed forms and LPS fills,
     with the parameters above;
   - the start V;
   - W.
6. **Scoring only:** the segmentation of U* (sub-patch counts) and U* itself, for the comparison.

So the honest statement for 4800 is this. The least solution of a system built from the continuum, plus a pattern
catalogue and three bounds (K, delta, block) that were tuned on identity data, gives 97.7% of sub-patch cells exactly.
Before the peel it is wrong on 0.59% of cells, by at most +10. (The grid after the peel is exact, but that is not
evidence about the pieces.) The catalogue dependence is removed by taking it from a larger width (7801 row). K, delta and block are the
remaining tuned inputs; L31's generator (rgen) is the planned replacement for K.

**The peel [proved].** It reads only the current function G and runs Dhar's burning test on Lap G, which is a local
rule. It uses no U* and no identity data. Lemma 7 proves it stops exactly at U*.
Code fix (referee_24 sec. 3.3): on quarters with odd W or odd H, `peel.c` decremented a mirror cell's unburnt count
once instead of twice. It always aborted there and never returned a wrong grid; no committed run was affected (all
even). It is fixed now (decrement by multiplicity), and `test_peel.py` checks 8 shapes, odd and even, from 9 x 13 to
40 x 61: the peel ends at U*. `psys.peel` now rebuilds the binary when peel.c changes.

## 3d. R-generated versions in place of the K window (`rgen_mode.py`, `results/rgen_mode_600.jsonl`) [cert, W = 600]

Setup:
* The four wall Farey children get as versions only the slopes that L31's laws generate (`lines/L31/rgen.py`: zero
  saddle with each parent, plus wall tangency -1/8).
* Every pair of parent versions is used. The parent versions are taken from the least solution's own output, with no
  branch rule.
* The constants stay free, so minimality chooses.
* Domains are as in sec. 3 (continuum, eroded by 3).

| child | parent pairs | generated slopes | true sub-patch slopes generated | versions (window vs generated) | criterion fails (window vs generated) |
|---|---|---|---|---|---|
| (2, 1/4, -1/2) side Q(1/2) | 12 | 10 | 1 of 3 | 64 vs 9 | 0 vs 2257 of 3455 |
| (2, 1/9, -1/3) side Q(1/3) | 6 | 10 | 1 of 1 (>= 20 cells) | 144 vs 9 | 0 vs 396 of 663 |
| (1/4, 2, -1/2) top | 3 | 4 | 0 of 3 | 64 vs 3 | 0 vs 979 of 982 |
| (1/4, 2, -3/2) top | 18 | 8 | 1 of 1 | 64 vs 7 | 0 vs **0** |

Reading:
* The laws generate the MAIN version of a side-wall child, and every version of the deeper top child (1/4, 2, -3/2).
  There the generated set alone is exact, with 7 versions instead of 64.
* They do NOT generate the split versions. These are the extra sub-patches, offset from the main one by one M_A step,
  e.g. beta (-827/2, -151/2) and (-414, -303/4) next to (-827/2, -76). The domain then cannot be covered and the
  criterion fails on most of it.
* For the top child (1/4, 2, -1/2) none of the true slopes is generated. L31 tested its generator only on side-wall
  pieces, so the top-wall law (min_X E(X, 0) = -1/8) or the orientation convention needs checking there.
* Next variant [planned]: generated slopes plus their M_A neighbours within one step, which should cover the splits
  at a small fraction of the window's cost.

## 3e. Patterns from LPS's construction (`gen_catalog.py`, `PREREG_catalog.md`, `results/gen_catalog_*.txt`) [cert]

* Generator: L23's annals_odo.py (Def. 9.3 odometers plus global_check), read-only, with its own checks passing.
* Comparison: the sandpile Laplacian pattern on Z^2 / Lambda, generated vs the data catalogue's integer function,
  up to a translation, in one common orientation.
* Pre-registered success criterion: an exact match for every circle Hessian, in ONE orientation (`PREREG_catalog.md`).

| catalogue | circle Hessians | matched | common orientation | circle cells | unit circles (integer Hessian) | band (2,0,0) | tangency points | other | circle not in enumeration |
|---|---|---|---|---|---|---|---|---|---|
| W = 600 | 9 | 9 | identity (or -identity) | 22.6% | 62.1% | 15.3% | 0 | 0 | 0 |
| W = 7801 (used at 4800), K = 400 | 468 | 468 | identity (or -identity) | 43.23% | 43.97% | 11.70% | 0.956% | 0.110% | 0.032% |

Percentages are shares of all patch cells (W = 7801: 17.78M).
* **Scope (referee_24 sec. 11):**
  - In this table the Hessian LIST comes from the data catalogue; only the PATTERNS come from the construction.
  - The compared share is the circle share only: 22.6% (600) and 43.2% (7801). Unit circles and the band (77.4% /
    55.7%) are integer quadratics and were never compared.
  - Curvature-4 patterns are fixed by the lattice once their multiset is given, so they match by construction: 4 of
    9 rows at 600, and 22 of 468 rows (about 26% of the circle cell weight) at 7801. The real evidence therefore
    covers about 74% of the circle cells at 7801.
  - The run in sec. 3f (no identity data at solve time) takes the list from the continuum as well.
* **SUCCESS at both catalogues:** every circle Hessian matches exactly, in one common orientation.
  - Mirror Hessians (b, a, c) are reached through the swap X <-> Y, because annals_odo enumerates one side.
  - Integer-Hessian pieces (unit circles, band) are exact quadratics and trivially generated.
* **Patterns available from the construction for 98.90% of patch cells at 7801 (100% at 600).** Of this, 43.2% / 22.6%
  are compared circle patterns, and the rest are integer quadratics.
* **Still from data:**
  - tangency-point Hessians (radius 0, e.g. (1, 1, -7/11), (0, 2, -7/12); 0.956%), whose patterns are not unique (L15);
  - non-circle "other" Hessians (0.110%, e.g. (5/4, 143/192, -7/16));
  - 9 circle Hessians absent from annals_odo's enumeration even at K = 400 (0.032%; curvatures 36-102, e.g.
    (1, 49/48, -7/4), (1/51, 203/102, -22/51)). Their absence is unexplained; the c -> c + k reduction may not reach
    them, or they may not belong to the band packing that annals_odo builds.
* **Solver runs on the generated catalogue** (`gencat.py` -> pickle, `exp_cont.py --gencat`, `crit_stream.py --gencat`)
  [cert]. The integer function of each Hessian is built from the construction:
  - circle Hessians: annals_odo's odometer, extended by the lattice cocycle;
  - integer Hessians: a X(X-1)/2 + b Y(Y-1)/2 + c XY;
  - (A, beta, gamma, p) are read off with L15's exact_data, and each generated A equals the target exactly.
  - W = 600: all 17 Hessians generated, 0 from data (`results/gencat_run_600.json`). Every solver statistic is
    identical to the data-catalogue run (pairs, versions, 225527416 pops, 0 wrong cells, 29/29). The least solution
    equals the burning-test-verified identity cell for cell.
  - W = 4800 with the generated 7801 catalogue, criterion run (`results/crit_stream_gencat_4800.jsonl`):
    - catalogue: 483 of 603 Hessians generated, 120 from data;
    - result identical to the 7801 data catalogue: 1228 failing cells, 476 sub-patches, 6778647 sub-patch cells;
    - full solve, run afterwards (`exp_cont.py 4800 ... --kernel lsys4 --disk --skipcrit --start V --catW 7801
      --gencat ...`, the W = 4800 row with `"gencat"` in `results/cont_runs_new.jsonl`) [cert]:
      - pre-peel least solution wrong on 51824 cells, excess between 0 and +10 (never below U*);
      - peel: 10 rounds, 123332 cell-lowerings, then 0 wrong cells;
      - 470/563 sub-patches determined (6767188 sub-patch cells); 1633180436 pops;
      - 10032 s wall; peak RSS 10.98 GB [measured] (ps sampled every 30 s).
    - That run is NOT a like-for-like check against the 51127-cell run in sec. 3: that one used the W = 4800 data
      catalogue (its own identity), this one the generated 7801 catalogue. The like-for-like comparison
      (7801 data vs generated 7801) is the criterion run above, which is identical.
  - From data at 7801 (`results/gencat_7801.txt`):
    - 96 tangency-point Hessians (radius 0);
    - 18 non-circle "other" Hessians (radius < 0, e.g. (0, 161/81, -25/9));
    - 6 circles not in annals' enumeration at K = 400.
    Cell shares are as in the table (0.956%, 0.110%, 0.032%); the small Hessian-count differences from gen_catalog
    come from classifying radius < 0 as "other".
  - Pattern uniqueness at 7801 (`pattern_unique.py`, `results/pattern_unique_7801.txt`): all 180 Hessians with
    several patches have the SAME pattern up to translation. L15's "non-unique at tangency points" came from other
    widths and is not reproduced here.

**Top-wall generation failure explained (`topwall_split.py`, `results/topwall_split_600.txt`) [cert].**
* L31's top-wall law holds: min_X E(X, 0) = -1/8 on records #17 and #20, and rgen implements it as a minimum over X
  on Y = 0. So it is neither the law nor its transcription.
* The cause is the split. No single version satisfies all three conditions rgen imposes:
  - #17 touches the wall and Y1 #5 (zero saddle), but its saddle with Y0 #7 is 21;
  - #20 touches the wall and Y0 #7, but its saddle with Y1 #5 is 21;
  - #21 has zero saddles with both #5 and #7, but does not touch the wall (wall value 21).
* So the three contacts of the Farey child are carried by different sub-patches, offset by an integer (21) in the
  constant, and a generator that asks one version for all three conditions finds none.
* This is the same phenomenon as the missing split versions on the side wall.

## 3f. No identity data consumed at solve time; settings tuned on earlier identities (`idfree.py`, `PREREG_idfree.md`, `results/idfree_runs.jsonl`) [cert, W = 600]

What goes in:
* No identity, no segmentation and no V before the solve.
* Hessian list: the continuum map's pieces (>= 200 cells), each Hessian rationalized and checked exact.
* Patterns and integer functions: from LPS's construction (gencat: annals_odo for circles, integer quadratics).
* Bounds by a rule fixed beforehand: K = 3, delta = 3, block = 32.
* Start: the proved lower bound floor(u_R) - 1.
* Identity-informed settings:
  - L14's continuum BASE/fill constants (see PREREG_idfree.md);
  - the rule values K = 3, delta = 3, block = 32, minpiece = 200;
  - the annals enumeration bound K = 400. It was raised from 200 after seeing which circle Hessians the 7801
    catalogue needs, and is harmless at 600.
* In-sample caveat:
  - Every setting was tuned at or with knowledge of W = 600, so this run shows reproducibility, not a blind test.
  - The frozen-rule out-of-sample test is PREREG_idfree4800.md (bb9fa1f, committed before that run).
* Pre-registration timing:
  - The pre-registration message was sent 95 s before the result commit (message 23:06:16Z, commit f877e36 at
    23:07:51, result message 23:08:01Z, solve about 35 s).
  - The order is consistent with the record but not provable from it: PREREG_idfree.md, idfree.py and the result are
    in one commit.

Result:
* All 48 continuum Hessians were generated (39 circles, 9 integer quadratics), so 48 pieces have domains.
* 49,826 versions, 6.27M version values; 54.4% free cells.
* **The PRE-PEEL least solution equals U* (brute-force identity) on all 135,000 quarter cells.** The peel did nothing
  (0 rounds).
* Pre-registered success (pre-peel least solution = U* on every cell): MET.
* Label: no identity data is consumed at solve time. The settings were tuned on earlier identities: K, delta, block
  and minpiece were informed by earlier scans that saw U*, and the BASE/fill constants are L14's and
  identity-informed. So "identity-free" would overstate it.
* Cost: 192,081,414 worklist pops and a 31.7 s solve, against 225,527,416 pops and about 11 s for the tuned run. The
  catalogue takes 3.5 s.

Cost at 4800 with the proved start:
* From u_R the gap U* - u_R is about 0.1 L^2, about 2e6 per cell. From V it is at most about 0.28 L, about 1.3e3.
* The bulk passes and worklist work grow with that gap, so the same run at 4800 (proved start) would be roughly 10^2-10^3 times
  the 2.4 h V-start run. That is not feasible here.
* What would make it feasible is a PROVABLE lower bound close to U*, e.g. a certified subsolution built from the
  continuum. Not available yet.

## 3g. Certified lower bounds by recurrence (`burncheck.c`, `certlb.py`, `idfree.py ... cert`)

**Lemma 8 (recurrent functions are lower bounds) [proved; grid form of L16's Lemma C].**
* Statement: let o be an integer function on the grid (sink = 0) that is recurrent, i.e. every nonempty set A of grid
  cells contains a p with Lap o(p) >= deg_A(p). Then o <= U*.
* Proof:
  - Suppose M = max(o - U*) >= 1, and let A = argmax(o - U*). The sink carries o - U* = 0 <= M - 1.
  - For p in A, Lap(o - U*)(p) <= deg_A(p) M + (4 - deg_A(p))(M - 1) - 4M = deg_A(p) - 4.
  - So Lap o(p) <= Lap U*(p) + deg_A(p) - 4 <= deg_A(p) - 1 for every p in A. Then A is forbidden, a contradiction.
* Conventions, checked against this file's definition of U*:
  - U* is the least integer U with U = 0 on the sink and Lap U <= 3, where Lap = (sum of 4 neighbours) - 4 x centre;
    U* <= 0.
  - The proof uses only Lap U* <= 3 and o - U* = 0 on the sink.
  - If o > U* somewhere, then M >= 1 because both are integers.
  - Signs: o above U* on A makes Lap(o - U*) negative on A, and Lap o(p) <= deg_A(p) - 1 is exactly "A is forbidden".
* Provenance:
  - L16 NOTES sec. 4.4, Lemma C, is the half-strip version with s = 2 + Lap and the bound s_v <= 3.
  - Here it is restated for the full grid with e = Lap and e_{U*} <= 3. The proof is the same argument with v = U*.
  - The repair step and the burning decision procedure are new here.
* Recurrence is decided exactly by one Dhar burning pass: burn p when Lap o(p) >= its number of unburnt neighbours.
  o is recurrent iff every cell burns. Mirror multiplicities on the quarter are handled as in the fixed peel.c.
* Repair: if A is the unburnt set, replace o by o - 1_A and repeat until every cell burns. The end point is recurrent,
  hence a PROVED lower bound, and no identity is used anywhere.
* **Termination of the repair [proved; R23 gives an independent proof in referee_24 sec. 13.3].**
  - Let r be any recurrent function with r <= o_0. For example r = U* - N with N large: U* is recurrent, and
    subtracting N only raises Lap at cells next to the sink, which makes burning easier.
  - Claim: if r <= o_t then the unburnt set A_t lies in {o_t - r >= 1}, so r <= o_{t+1}.
  - Proof: put D = o_t - r >= 0 and B = A_t ∩ {D = 0}.
    - For p in B: Lap o_t(p) = Lap r(p) + sum_{q~p} D(q) >= Lap r(p) + deg_{A_t \ B}(p), since D >= 1 on A_t \ B.
    - Survival gives Lap o_t(p) < deg_{A_t}(p). Hence Lap r(p) < deg_B(p) on B.
    - So B is forbidden for r, and B is empty because r is recurrent.
  - Each round therefore lowers sum(o) by |A_t| >= 1 while staying above sum(r). So the repair stops after at most
    sum(o_0 - r) rounds.
  - On the quarter, mirror multiplicities enter deg exactly as in the burning code.

Gates (`test_burncheck.py`) [cert]:
* The check reads only the candidate and the neighbour table, never U*. U* is used only to build test candidates.
* Non-vacuity: U* itself and floor(u_R) - 1 pass at 9 x 13, 10 x 14, 31 x 45 and 600 x 900.
* Mutants: 160 functions that exceed U* somewhere were all rejected, as Lemma 8 requires. Per width there were 40:
  - U* + 1 on one cell;
  - U* + 1 on a random 5% of cells;
  - U* + 1..3 on a 5 x 5 block.

Measured [cert], W = 600 (EXPLORATORY: this floor(V) test was not pre-registered):
* Start: o = floor(V), with V's 4 undefined cells filled by the min of their neighbours. It is not recurrent: 904
  cells are unburnt.
* After 147 repair rounds (421,163 cell-units lowered, 0.6 s) it is recurrent.
* Gap to U* after repair: mean 69.0, max 294. Unrepaired V has mean 65.9; u_R has about 0.1 L^2, about 3.6e4.
* EXPLORATORY run, not pre-registered: the sec. 3f system with this certified start. The pre-peel least solution is
  again equal to U* on every cell, with 19,950,499 pops and a 2.3 s solve, against 192M pops and 31.7 s from u_R.
  (The 600 pre-registered result remains the u_R run of sec. 3f.)
* Consequence: the 4800 blocker of sec. 3f, the lack of a provable near-tight start, is removed in principle. The
  repair costs O(rounds x cells), and the solve should then cost about as much as the V-start run. A 4800 run with
  this start will be pre-registered before it is run.

**W = 4800, pre-registered (`PREREG_idfree4800.md`, `results/idfree_runs.jsonl` W = 4800 row) [cert].**
"No identity data consumed at solve time; settings tuned on earlier identities."
* Status vs pre-registration: MATCHES. The largest per-piece pair count was 63,848,568, and no piece exceeded 1e9 pairs.
  So the cap raised to 1e10 after registration skipped nothing that a 1e9 cap would have kept, and changed nothing.
* Attempt 1 was lost when the container was reclaimed mid-solve (`results/idfree4800_attempt1.txt`). It was repeated
  unchanged, and the repeat was announced in advance. The build, repair and violation sequence are identical in both
  attempts (the run is deterministic).
* System: 274 continuum pieces of at least 1600 cells, with all 274 Hessians generated (261 circles, 13 integer
  quadratics). 6,425,223 versions, 2.19e9 pairs, free fraction 0.344.
* Part (1), PASS: the repair to recurrence terminates in 774 rounds (36,155,178 cell-units lowered, 387 s). The gap to
  U* is mean 608.3, max 1336, about 8.8x the W = 600 mean (W ratio 8).
* Part (2), FAIL, as predicted in the pre-registration: the pre-peel least solution differs from U* on 42,358 cells, with
  excess between 0 and +11. It is never below U*, as Lemma 2 requires.
* Peel: 11 rounds, 157,120 cell-lowerings, ending with 0 wrong cells. So U* is recovered from the system plus the peel,
  with no identity read before the comparison. As always, the peel is Lemma 7, not evidence about the pieces.
* Cost [measured]: solve 16,587 s (1.634e9 pops), wall 17,748 s. That is 1.65x the V-start solve, against the
  pre-registration's estimate of about 1x. Memory: system "used" peaked at 2.94 GB. On top of that, the 8.2 GB
  disk-backed version file is mmapped and served from page cache (lsys4 RSS about 9.2 GB).
* For comparison, the V-start runs at K = 2.5 had 51,127 (data catalogue) and 51,824 (generated catalogue) pre-peel
  wrong cells. This run differs from those in K (3 vs 2.5), minpiece and catalogue at once, so the difference is not
  attributed to any single setting.
* Field names: the committed row says `initially_unburnt` (it is the unburnt count AFTER repair, 0 = the recurrence
  certificate) and `preppeel_wrong_cells` (a typo). idfree.py now writes `final_unburnt` and `prepeel_wrong_cells`.
  Only the labels changed.

## 3i. Where the 42,358 pre-peel wrong cells at W = 4800 are (`diag_wrong4800.py`, `diag_clusters4800.py`, `results/wrong4800*.{txt,npz}`)

Method: the least solution is unique (Corollary 5), and Kleene iteration from any lower bound reaches it (Theorem 4).
U* with c_v = max_D(U* - F_v) is such a lower bound. So the 3g system was rebuilt and solved from U*. This
DIAGNOSTIC reads the identity before the solve; it is not an identity-free run.
* Check [cert]: it gives exactly the same 42,358 wrong cells as the pre-registered run, in 8.9M pops (841 s, versus
  16,587 s from the certified start).
* Seeds: Theorem 3 criterion failures, i.e. domain cells that no version touches at c_v = max_D(U* - F_v). There are 1432.
  Every wrong cell is a seed or is raised from one: 84 of the 85 components contain a seed, and the seedless one has
  3 cells. Excess falls off from the seeds outward (mean +5.9 in the inner quarter of the largest component, +2.3 in the
  outer quarter). 10,609 wrong cells are in version domains and 31,749 in free cells.
* Two clusters hold 99.5% of the wrong cells [cert]:
  1. 31,117 cells, excess up to +11, 1267 seeds, bbox y 729-984, x 994-1198. This is a mirror-symmetric chain of circle
     pieces with Hessians (n^2+1)/n^2 on the diagonal and c = -(n-1)/n: (26/25, 1, -4/5), (37/36, 1, -5/6),
     (50/49, 1, -6/7), (122/121, 1, -9/11), (197/196, 1, -11/14) and their transposes, which tend to (1, 1, -1).
     - The big pieces of the chain (2.5k to 7k cells, just above minpiece 1600) are almost entirely wrong, e.g. 3000 of
       3018 cells.
     - The continuum has 1438 pieces in the bbox, against 15 true patches; 38% of the bbox is web (no true patch),
       against 22% over the whole quarter.
  2. 11,013 cells, excess up to +5, 48 seeds, bbox y 220-352, x 493-646. A second accumulation, around (1/3, 7/4, -5/2)
     and (3/8, 5/3, -5/2), with many small pieces of large denominator (73, 217, 265). The bbox is 42% web. All 48
     seeds are on web cells.
  - The remaining 228 wrong cells are 83 specks of 1 to 43 cells, all with excess +1.
* What the seeds are [cert, against L15's segmentation of U*]:
  - 1215 of 1432 (85%) sit on cells that U* has as web: the continuum domain asserts a piece where U* has no patch;
  - 194 sit in a true patch with a different Hessian (the domain leaks across a true boundary);
  - 23 sit in a true patch with the domain's own Hessian (a version is missing: K window, split or pattern).
  So the dominant defect is geometric, not a missing catalogue entry or version. Near the two accumulation chains the
  continuum pieces cover web cells of U*. Whether that is displacement or overshoot of the pieces is not yet
  determined: in cluster 1 the true (1, 37/36, -5/6) patch has 5148 cells inside the component, more than the
  continuum piece's 2958.
* Excess pattern: a single raised plateau per cluster, peaking at the seeds. It is not a junction-rounding defect;
  the seeds are mostly continuum-interior cells (937 of 1432 have a single piece id within radius 4).
* A naive identity-free predictor fails [measured]: flagging blocks by the number of continuum pieces they contain
  catches all seeds only when it also flags 26 to 34% of the big-piece cells (B = 32, threshold 8; B = 64, threshold
  16 to 32). Freeing cells never breaks exactness (Theorem 3 checks only non-free cells), but freeing a third of the
  domains gives up the piece data that is the point of the system.

## 3j. Mechanism behind the 4800 clusters: tangency-point patches the continuum does not have (`chain_geom.py`, `chain_ab2.py`, `chain_ab2_near.py`)

Question from sec. 3i: why do the continuum domains near the two accumulation chains cover web cells of U*? Is there a
law in n or curvature that could give an identity-free domain rule?
* Per-Hessian comparison of continuum region and true patch, in both cluster ROIs at W = 3001, 4800 and 7801
  (`results/chain_geom.txt`) [cert, against L15's segmentation]. The cause is not a shift or overshoot of matching
  pieces: near the chain the two sets of pieces disagree.
  - Many chain circles of the continuum have no true patch at all. At 4800: (50/49, 1, -6/7), 2476 continuum cells;
    (197/196, 1, -11/14) and its transpose; (82/81, 1, -7/9). Size alone does not decide it: (1, 122/121, -9/11) with
    905 continuum cells exists (1211 true cells).
  - The mirror symmetry of the continuum chain is broken in U*. For n >= 7 the true chain keeps mostly the
    (1, (n^2+1)/n^2) orientation. At 7801: n = 7, 8, 9, 11 in that orientation, (50/49, 1, -6/7) absent.
  - Where both exist, the true patch is often larger than the continuum region and split into several components,
    e.g. (1, 65/64, -7/8) at 7801: 1954 true cells against 44 continuum cells.
  - U* has patches whose Hessians the continuum does not have at all, with a + b = 2: (1, 1, -6/7) and (1, 1, -7/8) at
    4800; (1, 1, -7/9), (1, 1, -8/9), (25/24, 23/24, -19/24) and others at 7801; (4/15, 26/15, -38/15) in chain 2.
* a + b = 2 is exactly gencat's "tangency point (radius 0)" class (c0 = 1/(a + b - 2) is infinite). Over the whole
  quarter (`results/chain_ab2.txt`) [cert]:
  - U* has tangency-point patches other than the band (2,0,0) on 0.57% (3001), 0.67% (4800) and 0.74% (7801) of the
    quarter, a share growing with W;
  - the continuum has essentially none: tens of cells, against 19k, 58k and 170k.
  The continuum gives tangency points zero area, but at finite W the grid gives them patches.
* The seeds sit at those patches [cert] (`results/chain_ab2_near4800.txt`):
  - 89% of the 1432 seeds are within 32 cells of a true tangency-point patch (6.7% inside one);
  - only 2.6% of all big-piece cells are that close.
* Conclusion. The defect is not a misplaced boundary that an erosion law could fix. Near accumulation chains, the
  finite-W grid replaces circles that are too small for the lattice with tangency-point patches, which the continuum
  map lacks and gencat cannot generate (no circle). That fits the resolvability idea in spirit: the chain stops being
  resolvable on the lattice. But the replacement structure is new pieces, not a cut-off of old ones.
  - No domain rule stated in continuum terms alone was found [measured: none tested beyond sec. 3i's density rule].
  - A fix needs (a) a finite-W law for where tangency-point patches appear and how large they are, and (b) their
    patterns. Not attempted here.
  - Observed but unproven [conjecture]: (1, 1, -6/7) and (1, 1, -7/8) at 4800 match chain members n = 7, 8, as if
    each unresolved chain circle n were replaced by a tangency patch (1, 1, -(n-1)/n). At 7801, (1, 1, -7/9) does not
    fit this form.

**Fallback run at 7801, stated before running.** Seed distribution with the current rule (the 3g system:
K = 3, delta = 3, block = 32, minpiece = W/3, generated catalogue), solved from U* as in sec. 3i. It is a diagnostic
and reads the identity. Command: `python diag_wrong4800.py ANNALS 7801`, then `python chain_ab2_near.py 7801`.
Predictions:
* (P1) seeds and pre-peel wrong cells are nonzero;
* (P2) at least 80% of seeds are within 32 cells of a true tangency-point patch, against under 10% of big-piece cells.
Both outcomes will be reported. Budget: about 1 to 2 h; it is stopped and reported if it exceeds 4 h.

*Attempt 1 (stopped, my bug).* `diag_wrong4800.py` set H = 3W/2 = 11701, but the stored 7801 identity is at
H = 11702 (`lines/L1/data/w7801_h11702.q.2bit.xz`). The identity lookup missed, and the script fell back to
computing U* by cell-level brute force (`solver/brute 7801 11701`). The build finished in 1870 s; the brute force then ran
for 3 h 10 min without finishing, and I stopped it at 3 h 41 min total. No seeds were computed, so P1/P2 are untested by
this attempt. Fix: the script now takes H from the stored identity when one exists (unchanged at 600 and 4800).
Attempt 2 started at 14:52 UTC on 2026-12-14 with the same rule, predictions and command, and a fresh 3 h hard stop.

**Result (attempt 2, 42 min build+solve, 2505 s script) [measured]: P1 holds, P2 FAILS.**
(`results/wrong7801.{txt,npz}`, `results/chain_ab2_near7801.txt`)

| | W = 4800 | W = 7801 |
|---|---|---|
| pre-peel wrong cells | 42,358 (0.49% of the quarter) | 694,135 (3.0%) |
| max excess | +11 | +38 |
| criterion seeds | 1,432 | 10,487 |
| seeds on web cells | 85% | 64% |
| seeds within 32 cells of a true a+b=2 patch | 89% | **33.5%** (P2 needed >= 80%) |
| big-piece cells within 32 cells | 2.6% | 3.3% |
| seeds within 64 cells | 91% | 68% |

* P1: seeds and wrong cells are nonzero. Holds.
* P2: fails. Seeds remain about 10x enriched near tangency-point patches against big-piece cells (33.5% vs 3.3%),
  but the 80% threshold is missed by a wide margin. The tangency-point mechanism of 3j is a large part of the error
  at 4800, not the whole of it at 7801.
* The error grows faster than W: wrong cells x16 for W x1.6, as a fraction of the quarter x6. So the current rule
  (K = 3, delta = 3, block = 32, minpiece = W/3, gencat) degrades with W. It is not a fixed defect that shrinks
  relative to the grid.
* Five components hold 99.97% of the wrong cells. Two have a different signature from 4800: whole continuum pieces
  are wrong on essentially every cell with zero seeds in them. Examples: pid 2670, A = (5/3, 3/8, -1/2), wrong on
  55,202 of 55,208 cells; pid 1778, A = (26/25, 1, -4/5), wrong on 18,602 of 18,608. These are wrong because of
  propagation from seeds elsewhere (sec. 1, Theorem 4: wrong cells are those whose c_v rose above max_D(U* - F_v)),
  not because the piece itself is missing a version. The chain (1, (n²+1)/n², -(n-1)/n) is again the main site
  (pids 1773-1781).
* Seed diagnosis at 7801: web 6,762, domain leaks into another true patch 2,560, missing version 1,165.
  At 4800 the shares were 85 / 14 / 1.6%; at 7801 they are 64 / 24 / 11%. The domain-leak and missing-version shares grow.

Consequence for Tier 1: no continuum-only domain law was found (3j), and the defect grows with W. A full
certified-start run at 7801 with the current rule would be expected to fail part (2) by a larger margin than at
4800. I did not run it.

## 3h. Catalogue keys: XY and diag(1, -1) equivalences (L32's remark)

* Adding the integer harmonic quadratics X Y (c -> c + 1) or (X(X-1) - Y(Y-1))/2 (A -> A + diag(1, -1)) changes the
  Hessian but not the Laplacian pattern. So Hessians in one class share their pattern.
* gencat generates each Hessian directly from its own circle. The equivalence would only shrink the lookup table, and
  adopting it changes no committed result: the generated functions differ from the data ones by integer affine
  functions either way. Not adopted, and nothing rerun.

## 4. Answer to the first question, and what extra information is needed

* **Is the minimal solution of the piece system the identity?** Yes exactly when Theorem 3's criterion holds; then the
  data are unique and are the true ones [proved]. There is no certificate of non-determination to give: the least
  element is unique (Corollary 5). The failure mode is modelling, and the criterion detects it.
* **Inputs that suffice at W = 600 [cert]:**
  - the continuum tree;
  - the pattern catalogue;
  - K = 2 (window around the continuum slope);
  - delta = 3 (erosion);
  - least action.
  No integer data, no c(W), no vertical mode.
* **At W = 4800,** the same scheme with blocks is exact on all but 1167 domain cells. The remaining wall is
  geometric: domains must avoid the undercut channels, which Lemma 6 shows reach the sink. The extra information
  needed is a cell-precise inner domain per sub-patch, or blocks small enough that no block straddles a channel. The
  blocks then become the unknowns: O(#cells / block^2) constants instead of O(#pieces).
* **Cell-level work that remains:** the free cells (residue plus boundary bands; 26-35% of the quarter at 4800 with
  delta = 0-3) and the peel at crease cells. This is not tier 1 in the strict "no cell-level relaxation" sense.
  L18's proof that an interstice is determined by its boundary says this residue is a local least fill. It still has
  to be computed.

## 5. Files

* `psys.py`: the system (groups of versions sharing a domain, optional disk-backed storage), Theorem 4's Jacobi
  iteration (numpy), C drivers, criterion (Theorem 3), peel.
* `lsys.c`: Jacobi kernel, the same iterates as `psys.System.solve`.
* `lsys2.c`: outer/inner schedule.
* `lsys3.c`: event-driven schedule. All three reach the same least fixed point (any order of Theorem 4's safe updates
  does).
* `peel.c`: Lemma 7.
* `common29.py`: identities and exact U*. Sources: brute force cached in $L29_SCRATCH; lines/L1/data; lines/L14/data.
* `seg29.py`: L15's segmentation as a function. `catalog.py`: canonical integer functions, version enumeration.
* `cont29.py`: continuum piece map (L14 evaluator, read-only). `prep.py`: caches segmentation and continuum map.
* Experiments:
  - `exp_oracle.py`: sec. 2.
  - `exp_cont.py`: sec. 3, solve plus score.
  - `crit_stream.py`: the criterion at large W.
  - `cert_dilate.py`: the dilation certificate.
  - `baseline.py`: pure cell-level relaxation.
  - `emit.py`: the W = 600 piece data for L30 (`data/`, format in `data/README.md`).
* `results/`:
  - `cont_runs*.jsonl`, `baseline_runs.jsonl`, `crit_stream_4800.jsonl`, `cert_dilate_600.txt`.
* Rerun:
  - `export L29_SCRATCH=<dir>; python3 exp_cont.py 600 --K 2 --deltas 3 --solve 3 --kernel lsys3`. Brute force at
    600 takes about 10 min the first time; the continuum map about 80 s.
  - `python3 crit_stream.py 4800 --K 2.5 --delta 3 --block 32`. The 4800 segmentation and continuum map take about
    6 min the first time.
  - Dependencies: numpy, scipy, scikit-image; gcc.

## 6. Status, 2026-12-14 (line paused)

Paused at the orchestrator's option: neither target below has a concrete first test that I trust. Nothing is running.

**Exact [cert].**
* W = 300 and 600, oracle domains (true patches, closed and eroded 1-2 cells): the least solution is U* on every cell
  (sec. 2).
* W = 600, continuum domains, generated catalogue, no identity data at solve time (settings tuned on earlier
  identities): the least solution from the proved start is U* on every cell (sec. 3f).

**Certified counts [cert], W = 4800.**
* Pre-registered certified-start run (sec. 3g, `results/idfree_runs.jsonl`): the start is certified below U* by
  recurrence; the least solution is wrong on 42,358 cells pre-peel (excess up to +11); the peel then gives U*.
* Diagnosis (sec. 3i): 1,432 criterion seeds. Two chain clusters hold 99.5% of the wrong cells.
* Full gencat solve: 51,824 wrong cells, max +10. Data-catalogue run: 51,127 wrong cells, max +10.

**What failed.**
* [cert] min-of-pieces needs cell-precise domains (dilation certificate, sec. 2); envelope hooks cannot fix c
  (sec. 3b); generated versions miss split sub-patches (sec. 3d).
* [measured] No continuum-only domain law found (sec. 3j). At finite W, U* has tangency-point (a+b = 2) patches of
  area 0.57-0.74% of the quarter. The continuum gives them essentially zero area, and the generated catalogue cannot
  make them.
* [measured] Pre-registered 7801 fallback: P1 holds, **P2 fails**. 33.5% of seeds are near tangency patches;
  80% was predicted, and 89% was seen at 4800.
* [measured] The error grows faster than W: 0.49% of the quarter wrong at 4800, 3.0% at 7801. The domain-leak and
  missing-version shares of seeds grow (14 -> 24%, 1.6 -> 11%). Whole continuum pieces become wrong by propagation
  alone.

**The reduction point (orchestrator, from L30 WINDOW.md sec. 13 and L31 2.4c, not checked here).** c(W) carries one
global-minimality integer per corner level, and no local law fixes it. The exact grid determines c(W). So "the exact
grid from equations alone" is at least as hard as exact c(W).

How this sits with L29 [proved, sec. 1, Corollary 5]:
* In the piece system, the integer data (all c_v, hence c(W)) are outputs of least action. Given correct domains and
  versions, no integer is free. Least action is global, so this does not contradict "no local law".
* The free input in L29 is therefore not a list of integers. It is the geometry: which versions exist (tangency-point
  patches, split sub-patches) and where the domains stop (cell-precise, sec. 2).
* The 7801 data say this geometric input is not a small correction to the continuum map. It grows with W.
* A reduction of type (i) in this system would have to bound that geometric input by a short per-level list. I do not
  have a candidate list. That is the open problem this line leaves.
