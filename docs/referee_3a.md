# Referee 3a: the written glue of Step D (PROOF.md sec. 7, items 1, 3, 4, 5, 6; sec. 4.5)

Scope: the hand-written steps listed in `lines/L9/PROOF.md` sec. 7, items 1 and 3-6, on branch
`claude/sleepy-newton-ik980m` at 27c3514. Every certificate row of the ledger (PROOF.md sec. 4.2) is taken as true
as stated. Out of scope: script correctness, C1-C3, Steps A-C, Lean. Line numbers are for `lines/L10/NOTES.md`
unless another file is named.

Scripts and logs: `analysis/referee3a/chain_geometry.py` (+ `.log`) and `analysis/referee3a/tangency.py` (+ `.log`),
float64, built on `lines/L10/l10core.py` and the closed-form hexagons of L10 Thm 5.

## Verdict

**No error that breaks the proof (no class A).** Every written step in my scope is either correct as written or has a
gap that I could close with inputs already in the ledger. In two places the written argument does not prove what it
claims (B1, B2). Fixes are given below. Both are short, and neither needs a new certificate. The remaining items are
exposition and stale status text (class C).

What I tried to break and could not:
* the logic of the (II) derivation from S1-S4;
* the Y-side (2) argument of 12.6;
* the reduction F;
* the simplicity and Jordan-curve parts of Lemma T;
* the cut sequence, boundary avoidance and corner step of Lemma G.

