# L21 running log (topological route: chains)

Branch `claude/line-L21-chains`. Brief: `docs/lines.md` sec. L21. Annals LaTeX fetched into a scratch directory
outside the repo (not committed).

## 2026-12-13

### P1 (single tiles, |X| = 2): settled, see `P1_single_tiles.md`
- Read the proof of Annals Lemma 7.3 (claims c.doubledecomp, c.applytop, c.isolatetwin; the "L^+ is a path"
  argument at the end of c.applytop's proof).
- Result: X ⊂ {x, ρx} for every single tile, so G5 (hence G1-G5) holds for every single-tile cluster.
  - General circles: [proved] from cited Annals inputs (c.doubledecomp, c.applytop, c.isolatetwin edge part,
    Lemma 7.3 T1).
  - Ford and diamond circles: [proved] via explicit shape lemmas (from Def. 7.1 + Props. p.fordlattice,
    p.diamondlattice [cited]), no use of c.isolatetwin.
- Finding: Annals' isolated-twin property in its full (vertex) form FAILS for every overlapping Ford tile (the
  diagonal square at each point of X lies in T_2^±). Annals does not claim it for Ford circles, so no error in Annals;
  but it means the corner part of c.isolatetwin cannot be used uniformly. The proof avoids it (Step 3 uses
  pinch-freeness of A = T_1^+ \ Q instead), and needs only the edge form (E).
- Certificates: `p1_check.py 1500` (gtiles) and `p1_check_ref8.py 1500` (referee-8 tiles), both PASS, 4024 circles.

### P2 (Step B classification): proved, see `P2_stepB.md`
- Every cluster of the recursion is a chain with (K2) consecutive overlap = one shared sub-piece, (K3) sign
  alternation, and (IP) interval property U_a ∩ U_b ⊂ U_c for a < c < b. Induction from the single-tile fact (K1)
  only. (IP) is what controls the non-consecutive overlaps (Ford staircases etc.), and it propagates to the child
  (k+1)-chain in two lines.
- (K1): [cited] c.doubledecomp + c.applytop for general circles; [proved] for Ford/diamond from the shape lemmas.
- [cert] `p2_check.py 1500 gtiles|ref8`: PASS, 54,852 chain clusters, 210,668 non-consecutive overlapping copy
  pairs (all satisfy IP), groups = prediction, K3 holds.

### P3 (chains): proved via localization, see `P3_chains.md`
- Lemma L: with K2 + IP, W of a chain is the disjoint union of the single-tile W_l, separation/deficits are local,
  no Σ-edge joins copies. So Σ is a forest and G4, G5 hold for chains; Lemma A' (Σ forest in place of G2, G3) gives
  Lemma A's conclusion. G2/G3 for chains and L20's (L1)-(L3) are not proved and not needed.
- [cert] `p3_check.py 1500 gtiles|ref8`: PASS, 50,828 chain clusters, 1,095,988 W points, both backends agree.

### After L23's report on Annals 10.2/10.3
- Lemma 10.3 now cited as "[cited; statement cert c <= 1500; published proof under audit, see lines/L23 and L24]".
- Checked what L21 uses: P1, P2, Lemma L use no Laplacian property. Single-tile G4/G5 (referee 8 + P1) need only
  the lower bound Lap >= 3 - k - 1[cent] at W points, plus the sec. 9 restriction (ambient Lap = copy pattern).
  Neither the upper bound nor exact value is used. Sections added to P1 and P3 write-ups.

### Referee 9 (audit of P1, docs/referee_9.md): verdict PASS; fixes F1-F7 applied
- F1/F2: Ford shape lemma rewritten orientation-free from Lemma 5.1 (axis-parallel orthogonal vectors), no use of
  Annals' p.fordlattice proof (which has a sign typo: v_13 = +q_1) or of the sec. 5 symmetry reduction. Diamond
  orientations other than Annals' stay [cited] + [cert].
- F3: T1 for unit/Ford/diamond C_1, C_4 from the shape lemmas; ρT_1^+ = T_1^- via uniqueness of tiles up to
  translation. F4: c.isolatetwin's exception is vacuous in the general case. F6: "Either works" removed; Annals'
  inference in c.applytop is a fixable slip. F7: one-line justifications added.
- F5: dropped the vacuous "centre in int Q" test; both certificates now assert ρT_1^+ = T_1^- directly. Rerun to
  1500: counts unchanged (see logs).

### Referee 11 (audit of P2, P3, docs/referee_11.md): P2 PASS with fixes, P3 PASS; fixes applied
- 1.1: P2 Step 1(d) added (a piece that is a sub-piece of two copies). 1.2-1.4: wording.
- 3.1: P3 corollary now says Lemma A's conclusion holds for every cluster and Theorem R's step 1 runs with it; G1-G5
  for chains are not claimed. 3.2: (R_T) ⟹ (a2) via Lemma BR' + finite-web reduction (analysis/recurrence/LEMMA_BR.md),
  not Annals Lemma 4.4; "(a2)", not "g_C maximal"; cited-input list = referee 11 sec. 3 items 1-8 (adds growth of g_C;
  Lemma 10.3 and the web remark only through lower bounds). 3.3: corollary rests on P1 as refereed (R9).
- No script changed; nothing rerun.

### R2 (upper bound Lap <= 1), see `R2_upper.md`
- Route A: Lap g <= 1 everywhere follows by induction from a local domination property (D): g_C is locally the min
  of extended subodometers. (D) [cert] to 300 (1500 running), not proved.
- Route B: R3 (lower bound at k >= 2) + web lower bound + Mass Lemma ⟹ Lap g_C = P_C exactly ⟹ R2. Mass Lemma
  (sum over a period of the pattern = 1) proved via Euler's formula for the subtile decomposition (junction count
  Σ_W (k - 2) = n - 2), from cited Lemma 7.3 inputs and P1. [cert] mass_check.py to 1500 (running).

### K3 (junction lower bound), see `K3.md`
- (*) reduced to two cert sub-claims; k = 3 points located (internal triple points of the T̃ triangulation); the bound
  reduced to a single ghost gap Δ = 1 - Lap.
- Independent check of L24's F and (J) to c <= 600, depth 3: PASS, no disagreement; no k >= 4 point off the centre.
- Task 2 (route avoiding L24's induction): k = 3 points are ordinary seam points of the two-square subtile's own
  tiling; Δ is a transported second difference. Pushing further needs (S2)-type boundary-junction data: stopped.
