# Referee report 24 (R23): L29 PIECES.md sec. 1b, the chain behind "the grid is exact"

Object: `lines/L29/PIECES.md` sec. 1b at 1f1518f (secs. 1 and 3c for context), with `psys.py`, `exp_cont.py`,
`lsys.c`, `lsys2.c`, `lsys3.c`, `lsys4.c`, `peel.c`. Read on branch `claude/referee-23` (ea8669b, which contains
1f1518f). Scripts and logs: `analysis/referee_24/`.

## 0. Verdicts

| claim | statement | proof | code | verdict |
|---|---|---|---|---|
| Lemma 2 (admissible => >= U*; theta* exists) | true | complete for "G >= U*"; existence of theta* needs two unstated hypotheses (2.1) | n/a | PASS WITH FIX |
| sec. 1b preamble "U* exists: nonempty and closed under min" | true | incomplete: needs a lower bound (u_R) | n/a | PASS WITH FIX |
| Lemma 7 (peel) | true, and true under the weaker hypothesis G >= U* (3.2) | complete | `peel.c` is WRONG on quarters with odd W or odd H (3.3); its per-round check turns that into an abort, never a wrong grid. No committed run is affected (all even). | statement PASS; peel.c FAIL (fix supplied) |
| Theorem 4 (a), (b), end point | true | complete for the Jacobi map Phi; the asynchronous kernels need one more sentence (4.2) | all four kernels stop only at an admissible grid (4.3) | PASS WITH FIX |
| Theorem 3 (criterion) | true | complete | `psys.criterion` matches | PASS |
| Chain step "final grid = U*" | true | valid | certified at runtime by peel.c's check | PASS, but see 5.1: it says nothing about the piece system |
| 3c "if V overshot, the final comparison or a burning test would detect that" | false | | | FAIL (5.2); replaced by a direct check, run at 600 and 4800 |
| `results/cont_runs_new.jsonl` W = 4800 row, `criterion_fail_cells: 0` | false as data | | sentinel artifact of the code at 15c6372 | FAIL (5.3): must be annotated |
| 3c list of identity-derived inputs | incomplete | | | PASS WITH FIX (6) |
| W = 600 start-independence demo, clean copy | reproduced exactly (pops, wrong cells, sub-patches); extended to criterion-failing delta = 0, 1 | | | PASS (7) |

What is **proved** (by an argument I checked): Lemma 1, Lemma 2 (with 2.1), Theorem 3, Theorem 4 (with 4.2), Lemma 7
(also in the stronger form 3.2), Lemma 6 (read in passing, correct). What is **certified** (exact computation compared
with a verified identity): the W = 600 runs (reproduced here from a clean copy), the W = 4800 run (log only, not
rerun, per the brief), and the hypothesis "start V is a lower bound" at 600 and 4800 (computed here, 5.2:
floor V <= U* on every cell at both).
What is only **code-reviewed and tested**: that lsys2/lsys3/lsys4 implement Theorem 4's updates (4.3).

## 1. Setting

Finite grid, sink outside, Lap = sum of 4 neighbours - 4 x centre, sink = 0, admissible = integer with Lap <= 3.
The quarter code uses mirror neighbours; for even W (H) the mirror of the last column (row) is itself, for odd W (H)
it is the column (row) before it. The runs in the 1b cert table all have W, H even (300 x 450, 600 x 900, 4800 x 7200).

## 2. Lemma 2

Statement: G admissible => G >= U*. True: U* is the least admissible function, so this is the definition.

2.1 Existence. Two places assume more than they state.
* Sec. 1b: "U* exists and is admissible: the admissible set is nonempty and closed under min." Nonempty and
  closed under finite min does not give a least element of an infinite set. The missing step is a lower bound:
  Lap(G - u_R) <= 0 with G - u_R = 0 on the sink gives G >= u_R for every admissible G (minimum principle), so each
  coordinate is an integer bounded below, its infimum is attained, and the min of the finitely many attaining
  functions is the least element. The bound is already in Theorem 4; it should be cited here. FIX: one sentence.
* Sec. 1, Lemma 2's second part (theta* exists): needs (i) every domain D_v nonempty (else c_v = -inf and k_v is
  unbounded below; there is no least theta), and (ii) A nonempty. (ii) is stated ("if A is nonempty"); (i) is not.
  The code satisfies (i): `exp_cont.build` skips empty eroded domains, and block groups are nonempty by
  construction. FIX: add "every D_v nonempty" to the hypotheses (table row of Lemma 2 and Theorem 4).
* A nonempty is not automatic for this system (a domain where every version has Lap F_v > 3 at some interior cell,
  with no free cell there, makes A empty; 193 of 800 random systems in my tests did not converge within 3000 Jacobi
  steps, see 8). For the runs it
  is witnessed a posteriori: a run that stops has produced an element of A. That is how 1b uses it; correct.

## 3. Lemma 7 (the peel)

3.1 Proof check. For admissible G, with e = Lap G:
* G - 1_A is admissible iff deg_A(p) >= e(p) + 1 on A (off A the Laplacian only drops). Correct.
* Dhar's unburnt set is the largest set with that property (a set with the property is never burnt; survivors have
  it). Correct. Tested against brute force over all subsets on 2x2 to 3x4 grids (240 cases, all equal).
* If G != U*, A' = argmax(G - U*) has the property. Correct, but note the proof as written goes through
  "min(G, U* + M - 1) is admissible", which uses admissibility of G. See 3.2 for a proof that does not.
* G - 1_A >= U* by Lemma 2. Termination: the sum drops by |A| >= 1 per round and is bounded below. End: all cells
  burn, and an admissible all-burn G equals U*. Complete.

3.2 Stronger statement (new, proved here). **If G >= U* (admissible or not), the unburnt set A lies inside
{G > U*}, A is nonempty iff G != U*, and repeated peeling ends at U*.**
Proof. Put D = G - U* >= 0, e* = Lap U* <= 3.
(a) A' = argmax D, M = max D >= 1. For p in A': e_G(p) = e*(p) + sum over grid neighbours of D(q) - 4M
<= 3 + M deg_A'(p) + (M - 1)(4 - deg_A'(p)) - 4M = deg_A'(p) - 1. So A' has the survival property and A ⊇ A'.
(b) Let B = A ∩ {D = 0}. For p in B: deg_A(p) >= e_G(p) + 1 = e*(p) + 1 + sum_{q~p} D(q), and
deg_A(p) <= deg_B(p) + #{q ~ p : D(q) >= 1} <= deg_B(p) + sum_{q~p} D(q). So deg_B(p) >= e*(p) + 1 on B, i.e. U* - 1_B is
admissible. By minimality of U*, B is empty.
So each round keeps G >= U*, and the end (all burn) forces A' empty, i.e. G = U*. QED.
Tested: 1983 random non-admissible G >= U* on grids up to 12 x 10, every round's unburnt set inside {G > U*}, every
peel without the check ended at U*.
Consequence for the chain: what the admissibility check really certifies is G >= U* (via Lemma 2). When G < U*
somewhere (then G is never admissible), the peel without the check ends at a wrong grid: 1993 of 1993 such random cases
did. So the check is necessary for G of unknown provenance, and an admissible input is sufficient.

