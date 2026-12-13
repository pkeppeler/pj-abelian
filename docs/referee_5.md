# Referee 5: the claimed error in LPS Annals Prop. 4.3 / Lemma 10.5, and L13's replacement certificate

Scope: `lines/L13/C1a_followup.md` (the document under audit) at ad774f6, with `lines/L13/C1a_hessians.md`,
`docs/citations_hardening.md` and `lines/L9/PROOF.md` as context. Sources were read from the arXiv LaTeX of
L. Levine, W. Pegden, C. K. Smart, *The Apollonian structure of integer superharmonic matrices*, Ann. of Math. 186
(2017) 1-67, arXiv 1309.3267, all four versions (below "Annals"; numbering is that of v4's PDF). Downloads were kept in
scratch, outside the repository. Only short quotes of the statements under audit appear here.

Scripts and logs: `analysis/referee5/` (all exact integer/rational arithmetic):
* `ford_chain.py` (+ `.log`): literal check of the q = 3 counterexample against an independent implementation of
  Annals Lemma 4.1, and the chain induction of sec. 3, tested on every Ford tile with q <= 64;
* `chain_stepA_synthetic.py` (+ `.log`): Step A of sec. 3 as a combinatorial statement, for all coprime m <= 40;
* `band_circles.py` (+ `.log`): an independent enumeration of the band packing, compared with L13's gasket list;
* `mutations_general.py` (+ `.log`): mutation tests of `odometer_cert_general.py`.

## Verdict

* **Item 2: (i), a genuine counterexample.** The Claim inside the proof of Annals Prop. 4.3 is false as printed, at
  p/q = 1/3, exactly as L13 says. Every hypothesis holds under the paper's own definitions. The Claim's text is
  identical in v2, v3 and v4. v1 has a different argument, with a gap of its own. I found no erratum.
* **Item 3: the gap in the published proof is genuine, and for Ford circles it is repairable.** Case 4 needs the
  Claim for sets containing tile-boundary points, and that version is false. The conclusion the paper actually uses
  (finite rigidity in the tile interior) is still true. I give a corrected induction for **all Ford circles** (sec. 3):
  an induction over "chains" of overlapping copies of a parent tile. Its one combinatorial step is proved by hand in
  all four orientation cases. It is checked against the real tiles for q <= 100 and synthetically for m <= 40. It
  still has to be written up cleanly, and it rests on Annals Lemma 4.2's "moreover" clause, whose printed proof does
  one case and says "similarly" for the rest. **General circles (Lemma 10.5) are not repaired.**
* **Item 4: the tile-free certificate is sound.** The reduction lemma is correct. Lemma 4.4's hypothesis is exactly
  what it supplies, and Lemma 4.4's proof is complete. The finite-window checks (A) and (B) are rigorous for the
  infinite periodic set. All three L13 certificates reproduce their committed logs byte for byte from a clean
  `git archive`. My independent enumeration of the band packing gives exactly the 51 certified gasket circles. The
  mutation tests L13 describes are **not in the repository**; I wrote them, and they behave as claimed.
* **Item 5: confirmed.** (a2) is used only for the lower bound h_inf >= h. After this audit:
  * the upper bound rests on (a1) for every circle used (Annals existence, not affected by this flaw);
  * the lower bound also needs (a2) for every **non-Ford** circle of the gaskets. For those, the published proof has
    the gap, and they are certified only up to curvature 150.
  * I rate that residual risk **moderate**, one notch below L13's "moderate-high" (sec. 5).

No class-A finding against L13: its claims 1-3 hold, and claim 4 is a judgment I adjust slightly. The class-A
finding is against the Annals proof (sec. 1).

| # | class | where | one line |
|---|---|---|---|
| A1 | A (against Annals) | Annals Prop. 4.3, Claim | False as stated: p/q = 1/3, Y = {(2,2),(3,2),(3,3),(2,3)}. Lap g(2,2) - Lap 1_Y(2,2) = 0. |
| A2 | A (against Annals) | Annals Lemma 10.5 | Its Case 1 base case and its Case 4 induction rely on the Ford Claim, including boundary points. The published maximality proof is incomplete for every circle. Not shown: that 10.5's own Claim is false for a non-Ford circle. |
| B1 | B | C1a_followup sec. 3 item 4; C1a_hessians sec. 3 | The mutation tests are described but not committed. Rerun here (`mutations_general.py`): they behave as described. |
| B2 | B | C1a_followup sec. 2 | "859 configurations for q < 22" and "the L-corner repair fails" have no committed script. The second follows from the q = 3 example itself. The first is not reproducible. |
| B3 | B (new work, positive) | Ford (a2) for all q | The chain induction (sec. 3) repairs Prop. 4.3. It must be written into L13, and Lemma 4.2's "moreover" cases written out. |
| C1 | C | C1a_followup sec. 1, 5 | "Ford/Diamond Claims ... false as stated": the Diamond case (Prop. 4.7) has no Claim. Its proof is a one-line appeal to the explicit Lap pattern, so it is unproved in print rather than false. |
| C2 | C | `ford_odometer_cert.py` docstring; C1a_followup sec. 5 | Numbering: the docstring's "Prop. 4.5, Lemma 4.3, Lemma 4.4" are Annals Prop. 4.3, Lemma 4.1, Lemma 4.2. "Lemmas 10.3-10.4": 10.4 is a Remark. |
| C3 | C | `odometer_cert_general.py` l. 205-209 | Execs `gasket_circles.py` with K, which overwrites `gasket_circles.log`. The comment says the log is restored; no code does that. The committed log is from K = 300 (default 200), and is reproduced only by `gasket_circles.py 300`. |
| C4 | C | C1a_followup sec. 3, (A) | The covering and overlap argument for translated cores is one sentence. It is correct (sec. 4.2), but should be written out. |

---------------------------------------------------------------------------------------------------------------------

## 1. The paper, its versions, and the counterexample (items 1-2)

### 1.1 Sources found

* arXiv 1309.3267: v1 (12 Sep 2013), v2 (22 May 2014), v3 (9 Feb 2017), v4 (17 Jul 2017). The Annals page gives
  "Received 23 May 2014, Revised 15 December 2016", with DOI 10.4007/annals.2017.186.1.1. The Annals page lists no
  erratum or corrigendum, and searches found none. I could not read the journal PDF (paywall).
* v3 to v4 changes only the trace condition in Thm 1.1 and its proof ("trace(A) <= 2" becomes "<= 0").
  Pegden-Smart, *Stability of patterns in the Abelian sandpile* (arXiv 1708.09432), sec. 2.4, says of this: "the
  published version ... is inconsistent in its use of the cutoff ... this inconsistency has been corrected in the
  arXiv version". So the journal text is v3-like. The Ford section, Prop. 4.3 and Lemma 10.5 are **identical in v2,
  v3 and v4** (diffed). The `\change{}` edits added in v3 are cosmetic for our purposes: the q = 2 base case, the
  definitions of connected and simply connected, and the typo "E_1 \ ... or E_1 \ ..." becoming "E_1 ... or E_2".
* v1 has a different maximality argument: "X̄ must be contained in the interior of one of the E_i", else some point of
  X̄ "lies in at least two of the boundaries". That also fails. When q_1 > q_2, int E_1 and int E_2 overlap, and a set
  can cross ∂E_1 inside int E_2 at points lying on one boundary only. v2 replaced it with the Claim.
* Later work: Pegden-Smart 2020 (above) cites the odometers as "recurrent" from LPS, with no new proof.
  A. Bou-Rabee, *Integer superharmonic matrices on the F-lattice* (arXiv 2110.07556) proves recurrence on a
  different lattice by its own induction. It remarks that LPS proved maximality "using the fact that their Laplacians
  have a 'web'". Neither reproves Prop. 4.3 or Lemma 10.5 for Z^2. I did not review Bou-Rabee's thesis beyond its
  listing.

### 1.2 Line check of the counterexample against the text

* **Definitions** (v4 sec. 4.2):
  * Delta g(x) := sum over y ~ x of (g(y) - g(x)) (eq. (1.1), 4-neighbours).
  * Lemma 4.1's first rule: "g_pq(x) = ⌈(p/q) x_1 x_2⌉ for x in [0,q]^2 \ [2,q-2]^2". For q = 3 that is all of
    [0,3]^2.
  * Ford parents: "p_1 q - q_1 p = 1, p_2 q - q_2 p = -1, 0 <= q_1 < q and 0 < q_2 <= q". For 1/3: (1,2) and (0,1).
  * E_1 = [0,q_1]^2, E_2 = [q_2,q]^2, E_3 = [q_1,q] x [0,q_2], E_4 = [0,q_2] x [q_1,q]. For 1/3: [0,2]^2, [1,3]^2,
    [2,3] x [0,1], [0,1] x [2,3].
  * The tile values are rows 0, 1, 1, 1 / 0, 1, 2, 2 / 0, 1, 2, 3 (x_2 = 1, 2, 3; columns x_1 = 0..3). These
    were recomputed by an independent implementation of the full recursion, not just the closed form, and they
    agree with E_1 = g_{1,2} and E_2 = shifted g_{1,2}.
* **Connected and simply connected** (v4, added in v3): "Call X connected if ... |x_i - x_{i-1}| = 1", i.e.
  4-adjacency. "Call a bounded set X simply connected if Z^2 \ X is connected". A 2x2 block qualifies.
* **Boundary points:** the Claim is stated for "Y ⊆ [0,q]^2" with hypotheses on "Y \ [1,q-1]^2", so Y may contain
  tile-boundary points by design.
* **Lap 1_Y** at x in Y is (#neighbours in Y) - 4.
* **The Claim** (quoted): "Suppose Y ⊆ [0,q]^2 is simply connected, Y ∩ [1,q-1]^2 is non-empty, Y \ [1,q-1]^2 is
  connected, and (Y \ [1,q-1]^2) ∩ E_i is non-empty for at most one E_i. Then there is a point x ∈ Y ∩ [1,q-1]^2
  such that Δg_pq(x) - Δ1_Y(x) > 1."
* **Check.** With Y = {(2,2),(3,2),(3,3),(2,3)}, every hypothesis holds; the boundary part meets E_2 only. The only
  candidate is x = (2,2), where Δg = 1 + 2 + 1 + 2 - 8 = -2 and Δ1_Y = 2 - 4 = -2, so the difference is 0, not
  greater than 1. Script: `ford_chain.py`, section "q=3 counterexample".
* **Decision: (i).** This is a genuine counterexample to the Claim as stated, not a misreading. The statement is the
  same in all versions that contain it.

---------------------------------------------------------------------------------------------------------------------

## 2. Is the gap genuine? (item 3, first half)

* **What the proof needs.** After its two reductions (fixed by L13 in C1a_hessians sec. 3), Prop. 4.3 needs only the
  interior statement:

  > **(R_T)** no nonempty Y ⊆ [1,q-1]^2 has Lap(g_pq - 1_Y) <= 1 on Y.

  This is Dhar's burning test on the tile interior, with the tile boundary burnt.
* **Where the induction breaks.** For Y in the interior, Case 4 (q_1 > q_2) applies the induction hypothesis to
  Y ∩ E_2. Seen from the copy of g_{p_1 q_1} on E_2, that set can contain points of ∂E_2 lying inside int E_1. That
  is precisely the generalised Claim, which is false (the q = 3 example lives in this situation, one level down).
  Restricting to Y in the interior does not avoid it: Y ∩ E_2 is not in int E_2.
* **No local fix.** Any version that allows an L-shaped part of a subtile's boundary to stay unburnt fails already at
  q = 3. That is the counterexample itself: its boundary part is the L at the top-right corner of [0,3]^2. So the
  invariant has to change, not the hypotheses.
* **Lemma 10.5.** Its Claim is the same scheme. Case 1 cites "the corresponding results for Ford and Diamond
  circles". Case 4 applies the Claim to Y ∩ T_1^+, which in general contains points of ∂T_1^+. When C_1 is a Ford
  circle, this is Prop. 4.3's false version. Case 2 also uses "Δ1_Y(x) < 0 for x in ∂Y", with ∂ defined through
  distance < 2, which fails for a point whose only missing neighbour is diagonal. So **the published proof of
  maximality is incomplete for every circle.**
* **Not shown.** I did not test whether Lemma 10.5's own Claim is literally false for a non-Ford circle. That needs
  the general tiles T_C, which are not implemented here.

---------------------------------------------------------------------------------------------------------------------

## 3. A repair for all Ford circles: chain induction (item 3, second half)

Time-boxed. Tried, in order:
1. Strengthened Claims that allow boundary points. These are dead: q = 3 refutes all of them.
2. A different burning order, organised by the overlap structure. This works.

### 3.1 Statement

Notation:
* For a Ford tile T = a/m, write q_1(T), q_2(T) for its parents' denominators (q_1 + q_2 = m).
* Its pieces are E_1 = [0,q_1]^2, E_2 = (q_2,q_2) + [0,q_1]^2 (both copies of the first parent),
  E_3 = (q_1,0) + [0,q_2]^2 and E_4 = (0,q_1) + [0,q_2]^2 (both copies of the second parent).
* A **diagonal chain** is k >= 1 placed copies T_j = j(s,s) + T (j < k) with s = q_2(T).
* An **anti-diagonal chain** is T_j = j(-s,s) + T with s = q_1(T).
* Copies are placed inside some g_pq. Each is a restriction of g_pq up to an affine term, so Lap g_pq at an interior
  point of a copy equals the copy's tile Laplacian.
* Z = union of the copies' interiors.

> **(S)** With every point outside Z burnt, Dhar burning (x burns iff #unburnt neighbours <= Lap g(x) + 2) burns all of
> Z.

(R_T) is (S) for a single copy, k = 1. The proof is by induction on m. For m = 1, Z is empty. For m = 2, Z is the set
of centres, each with Lap = -2 (Lemma 4.2, four boundaries). Their four neighbours are boundary points of the copies
and lie in no copy's interior, so they are burnt.

### 3.2 Step A: the web burns first

Freeze all piece interiors (they never burn) and burn the rest of Z, the **web**. Using only the piece layout and the
fact that the pieces cover T (Lemma 4.1), the web of each copy is:
* two **arms** of points on exactly 2 piece boundaries (Lemma 4.2: Lap = 1);
* two **corners** on exactly 3 boundaries (Lap = 0).

Case (diagonal, q_1 > q_2), with s = q_2. In copy coordinates:
* arms {(q_1, t) : 0 < t < s} and {(x, s) : q_1 < x < m}, meeting at the corner (q_1, s);
* symmetrically {(t, q_1)}, {(s, y)}, meeting at (s, q_1).

All other piece-boundary points in int T lie in int E_1 or int E_2.

* **Arm endpoints are burnt.** The endpoints (q_1, 0) and (m, s) lie on ∂T_j. In the neighbours' coordinates they are
  (m, s) on ∂T_{j-1} and (q_1, 0) on ∂T_{j+1}, so they lie in no copy's interior.
* **Arm points are not frozen.** Arm points lie on ∂T_{j±1} or outside T_{j±1}, so no other copy freezes them.
* **Arms burn.** Each arm burns point by point from its burnt end (Lap = 1 needs one burnt neighbour).
* **Corners burn.** A corner's other two neighbours lie in int E_1 and int E_2. So it has 2 unburnt neighbours,
  which is <= Lap + 2 = 2, and it burns.

The other three cases work the same way:
* (diagonal, q_1 < q_2): the arms bound E_1 and E_2, with corners (q_1, q_1) and (q_2, q_2).
* (anti-diagonal, q_1 < q_2) and (anti-diagonal, q_1 > q_2): the arms are the same sets. The endpoint checks use
  T_{j±1} = T_j ± (-s, s).

I wrote out all four cases, including the degenerate pieces (q_2 = 1, q_1 = 1).

**Check, real tiles:** `ford_chain.py` runs Step A on every cluster arising in every Ford tile with q <= 64. That is
689,687 clusters, all PASS (`ford_chain.log`). A second run to q <= 100 checked 4,014,443 clusters, all PASS
(`ford_chain_q100.log`).

**Check, synthetic:** `chain_stepA_synthetic.py` uses only the piece geometry and Lemma 4.2's counting rule. All
3,379 diagonal chains (m, s, k) with s < m <= 40 coprime and k up to ceil(m/s) + 2 pass.

### 3.3 Step B: what is left splits into smaller chains

After Step A, the unburnt set is the union of the piece interiors. Its clusters (interiors that overlap or are
4-adjacent) are separated by burnt arms, so they burn independently, each with its outside burnt. Arithmetic:
p_1/q_1 > p/q > p_2/q_2 and p/q is their mediant.

* **(diagonal, q_1 > q_2):** E_2 of T_j is E_1 of T_{j+1}. The first-parent copies form a diagonal chain of k + 1
  copies at step q_2. Here q_2 is the second-parent denominator of the first parent, since q_1 > q_2 makes C_2 the
  smaller parent of C_1. The E_3 and E_4 copies are isolated (k = 1).
* **(anti-diagonal, q_1 < q_2):** E_4 of T_j is E_3 of T_{j+1}. The second-parent copies form an anti-diagonal chain
  of k + 1 copies at step q_1. Here q_1 is the first-parent denominator of the second parent. The E_1 and E_2 copies
  are isolated.
* **The two mixed cases** give pairs:
  * (diagonal, q_1 < q_2): each E_3, E_4 pair is an anti-diagonal 2-chain;
  * (anti-diagonal, q_1 > q_2): each E_1, E_2 pair is a diagonal 2-chain.

All pieces have smaller m, so the induction applies. In the real tiles, every cluster with k >= 2 is of one of these
four types:

| orientation | step | layout | clusters |
|---|---|---|---|
| diagonal | q_2 | q_1 > q_2 | 8,777 |
| anti-diagonal | q_1 | q_1 < q_2 | 8,777 |
| diagonal | q_2 | q_1 < q_2 | 452 |
| anti-diagonal | q_1 | q_1 > q_2 | 452 |

(q <= 40, tabulated with a variant of `ford_chain.py`.)

### 3.4 What this establishes, and what it still needs

* **Conclusion:** (R_T) for every Ford tile, so (with L13's fixed reductions and Lemma 4.4) every Ford odometer
  g_pq is maximal, so (a2) holds for all Ford pieces (families 1-3, all q).
* **Inputs used:**
  * Annals Lemma 4.1 (complete);
  * Lemma 4.2's "moreover" clause, only at arm points (Lap = 1), corners (Lap = 0) and m = 2 centres (Lap = -2).
    The Annals proof prints the E_1 ∩ E_3 arm and says "similarly" for the rest. These are ceil identities of the
    same kind. They are also implied by the real-tile check for q <= 64, but should be written out for all q.
* **To do (B3):**
  * write sec. 3.2's four cases as a lemma in L13;
  * cite Annals Lemma 4.1 for the covering of T by its pieces;
  * write out Lemma 4.2's remaining cases.
* **General circles.** Annals' intro says "the example tile T_0 is seen to decompose as 2 copies each of
  T_1, T_2, T_3, with the two copies of T_1 overlapping on a copy of T_4". That is the same E_1/E_2 structure. So the
  chain induction is the natural repair of Lemma 10.5. Its Step A would need Lemmas 10.2-10.3 on the analogous arms,
  and the general tile topology (Lemma 7.3). **Not attempted.**

---------------------------------------------------------------------------------------------------------------------

## 4. Audit of the tile-free certificate (item 4)

### 4.1 Lemma 4.4 and the reduction lemma

* **Lemma 4.4** (quoted): "If g : Z^2 -> Z is superharmonic, Δg is doubly periodic, and the only infinite connected
  set X ⊆ Z^2 such that Δ(g + 1_X) <= 1 is X = Z^2, then g is maximal in the sense of Theorem 1.2."
* **Its proof is complete.** I checked each step:
  * Components X of {min(h, g+1) - g = 1} satisfy Δ(g + 1_X) <= 1 (three cases: x in X, x outside the set, and x in
    another component).
  * "Arbitrarily large components": u = h - g >= 0, Δu <= C. At a zero of u, the neighbour values sum to at most C.
    Inductively u grows at most geometrically in graph distance from the zero set, so a component of bounded size
    has bounded u. The paper leaves this implicit; it is fine.
  * The compactness and diagonal subsequence argument, with x* not in X*.
* **L13's reduction lemma (sec. 3) is correct line by line:**
  * W meets X: a connected X avoiding W lies in one cell.
  * Y avoids W: an edge of the connected set W joins Y ∩ W to X ∩ W, and there Lap(g + 1_X) >= 1 + 1.
  * The per-cell restriction is valid: neighbours of points of Y ∩ P lie in P or W.
  * Lap(g + 1_X) = Lap(g - 1_Y), because 1_X = 1 - 1_Y.
* **Its output is exactly Lemma 4.4's hypothesis.** Lemma 4.4 then gives maximality, and C1a_hessians sec. 2 turns
  maximality into (a2). I rechecked: w' + c >= g_C with w' + c - g_C unbounded contradicts maximality, and w' is
  integer-valued.

### 4.2 `odometer_cert_general.py`

* **Lattice and cocycle.**
  * L = {v : Av in Z^2} by enumeration mod the common denominator, then reduced to a basis. The torus size is asserted
    to equal |det|.
  * f = ⌈q_A + b.x⌉ has the exact cocycle with h(v) = q_A(v) + b.v. This needs h integer on a basis: then
    h(v + w) = h(v) + h(w) + v.Aw, with v.Aw integer, and h(-v) = v.Av - h(v), which is integer.
  * g = f + psi, with psi L-periodic, so g = q_A + b.x + O(1) and Lap g is L-periodic.
  * **The search over b** only has to produce some admissible b for which stabilisation succeeds. Its success is
    checked directly ("Lap > 1 after stabilisation" is tested), so the "least psi" remark is not load-bearing. Fine.
* **(A) web connectivity.** The core half-width is R//2 with R = 3S + 6, where S = |a| + |b| + |c| + |d|.
  * So core ∩ (core + v_i) is a box of side >= 2S. It contains a full set of torus representatives (a fundamental
    domain fits in an S x S box), hence a point of W.
  * The core translates by L cover Z^2, and the L-graph with steps ±v_1, ±v_2 is connected.
  * So "all W-points of the core lie in one component of W ∩ window" implies W is connected. **Rigorous.** (C4: write
    this out.)
* **(B) finite cells.** A component of window \ W that never reaches the outer layer |x_i| = R has all its neighbours
  inside the window. So its neighbours outside it lie in W, which makes it a whole component of Z^2 \ W, and finite.
  * Every cell has a translate meeting the core, and that translate is an inner component.
  * **Rigorous.** It does not depend on how many periods the window holds, only on the test as coded.
* **(C) burning.** Every cell is a lattice translate of a tested inner cell, and Lap is L-periodic.
  * Deletion of violators (`lapw[x] - (nb - 4) > 1`) computes the greatest valid subset, since valid sets are closed
    under union.
  * **Correct.**
* **Circle data.** `band_circles.py` independently generates B_0 by the complex Descartes reflections, exact, from
  (x = 0: w = 1), (x = 2: w = -1) and the unit circles at (1,0) and (1,2). In 0 < x < 1, curvature <= 150, there
  are 96 circles: 45 Ford and **51 non-Ford, equal as a set to the 51 certified**.
* **Reruns from a clean `git archive ad774f6` copy:** all three logs are **byte-identical** to the committed ones.

  | script | time |
  |---|---|
  | `odometer_cert_general.py 150` | 3 min 22 s |
  | `ford_odometer_cert.py 64` | 13 min 32 s |
  | `gasket_circles.py 300` | under 1 s |

### 4.3 Mutation tests (B1)

L13 describes two mutation tests: "matrices strictly below a peak ... fails at web connectivity" (C1a_followup sec. 3)
and "lowering Lap g by 1" (C1a_hessians sec. 3). **Neither is in any committed script or log** (grep for "mutation"
over `lines/L13` finds only the prose). My `mutations_general.py` loads the certifier from a scratch copy. The
controls are 6 circles: the 4 smallest gasket circles and the Ford circles 1/3 and 1/5.
* Controls: PASS.
* M1, radius halved: FAIL at web connectivity for all 6, as L13 says.
* M2', radius x 3/4: FAIL for all 6.
* M3, burning with Lap lowered by 1 at the Lap = 0 cell points: FAIL.
* M4, web replaced by a single torus class: FAIL.

Results are in `mutations_general.log`. A mutation above the peak (radius x 3/2) is not meaningful here: the search
would only exhaust its iteration budget, so I dropped it.

---------------------------------------------------------------------------------------------------------------------

## 5. Consequences for the main theorem (item 5)

* **(a2) is used only for the lower bound: confirmed.** PROOF.md 4.1 step 5 (Theorem V) uses Hessians in cl Gamma_3
  for the supersolution half and "not in int Gamma_3" for the subsolution half.
  * **Upper bound.** With only the supersolution half, comparison (Step B 2.6) gives u <= u*. Together with u >= b
    and P6's first half (u* = b on h <= eta <= 3/4), this gives h_inf = top(u - b) <= h. Corollary U is an
    independent route to the same bound.
  * **Lower bound.** h_inf >= h needs u* <= u, i.e. u* a subsolution on all of Omega, so (a2) for every piece.
* **What the main theorem rests on after this audit:**

  | part | rests on | risk |
  |---|---|---|
  | upper bound h_inf <= h | trust base sec. 0.1 + (a1) for every circle used: Annals existence (secs. 5-9, Lemmas 10.1-10.3). Not affected by the flaw; not line-checked by anyone here. Exact certificates for Ford q <= 64 and gasket circles of curvature <= 150. | as before |
  | lower bound, Ford pieces (families 1-3) | Annals Lemmas 4.1, 4.2, 4.4 + L13's fixed reductions + **the chain induction of sec. 3** (all q; write-up pending) | low, once written |
  | lower bound, Diamond circles | Annals Prop. 4.7, whose proof is one sentence (not false, just thin). Certified for the 7 with curvature <= 150. | low-moderate |
  | lower bound, other gasket circles | Annals Lemma 10.5: **published proof incomplete** (A2). Certified for curvature <= 150. | moderate |
  | unconditional lower bound | LPS-free h_inf >= h_L ≈ 0.6708 (PROOF.md sec. 5, modulo C2) | - |

* **Why moderate rather than L13's moderate-high.**
  * The statement is a published Annals theorem.
  * The gap is in an induction whose Ford instance is now repaired by a scheme that matches the general tile
    structure (sec. 3.4).
  * Every one of the 1260 + 51 exact certificates and all the mutation controls agree.
  * Downstream work (Pegden-Smart 2020) uses the stronger "recurrent" property.

  Still, "believed and consistent" is not a proof, and the lower bound must stay marked as conditional on (a2) for
  the non-Ford gasket circles.
* **Possible way around (not checked).** The lower bound needs only some subsolution v <= 0 on dOmega with v > b
  just above eta = h, not u* itself. A max-type construction using only Ford pieces and finitely many certified
  gasket circles might suffice. It is unclear whether one can keep v <= 0 on the walls while dropping the deep
  fills.

## 6. Recommendations

1. L13: replace the "repair not found" paragraph with sec. 3 of this report, written as a lemma with the four Step A
   cases. Commit `ford_chain.py` (or an equivalent) as its certificate.
2. Commit mutation-test scripts (B1). Either commit the 859-configuration search or drop the number (B2).
3. Fix C1-C4.
4. Change the C1(a) row of `docs/citations_hardening.md`:
   * Ford (a2): "repaired (referee 5 sec. 3)";
   * non-Ford gasket (a2): "published proof incomplete; certified to curvature 150; risk moderate".
5. Next step for full closure: the chain induction for Lemma 10.5, which needs an implementation of the general
   tiles T_C (Annals secs. 6-9).
6. **Contacting the authors** (Levine, Pegden, Smart) with the q = 3 example and the chain repair seems worthwhile:
   they may have a corrected proof, and the gap affects a published Annals proof. This is the user's decision. I
   have contacted no one.
