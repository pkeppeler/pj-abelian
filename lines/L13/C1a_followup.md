# L13 follow-up on C1(a): maximality for all Ford circles, and the gasket circles

Orchestrator's follow-up task, 2026-12-13: (1) all Ford circles, not just q <= 40; (2) the gasket circles. Scripts:
`ford_odometer_cert.py`, `gasket_circles.py`, `odometer_cert_general.py` (all exact arithmetic; exit nonzero on failure).

## 1. Headline

* **The Annals Ford Claim (Prop. 4.3, the induction inside the maximality proof) is false as stated.** A hand-checkable
  counterexample exists at q = 3 (sec. 2). The induction step of Case 4 applies the Claim to a set that does not satisfy
  its hypotheses, and the strengthened Claim it would need fails. This is a **gap in the published proof, not a
  presentation issue**. The conclusion actually used (finite rigidity for sets inside the tile interior) is still
  true wherever we checked, but its published proof is invalid.
* The general maximality proof (Annals Lemma 10.5, all circles) uses the same induction scheme and calls the Ford and
  Diamond Claims as base cases (its Case 1). **So the published proof of maximality, i.e. of (a2), is incomplete for
  every circle of the band packing.**
* **What is now certified, by a tile-free exact method that does not use the Annals induction:**
  * all 1260 Ford circles with q <= 64 (tile-based, all subsets of the tile interior), and the 46 with q^2 <= 150 again by the tile-free method;
  * all 51 gasket circles of curvature <= 150 (mod symmetries), including the Diamond circles that appear in our
    root gap.
  The rest (infinitely many circles) has **no complete published proof of (a2)** at present.
* **Consequence for the main theorem.** (a2) is needed only for the subsolution half of Theorem V, i.e. for the
  **lower bound h_inf >= h** (switch ratio >= 2h). The upper bound (h_inf <= h, from (a1) + Corollary U) uses only
  existence of the odometers. Annals secs. 5-9 plus Lemma 10.1 are not affected by the flaw found here (not
  line-checked; see sec. 5).

## 2. The counterexample to the Ford Claim (q = 3)

Annals Prop. 4.3, Claim: "Suppose Y in [0,q]^2 is simply connected, Y n [1,q-1]^2 is non-empty, Y \ [1,q-1]^2 is
connected, and (Y \ [1,q-1]^2) n E_i is non-empty for at most one E_i. Then there is a point x in Y n [1,q-1]^2 such
that Lap g_pq(x) - Lap 1_Y(x) > 1."

Take p/q = 1/3: Ford parents (p1, q1) = (1, 2), (p2, q2) = (0, 1), so E_1 = [0,2]^2, E_2 = [1,3]^2, E_3 = [2,3] x [0,1],
E_4 = [0,1] x [2,3]. On [0,3]^2 every point is in the outer two layers, so g(x) = ceil(x_1 x_2 / 3) there (Lemma 4.1).
The neighbours of (2,2) are (1,2), (3,2), (2,1), (2,3), with g-values 1, 2, 1, 2, and g(2,2) = 2, so
**Lap g(2,2) = 6 - 8 = -2**. Let

    Y = {(2,2), (3,2), (3,3), (2,3)}.

* Simply connected: the complement of a 2x2 block is connected.
* Y n [1,2]^2 = {(2,2)} is non-empty.
* Y \ [1,2]^2 = {(3,2), (3,3), (2,3)} is connected.
* It meets only E_2: (3,2) is not in E_3 (x_2 > 1), and (2,3) is not in E_4 (x_1 > 1).
The only candidate is x = (2,2), with two neighbours in Y, so Lap 1_Y(2,2) = 2 - 4 = -2 and
Lap g(2,2) - Lap 1_Y(2,2) = -2 + 2 = 0, which is not > 1. **The Claim fails.**

Where the proof breaks: Case 1 does not apply ((3,.) is on the boundary of E_2); Cases 2-3 do not apply ((2,2) lies on
the boundary of E_1 only); Case 4 applies "the induction hypothesis to Y n E_2". In E_2's coordinates this is a 2x2 block
in the q = 2 tile, whose boundary part meets E_2, E_3, E_4 of that tile. That violates the "at most one E_i" hypothesis,
so the induction hypothesis does not apply. The hypothesis is not inherited by subtiles. An exhaustive search
(burning with an L-shaped corner part of the boundary held unburnt) finds 859 such configurations for q < 22
(`repair/claim_search_859.py`, log `repair/claim_search_859.log`; one count per (tile, corner length m, leftover
component), and the 859 sets are pairwise distinct as (tile, set) pairs; committed after referee 5 could not reproduce
the number).

