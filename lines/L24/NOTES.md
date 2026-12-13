# L24 running log

Brief: repair of Annals Lemmas 10.2-10.3 (R1-R4). Write-up: `LAP.md`. Scripts import L23's literal construction
(`lines/L23/annals_odo.py`, `annals_web.py`) through `l24common.py`, which adds a global evaluator g_C(x) for all
x (from the Lemma 10.1 cocycle; checked against L23's glued g on T0 and its six neighbours).

## 2026-12-13, session 1

Read: docs/lines.md (L20, L21-L23), lines/L23 (scripts, logs), L20 general_repair.md secs. 1-2, referee_8 secs. 1-2,
L9 PROOF.md sec. 0, Annals LaTeX secs. 4, 7-10 (scratch copy, not committed).

Numbering note: counting environments in the LaTeX (definitions share the theorem counter) gives sec. 9 as Def. 9.1
[d.comp], 9.2 [l.gluing], Def. 9.3 [d.O0], 9.4 [l.Oancestor], 9.5 [l.osym], 9.6 [l.induct-adjacency], 9.7
[l.odomboundarystring], 9.8 [l.otile], 9.9 [l.otileR], 9.10 [l.hasodom]. L23's docstrings use other numbers for
sec. 9 (e.g. "Def. 9.2", "Lemma 9.6 conclusion" for what is 9.3 and 9.10 here). Sec. 10 numbers agree.

### Idea 1: g as a local minimum of the subtiles' global extensions
G_S := the affine image of g_{C_i} that agrees with g on T(S). Lemma 1: Lap g(x) = Lap G_S(x) + Σ_{y ∉ T(S)} (g - G_S)(y).
So g <= G_S near x gives Lap g(x) <= Lap G_S(x) <= 1.
- `minform.py` [cert]: MT0 (g <= G_S on all of T0, each subtile) holds for all 4024 circles c <= 1500 (22,348
  subtiles), log `minform_1500.log` (also 600). MLOC (local form at k >= 2 points) likewise.
- Deviations at k >= 2 points are rigid: k = 2 all zero; k = 3 exactly one -1; k = 4 two; centre one extra.
- MT0 is NOT a global min formula: fails one step outside T0 (`viewD_33.log`, c = 33), and one level deeper
  (`mt0deep_100.log`: smallest generic C0 = (28, 49+20i), FD (25, 49+20i)).

### Idea 2: pair ghosts (toward R1)
`pairs.py 300` [cert]: for L/R/S pieces (levels 0-2), G_{p1} = G_{p2} at every neighbour across an edge whose two
squares are covered by the pair (197,488 edges); |D| <= 1 always. This implies L23's 10.2*. Where a square is
uncovered, D is 0 or a ±1 dipole, not determined by the pair: no pair-level rule can give the k = 3 value.

### Idea 3: ghost rule (equivalent to 10.3 at k >= 2)
`ghostrule.py 1500` [cert]: δ_S(y) = -1 iff edge xy is separating; holds everywhere except "corner" points (overlap
square + third subtile), where the overlap square must be assigned to the T_1 subtile of opposite sign to the third
subtile (the S-adjacent one). To c = 300 corner points occur only at FD circles.

### Idea 4: chains (THICK) — the mechanism behind k = 2 and the web
Chain = pieces of one circle with one global extension (left-lattice adjacent pieces form chains, Lemma 0).
- `thick.py` [cert]: every k = 2 non-centre interior point has a covering chain with x on a member boundary; no
  k = 3, k = 4 or centre point has one (asserted). c <= 120 at first; 600 run: `thick_py_600.log`.
  `thick.py 150 compose`: chains at S-adjacent seams = the parent-circle subtile + C_j-pieces of the other subtile
  (boundary strings); at T_1^±|T_m^± and T_1^+|T_1^- seams, smaller-circle chains from both sides.
- `thickweb.py` [cert]: every web point of every generic circle has a covering chain (pieces of T0 and its six
  neighbours). Fails at some FD web points (1412 of 3552 to c = 150), covered by Annals Lemmas 4.2/4.6. This is the
  conclusion of the Moreover clause of Lemma 9.8, whose printed justification is one sentence.
- `k3chains.py 200` [cert]: at every k = 3 point every chain covering x and three neighbours (x on a member boundary)
  has deviation exactly -1 at the fourth neighbour.
- `k3rel` (scratch): the chains at x and at the opposite seam neighbour are usually of different circles; no uniform
  right-lattice relation. Dead end for a one-line k = 3 proof.

### Idea 5: counting
Σ_period Lap g = 1 [proved, Lemma 10.1]. The predicted pattern also sums to 1 [proved via Pick + inclusion-exclusion,
given the topological count (*)]: generic tiles have T_1^+ ∩ T_1^- = c4 squares, exactly four k = 3 points, no k = 4,
centre k = 2 iff c4 = 0 (`counts.py`, log `counts_1500.log`). Hence a one-sided bound at the four (five if c4 = 0)
junction points, plus K2 and W, gives Lemma 10.3 by induction (LAP.md sec. 6). Central symmetry pairs the four
k = 3 points, so the sum gives L_a + L_b = 0 only.

### Status after session 1
- R1: Theorem W [proved given (M) = Lemma 9.8 Moreover, cited + cert], Lemma 10.2-GA [cert], K2 [cert + proved
  deduction]. The interior chain existence (K2) is not proved.
- R2: [proved] from MT0; MT0 [cert] only.
- R3/R4: reduced to a one-sided bound at four junction points per tile [proved reduction]; bound [cert] only.

## 2026-12-13, session 1 (continued): reduction to one pair lemma

### Idea 6: pairs bound the junctions
`k3pair.py` [cert]: at every junction (k = 3) and every c4 = 0 centre there is an L/R/S pair (pieces of depth <= 3)
covering N̄(x) with x on p1's boundary and at most one neighbour outside T(p1) across an uncovered edge. With the
pair lemma F (GA + |D| <= 1) this gives Lap >= 0 there, which with the counting (sec. 6.1) gives Lemma 10.3. Depth 2
suffices at junctions; the centres need depth 3. At k = 2 points pairs give equality at most but not all points (first
miss C0 = (33, 49+36i)); chains cover all of them.
=> Lemma 10.3 for every circle [proved] from: F (analytic, [cert]) + (M), K2-chains, (J), (*) (combinatorial, [cert]).

### Idea 7: S-adjacent seams as single string chains — false
`tsseam.py 200`: the boundary-string chain of the parent-circle subtile covers the whole S-adjacent seam in 288 of
912 cases. Sub-seams of the larger subtile bring in chains of other circles.

### Idea 8: R-pairs as staircases — false but bounded
`rstair.py 500`: for right-lattice pairs D = -(w·x)/c + p with p Λ-periodic [proved: a_{0i} - A w = -w/c], but
osc(p) is about 2.0-2.15 (c < 500), so D is not a staircase in w·x. Not a proof route.

### Idea 9: S-adjacent tile inside A's own tiling — false
`sadjpiece.py 150`: g - G_A = -1 at some vertices of T(R) for every adjacent subtile pair.

### Idea 10: ghost inheritance SG — true, closes half of F's induction
`sginherit.py 300` [cert]: at x ∈ ∂T, a subtile owning T's squares at x has the same ghost as T at the outside
neighbours (generic tiles, 15,072 checks; also when a seam ends at x). Decomposing the far tile h0 and using SG
proves F on one side. The other side (S-pair, seam of h0's decomposition ending at x ∈ ∂h0, y inside h0) is
the remaining gap: Lemma 9.6 does not let us decompose h (the parent-circle tile).

### Runs (generic circles; FD are Annals sec. 4)
thick 600: all 21,672 k = 2 points have chains, no junction/centre does. thickweb 400: all 33,904 web points.
pairs depth 3, c <= 200: no failure. Larger runs: runall.sh / runall2.sh (thick, thickweb to 1500; k3pair to 600).

### Changes after orchestrator notes (L23 d79637d, L21 d2d7b8c), for referee 12
- LAP.md sec. 2, (M) and the proof of W rewritten: (M) is now stated WITH the hypothesis N̄(x) ⊆ T0 ∪ T0' (false
  without it at seam ends, L23). W's proof handles seam ends (triple points of the tiling) with the diagonal pair:
  the tile owning two squares at x plus one of the one-square tiles. The proof of (M) needs L23's diagonal lemma
  (S2), which is open and assigned to L24.
- Sec. 5 (CNT): L21's Mass Lemma (lines/L21/R2_upper.md sec. 4) proves Σ_period P = 1 by Euler's formula, so the
  count (*) is no longer a separate input. With it, the sec. 6 reduction needs the one-sided bound at EVERY k >= 3
  point and at the centre when it is a k >= 2 point (L21's Route B). Secs. 3-6 are otherwise unchanged.
- Split: L24 keeps K2 chain existence / (S2); L21 takes the junction lower bound.

### Seam-end lemma (SE), agreed core with L21 (LAP.md sec. 8.1)
`seamend.py 300 3` [cert]: at all 115,008 seam ends (pieces to depth 3) the ghost G_A(y) - g(y) is 0 or 1. It is 1
exactly when A is a subtile of P, or A and P share squares, or x is the centre of a piece containing it. The naive
rule (1 iff A is a sibling of B and C) fails only at overlaps and piece centres. SE gives K3 and F's stalled half
(except at piece centres). It gives W and K2 only together with F for all touching pairs. LAP.md layout: the old
sec. 7 ("What fails") is now sec. 9; there is no sec. 7. Secs. 2-6 are unchanged since 3ae1984.

### Referee 12 fixes (docs/referee_12.md sec. 1), applied in one commit
F1 Lemma 0 for unit circles (slope difference = A·centroid difference). F2 (M)'s c_i = 1 case cited from the proof of
Lemma 10.2. F3 (M) stated in chain form. F4 FD identification listed as input FD-ID. F5/F6 the ghost rule is one
implication; edge fact (E) [cert, R12]. F7 CNT cites L21's Mass Lemma. F8-F10 the sec. 6.1 theorem lists W/(M), the FD
base and the restriction, uses (LB) at every k >= 3 point and the centre, and its induction statement is
"Lap g_C = P_C on Z^2". F11 symmetry remark for c4 = 0. Sec. 8.2: (LB) at k >= 4 is outside H(c); vacuous given
"no generic k >= 4 point" [cert].

### H(c): SG does not reduce to chains or to F (sgchain.py, log sgchain_150.log)
At SG configurations (x ∈ ∂T0, subtile S owning T0's squares at x, y outside T0), S's own chain covers the outside
neighbours in only about half the cases. In none of the rest is every outside neighbour across a covered edge of an
L/R/S pair (S, B'). So SG follows neither from chain existence (L25) nor from F on smaller pairs; it remains a
separate input of H(c).
k3pair 600 done: (J) holds at all 3,360 junctions and 108 centres (LAP 6.2 updated).

### Finite-type exploration for SE (time-boxed; LAP.md sec. 8.3)
- setype.py 150: fine types determine dev (0 conflicts), but the count is uninformative (it grows with the label paths).
- sestep.py 150: one-level inheritance dev(A) = dev(A') is exact when A' owns A's squares at x (15,408 cases).
  Changes happen only at crosses (x on a seam of A).
- seunit.py 100: descending to unit pieces loses the +1 (3,400 of 11,912).
- setrans.py 150: the ghost-matrix recursion is not a finite table (97 conflicting keys of 6,423, at T_1^± overlap
  entries; entries up to 2; keys still growing). Verdict: the route fails in this form.
- towerdepth.py 1500: running.

### Referee 12 addendum (040df37) fixes
(J) now states x ∈ T(p1) ∩ T(p2). The sec. 6.2 theorem lists its inputs and uses the form (J) at k = 3 + "no generic
k >= 4" (L21 Lemma 4T, proved). thickweb_1500.log is marked as in progress.

### L26 input (lines/L26/COMPARE.md sec. 3.5, 933677f)
L26 proves from W alone: at x ∈ ∂T, the sum over exits of G_S - g is 0. So SG's one-owner clause (and SE-inh) is
proved whenever x has exactly one outside neighbour. The split clause is equivalent to G_S(z_in) = G_S'(z_in), with
z_in the first ∂T vertex past the seam end. Consistent with FD-SG (LAP 8.5): at same-sign Ford ends both subtiles have
G_S(y) - g(y) = -1 outside.

### 1500 runs
seamend 1500 done (log committed). thick 1500 was killed (memory, running alongside others); to be rerun alone.
thickweb, sginherit and pairs 1500 are still running. ulcheck 300 done.

## Diamond corners + R13-1 transfer (LAP 8.5)
- diamondsg.py: SG one-owner clause at Diamond corners, sec. 4 normalisation, all k >= 2. dev = G_S(y) - g_k(y) is a
  degree <= 2 polynomial in (x1, k) per key (owner, side, r, end flags, exit, parities, rule indices, signs); each key
  vanishes on a 3x3 grid (2-D) or 3 values (1-D). k <= 80: 25,912 checks, 280 keys, all dev 0; last new key at k = 11.
  First version mislabelled the left unit parents (beta swapped) and expected the pieces to be disjoint; both fixed
  (D_lo ∩ D_hi = twin tile T_{k-2} + (0,2)).
- LAP 8.5: written the transfer argument (orbit [cited], equivariance + FD-ID [cited; cert], invariance of eps/dev
  [proved]). LAP secs 2-6 unchanged.
- junit_tc_600.log committed: (JC) at all 3,360 junction and 108 centre (x, y).
- thickweb_1500 and thick_1500 were OOM-killed again; both queued to rerun alone (runall4.sh, runall5.sh).
- diamondsg_300.log: 361,192 checks, dev 0, same 280 keys, last new key k = 11.
- Completeness made [machine-proved] (orchestrator: no range check alone): diamondz3.py encodes diamondsg's key in z3 LIA
  for symbolic k and proves P1 (pieces/twin overlap, k >= 3), P2/P2' (single-rule evaluation), P3 (one owner), P4 (every
  key in the 280-key list, all k >= 2), P5 (early keys absent for k >= 8), P6 (1-D keys: x1 affine in k), P7 (unit
  mixed differences = beta; the unit-parent lemma, also discharging R13-4). Degree correction: unit-owned keys have dev
  of degree <= 3 (fitted slope depends on k), so 1-D keys use >= 4 values; 2-D keys are all diamond-owned (degree 2).
  Non-vacuity: diamondz3_mut.py (every key realised by the encoding, beyond the data for non-early keys).
- R14 sec. 11 fixes to LAP 8.5: (a) explicit degree bookkeeping including the owner's fitted affine part (one block);
  (b) Diamond transfer uses only rho (L23 10.4) + shifts (chains related by -(17+12i) + 24 + 24i = 7 + 12i); conj
  dropped; Ford: whether rho + shifts suffice is flagged as unchecked (conj would inherit L23 10.4's gap).
- Ford orbit: C_pq = (q^2, 1, 2pq) for all reduced p/q (Annals 4.1); vertical shift reduces to 0 <= p < q, rho + horizontal shift gives the line Re z = 2. So rho + shifts suffice for Ford too; conj unused.

## (LE) (LAP sec. 9; "What fails" is now sec. 10)
- lecheck.py (reads L23/L25/L26 copies from a scratch dir, read-only): all 58,464 corner configurations to c = 150 are
  ONE left-lattice step along F's own line parent (same circle, lam = +-v(line, C), slope +-a(line, C)), 16 classes.
- lesym.py: symbolic proof in the Prop. 5.4 frame for all (p1, q1, p2, q2), q_i >= 1. Uses only Prop. 5.4 (+erratum),
  Lemma 5.1 (a), (b), flips between C0 and its Ford parents, Def. 9.3 placements (L23 9.6). No line flip, no engine,
  so L21's slot-3 caveat does not arise. Mutants: opposite-inside pairing 4/4 fail, printed a30 inconsistent, wrong
  flip 4/4 fail. Library commits read: L23 1e54d57, L25 13db1b7, L26 b748164, L21 faf8a42.
- LAP 9 rewritten as an assembly per orchestrator: c > 4 cited (R14 secs. 10/12, L23 10.13), c = 4 finite cert (lecheck tallies 44,576 c(F) = 4 configs), lesym/lecheck as independent check.
- (SS) LAP 9.1: sssym.py (sympy relation table both q-orders + 704 z3 queries unsat; mutants: 8 real failures at same-sign ends, 20/20 table entries load-bearing); sscheck_1500 census (c = 4 finite cert).
- (DS) LAP 9.2: dsz3.py (D1-D3 unsat all k; seam ends only at the tips; mutants + numeric k <= 40 cross-check).
- Container restart killed background jobs; junit_1500 had finished (N = 1 at all 49,216 junction + 1,072 centre configs); lecheck_300 1,275,456 all one step. thick/thickweb/pairs_d2 1500 requeued sequentially (runall6.sh).

## (N1) (LAP sec. 10; "What fails" is now sec. 11)
- Not provable by a finite table: tower depth unbounded, x's interface position 1-8 to c = 600 (nfs.py POS).
- Proved: (N1) ⟺ (FS) (only one split level; same-sign ⟺ line neighbour, fordiface.py z3, all q, c = 4 opposite ends
  are triple points). Diamond excluded via (DS) + (W2). Missing lemma (NG) stated; TR transition rule observed (kept /
  entered), C1-entry case forced to the line by Apollonian bookkeeping.
- Container restarts (~every 20-40 min; likely the thick 1500 memory spike) kill background runs: thick 1500,
  thickweb 1500, pairs_d2 1500 are not feasible in this environment. Committed certs stay at thick 600, thickweb 400.
- LAP 10.4 Theorem 10.3: (P) + base (B) => (N1), no (W2) below level 0; dcz3.py proves the Diamond continuation (two-square boundary vertices = tips + poles; poles descend to same-sign ends of the c = 4 tile).
- fcz3.py: Ford continuation (line-facing sides keep both squares in one block until the same-sign seam end). Fixes LAP 10.4 base clause (B) for A Ford: 216 Ford-Ford towers to c = 600 split one level below A.
- LAP 12: L31 shift table. offsetmech.py (mechanism 294/294), diamondp.py (p = LPS periodic part), shiftcircles.py; Diamond conjecture (k-1)/(8(k+1)); no curvature-only closed form.
- R15 fixes applied: SS-1 (9.6D clause), SS-2 (transfer), SS-3 (c = 4 exhaustive), SS-4 (sssym docstring), LE-1 (lesym = proof of record), LE-2 (c = 4 proved), DS-1 (dsz3 D0 no pinch point), DS-2, (W2) citation L27 a749e2b.
- LAP 12 update: Diamond shift confirmed out of sample at k = 5 (shiftoos.py); excess law 292/294 (shiftlaw.py); L31 window (-3/2,1/2) cut the k = 5 contacts (s = 389/720).
- LAP 13: Ford dominance Lemma A (induction, sympy corners), Corollary B (minimisers x1 in qZ), Thm 13.1 R1' <=> wall touching (identity 1/8), Thm 13.2 line agreement => zero saddle; fordwall.py, fordline.py.
- LAP 13.4 Diamond minimisers (diamondmin.py z3), 13.5 global step: local deficit identity, data F(0,Y) in {0,1} attains 0, minimality obstruction (web cells), open.
- LAP 13.6: Lap F = 2 + Lap g_C <= 3 (translation); u_R irrelevant (Lemma 2); refined Lemma 6; Thm 13.3 wall touching <= no undercut channel to another sink side.
- LAP 13.7: channel condition false at 85/91 wall records (W = 4800, full grid); single-function minimality route refuted.
- LAP 13.8: wall touching is not k_v-minimality; lowering a wall record alone is inadmissible off the wall in 91/91 (wallpin.py).
- LAP 13.9: Lemma 13.5 (zero saddle <=> wall parabolas meet at the cross row); (T_k)+(Z_k)+(M_k) => (T_{k+1}); M_k is L31's free per-level abscissa; data 224 pairs, one component of 89.
- LAP 13.10: joint least action (pairs, component, all wall, all owned) blocked by free-cell boundaries, not the wall; isolated #1 = band X(X-L), #470 = P_5 with missing neighbours.

## PROVENANCE of the W = 4800 inputs (wallchannel.py, wallpin.py, wallpin2.py, walldeficit.py, wallchain.py)
- L29 branch commit used: 2b2bf92 (origin/claude/line-L29-pieces).
- w4800_patches.json: `git show 2b2bf92:lines/L29/data/w4800_patches.json > w4800.json`
  sha256 be9b4b369aa5297ff44ec320b9bd09210f23ab34f427792d59e7944a4a4eb8b9.
- own4800.npz: `git show 2b2bf92:lines/L29/data/w4800_patch_owner.npz > own4800.npz`
  sha256 cccfd038fdf6108d728ac11a2d232549256d0917f62eaa4c69b6ae1299538302.
- U4800.npy (U* quarter, shape (3600, 2400), int64, min -5762400, max -12):
  `git worktree add --detach L29WT 2b2bf92; pip install scipy; python3 ucheck.py L29WT U4800.npy`.
  ucheck.py calls L29's common29.load_identity(4800): it reads lines/L1/data/w4800_h7200.q.2bit.xz (the verified
  identity e, H = 7200), solves the quarter Poisson problem and rounds, then checks Lap U = e exactly.
  sha256 1a76c37db74d4493d0dda4abaf2b7e8ecaa2a06f117889bd8fe62bf2ce8bd9fc.
- Certificate (ucheck.py, log ucheck_4800.log), independent of the loader's own check:
  - (1) Lap U = e;
  - (2) e <= 3 and U <= 0;
  - (3) L29 Lemma 7 / Dhar: all 8,640,000 quarter cells burn, so U is the LEAST admissible function, U = U*.
  PASS.
- Stale run entries removed from .gitignore: thick_1500 (tests THICK chains at k = 2 to c = 1500), thickweb_1500
  (web chains, M in chain form, to 1500) and pairs_d2_1500 (pair lemma F at depth 2 to 1500) were killed by container
  restarts (memory) and are not feasible here. Their empty/killed logs were deleted. The committed certificates stay at
  thick 600, thickweb 400, pairs to 300 (pairs_300.log) and depth 3 to 200 (pairs_d3_200.log).
- LAP 13.12: wall touching on both walls, cert 3001/4800 (tcheck.py); routes (1) Y-side mirror and (2) raise/lower
  analysed, neither proves it.