| # | class | where | one line |
|---|---|---|---|
| B1 | B | 11.3 Step 2, l. 894-898 | The "inside, not outside" step is never argued for cut (c). The tangent-direction argument given for (a), (b) cannot decide it at (w_n, 0), where both wall chains of W_n leave along the same vertical ray (cusp). |
| B2 | B | 7.4 (iii) l. 552-570, 9.2 l. 672-687 | After cutting by A1, the text never shows that A2 lies in the face J' and not in int J_am. One line closes it. |
| B3 | B (minor) | 11.4 l. 914-931 | The face fix cites "Lemma T applied to [a, m]". Read literally (Lemma T (iii) at [a, m]), that is an infinite regress. The non-circular input exists (9.2's "fill inside" step at [a, m]), but must be cited as such. The parent-cusp cyclic order needs one more sentence. |
| C1 | C | 11.5 l. 935 | (I) is stated for "all families", but seam-P vs seam-Y hexagons are not certified interior-disjoint. Not needed: for those pairs F follows from the side regions (2). |
| C2 | C | 11.3 l. 907-913; PROOF.md l. 175, 201 | The two-sided corner localisation rests on an unproved continuity in eps. Nothing uses it: P4 and sec. 4.5 need only the outer bound (Step 3). The ledger should say "outer". |
| C3 | C | 7.4 (i) l. 546; (iii) l. 557 | Small inaccuracies: the hexagon diameter is <= 8.68, not 4.34, (dX + dY). A1 and Gamma_a^(b) share a fill, so the relevant fact is (A), not (G2c). |
| C4 | C | stale status text | L10 11.5 l. 949-951 ([open] items now closed). L10 12.6 (d) l. 1131, 1142 (GAP now certified). L11 3.7 header l. 263. L11 4.3 l. 364. L11 4.4 l. 366, 374. |
| C5 | C | PROOF.md 4.3 l. 227-232 | Says Lemma T derives "each U_i contains the LPS outer region next to Z". Lemma T does not state or prove this. As far as I can see nothing in Step D needs it, since first-order matching on the arcs comes from u_LPS = u_0 on the closed outer triangles. Either drop the sentence or add the two-line argument. |

---------------------------------------------------------------------------------------------------------------------

## 1. Lemma G (L10 11.3, 11.4)

### 1.1 What is claimed, from what

Q = [0, 1/2] x [0, 3/4] is the union of:
* the closures of G^Y(n, n+1), G_W(n, n+1), G^P(n, n+1), G^L(n, n+1) and the patches Y_n, P_n (n <= -1);
* Y_0, P_0, the band, and the corner point.

The pieces have disjoint interiors, and each is a Jordan domain with the listed boundary.

Inputs used:
* E1-E3, B1, B2, B4 (11.1);
* (G2c-side) for all four families, through F;
* (2) for each family: FI-P, S-Y, B1, and (beta3) for both walls;
* (alpha_Y), (alpha_P), (gamma_Y), FII-U, FII-X;
* Lemma T (i) for chain simplicity;
* (G3) and B1 for diameters;
* the theta-curve theorem.

This matches the ledger row G, plus G3, which the ledger lists only under P2s. Nothing beyond the ledger is used.

### 1.2 Checked and sound

* **Step 0** (eta = h cuts Q). Every piece lies in eta < h:
  * seam-P: B2, eta <= 0.50229;
  * left wall: eta < v_0 = h (B1 mirror, E2);
  * Y side and top wall: eta < f <= 0.344 (E3).

  Checked against `lemmaG_checks.log`.
* **Step 1** (the seam as a cross-cut of C).
  * E3's argument is correct: X0 lam = 0.3582 > Y0 = 0.3111 and lam > mu give S_eta > 0, and S_eta <= X0/2 < h.
  * The seam is a closed simple arc through the corner, since X, Y -> 0 as c -> -inf.
* **Step 2, the cut sequence.** I redid the bookkeeping: (a) then (b) then (c) turn R_{n+1} into G^Y(n, n+1),
  G_W(n, n+1), Y_n and R_n, with exactly the boundaries stated. Each cut's endpoints are on the current Jordan curve
  and are distinct.
* **Step 2, simplicity and boundary avoidance.** I checked every pair (cut, boundary piece) against the inputs:
  * same family, same unit interval: F (the shared first fill meets only at z, by (A));
  * same family, adjacent unit intervals: closed fills are disjoint by (I) + FII-U + S3 through F. For walls: the
    open strips of B1;
  * seam-Y vs top wall: alpha_Y + FII-X, all three cases n = m - 1, m, m + 1;
  * seam material vs wall: N5 / B1;
  * wall material vs seam: (beta3).

  No pair is missing.
* **Step 2, "inside" for cuts (a) and (b).** Correct, using the endpoint that is a relative-interior point of a
  straight or graph piece of the current boundary:
  * (a): S(n) lies on the seam arc of dR_{n+1}. The other boundary pieces are compact and miss S(n). The local side
    eta > f is outside C_Y, so the side eta < f is in R_{n+1}.
  * (b): (w_n, 0) lies on the wall segment of dR', and the eta < 0 side is outside Q.

  The tangent directions quoted in the text are not needed for these two cuts.
* **The first cut** (Y_0 against the axis) has only one face, so "inside" is trivial.
* **Step 3 (corner).**
  * The boundary of R_n lies in a disc of radius C lam^|n|, so R_n does too, because a disc is convex. Hence the
    R_n shrink to the corner.
  * Test C confirms it. Hexagons of level n lie at distance [0.258, 0.531] x lam^k from the corner for n = -2..-10,
    and [0.260, 0.617] x lam^k for n = -1 (`chain_geometry.log`).
* **B4 sectors.** Exact from H(1). They agree with `lemmaG_checks.log`.
* **Lemma G's use of Lemma T (i) for wall chains.** Fine: B1 boxes shrink to the touch.

### 1.3 B1: cut (c) "inside, not outside" is not argued (l. 894-898)

The "inside" bullet covers only (a) and (b) ("(a) leaves S(n) ...", "(b) leaves (w_n, 0) ..."), plus z_{n,n+1}.

Cut (c) runs from S(n) through z_{n-1,n} to (w_n, 0). Both its endpoints are junction points of the current boundary
dR'':
* at S(n): the seam's left arm meets cut (a);
* at (w_n, 0): the wall meets cut (b).

At (w_n, 0) the tangent-direction method fails outright. W_n has a cusp at its touch (L10 3.1 (e)), so cut (b)'s
chain Gamma^W_{Y_n}(n+1) and cut (c)'s chain Gamma^W_{Y_n}(n-1) both leave (w_n, 0) along the same vertical ray.
Directions alone cannot tell whether (c) enters R'' or G_W(n, n+1).

At S(n) the two seam chains do leave in opposite horizontal directions. `tangency.log` confirms the tangency
numerically: the contacts and the apex of Y_n's arcs converge to the horizontal like ~55/j degrees along the chain.
But an argument from local sectors at S(n) needs that tangency for the arcs, not only for the contacts, and 2.3
proves it only for the contacts.

**Fix** (uses only B1, already in the ledger):
* The wall part of cut (c) lies in fills of [n-1, n], hence in the open strip w_{n-1} < xi < w_n (B1).
* G_W(n, n+1) is the Jordan domain of a curve inside the closed strip w_n <= xi <= w_{n+1}, so it lies in that strip.
* Near (w_n, 0), the only faces of R_{n+1} are R'' and G_W(n, n+1):
  * the closure of G^Y(n, n+1) misses (w_n, 0);
  * earlier faces have boundaries that meet the wall only in [w_{n+1}, ...].
* Hence the wall chain of (c) is in R''. Its relative interior is connected and misses dR'', so all of cut (c) is in
  R''.

Alternative at S(n): int J_{n,n+1} lies in U(I_n), which is a simple polygon. The fills of I_{n-1} lie in
int U(I_{n-1}), which misses U(I_n) (N4).

Step 4 (the P side) needs the same sentence, with the left-wall strips (v_{n-1}, v_n) and (v_n, v_{n+1}) in eta.

---------------------------------------------------------------------------------------------------------------------

## 2. Lemma T (L10 7.4, 9.2) and the face fix (11.4)

### 2.1 Checked and sound

* **(i) Gamma_x^(y) is a simple arc.**
  * Consecutive chain fills share exactly one contact. Non-consecutive ones share no pair, hence no contact by (II),
    hence are disjoint by F.
  * Fills approach S(x), since the interval increments go to 0 and (G3) holds.
  * S(x) lies on no fill, so the concatenated map is injective and continuous at 1.
  * Test D: the (G3) ratio max |p - S(a)|/(dX + dY) over all subtree hexagon vertices, depth 7, is 0.875 (Y side)
    and 0.886 (P side), far below the claimed 6.51.
* **(ii) J_ab is a Jordan curve.**
  * The only fill common to the two chains is fill(a, m, b). Its a-arc and b-arc meet only at z_ab (A).
  * No other cross pair of chain fills shares a Farey pair.
* **9.2: A1 and A2 lie inside J_ab.** The vertical-segment argument is correct. Near S(c), c in (a, b), the curve J_ab
  is the graph alone. J_ab lies in the closed P side, so a vertical segment crosses it once.
* **(iv) Exhaustion.** Nested subgaps have diameter -> 0 by (G3), and their intersection is a seam point, which lies
  on J_ab and not in int J_ab.
* **The 9.1 / 11.4 local picture.** Test E checks it on the real tree, 254 nodes per side (depth 7 on [-1, 0] and
  [-2, -1]):
  * Each hexagon at z_am lies strictly on one side of l_a.
  * P side: always child-cusp.
  * Y side: parent-cusp (the two hexagons on opposite sides of l_a) at exactly the nodes where sign Lam_Y differs
    between the two gaps (34 of 254). 254 of 254 agree with the sign rule.

### 2.2 B2: the second theta-curve cut A2 is not placed (7.4 (iii), l. 562-566)

"The theta-curve theorem applied to A1, then A2" needs A2 to lie in the face J' = A1 u alpha_1(a) u Gamma_b^(a) u
S([m, b]), not in int J_am. This is never argued.

**Fix:**
* z_mb is not on J_am. It is not a seam point, and the only [a, m]-subtree fill that shares a pair with
  fill(a, m, b) is the chain fill (a, a(+)m, m), which meets it only at z_am != z_mb (F, (II)).
* So a small ball around z_mb misses cl(int J_am), which is contained in J_ab u int J_am.
* A2 starts at z_mb and lies in int J_ab, so A2 meets J', and by connectedness A2 lies in J'.

### 2.3 B3: the face fix (11.4, l. 919 and 927)

"The chain fill lies in G(a, m) = int J_am (Lemma T applied to [a, m])." If this means Lemma T (iii) at [a, m], the
proof of (iii) at [a, m] invokes the face fix at [a, m], which invokes (iii) at [a, a(+)m], and so on. That is an
infinite descent with no base case.

What is actually needed is weaker and available without circularity: int fill(a, a(+)m, m) lies in int J_am. That is
exactly 9.2's step "fill(a, m, b) inside" (l. 679-684) applied at the node [a, m]. It uses only:
* A1' is inside J_am (the S(m') argument);
* the local side of J_am at z_{a, a(+)m}.