What the main argument needs is only the case Y in the interior [1,q-1]^2 (no boundary points), applied to the
complement of X. That statement is true for q <= 64 (sec. 3), but the published induction does not prove it.

We also tested the natural repair "the interior burns even if an L-shaped part of the boundary at one corner stays
unburnt" (which Case 4 would need for the overlap of E_1 and E_2). It fails: burning succeeds only when at most the
corner point is held unburnt, for every q tested. A correct general proof needs a different invariant. We did not find
one within this task. The burning order on the tile (computed) propagates along long straight lines of Lap = 1 through
both parent copies at once, so the coupling between E_1 and E_2 is essential.

Partial general result (proved, all q; not sufficient on its own): with q_1 > q_2, a = q_2, b = q_1, the four
"arms" {(b, t) : 0 < t < a}, {(s, a) : b < s < q}, {(a, t) : b < t < q}, {(s, b) : 0 < s < a} carry Lap g = 1 (two
subtile boundaries, Lemma 4.2), so a valid Y cannot contain them (induction along each arm from the tile boundary).
The junctions (b, a), (a, b) carry Lap g = 0 and have two arm neighbours, so they are excluded as well. Hence the
interiors of E_3 and E_4 are enclosed by excluded points, and are free of Y by induction on parent 2. What remains is
the coupled region int E_1 u int E_2, where the counterexample above lives.

## 3. A tile-free certificate of (a1) and (a2), valid for any single circle

For a circle C of the band packing with exact data, `odometer_cert_general.py` does the following.
1. **Lattice and cocycle.** L = {v : A_C v in Z^2}, and f(x) = ceil(x.A x/2 + b.x) with h(v) = v.Av/2 + b.v integer on
   L, so f has the right cocycle.
2. **Odometer (a1).** Look for g = f + psi with psi L-periodic and Lap g <= 1 by least action on the torus Z^2/L:
   raise psi where Lap g >= 2. Solutions are closed under min, so this finds the least psi >= 0 if one exists. Try every
   admissible linear term b (finitely many classes mod Z^2). Success gives an integer representative with Lap <= 1 and
   the exact cocycle, i.e. A_C in Gamma_Annals, so m(C) = A_C + I is in Gamma_3.
3. **Maximality (a2) via a web.** Let W be the L-periodic union of the torus classes of the large connected component of
   {Lap g = 1}. Check:
   * (A) W is connected: all its points in a central core lie in one component inside a window of several periods,
     and translated cores overlap and cover Z^2;
   * (B) every component ("cell") of Z^2 minus W is finite: every core point off W lies in a component of
     window minus W that stays away from the window's outer layer;
   * (C) in every cell P, Dhar burning leaves nothing: the greatest Y in P with Lap(g - 1_Y) <= 1 on Y is empty.

   **Reduction lemma (proof).** Let X be infinite and connected, X != Z^2, with Lap(g + 1_X) <= 1, and Y := Z^2 minus X
   (non-empty). Note Lap(g + 1_X) = Lap(g - 1_Y).
   * W meets X: otherwise X would lie in the union of the cells; being connected, it would lie in one cell, which is
     finite by (B), whereas X is infinite.
   * Y avoids W: if p were in Y n W, then since W is connected and meets X, some edge of W joins a point p in Y n W to a
     point p' in X n W. Then Lap(g + 1_X)(p) = Lap g(p) + #(neighbours of p in X) >= 1 + 1 > 1, a contradiction.
   * So Y lies in the union of the cells. For a cell P meeting Y, every neighbour of a point of Y n P lies in P or in W,
     and none lies in Y n W. So Lap(g - 1_{Y n P}) = Lap(g - 1_Y) <= 1 on Y n P, i.e. Y n P is a valid set in P, hence
     empty by (C). So Y is empty, a contradiction.
   This is the hypothesis of Annals Lemma 4.4 (rigidity implies maximality; its proof is complete), so g is maximal.
   Maximality gives (a2) by the argument of `C1a_hessians.md` sec. 2.
4. **Mutation tests.** For matrices strictly below a peak (same centre, halved radius) the certificate fails, at the
   web-connectivity stage.

This replaces Annals Prop. 4.3 / Lemma 10.5 for each circle checked, using only Lemma 4.4 (complete) and the reduction
lemma above. It does not need the Annals tiles.