3.3 Code: `peel.c` is wrong on quarters with odd W or odd H. When cell c burns it does `un[j]--` once per slot of c's
neighbour list that points at j. The decrement must be the multiplicity of c in j's list. On an odd quarter the mirror
cell (last column or row) has its inner neighbour in two slots, but that neighbour has the mirror cell in one slot, so
the mirror cell's unburnt count is decremented once instead of twice. The mirror cells then burn too rarely, the
unburnt set is too large, and G - 1_A can be non-admissible.
* Test (`small_tests.py`, part 2c): symmetric admissible G on quarters of 9 shapes. Original peel.c: 30/30 correct
  with W, H even; 53/53 ABORT ("not admissible") when W or H is odd. Patched copy
  (`analysis/referee_24/peel_fixed.c`, 5-line diff, decrements by the multiplicity): 83/83 end at U*.
* Why this is not a wrong result anywhere: peel.c re-checks Lap G <= 3 at the start of every round (the check is
  really there, line 21, and `psys.peel` calls it with `check=True`, so exit 2 raises). A buggy round either aborts at
  the next check or leaves an admissible G, which is >= U* by Lemma 2. The buggy burning burns a subset of what true
  burning burns, so "all burn" under the buggy test implies all burn under the true test; with admissibility that is
  U*. So peel.c's output, when it exits 0, is U*; when the bug bites, it exits 2.
* Scope: every exp_cont.py run in PIECES.md / RERUN.md has W and H even, so no committed number is affected. Any
  future peel at W = 3001 or 7801 (odd, both used elsewhere in L29) would abort. FIX: apply the patch, or reject odd
  quarters in `psys.peel`.
* Minor: `psys.peel` compiles `peel` only if the binary is missing (no mtime check, unlike `solve_c`). A stale
  scratch binary from an older peel.c would be used silently. FIX: same mtime test as `solve_c`.

Statement and proof: PASS. Implementation: FAIL on odd quarters (safe failure), PASS on even quarters.

## 4. Theorem 4 (Kleene from a lower bound)

4.1 Proof check.
* (b) need(p) <= G(p) iff Lap G(p) <= 3 (integers), and need(p) <= G(p) iff need(p) <= every term of the min, iff
  need(p) - F_v(p) <= k_v for all v covering p and need(p) <= g_p if p in R. This needs every cell covered (stated).
  Correct.
* (a) theta <= theta* => G_theta <= G* => need_theta <= need_theta* <= G* <= each term of the min defining G*.
  Correct. Needs theta* to exist (2.1).
* End point: increasing, bounded by theta*, integer, so it stops; the stop is a fixed point, hence in A by (b), hence
  >= theta*, hence = theta*. Correct.
* Start u_R: floor(u_R) - 1 <= U* (proved: U* - u_R superharmonic, 0 on the sink; the -1 absorbs float error), so
  theta0 = (kmax(lb), lb) <= theta_env <= theta*. Correct; `real_lower_bound` and `exp_cont` build exactly this.

4.2 Gap: the kernels do not iterate Phi. lsys2 relaxes free cells by a worklist between version passes; lsys3/lsys4
raise one cell's unknowns at a time (k_v <- max(k_v, need(c) - F_v(c)) for one c). The file headers say "any order of
Theorem 4's safe updates converges to it"; PIECES.md does not prove it. The proof is one line and should be added:
any update theta <- theta v N' with N' <= N(theta) coordinatewise keeps theta <= theta* by (a); each such update is
monotone and integer, so the run stops; it stops only when no cell violates, i.e. Phi(theta) = theta, i.e. theta in A,
hence theta = theta*. Every kernel update is of this form (need computed from the current G, which each kernel keeps
equal to G_theta: checked below). FIX: add the sentence.

4.3 Code: does every solver stop only at an admissible grid?
* `psys.System.solve` (numpy): returns only when `need > G` is empty on all cells. Yes.
* `lsys.c`: recomputes G from (k, g) each iteration, scans all cells, breaks only at viol = 0; at maxit it writes
  it = -1 and `solve_c` raises. Yes.
* `lsys2.c`: the inner worklist touches only free cells, but the break is on a full scan of all cells. Yes.
* `lsys3.c`, `lsys4.c` (tail): stop when the worklist is empty. Invariant: every violating cell is queued. Initially all
  cells are queued; a popped cell is either non-violating or made non-violating (all its unknowns raised to need);
  violation at c can only be created by a rise of a neighbour's G, and every change of G (at the popped cell, and at
  each cell whose argmin version was raised; non-argmin raises do not change the min) pushes the neighbours. The
  neighbour relation is symmetric as a set relation on the quarter (also at mirrors), so pushing nb[c] reaches every
  cell whose sum contains G[c]. The invariant holds; the stop is admissible. No maxit: if A is empty these run forever,
  which produces no output. lsys4's bulk phase only exits into the tail, which pushes all cells again. Yes.
* `ceil4` on negatives: `-((-a)/4)` with C truncation is ceil for a < 0, `(a+3)/4` for a >= 0. Correct.
* Overflow: G, k, g int64; F int32, and `add_group` falls back to int64 only off-disk while `solve_c` asserts int32.
  At 4800, |U*| ~ 1e7, fine. INF = 2^60 cannot reach a sum since every cell is covered (`finalize` raises otherwise).
* Python does not re-check Lap G <= 3 after `solve_c`; peel.c's first-round check does it at runtime. So step 1 of the
  chain is certified per run, not only argued.
Tested (`small_tests.py` part 3): random systems on grids up to 13 x 13 (disjoint rectangular domains, 1-4 versions
each of three kinds, free cells, sometimes free cells overlapping domains); in every converging trial all four C
kernels and the numpy solver give identical theta; lowering any single k*_v or g*_p by 1 breaks admissibility
(theta* is least); starts at theta_env and at theta_env minus noise give the same end point; random theta <= theta*
satisfy Phi(theta) <= theta*; Phi(theta) = theta iff admissible on random theta. Counts in 8.

Verdict: PASS WITH FIX (hypothesis "D_v nonempty", and the one-line asynchronous argument).

## 5. The chain to "final grid = U*", and what each link needs

| link | needs | status |
|---|---|---|
| 1. solver stop => G admissible | Theorem 4 (b); kernel stop test | proved; code checked (4.3); runtime-checked by peel.c round 0 |
| 2. G >= U* | Lemma 2; G admissible | proved |
| 3. peel ends at U* | Lemma 7 with G admissible (or 3.2 with G >= U*); peel.c correct | proved; peel.c correct on even quarters, aborts on odd (3.3) |
| 4. final grid == identity, every cell | verified identity | certified per run |
| 5. pre-peel output IS theta* | Theorem 4 end point; start <= theta*; kernel performs only safe updates | proved for u_R; for V needs lb <= U* (5.2) |