With that citation the child-cusp argument is correct. It also needs the elementary local lemma it uses implicitly:
if three arcs leave a vertex of a theta-curve with distinct tangent rays, the three faces are locally the three
sectors.

In the parent-cusp case, a's two arcs share the tangent ray rho_a, so tangent rays do not fix the cyclic order. The
missing sentence: each arc lies in its outer triangle, which has a side on l_a, and by strict convexity the arc meets
l_a only at z. So alpha_1(a) and alpha_2(a) lie in opposite open half-planes of l_a, which fixes the order stated at
l. 926. Test E confirms the half-planes numerically.

---------------------------------------------------------------------------------------------------------------------

## 3. Y-side (2): L11 4.2 with L10 12.6 (a)-(d)

Checked line by line; **sound**.

* **(c)** Seam points lie in containers: Farey points are endpoints of descendants, U is closed, S is continuous.
* **(b)** Z meets U_L only in dZ n dU_L. This needs both sets to be closures of their interiors: Z because
  Lam_Y != 0 (Thm 4), U because it is a simple fan polygon. With R n dZ = contacts, (b) follows.
* **(a)** I rebuilt the lambda / kappa / kappa' case analysis:
  * the "last node containing c" exists because the root's closed interval contains c;
  * the three sub-cases are S2, S4 and S3 + N1 + N2 exactly;
  * the other-unit-interval case is 4.4 for root contacts and S3 + N4 for the rest;
  * integer and irrational c are covered.