**Results** (see the logs):
* Ford circles: `ford_odometer_cert.py` (tile-based finite rigidity, all subsets of the tile interior) for q <= 64 (1260
  circles, PASS). `odometer_cert_general.py` cross-checks the Ford
  circles with q^2 <= K by the tile-free method.
* Gasket circles of curvature <= 150: 51/51 pass (the first being the Diamond circles of curvature 12, 24, 40, 60).

## 4. Which circles are gasket circles (`gasket_circles.py`)

Up to the symmetries of our families, the gasket circles are the circles of the downward packings
A^-(C_a, C_m, C_b), roots excluded, over all P-side Farey triples in [-1, 0]. The symmetries are:
* vertical translation by 2: c -> c + 1, an integral shift of all Hessians with an integer harmonic witness;
* the mirror x -> -x: the Y side, a coordinate swap of the witnesses;
* translation by (-2, 0): the walls, again an integral shift.

These are exactly the circles of B_0 strictly inside the Ford interstices on the x = 0 side. None of them is tangent to
a line, so none is a Ford circle (checked). They include the Diamond circles (tangent to the unit circles centred (1, 0)
and (1, 2)), from the root triple (-1, -1/2, 0). Up to curvature 300 there are 154 of them, modulo the period. Their
curvatures begin 12, 24, 28, 28, 33, 33, 40, 52, ...; each comes from exactly one root fill.

## 5. Options for the gasket circles, assessed

* **(i) Reduction to finitely many shapes.** Not available. The odometer of C depends on C's integer curvature
  coordinates (lattice L_C, tile, pattern). There are infinitely many inequivalent ones, and the Apollonian group acts on
  Descartes quadruples, not on the patterns, in any finite way. Annals' own proof is an induction over all of B.
* **(ii) Certified checks up to curvature K, plus a written argument for the rest.**
  * The checks are now available (sec. 3) and fast for small K.
  * The "written argument for the rest" would be the Annals maximality induction, which is the flawed part.
  * So (ii) certifies finitely many circles. In area terms these are the large gasket pieces. Since D^2 u in dGamma is
    needed almost everywhere, finitely many circles do not suffice.
* **(iii) Pinning and line-checking the Annals steps we rely on.**
  * (a1) existence: secs. 5-9 and Lemma 10.1 (tiles, boundary strings, tile odometers, gluing), plus Lemma 10.2 for
    Lap <= 1 via Lemmas 10.3-10.4. Not line-checked here: about 40 pages.
  * (a2) maximality: Lemma 10.5 and its Claim. Line-checked as far as its structure: same scheme as Prop. 4.3, with
    Ford/Diamond base cases that are false as stated (sec. 2). Its Case 2 also uses "x in dY implies
    Lap 1_Y(x) < 0", where dY includes diagonal neighbours, which is the presentation gap noted earlier.
* **Most risk reduction per hour:** (ii) plus this report. A correct general proof of finite rigidity is the real open
  item. Candidate approaches:
  * an explicit burning order or potential function compatible with the recursive tile structure;
  * deriving rigidity from the Annals web lemma (Lap = 1 on all tile boundaries, Lemma 10.3) together with a
    recurrence argument for the cell configuration 2 + Lap g;
  * asking the authors (Levine, Pegden, Smart) whether a corrected proof exists.

## 6. Status and residual risk (replaces the C1(a) row of `docs/citations_hardening.md`)

**Update (later the same day):** Ford circles are now done for all q. `C1a_ford_repair.md` proves (IR_q) for every Ford
tile, by referee 5's chain induction. So the row "(a2) remaining Ford and gasket circles" below now applies only to the
gasket (non-Ford) circles.

| part of C1(a) | used for | status | risk |
|---|---|---|---|
| (a1) all circles | upper bound h_inf <= h, supersolution | Annals Thm 1.2 existence (secs. 5-9, 10.1-10.4), not line-checked; exact certificates for Ford q <= 64 and gasket circles up to curvature 150 | low-moderate |
| (a2) Ford q <= 64, gasket curvature <= 150 | lower bound h_inf >= h | **exact certificates** (tile-based and tile-free) + Annals Lemma 4.4 (complete) | low |
| (a2) remaining Ford and gasket circles | lower bound h_inf >= h | **published proof invalid** (Claim false as stated, base case of the general induction); statement believed true, consistent with every certified case | **moderate-high** |
| band diag(2, 0) | both | LPS-free (L9) | very low |

So **the lower bound of the Main Theorem is currently conditional on a statement (maximality of the Annals odometers
for all circles of B) whose published proof has a genuine gap.** The upper bound does not depend on it.