The chain is valid. Link 4 alone already certifies the final grid; links 1-3 explain it.

5.1 What "the grid after the peel is exact" says about the piece system: nothing. Lemma 7 (or 3.2) brings ANY
admissible G, for example G = 0, to U*. Test: from G = 0 the peel reaches U* on every grid tried, in exactly
max|U*| rounds (225 rounds on 31 x 40). So the sentences "exactness of the final grid needs only termination" and
"the grid after the peel is exact" (3c) are true but are not evidence about the system; they must not be counted as a
result of it. The informative numbers are the pre-peel ones: `solved_wrong_cells`, `solved_max_excess`, and the peel
cost (`peel_rounds`, `peel_cells_lowered`). At 4800 these are 51127 cells, +10, 10 rounds, 122566 cell-units, versus
roughly max|U*| rounds from a trivial start. PIECES.md should say this in 1b and 3c.

5.2 FAIL: 3c says of the V start "If it ever overshot, the end point could differ from theta*; the final comparison or
a burning test would detect that." Neither detects it. If theta0 is not <= theta*, the run ends at some admissible
theta >= theta0; that grid is still >= U*, the peel still ends at U* (5.1), and the final comparison still reports 0
wrong cells. Where the criterion fails (4800: 1167 cells), theta* != theta_env and theta* is not known, so
`solved_wrong_cells` > 0 cannot be told apart from an overshoot either. The only check is on the start itself:
lb <= U* cellwise gives k0 = kmax(lb) <= c = theta_env part and g0 <= U*, hence theta0 <= theta*. That check needs U*,
which every [cert] run has. I ran it (`vcheck.py`, lb built exactly as `exp_cont.py --start V`):

| W | identity | cells | V non-finite (u_R used) | cells with lb > U* | max(lb - U*) | max(V - U*) | log |
|---|---|---|---|---|---|---|---|
| 600 | brute (idempotent, burning PASS) | 135000 | 4 | 0 | 0 | 0.0 | `vcheck_600.log` |
| 4800 | L1 `w4800_h7200.q.2bit.xz` | 8640000 | 3 | 0 | 0 | 0.0 | `vcheck_4800.log` (5.5 min) |

The start V lies below U* on every cell at both widths, so theta0 <= theta* holds. It is tight: max(V - U*) = 0.0,
so V touches U* somewhere. A future width could overshoot by rounding, which is a further reason to log this per run.

So the 4800 statement "the pre-peel output is theta*" is [proved, given kernel correctness] with its start hypothesis
now [cert], not [measured]. FIX: replace the sentence, and log max(lb - U*) in every `--start V` row.

5.3 FAIL (log): the W = 4800 row of `results/cont_runs_new.jsonl` has `"criterion_fail_cells": 0`. That run used
`--skipcrit`, and at 15c6372 the code set `E = -1` everywhere under `--skipcrit`, so the field reads 0 by construction.
4e4cc6d changed it to null, after the run. The 0 is contradicted by `solved_wrong_cells: 51127` (Theorem 3 with
criterion 0 would force 0) and by the 1167 of PIECES.md sec. 3. Anyone reading the log as data would read a
Theorem 3 certificate that does not exist. FIX: annotate or rewrite that field as null. Also: no row records `start`,
`minpiece`, `maxpairs` or `catW`, so the u_R and V rows of the start-independence demo (rows 7 and 12) are told apart
only by their iteration counts. FIX: add these keys.

## 6. Sec. 3c: inputs that came from identity data

Checked against `exp_cont.py`, `catalog.py`, `cont29.py`, `prep.py`, `common29.py`:
* Catalogue: correct as stated. Note what it carries: `Canon` takes the pattern P.p, lattice P.lat, Hessian P.A and
  also P.beta, P.gamma of one identity patch. beta enters the version enumeration only modulo A Z^2 + Z^2 (all
  translates t, all integer m in the window), gamma is absorbed by k_v; so the identity data used is the residue class,
  which is part of "the pattern". Correct to count it under the catalogue.