* **(i)** Same structure; correct.
* **(d)**
  * The xi > 0 vertex check is now in `yside2_parts.py` (lines 67-68, log lines 3, 6, ...). A polygon lies in the
    hull of its vertices, so U(I_n) lies in {xi > 0, eta > 0, xi <= 1/2}, touching xi = 1/2 only at S(0).
  * The two-component decomposition of {0 < xi < 1/2, eta > 0} minus the graph is correct (f continuous, f > 0).
  * Connectivity of the union of fills holds through tree adjacency, since parent and child share z(child).

  The status line at l. 1131 and the GAP paragraph (l. 1142) are stale (C4).

---------------------------------------------------------------------------------------------------------------------

## 4. (II) from S1-S4 (L10 12.5, l. 1062-1072)

**Sound.** Every contact is z_ab(nu) for exactly one node nu.
* **Ancestor and descendant:** the descendant lies in U_L or U_R (containment, N1), and S1 excludes it.
* **Lowest common node mu:** depth 1 is S2, depth 2 is S4. At depth >= 3 the grandparent exists and lies in the
  L-subtree (possibly L itself), so S3 + N1 put h in int U_L. Also int U_L n U_R is empty, because U_R is the closure
  of its interior and the interiors are disjoint.
* **Unit intervals:** cone nesting. I checked the inclusion S(-m-1) + cl C contained in S(-n) + cl C for m < n - 1,
  which uses (c) of L11 3.6 and convexity of C.

The only implicit assumption is "U is the closure of its interior". A valid fan with possibly zero-area triangles
could in principle have a spike, but at real nodes Lam_Y != 0 and the spike case would need two consecutive
degenerate triangles. I do not consider this an issue.

I did **not** check that the real nodes are covered by the certified parameter set. That is cert interface, out of
scope.

---------------------------------------------------------------------------------------------------------------------

## 5. Reduction F (L10 11.5)

**Sound.** R n R' lies in Z n Z', which lies in dZ n dZ' by (I) (convex sets with interior). So R n R' lies in
(R n dZ) n (R' n dZ'), which is contacts(t) n contacts(t'), and those are shared contacts by (II').

* **(a):** each outer triangle has exactly two sides on dZ. gamma_i is strictly convex and tangent at its ends, so it
  meets those sides only at x_j, x_k. The contact-triangle edges are interior chords, because c_i is not collinear
  with x_j, x_k. Correct.
