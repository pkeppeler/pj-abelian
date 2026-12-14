# Research lines

Each line runs in its own cloud session on its own branch, writes only under `lines/<ID>/`
(code, small data, `lines/<ID>/NOTES.md` = that line's running log), and reports to the orchestrator.
The orchestrator merges, synthesises into `FINDINGS.md`, and kills or redirects lines.
Common setup: `pip install numpy scipy matplotlib scikit-image mpmath && make -C solver`.

## Status

| line | session | branch | status |
|---|---|---|---|
| L1 | session_01Vp5YgWmqu1iWStDgT7HPGg | claude/line-L1-large-grids | DONE (994a15c merged): 34 widths to 16800; ratio 1.36280 +- 0.00006, beta 0.188932 +- 0.000038; 19200 lost to restart, not rerun |
| L2 | session_01Vp5YgWs3gXEuU9eC9UjXsF | claude/line-L2-seam-geometry | DONE (final 9c10714): verdict table, 71 seam points + 41 exact-contact points at 7200; all claimed deviations withdrawn |
| L3 | session_01Vp5YgUgE1NJhTySqYdCJNM | claude/line-L3-seam-solver | DONE: free-t exact system converges to constant tau, beta 0.18893923120 (final 335a826) |
| L3c | session_01Vp5YgWqJkus7EXbZc9pGs5 | claude/line-L3c-corner | DONE: corner closed and proved given seam laws (final c069c8a) |
| L5 | session_01Vp5YgVW6L2WWM6EokX8DiD | claude/line-L5-pillar | DONE (final 7065db9): square regime rigid given tau; 57 squares tau = 1.71473 +- 0.0002; 4800 pinch (1.36242, 1.36284] |
| L6 | session_01Vp5YgTgohp2ud5y2M7YZci | claude/line-L6-bounds | DONE (8c91bc1): tiling numerically complete; P_{-1/2} overlay within 4 cells at both W; summary in NOTES sec. 0 |
| L7 | session_01Vp5YgWyQvUyFYkuvQBiBY9 | claude/line-L7-derivation | DONE: lines/L7/derivation.md (H0-H5; seam laws reduced to contact graph) |
| L4 | local agent | (orchestrator) | DONE: docs/literature.md |
| L8 | session_01Vp5YgW1ySDMmFQDeQkU2ZC | claude/line-L8-lean | baa00ce merged (fdef8ca): top-wall hypotheses discharged, non-vacuity table. Feasibility 1610f53: seam theorems are uniqueness statements. Now: Lean witness W (closed form satisfies the laws), then yAbove, lTree/lLeft, wRootOff |
| L9 | session_01Vp5YgV5Vk4u7VvXkfKdQfT | claude/line-L9-transfer | PROOF.md two halves applied (cd9d18a merged): upper complete on trust base (a1 only); lower conditional on (a2) all circles |
| L10 | session_01Vp5YgTk8sjzBw6Fu6aNqPr | claude/line-L10-seam-fill | DONE (611f26e merged): construction, S1-S4 statement, Lemma G/T fixes refereed (3a) |
| L11 | session_01Vp5YgVWTAjAxS2f89hHi43 | claude/line-L11-containment | DONE (251745f merged): strict fans + Lemma Y on real pieces; orchestrator clean rerun identical |
| R3a | session_01Vp5YgVFvYSzmGK7tRHEAix | claude/referee-3a | DONE (cde9ae0 + follow-up f20a996, merged): no class A; B1-B3, C1-C5 closed (L10 d2f1c69, L9 dc9eec2) |
| R3b | session_01Vp5YgY1HZibisyS1yZSgPs | claude/referee-3b | DONE (e560ee2, 411fd6e; degenerate fans 0853b6f, merged): FI-Y B fixed by run (1210 rel.), FII-Y no issue |
| L12 | session_01Vp5YgUuCcmDxeM9HcMsMsW | claude/line-L12-apollonian | DONE (f698569 merged): relabelled vs de Rham 1947/1959; seam results (secs. 4-5) "derived here", family not found in literature |
| LIB (was L12-lit) | session_01Vp5YgVUHw4KDeq759rxedR | claude/line-L12-lit | librarian, full network: SWEEP.md 8362265 merged; requests routed via orchestrator (its brief forbids direct contact; push only to its own branch) |
| L13 | session_01Vp5YgULz8KKWD2xB7nPoCH | claude/line-L13-citations | Ford repair final (27c739b, merged): R7 fixes F1-F5 applied; PASS q<=64 |
| L14 | session_01Vp5YgYHqiwkmWpdbwRJp7H | claude/line-L14-generator | 28800 and 33600 both reproduced by orchestrator byte for byte; 33600 file committed in two parts (lines/L14/data/README.md). Idle |
| L15 | session_01Vp5YgUpBjmpQdngQQqQLR2 | claude/line-L15-patches | CLOSED (0ebddd1, tree imported): patches 76-78% exact, patterns = LPS, integer-data laws, defect lines exact; contact points (about 2 integers per patch) not predictable from the continuum; 22-23% of cells undescribed |
| L16 | session_01Vp5YgXZnQ7iNrGPzgixUDy | claude/line-L16-switchrow | CLOSED (6a66404): cW.tsv W=1..3000 + 4779..4830 certified (3052 rows); pre-registration v1 all inside predicted ranges; open: O(1) window = O(L) bound at one axis point |
| L17 | session_01Vp5YgVyoiBthBDNEjPzoJq | claude/line-L17-square | DONE (42a7603 merged): Kaiser L_m measured = (2m+1)(1-1/tau) +-1.2; rho=1 needs only a Lemma G variant + cell-level rigidity (9.3a); general rho not a theorem |
| L18 | session_01Vp5YgUVowEqZWwviXkDMG3 | claude/line-L18-fractal | CLOSED (3a0ca3f): one free integer per sub-patch; kink geometry fixed; MY defect lines = P0/Y0 lattice lines; records + RERUN.md committed, sec. A rerun byte-identical |
| R4 | session_01Vp5YgVnHAfN7YmgmGcMRwj | claude/referee-4 | DONE (5931f1c, 293d115, 9ef9116 merged): Theorem F B1+C1-C7; C1f sound; Annals Claim false as stated confirmed (A vs C1(a)(a2)); Ford q<=40 reimpl 490/490 |
| R5 | session_01Vp5YgUd4WMmcHLC34sqRhM | claude/referee-5 | DONE (ae5725f merged): Claim false as printed (v2-v4; no erratum), gap genuine; chain-induction repair for all Ford circles (q<=64 real, m<=40 synthetic); tile-free cert sound |
| L19 | session_01Vp5YgVcz5SNq9roFKHFZ42 | claude/line-L19-kaiser | DONE (05afd19, a5eb9fb, 18353ad merged; refereed by R6, findings closed): K1 proved mod C2 (no LPS); K2 = 1-1/tau conditional on (a2) |
| L20 | session_01Vp5YgUqkkErc28VQj5sps2 | claude/line-L20-maximality | DONE, refereed by R8 (no fatal error; R8 fixes applied in b3972fc, merged) (e9561f1 merged): Lemma A + Thm R proved; (a2) cert c<=600 (crosscheck PASS 1228 circles); G1-G5 cert c<=1500; G2,G3,G5 open in general |
| R6 | session_01Vp5YgVD2B6LQFSVLEttvgS | claude/referee-6 | DONE (fe7d132 merged): L19 no A; B1 Ustar=u_m, B2 Prop 5.1 second half; C1-C8; independent generator matches 85 sizes |
| R7 | session_01Vp5YgY2ahkzTn1zu2bFG6e | claude/referee-7 | DONE (ac3e9ee Ford PASS; 29b20dd diamond PASS, Lemma 4.5/4.6 inputs proved for all k) |
| R8 | session_01Vp5YgWQuKJCXgc1LtKZ2aY | claude/referee-8 | DONE (8edcb93, af66543, d4db37c merged): no fatal error in L20; single-tile G2-G4 proved, G5 reduced to abs(X)=2 (cert c<=1500); R8b: Lemma BR' PASS WITH FIX (applied), Lemma 4.4 drops out of (a2); Annals v1 Prop 2.3 fails at q=4, v1 Lemma 8.5 false |
| L21 | session_01Vp5YgY3DAAfLJo236xrRDF | claude/line-L21-chains | PAUSED (ab588df merged; STATUS at top of JC.md; Trellis covers the Annals statements). Resumable |
| L22 | session_01Vp5YgTgSNZAYdMJ9vEfbUX | claude/line-L22-finitetype | CLOSED (6aea76c): finite type fails for k>=3 (reach and square multiplicity grow linearly); 9 stable Sigma-component types; reduction lemma (NI, NI2 => Lemma L conclusion), cert to 1500 on both implementations, no proof for all c; no grouping avoids 3-chains |
| L23 | session_01Vp5YgWeXd4AsJ8UMQqAK8H | claude/line-L23-annals | PAUSED (0aa1fe2 merged; STATUS at top of REPORT.md; Trellis covers the Annals statements). Resumable |
| R9 | session_01Vp5YgVXiKgNL58M6Absych | claude/referee-9 | DONE (2b3e993 merged): L21 P1 holds as stated given cited inputs; no fatal error; fixes F1-F7 (minor/cosmetic) sent to L21; c.isolatetwin vertex-form remark resolved (no second Annals error); independent check PASS c<=1500 |
| R10 | session_01Vp5YgY8MxvqJ2fL3Xjmvie | claude/referee-10 | CLOSED (dfcec9d): L23 M1 CONFIRMED. Lemma 10.2 R/S half false (by hand, c=12 and c=28); proof of 10.3 fails at k=3, same-sign k=2, k=2 on boundary of T_1; 10.3 statement independently cert to 1500; errata confirmed; L half, R clause, and "10.2*" survive (unproved) |
| L24 | session_01Vp5YgUimoMdap3gKbJiJST | claude/line-L24-lap | PAUSED (edb210f merged; STATUS at top of LAP.md; Trellis covers the Annals statements). Resumable |
| L25 | session_01Vp5YgTtiZgxwT3GibhGNdV | claude/line-L25-chains | CLOSED (513200b): R17 status updates applied; (M) no open input; only (DF-b) for K2 open on paper |
| L26 | session_01Vp5YgTp1YUfJUU76DCD25W | claude/line-L26-comparison | DONE: (EF-4) corroborated to K = 1000 (392c3f9; 1500 OOM at ~14 GB, recorded). Retired |
| L27 | session_01Vp5YgUCvCFWExGuaCu14j2 | claude/line-L27-strings | PAUSED (aa0a2b9 merged; STATUS at top of W2.md; Trellis covers the Annals statements). Resumable |
| R11 | session_01Vp5YgX9tU3shUnm63n3QJM | claude/referee-11 | CLOSED (3a31fe3): P2 PASS WITH FIXES, P3 PASS, chain PASS WITH FIXES; no fatal error; (a2) needs only the lower bound of Lemma 10.3 plus Lap >= 1 on the web; independent recursion to 1500 |
| R12 | session_01Vp5YgXWNWaqNRVzRFXGuUC | claude/referee-12 | CLOSED. 310b925 + addenda 040df37, d845ff5: no FAIL. Theorem W PASS; sec. 6.2 PASS as reduction; ref12_seam 1500 PASS; Lemma 4T PASS, Cor. 1 FIX (argument supplied), Cor. 2 PASS, so (*) proved given cited 6.1 + c.applytop. Open list: (M) [needs S2], K2, junction bound |
| R13 | session_01Vp5YgUXriqV342Le7UxbHS | claude/referee-13 | DONE (030953a, 42ad6d8, 47bb51e): no FAIL; JC route non-circular, (O1) discharged by JC; no analytic statement open. Fixes R13-1..9 assigned |
| R14 | session_01Vp5YgUmPZAfRY1KMJm7UbZ | claude/referee-14 | CLOSED (12b8a11 + c417fe8): 7.9 circularity; sigma needs proof (sec. 9 items 1-6) |
| R15 | session_01Vp5YgTv4fijN6z531LDRf3 | claude/referee-15 | DONE (dbf42d8): round 2 incl. L27 W2 sec. 10 (DDU PASS WITH FIX, DFU PASS, DUg PASS given (W) cert) and 11.20 first read. Retired (context full) |
| R16 | session_01Vp5YgY6Y5cYjFNWsd48Fuz | claude/referee-16 | DONE, retired (context). Last: sec. 18 L24 14.5 AFF FAIL as stated, PASS WITH FIX k >= 2 (cc31fc6) |
| R17 | session_01Vp5YgVN1fsC6nj75RRLcrs | claude/referee-17 | DONE (c3268fb): 10.15 (1) PASS WITH FIX R18-1 (reduction sentence false, result holds; R16 sec. 8 missed it), (3)/(4) PASS, delta PASS |
| R18 | session_01Vp5YgXmxsGMwVeFmDMUzqj | claude/referee-18 | DONE (f1ce502): 9.6 PASS WITH FIX, 9.7 PASS WITH FIX, SHAPE chain y transport supplied; declined 11.16 (out of brief) |
| R19 | session_01Vp5YgYFqBDh8ZNFVS1KnhX | claude/referee-19 | DONE (c0796d3, e12f16a): FE 11.16 + DD 11.14 PASS WITH FIX (applied in ef0bcec); confirms T6 Ford edge sense proved for all q |
| R22 | session_01Vp5YgVpcocU5MwVQ9qYJdo | claude/referee-22 | ROOT4 base PASS, independent (517d62b). Retired |
| R29 | session_01Vp5YgXgXhj9nG2h6Q2bHEv | claude/referee-29 | DONE (d9b2677, 2e5d7b7; referee_30 secs. 1-8): bridge FAITHFUL; transfer MISMATCH resolved by Own.lean; A2 FAITHFUL; paper.md band-packing wording fix sent to P1. Retired |
| R30 | session_01Vp5YgULphdSmrXZApaWZYq | claude/referee-30 | DONE; follow-up cec5a20: theta_cusp vacuous (Lean proof), F1 open, F2 partly, F3 resolved |
| R32 | session_01Vp5YgY8KE7iPeh7Zsu8cGC | claude/referee-32 | Parts 1-3 DONE (8142379, 992b302; merged 9d5992b). No class A. L35 defs FAITHFUL; AnnalsThm12 FAITHFUL and implied by Trellis modulo B2 (band-circle identification unproved: fix via our own BandCC.lean + L8 bridge proof + CI diff); bridge lemmas B3/B4 proved in analysis/referee_32/R32Bridge.lean; L36 ports identical, A5 needs C7 lemma. Kept for follow-ups (BandCC, Theorem F statements) |
| L34 | session_01Vp5YgVKqCNbu7i9oWs3FQ2 | claude/wizardly-bohr-u8x2z6 | Solver scaling (separate project chat started by the user; writes lines/L34/). qid34.c = L14 qidc + built-in class certificate h == Lap(U0 + odometer), half the memory, indices to W ~107,000. Found c(3119) - c(3118) = 2. K7 eps test shelved (>= 100,000 core-hours). No GPU port. Plans 47,000 / 67,200 / ~94,200 on CPU, $100. Merged 7dd386a; also owns the certified c(W) table extension 3800 -> 4800 (pre-registered, PREREG_table.md) and an anatomy of exceptions (3119 jump, L31's 176 undecided widths) |
| RV1 | session_01Vp5YgVtKoaQy5fgVQZYq3Y | claude/referee-v1-verifier | REPORT IN (cb471e2, merged d7f1a84): verifier correct; 95,940 tests, 25/25 mutants caught, no disagreement with qid34 (1,500 small runs, 4800, 9600); 19200 pending. F1: (V, E) does not determine H when the middle is a band of 2s (W x H and W x (H-1) share the quarter), so records state W and H. Orchestrator: tests rerun 0 failures; stored 4800 identity PASS; full rerun incl. mutants in progress |
| L35 | session_01Vp5YgWDM3fz8zi51UeEB23 | claude/line-L35-convergence | Lean: Steps B and C (convergence, cap convergence) and CIL Lemma 3.1 / Thm 3.2; owns the shared viscosity definitions. Launched 20:21Z, full-network env |
| L36 | session_01Vp5YgXXTW26GG5zRcHpdER | claude/line-L36-identification | Lean: Step D (u = u*, top = h), on L33 topology and L35 definitions, LPS as named inputs until L37. Launched 20:21Z |
| L37 | session_01Vp5YgY64ZLFZPXoYzzkkKC | claude/line-L37-lps | Lean: C1, the LPS GAFA results we cite (Thm 5.5, Prop 2.8, Defs 5.6-5.8, Thm 7.1, Sec 7.2, Thm 7.2) and Annals C1(a) via Trellis plus our (a2) repairs. Launched 20:21Z |
| R28 | session_01Vp5YgX2cuEadFYVSHdMnPv | claude/referee-28 | DONE (c40b90b, 034a554, f8bc4b0, 5ac6d86 final): post-Diamond SLOPE [proved for all k >= 2]; parent-class patterns = LAP 14.10 parent class. Retired |
| R27 | session_01Vp5YgTzmh4gsGiH3ai61YN | claude/referee-27 | DONE: FD-ID PASS (sec. 10), NIT 5 closed (11.1); 11.27 (c) CLOSED (sec. 11), NIT 6-7 closed (secs. 12-13, 9a8c8c9); unit parity = origin convention. Retired |
| R26 | session_01Vp5YgVHJeSkkkCfMDXF7xq | claude/referee-26 | DONE (ae43e57): JC 2.54 F1-F9 closed, Cor. 2.54.1 PASS, 10 reruns identical, all mutants FAIL. Retired |
| R25 | session_01Vp5YgWZmsEwXTRNEWGHARA | claude/referee-25 | DONE: Lemma 10.4 PASS; Thm 10.3 superseded; post-Diamond tile part PASS for all k >= 2 (fad36a2). Retired |
| R24 | session_01Vp5YgWqBKyLC9SLedCJrxt | claude/referee-24 | referee_25 final (c58c37a): (P-chain) PASS given cited inputs. Retired |
| R23 | session_01Vp5YgXHb51JQo9zyt7atCu | claude/referee-23 | sec. 14 (d0a39ff): L29 relabel CLOSED; ae14dd5 vs 4800 prereg: only maxpairs 1e9 -> 1e10 may matter (inert iff max per-piece pairs <= 1e9). Standing by |
| R21 | session_01Vp5YgYMGLuJdyiSezTc7KK | claude/referee-21 | 2.49 (09c825e), 2.50 (1058083): B PASS [proved]; A PASS WITH FIX, row 10 open. Retired |
| R20 | session_01Vp5YgXEL6vD3wfkLHTm7Lw | claude/referee-20 | referee_21 complete (591e41a, 247cdf8): 2.47 PASS WITH FIX, 11.22-11.24 PASS WITH FIX. Retired |
| L32 | session_01Vp5YgVHeyHRYedH2KCDZQ6 | claude/line-L32-dt2b | 131df0f (prereg d81be0e): H_least refuted (phases pointwise incomparable; majority has larger mean excess 39/39); boundary layer special: 0/38 at 4800, 2/102 at 7801 (exactly the failures), conditional on a post-hoc corrected control (gate C mis-specified); standing by |
| L33 | session_01Vp5YgXQkg9QrXoAtAqzi4t | claude/line-L33-topology | 234 top theorems on green CI (de72397, merged a83007c): Lemmas T and G with placements, 11.4 corner sector, hfillD (both cusp patterns, sign wired), depth radius, patch closures, cusp case, (G3) bounds (seam P/Y, both walls, CornerBall), (B1) proved, Lambda re-proof, modelling package part 1 (A.6 and the E bookkeeping as theorems from FillLPS (c), FillPairs (b), SeamInput (a); Y-side Lemma G step graphs). R30 secs. 7-18: faithful, all satisfiable. In progress: R30 sec. 18 fixes (dd57731), A.8 for step graphs, P-side refactor, G0, matches, hQ, lemmaG_Q |
| P1 | session_01Vp5YgVm2GgyXycUJtPFQwq | claude/line-P1-paper | Appendix A and all mentions aligned with README wording (d44b70e, 21 pp); README inconsistencies J3-J5 queued for the README refresh; standing by |
| L28 | session_01Vp5YgWjvp1MBqv1hEnNrv2 | claude/line-L28-classes | DONE: CLASSES.md final (8e12bbb); P = 982 open; idle |
| L29 | session_01Vp5YgX6UpQZzmobwi4GdvV | claude/line-L29-pieces | PAUSED (210cada, PIECES.md sec. 6): exact at 300/600; 4800 certified counts; 7801 P2 failed, error grows with W; free input is piece geometry (versions, domains), no candidate law |
| L30 | session_01Vp5YgXTtgsd6ZGVDHwqSJH | claude/line-L30-window | PAUSED (9083f3c, WINDOW.md sec. 13): certified walls secs. 3, 6, 10, 11 + corner/ladder tests; proved Thm 6, Cor. 12.1; open: one global-minimality integer per level (L31 2.4c: no local law fixes it) |
| L31 | session_01Vp5YgVRG8HqCdgaXxw48Yq | claude/line-L31-recursion | CLOSED again 2026-12-14 after one scoped test (pre-registered 3090a20, result 97fde4e, RECURSION 2.8c): NO at W = 600 and 1000. Minimality refutations are never unions of whole piece domains; they cut pieces and use residue cells. Earlier: CLOSED (1e8cc9b, RECURSION 2.9) |

---

## L1: large grids and precise constants  (branch `claude/line-L1-large-grids`)

Why: models are now separated by ~1e-4 in the ratio (baseline `shoot.py` gives 1.362794; cap fit
1.36294 +/- 1e-4). We need the limit ratio and beta to ~1e-5 with honest error bars.

Tasks:
1. Quarter-symmetric verified solver: the identity is symmetric under both reflections, so work on
   ceil(W/2) x ceil(H/2) with mirror transfers (even W: the last column's mirror neighbour is itself;
   odd W: the centre column receives 2q from x = c-1 when c-1 topples q times, and sends q back).
   Same for rows. Burning test in the quarter domain. Validate cell-for-cell against `solver/fastid`
   on several sizes, both parities.
2. Better guesses: margin grew to ~1361 at 4800 with the plain pipeline; use the correction learned at
   the previous doubling and measure the guess error vs W. Report time and memory per size.
3. Compute H/W = 1.5 identities at W = 9600 and 14400 (more if feasible), plus non-doubling widths for
   finite-size fits. Measure cap, beta (centre crease height: last row of Y0 = (1,2,0) on the centre
   column), S(-1), S(-2) (P/Y contact points, see `legacy/code/seam.py`), and the pinch point
   (pillar death / band birth) at one or two widths.
4. Finite-size scaling: fit cap/W and beta vs 1/W with several ansaetze, quote the spread. State the
   limit ratio with a defensible error bar.
Deliverables: `lines/L1/` solver code, a table of (W, cap, beta, S(-1), S(-2), seconds), fits, compressed
identities if < 5 MB each (else keep only measurements and the derived seam JSON).

## L2: seam geometry measurements  (branch `claude/line-L2-seam-geometry`)

Why: the seam theory and the baseline model make specific geometric claims; test them at the highest
precision the data allows, and measure what a solver must reproduce.

Tasks:
1. Trace the P/Y boundary in the verified 4800x7200 and 7200x10800 identities. Test the 45-degree
   staircase at all scales (agentA's contour chord statistics), and whether P/Y creases are exactly
   straight segments between contact points.
2. Seam points S(p/q) for all fractions with q <= 12 (more if resolvable) in [-2, 0], at both widths;
   use the W difference to estimate finite-size error per point. Check every Farey contact law,
   wall law and the centre conditions with these errors.
3. Test the baseline model's assumptions directly: per Farey interval, the normalised mean (theta) and
   variance of X = xi + eta and Y = xi - eta of the seam, and the mediant split sigma(r). Is the shape
   parameter tau constant (= 1.7148)? Does sigma depend on r as the model says?
4. Quantify the ?-function structure: relation between S(c) and Minkowski ?(c) (or a two-coordinate
   analogue); scaling of S(0) - S(-1/n), S(-1) - S(-1 + 1/n).
Deliverables: `lines/L2/seam_points.json` (with error estimates), test tables, a short verdict per claim.

## L3: self-consistent seam solver  (branch `claude/line-L3-seam-solver`)

Why: the exact seam system (brief section 3.6) is believed to determine beta, but mesh solves drifted.
The baseline `shoot.py` closes it with an unjustified constant-tau interval shape and lands at
beta = 0.188939.

Tasks:
1. Understand `legacy/agentB_unfinished/{recur,shoot,verify,constT}.py`: where do th(r, t, s) (interval
   mean/variance as a function of a shape parameter t) and the split equations come from? Derive or
   refute them from the exact system. Is constant tau forced?
2. Build a solver for ?-type seam functions that treats walls, centre and additivity of integrals as
   hard constraints and resolves each Farey interval self-consistently (nested recursion, no linear
   interpolation closures). Success = beta stable under refinement depth and starting point.
3. Report beta with convergence evidence; compare to 0.1886 (measured, rising with W) and 0.188939.
   If the system is underdetermined, find the missing condition and say so.

## L3c: corner renormalisation  (branch `claude/line-L3c-corner`)

Why: the corner is self-similar (u -> lambda^-2 u(lambda x) - xi eta per unit of c), measured
lambda = 0.519 +/- 0.003, P/Y asymmetry decays 18% -> 0.4% over five levels. A closed corner equation
fixes the tail every global solver needs.

Tasks:
1. Formulate the symmetric corner limit (P/Y asymmetry -> 0) as a scalar equation for lambda from the
   exact seam laws (handoff next step: solve it with a universal mediant rule sigma(r), check existence,
   compare sigma = 1/2 and sigma = 1/(1+r); `legacy/agentC_unfinished/sigma.py` started this).
2. Solve it; compare with 0.519 and with the baseline's 'diagonal mode' lambda.
3. Linearise around the symmetric fixed point: decay rate of the P/Y asymmetry (measured ~0.4% after
   five levels). Compare with data.
4. Measure lambda more precisely in the 7200x10800 identity (levels c = 0..-5) to test the prediction.

## L5: square regime and the pillar  (branch `claude/line-L5-pillar`)

Why: pillar width/W = 0.4170 - 1.150 (rho - 1) and height/W = 0.4171 + 1.570 (rho - 1) are linear from
rho = 1, and the width reaches 0 at rho ~ 1.3625-1.3634, i.e. at the switch. If the square regime is
rigid (pieces move linearly in rho), the switch may be derivable from the square side.

Tasks:
1. Compute identities for rho in [1, 1.37] at W = 600, 1200, 2400 (finer rho steps near the end; use the
   from-coarse pipeline, or the 2400 pinch identities in `data/identities`). Measure width and height to
   the cell; test exact linearity (residuals vs W) and the intercept at rho = 1.
2. Identify the pieces bounding the pillar (expect P0 left/right along vertical creases, Y0 above/below
   along horizontal creases) and fit their linear parts and constants as functions of rho. Are they
   linear in rho? What drives the motion?
3. Derive the rates (1.150, 1.570) and the intercept from the piece geometry, without numerology.
4. Pinch-off: does pillar death coincide with band birth in the limit (gap ~2 rows at finite W)?
   At death, is the pillar top exactly at beta of the band side?

## L6: continuum formulation and rigorous bounds  (branch `claude/line-L6-bounds`)

Why: a provable bracket on the ratio is a solid result on its own, and the continuum problem needs to
be pinned down for any derivation.

Tasks:
1. State the candidate scaling limit: u = min{u : u = 0 on the boundary, D^2 u in Gamma-bar (LPS)} on
   [0,1] x [0, rho]. Check against data that U_id/(W+1)^2 behaves like it (e.g. the obstacle u >= band
   and the absence of the 1.5 x(x-1) strip profile should be consequences; test that they are).
2. Lower bound on the cap: every integer admissible function is admissible for relaxed problems, so
   U_id >= min of the relaxed problem. The classical obstacle problem (v >= 0, Lap v <= 1, v = x(1-x)
   on the top wall) gives a rigorous lower bound on cap/W; tighten with any convex relaxation of
   Gamma_LPS (e.g. its convex hull) that you can justify.
3. Upper bound: any explicit integer admissible V on the W x H grid gives U_id <= V; if V equals the
   band on rows [y1, H - y1] then cap <= y1 + 1. Build explicit (continuum, then discretised and checked)
   piecewise-quadratic constructions with Hessians in Gamma-bar to bound the cap from above.
4. Report the best rigorous bracket on the switch ratio, with proofs written out.

## L4: literature  (local agent, orchestrator's session)

Uploaded papers + web search: anything on the identity on rectangles beyond Le Borgne-Rossin / Marguin;
scaling limits of the identity; seams between Apollonian pieces; Melchionna; Paoletti; Kalinin-Shkolnikov.
Output: `docs/literature.md`.

## L7: derive the seam laws  (branch `claude/line-L7-derivation`)

Why: the closed form (ratio = real root of 13x^3 + 23x^2 - 21x - 47) follows from the seam system, but the
seam system is fitted structure. Write the chain as hypotheses H1..Hk and lemmas, re-derive all algebra,
derive each hypothesis from minimality + Levine-Pegden-Smart where possible, quantify data support for
the rest. Deliverable: `lines/L7/derivation.md`.

## L8: Lean 4 formalization  (branch `claude/line-L8-lean`, environment "pj-abelian (Lean)")

Why: make the algebraic and finite parts machine-checked, and state the conditional theorem with the structural
assumptions as explicit Lean hypotheses (that forces every hidden assumption into the open). The analytic chain
(Pegden-Smart scaling limit, LPS Apollonian structure, wall layer) is out of scope: it needs a paper proof first.
Setup: Lean 4 + Mathlib via elan and `lake exe cache get` (the environment allows the Mathlib cache hosts).
Rules: write only under `lines/L8/`; pin the Mathlib version; `lines/L8/STATUS.md` lists every theorem as
proved / sorry / statement-only; nothing marked proved may depend on `sorry` (check with `#print axioms`).
Independent check: `.github/workflows/lean-l8.yml` builds `lines/L8` from scratch on GitHub Actions and runs
`lines/L8/AxiomCheck.lean`, which must contain `#print axioms` for every theorem STATUS.md marks proved; the job fails
on sorryAx or any axiom beyond propext / Classical.choice / Quot.sound (so no native_decide).
* Phase A (algebra): tau := the unique real root of 2t^3 - t^2 - 3t - 2 (existence and uniqueness proved); then
  ratio = (tau^2 + 2tau - 1)/(tau^2 + 1) is a root of 13x^3 + 23x^2 - 21x - 47; beta = (1 + 2tau - tau^2)/(2(1 + tau^2))
  = (1 + 16tau - 8tau^2)/26 is a root of 104x^3 + 60x^2 + 22x - 7; h^2 + beta^2 = 1/2; lambda = (6tau^2 - 7tau - 2)/7 is a
  root of 7l^3 - 10l^2 + 11l - 4; mu = (13 - 4tau^2)/7 is a root of 7m^3 - 26m^2 + 27m - 4; the identity
  2(1 + tau^2)^2 = (1 + 2tau - tau^2)^2 + (tau^2 + 2tau - 1)^2; node map F(t, t) = t iff 2t^3 - t^2 - 3t - 2 = 0;
  pillar formulas; rational enclosures ratio in [1.3627941, 1.3627942].
* Phase B (finite grid): definitions (grid, sink, integer Laplacian), the least integer U with Lap U <= 3 and U = 0
  on the sink (closure under min); the Le Borgne-Rossin explicit V is admissible, hence cap <= yb (sqrt 2 bound, with
  U >= band as a stated hypothesis unless proved); L6's integrality lemma (lines/L6/NOTES.md sec. 5.1). The link
  "least integer potential = sandpile identity" may be a stated hypothesis; say so.
* Phase C (conditional seam theorem): from lines/L7/derivation.md and lines/L3c/NOTES.md, formalize the seam-law
  system and prove the local statements L3c proved (interval laws, integer levels, corner fixed point lambda, mu,
  local contraction dt_parent = 0.0919 (dt_L + dt_R)), with the seam laws as hypotheses.

## L9: from the grid to the continuum, rigorously  (branch `claude/line-L9-transfer`)

Why: everything proved so far (L3c, L8) says "IF the seam obeys the local laws, THEN the ratio is the cubic root". Three
links tie that to actual grids and none is proved: (T1) the rescaled identity potential converges to the unique
viscosity solution of D^2 u in dGamma_3 on the rectangle; (T3) the discrete cap, divided by W, converges to the continuum
cap h (uniform convergence of u alone does not give this: it needs exactness of the band region); (T4) the switch height
equals twice the frozen cap, exactly or up to O(1), in the discrete model. (T2, "the closed-form u* is that viscosity
solution", stays with L6.)

Tasks, in order:
1. T4 (elementary, discrete). Prove: with U_id >= B (Le Borgne-Rossin; cite, or reprove if short), least-ness and domain
   monotonicity (U for a larger domain <= U for a smaller one, extended by 0), the band appears at height H iff
   H >= 2 cap_inf(W) + O(1), and the cap is frozen above that. State the exact constant. Check against verified
   identities (L1 data, `solver/verify`). Write the statement so L8 can formalise it (see lines/L8/SandpileL8/Grid.lean:
   `Admissible`, `Ustar`, `band_rows`).
2. T1. Write the convergence theorem for our problem: U least integer with Lap U <= 3 in the W x H grid, U >= 0 outside,
   rescaled by (W+1)^2. Route: Pegden-Smart (Duke 2013, arXiv 1105.0111) prove it for cutoff 2 (Lap <= 2) on bounded
   domains with the exterior ball condition. Show what changes for cutoff 3 (Gamma_3 = Gamma + diag(1,0) via the integer
   shift x(x-1)/2; trace bounds 2 <= tr <= 3; boundary data becomes quadratic, or keep zero data with Gamma_3 directly).
   arXiv is blocked here: reconstruct each step (compactness, subsequential limits are viscosity solutions via the
   Gamma characterisation, comparison principle, boundary barriers at the rectangle's corners) and mark every step as
   checked / reconstructed / assumed. Also the half-strip version (cap problem).
3. T3. (a) liminf cap/W >= h from T1 + T2 + strict positivity of u* - b inside the continuum cap. (b) limsup cap/W <= h:
   needs a discrete rigidity statement, e.g. v = U - B >= 0, integer, -2 <= Lap v <= 1, recurrent; if v = o(W^2) on rows
   beyond (h + eps) W then v == 0 beyond (h + 2 eps) W for large W. Kaiser (arXiv 2612.11003) proves an exact
   2-square on even squares by exactly this kind of argument (integer comparison principle, monotone traces, recurrence
   forcing quadratic growth, continuum obstruction); see docs/literature.md item 12. Adapt it, or find where it breaks.
   Measure the nondegeneracy you need on verified identities (growth of max v vs distance below the cap).

Output: `lines/L9/NOTES.md` (statements, proofs, status of each step: proved / reconstructed from source / open) and
scripts for any numerical checks. Do not claim a step proved unless every inequality is written out. Report failures.

## L10: the degenerate-side Apollonian construction (seam and wall gaps)  (branch `claude/line-L10-seam-fill`)

Why: the lower bound on the switch ratio (and the identification u* = limit) goes through L9's Theorem V / Theorem L:
build u* explicitly and show it is C^{1,1} inside, with Hessians on dGamma_3 a.e., continuous and 0 on the boundary.
LPS (GAFA, Secs. 5-7; summary in docs/literature.md "Addendum 2") construct the fill of every ACUTE gap between three
mutually tangent pieces. They do not cover gaps with one side on a LINE of the packing: in our domain the seam
(line x = 0, degenerate pieces q_c that touch only along the curve S) and the walls (lines x = +-2). That is the new
ingredient (L7 derivation.md sec. 10, item 3). With it, S1-S3 of L7 become properties of the constructed u*, not
hypotheses about the limit.

Inputs: L7 `lines/L7/derivation.md` (pieces, Ford formula, Farey/wall/centre laws); L8 `lines/L8/SandpileL8/Tree.lean`
(per Farey interval with Calkin-Wilf parameter r: A1 = tau/(tau+r), V = r(tau^2-1)/(2(tau+r)^2), sigma closed form,
proved unique); L3/L3c (seam numerics to depth 12, corner self-similarity); L6 NOTES 7.1-7.9 (model pieces; P_a meets
q_a along the line xi = S_xi(a); gasket pieces match data; acuteness of 3060 interior triangles, angles 53-67 deg);
L9 NOTES sec. 4 (Theorem V, Lemma R, checklist 4.5: what u* must satisfy).

Tasks, in order:
1. Seam curve. From the per-interval closed forms, define S at all Farey nodes of (-inf, 0] recursively (with the
   corner self-similarity for c -> -inf). Prove: S extends continuously (contraction ratio < 1, as in LPS Thm 5.4);
   S_xi is strictly increasing; S is a 1-Lipschitz graph eta = f(xi) (numerically chord slopes in [-1, 1], L9). These
   are exact algebra on explicit formulas: aim for proofs, with interval-arithmetic checks only where unavoidable.
2. Seam gap fill. For Farey neighbours a < b, the region bounded by the P_a and P_b patches and the seam arc S([a,b])
   on the P side (mirror on the Y side): show it is filled by P_m (m the mediant, touching P_a, P_b at the Farey
   contacts and the seam along/at S(m)), an LPS triangulation in the acute gap (P_a, P_m, P_b), and two smaller seam
   gaps. Give the patch boundaries explicitly (where P_a meets q_a, P_a meets Y_a: P_a - Y_a vanishes on the 45-degree
   lines through S(a)). Prove C^1 across every interface and that unfilled area -> 0.
3. The same for the wall gaps (lines x = +-2, i.e. the top and side walls), using the wall families of L6 7.5-7.8.
4. Output the hypotheses of L9's Lemma R for the assembled u*: pieces, open domains D_j with Du Lipschitz in each,
   residual met countably by a.e. line in two directions.
Do NOT re-derive what LPS prove for acute interior gaps: cite Cor. 1.4 / Thm 7.2 and check only acuteness.

Output: `lines/L10/NOTES.md` (statements, proofs, status per step: proved / numerical / open), scripts, and exact
formulas usable by L6 (finite-depth objects) and L8 (formalisation). Report failures plainly.

## L11: computer-assisted proof of the tiling inputs (G2), (G2')  (branch `claude/line-L11-containment`)

Why: the identification u* = limit (L9 Theorem I, L10 checklist sec. 4.2) now reduces, apart from cited LPS
statements, to a few geometric inputs about the explicit seam and wall constructions of L10. The main one is (G2):
the Farey contact triangles of the seam construction (P side and Y side) are pairwise interior-disjoint and avoid
the seam, at every depth, together with its wall version (G2'). L10 verified them numerically (depth 12, 0 overlaps)
and reduced them to self-similar families: one parameter r for the P side (two pure modes, L10 NOTES sec. 5) and for
the wall, and two parameters (r, rho = dY/dX) for the Y side. A family of compact sets indexed by a compactified
parameter, mapped into itself by explicit maps, is the setting for a rigorous interval-arithmetic proof with
containment polygons. L10 keeps the analytic side ((G4) topology, Lam_Y != 0, LPS statements, Y-side structure).

Inputs: `lines/L10/NOTES.md` secs. 1-5 (formulas; sec. 5 = the reduction and the junction constraint for the wall);
`lines/L10/l10core.py` (sX, sY, thX, thY, vX, vY), `seam_modes.py` (contacts, subtree recursion: left child
r -> 1 + r, right child r -> r/(1 + r)), `wall.py`, `wall_hull.py`, `delta_check.py`. tau = real root of
2t^3 - t^2 - 3t - 2. Calkin-Wilf parameter r in (0, inf); compactify, e.g. s = r/(1 + r) in [0, 1].

Tasks, in order:
1. Wall (G2'), one parameter. Find containment polygons Pi(r) (finitely many shapes, piecewise in r, with vertical
   sides at the wall endpoints as L10 sec. 5 notes) such that Pi(r) contains T(r), the endpoints and the images of
   Pi at the two children under the explicit similarity maps. Then check by interval arithmetic, over a finite cover
   of r in [0, inf], that the invariance holds and that the two child polygons avoid int T(r) and each other.
   Self-similarity then gives (G2') at all depths. Handle r -> 0 and r -> inf by explicit limits or by an interval
   that contains them.
2. P side of (G2): the same for the two pure modes (X mode dY = 0, Y mode dX = 0), plus a COMMON separating
   direction n(r) for T vs left child, T vs right child, left child vs right child (L10 sec. 5 says that suffices for
   all (dX, dY) >= 0 by linearity). Also check that the seam arc stays out of int T.
3. Y side of (G2): two-parameter family (r, rho), with rho -> rho sY/sX (left) and rho (1 - sY)/(1 - sX) (right),
   per L10. Same method over a 2D cover of the compactified (r, rho) square. The triangle orientation flips with the
   sign of Lam_Y = dX (r tau + 1) - dY (r + tau); keep the curve Lam_Y = 0 as a cell boundary. If it does not close,
   say exactly which parameter region fails and why.
Use a real interval library (python-flint arb, or mpmath.iv), exact tau as an enclosure, and outward rounding.
Every "checked" claim must come from a script that exits nonzero on failure; log the cover size and the smallest
margin. A failing cell is a finding, not something to hide by refining forever: report it.

Output: `lines/L11/NOTES.md` (what is proved, by which script, margins; what fails), scripts, logs. Message the
orchestrator at each task. Ask L10 (session_01Vp5YgTk8sjzBw6Fu6aNqPr) about formulas; do not edit lines/L10.

## L13: citation hardening  (branch `claude/line-L13-citations`, full-network environment)

Why: the proof is conditional on published results C1-C3 (lines/L9/PROOF.md sec. 6). The user asked how to make them
watertight. Full Lean formalisation of LPS / viscosity theory / GMT is out of reach: Mathlib lacks the foundations, so
it would take months or more. Instead, harden each cited input in order of risk:
1. C1(e), LPS Thm 7.2's C^{1,1} extension (one-sentence proof in LPS; flagged in sec. 0.1): a complete self-contained
   proof for exactly our use (PROOF.md secs. 4.4, 4.6), or a complete published proof elsewhere.
2. C1(f), the geometric shrinking of the unfilled set: check the proof line by line, write it out for our use, and give
   an explicit kappa if possible.
3. C1(a), of which only "the Hessians we use are on dGamma" is needed: assess a direct proof for our circle family
   (explicit integer representatives), or pin the normalisation; not the full Annals theorem.
4. C1(b)/(d): cross-link to de Rham and to L12's own proofs.
5. C2, C3 (textbook): pin exact statements and hypotheses, and say what Mathlib has.
Deliverable: docs/citations_hardening.md (per item: statement used, where, status of the published proof, our hardening,
residual risk), with proofs and scripts in lines/L13/. A fresh referee checks item 1 afterwards.

## L14-L18: toward the exact finite grid  (user request, 2026-12-13)

The user asked why the exact grid cannot be solved from equations, and asked for the parts to be pursued in parallel.
This is open research: no exact description of a sandpile identity on a rectangle is known. Footholds:
* LPS Annals gives exact periodic integer patterns for every Apollonian Hessian.
* L1 sees structured one-row defect lines.
* P0/Y0 contacts sit exactly at half-integer lattice points.

Each line targets concrete, testable rules, validated cell by cell against verified identities.

* **L14, continuum-seeded exact generator** (`claude/line-L14-generator`): build an evaluator for W^2 u*(x/W), seed
  L1's least-action solver with it, and measure the margin and speedup at 4800, 9600 and 16800. Go beyond 16800 if it pays.
* **L15, exact patch structure** (`claude/line-L15-patches`, full network): segment verified identities into patches.
  For each: the Hessian, the exact periodic pattern (LPS Annals), and the integer linear part, constant and phase. Find
  the rounding rule for that integer data. Find the defect lines between patches. Target: every cell of every patch
  above size s predicted exactly.
* **L16, exact switch row** (`claude/line-L16-switchrow`): make the switch row for each verified W computer-proved
  (cap extraction vs the Lean definition of c(W)). Collect consecutive-W data for c(W) and find the structure of
  c(W) - h(W+1). Target: an exact rule, or a proved bound |c(W) - h(W+1)| <= C.
* **L17, square and pillar regime from first principles** (`claude/line-L17-square`): construct u* for 1 <= rho < rho*,
  starting from L5's two-mode corner. Derive the pillar rates, the side 1 - 1/tau and the pinch, and state what is
  proved, certified or measured.
* **L18, fractal regions at finite W** (`claude/line-L18-fractal`): find down to what piece size finite boards follow
  the Apollonian fill. Characterise the residue: area vs W, structure, and locality (whether a local least-action
  solve inside small gap regions reproduces the exact cells). Decide whether a piece-by-piece exact generator is plausible.

## L19: Kaiser's open question, rigorously  (branch `claude/line-L19-kaiser`, full network)

Why: Kaiser (arXiv 2612.11003, sec. 7) asks for lim L_m/(2m), where L_m is the side of the largest concentric all-2
square of the identity on Q_m = {-m..m-1}^2. L17 measured L_m = (2m+1)(1 - 1/tau) to within 1.2 cells at 2m = 300..2400,
and showed the rho = 1 continuum solution u_1 = u*_1 needs no new certificate, only a written variant of Lemma G. What is
missing is cell-level rigidity: uniform convergence does not control every cell (L17 NOTES 9.3).

Tasks: (1) the rho = 1 Lemma G variant, written; (2) read Kaiser secs. 3-6 (the axis/diagonal characterisation of the
central constant region, and quadratic growth beyond it from burning) and decide whether they combine with the continuum
limit to give lim L_m/(2m) = 1 - 1/tau, both directions; (3) write the theorem with explicit dependencies (including
C1(a), now under review), or report precisely what fails.

## L20: maximality for general circles (repair of Annals Lemma 10.5)  (branch `claude/line-L20-maximality`, full network)

Why: the lower half of the main theorem, and L19's answer to Kaiser's question, both need (a2), maximality of the
Annals odometer for every circle of the band packing. Its published proof has a gap: the Prop. 4.3 Claim is false at
q = 3 (L13 ad774f6; referees 4 and 5). Referee 5 repaired the Ford case by chain induction (docs/referee_5.md sec. 3;
L13 writes it up). Non-Ford gasket circles are certified only to curvature 150.

Task: extend the chain induction to the general tiles of Annals secs. 5-10 (Lemma 10.5): the analogue of Step A (arms of
the web burn from anchored endpoints, using Lemmas 10.2-10.3 and the general tile topology of Lemma 7.3) and Step B
(leftover interiors split into chains of smaller tiles). Test every candidate lemma exhaustively on real tiles before
proving it; report the smallest counterexample to anything that fails.

## L21-L23: closing (a2) for every circle  (after referee 8, 2026-12-13)

Why: the lower half of the main theorem needs (a2), maximality of the Annals odometer, for every circle of the band
packing. After L20 (Lemma A, Theorem R) and referee 8 (docs/referee_8.md), (a2) follows from G1-G5 for every cluster
that Theorem R's recursion produces, plus cited Annals inputs. It is certified for c <= 600 (odometer cross-check)
and G1-G5 are certified for c <= 1500. What is still open in general:
- single tiles: only |X| = 2 (referee 8 sec. 6; G2, G3, G4 and G5 without overlap are proved);
- the Step B classification: every group the recursion produces is a chain (one circle, arithmetic offsets,
  consecutive copies overlapping in exactly one shared sub-piece), [cert] only (L20 sec. 4);
- G2, G3, G5 and the overlap half of G4 for chains (L20 sec. 5, chain layout lemma (L1)-(L3));
- the cited Annals inputs for general c (Lemma 7.3 and its proof, Thm 7.4, secs. 8-9, Lemma 10.1, the web remark,
  Lemma 10.3): cited, not line-checked. Annals Prop. 4.3's Claim was false, so these get line-checked too.

### L21: topological route  (branch `claude/line-L21-chains`, full network)
Prove, in this order: (P1) |X| = 2 for single tiles, from the double decomposition in the proof of Annals Lemma 7.3;
(P2) the Step B classification; (P3) the chain layout lemma, giving G2-G5 for chains. Route: Annals' own topology
(Lemma 6.1 and the proof of Lemma 7.3), applied to the tiling with the chain's translates added.

### L22: finite-type route  (branch `claude/line-L22-finitetype`)
Decide whether the layout of a chain near each seam tip, corner and junction depends only on finite combinatorial
data (for example the order type of (c, c_1, ..., c_4) and its parents'), once arm lengths are normalised. If it
does, state and prove the normalisation lemma, enumerate the types, and check G2-G5 for each, which gives a
computer-assisted proof. Kill criterion: if the normalised type count still grows up to c = 1500, report that and
stop. Also test whether some other grouping of sub-pieces avoids chains longer than 2.

### L23: line-check of the Annals inputs  (branch `claude/line-L23-annals`, full network)
Line-check, from the arXiv LaTeX of 1309.3267, each Annals statement that the general-circle proof uses: Lemma 7.3
(T1-T6) and its proof (double decomposition, isolated twin), Thm 7.4, secs. 8-9 (odometer construction and
subodometer restriction), Lemma 10.1, the remark after Lemma 10.2 (Lap = 1 on the web), and Lemma 10.3. For each,
report one of: correct as written; correct with a fixable gap (give the fix); or false (give the smallest
counterexample). Machine-check each claim on real tiles to c <= 1500 wherever it is checkable.

All three: test every candidate lemma on real tiles before proving it (lines/L20/gtiles.py and
analysis/referee_8/ref8_tiles.py; the two implementations share no code). Mark each claim [proved], [cert] or
[cited]. Report the smallest counterexample to anything that fails. Edit only lines/L2x/.

## L24: repair of Annals Lemma 10.3  (branch `claude/line-L24-lap`, full network)

Why: L23 (bf3f212) reports that Annals Lemma 10.2 is false as stated (R/S half; smallest counterexample the diamond
c = 12) and that the published proof of Lemma 10.3 fails in three of its four cases, while the statement holds for
c <= 1500. For general circles, (a1) (Lap g_C <= 1, upper bound) and the deficit bound of Lemma A (lower bound) rest on
Lemma 10.3. Referee 10 audits L23 in parallel.
Task, in order: (R1) a correct replacement for Lemma 10.2, starting from L23's "Lemma 10.2*"; (R2) Lap g_C <= 1 at
every k >= 2 interior point, for every circle; (R3) Lap g_C >= 3 - k - 1[cent] there; (R4) the full equality.


## R12: referee for the Lemma 10.3 repair  (branch `claude/referee-12`, full network)

Audits the finished parts of the repair of Annals Lemma 10.3 (whose published proof referee 10 found broken):
- L24's Theorem W (Lap = 1 on the web, given the Moreover clause (M) of Lemma 9.8), the corrected pair lemma
  10.2-GA, the ghost-rule equivalence, Lemma CNT, and the reduction "W + K2 + one-sided junction bound => Lemma 10.3";
- L21's domination reduction R2-red, the Mass Lemma (Euler's formula) and Route B.
Out of scope: K2 chain existence and the junction bound (open), (D)/MT0 (certified only) and (M) (L23).
Deliverable: docs/referee_12.md with per-item verdicts, the final list of open and cited inputs, citations checked
against the LaTeX, and an independent machine check with its own odometer to c >= 600.

## L25: chain existence (K2 and (M) in chain form)  (branch `claude/line-L25-chains`, full-network environment)

Why: referee 12 (docs/referee_12.md sec. 2.4) reduced the Lemma 10.3 repair to three open inputs. Two of them, K2 and
(M) in chain form, are purely combinatorial statements about the Annals tile hierarchy (no odometer values). L24's
pairsall (2d5d0ba) showed they do not follow from the analytic hypothesis H(c), so they need their own proof. They
are the same kind of problem as L21's P1-P3 (tile topology, refereed by R9/R11).

Targets, for every generic circle C0 (c0 > 1, not Ford/Diamond):
- **K2:** for x in int T0 with k(x) = 2 and x != cent(T0), a chain of pieces of one smaller circle C' (left-lattice
  adjacent, hence one global extension by LAP Lemma 0) covers N̄(x), with x on the boundary of a member.
- **(M) in chain form:** for x on ∂T0 (a seam point of T0 and a neighbour T0', including seam ends via the diagonal
  pair of LAP sec. 2), a chain of one smaller circle covers N̄(x), with x on a member's boundary. Its core is L23's
  diagonal lemma (S2), lines/L23/REPORT.md sec. 3.3.
Inputs: LAP.md secs. 1-2 and the "which chains occur" data under K2; thick.py / thickweb.py; L23 REPORT 3.3,
annals_moreover.py; L21 P1-P3 and K1; Annals secs. 7-9 (double decomposition, Lemmas 9.6-9.8, boundary strings).
Out of scope: H(c), SE, F (L24 and L21).

## L26: comparison route to the core of H(c)  (branch `claude/line-L26-comparison`, full-network environment)

Why: after referee 12 and L24's 2d5d0ba/d0c165d, the analytic half of the Lemma 10.3 repair is one joint induction
hypothesis H(c) (LAP.md sec. 8.2). Its open core is SE-i, SE-ii and SG for the new circle, and |D| <= 1 at uncovered
edges. L24 attacks it through the tile decomposition / boundary strings; L21 by descent, on the K3 piece only.
L26 is a third, methodologically different attack: maximum principle, comparison and discrete potential theory.
- In the induction on c, every smaller circle C' already satisfies Lap G' = P_{C'} on all of Z^2 (referee 12, F10).
- At a seam end, D = G_A - G_B vanishes on T(A) ∩ T(B), since both equal g there. It is integer-valued, has known
  Laplacian P_A - P_B, and is quasi-periodic (Lemma 10.1).
- SE-i/SE-ii ask for its value one step off that zero set; SG and F ask similar one-step questions.
- MT0 (g <= G_S on T0, [cert] 1500) is a comparison statement of the same kind.
Target: a proof of any one of SE-i, SE-ii, SG or MT0 for the new circle from the induction hypothesis. Failing that,
a precise reason why comparison arguments cannot see these values.


## L27: planar string lemmas (Annals Lemma 8.1 repair)  (branch `claude/line-L27-strings`)

Why: Annals' proof of Lemma 8.1 uses a false Pick step (L23 REPORT sec. 10.3; counterexample A = (0,0), B = (-1,1),
M = (0,-1)). Existence of the tile odometers for general c (USES.md row 15) needs (F) + (S81c) + (CROSS). L23 does
(CROSS) for i = 2, 3. L27 proves the purely planar parts on the triangular lattice G (edges ±(1,0), ±(0,1), ±(1,1)):
- (U): a unique simple string between non-adjacent points;
- (F): the interior string points are the left vertices of the faces met by the open segment AB;
- (S81c): concatenation at M, given that M is on the string and the triangle is unimodular.
Deliverables: lines/L27/STRINGS.md (written proofs), strings_check.py (independent, to size 20), and a Lean
feasibility note. Milestones: plan; (U)+(F) proved; (S81c) proved plus check.

## R14: referee for the Lemma 8.1 repair  (branch `claude/referee-14`, full network)

Annals' proof of Lemma 8.1 (string concatenation) is invalid (L23 REPORT 10.3). The repair:
- L27 STRINGS.md: (U), (F), (S81c), the exact criterion, ADJ.
- L23 REPORT 10.6 step 2 (Pick wedge reduction) and 10.7 (M10): (CROSS) for every slot, by a mediant invariant.

R14 referees both halves (PASS / FIX / FAIL per item). It also:
- lists every invocation of 8.1 in the Annals LaTeX and checks the repaired statement covers each one;
- settles the c_i <= 1 scope item;
- checks concatenation at T_i^- independently from the definition (graph search) to c >= 600.

Deliverable: docs/referee_14.md, and analysis/referee_14/ for scripts and logs.

## L28-L31: the exact-grid and c(W) walls  (dispatched 2026-12-13, after the user's rule below)

User's rule: break every wall. A wall counts only with a machine proof that the thing is impossible. Two consequences:
- "There is no formula for c(W)" is not a theorem: c(W) is computable, so some formula always exists. An impossibility
  claim must name a class of formulas (or of local rules) and come with a machine-checked exclusion certificate for
  that class, on certified data. Every exclusion states its data dependency ("if the c(W) in table T are right").
- Everything not excluded that way stays open and gets attacked.

### L28: formula classes for c(W): fit or certified exclusion  (branch `claude/line-L28-classes`)
For each class K below: either find f in K matching every certified c(W) (a breakthrough; then pre-register and test
on new W), or produce an exclusion certificate checked in exact arithmetic (Python Fraction or integers, no floats)
and, where small enough, in Lean (statement plus decide/norm_num proof; L8 owns the Lean CI, send via the orchestrator).
- K1 Beatty/Sturmian: floor(aW + b), a, b real. Certificate: balanced-word violation in the increments, or an
  LP-infeasibility (Farkas) certificate with rational multipliers.
- K2 residue-class Beatty: floor(aW + b_r), r = W mod m, m <= 12 (L16's rule P1 is m = 2).
- K3 floor of a polynomial of degree <= d in W (d <= 4), and floor(aW + b + g/W).
- K4 c(W) - floor(hW + b) eventually periodic with period <= P (P <= 1000), h the proved constant.
- K5 linear recurrences with constant coefficients, order <= k (Hankel rank certificate).
- K6 2-regular and 2-automatic corrections with <= s states (kernel rank certificate).
- K7 cut-and-project (model-set) sequences: c(W) = floor(hW + b) + chi_Omega(({t1 W}, ..., {tk W})), t_i in Q(tau)
  or in the Z-module generated by the spectrum of delta(W) = c(W) - h(W+1). First compute the periodogram of delta on
  the longest contiguous certified range: pure-point peaks in a finitely generated module make K7 plausible (then fit
  Omega); a continuous component is evidence against, not proof.
- K8 local recursions: c(W) = F(c(W-1), ..., c(W-r), W mod m). Certificate: two collisions of the input with
  different outputs.
Also the grid side: for the piece integer data (L15 contacts, L18 sub-patch linear parts), certify that no rule of
radius r in the continuum data (plus W mod m) determines them, by exhibiting two inputs that agree within radius r
and have different verified outputs. Report the smallest r not yet excluded.
Data: certified c(W) for W = 200..1380 (L16; scan to 3000 in progress), the 36 widths of
lines/L16/switch_rows_verified.md, W = 19200 and 24000 (lines/L14/data). lines/L16/hs.c computes c(W) exactly and
self-certifies (L16 NOTES sec. 2), at about 0.68 W rows per width. Extend the contiguous range as far as useful.
Deliverables: lines/L28/CLASSES.md (table: class, verdict, certificate file, data dependency), certificate files,
checker script, rerun instructions.

### L29: exact grid from piece-level equations  (branch `claude/line-L29-pieces`)
Target, in tiers. Tier 1: compute every piece's integer data (affine part, constant, sub-patch splits, kink lines)
from the continuum tree and W by a system on piece-level unknowns, with no cell-level relaxation, then write
U = min over local pieces and check it against verified identities cell for cell. Tier 2: a renormalisation map from
piece data at width W to piece data at width about lambda W. Tier 3: per-cell closed form.
Tools: least action (U is the least admissible integer function); the minimum of admissible functions is admissible;
local gluing (piece i on domain D_i; the minimum is admissible if whenever piece i attains it at p, every neighbour of
p is in D_i); burning test plus Lemma C (L16 NOTES 4.4) for equality. These turn the integer unknowns into a monotone
system (difference constraints between neighbouring pieces), solvable by a shortest-path-type fixed point on
O(#pieces) unknowns. Find out whether the minimal solution of that system is the identity.
Inputs: L18 NOTES sec. 4 (what is exact, what is not: sub-patch linear parts ambiguous by +-1-2 from one parent, kink
lines nearly free, interstice interior determined by its boundary [proved]); L15 NOTES (contacts, 2 free integers
per patch); L14 seeded solver and identities to 24000. L18 is running the two-cusp test (does each sub-patch's data
follow from its two cusps?); do not duplicate it, the orchestrator relays its result.
If the system does not determine the data, produce a certificate (two consistent solutions, only one of which is the
identity) and identify the extra global information needed.
Deliverables: lines/L29/PIECES.md, generator code, cell-for-cell comparison logs.

### L30: an O(1) (or O(log W)) window for c(W), for all W  (branch `claude/line-L30-window`)
L16 NOTES 4.2 reduces |c - hL| <= C to (N1), an O(L) pointwise error at ONE axis point (xc, 0.45 L), plus (N2),
O(1) defect rows on the lower axis. NOTES 4.3: why barriers built by rounding the continuum fail (O(L^2) Lap mass), and
that confining Lap errors to an O(L)-cell set would give O(L log L) at the axis, i.e. |c - hL| = O(log L).
Tasks: (a) prove (N2); (b) build explicit upper and lower integer barriers with confined errors, using Lemma C
(NOTES 4.4) and the exact constants (h, beta, lambda in Q(tau)); (c) prove the weaker O(log L) window if O(1) is out
of reach. The Pegden-Smart Thm 22 route is dead (L16 NOTES 4.5); do not retry it.
A negative result counts only with a machine-checked certificate (e.g. a certified W at which a proposed barrier
fails).
Deliverables: lines/L30/WINDOW.md with proofs labelled [proved] / [cert] / [conjecture], check scripts.

### L31: exact c(W) in polylog(W) from the corner recursion  (branch `claude/line-L31-recursion`)
c(W) is a monotone function of one integer MY, the Y0 moment on the centre column (L16 NOTES sec. 3), which is set by
two defect-line crossing rows. The corner is self-similar: u -> lambda^-2 u(lambda x) - xi eta with lambda = tau^2/(tau^2+tau+1)
exact (FINDINGS). Conjecture to test: the defect-line crossing rows at width W follow from those at width about
lambda W plus finite data, i.e. a finite-state recursion of depth O(log W).
Tasks: extract the crossing rows, MY and the corner piece data from hs.c runs on a contiguous W range; look for the
recursion (also with lambda^-1 and the Ford/Farey ladders); if found, prove it, or at least predict c(W) for
pre-registered unseen W (including 28800, which L14 is computing). If no recursion of a given form exists, certify that
(collision certificates as in L28).
Deliverables: lines/L31/RECURSION.md, code, pre-registration file, scored predictions.

## P1: paper draft  (branch `claude/line-P1-paper`)

Why: outside feedback, which I agree with, says the work needs a short paper that states exactly what is proved, on what,
and how strong the evidence is. README and FINDINGS are not that: one is a public summary, the other a 5000-line log.

Task: draft a 15-20 page paper in `docs/paper/` (Markdown first, then LaTeX if a toolchain is available).
- Main theorem stated precisely, with every hypothesis named. Separate: [proved here], [proved here, given cited X],
  [computer-certified: script, range], [open], [cited].
- The derivation (seam laws, Farey system, corner ratio, centre closure, the cubic), the scaling-limit links 3-5, and
  the switch-height theorem (Lean).
- Evidence section with honest resolution: what the large-grid predictions can and cannot distinguish (they pin h only
  to about 4e-5); the beta and tau fits; the exclusion of the alternative beta.
- Appendix on the cited Annals proofs: neutral wording ("as far as we can tell", "not yet confirmed by the authors"),
  minimal counterexamples, and the repairs with their status.
- A short statement of how the work was produced: Claude sessions, AI referee sessions, exact-arithmetic certificates,
  no human review yet.
Rules: write only in docs/paper/. Never claim more than the status labels in FINDINGS and the line notes support;
when they disagree, use the weaker one and list the conflict in docs/paper/ISSUES.md. No submission anywhere.

## R18: referee for the Ford/Diamond tile identifications  (branch `claude/referee-18`, full network)

The Ford/Diamond base tables (L23 REPORT 11.14, 11.15) and LAYOUT rest on L23 REPORT 9.6 (sec. 4 Ford odometers are
Def. 9.3 tile odometers; E_i = T_i±; `annals_fordid_sym`) and 9.7 (the Diamond counterpart: Lemma 4.5, 4.6's boundary
clause, sec. 4 Diamond = Def. 9.3; `diamondid_sym`). R16 (referee_17 sec. 10) found no referee pass on either;
referee_13 used them as inputs. R18 referees 9.6 and 9.7 in full (PASS / FIX / FAIL per item), reruns every cited
script from a clean copy, mutates inputs, and states exactly what each proves for all q (Ford) and all k (Diamond),
and what is cited or certified only.

Deliverable: docs/referee_19.md, and analysis/referee_19/ for scripts and logs.

## R30: referee for L33, Lean statements of the tiling topology against the hand proofs  (branch `claude/referee-30`)

L33 (lines/L33, at 499bfb6 on claude/line-L33-topology) has proved in Lean, on TauCeti @36c3a6a:
- the theta-curve theorem and crosscut split;
- C1 (Lemma T (i), `concat_arc`);
- C2 (Lemma T (ii)-(iii), `LemmaT.lemmaT`, `jordan_J`);
- C3 (sectors, `three_sectors`, `theta_sectors_A/B`, `theta_faces`);
- C4 (Lemma G, `LemmaG.lemmaG`, `lemmaG_Q`, `LemmaGInit.init`, `LemmaGStep.step`);
- Lemma T (iv) (`LemmaTIter.cover_depth`, `cover_limit`, `cover_limit_closed`);
- wrappers (`eq_inside_of_frontier_eq`, `filledHull_frontier_Q`).

Each theorem takes the geometric facts as explicit hypotheses. The hand proofs are lines/L10/NOTES.md secs.
7.4, 9.2, 11.3 and 11.4, with the referee 3a fixes (B1, B2) and lines/L11. CI checks that the Lean compiles and
uses standard axioms only. Nothing checks that the statements say what the hand proofs use them for. R30 does that.
1. **Conclusions.** For each top theorem: does the Lean conclusion say what NOTES (and PROOF.md row T, NOTES 4.2
   rows 2c and 3'') consume? Check in particular:
   - Lean's `inside` = filledHull K minus K, against NOTES' "inside";
   - "pairwise disjoint" and "cover" as stated;
   - that Lemma G's piece family is the family NOTES 11.3 builds (B, Y_0, P_0, and per step G^Y, G_W, Y_n,
     G^P, G^L, P_n);
   - that `cover_limit_closed` is the "every point of cl G(a,b) is in an open fill, open patch, on an arc or on
     the seam" that row T uses.
2. **Hypotheses.** Audit the ledger (lines/L33/STATUS.md, "Hypothesis ledger") row by row against the Lean
   source, not against the ledger's own wording:
   - is the Lean hypothesis implied by the hand-proved fact it cites, at the cited place;
   - is any Lean hypothesis stronger than what the hand proof establishes;
   - is any hypothesis vacuous or unsatisfiable (instantiate one or two on a toy configuration if needed).
   Check the added hypotheses (C1 p_n -> q, v_inj, curve-matching bookkeeping, hQ, hseam in T(iv), the face
   properties in `three_sectors`): is each really derivable where the ledger says it is?
3. **Definitions.** `IsArc`, `PlaneGraph`, C1Start (the weak C^1 condition), the Piece type, and the List Bool
   node tree of T(iv). Does each capture the object NOTES means? Could a definition make a theorem trivially true?
4. **Build.** Reproduce the axiom check from a clean copy if your environment allows (Mathlib cache via
   `lake exe cache get`; the sandbox may need a from-source TauCeti build, about 1 h). Otherwise cite the CI run
   URL for the exact SHA you read.
Verdict per theorem: FAITHFUL / FAITHFUL WITH FIX / MISMATCH, each with the exact Lean line and NOTES line.

Deliverable: docs/referee_31.md and analysis/referee_31/ (if any scripts). Write nothing else.

## L33: Lean topology: Jordan curve, theta-curve, and the tiling layer of Lemmas G and T  (branch `claude/line-L33-topology`, environment "pj-abelian (Lean)")

Why: trust-base item (c), the hand-written topology, is the one layer of the proof that is neither geometry nor
computation and is not in Lean. Mathlib has no Jordan curve theorem. The librarian (docs/library/FORMALIZATIONS.md
sec. 1, 6af82d2) found six sorry-free Lean proofs of the JCT. The cross-cut (theta-curve) lemma for a general arc is
formalized only in HOL Light (Multivariate/moretop.ml: THETA_CURVE_INSIDE_CASES, SPLIT_INSIDE_SIMPLE_CLOSED_CURVE,
lines 7475-7851, from JANISZEWSKI) and Isabelle (HOL-Analysis/Jordan_Curve.thy: split_inside_simple_closed_curve).
schoenflies-lean has it for polygonal cross-cuts only.

Scope: the topological inferences, not the geometry. The geometric inputs ((A), (G2c), (G2c-side), (B1), (B2), (B4),
(E3), (beta3), (alpha_Y), (gamma_Y), G3, Theorem 1 of lines/L10/NOTES.md) enter as explicit Lean hypotheses on
abstract arcs and stay where they are in the trust base. What becomes machine-checked is the step from those facts to
"these regions are Jordan domains that tile Q".

Phases:
- A (time box 1 day): build the candidate bases at their own pins: TauCeti @36c3a6a (Janiszewski and JCT on C) and
  schoenflies-lean @05a43d2 (v4.32.2, closest to the Trellis pin). Check whether epfl-lara's HOL Light to Lean
  translation already has, or can produce, moretop.ml's Janiszewski and theta lemmas. Pick a base and a pin and say
  why. Prefer the Trellis pin (v4.33.0, Mathlib db584cd) or newer; do not back-port to L8's v4.21. Use libraries as
  pinned lake dependencies, not vendored copies. If a port of library code is unavoidable, keep it in its own
  directory with the license file and attribution, and record what was changed. TuriMath has no license: reference only.
- B: the theta-curve theorem for general arcs in the HOL Light / Isabelle form (attribution in comments), plus our
  corollary: an arc across a Jordan domain, endpoints on the curve and relative interior in the open domain, splits it
  into exactly two Jordan domains bounded by the arc and the two complementary boundary arcs.
- C, from lines/L10/NOTES.md:
  - C1 (Lemma T (i), sec. 7.4): a countable concatenation of arcs, consecutive ones meeting in one point,
    non-consecutive ones disjoint, diameters to 0, converging to a point on none of them, is a simple arc.
  - C2 (Lemma T (ii)-(iii), sec. 7.4 / 9.2): J_ab is a Jordan curve, and the cuts A1, A2, A3 give the stated
    decomposition of its interior.
  - C3 (sec. 11.4): three C^1 arcs leaving a vertex of a theta-curve with distinct tangent rays: near the vertex the
    three faces are the three sectors.
  - C4 (Lemma G, sec. 11.3, Steps 0-4, including the nested regions shrinking to the corner): Q minus the corner is the
    union of the closures of the listed regions, with pairwise disjoint interiors, each a Jordan domain.
  For each C item, a table matches the Lean statement to the NOTES statement and names each hypothesis by its NOTES
  label (matching by reading, as for the Trellis bridge).

Rules: no sorry, no axiom declarations, no native_decide, implemented_by, unsafe or ofReduceBool; `#print axioms` on
every top theorem gives at most propext, Classical.choice, Quot.sound; clean build with `lake exe cache get`. If a step
cannot be stated without the geometry, say exactly what is missing (walls rule: a "cannot" needs a checkable reason).
Write only lines/L33/. The orchestrator adds the CI workflow once phase A fixes the pin.

## L32: DT2(b), the label automaton of the (R2) successor  (branch `claude/line-L32-dt2b`)

The Diamond-entry chain argument (L27 W2.md 10.12-10.14) is proved given DT1 (L27 writing it out), the bases, and
DT2(b), which is [cert to 600] only. DT2(b) extended (W2 10.14 step 5), for the successor face of each non-terminal
(R2) step at a generic circle:
- the T-only face (T1±, T2±, T3∓) goes to the T5 face of the same sign;
- the overlap face (T1+, T1-, T2±) goes to the T5 face of the opposite sign;
- the T5 face goes to itself.
Proposed route (W2 10.12): Proposition A picks f by rho(f) ≡ x - t_X mod L_Q. rho (P4, L23 REPORT 11.7/11.20) and t_X
(P1/P2) are linear forms in (v21, v32), so DT2(b) is one more linear-identity table of P1 type (sympy, in the style of
L23 annals_r2_sym.py / annals_75sym.py). Deliverable: lines/L32/ with the identity script and log, a VAL against
annals_succ_unit_600.log and L27 ydeep data, and a write-up stating exactly what is proved, for all circles, and from
which inputs.

## R22: referee for (S-inst) along the trace (twin map)  (branch `claude/referee-22`)

L27 SINST.md (a809d25) proves (S-inst), the slope-carrying (R2) along every junction trace, for all q: the twin map
tau (v_xy -> a_xy, c -> conj(c)) respects Lemma 5.1, the forest step and Def. 9.3 (Lemma T), so any position
difference that holds by identities of linear forms carries the slope difference tau(F). sinst_check.py certifies it
on 24,816/24,816 levels to 1500 with a negative control. It corrects L23 11.22's i^s to (-i)^s. R22 referees SINST
secs. 0-2 in full: Lemma T formula by formula, the induction (base, step, terminal), the claim that only identities
of linear forms are used, and the citations (dt2b_sym, refereed by R21; L32 for mirror Q, unrefereed; R21's direct
mirror proof). Rerun sinst_check from a clean copy; mutate.

Deliverable: docs/referee_23.md, and analysis/referee_23/.

## R28: referee for L27 PCHAIN sec. 9, the post-Diamond SLOPE  (branch `claude/referee-28`)

L27 PCHAIN sec. 9 (344b6c5) claims the last open cell of (EF-4): at every post-Diamond c = 4 split, slope(P_i) -
slope(S_i) = A_C(e_i), with C = C(S_i) a unit circle. Status: [proved for 2 <= k <= 26]; for k > 26, proved given
L24's case constancy (LAP 14.10, under R25). Part A (postdiam_slope.py) is a formal forest built on annals_odo's
successor rule: it checks F = e and tau(F) = A_C(e) for both roles of the two-square member (Q copy and parent
D_{k-1}). For all k it argues that tau(F) is quadratic in k and constant at 25 points. Part B (postdiam_chain.py) is a
certificate on the actual pieces: 1,760 splits, 3,520 partners. R28 referees:
1. the claim against what (EF-4), JC 2.27 and PCHAIN sec. 8 consume;
2. part A: that the formal forest is the construction (its gates), that the instance enumeration covers both roles
   and every pattern, and that the F = e, tau(F) = A_C(e) check proves the slope identity;
3. the all-k step: is F really quadratic in k (N^2 = 0, rotation 0 at every chain step), and what exactly does it
   need from case constancy;
4. inputs: SINST H_n at Diamond-centred terminals, Lemma T, L24 10.4, LAP 14.10;
5. both scripts: rerun from a clean copy, gates, the three mutants, and one mutant of R28's own.
L23 is proving the same cell by a different route (FD-ID with the g_k closed form). R28 does not read L23's version.

Deliverable: docs/referee_29.md, and analysis/referee_29/.

## R27: referee for L23 FD-ID, the Ford/Diamond identification (REPORT 11.26)  (branch `claude/referee-27`)

L23 REPORT 11.26 (66ad5e4, PROOFMAP N8 in e2b7122) claims FD-ID [proved]: for every Ford or Diamond circle C,
g_C(Rx + t) = g*(x) + Q(Rx + t), where g* is the sec. 4 odometer of a base circle C* and Q is integer-valued of degree
at most 2 with traceless Hessian. Base frames: R = id, Q affine. Rho-image: R = 90 degrees, H_rho = [[1,1],[1,-1]].
Periods: + J. It corrects R12 F4: "up to affine" is exact only in the base frame. The Annals paper uses this
identification without a separate proof, and until now it was certified only (948 circles to c = 1500). R27 referees:
1. the statement against each consumer (N0, N17, LAP 8.5 step 3): is "up to a harmonic quadratic plus affine" enough
   for every use, and does any consumer use more than Lap and epsilon/dev?
2. the base-frame proof: 9.6/9.7 (R18), the uniqueness sentence after Annals 9.5, Lemma 9.2 gluing, the 4.1/4.5
   rules. Check each Annals statement against the arXiv source of 1309.3267v4, not only against L23's paraphrase;
3. transport lemma E (Def. 9.3 preserved iff tr H = 0) and A-transport, re-derived with R27's own code;
4. the induction on curvature from the unit circles: that it covers every Ford and Diamond family at every curvature
   (the D_k chain, its rho-chain, period translates), and whether the period J part is proved or only symbolic;
5. annals_fdid.py 1500: rerun from a clean copy, an independent check in R27's own code, mutants, non-vacuity.

Deliverable: docs/referee_28.md, and analysis/referee_28/. R27 runs in the full-network environment so it can fetch
the arXiv source; it never commits any part of it.

## R26: referee for L21 JC 2.52, the consolidated (JC)  (branch `claude/referee-26`)

L21 JC 2.52 (cf97623; CEN fixes in b0a6aa9, recorded in JC 2.53) states (JC) [N20] in one place: LAP 8.8 at generic C0
(at most one unit parent, both orders), at junctions (rho of the four junction faces) and at the c4 = 0 centre. Proof:
(1) reduction to (E) by Lemma 0; (2) the split is a same-sign Ford seam end, by PCHAIN (P-chain) with its A1-A4 and
F3/F4 fixes at junctions and by CEN at the centre; (3) (E) from (EF-4) plus the L steps. It claims [proved] given an
input table, with one open input, (EF-4) at post-Diamond c = 4 splits. No referee has read (JC) as a whole. R26:
1. checks the statement against what LAP Theorem 10.3 and the Annals 10.3 re-proof consume (PROOFMAP N20);
2. checks steps (1)-(3) line by line;
3. checks the input table: each input as cited matches its source, its label matches the referee report cited, and
   none is used beyond its proved scope (faces, centre, mirror q, both orders, unit-parent count);
4. says whether the open input is really the only one, and what it needs now that L24 76452fd claims the tile
   part for all k (slope stays open, L27);
5. reruns L21's cited scripts from a clean copy and checks the gates.
Referee reports on PCHAIN, CEN, DT2(b) and SINST exist; R26 treats those as cited inputs and checks only how JC uses them.

Deliverable: docs/referee_27.md, and analysis/referee_27/.

## R25: referee for L24 Lemma 10.4 (Diamond continuation), then (EF-4) at post-Diamond Ford splits  (branch `claude/referee-25`)

R24 (referee_25 sec. 1, step 5) found that L24 LAP Lemma 10.4 (Diamond continuation: a pole descends pole to pole to
the c = 4 tile, whose poles are its same-sign seam ends; machine-proved by z3 in dcz3.py, all k >= 2) is on the
critical path of the Annals 10.3 re-proof through PCHAIN (D') and LAP Theorem 10.3, and that no referee report
names it. R25 referees:
1. Lemma 10.4: statement, the sec. 4 frame, the reduction to the z3 query (every hypothesis encoded, nothing
   assumed that the lemma must prove), the "all k >= 2" induction or uniformity argument, and the fordiface step;
2. dcz3.py as a certificate: rerun from a clean copy, mutants that must make z3 return a counterexample, a
   non-vacuity gate (the hypotheses are satisfiable), and the scope (which Diamonds, Annals and mirror q);
3. later, when L24 lands it: the proof of (EF-4) at post-Diamond Ford splits (R21 referee_22 sec. 6, row 10).

Deliverable: docs/referee_26.md, and analysis/referee_26/.

## R24: referee for L27 PCHAIN, (P) at junctions via the successor chain  (branch `claude/referee-24`)

L27 PCHAIN.md (4026dd4) claims Theorem (P-chain) [proved given cited inputs]: at every level-1 junction of a generic
X, A's tower has (G') no generic split, (D') first Diamond at a pole then a same-sign c = 4 split, (F') first split a
same-sign Ford seam end. With its audit, this would take (R1-base), the (Omega) closure, (W2_g), ct_predict and
(B-F, c4 > 0) for a Ford A at the base off the critical path of the Annals 10.3 re-proof. R24 referees:
1. the proof of (P-chain), step by step, with every cited input checked against its source and status;
2. the audit: that (R1), (R1-base), (W2_g) and ct_predict enter only through L21's (T7-g), and that (P-chain) gives
   everything (T7-g) supplies to (P) (JC 2.26) and on to (FS), (N1) and JC;
3. the dependency question: after (P-chain), which of the three open statements in the README ((R1-base); canonical
   (R2) on even-s T4 rows, JC 2.34; the Ford base c4 > 0) is still consumed on the path to Lemma 10.3, and by what;
4. pchain_check.py: rerun from a clean copy, mutate inputs, and check that its verdicts are gated (non-vacuous).
R24 does not read L21's 2.49 audit until its own answer to item 3 is written, so that the read stays unanchored.

Deliverable: docs/referee_25.md, and analysis/referee_25/.

## R23: referee for the piece-system theorems behind "the grid is exact"  (branch `claude/referee-23`)

L29 PIECES.md sec. 1b (1f1518f) states the chain: every solver stops only at an admissible grid (Lap <= 3); Lemma 2
(admissible => >= U*); Lemma 7 (the peel, Dhar burning on Lap G, ends at U* from any admissible G); Theorem 4
(Kleene from any lower bound reaches the unique least solution theta*); Theorem 3. R23 referees each statement with
its hypotheses, checks the proofs, checks that peel.c actually enforces the hypothesis it claims to check, and checks
which inputs came from identity data (PIECES.md 3c). It reruns the W = 600 start-independence demo. It does not
rerun the 4800 run (8649 s).

Deliverable: docs/referee_24.md, and analysis/referee_24/.

## R21: referee for the Diamond transition table DT2(b) and the (EF-4) tile part  (branch `claude/referee-21`)

Two new proofs close inputs that were certified only:
- L27 W2.md 10.16 (1f4e50b): DT2(b), the Diamond face-transition table, proved symbolically (lines/L27/dt2b_sym.py).
  R16 declined it for lack of context. L32 is writing an independent proof; R21 must not read lines/L32 before
  its verdict on 10.16, so that the read stays unanchored.
- L23 REPORT 11.21 (M58, 37c7f3d): the (EF-4) tile part, proved for all q at Ford Q, at the two c = 12 Diamonds,
  and at the c4 = 0 centre (annals_ef4_sym.py, annals_ef4_diam.py 1500, annals_ef4_c4z.py 600). Slope and lattice
  parts are open and not claimed.
R21 referees both in full (PASS / FIX / FAIL per claim). It reruns every cited script from a clean copy, mutates
inputs, checks that every solver or cell-table verdict has a non-vacuity gate (each cell non-empty with a witness,
cells cover the range), checks the scope of every "skip", and states what is proved for all q and what is cited or
certified only.

Deliverable: docs/referee_22.md, and analysis/referee_22/ for scripts and logs.

## R20: referee for P4 at mirror and one-unit-parent Q, then the Dgg transfer  (branch `claude/referee-20`)

L23 REPORT 11.20 (M56, 723ff41/9899660) extends P1-P4 to mirror Q and to Q with one unit parent. That makes
canonical (R2) on the 2576 T5 and odd-s T4 rows [proved] at every generic Q. R15 passed it on a first read only.
11.20 rests on inputs no referee has checked as proof inputs:
- R16's kappa (docs/referee_17.md sec. 2.1), a referee's own construction;
- phi as an isomorphism G_m -> G (referee_17 sec. 1.2);
- the routing of the IH through the Ford base (11.14/11.16, refereed by R19) and the Diamond base (11.15, refereed by
  R16 PASS WITH FIX).
R20 referees 11.20 in full (PASS / FIX / FAIL per claim). It reruns annals_unit_vac.py, checks that the vacuity
universe is exactly what Claim 7.5 quantifies over, and checks kappa and phi as stated. Second item: L27 W2.md
10.12 (Dgg invariant transfer and exit), once L27 has applied the inL(off) fix to dgg_chain.py and dgg_inv.py.

Deliverable: docs/referee_21.md, and analysis/referee_21/ for scripts and logs.

## R19: referee for the Ford frame equivariance (FE) and the double decomposition  (branch `claude/referee-19`)

L23 REPORT 11.16 (FE: four frame classes g_C in {iz, -z, -i conj z, conj z}; class law CL by the successor rule;
EQ; VAL) is LAYOUT (i) for the Ford base table, and L21's c4z_derive (JC.md 2.42) now uses it to prove c4 = 0.
The double-decomposition step (REPORT 11.14, M41: Q4+-/Q4- pieces, breakpoint 2) is used by the Ford T6 checks.
R16 proposed the FE route and R18 declined to extend its brief, so neither has refereed them. R18 notes that its
r19_rho_step and r19_ford96 N5r cover the rho class (v' = -i v) only; the reflection classes (-i conj z, conj z)
are covered by nothing. R19 referees both items in full (PASS / FIX / FAIL per item), reruns every cited script from
a clean copy, mutates inputs, and states what is proved for all q and what is cited or certified only.

Deliverable: docs/referee_20.md, and analysis/referee_20/ for scripts and logs.

## Lean analytic core: L35, L36, L37 (the user asked for all of it in Lean, 2026-12-14)

Goal: replace trust-base items (a) C1-C3 and (d) Steps B and C, plus the hand-written analytic part of Step D, with
Lean. The end state is one Lean theorem, H_switch(W)/W -> 2h, whose only remaining inputs are the Python certificates
(trust-base item (b)) and nothing hand-written. Map: `lines/L9/PROOF.md` secs. 0.1, 2-4 and 6; `docs/library/FORMALIZATIONS.md`
sec. 2; `docs/citations_hardening.md`.

### Shared rules (all three lines)

- **Toolchain.** Use L33's pin (Lean v4.37.0-rc2, TauCeti `36c3a6a1a733119b5df3dc6028e26d69ecca6a8c`, Mathlib through
  TauCeti), so the lines can import each other and L33 by path later. Depend on outside Lean code only as a Lake `require`
  pinned to a commit, after checking its license (Apache/MIT/BSD only). Never copy outside code or text into the repo.
  A repo with no license file is a reading reference only.
- **Layout and CI.** Same as `lines/L33`: `lakefile.toml`, `lean-toolchain`, a root module, and `AxiomCheck.lean` with
  `#print axioms` for every top theorem. CI (added by the orchestrator when you report your pin) rejects:
  - sorry, `axiom` declarations, native_decide, implemented_by, unsafe and ofReduceBool;
  - any axiom other than propext, Classical.choice and Quot.sound.
- **Inputs.** A result you have not proved yet enters as a hypothesis: a named `Prop` or structure field, cited to its
  exact source (paper, theorem number, arXiv version). Never as an `axiom`. Each named input must be:
  - (i) faithful to its source;
  - (ii) no stronger than the source;
  - (iii) satisfiable. Give a witness or an explicit instance, or say why it is the real object.
  Theorems with contradictory hypotheses are the main known failure mode (L33's vacuous cusp theorem, FINDINGS
  2026-12-14). Definitions get the same scrutiny: a wrong viscosity definition can make every theorem trivially true.
- **Statement matching.** Where you re-prove an L8 or L33 result, keep its name and statement text, so a referee
  script can compare them (as L33 did with L8).
- **Writes.** Only `lines/LXX/`. Status in `lines/LXX/STATUS.md` with two lists: proved, and hypothesis-only items
  with sources. Notes in `lines/LXX/NOTES.md`. A referee reads only STATUS and the Lean, never NOTES, so put every
  statement a referee must check in STATUS.
- **Pushes.** Each push to your branch starts a CI build, and a new push cancels the one running. Batch commits and
  push at most about every 30 minutes, or when the orchestrator asks.
- **Papers.** These sessions have full network access. Read arXiv and other sources directly; ask the librarian
  (session in docs/lines.md) for hard-to-find items. Never commit full texts or PDFs. Short quoted theorem statements
  are fine.
- **Reporting.** Message the orchestrator at milestones: your pin, the first CI-ready push, each proved block, and
  any statement you find false or stronger than its source. Send a commit hash only after the commit returns.
  Contact no one outside the project.

## L35: Steps B and C in Lean (convergence and cap convergence; CIL)  (branch `claude/line-L35-convergence`)

Source of truth: `lines/L9/NOTES.md` secs. 2 and 3 and `lines/L9/PROOF.md` secs. 2-3. Our proof, not Pegden-Smart's
paper, is what gets formalized. It cites only C2 (Crandall-Ishii-Lions 1992: Lemma 3.1, Theorem 3.2, and the sec. 2
equivalence of test-function and semijet definitions).
1. **Definitions (do these first and tell the orchestrator, because L36 builds on them):**
   - Gamma_3, as in PROOF.md sec. 2;
   - viscosity sub- and supersolutions of D^2 u in dGamma_3 on Omega = (0,1) x (0, rho), test-function form,
     usc/lsc envelopes;
   - the rescaled potentials u_n(zeta) = n^-2 Ustar(round(n zeta)).
   Give non-vacuity instances: a nontrivial supersolution and a subsolution, and the zero boundary problem having
   some candidate.
2. **C2.** First try willmfeldman/viscosity-solution-theory @ e34fe7e (Apache-2.0, Lean v4.36.0) as a Lake `require`
   at our pin. If it does not build there, prove exactly the forms we use: Lemma 3.1, the quadratic-penalty case of
   Thm 3.2, and the sec. 2 equivalence. The librarian estimated Lemma 3.1 at 200-500 lines.
3. **Step B:**
   - (G1), (G2);
   - the barriers (2.2);
   - Lemma L (2.3, compactness through integrality);
   - u_* is a supersolution (2.4) and u^* a subsolution (2.5);
   - comparison (2.6);
   - uniform convergence (T1);
   - the half-strip version (2.7).
4. **Step C:** Lemma 3.1 (barrier below a row), liminf and limsup, and c(W)/W -> h_inf.
5. **Combination with Step A.** Re-prove L8's Step A statements by name at this pin (`sum_formula`, `cap_lt_sqrt2`,
   the switch = 2c + 3 theorem), or match them by statement. Then H_switch(W)/W -> 2 h_inf.

End state: a Lean theorem that H_switch(W)/W converges to 2 h_inf, with h_inf the top of the unique viscosity solution.
It should have no hypotheses at all.

## L36: Step D in Lean (identification u = u*, and top(u* - b) = h)  (branch `claude/line-L36-identification`)

Source: `lines/L9/PROOF.md` sec. 4 (4.1 Theorem I and its criterion, 4.2 P1-P6 for L10's construction, 4.3-4.6), with
`lines/L10/NOTES.md` for the construction, and L11 for certified facts (as named (b) inputs).
- Imports: L35's definitions, and L33's topology (Lemmas T and G, the modelling package), both by path once merged
  on `claude/sleepy-newton-ik980m`. Merge that branch into yours to get them. Until L35's definitions land, start
  with the parts that do not need them:
  - the closed-form potential u* built from the patches;
  - C¹ gluing;
  - Hessians on dGamma;
  - corners;
  - walls.
- LPS GAFA results (C1(b)-(e): Thm 5.5, Prop. 2.8, Defs 5.6-5.8, Thm 7.1, Sec. 7.2, Thm 7.2) and Annals C1(a) enter
  as named hypotheses until L37 proves them. Give each a name L37 can match: L37 will prove exactly those statements.
- C3 (Federer 2.10.25, Eilenberg) comes from TauCeti. Check that its constant is enough for our use (FORMALIZATIONS
  sec. 2 item 2).
- **Order:** the upper half first. Its only C1(a) input is (a1), existence. The lower half is stated conditionally on
  (a2) for every circle, exactly as in PROOF.md sec. 0.

## L37: C1 in Lean (the LPS results we cite)  (branch `claude/line-L37-lps`)

Source: LPS GAFA (arXiv 1208.4839v2) and LPS Annals (arXiv 1309.3267v4). Their uses are listed in `lines/L9/PROOF.md`
sec. 6 C1(a)-(e) and `docs/referee_C1.md`. Trellis (`wpegden/superharmonic` @ 45094b2, the authors' Lean formalization
of the Annals paper, Lean v4.33.0) is already bridged by L8 (`lines/L8/TrellisBridge`, `lines/L8/TRELLIS_CHECK.md`).
1. Agree statement names with L36 first: L36 will take your statements as hypotheses.
2. **C1(b)-(e) from GAFA:**
   - Thm 5.5 (Apollonian curves are strictly convex);
   - Prop. 2.8 (C^{1,1} with D^2 u in dGamma a.e. implies the viscosity sense);
   - Defs. 5.6-5.8, Thm 7.1 and Sec. 7.2;
   - Thm 7.2 (the C^{1,1} extension; LPS give a one-sentence proof). For Thm 7.2, PROOF.md 4.4 and 4.6 have a
     self-contained route for exactly our use. Prefer that if it is smaller.
3. **C1(a) from Annals** (revised after L37's plan, 20:27Z): one named hypothesis `Annals_Thm_1_2`, restated over our
   own types and matched by statement to Trellis's `BandOdometerTheorem`. Trellis proves its maximality clause
   without the Prop. 4.3 Claim. C1a1 and C1a2 are then proved at our pin by porting the bridge's own proofs
   (`lines/L8/TrellisBridge/A2.lean`, project code). The hand repairs (L13, DIAMOND, L20/L23) are not formalized:
   they would be a weaker route to the same statement.
4. **The C^{1,1} fill: formalize our Theorem F, not LPS Thm 7.2.** LPS prove the C^{1,1} claim in one sentence,
   and no complete published proof exists (`docs/library/THM72_C11.md`). Our own refereed replacement is Theorem F,
   `lines/L13/C11_extension.md` (referee 4). It fills each gap with a globally C^{1,1} function and uses the
   convexity of cl R. Formalize Theorem F and its inputs (sec. 9 there). Lemma V (L36) uses it.
Work in the order that unblocks L36 fastest. Report a size estimate per item after the first week of work.