* K, delta, block, minpiece at 4800: correctly declared as tuned.
* Missing from the list:
  1. **At W = 600, K = 2 and delta = 3 were also chosen after criterion scans that read U*** (RERUN.md rows "criterion
     table over delta" with K = 1, 2, 3; PIECES.md sec. 3 tables). Sec. 4 lists them as "inputs that suffice at
     W = 600" with "no integer data"; that is true of the inputs but hides that they were selected with U* in view.
     Same status as at 4800; it should be said.
  2. The continuum parameters `cont29.BASE = (d=6, D=4, WD=4, NL=12, wall_min=1e-3)` and the fill size
     max(4, W/1200) passed to `ueval.add_fills`. I could not establish from L29 how they were chosen. If they were
     tuned against identities (for example by comparing V with U*), they belong on the list; if not, say so.
  3. The Hessian match tolerance 1e-7 in `exp_cont.match` and `maxpairs` (3e7 default, 1e9 at 4800). Harmless at the
     reported runs (`pieces_too_many_pairs: 0`), but they are knobs.
  4. Benign, for completeness: the quarter shape is read from U (`Hq, Wq = U.shape`), equal to qdims(W, H); H = 1.5 W.
* "Not identity-derived: the start V" is right in the sense of data flow, but its use as a lower bound is now
  certified with U* (5.2), which is fine for a certificate and should be labelled so.

Verdict: PASS WITH FIX.

## 7. W = 600 start-independence demo, clean copy

`git archive HEAD | tar -x` into a scratch dir, empty `$L29_SCRATCH`, `ulimit -v 4 GB`, nice.

Brute-force identity: `600x900 brute: idempotent PASS, burning PASS`. Continuum map: 4449 pieces (RERUN.md: 4449).
Rows in `analysis/referee_24/rerun600_rows.jsonl`. Common keys equal RERUN.md: pairs 1809706, versions 1601,
dom_cells 56866, free_frac 0.5788, criterion_fail_cells 0, pieces 48 / 17.

| start | kernel | iterations / pops | solved_wrong | after_peel_wrong | sub-patches | committed log |
|---|---|---|---|---|---|---|
| u_R | lsys3 | 225,527,416 | 0 | 0 | 29/29, 78449 cells | row 7: 225,527,416, identical |
| V | lsys3 | 18,924,750 | 0 | 0 | 29/29, 78449 cells | row 12: 18,924,750, identical |
| u_R | lsys (Jacobi) | 10686 | 0 | 0 | 29/29 | RERUN.md: 10686, identical |

Reproduced exactly. Caveat on what this demonstrates: at 600 the criterion holds (0 fails), so theta* = theta_env is
known from U* and both runs are certified to end at it by comparison. The demo tests the kernels, not Theorem 4: the
theorem's content (the end point does not depend on the start) is only visible where the criterion fails, as at
4800, and there only V was run. So I ran the informative version: W = 600, K = 2, delta = 0 and 1 (criterion fails on 1233 and 119 cells),
lsys3, both starts (`startdep600_rows.jsonl`):

| delta | start | pops | solved_wrong | max excess | peel rounds | peel cells | after peel | sub-patches |
|---|---|---|---|---|---|---|---|---|
| 0 | u_R | 114,089,900 | 7961 | +8 | 8 | 15722 | 0 | 27/29 |
| 0 | V | 16,957,693 | 7961 | +8 | 8 | 15722 | 0 | 27/29 |
| 1 | u_R | 159,745,924 | 6108 | +5 | 5 | 11645 | 0 | 27/29 |
| 1 | V | 17,972,107 | 6108 | +5 | 5 | 11645 | 0 | 27/29 |

Where theta* != theta_env, the two starts give identical pre-peel statistics (wrong cells, excess, peel cost), and
these match the committed rows 2 and 3 (7961, 6108). Only summaries are logged, not the grids, so this is equality of
the reported statistics, not a cell-by-cell grid comparison; with 5.2 (V <= U*) the theorem says the grids are equal.

## 8. Own small-grid tests

`analysis/referee_24/small_tests.py` (logs `small_tests_400_s11.json`, `small_tests_400_s12.json`). Independent parts:
identity by explicit toppling e = stab(6 - stab(6)); U* by cell-level least action from floor(u_R) - 1, checked
Lap U* = e on 10 shapes from 1 x 1 to 31 x 40; own Dhar peel, own Phi.

Two runs, `small_tests.py 400 11` and `small_tests.py 400 12` (L29_SCRATCH in scratch):

| test | cases | failures |
|---|---|---|
| U* by own least action vs toppling identity, 10 shapes | 10 | 0 |
| peel from G = 0 ends at U*, rounds = max abs U* | 10 shapes | 0 |
| Dhar survivors = largest set with the survival property (brute force over subsets) | 480 | 0 |
| Lemma 2 on random admissible G (min of shifted quadratics and U* + c) | 480 | 0 |
| peel.c on random admissible G, full grids up to 20 x 30: ends at U*, rounds equal own peel | 200 | 0 |
| peel.c aborts (exit 2) on a non-admissible input | 200 | 0 |
| peel without the check, G >= U* non-admissible: unburnt set inside {G > U*}, ends at U* (3.2) | 3978 | 0 |
| peel without the check, G < U* somewhere: ends at a WRONG grid | 3979 | 3979 wrong (as expected) |
| quarter Lap (psys neighbour table) = full-grid Lap on symmetric G | 9 shapes x 10 x 2 | 0 |
| quarter peel, W and H even: original peel.c ends at U* | 60 | 0 |
| quarter peel, W or H odd: original peel.c | 100 | 100 aborts (bug 3.3) |
| quarter peel, patched peel_fixed.c, all parities | 160 | 0 |
| random systems: converged (theta* found from u_R start) | 607 (193 did not converge in 3000 steps) | |
| lsys, lsys2, lsys3, lsys4 end point = numpy solve | 4 x 607 | 0 |
| theta* least: each single k*_v - 1 (and g*_p - 1, first 20 free cells) breaks admissibility | 607 | 0 |
| Theorem 3: criterion <=> G(theta*) = U* (188 true, 419 false); theta* = theta_env when true; theta* >= theta_env always | 607 | 0 |
| Theorem 4 (a): random theta <= theta* gives Phi(theta) <= theta* | 3035 | 0 |
| Theorem 4 (b): Phi(theta) = theta iff admissible, random theta | 3035 | 0 |
| starts theta_env and theta_env minus noise end at theta* | 1214 | 0 |

No counterexample to Lemma 2, Lemma 7, Theorem 3 or Theorem 4 was found. The only defect found is peel.c on odd
quarters.

## 9. Fixes requested (for L29)

1. 1b preamble: cite the u_R lower bound for the existence of U*.
2. Lemma 2 / Theorem 4 hypotheses: add "every D_v nonempty".
3. Theorem 4: add the one-line argument for asynchronous safe updates (4.2).
4. peel.c: decrement by multiplicity (patch in `analysis/referee_24/peel_fixed.c`), or refuse odd quarters; recompile
   on source change in `psys.peel`.
5. 1b and 3c: state that "exact after the peel" holds from any admissible start and is not a result about the system;
   report pre-peel numbers and peel cost as the result.
6. 3c: replace "the final comparison or a burning test would detect that" by the start check lb <= U*; quote 5.2.
   Optionally upgrade Lemma 7 to 3.2.
7. Log: null the 4800 row's `criterion_fail_cells`; add `start`, `minpiece`, `maxpairs`, `catW` keys.
8. 3c list: add items 6.1-6.3.

## 10. Follow-up: L29's fixes (14d7376, df8d363; merged at f7c553e on claude/sleepy-newton-ik980m)

Checked from a clean copy (`git archive f7c553e`, empty `$L29_SCRATCH`, 4 GB limit).

**Item 2, peel.c fix and tests: CLOSED.**
* L29's `peel.c` is my patch (comment wording differs only).
* `test_peel.py` from the clean copy: 8 shapes (9x13, 10x13, 9x14, 10x14, 11x17, 12x18, 31x45, 40x61; 6 with W or H
  odd), from G = 0 and from min(0, U* + t) where admissible: all end at U*, exit 0.
* Mutation: the same test with the pre-fix peel.c (a4545fa) fails (peel aborts with exit 2, CalledProcessError). So the
  test discriminates. This also showed the new mtime rebuild in `psys.peel` works (the swapped source was recompiled).
* My own quarter test (`small_tests.py` part 2c, run with L29's peel.c in the "fixed" slot,
  `small_tests_l29peel.py`, seed 21): 84 symmetric admissible G on 9 shapes, all parities: L29's peel.c ends at U* in
  84/84; the old one aborts on 55/55 odd cases.

**Item 4, start check logged: CLOSED.**
* `exp_cont.py` now writes `start_max_lb_minus_Ustar = max(lb - U*)` in every solve row, computed on the actual lb
  (V or u_R) before the solve, plus `start`, `minpiece`, `maxpairs`, `catW`.
* The new W = 300 row has the key (-4). The 600 and 4800 values in PIECES.md are cited from my `vcheck.py`, which is
  correct (0 at both). Older rows lack the key; that is acceptable since the cert for them is vcheck.
* The 3c sentence is replaced and now says the peel and the final comparison would NOT detect an overshoot. Correct.

**Item 5, no "exact after the peel" claim as piece evidence: CLOSED, with two small wording residues.**
* 1b now says exactness after the peel is no evidence about the pieces, and names the pre-peel numbers, the peel cost,
  and the sub-patch count as the evidence, conditional on the start check. 3c and the summary say the same.
* Residue (a), summary line 19: "The Dhar peel takes any admissible grid to U* (Lemma 7). Consequence: integer data are
  outputs of least action, not inputs." The consequence does not follow from Lemma 7; it is Corollary 5 (uniqueness of
  the least element). Reattach it to Corollary 5. Not a false claim about evidence, but a non sequitur.