* **(II') seam-P and walls:**
  * disjoint intervals: contact xi is a strict mean of strictly increasing S_xi (resp. a weighted mean of touches),
    so the open strips are disjoint;
  * nested intervals: strict decrease of eta. For seam-P the H offsets of z_am, z_mb are -(2r+1), -(r+2) < 0. For
    walls, the heights Dw decrease strictly.

  Correct, including different unit intervals.
* **C1:** (I) is claimed for "all families". Interior-disjointness of seam-P vs seam-Y hexagons is not certified,
  and neither is that of left-wall vs seam-Y hexagons. For those pairs the fill-level statement follows instead from
  the side regions: seam-P and left-wall Z lie in {eta > f}, seam-Y fills in {eta < f}. Lemma G uses only this. The
  text of 11.5 should say so.

---------------------------------------------------------------------------------------------------------------------

## 6. Sec. 4.5 (corner localisation), read as time allowed

Steps 1-3 use only the outer bound from Lemma G Step 3: level-n pieces lie within C0 lam^|n| of the corner (test C:
C0 ~ 0.62). That bound is proved. Points at distance r then meet only labels |c| <= N(r), so
|D^2 u*| <= C(1 + ln 1/r) a.e.

The Fubini-along-parallel-segments step is standard for Lipschitz Du*:
* along a.e. parallel segment, the directional derivative exists a.e. and equals D^2 u* e;
* continuity of Du* then passes the bound to the given segment.

The two-sided bound of 11.3 (l. 907-913) argues that a chain's distance from the corner is "a continuous positive
function of eps on [0, Y0]". That is not proved: it is a statement about infinitely many fills, including at
eps = 0. It is also not used. PROOF.md's ledger rows P4 and G say "two-sided" and should say "outer" (C2).

I did not re-check the Hessian bound |c| + 3 (P4, out of scope) or Lemma B1 beyond its use here.

---------------------------------------------------------------------------------------------------------------------

## 7. What I could not check

* The real-parameter covering and the script-to-object interface: PROOF.md sec. 7 item 2, another referee.
* LPS (A): Apollonian arcs are simple and strictly convex, with end tangents on the hexagon sides. Cited (C1).
* That the patch regions of Lemma T contain LPS's outer degenerate triangles (C5): not stated anywhere in the
  written steps. I believe it is not needed.

## 8. Numerical tests run (float64)

* `chain_geometry.py` / `.log`:
  * A, B: angular profile of chain hexagons seen from S(x), x = -1/2, -1, -2/3, both sides, up to j = 30.
  * C: corner distances / lam^k, n = -1..-10.
  * D: the (G3) ratio.
  * E: the 9.1 / 11.4 sector pattern on 2 x 254 nodes.

  The closed-form z_am, z_mb agree with `l10core.gap` to a relative 1.3e-4 at the deepest chain nodes (float
  cancellation, dX + dY ~ 1e-9). At depth <= 7 the agreement is much tighter.
* `tangency.py` / `.log`: angles of the two contacts and of the apex c_x along each chain, j <= 40 (float limit).
  All converge to the claimed tangent (horizontal for Y, vertical for P), like ~55/j degrees.

---------------------------------------------------------------------------------------------------------------------

## Follow-up: check of the L10 fixes (d2f1c69, 2b7c47d; merged 5fd758a)

Read: `git diff abc801e 5fd758a -- lines/L10/NOTES.md lines/L11/NOTES.md`, and PROOF.md at 5fd758a.

| item | verdict | note |
|---|---|---|
| B1 (Lemma G cut (c)) | **closed** | 11.3 now uses the B1 strips. Points of the wall chain of (c) near (w_n, 0) have xi < w_n strictly. The closure of G_W(n, n+1) lies in xi >= w_n. The closure of G^Y(n, n+1) and of the earlier faces miss a neighbourhood of (w_n, 0). The argument is correct and the P mirror (eta strips v_{n-1}, v_n, v_{n+1}) is stated. The precise versions of (a) and (b) are also now written. No new issue. |
| B2 (Lemma T, placement of A2) | **closed** | z_mb is not on J_am (F, (II)), so a ball around z_mb misses cl(int J_am), and A2 lies in J'. Correct. Nit: J' denotes a curve in 7.4 and a face here. The superseded sentence "A1, A2 leave S(m) along the vertical tangent" in 7.4 (iii) is still present, but 9.2 replaces it. No new issue. |
| B3 (face fix) | **closed** | 11.4 now cites 9.2's "fill inside" step at [a, m], which is non-circular, and states the three-sector local lemma. The parent-cusp order is fixed by the half-plane sentence. That the two outer triangles lie on opposite sides of l_a is the 9.1 sign rule (hexagons on opposite sides), which it would be worth citing explicitly. No new issue. |
| C1 (F, scope of (I)) | **closed** | 11.5 (I) now lists exactly the certified pairs and routes P vs Y, and left wall vs Y, through (2). |
| C2 (two-sided localisation) | **closed in L10, not closed in PROOF.md** | L10 11.3 now labels it "NOT proved and NOT used". PROOF.md at 5fd758a still says "two-sided" in ledger rows P4 (l. 175) and G (l. 201). It should say "outer bound (Step 3)". |
| C3 (diameter 8.68; (A) vs (G2c)) | **closed** | Both corrected in 7.4 (i), (iii). |
| C4 (stale status text) | **closed** | L10 11.5 (II') items, L10 12.6 (d), and the L11 3.7, 3.8, 4.1-4.5 headers are all updated and consistent with the ledger. |
| C5 (PROOF.md 4.3, outer region in U_i) | **not addressed** | Not in the fix list. PROOF.md l. 227-232 still attributes this to Lemma T. As before, I believe it is not needed. |

No fix opens a new gap.
