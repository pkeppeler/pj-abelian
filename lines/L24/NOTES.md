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