* Residue (b), sec. 3 near the 4800 run: "with `--skipcrit` the JSON field criterion_fail_cells is not computed (it
  prints 0)". Stale: the row is now null and the current code prints null. Say "printed 0 in the code at 15c6372; the
  row has been set to null".

**Skim of the rest: CLOSED unless noted.**
* U* existence via the u_R bound (1b preamble): correct.
* Lemma 2 hypotheses (D_v nonempty, A nonempty, A witnessed by termination): correct; table updated.
* Theorem 4 asynchronous argument: matches my 4.2; table row updated. Correct.
* 4800 row `criterion_fail_cells`: set to null in the log. Correct (see residue (b) for the text).
* 3c input list: K and delta at 600 declared as chosen with U* in view; BASE and fill size declared identity-informed
  (from L14's seed.py, chosen partly against identities); match tolerance and maxpairs listed as non-binding knobs.
  This answers sec. 6 in full. I did not audit L14's NOTES to confirm the provenance; it is L29's statement and is the
  conservative reading.
* The "max|U*| ~ 1e7 rounds from a trivial start" figure at 4800: order of magnitude consistent with my small grids
  (rounds = max|U*| exactly, about 0.18 x W x H there, which gives about 6e6 at 4800 x 7200). Fine as "roughly".
* New sec. 3d (rgen versions) is outside this brief; not refereed.

Verdict on the fix round: all requested fixes CLOSED; two one-line wording residues (a), (b) in item 5's area,
neither affecting a claim.

## 11. L29 "catalogue from construction" (dfd66ce, fd12bad; merged at 1a2f614): PIECES.md 3e, gen_catalog.py, PREREG_catalog.md

Claim [cert]: every circle Hessian of the W = 600 catalogue (9/9) and of the 7801 catalogue (468/468, K = 400) has its
sandpile pattern reproduced exactly by LPS's odometer (L23 `annals_odo.py`), in one common orientation; 100% of patch
cells generated at 600, 98.90% at 7801.

Verdict: **PASS WITH FIX.** The comparison is correct, discriminating for most circle Hessians, and not satisfiable by
construction in general. Two framing points must change: about a quarter of the circle weight is matched by
construction (11.2), and "generated" for the integer-Hessian pieces and for the Hessian list is overstated (11.4).

Scripts: `analysis/referee_24/gen_catalog_r24.py` (gen_catalog.py unchanged plus referee tests, log
`gen_catalog_r24_600.log`), `gen_null_7801.py` (log `gen_null_7801.log`).

### 11.0 Rerun
`gen_catalog.py 600 ../L23/annals_odo.py` from a clean copy of 1a2f614 (empty scratch apart from the cached brute
identity): output identical to `results/gen_catalog_600.txt` (summary line and circle rows, apart from timing).
annals_odo's own checks (Def. 9.3 build, global_check) pass for every circle used. The 7801 run was not repeated (its
segmentation at 7801 is large); 11.2 uses its committed circle list.

### 11.1 The map and the affine-difference argument
* Hessian -> circle: c0 = 1/(a + b - 2), c0 x centre = c0 (a - b, 2c). I did not rederive LPS's convention, but a wrong
  map would not survive the discriminating rows of 11.2 (shuffle null 0 for 424 of 468), so it is validated
  empirically where it matters.
* c -> c - k: adding k XY (k integer) leaves the function integer-valued, the Laplacian unchanged (Lap XY = 0) and the
  lattice {v : A v in Z^2} unchanged. Pattern-preserving. Correct.
* g -> U = g + (X(X-1) + Y(Y-1))/2 adds 2 to the Laplacian, matching "Lap g + 2". Correct.
* Lattice consistency: the search compares only one fundamental domain of the DATA lattice. That suffices only if the
  generated pattern, pulled back by the found (S, t), is periodic under the data lattice. Not checked by the script.
  Checked here: in the found orientation, all 9 W = 600 rows agree on a block of 3 periods x 3 periods. With one
  minority cell per period (11.2) a lattice mismatch would show inside one fundamental domain anyway.
* Affine difference [proved, in the identity orientation]: equal Laplacian patterns and equal Hessians give a
  difference D = (integer affine) + (periodic) with Lap D = 0; a periodic discrete-harmonic function is constant
  (maximum principle on the torus), so D is affine; integer values at 0, e1, e2 make it integer affine. Translations by
  lattice vectors change F only by integer affine functions (A Lambda in Z^2), so translations reduce mod Lambda and
  the version sets {F(X - t) + m X} coincide, including after the K window, which acts on the same linear parts.
  This needs S = identity (or a symmetry of the pattern). Identity is in every row's match set, so it holds. A
  reflection S with S^T A S != A would NOT give equal version sets; the argument must name the identity orientation,
  not "a common orientation".

### 11.2 Could it pass vacuously or by construction? Partly yes.
The pattern's mean is a + b = 2 + 1/c0 and the lattice is a function of A (L15 `lps_lattice_hnf`). If the pattern
has two value levels with a single minority cell per period, then given its value multiset it is fixed by the lattice
up to translation, and any arrangement matches.
* W = 600 (all 9 rows, data patterns): the four c0 = 4 rows have multiset {0: 1, 3: 3}: forced; a random shuffle
  of the data values matches in 100% of trials (they also match in all 8, or all 4, orientations). The other five
  (c0 = 9, 12, 12, 9, 33) are discriminating: shuffle match rates 0.06, 0.005, 0, 0.005, 0 (200 shuffles each).
  For c0 = 4 the only information left is the multiset (3 multisets of 4 values in 0..3 have sum 9).
* W = 7801 (468 rows, generated patterns, equal to the data by the match): 22 forced, all c0 = 4, carrying 26.1% of
  the circle-Hessian cell weight (weights: L15 patterns.json cells, summed over its widths; approximate). Of the 446
  others, 424 have shuffle match rate 0 (40 shuffles), 8 below 0.05, 14 in [0.05, 0.25), none above.
* Orientation criterion: weak by itself. Forced rows match every orientation; most others match all four diagonal sign
  flips. The common orientation is decided by the rows that match only {I, -I}. Not vacuous, but "one common
  orientation" is less evidence than it sounds.
* Mutants (W = 600): changing one generated residue value by +1 or -1 (6 residues x 2 signs per row, or all
  residues for c0 = 4) makes the search fail in every case: 8/8 for each c0 = 4 row, 12/12 for the others. The test
  is not satisfiable by construction once a value is wrong.
So: real evidence for about 74% of the circle weight; for the c0 = 4 Hessians (26%) the match only confirms the
multiset. PIECES 3e should say this.

### 11.3 The pre-registration
* Timing: `gen_catalog.py` with the W = 600 result was committed at 22:55:12, `PREREG_catalog.md` at 22:55:45. The
  file says the text was sent to the orchestrator about 22:52, before the run. I could not confirm that from the
  orchestrator transcript (the last 100 events do not reach back that far). Follow-up: the orchestrator reports from
  its own log that L29's message "Pre-registration for 'catalogue from construction', stage W=600, before running" was
  queued at 22:52:09Z, the first results message at 22:56:14Z, and that PREREG_catalog.md matches the message text.
  Status: confirmed by the orchestrator (not re-read by me). Fix 5 of 11.5 is closed.
* The mirror deviation is not a change of criterion. annals_odo enumerates one side (c0 x1 > 0); a mirror Hessian
  (b, a, c) is looked up as its mirror circle, and the search still runs over all 8 signed permutations. The
  normalisation SW (S -> S . swap) only relabels the found orientation; it adds no freedom. I checked SW against S8's
  ordering: diagonal (sx, sy) . swap = antidiagonal with the same (sx, sy), index + 4, and back. Correct.
  It does rest on the reflection symmetry of the LPS construction, which is standard but should be cited.

### 11.4 What still comes from data
Correctly listed in 3e: tangency-point Hessians (0.956%), "other" (0.110%), the 9 circle Hessians absent from
annals_odo at K = 400 (0.032%). Missing or overstated:
1. **Which Hessians are in the catalogue.** gen_catalog takes the Hessian list from the data segmentation and only
   checks each one's pattern. A catalogue from construction would enumerate circles up to K and let the continuum
   select them; that has not been done. The claim is "patterns from construction", not "catalogue from construction".
2. **"Generated: 100% at 600, 98.90% at 7801" counts unit circles and the band (77.4% of cells at 600, 55.7% at
   7801) as "trivially generated".** gen_catalog never compares them. They are integer-Hessian quadratics with trivial
   lattice and constant Laplacian (a + b), so the claim is true, but it has no LPS content and was not checked. Report
   the compared share separately: 22.6% at 600, 43.2% at 7801.
3. K = 400 was chosen to cover the data's curvatures.
4. Not done (stated in 3e): building the generated catalogue and running exp_cont / crit_stream on it. Until then the
   downstream equality is [proved by 11.1] only for the identity orientation, which holds.

### 11.5 Fixes requested
1. 3e: report the forced share (c0 = 4: 26% of circle weight at 7801, 4 of 9 rows at 600) as matched by construction.
2. 3e: report the compared share separately from the trivially generated integer-Hessian share.
3. 3e: rename to "patterns from construction"; the Hessian list is from data.
4. gen_catalog.py: add the periodicity check (data lattice vs generated lattice in the found orientation) and a
   mutant self-test; state the affine argument for the identity orientation.
5. PREREG: have the orchestrator confirm the 22:52 message time in its log.

## 12. L29 identity-free W = 600 run (f877e36, relabelled 8b188ac, e1099cd; merged 4ab060c): PIECES 3f, idfree.py, PREREG_idfree.md

Claim: pre-registered; with no identity data consumed at solve time, the PRE-PEEL least solution equals the verified
identity's U* on all 135,000 quarter cells (0 peel rounds). Hessians from the continuum map (48 pieces >= 200 cells,
48/48 patterns generated: 39 annals circles, 9 integer quadratics); start floor(u_R) - 1; K = 3, delta = 3,
block = 32, minpiece = 200.

Verdict: **PASS WITH FIX** on the computation (leakage-free, bound proved, comparison independently certified,
reproduced). **NOT VERIFIED** on the pre-registration timing (12.1). The result is in-sample in its tuning (12.2 end).

### 12.1 Pre-registration timing: not verifiable from git, and internally inconsistent
* `PREREG_idfree.md`, `idfree.py` and `results/idfree_runs.jsonl` were added in ONE commit, f877e36 (23:07:51 UTC).
  Git cannot show the pre-registration preceded the run.
* The file says the text was sent to the orchestrator "at ~23:08 UTC, before idfree.py was written or run". That is
  after the commit that contains the result. Either "~23:08" is loose (the message would have to be earlier than
  23:07:51 minus the run time: about 2.5 min with a warm continuum cache, 9 min cold), or the order is not as stated.
* "First and only run" cannot be checked from the repository (the results file is append-only but was created in the
  same commit).
* I could not find the message in the orchestrator's recent transcript. FIX: the orchestrator should state the queue
  times of L29's pre-registration message and of its first result message; if the pre-registration is not before the
  run, relabel 3f as [cert, not pre-registered].

### 12.2 Leakage
Static read of idfree.py and every module it loads (cont29, ueval, fill, l10core, leftwall, wallexact, wallfamily,
pieces, seam, seam_solver, gencat, segment (exact_data only), inspect_patches (lps_lattice_hnf only), exp_cont (build
only), catalog, psys, common29, qpipe, sandpile.core):
* The continuum chain (L14 ueval and L6/ustar modules) reads no data files; its only file I/O is its own pickle
  cache. The JSON files in lines/L6/ustar are written only by those modules' `__main__` blocks.
* gencat imports prep.segmentation but `generate` never calls it; exp_cont.build receives a zero array for U (shape
  only); Canon reads the generated (A, beta, gamma, p, lattice).
* load_identity is called only after the solve and the peel.
Dynamic audit (`analysis/referee_24/idfree_audit.py`: sys.addaudithook on every open and subprocess, wrappers on
load_identity, brute_full, prep.segmentation), twice:
* warm continuum cache (`idfree_audit_600.log`): before load_identity, the only non-library opens are the continuum
  pickle and the solver/peel temp files; subprocesses gcc, lsys3, peel. No identity-like path, no brute_full, no
  segmentation call.
* cold continuum cache (`idfree_audit_600_cold.log`, continuum rebuilt): same, no identity-like path. (The fill step
  runs in a 4-process pool whose children are not audited; fill.py has no file I/O.)
* Clean rerun from an empty scratch (12.5): the brute-force identity did not exist until after the solve; the log
  shows it being built after the continuum map and the solve.
So no identity or identity-derived DATA reaches the solve. Identity-informed CHOICES that reach it:
1. L14's BASE/fill constants (disclosed);
2. K = 3, delta = 3, block = 32, minpiece = W/3 (disclosed as informed by earlier scans);
3. **annals K = 400** in `gencat.init(annals, 400)`: chosen in the catalogue round to cover the data's curvatures
   (sec. 11.4 item 3). Harmless here (all 48 Hessians generated, curvatures far below 400), but not on the disclosed
   list. FIX: add it.
4. limit_denominator(1000) and the 1e-9 exactness tolerance: knobs, not binding (48/48 exact).
5. The code itself (version enumeration, erosion, blocks, the min-of-versions system) was developed at W = 600 with
   the identity in view.
**In-sample caveat.** W = 600 is the width at which every one of these choices was made (sec. 3 scans, RERUN.md).
The run shows that the fixed rule reproduces the identity with nothing read from it; it does not show that the rule
generalises. FIX: state this in 3f, and pre-register the same frozen rule at an unseen width (for example W = 601,
900 or 1200) before running it.

### 12.3 The bound
floor(u_R) - 1 with u_R the real solution of Lap u = 3, u = 0 on the sink (`real_lower_bound`, quarter DST solve):
* Proved: U* - u_R has Lap <= 0 and is 0 on the sink, so U* >= u_R (minimum principle; sec. 2.1). floor(u_R) - 1 is
  then <= U* provided the float error of u_R is below 1.
* The float error is not bounded by a proof in the code, but: max |Lap u_R - 3| = 5.2e-10 on the quarter, the
  minimum distance of u_R to an integer is 4.3e-8, and directly max(floor(u_R) - 1 - U*) = -4 (`certify_ustar_600.log`).
  Independently, burncheck (Lemma 8, sec. 13) certifies floor(u_R) - 1 recurrent at 600 x 900, hence <= U*, without
  U*. So the bound is proved up to float error and certified by recurrence. PASS.
* Used as: theta0 = (kmax(lb), lb), so k0 <= c (theta_env) and g0 <= U*: theta0 <= theta* (sec. 4). Correct.

### 12.4 The comparison
* load_identity(600, 900) takes the brute-force identity (`solver/brute`: idempotence and burning test) and U by
  quarter Poisson plus rounding, asserting Lap U = e.
* Independent certificate (`certify_ustar.py`, own code, full grid): U = rint(Poisson(e)) has Lap U = e exactly,
  Lap U <= 3, and every cell burns in my own Dhar pass on Lap U. By Lemma 7 (sec. 3) that is U = U*. Its quarter equals
  load_identity's U. So "equals U* on every cell" is against a target certified twice by independent code. PASS.

### 12.5 Rerun
Clean copy (`git archive` of the merged branch at b56a39e, which contains 4ab060c), EMPTY scratch, 4 GB limit:
`python3 idfree.py 600 ../L23/annals_odo.py`, 9 min 14 s in total (continuum 71 s, brute force after the solve).
Output identical to the committed row except timings: 48 pieces, 48/48 generated (39 + 9), 49,826 versions,
6,269,130 pairs, 61,508 domain cells, free 0.5444, 192,081,414 pops, pre-peel wrong 0, excess 0/0, peel 0 rounds,
post-peel wrong 0. PASS.

## 13. L29 Lemma 8, recurrence by burning, the repair, burncheck.c (0ee132b, merged eef2fda): PIECES 3g

Verdict: **Lemma 8 PASS. "One burning pass decides recurrence" PASS. Repair PASS WITH FIX (termination was asserted,
not proved; proof below). burncheck.c PASS** (independent implementation agrees; four code mutants all caught; it
never reads U*).

### 13.1 Lemma 8 and its proof
Statement: o integer on the grid (sink = 0, the same convention as U*), recurrent := every nonempty A ⊆ grid contains
p with Lap o(p) >= deg_A(p) (deg_A = number of neighbours in A, with multiplicity on the quarter). Then o <= U*.
* Conventions match: U* is the least integer U, 0 on the sink, Lap U <= 3, Lap = sum of 4 neighbours - 4 x centre.
  The proof uses only Lap U* <= 3 and o - U* = 0 on the sink. "o <= 0 on the sink" in the orchestrator's summary is
  automatic: o is defined on grid cells and the sink enters as 0.
* Proof: D = o - U*, M = max D >= 1 (integers), A = argmax D. For p in A, neighbours in A carry M, others
  (including sink) <= M - 1, so Lap D(p) <= deg_A M + (4 - deg_A)(M - 1) - 4M = deg_A - 4, and
  Lap o(p) <= 3 + deg_A - 4 = deg_A - 1 < deg_A on all of A: A violates recurrence. Correct and complete.
  (It is the same computation as my sec. 3.2 (a).)
* Tested: exhaustive over o in U* + {-2..2}^n on 1x2, 2x2, 1x4, 2x3 grids (16,900 functions): 259 recurrent by the
  subset definition, every one <= U*. 240 random larger cases: 27 recurrent, all <= U*. (`lemma8_tests_s3.log`.)

### 13.2 One Dhar pass decides recurrence
Burning (p burns when Lap o(p) >= its number of unburnt neighbours, sink burnt) leaves the largest set A with
Lap o(p) < deg_A(p) on A (sec. 3.1: a set with that property never burns; the survivors have it). So all burn iff no
nonempty A violates, which is exactly the recurrence definition above. Correct. Tested: the 16,900 exhaustive
functions, Dhar verdict vs brute force over all subsets: 0 disagreements.
On the quarter, burncheck.c uses the multiplicity-correct decrement of the fixed peel.c (sec. 3.3, 10).

### 13.3 The repair terminates, and its end point is recurrent
3g says "repeat until every cell burns" and that lowering "never invalidates the certificate test, because the test is
rerun at the end". The end point is recurrent by the stopping rule, hence <= U* by Lemma 8: correct. But termination
is not argued, and burncheck.c has no round cap. Proof (new):
* r := U* - N with N >= max(U* - o) is recurrent and r <= o. (U* is recurrent: Lemma 7 with G = U*. Lowering by a
  constant raises Lap on boundary cells and leaves it elsewhere, and burning is monotone in e.)
* Claim: if r <= o and r is recurrent, the unburnt set A of o lies in {o > r}. Let B = A ∩ {o = r}. For p in B:
  deg_A(p) >= Lap o(p) + 1 = Lap r(p) + 1 + sum_{q~p} (o - r)(q) >= Lap r(p) + 1 + #{q ~ p in A \ B}, so
  deg_B(p) >= Lap r(p) + 1 on B: B violates recurrence of r unless empty.
* So o - 1_A >= r after every round; the sum of o drops by |A| >= 1 per round and is bounded below: the repair stops,
  after at most sum(o - r) rounds.
Tested: 240 random full-grid repairs, every unburnt set inside {o > r}, all terminate (max 6 rounds there), all end
recurrent and <= U*. FIX: add this argument to 3g.

### 13.4 burncheck.c
* Reads only meta.txt, nb.i32, G.i64 (and writes burn.txt, G.out.i64). It never reads U*. In certlb.py and
  test_burncheck.py, U* is loaded only to build test candidates or to report the gap after the certificate.
* Independent implementation (`lemma8_tests.py` part 3): my own full-grid Dhar on the symmetric extension, vs
  burncheck.c on the quarter, 9 shapes with all four parity combinations, 144 candidates (U*, U* + noise, sparse +1,
  floor(u_R) - 1 + c), checking the verdict, the exact unburnt count, and the repaired function cell by cell:
  0 disagreements.
* Mutants of burncheck.c, each caught:
  | mutant | verdict wrong | repair wrong |
  |---|---|---|
  | M1 decrement once (the old peel.c bug) | 84/144 | 100/144 |
  | M2 strict burn (e > un) | 137/144 | 142/144 |
  | M3 sink counted as unburnt | 94/144 | 107/144 |
  | M4 Laplacian sign flipped | 144/144 (repair never terminates; 5 s timeout) | |
* L29's gates (`test_burncheck.py`) rerun from a clean copy (a408398): ALL GATES PASS (U* and floor(u_R) - 1
  recurrent at 9x13, 10x14, 31x45, 600x900; 160/160 bump mutants rejected). Note that its mutants are all
  "U* + bump" functions, which Lemma 8 rejects for any correct checker; implementation mutants like M1-M4 above are
  the stronger gate and could be added.
* certlb.py 600 0 rerun from the clean copy: floor(V) not recurrent, 904 unburnt, repair 147 rounds, 421,163 lowered,
  0.5 s, gap max 294, mean 69.0, 0 cells above U*. Identical to 3g. (`l29_burncheck_rerun.log`.)
* Remark: floor(V) is <= U* everywhere at 600 (sec. 5.2) but not recurrent; recurrence is sufficient, not necessary.
  The repair costs 421,163 cell-units to turn the true-but-unprovable bound into a certified one.

### 13.5 What this changes for the 4800 run
The start for 4800 can now be a PROVED lower bound with no identity: the repaired floor(V) is recurrent, hence
<= U* (Lemma 8), so Theorem 4's end point is theta* without the vcheck of sec. 5.2. Two caveats:
* the repair at 4800 costs O(rounds x cells) with an unknown round count (147 at 600); bounded by the 13.3 argument
  but not predicted;
* the solver's correctness (sec. 4.3, code review plus tests) remains the only non-proved link to "pre-peel = theta*".

### 13.6 Fixes requested (secs. 12-13)
1. Orchestrator: the queue times of L29's idfree pre-registration and first result messages (12.1); relabel 3f if the
   pre-registration was not first.
2. 3f: add annals K = 400 to the identity-informed list; state the in-sample caveat; pre-register the frozen rule at an
   unseen width.
3. 3g: add the termination argument of 13.3.
4. test_burncheck.py: add implementation mutants (M1-M4).

### 12.6 Follow-up on 12.1 (pre-registration timing)
The orchestrator reports server queue times: L29's pre-registration message ("PRE-REGISTRATION, identity-free run at
W=600, sent before running") at 23:06:16Z; commit f877e36 at 23:07:51 (L29's clock); the result message at 23:08:01Z.
The pre-registration precedes the result by 95 s, which is enough for the warm-cache run (about 35 s of catalogue
plus solve, plus the cached continuum and the peel). Consistent with a pre-registration sent before the run, but it
cannot exclude that the run had started; the two clocks may also differ. Ruling: timing CONSISTENT, NOT PROVABLE.
With the in-sample caveat (12.2), the 600 run is a reproducibility demonstration, not a blind test; the orchestrator
is having 3f relabelled accordingly. The blind test is the 4800 pre-registration (bb9fa1f, 23:16, before its run),
not refereed here.

## 14. Last check: L29 4afb0a7 (relabel, termination proof) and ae14dd5 (idfree.py after the 4800 pre-registration)

### 14.1 4afb0a7: CLOSED
* annals K = 400 is listed among the identity-informed settings, with its history (raised from 200 after seeing the
  7801 catalogue). CLOSED.
* In-sample caveat stated: the 600 run "shows reproducibility, not a blind test"; the blind test is
  PREREG_idfree4800.md (bb9fa1f). CLOSED.
* Timing: "consistent with the record but not provable from it", with the times (message 23:06:16Z, commit 23:07:51,
  result message 23:08:01Z). Matches 12.6. CLOSED.
* L29's termination proof for the repair (3g). Checked line by line:
  - r recurrent with r <= o_0 exists: U* - N (U* recurrent by Lemma 7; subtracting N raises Lap only next to the sink,
    and burning is monotone in Lap). Correct.
  - With D = o_t - r >= 0 and B = A_t ∩ {D = 0}: for p in B, Lap o_t(p) = Lap r(p) + sum_{q~p} D(q) (the centre term
    vanishes since D(p) = 0; sink neighbours carry D = 0) >= Lap r(p) + deg_{A_t \ B}(p). Survival gives
    Lap o_t(p) < deg_{A_t}(p) = deg_B(p) + deg_{A_t \ B}(p). Hence Lap r(p) < deg_B(p) on B: B is forbidden for r,
    so empty. Correct.
  - So A_t ⊆ {D >= 1}, r <= o_{t+1}, sum(o) drops by |A_t| >= 1 per round, at most sum(o_0 - r) rounds. Correct.
  - Quarter: deg with mirror multiplicity, as in burncheck.c. Correct.
  It is the same argument as 13.3, written independently. CLOSED.

### 14.2 ae14dd5: idfree.py changed after the 4800 pre-registration
Diff bb9fa1f -> 4afb0a7 of `lines/L29/idfree.py` (`analysis/referee_24/idfree_diff_bb9fa1f_4afb0a7.patch`); no other
file the run executes changed in that range (exp_cont, psys, gencat, cont29, catalog, lsys*.c, peel.c, burncheck.c,
certlb.py, L23 annals_odo, L14, L6, L15, L1, sandpile, solver: no diff).
| change | affects the output? |
|---|---|
| kernel argument (default lsys3) | No: every kernel ends at theta* from a start <= theta* (sec. 4). It is in fact NEEDED to match the prereg: bb9fa1f's idfree.py hard-coded lsys3 while PREREG_idfree4800 says lsys4. The run must be invoked with `cert lsys4`. |
| disk mode for W >= 2000 (version values streamed to scratch) | No: same values, int32 storage. Only risk: `add_group` asserts int32 under disk mode, so an out-of-range group would abort the run, not change it. |
| stage logging, wall_seconds | No. |
| **maxpairs 10^9 -> 10^10** (argument to build) | **Possibly.** build skips a continuum piece (it becomes free cells) when versions x cells > maxpairs. Raising the cap can only ADD domains, which changes the system and hence theta*. The prereg does not mention maxpairs; the old value 10^9 was the effective rule at bb9fa1f. The change is inert iff no piece has between 10^9 and 10^10 pairs. At 4800 with K = 2.5 the whole system had 1.10e9 pairs with 0 pieces skipped; with K = 3 the total is estimated at ~1.5e9, so a single piece above 10^9 is unlikely but not excluded. |
| rule K, delta, block, minpiece; start (`cert` path, Lemma 8 repair); success test (pre-peel equality after load_identity) | Unchanged. |

Ruling: rule, inputs, start and success test are unchanged. One parameter that can change the system, maxpairs, was
raised after the pre-registration. FIX before the 4800 result is labelled as matching its prereg: report the largest
per-piece pair count (versions x cells) of the run, or `pieces_too_many_pairs` under the old cap 10^9. If it is
<= 10^9 the change was inert and the run matches its prereg; if not, label the run as deviating (one piece gained a
domain) and say which. Also log `kernel` (now logged) and `start` = cert in the result row.
