# L24: the Laplacian of the Annals odometer at subtile junctions (repair of Annals Lemmas 10.2-10.3)

**STATUS (2026-12-14): line PAUSED.** The authors' Lean formalization (Trellis), together with L8's 42 bridge theorems,
now covers every Annals statement the project's proof uses. Both are built and axiom-checked by a weekly GitHub workflow
(first run passed 2026-12-14). This re-proof is kept as an independent second route and can be resumed if one is
wanted. Where L24's items stand:
- **Proved and refereed (PASS / PASS WITH FIX, fixes applied):**
  - FD-SG and the Diamond-corner one-owner clause (8.5; R13, R14);
  - (LE), (SS), (DS) (9, 9.1, 9.2; R15);
  - Theorem 10.1 step 1 and the 8.7 N ≤ 1 bound (R26);
  - Lemma 10.4 + 10.4a, Diamond continuation (R25);
  - the post-Diamond (EF-4) tile part, all k ≥ 2 (14.9, 14.10; R25 PASS);
  - (R1-base) steps 2–3, data and negatives (14.1, 14.2; R16).
  - All are conditional on the cited inputs named in each section: FD-ID (L23 11.26, R27), AFF, SHAPE, L23 11.22,
    DT1/DT2(b), PCHAIN.
- **Proved, no referee report:**
  - Lemma 10.5 (Ford continuation);
  - (B-F, c4 > 0) by route (b): Cases I and II-D outright, Case II-g given PCHAIN steps 1–2 (14.7, 14.7a);
  - the terminal parity law (PAR) (14.7);
  - AFF along {A, Y} chains (14.5; R16 checked the k ≥ 2 fix only).
- **Superseded but correct:** Theorem 10.3, as a route to (N1). The route is now Theorem 10.1 step 1 + PCHAIN + CEN
  (R25).
- **Certified only:** (R1-base) itself (to 600, via L21/L26; off the critical path by PCHAIN); the shift laws and Ford
  wall laws of 12–13 (to 4800).
- **Open / unfinished:**
  - the (EF-4) slope part (as at every terminal; L23 11.22 / SINST);
  - route (a) for (B-F), blocked at (EXCL) (14.6);
  - the metric shape lemma OCT, probe on hold, verdict "unclear" (14.8);
  - (T_k) wall touching, Ford–Ford contacts and the wall deficit (13.13; parked);
  - the Diamond shift law at k = 6 (12.3; untested).
- **Referee items still open for L24:** none pending on the path. Theorem 10.1 step 2 (fordiface) was read by R25 (PASS).
  The route-(b) sections 14.4–14.8 have no referee report.
- No background jobs are running. Every log cited above is committed.


Source: Levine-Pegden-Smart, arXiv 1309.3267 v4 ("Annals"), read from the arXiv LaTeX (not committed). Numbering is
counted from the source (theorem counters shared within a section, definitions included); the LaTeX label is given
too. Sec. 9: Def. 9.1 [d.comp], Lemma 9.2 [l.gluing], Def. 9.3 [d.O0] (tile odometer, subodometers), Lemma 9.4
[l.Oancestor], 9.5 [l.osym], 9.6 [l.induct-adjacency], 9.7 [l.odomboundarystring], 9.8 [l.otile], 9.9 [l.otileR],
9.10 [l.hasodom]. Sec. 10: Lemma 10.1 [l.periodic], 10.2 [l.web], 10.3 [l.interior], Remark 10.4, Lemma 10.5
[l.maximal]. Sec. 4: Lemma 4.2 [l.fordlap], Lemma 4.6 [l.diamondlap]. (L23's scripts number sec. 9 differently; the
labels are unambiguous.)

Labels: [proved] = proof written here; [cert] = script, range, log; [cited] = Annals statement, checked against the
LaTeX. "Generic" = neither Ford (a parent is a line) nor Diamond (two unit parents); "FD" = Ford or Diamond.

## 0. Summary

| item | statement | status |
|---|---|---|
| W | Lap g_C = 1 on the web (the true half of Lemma 10.2) | [proved] given (M) = Moreover clause of Lemma 9.8 WITH the hypothesis N̄(x) ⊆ T0 ∪ T0' (false as printed at seam ends, L23), used with the diagonal pair at triple points; (M) [cert] to 1500; its proof needs L23's diagonal lemma (S2), open |
| F | **pair lemma** (corrected Lemma 10.2): for L/R/S-adjacent pieces, the global extensions differ by at most 1 at every neighbour of a common vertex, and agree across every edge whose two squares the pair covers. Implies L23's Lemma 10.2* | [cert] depth <= 2, c <= 300; depth 3, c <= 200 |
| K2 | k = 2, x != cent: Lap g = 1, via a covering chain | chain existence [cert] c <= 600; the deduction [proved] |
| J | at each junction (k = 3) and each c4 = 0 centre, some L/R/S pair of pieces bounds Lap g >= 0 through F | pair existence [cert] c <= 600; the deduction [proved] |
| CNT | period sum of the predicted pattern = 1 | [proved]: L21's Mass Lemma (refereed by R12); the original sec. 5 argument via the count (*) is kept as a cross-check |
| **10.3** | Lap g_C = P_C on Z^2 for every circle (gives R2, R3, R4) | **[proved] from W ((M) in chain form, FD-ID), K2-existence and (LB)** (sec. 6.1, R12 sec. 2). (LB) at junctions and centres follows from F + (J); there are no generic k >= 4 points (L21 Lemma 4T) |
| GR | ghost rule (sec. 4), equivalent to Lemma 10.3 at k >= 2 | equivalence [proved]; rule [cert] c <= 1500 |
| MT0 | g_C <= G_S on all of T_C, for each of the six subtiles S; gives R2 directly | [cert] c <= 1500 (22,348 subtiles); false one level deeper and just outside T_C |

**What is proved and what is not.** Lemma 10.3, and with it R2 (Lap <= 1, what (a1) needs) and R3 (the lower bound
Lemma A uses), is reduced to:
- one analytic statement, F, the corrected form of Lemma 10.2, [cert] only;
- three existence statements about tiles and adjacency types that involve no odometer values: (M) at web points, chains
  at k = 2 points, pairs at junctions, all three [cert] ("no generic k >= 4 point" is now proved, L21 Lemma 4T). (The count (*) is no longer
  needed: L21's Mass Lemma proves CNT.)
The reduction is [proved]. A proof of F by the Annals induction (Lemma 9.6) stalls at one configuration: a seam of
the decomposition of one tile ending on the boundary where the other tile sits (sec. 8). MT0 gives R2 independently,
also [cert] only. Every statement here holds in every case computed. Nothing here is proved for all c without a
[cert] input.

## 1. Setup

Fix C0 with proper quadruple (C0; C1, C2, C3), tile T0 = T_{C0}, global odometer g = g_{C0} (Lemma 10.1). Its
restriction to each subtile S = T_i^± is the subodometer h_S (Def. 9.3), an odometer translation of the canonical
tile odometer h_{C_i} of C_i: h_S(x) = h_{C_i}(x - t) + α·x + b. Define the **global extension**

    G_S(x) := g_{C_i}(x - t) + α·x + b      (x ∈ Z^2),

with g_{C_i} normalised to agree with h_{C_i} on T_{C_i}. So G_S = g on T(S) (vertex footprint). Lap G_S(x) =
Lap g_{C_i}(x - t), since affine terms are harmonic.

A **piece** is an iterated subtile of a tile of T0 + Λ_{C0}, carrying the restriction of g (a tile odometer by Lemma
9.4 [cited]); G_P is defined the same way. A **chain** is a set of pieces of one circle C' whose global extensions
are the same function G'. The **ghost deviation** of S at y is δ_S(y) := g(y) - G_S(y). k(x) is the number of
non-degenerate subtiles whose boundary contains x (L20/L23 convention).

**Lemma 0 (left-lattice adjacent pieces form a chain) [proved].** Let P, P' be pieces of circle C' with
T(P) ∩ T(P') ≠ ∅, and either (c' > 1) left-lattice adjacent (centroids differ by v = ±v_{j0}(C'), slopes by
a = ±a_{j0}(C'), same sign), or (c' = 1, where left-lattice adjacency is not defined) the slope difference a equals
A_{C'}·(the centroid difference v) [R12 F1]. Then G_P = G_{P'}.

*Proof.* Tile odometers of one circle are unique up to odometer translation (Annals, sentence after Lemma 9.5
[cited]), so h_{P'}(x) = h_P(x - v) + a·x + β, and by definition G_{P'}(x) = G_P(x - v) + a·x + β. Lemma 10.1 for C'
gives g'(y + v) = g'(y) + a·y + g'(v) (g' = g_{C'}, with a = a_{j0} = A_{C'} v_{j0}, Lemma 5.2), hence
g'(y - v) = g'(y) - a·y + const, and G_P(x - v) + a·x = G_P(x) + const. So G_{P'} - G_P is constant; it vanishes on
T(P) ∩ T(P'), where both equal g. For c' = 1, A_{C'} is integral and g' = q_{A_{C'}} plus an affine function, so
g'(y - v) = g'(y) - (A_{C'}v)·y + const directly, and the same computation applies. ∎

**Lemma 1 (identity) [proved].** For x ∈ T(P): Lap g(x) = Lap G_P(x) + Σ_{y ∈ N(x) \ T(P)} δ_P(y).
*Proof.* g = G_P at x and at the neighbours in T(P). ∎

**Lemma 2 (chain lemma) [proved].** Suppose a chain of circle C' covers N̄(x) = {x} ∪ N(x) and x ∈ ∂T(P) for one of
its members P. If Lap g_{C'} = 1 on ∂T_{C'} (statement W for C'), then Lap g(x) = 1.
*Proof.* g = G' on N̄(x), so Lap g(x) = Lap G'(x) = Lap g_{C'}(x - t) with x - t ∈ ∂T_{C'}. ∎

## 2. R1: the replacement for Lemma 10.2

Lemma 10.2 as printed has two halves. The right/subtile-lattice half ("Lap = 0 if a square at x is uncovered") is
false (L23; smallest counterexample the Diamond circle c = 12). Downstream (lines/L9 PROOF.md, L20 Theorem R) uses
only: (i) Lap g_C = 1 on the web, and (ii) the k = 2 values inside Lemma 10.3. The replacement:

**Theorem W (web) [proved, given (M) below and the FD base cases].** For every C ∈ B, Lap g_C = 1 on ∂T_C, hence on
the web ∂T_C + Λ_C (Lap g_C is Λ_C-periodic by Lemma 10.1).

(M) [chain form; cert; R12 F3]. For generic C0, a neighbour T0' = T0 + v_{i0} in the tiling, and x ∈ T0 ∩ T0' with
N̄(x) ⊆ T0 ∪ T0': a chain of one circle C', c' < c0, whose members are proper ancestor tiles of T0 or of T0', covers
N̄(x). This is what `thickweb.py` certifies and all the proof of W uses.
Source [cited; R12 F2]: for c_i > 1 it is the Moreover clause of Lemma 9.8 [l.otile] ("a pair of proper ancestor
odometers ... pairwise left-lattice adjacent"; by Lemma 0 such a pair is a chain once their tiles meet, which holds
for touching string tiles). For c_i = 1 it is a sentence in the proof of Lemma 10.2 [l.web] ("four tile odometers for
C_i = (1, 1+2z) ... cyclically left-lattice adjacent"), attributed there to the proof of 9.8; for unit tiles read
"left-lattice adjacent" as in Lemma 0's c' = 1 case.
- As printed (without the added hypothesis) (M) is FALSE at the two ends of every seam T0 ∩ T0', where N̄(x) is not
  inside T0 ∪ T0' (L23 REPORT.md sec. 3.3, d79637d: 12,504 points to c = 1500; smallest the Diamond circle c = 12,
  w = 17+12i, u = v_10, x = (2,-1)).
- With the added hypothesis it holds at all seam points to c = 1500 (L23 `annals_moreover.py`) [cert], and in chain
  form at every web point of every generic circle (`thickweb.py`; logs `thickweb_400.log`; `thickweb_1500.log`: run in progress).
- The published one-sentence justification does not prove it. The missing step is L23's diagonal lemma (S2): at
  each seam point with N̄(x) ⊆ T0 ∪ T0', some touching pair of string tiles (one per side) has squares on a common
  diagonal at x. (S2) is open (sec. 8). Lemma 9.7's i = 2 case and "interior string tiles are proper ancestors" are
  [cited] (asserted in Annals, not proved there).

*Proof of W (given (M) in chain form and FD-ID).* Induction on c.
- c = 1: one vertex class per period, and Σ_period Lap g_C = c·tr A_C = 1, so Lap g_C ≡ 1.
- FD circles: Lemma 4.2 (Ford: Lap = 1 on ∂[0,q]^2, the tile boundary) and Lemma 4.6 (Diamond: Lap = 1 on
  T_k \ T_k') [cited], applied to g_C through the **FD identification (input FD-ID)**: the sec. 9-10 odometer g_C of
  a Ford/Diamond circle equals the sec. 4 function g_pq / g_k up to a grid rotation, a harmonic quadratic and affine
  terms (R27 FIX 3). Annals implies this
  (Props. 5.4/5.5 [p.fordlattice, p.diamondlattice], the uniqueness sentence after Lemma 9.5, Lemma 9.2) but needs
  "g_pq on [0,q]^2 is a Def. 9.3 tile odometer with the E_i as subodometers", which it asserts and never proves
  [R12 F4]. Status: **[proved, L23 11.26; R27 PASS WITH FIX, fixes applied]**. Earlier: [cited, implicit] +
  [cert] (L23 annals_odo WEB, c <= 1500; R12 W check, all 948 FD circles to 1500).
- Generic C0, x ∈ ∂T0. T0 + Λ is a tiling by discs in which each tile meets exactly the six tiles T0 ± v_{i0}, and
  for c0 > 1 no vertex lies in four tiles (Thm 7.4 and (T3) of Lemma 7.3 [cited]). So x lies in two or three tiles,
  and each tile's squares at x form one arc (tiles are discs).
  * Two tiles A, B (x interior to a seam): all four squares at x lie in A ∪ B, so N̄(x) ⊆ A ∪ B.
  * Three tiles (x an end of a seam, i.e. a triple point): the squares split 2, 1, 1 among A, B, C, with A owning two.
    Take the "diagonal pair" (A, B), dropping a one-square tile C. Each edge at x of C's square is shared with a
    square of A or of B, so all four neighbours of x are vertices of squares of A ∪ B: N̄(x) ⊆ A ∪ B. (These are the
    points where (M) as printed fails; this is why the pair must be chosen.)
  In both cases A and B touch, so they differ by some ±v_{j0}. After a translation by an element of Λ (Lap g is
  Λ-periodic), (M) applies to (A, B, x): a chain of a circle C' with c' < c0 covers N̄(x). Each member containing x is a proper ancestor tile of A or of B, and x ∈ ∂A ∩ ∂B, so x is on
  that member's boundary. Lemma 2 and W(C') give Lap g(x) = 1. ∎

**Lemma 10.2-GA (pair form, corrected) [cert].** Let p1, p2 be pieces (levels 0-2 around T0, as in L23's
annals_web.py) related by L, R or S adjacency, x ∈ T(p1) ∩ T(p2) interior to T0, y ∈ N(x). If both squares along the
edge xy lie in T(p1) ∪ T(p2), then G_{p1}(y) = G_{p2}(y). At every neighbour, |G_{p1} - G_{p2}| <= 1.
`pairs.py 300` (log `pairs_300.log`): 197,488 covered edges (L 22,352; R 19,680; S 155,456), no failure; |D| <= 1
at all 312,128 neighbours.

*Consequence (L23's Lemma 10.2*) [proved from 10.2-GA].* If all four squares at x lie in T(p1) ∪ T(p2) and x ∈ ∂T(p1),
then h = G_{p1} on N̄(x) and Lap(h1 ∪ h2)(x) = Lap G_{p1}(x) = 1 by W.

What replaces the false "0" half: when a square at x is uncovered, G_{p1} - G_{p2} is 0 or a ±1 dipole on the two
neighbours bounding the uncovered square, and which one occurs is not determined by the pair (it depends on what
covers the missing square). That is why no pair-level rule gives Lemma 10.3 at k = 3.

**K2 (the k = 2 case of Lemma 10.3) [cert; deduction proved].** For generic C0 and x ∈ int T0 with k(x) = 2,
x ≠ cent(T0): a chain of the hierarchy of T0 (pieces of one smaller circle with one global extension) covers N̄(x), with
x on the boundary of a member. Hence Lap g(x) = 1 by Lemma 2 and W. `thick.py 600` (log `thick_600.log`). The same
search finds **no** covering chain at any k = 3, k = 4 or centre point (where Lap < 1), as it must.

Which chains occur (`thick.py 150 compose`): at an S-adjacent seam T_i^±|T_j^∓, the parent-circle subtile together with
C_j-pieces of the other subtile at depth 2-3 (the boundary strings of Lemma 9.7); at the seams T_1^±|T_m^± and
T_1^+|T_1^-, chains of a smaller circle drawn from both sides at depth 2-4. So K2 is the interior analogue of (M);
a proof would follow the boundary-string argument of Lemmas 9.7-9.8 through the double decomposition. Not written.

## 3. R2: Lap g <= 1 (what (a1) needs)

**MT0 [cert].** For each C0 with 1 < c0 <= 1500 and each of its six non-degenerate subtiles S: g <= G_S on every
vertex of T0. `minform.py 1500` (log `minform_1500.log`): 22,348 subtiles, no failure.

**Corollary (R2) [proved from MT0].** If MT0 holds for C0 and Lap g_{C_i} <= 1 for its parents, then Lap g_{C0} <= 1 on
int T0; with W, everywhere.
*Proof.* x ∈ int T0 lies in some T(S); N(x) ⊂ T0, so δ_S <= 0 on N(x) and Lemma 1 gives Lap g(x) <= Lap G_S(x) <= 1. ∎

So g_{C0} restricted to T0 is the pointwise minimum of the six G_S. Limits of this form [cert counterexamples]:
- It is false one level deeper: g <= G_P on T0 fails for pieces P at depth 2. Smallest: C0 = (25, 49+20i) (FD) and,
  generic, C0 = (28, 49+20i) with P a unit piece inside T_3^+ (`mt0deep.py 100`, log `mt0deep_100.log`).
- It is false just outside T0 (G_S - g = -1 one step outside T0 already for c0 = 33; `viewD` in NOTES.md).
So MT0 is a statement about a circle and its parents on one tile, not a global min formula. No proof found.

At k >= 2 points the deviations are rigid (`minform.py 1500`): δ_S = 0 on N(x) at every k = 2 point; exactly one
neighbour with δ_S = -1 at k = 3; two at k = 4; plus one extra -1 at the centre.

## 4. The ghost rule (it implies Lemma 10.3 at k >= 2)

**Ghost rule GR.** Let x ∈ int T0 with k(x) >= 2, S a subtile with x ∈ T(S), y ∈ N(x) \ T(S). Then δ_S(y) = -1 if
the edge xy is separating (no subtile owns both squares along it), and 0 otherwise; at x = cent(T0) there is one
further -1.

**GR implies Lemma 10.3 at k >= 2 points without overlap squares [proved, given (E); R12 F5, F6].** The converse does
not hold: Lemma 10.3 fixes only Σ_y δ_S(y), not the individual values. (E): if x, y ∈ T(S) are adjacent, some square
of S contains the edge xy. (E) is not implied by I(S) being a disc; it is [cert] for every tile with c <= 1500 and
every placed subtile (R12 `ref12_edges.py`, `ref12_check.py`: 0 uncarried edges). (E) is used only here, not in the
main chain. Proof: if no square at x lies in two subtiles, the subtiles at x occupy k cyclic arcs (tiles are
discs, no pinch at a vertex: the tile property quoted in the proof of Lemma 10.2 [cited]); S's arc covers its edges
including its two boundary edges, so the separating edges not at S's arc number k - 2. Lemma 1 and W(C_S) (x ∈ ∂T(S))
give Lap g(x) = 1 + Σ δ_S = 1 - (k - 2) - 1[cent] = 3 - k - 1[cent] under GR. (E) makes the neighbours of x in
T(S) exactly those across S's arc edges. ∎

**[cert]** `ghostrule.py 1500` (log `ghostrule_1500.log`; the corner convention is checked there as "ov conv"). GR holds at every k = 2, 3, 4 point, except at "corner"
points where a square at x lies in T_1^+ ∩ T_1^- and a third subtile T_m^± is present. There the rule holds after
assigning the overlap square to T_1^∓ (the subtile S-adjacent to T_m^±). To c = 300 corner points occur only at FD
circles.

At k = 3 points (`k3chains`, NOTES.md): every chain covering x and three of its neighbours, with x on a member's
boundary, has δ = -1 at the fourth neighbour. So Lap g(x) = 0 there (Lemma 1), and the k = 3 value is the statement
"the chain's ghost exceeds g by exactly 1 one step across the opposite seam".

## 5. Counting: the predicted pattern sums to 1

Let P = P_{C0} be the predicted pattern: 1 on ∂T0; 3 - k - 1[cent] at k >= 2; P_{C_S}(x - t) at points interior to
a subtile S (well defined on int T_1^+ ∩ int T_1^- by induction, since both equal Lap g there once Lemma 10.3 holds
for C1).

**Lemma CNT [proved; R12 F7].** For every C, Σ_{x ∈ Z^2/Λ_C} P(x) = 1. Equivalently
Σ_{x ∈ int T_C} (1 - P(x)) = c - 1. **This is L21's Mass Lemma (lines/L21/R2_upper.md sec. 4.2, refereed by R12),
which proves Σ_W(k - 2) = n - 2 and "cent ∈ W iff c4 = 0" by Euler's formula. Cite it.** The argument below is the
original one; it uses the count (*), which is [cert] only, and is kept as a cross-check.

(*) For generic C0: T_1^+ ∩ T_1^- consists of exactly c4 squares (c4 = 2(c1+c2+c3) - c0, the Soddy precursor's
curvature); there are exactly four k = 3 points and no k = 4 point, so Σ_{k(x) >= 2}(k(x) - 2) = 4; and x = cent(T0)
is a k >= 2 point (then k = 2) iff c4 = 0. [cert] `counts.py 1500` (log `counts_1500.log`; to c = 200: 152 generic
circles, 36 of them with c4 = 0, all as stated). The FD circles have other counts (n3 = 2, or k = 4 points) and are
covered by sec. 4 of Annals.

*Proof.* (a) Equivalence. T0 + Λ is a tiling by discs, each meeting exactly six neighbours along simple paths, with
exactly two Λ-classes of triple points and no vertex in four tiles (Thm 7.4, (T3), c > 1 [cited]). Let b = |∂T0|.
Boundary vertices other than the 6 triple points lie in exactly two tiles, so ∂T0 contributes (b - 6)/2 + 6/3 =
b/2 - 1 classes. T0 is a simple lattice polygon of area c, so Pick's theorem gives c = I + b/2 - 1 with I = |int T0|.
Hence Σ_{period} P = Σ_{int T0} P + b/2 - 1 = Σ_{int T0} P + c - I, which is 1 iff Σ_{int T0}(1 - P) = c - 1.
(b) Induction, generic C0. Every x ∈ int T0 with k(x) <= 1 is interior to some subtile: the squares at x lie in
subtiles, and a subtile containing x whose boundary misses x contains all four squares. Two subtile interiors meet
only in int Q, Q = T_1^+ ∩ T_1^- the C4-tile (Lemma 7.3 (T6) and Q_4^- = S_4^+ [cited]), on which both sub-patterns
equal P_Q. A point interior to a subtile has k <= 1. So, by inclusion-exclusion and the induction hypothesis,

    Σ_{int T0}(1 - P) = Σ_{six S}(c_S - 1) - (c4 - 1)·1[c4 >= 1] + Σ_{k >= 2}(k - 2 + 1[cent])
                      = (c0 + c4 - 6) - (c4 - 1) + 4 = c0 - 1          (c4 >= 1; the centre is not k >= 2),
                      = (c0 - 6) + 4 + 1 = c0 - 1                      (c4 = 0; no overlap, the centre is k = 2),

using 2(c1 + c2 + c3) = c0 + c4 (Descartes) and (*). (For c4 = 1, int Q is empty and the overlap term is 0.) FD circles: P is Lap of the explicit sec. 4 odometers
(Lemmas 4.2, 4.6 [cited]), and Σ_{period} Lap g = c·tr A_C = 1. ∎

**Corollary (period sum of g) [proved].** Σ_{period} Lap g_C = 1: by Lemma 10.1, g - x^T A x / 2 - b·x is
Λ-periodic, so the average of Lap g over a period is tr A_C = 1/c and a period has c points.

## 6. Reduction: a one-sided bound at k = 3 gives all of Lemma 10.3

### 6.1 The counting reduction

**Theorem [proved; R12 F8-F10].** Assume:
- W for every C (so (M) in chain form, sec. 2) and the FD base (Lemmas 4.1, 4.2, 4.5, 4.6 with FD-ID);
- the sec. 9 restriction (Def. 9.3: g restricted to a subtile is an odometer translation of the parent's tile odometer);
- for every generic C in B, K2 (covering chains at k = 2 points other than the centre);
- for every generic C in B, **(LB)** Lap g_C(x) >= 3 - k(x) - 1[x = cent] at every x ∈ W with k(x) >= 3, and at cent
  when cent ∈ W (W = {x ∈ int T_C : k(x) >= 2}).
Then **Lap g_C = P_C on all of Z^2** for every C in B (hence Lemma 10.3 and Lap g_C <= 1). The same holds with the
uniform reverse inequality (<= at all those points) in place of (LB).

*Proof.* Induction on c, with the induction statement "Lap g_C = P_C on Z^2" (Lemma 10.3 alone does not give the
values at points interior to subtiles of subtiles). Units: Lap ≡ 1. FD circles: the FD base. Generic C0: Lap g = 1 = P
on ∂T0 (W); = 1 = P at k = 2 points other than the centre (K2, Lemma 2, W); at points interior to a subtile S,
Lap g(x) = Lap G_S(x) = P_{C_S}(x - t) by the restriction and the induction hypothesis on Z^2 (on int Q both owners
give P_{C4}). By the partition of int T0 (sec. 5 (b)), the remaining points of a period are exactly
U = {x ∈ W : k >= 3} ∪ ({cent} ∩ W). Σ_period Lap g = 1 (corollary) and Σ_period P = 1 (Mass Lemma), so
Σ_U (Lap g - P) = 0. Under (LB) every term is >= 0, hence every term is 0. No count of k = 3 or k = 4 points is
used. ∎

Under central symmetry (Lemma 9.5 [cited]: x ↦ h(2cent - x) is an odometer translation of h, and it maps
T_i^+ to T_i^-), the four k = 3 points of a generic tile form two symmetric pairs with equal Laplacian, so the sum
alone gives L_a + L_b = 0 when c4 >= 1, and 2(L_a + L_b) + L_cent = 0 when c4 = 0 [R12 F11]. One more relation is
needed; (LB) is the simplest.

### 6.2 The junction bound from the pair lemma

**Pair lemma F (corrected Lemma 10.2).** Let p1, p2 be pieces related by left-, right- or subtile-lattice adjacency
(Sec. 9 definitions), x ∈ T(p1) ∩ T(p2), y ∈ N(x), D = G_{p2} - G_{p1}. Then |D(y)| <= 1, and D(y) = 0 when both
squares along the edge xy lie in T(p1) ∪ T(p2).
[cert] `pairs.py 300` (pieces of depth <= 2 around T0; log `pairs_300.log`) and `pairs.py 200 3` (depth <= 3; log
`pairs_d3_200.log`: 240,528 covered edges, 460,672 neighbours): no failure. For left-lattice pairs F is [proved] (D ≡ 0, Lemma 0).

**(J) [cert].** For every generic C0, every junction x (k = 3) and, if c4 = 0, the centre: there is an L/R/S pair
(p1, p2) of pieces of depth <= 3 with x ∈ T(p1) ∩ T(p2), x ∈ ∂T(p1), N̄(x) ⊂ T(p1) ∪ T(p2), and at most one y ∈ N(x) \ T(p1) whose edge
xy has a square outside T(p1) ∪ T(p2). `k3pair.py 600 k2 3` (log `k3pair_600.log`). To c = 600: all 3,360 junctions and
all 108 centres (c = 150: 352 and 24); depth 2 suffices at the junctions, the centres need depth 3.

**Warning: this route is circular at U [L26 F0; checked here].** Lemma 1 for p1 at x is L26's flux identity F0:
Σ_{y ∈ N(x) \ T(p1)} u_{p1}(y) = 1 - Lap g(x), with u_{p1} = G_{p1} - g = -D. Every F instance this corollary uses
sits at the junction point x itself, so x ∈ U. At each junction and centre (c <= 300: 1,152 junctions, 52 centres,
`k3pair_circ.py 300 k3 3`, log `k3pair_circ_300.log`) it uses exactly one uncovered-edge bound D01 at the single
uncovered exit y*. In 740 of the junctions it also uses one covered-edge equality GA. Given GA, D01 at y* says
u_{p1}(y*) <= 1, i.e. Lap g(x) >= 0: it IS (LB) at x. So F at U is not a weaker input; this corollary only
restates (LB). The same holds for SE-i at the junction (L26). The open input is (LB) at U itself.

**Corollary ((LB) at junctions and centres) [proved from F and (J)].** At such x, Lemma 1 for p1 gives Lap g(x) = 1 + Σ_{y ∈ N(x) \ T(p1)} D(y)
(the y lie in T(p2), so g(y) = G_{p2}(y)), with Lap G_{p1}(x) = 1 by W (x ∈ ∂T(p1)). By F the covered-edge terms
vanish and the one remaining term is >= -1. So Lap g(x) >= 0 = P(x). ∎

**Theorem (Lap g_C = P_C for every circle) [proved, from: F; W, i.e. (M) in chain form; the FD base (Lemmas 4.1,
4.2, 4.5, 4.6) with FD-ID (R12 F4); K2-existence; (J) at the k = 3 points and the c4 = 0 centre; "no generic k >= 4
point", proved by L21 Lemma 4T (lines/L21/K3.md sec. 1.1); and L21's Mass Lemma].** We use the form "(J) at k = 3 +
no k >= 4" (R12's addendum also allows (J) on all of U). W holds by sec. 2, K2 by Lemma 2, (LB) at k = 3 points and
centres by the corollary, (LB) at k >= 4 points vacuously by Lemma 4T, and sec. 6.1 gives the result. Consequently Lap g_C <= 1 everywhere (R2) and
Lap g_C >= 3 - k - 1[cent] at k >= 2 (R3). ∎

The same pairs also give an upper bound Lap g(x) <= 1 + (number of uncovered-edge terms), which is not sharp enough
for R2 by itself. R2 comes from the counting argument.

At k = 2 points, pairs alone give Lap = 1 at most points but not all (depth 3, c <= 150: 728 of 816 k = 2 points; the
other 88 get only Lap >= 0). The chains of K2 cover all of them.

## 8. Toward a proof of F: where the Annals induction stalls

The natural proof of F copies the proof of Lemma 10.2: decompose the larger tile and use Lemma 9.6, which says the
subodometers meeting the other tile are again L- or S-adjacent to it. Take an R- or S-pair (h, h0), x ∈ T(h) ∩ T(h0),
and an edge xy whose two squares q1, q2 lie in T(h). We want G_{h0}(y) = g(y).
- If q1, q2 lie in one subtile h' of h: x ∈ T(h') ∩ T(h0), the pair (h', h0) is L- or S-adjacent (Lemma 9.6), both
  squares of xy are covered by it, and induction gives G_{h0}(y) = G_{h'}(y) = g(y). Fine.
- If q1 ∈ h', q2 ∈ h'' with h' ≠ h'' (xy is a seam of h's decomposition ending at x ∈ ∂T(h)): for the sub-pair
  (h', h0) the edge xy is uncovered, so induction gives only |G_{h0}(y) - g(y)| <= 1. Nothing in Lemmas 9.6-9.10
  decides the value. This "boundary junction" (a seam of one tile ending where an adjacent tile sits) is the only
  configuration where the induction stalls. Data: F holds there (pairs.py), so an extra statement about boundary
  junctions is needed, e.g. that h0's global extension agrees with a chain through h' or h'' near x.
**A partial repair: ghost inheritance (SG) [cert].** For a generic tile T (canonical, global G_T = g_T), x ∈ ∂T,
y ∈ N(x) \ T, and a subtile S of T containing x and owning at least one of T's squares at x: G_S(y) = G_T(y).
`sginherit.py 300` (log `sginherit_300.log`): all 15,072 checks (one subtile owns T's squares at x: 13,920; a seam of
T's decomposition ends at x: 1,152) give deviation 0. (At FD tiles the split case has deviation -1 for one of the
two subtiles.) SG is a statement about ONE tile, not about pairs. It closes the induction for F on one side:
- edge xy with both squares in T(h), y ∉ T(h0): decompose h0 instead of h. Let k0 be a subtile of h0 owning h0's
  squares at x (one of them, if a seam of h0 ends at x). Then (h, k0) is again L- or S-adjacent (Lemma 9.6; for an
  R-pair, R-adjacency is symmetric), the edge xy is covered by (h, k0), and induction gives G_{k0}(y) = g(y). SG
  for the tile h0 gives G_{h0}(y) = G_{k0}(y). So G_{h0}(y) = g(y).
- The other side stays open: an S-pair (h subtile-lattice adjacent to h0) with xy a seam of h0's decomposition ending
  at x ∈ ∂T(h0), y ∈ T(h0) \ T(h). Lemma 9.6 lets us decompose only h0, so the sub-pairs (h, k0), (h, k0') leave xy
  uncovered. SG for h would replace G_h by the ghost of a subtile k of h, but Lemma 9.6 says nothing about the pair
  (k, k0).
So a proof of F needs SG (a single-tile statement, [cert]) plus one more statement for this configuration.

The same configuration blocks a proof of K2-existence by strings: along an S-adjacent seam S|S', the boundary-string
chain of S' covers the whole seam in only 288 of 912 cases (`tsseam.py 200`); elsewhere chains of other circles take
over at the sub-seams of S. So all the open inputs live at one kind of point: where the decomposition of one tile
meets the boundary of an adjacent tile.

### 8.1 The seam-end lemma (SE): the common core

Setting (generic C0; pieces = T0, its six left-lattice neighbours and their hierarchies, each with its global
extension G; g = g_{C0}). A **seam end** is a tuple (P, B, C, x, y, A) where:
- P is a piece and B ≠ C are non-degenerate subtiles of P;
- x ∈ T(B) ∩ T(C), y ∈ N(x), and the edge xy has one square in B \ C and the other in C \ B (so xy is a seam of
  P's decomposition, and y ∈ T(B) ∩ T(C)). (`seamend.py` always used this; when B, C are an overlapping T_1^± pair and
  an edge square lies in both, SE-i still holds but the exact rule fails: L21's check);
- A is a piece with x ∈ T(A) and y ∉ T(A), which owns every square at x that lies in neither B nor C (at least one),
  and owns none of the squares at x that lie in B or C.

**SE.** At every seam end, G_A(y) - g(y) ∈ {0, 1}. It equals 1 exactly when (a) A is a subtile of P, or (b) A and P
share a square (the overlapping pair T_1^± of some piece), or (c) x is the centre of a piece containing x in its
interior. Otherwise it equals 0.

[cert, two independent implementations] L21 `lines/L21/se_check.py` (e2d6f66; no L23/L24 code; log
`se_check_300_d3.log`): SE-i at every seam end, and SE-ii at all 102,272 seam ends where it applies, with c <= 300.
`seamend.py 1500 3` (log `seamend_1500.log`): SE-i at all 2,087,064 seam ends, and the exact rule at all
1,931,552 where A is not strictly inside P. No failure.
`seamend.py 300 3` (pieces to depth 3, log `seamend_300.log`): 115,008 seam ends, every deviation in {0, 1};
104,696 of them have A not strictly inside P, and the exact rule holds at all of these. The naive rule ("1 iff A is
a subtile of P") fails only in cases (b) and (c): 7,112 + 2,232 overlaps, 632 + 144 centres.

What SE gives, and what it does not:
- K3 (L21's face): A = the subtile owning two squares at a junction, B, C the two one-square subtiles, P = T0. SE (a)
  gives G_A(y*) - g(y*) = 1, so Lap g(x) = 1 - 1 = 0 by Lemma 1. Only the upper bound "<= 1" is needed for (LB).
  The c4 = 0 centre is case (c). **Follows.**
- F's stalled half (sec. 8, the S-pair (h, h0) with a seam of h0's decomposition ending at x ∈ ∂T(h0)): P = h0,
  B, C = the two subtiles of h0, A = h. h is outside h0 and does not overlap it, so SE gives G_h(y) = g(y), as F
  needs, unless x is a piece centre (case (c)). **Follows, except at piece centres**, where F was never observed to
  fail either. With SG (the other half, [cert]) the induction for F closes.
- W and K2 (the (S2) face): at x on ∂T0 or on an interior k = 2 seam, write Lap g(x) by Lemma 1 for a subtile S
  owning squares at x. A neighbour y outside S is either at a seam end of a piece across the seam (then SE gives 0,
  case "otherwise") or across a covered edge of a pair (S, B') that is in general not L/R/S. That case would need F
  for all touching pairs, which is FALSE (below). **Does not follow from SE.** W and K2 rest on chain existence.
So SE is the single seam-end input. Its exact form, with the three cases where the ghost exceeds g by one, is the
statement to prove.

**Scope of the exact rule (correction).** The exact characterisation (a)-(c) is certified only at seam ends where A
is NOT strictly inside P (104,696 of 115,008). At the 10,312 with A strictly inside P (an iterated subtile of P
that is not a subtile), only dev ∈ {0, 1} is certified (896 zeros, 9,416 ones), so (a) is read as "A is a
(first-level) subtile of P". The minimal version used below is:
- (SE-i) G_A(y) - g(y) ∈ {0, 1} at every seam end;
- (SE-ii) G_A(y) - g(y) = 0 when A is not inside P, shares no square with P, and x is not the centre of a piece
  containing x in its interior.
K3 uses only the upper half of SE-i (dev <= 1). The value 1 is never needed.

**F does NOT extend to all touching pairs [cert counterexample].** `pairsall.py 200 2` (log `pairsall_200.log`)
tests F on every pair of touching pieces (depth <= 2, T0 and its neighbours, neither an ancestor of the other).
Covered-edge agreement fails:
- across the web, at points of no special type: smallest C0 = (28, 49+20i), x = (-3, 1) ∈ ∂T0, y = (-2, 1),
  p1 = T_1^+ of T0, p2 = a depth-2 C=4 piece of a neighbouring tile, D = -1;
- inside one tile: 288 covered edges at ordinary points (not centres, not junctions), and more at centres, junctions
  and overlapping pairs.
For L/R/S pairs F has no failure (`pairs.py`, depth 3, c <= 200). So F must stay restricted to L/R/S pairs, and the
W/K2 argument sketched above through cousin pairs does not work. W and K2 rest on chain existence ((M) and K2 [cert])
instead.

### 8.2 The joint hypothesis H(c)

For c >= 1, H(c) is the conjunction, over all pieces (hierarchies of any tile and its six neighbours) of circles with
curvature < c, and over generic circles, of:
- (F) the pair lemma for left-, right- and subtile-lattice adjacent pairs (|D| <= 1 at neighbours of a common vertex,
  D = 0 across covered edges);
- (SE-i), (SE-ii) at every seam end;
- (SG) ghost inheritance (sec. 8): a subtile owning a tile's squares at a boundary point has the tile's ghost at the
  outside neighbours.

Steps of H(c) → H(c'), c' the next curvature, and their status:
- F for L pairs: [proved] (Lemma 0, D ≡ 0).
- F for R/S pairs, covered edge inside h (the side away from h0's decomposition): [proved] from F on the smaller
  pair (h, k0) (Lemma 9.6) and SG for h0.
- F for R/S pairs, covered edge on a seam of h0's decomposition ending at x: [proved] from SE-ii at that seam end
  (h is outside h0, shares no square with it), except when x is a piece centre. That exception is open; no failure
  is observed there.
- F's bound |D| <= 1 at uncovered edges: open (no inductive argument yet; [cert]).
- SE-i, SE-ii for circle c': OPEN. This is the core. Both routes attack it: L24 by boundary strings / the diagonal
  lemma, L21 by descent.
- SG for circle c': OPEN ([cert], c <= 300; generic tiles to c <= 1500: `sginherit_1500.log`, 350,248 one-owner
  and 12,304 split configurations, all deviation 0). It is not a consequence of chain existence or of F on smaller pairs:
  at about half of the SG configurations neither S's own chain nor any L/R/S pair (S, B') across a covered edge reaches
  the outside neighbour (`sgchain.py 150`, log `sgchain_150.log`).
Uses: H(all c) gives (LB) at junctions and at c4 = 0 centres (SE-i, case (a)/(c)), hence L21's K3 face. (LB) at
k >= 4 points is vacuous: generic circles have no k >= 4 point (L21 Lemma 4T, K3.md sec. 1.1, proved). Together
with W (needs (M), i.e. (S2)) and K2 (chain existence), it gives R3 and, through sec. 6, Lemma 10.3. W and K2 are not
consequences of H(c) as stated.

### 8.3 Finite-type exploration for SE (time-boxed, orchestrator's request)

**Why L22 failed, and whether SE escapes it.** L22's types were whole chain clusters. Their reach and square
multiplicity grow linearly along parabolic runs (Ford staircases), so no normalisation keeping the labels is
finite. A seam end is local: one point x, the pieces of one tile and its six neighbours through x. Single tiles were
finite type in L22 (14 types). So SE avoids L22's multiplicity growth. It meets a different unbounded quantity, the
tower of nested pieces through x, whose depth grows with c (`towerdepth.py`, below).

**(a) Is dev a function of the type? Yes, trivially, at the coarse level.** For A not strictly inside P, the
exact rule (sec. 8.1) says dev is determined by (relation class, overlap flag, centre flag): a finite type with 3
bits. With fine types (label paths from lca(A, P) to A, P, B, C, Q's quadruple flags, and the square-ownership
pattern at x two levels below Q, modulo the central symmetry), dev is again a function of the type: 0 conflicts in
9,845 types to c = 150 (`setype.py 150 3 2`, log `setype_150.log`).
**(b) Does the type count stabilise? Not for fine types**: 669, 5,672 and 3,504 new types in the bands of 50 to
c = 150. That count measures the label paths, which are bounded only because the depth is truncated at 3, so it is
not informative. The coarse 3-bit type is trivially finite, but it is not a recursion state.

**(c) Does the recursion map types to types? Partly, and this is the useful finding.**
- One-level descent (`sestep.py 150 3`, log `sestep_150.log`). Let A' be the subtile of A that owns all of A's
  squares at x. Then dev(A) = dev(A') exactly: 10,984 times (0, 0) and 4,424 times (1, 1), never a change. This is
  ghost inheritance at seam ends ([cert], c <= 150), the seam-end analogue of SG.
- So the deviation is carried unchanged down A's tower until the first level where A's squares at x are split, i.e.
  x lies on a seam of A's own decomposition. Call this a **cross**: a seam of A (A1 | A2) and the seam B | C of P
  meet at x. At a cross, dev(A) = dev(A_j) + (0 or 1), with dev(A_j) ∈ {-1, 0}. Here A_j does not own all the
  remaining squares, so it is not itself an SE configuration.
- Descending all the way to unit squares does NOT work: dev ≠ dev(unit piece of A) at 3,400 of 11,912 seam ends
  (`seunit.py 100 3`, log `seunit_100.log`). The +1 is created at a cross, not at the bottom.
- Hence the natural recursion state is the cross: four pieces with one square each at x (A1, A2 on one side, B, C
  on the other), with their relation labels and the ghost matrix M[p][y] = G_p(y) - g(y), p among them, y ∈ N(x).
  If every entry of M is in {-1, 0, 1} (the pair-lemma bound F-01 says so for L/R/S pairs), the state space is
  finite: at most 3^16 matrices times a finite label set.
- **Not tested, and the decisive question:** whether M one level down (each piece replaced by its subtile at x) is
  determined by M and the labels. If it is, SE is an automaton check. Two obstacles are already visible:
  * the transition at a non-cross step is the exact inheritance above, [cert] only;
  * the cross itself needs the ghosts of B, C at A's neighbours, which are cousin-pair quantities, where F fails
    (sec. 8.1).

**The table test, done (`setrans.py 150`, log `setrans_150.log`).** The state at level l is: for each square at x,
the labels of its depth-l owners, which squares share an owner or a parent, and the ghost matrix M_l (each owner's
G_p - g at the four neighbours). Transition key: (L_l, M_l, L_{l+1}) → M_{l+1}. Result to c = 150:
- 6,423 keys, of which **97 have two different outcomes**;
- the conflicts shown are all at the level where a square enters the T_1^± overlap of a subtile's decomposition:
  the next ghosts (values 0, 1, 2) depend on where x sits along that overlap, which the local labels do not record;
- matrix entries reach 2 (12,080 times), so the state is not confined to {-1, 0, 1};
- new keys keep appearing: 3,014 in c <= 100 and 3,409 in 101-150.

**Verdict.** SE avoids L22's failure mode (it is local, so square multiplicity does not grow), and one-level
inheritance collapses the tower to its cross levels. But the natural finite state (local labels plus ghost matrix)
does NOT determine the next level. There are conflicts at overlap entries, and the key count is still growing at
c = 150. So the finite-automaton route fails in this form. A state that records the position of x along the
T_1^± overlap might repair the conflicts, but that position is a distance, i.e. unbounded data. This looks like the
same structural obstruction as L22: the depth and position data along parabolic runs are unbounded. I stopped here
(time box).

### 8.4 SE = SE-inh + SE-cross, and what is left

Fix a seam end (P, B, C, x, y, A) and follow A's tower at x: A = A^0 ⊃ A^1 ⊃ ..., where A^{m+1} is a subtile of A^m
owning at least one of A^m's squares at x. All the A^m contain x, and none contains y (y ∉ T(A)). Write
dev(A^m) := G_{A^m}(y) - g(y).

- **SE-inh.** If A' is a subtile of A owning ALL of A's squares at x, then dev(A) = dev(A').
- **SE-cross.** If A's squares at x lie in two subtiles A1, A2 of A (a "cross": a seam of A's decomposition ends at x,
  meeting the seam B | C), then dev(A) = dev(A_j) + ε for j = 1, 2, with ε ∈ {0, 1}, and ε is given by a table
  (below).

**SE-inh is a special case of SG [proved].** (SG's one-owner clause itself is proved by L26 from W whenever x has a
single outside neighbour: lines/L26/COMPARE.md sec. 3.5, 933677f.) SG (sec. 8) is a statement about one tile T, a point x ∈ ∂T, y ∈ N(x)
\ T, and a subtile S of T owning T's squares at x: G_S(y) = G_T(y). Take T = A and S = A'. Then x ∈ ∂T(A), because
B's and C's squares at x are not in A, and y ∉ T(A). Both G_A and G_{A'} are images, under the same affine transport,
of g_{C_A} and of the global extension of the corresponding subtile of the canonical tile T_{C_A}. So SG for the
circle C_A at the transported (x, y) is literally G_{A'}(y) = G_A(y), i.e. dev(A') = dev(A). Hence SE-inh is not a
separate input. Conversely, SE-inh is the one-owner clause of SG restricted to points with a seam end next door. ∎

**SE-cross at generic A is also a special case of SG [proved, same transport].** SG's second clause (a seam of T's
decomposition ends at x ∈ ∂T; each of the two subtiles has T's ghost outside) gives ε = 0. [cert] `sestep.py`:
every cross with A generic has ε = 0 (c <= 150: 616; c <= 300: 2,440). SG's split clause fails at FD tiles
(`sginherit_300.log`: deviation -1 for one subtile), and that is exactly where ε = 1 occurs.

**So SE reduces to SG on generic tiles plus SE-cross at FD pieces** (and SG's one-owner clause at FD tiles; R13-5:
one exit [proved, SG1], Ford corners [proved, R13 sec. 2.2], Diamond corners [proved given FD-ID; key-list
completeness machine-proved], sec. 8.5). Along A's tower, the deviation is carried
unchanged through every generic piece (by SG), and changes only at crosses of Ford/Diamond pieces, whose odometers are
explicit (Annals sec. 4, Lemmas 4.1/4.5, with FD-ID).

**SE-cross at FD pieces is a function of local data [cert].** `sestep.py K 3 --extra` keys each FD cross by:
- Ford or Diamond;
- the label of A_j in A, the ownership pattern of the four squares (A_j, the other subtile of A, B, C), the edge
  direction;
- whether A_j overlaps its sibling at x (it never does);
- dev(A_j);
- whether A_j and the sibling are unit pieces, the centre flag;
- the relation of A to P (subtile of P, or outside), whether A and P share a square, whether P is a unit.
Results:

| range | crosses | keys | keys with two values of ε |
|---|---|---|---|
| c <= 150 | 7,936 | 160 | 0 |
| c <= 300 | 30,752 | 192 | 0 |

Logs `sestep_150_extra.log`, `sestep_300_extra.log`. Without the A-P relation flags there are 4 conflicting keys
(Ford, A_j's sibling a unit piece), so those flags are needed. The T_1^± overlap entries that broke `setrans` never
occur at crosses (0 cases).

**Status.** The analytic core shrinks to:
- SG on generic tiles (both clauses);
- the FD cross table (an explicit-formula statement: Ford and Diamond odometers);
- the bound |D| <= 1 at uncovered edges for L/R/S pairs.
Not proved: SG, and the closure of the FD cross table (the key count rose 160 → 192 from c = 150 to 300, so it is not
yet shown stable).

**Tower depth (`towerdepth.py 1500`, log `towerdepth_1500.log`).** The maximal depth of the piece tower at a vertex
of a generic tile grows: 8, 11, 14, 16, 18, 19 in the bands of 250 to c = 1500 (mean 3.95 → 6.42). This is the
unbounded quantity behind setrans's growing keys. The reduction above sidesteps it: SG carries the deviation through
any number of generic levels, so only the FD crosses need a table.

### 8.5 SG's split clause at Ford/Diamond tiles: the FD cross table, proved for all q and k

**Intrinsic form.** At a cross, ε = dev(A) - dev(A_j) = G_A(y) - G_{A_j}(y); the g terms cancel. So ε depends only on
A's tile, its subtile A_j, x and y, and it is the split-clause quantity of SG for the tile of A:

**Theorem FD-SG [proved, in the sec. 4 normalisation; transferred to g_C by FD-ID plus the sec. 5 symmetry reduction
(rotation, shift, equivariance [cited]) and the invariance of ε under those maps (R13-1); [cert] `fdtable.py 400` covers
all orientations].** Let T be the tile of a Ford or
Diamond circle, x ∈ ∂T a point where T's squares at x lie in exactly two subtiles S1, S2, and y the neighbour of x
outside T. Then G_T(y) - G_{S1}(y) = G_T(y) - G_{S2}(y) = ε, with
- Ford circle C_pq, T = [0,q]^2, subtiles E1..E4 of Lemma 4.1: the seam ends are (q1, 0) [E1|E3], (0, q1) [E1|E4],
  (q2, q) [E4|E2] and (q, q2) [E3|E2]; ε = 1 at E1|E3 and E4|E2, and ε = 0 at E1|E4 and E3|E2;
- Diamond circle C_k, k >= 2 (k = 1 is Ford q = 2; R13-2), T = T_k: the only two-subtile seam ends **with an outside
  neighbour** are the tips (±k, k), each between the two unit pieces there; ε = 0. (The four inner corners where the
  diamonds D_{k-1} meet the unit pieces are two-subtile splits with no exit; R13-3.)
In the sec. 9 labels this reads: ε = 1 exactly at Ford seam ends between two subtiles of the same sign, and ε = 0 at
opposite-sign Ford seam ends and at Diamond tips (`fdtable.py 400`, log `fdtable_400.log`, on the sec. 9-10
construction: 40 keys, no conflict, every key present by c = 12).

*Proof, Ford.* Write p1 q - q1 p = 1, p2 q - q2 p = -1, q = q1 + q2, p = p1 + p2, q >= 2 (so q1, q2 >= 1). From
Lemma 4.1 (outer layers g = ⌈p x1 x2 / q⌉ and the three translation rules), for 0 <= t <= q:
- B(t) := g(t, -1) = -⌊pt/q⌋ (rule (0, -q) from (t, q-1));
- L(t) := g(-1, t) = -⌊(pt - 1)/q⌋ (rule (q, q1) from (q-1, t+q1) for t <= q2, and rule (-q, q2) from (q-1, t-q2) for
  t >= q2; both give the same expression after p q1 = p1 q - 1, p q2 = p2 q + 1);
- U(t) := g(t, q+1) = pt + ⌈pt/q⌉;
- R(t) := g(q+1, t) = pt + ⌈(pt + 1)/q⌉ (rule (q, q1) for t >= q1, rule (-q, q2) for t <= q1).
The four formulas also hold for q = 1 and 0 <= t <= 1 (g_{p,1} = x1(x1-1)/2 + p x1 x2). The global extensions of the E_i are
the Lemma 4.1 placements of the parents' odometers. So:
- (q1, 0), y = (q1, -1): g(y) = B(q1) = -⌊p1 - 1/q⌋ = 1 - p1. G_{E1}(y) = B_{p1q1}(q1) = -p1. G_{E3}(y) =
  B_{p2q2}(0) - p1 = -p1. So ε = 1 for both.
- (0, q1), y = (-1, q1): g(y) = L(q1) = -⌊p1 - 2/q⌋ = 1 - p1. G_{E1}(y) = L_{p1q1}(q1) = 1 - p1. G_{E4}(y) =
  L_{p2q2}(0) - p1 = 1 - p1. So ε = 0.
- (q2, q), y = (q2, q+1): g(y) = U(q2) = p q2 + ⌈p2 + 1/q⌉ = p2 q + p2 + 2. G_{E4}(y) = U_{p2q2}(q2) + p1 q2 =
  p q2 + p2 = p2 q + p2 + 1. G_{E2}(y) = U_{p1q1}(0) + p2(q + 1) + 1 = p2 q + p2 + 1. So ε = 1 for both.
- (q, q2), y = (q+1, q2): g(y) = R(q2) = p q2 + ⌈p2 + 2/q⌉ = p2 q + p2 + 2. G_{E3}(y) = R_{p2q2}(q2) + p1 q2 =
  p q2 + p2 + 1 = p2 q + p2 + 2. G_{E2}(y) = R_{p1q1}(0) + p2 q + p2 + 1 = p2 q + p2 + 2. So ε = 0.
Here ⌊p1 - 2/q⌋ = p1 - 1 and ⌈p2 + 2/q⌉ = p2 + 1 use q >= 2. These are all the seam ends: on each side of [0,q]^2
exactly two of the E_i own squares, meeting at one point, and E_i ∩ E_j has no squares except E1 ∩ E2 and E3 ∩ E4,
which lie inside (Lemma 4.1's layout). [cert, independent of the algebra] `fordse.py 300` (log `fordse_300.log`):
all 27,397 reduced p/q with 2 <= q <= 300, both subtiles at all four ends, exactly as stated. ∎

*Proof, Diamond.* By Lemma 4.5, the six pieces of T_k are two diamonds D_{k-1} (centres (0, k ∓ 1)) and four unit
squares with lower-left corners (k-1, k), (k-1, k-1), (-k, k), (-k, k-1) (as in L23's annals_diamond_krule2). The
two-subtile seam ends on ∂T_k are the tips x = (k, k) and (-k, k), each between two unit pieces. Take x = (k, k),
y = (k+1, k). The unit pieces' global extensions are integer quadratics with Hessian A_U, where A_U = [[1, b], [b, 0]]
for both unit parents (1, 1, 0) and (1, 1, 2), so (A_U)_11 = 1. **This orientation of the unit parents is a
load-bearing input** (R13-4; now proved, see the unit-parent lemma below): with (A_U)_11 ≠ 1 the computation gives ε = 1 - (A_U)_11 ≠ 0. Both pieces contain (k-1, k) and (k, k). So for each,
G_U(y) = 2 g(k, k) - g(k-1, k) + 1 = k(k-1) - (k-1)(k-2)/2 + 1, using g = |x1|(|x1|-1)/2 - ⌊(x1 - x2)^2/4⌋ on T_k.
And g(y) = g(0) + k(k+1)/2 = k(k+1)/2 (rule (k+1, k) from 0 ∈ T_k). So ε = k(k+1)/2 - (k-1)(k+2)/2 - 1 = 0. The tip
(-k, k) is the same computation with the rule (-k-1, k): g(-k-1, k) = -k(k+1)/2 and G_U(y) = 2g(-k, k) - g(-k+1, k) + 1
= -k(k+1)/2. So ε = 0. That the tips are the only two-subtile seam ends on ∂T_k for every k is read off the piece
list above. [cert] `fdtable.py 400`. ∎

**Transfer to the sec. 9-10 construction (R13-1).** Theorem FD-SG and the Diamond-corner statement below are computed
in the sec. 4 normalisation. They are statements about the sec. 9-10 objects (g_C, T_0, the Def. 9.3 subtiles and their
global extensions G_S). The transfer has three steps.

1. *Orbit [cited].* Every Ford or Diamond circle C of the sec. 9-10 construction is σ(C°), where C° is a base
   circle (the Ford circle C_pq of Lemma 4.1, or the Diamond circle C_k of Lemma 4.5) and σ is a word in sec. 5.3
   symmetries. **Which symmetries are used (R14 sec. 11 (b)):**
   - *Diamond: only ρ: z ↦ -z and the shifts z ↦ z + 2c, z ↦ z + 2ci.* Conjugation is not needed. The two Diamond
     chains are related by ρ plus a shift. Example, c = 12: -(17 + 12i) + 24 + 24i = 7 + 12i, i.e. ρ then the shift
     by 2c(1 + i). The equivariance of Def. 9.3 under ρ is L23 REPORT 10.4: T_{ρC} = i T_C, and h_{ρC} = h_C ∘ R^{-1}
     with R the 90-degree rotation. Its sketch is [proved], with one item listed there as not written: the forest of
     B_{-1} is the image of B_0's with the same base data up to sign. The shifts add the harmonic h_w.
   - *Ford: also only ρ and the shifts.*
     - Annals sec. 4.1 parametrises the Ford circles tangent to the line Re z = 0 as C_pq = (q^2, 1 + 2pqi) (curvature
       coordinates (q^2, 1, 2pq)), for EVERY reduced fraction p/q.
     - C_{p+q, q} = C_pq + 2c i (c = q^2), so the vertical shift reduces these to 0 <= p < q. That range is p = 0,
       q = 1, or 0 < p < q with q >= 2, which is the range of FD-SG's Ford proof and `fordse.py`.
     - Ford circles tangent to the other line Re z = 2 are ρ followed by the shift z ↦ z + 2c of a circle tangent to
       Re z = 0. This is the point reflection about 1, which maps one line to the other.
     - So conjugation is not used anywhere in the transfer; for Ford the vertical shift is the case Annals writes out
       (sec. 5.3, h_w).
     - The Ford shape lemma is in any case orientation-free (L21 P1, F1/F2).

   Annals uses this reduction when it "extends the results of sec. 4 to the orbit" (sec. 5.3) and again when it
   "rotates the parents and possibly conjugates" at the start of the sec. 9 induction. It is asserted there, not
   proved. [cert] L23 (every Ford/Diamond patch matches Lemma 4.1/4.6 up to symmetry, 725/725) and L21 P1 (Diamond
   circles in non-Annals orientations: [cited] + [cert] to 1500).
2. *Equivariance [cited] and FD-ID [proved, L23 11.26; R27 PASS WITH FIX, fixes applied].*
   - Each generator σ comes with a symmetry R_σ of the square grid. R_σ is linear, maps Z^2 to Z^2 and unit squares
     to unit squares.
   - It also comes with one integer quadratic h_σ, the same for every circle:
     - shifts: h_σ = h_w of sec. 5.3, since A_{σC} - A_C = [[a, b], [b, -a]] does not depend on c;
     - ρ: h_σ = 0, with R_σ the 90-degree rotation (L23 10.4).
   - With these, σ carries the construction of C onto that of σC:
     - T(σC) = R_σ T(C) + s;
     - the subtiles of σC are the images of the subtiles of C, with parents σ(C_i);
     - g_{σC}(R_σ x + s) = g_C(x) + h_σ(R_σ x + s) + (affine).

   FD-ID is the case σ = id: the sec. 9-10 tile odometer of a base circle, with its Def. 9.3 subtiles, is the sec. 4
   function on [0,q]^2 or T_k with the pieces E_i or D_lo, D_hi, U, up to a grid rotation, a harmonic quadratic and
   affine terms (R27 FIX 3).
   - Status: **[proved, L23 11.26; R27 PASS WITH FIX, fixes applied]**. Previously [cited, implicit] (Props. 5.4/5.5, Lemma
     9.2, the uniqueness sentence after Lemma 9.5).
   - [cert] L23 annals_odo WEB to c <= 1500, and `fdtable.py 400` run on the sec. 9-10 construction itself, all
     orientations.
3. *ε and dev are invariant [proved].* Let Φ be one of the maps in step 2, with grid symmetry R, quadratic h and
   affine terms. Take a piece S of the tile T, and write S' = R S + s for its image.
   - G_S is a transport of g_{C_S} that agrees with g on S. Applying Φ, Φ(G_S) is a transport of g_{σC_S}: a
     translate of a quadratic differs from it by an affine function, so h(· - t) - h = (affine).
   - Φ(G_S) agrees with g_{σC} on S', up to the one affine function ℓ that Φ adds to g_C.
   - The global extension G_{S'} is the unique transport of g_{σC_S} that agrees with g_{σC} on S'. Two transports
     of the same function differ by an affine function. That function vanishes on S', which contains a unit square
     (three non-collinear points), so it is 0. Hence G_{S'} = Φ(G_S) - ℓ, and in particular G_{T'} = Φ(G_T) - ℓ.
   - So G_{S'}(R y + s) - g_{σC}(R y + s) = G_S(y) - g_C(y), and the same holds for G_{T'} - G_{S'}. The quadratic h and
     the affine ℓ cancel in each difference.
   - R maps squares to squares and preserves adjacency and incidence. So it maps boundary points to boundary points,
     corners to corners, one-owner points to one-owner points, two-subtile seam ends to two-subtile seam ends, and
     exits to exits.
   - The sec. 9 labels transfer too. T_i^- is the 180-degree rotation of T_i^+ about the tile centre (Def. 9.3
     places them at cent ± (v - iv)/2 with slopes σ ± (a + ia)/2). That rotation commutes with R up to the centre,
     so "same-sign" and "opposite-sign" seam ends are preserved. A cyclic relabelling of the parents only renames
     the E_i.

Therefore every ε and dev value computed in the sec. 4 normalisation holds at the corresponding point of every circle
in the orbit. FD-SG and the Diamond-corner statement are [proved] given steps 1-2 ([cited] + [cert]).

**Unit-parent lemma (used by FD-SG at the tips, R13-4, and by the corners below) [proved].**
In the sec. 4 normalisation the four unit pieces of T_k are the squares with lower-left corners (k-1, k), (k-1, k-1),
(-k, k) and (-k, k-1).
- The mixed second difference of g_k on these squares is 1, 0, 0, 1, for every k >= 2. On each square the four
  vertices have fixed signs of x1 and fixed values of x1 - x2, so the closed form is a polynomial in k there.
  [machine-proved: `diamondz3.py`, P7, z3 over the integers, all k >= 2].
- A unit piece's global extension is a transport of its parent's odometer: (1 + zr)(x1^2 - x1)/2 - zr(x2^2 - x2)/2
  + zi x1 x2, with z = 0 for (1, 1) and z = i for (1, 1 + 2i). Its mixed second difference is β = zi, and it agrees
  with g_k on the square.
- So the parent is forced: (1, 1 + 2i) (β = 1) owns (k-1, k) and (-k, k-1), and (1, 1) (β = 0) owns the other two.
- Both parents have (A_U)_11 = 1 + zr = 1. This is the input FD-SG's tip computation uses, so it is no longer a
  separate assumption, given the orientation of the parent pair (1, 1), (1, 1 + 2i) in Lemma 4.5 (the sec. 4
  definition of the Diamond family).

**SG's one-owner clause at Diamond corners [proved for all k >= 2, given steps 1-2; machine-checked, no range
check].**
*Provenance and referee status (reconciliation of L23 PROOFMAP open question 9 / node N17).*
- The proof is the per-key polynomial identity below (a228b86, 2026-12-13 18:53 UTC; log 9bdc8bf) plus z3
  completeness of the key list for all k (`diamondz3.py`, 15719bc, 19:12 UTC). R14's sec. 11 fixes are 06bda08 and
  c68f66e.
- R13 sec. 9.6's "[cert] k <= 150" was written before this proof existed. It refers to R13's own `r13_fdsg.py`
  table.
- **Refereed after R13 by R14** (docs/referee_14.md, on claude/line-P1-paper):
  - sec. 11 (24b8a41): PASS WITH FIXES;
  - sec. 11a (4d9d973): PASS, with R14's own z3 probes and an exact key-set match at k = 41..160;
  - sec. 11b (6d47d00): **final verdict PASS**, all fixes resolved.
- **Status: [proved for all k >= 2], conditional on the transfer.** That is FD-ID for the base circles (PROOFMAP N8;
  now [proved], L23 11.26; R27 PASS WITH FIX, fixes applied) plus equivariance under ρ and the shifts (L23 10.4 sketch; shifts
  proved in sec. 5.3). So N17's Diamond-corner entry is P given N8 and the equivariance.
Setting:
- C_k is a Diamond circle, k >= 2, with tile T_k.
- x is a corner of T_k: exactly one square of T_k at x, so two exits.
- S is the piece owning that square.

Claim: G_S(y) = g_k(y) at both exits y.

Proof. Work in the sec. 4 normalisation. The computations are in `diamondsg.py` (values) and `diamondz3.py`
(z3 proofs in linear integer arithmetic, for all k).
- *Pieces.* The pieces of T_k are D_lo = T_{k-1}, D_hi = T_{k-1} + (0, 2) and the four unit squares.
  - The pieces cover T_k exactly. D_lo ∩ D_hi = T_{k-2} + (0, 2), the twin tile (T_1^+ ∩ T_1^-), and there are no
    other overlaps [machine-proved for k >= 3: P1a-c].
  - Every corner square has exactly one owner [machine-proved for k >= 3: P3].
  - k = 2 is one finite computation, done exactly by `diamondsg.py`.
- *Global extensions.*
  - G_{D_lo} = g_{k-1}, because the closed form of Lemma 4.5 does not depend on k.
  - G_{D_hi}(x) = g_{k-1}(x - (0, 2)) + x1 - x2 + 1, because ⌊(d + 2)^2/4⌋ = ⌊d^2/4⌋ + d + 1 for d = x1 - x2.
  - The units are as in the unit-parent lemma, with affine part fitted on the square.
- *Evaluating g off the tile.* At points outside T_k, g_k is evaluated by ONE Lemma 4.5 translation rule from a point
  z of the tile, and likewise f_S off T_{k-1} + t_S [machine-proved: P2, P2'].
  The rule index is not canonical: for vertical exits two different rules can both land in T_k (R14 11a, E2; z3
  sat). This does not matter, because Lemma 4.5's rules are consistent, so every applicable rule gives the same
  value. The key records the FIRST applicable rule in the fixed order of `diamondsg.g`: (0,-2k), then its inverse,
  (k+1,k), its inverse, (-k-1,k), its inverse. `diamondz3.ruleinfo` encodes exactly this priority order, as a
  nested If built from the last candidate up. So the z3 key and the diamondsg key are the same function.
- *Keys.* Each check gets a key:
  - the owner;
  - the signs of x1 and x2 - k, and r = |x1| + |x2 - k| - k;
  - end flags: |x1| - k and |x2 - k| - k, recorded only when within 3 of k;
  - the exit direction;
  - x1 mod 2 and k mod 2;
  - for both evaluations: the rule index, the sign of z1, and the parity of z1 - z2.
- *Each key is a polynomial identity: degree bookkeeping (R14 sec. 11 (a)).* Write dev = G_S(y) - g_k(y), where
  G_S(y) = f_S(y - t_S) + al_S·y + b_S. Each term, as a function of (x1, k) on one key:
  1. *Positions.* x2 = k ± (r + k - |x1|) with the signs fixed, so x, y and every evaluation point z are affine in
     (x1, k): degree 1.
  2. *Closed form.* At z, |z1|(|z1|-1)/2 - ⌊(z1 - z2)^2/4⌋ has a fixed sign of z1 and a fixed parity of z1 - z2. It
     is therefore (|z1|^2 - |z1|)/2 - ((z1 - z2)^2 - par)/4: degree 2.
  3. *Rule term.* g(z + v) = g(z) + a(k)·z + b(k), with a(k) of degree 1 and b(k) of degree 2, so a(k)·z + b(k) has
     degree 2. This covers both g_k(y) and f_S(y - t_S) (rules of T_{k-1}).
  4. *Owner's fitted affine part (al_S, b_S).*
     - Diamond owners: al_S, b_S are the constants (0, 0, 0) for D_lo and (1, -1, 1) for D_hi (the identities
       above), so al_S·y + b_S has degree 1.
     - Unit owners: the fit points are the vertices of the unit square, affine in k (lower-left corners (k-1, k),
       (k-1, k-1), (-k, k), (-k, k-1)), with fixed sign of x1 and fixed x1 - x2. So al_S = differences of
       g_k - f_U at those points has degree 2 in k, and b_S = (value) - al_S·p0 has degree 3. Then al_S·y has degree 3.
  5. Total: dev has degree <= 2 on diamond-owned keys and <= 3 on unit-owned keys. A polynomial of degree d in
     (x1, k) is a polynomial of degree d in (m, n) on the parity sublattice x1 = 2m + e1, k = 2n + e2. On a 1-D key
     (x1 = αk + β) it is a polynomial of degree <= d in n alone.
  This bookkeeping is the one place the degree bounds are stated; the vanishing step uses exactly these.
- *Vanishing.*
  - 2-D keys: all 32 are diamond-owned, and dev = 0 on a 3x3 grid of (m, n) (`diamondsg.py`, exact). So dev ≡ 0.
  - 1-D keys: x1 = αk + β at every occurrence, for all k [machine-proved: P6], and dev = 0 at >= 4 values of n
    (degree <= 3 suffices for unit owners; diamond-owned 1-D keys need only 3). So dev ≡ 0.
  - Early keys (120, seen only at k <= 7): they occur at no k >= 8 [machine-proved: P5], and every occurrence was
    computed exactly.
- *Completeness of the key list [machine-proved: P4].* For every k >= 2, every (corner, exit) pair, and every owner,
  the key is one of the 280 keys found in the data to k = 40. z3 returns unsat for "some corner of some T_k has a key
  outside the list", 24 owner/exit queries (`diamondz3.py 40`, log `diamondz3_40.log`: 292 obligations, all unsat).
- *Non-vacuity* (`diamondz3_mut.py 40`, log `diamondz3_mut_40.log`):
  - z3 realises every non-early key at some k >= 41, beyond the data, so the encoding reproduces `diamondsg.py`'s
    keys;
  - it realises every early key at some k <= 7;
  - a wrong β (0 at (k-1, k)) is refuted.
- *Data* (`diamondsg.py 80` and `300`): 25,912 and 361,192 checks, all dev = 0. These are corroboration, not part of
  the proof.
∎

The Diamond unit corners (±k, k ± 1) are among these checks: they are 1-D keys owned by a unit piece.

R13's independent check (analysis/referee_13/r13_fdsg.py, item (d)) tabulates the same one-owner corners from the
same Lemma 4.5 inputs.

**Consequence for SE.** Along A's tower at x, the deviation dev changes only at Ford crosses of same-sign type: going
UP the tower (from A_j to A) it increases by 1 (Theorem FD-SG plus SG on generic tiles). The A-P flags that `sestep --extra` needed were proxies for which
seam end of A the point sits at, as the orchestrator suspected. The intrinsic key (seam-end type) has no
conflicts and closes at c = 12.
**What is left of SE (correction: SG alone is not enough).** Follow A's tower at x to its bottom, a unit piece U_A.
By SG on generic tiles and FD-SG, dev(A) = dev(U_A) + (number of same-sign Ford crosses in the tower). But the bottom
term is not 0: dev(U_A) ∈ {-1, 0, 1} (`seunit.py 150 3`, log `seunit_150.log`):
- dev(A) = 0: dev(U_A) = 0 in 12,640 cases, and -1 in 4,120;
- dev(A) = 1: dev(U_A) = 1 in 5,024 cases, and 0 in 2,408.
So SE-i needs, besides SG, a **unit-level base statement**: dev(U_A) + #(same-sign Ford crosses) ∈ {0, 1}. Here
dev(U_A) = G_{U_A}(y) - g(y) compares an explicit integer quadratic with g one step away. Descending B and C the same
way turns g(y) into another unit quadratic, so this is a statement about pairs of unit pieces at x and their affine
data. It is not proved; it is the next target.
FD-SG is proved for all q and k, given FD-ID and the sec. 5 symmetry reduction (R13-1).
**Hypotheses also needed (R13-5): SG's one-owner clause at FD tiles.** Its one-exit case is [proved] (L26 SG1, from
W); Ford corners (two exits) are [proved] (R13 sec. 2.2); Diamond corners are [proved] for all k >= 2 given FD-ID
and the transfer above, key-list completeness machine-proved (`diamondsg.py`, `diamondz3.py`, this section; also
`sginherit.py`, FD one-owner rows, deviation 0).

**|D| <= 1 at uncovered edges is no longer needed.** Its only use was the corollary of (J) in sec. 6.2, which gives (LB)
at junctions. SE-i gives (LB) there directly: at a k = 3 point, A = the two-square subtile and B, C the one-square
subtiles, so Lap g(x) = 1 - dev(A) >= 0 by Lemma 1 and W. Whether |D| <= 1 itself reduces to SG was not tested
further.

### 8.6 The Unit Lemma (UL)

Setting: generic C0; pieces are T0, its six left-lattice neighbours and their full hierarchies (down to unit pieces),
each with its global extension G (Def. 9.3 placement of the circle's Lemma 10.1 odometer). For a chain of pieces
T = T^0 ⊃ T^1 ⊃ ... ⊃ T^m = U through x (each a subtile of the previous, U a unit piece), with y ∈ N(x), y ∉ T(T):

    N_{T→U}(x, y) := #{ l < m : T^l is a Ford tile, and T^l's squares at x lie in exactly two of its subtiles,
                                which have the same sign }

(the same-sign Ford seam ends of FD-SG, sec. 8.5; y is then the outside neighbour there).

**UL1 (tower).** For every piece T, x ∈ ∂T(T), y ∈ N(x) \ T(T), and every unit piece U in T's hierarchy with x ∈ T(U):
G_T(y) - G_U(y) = N_{T→U}(x, y).

**UL2 (units).** For every seam end (P, B, C, x, y, A) (sec. 8.1), every unit piece U in A's hierarchy owning one of A's
squares at x, and every unit piece V owning a square of B or C along the edge xy:
G_U(y) - G_V(y) + N_{A→U}(x, y) ∈ {0, 1}.
(G_V(y) = g(y), since V is a piece containing y. Both G_U and G_V are integer quadratics with unit Hessians, equal at
x, so G_U(y) - G_V(y) is the difference of their increments along the edge xy.)

**UL2' (equivalent form) [proved equivalence].** Let e = y - x. U's square at x lies on the -e side (y ∉ T(U)),
so x, x - e ∈ T(U), and G_U = g at both. G_U is a quadratic with Hessian A_U, so G_U(x + e) = 2g(x) - g(x - e) + (A_U)_ee,
and therefore
    dev(U) := G_U(y) - g(y) = (A_U)_ee - Δ_ee g(x),     Δ_ee g(x) := g(x+e) - 2 g(x) + g(x-e).
Hence UL2 ⟺ Δ_ee g(x) ∈ (A_U)_ee + N_{A→U}(x, y) - {0, 1}. This is one directional second difference of g across the
seam normal at x, not Lap g(x), and its three values g(x - e), g(x), g(x + e) are values of the explicit unit
quadratics G_U (at x - e, x) and G_V (at x + e). With UL1, SE-i at a seam end reads:
    Δ_ee g(x) - (A_U)_ee ∈ N_{A→U} - {0, 1}.

**Non-circularity requirement.** A proof of UL must use only piece data: the unit Hessians A_U and the affine data
(translations t, slopes α, constants b) produced by the Def. 9.3 / Lemma 5.1 recursion along the label paths. It must
never use Lap g at points of U + Λ (the junctions and the c4 = 0 centre) for the circle being proved, nor any
statement equivalent to (LB) there (sec. 6.2 warning). In particular it may not invoke F, SE or |D| <= 1 at U.

**What UL implies [proved].**
- SG on generic tiles, both clauses: for T generic and S a subtile owning T's squares at x (or one of two at a seam
  end), take U below S. Then G_S(y) - G_T(y) = (G_U(y) + N_{S→U}) - (G_U(y) + N_{T→U}) = -[level T counts] = 0,
  since only Ford levels count. At FD tiles the same identity gives FD-SG's values.
- SE-i at every seam end, including x ∈ U + Λ: dev(A) = G_A(y) - g(y) = (G_U(y) + N_{A→U}) - G_V(y) ∈ {0, 1} by UL1
  and UL2. Hence (LB) at the junctions and the c4 = 0 centre (sec. 6.2) without circularity, provided UL is proved
  from piece data as required.
- So UL1 + UL2 is the whole analytic core: with W, K2 (chains, L25) and the Mass Lemma, they give Lap g_C = P_C.

**Relation to the other lines' statements.**
- L21's SG-unit (lines/L21/SG.md sec. 3), G_U(y) - g_C(y) = -#(FD splits with ε = 1 on the branch), is UL1 with T
  the canonical tile (G_T = g_C there): the same statement. UL1 for an arbitrary piece T is its affine transport.
- L26's (a) corner sign and (b) G_S(z_in) <= G_S'(z_in) at split seam ends (COMPARE.md sec. 3.5) are consequences of SG
  (L26 shows SG's corner and split clauses reduce to them), so UL1 implies them. The converse (L26's (a)+(b) ⇒ UL1)
  was not checked here. L26's forms are sign statements at one vertex inside or just outside T; UL1 is an exact
  identity along the whole branch.
- UL2 is new: it is the unit-level comparison that SE needs beyond SG, i.e. the base term of sec. 8.5's correction.
- **Converse, by telescoping (L26, COMPARE.md; checked here) [proved].** G_T(y) - G_U(y) = Σ_l (G_{T^l} - G_{T^{l+1}})(y).
  Every level is an SG configuration for T^l: y ∉ T(T) ⊇ T(T^l), so x ∈ ∂T^l. T^l owns at most two squares at x (a
  third would leave no exit y), so T^{l+1} is a one-owner or split subtile. Generic levels contribute 0 (SG); FD levels
  contribute FD-SG's value. So **UL1 ⟺ SG at generic tiles** (given FD-SG), and by L26's F0 (proved from W),
  SG ⟺ (a) the corner sign + (b) the split pair equality G_S(z_in) = G_S'(z_in). Caveat: at an overlap square (T_1^± at
  some level), the split clause is read with the overlap convention; this is covered by the certificate, not by hand.
- **Status at U + Λ.** L26's LS route gives the sign dev >= 0 non-circularly (it uses SG at ancestors and MT0, the R2
  side, never Lap g at U). The upper bound dev <= 1 at U is what (LB) needs. The F0 route supplies it only by assuming
  (LB). UL2' is the non-circular form: one directional second difference built from explicit unit quadratics.
- **Analytic core, final form:** SG at generic tiles (equivalently L26's (a) + (b)) plus the upper half of UL2 at
  U + Λ, proved from piece data only.

**[cert]** `ulcheck.py 120 2`: UL1 in 36,752 cases (N = 0: 27,552; N = 1: 9,200), UL2 in 47,856 cases (value = dev(A)
every time). No failure. `ulcheck.py 300 2` (log `ulcheck_300.log`): UL1 in 297,584 cases (N = 0: 214,784; N = 1: 82,800), UL2 in 379,000
cases (value = dev(A) every time). No failure.

**Route to a proof.** Write each unit piece's quadratic through its label path: G_U(z) = q_{A_U}(z - t_U) + α_U·z + b_U,
where t_U, α_U and b_U are sums along the path of the Def. 9.3 offsets (± (v_kj - i v_kj)/2, ± (a_kj + i a_kj)/2 and the
gluing constants). G_U(y) - G_V(y) at a point where both equal g(x) is a difference of edge increments: (A_U and A_V
rows) · (x - t) terms + (α_U - α_V)·e. Telescoping from lca(U, V) cancels the common prefix. What remains is a
function of the two branches below lca(U, V) and the position of x, and that function is what has to be controlled.
Not done.

### 8.7 (A2): the upper half of UL2 at U + Λ (milestone 1 of the assignment)

Setting: x a junction (k = 3) of a generic T0, or the centre when c4 = 0. A is the subtile owning two squares at x
(at the centre, one of the two), y the neighbour across the seam between the other two, e = y - x. U is a unit piece
under A containing x and x - e; V is a unit piece containing x and y (under B or C). By UL1,
dev(A) = dev(U) + N_{A→U}(x, y), with dev(U) = G_U(y) - G_V(y).

**Explicit form of dev(U) [proved].** With G_W(z) = g_{z_W}(z - t_W) + α_W·z + b_W for a unit piece W (g_z the
canonical unit odometer of the circle (1, 1+2z)), and G_U(x) = G_V(x):
    dev(U) = h(z_U, c_U, e) - h(z_V, c_V, e) + (α_U - α_V)·e,
where c_W = x - t_W ∈ {0, 1}^2 is x's corner in W's square, and h(z, c, e) = g_z(c + e) - g_z(c) is explicit. All terms
are piece data: z_W, t_W and α_W are sums of Def. 9.3 offsets along W's label path. [cert] `junit.py 300`: the
identity holds in all 4,816 (x, y, U, V) cases.

**Data at the junctions (c <= 300, `junit.py 300`, log `junit_300.log`; c <= 1500: `junit_1500.log`, run in progress).**
- Every junction and every c4 = 0 centre has **dev(U) = 0 and N_{A→U} = 1**: 4,608 junction cases, 208 centre cases,
  no exception. So the +1 of dev(A) always comes from exactly one same-sign Ford seam end on A's tower, and the unit
  term vanishes.
- dev(U) is a function of the local unit data (z_U, z_V, c_U, c_V, e): 40 keys, no conflicts. So the slope difference
  (α_U - α_V)·e ∈ {-2, -1, 0, 1} is locally determined too.
- U and V are not always in one chain (same unit circle and identical global extension). Some choice of (U, V) is a
  chain pair at 1,072 of 1,152 junction (x, y) and 28 of 52 centre (x, y). So dev(U) = 0 is not just Lemma 0.
- Branch depth below lca(U, V) = T0 is unbounded in c: maximal depth of U or V, by count, is 2: 416, 3: 1,992, 4: 1,496,
  5: 432, 6: 144, 7: 80, 8: 32, 9: 16 (junction cases to c = 300). So the branch types do not form a finite set.
- The counted Ford level is not at a fixed place in the tower. Sometimes it is U's parent, sometimes higher.

**N_{A→U}(x, y) <= 1 at every seam end [proved, given FD-ID for the Ford tile layout; R26 PASS, referee_27 F10].**
- Ford circles have only Ford, unit or line parents (Annals sec. 4), so every piece below a Ford piece is Ford or a
  unit (R26 F10 wording).
  A's tower therefore meets at most one maximal run of Ford pieces, and only Ford levels count.
- Inside that run, take a Ford tile T^l = [0, q]^2 (in its own sec. 4 coordinates) with x ∈ ∂T^l. By Lemma 4.1's
  layout, T^l's squares at x lie in two subtiles only at the four seam ends (q1, 0), (0, q1), (q2, q), (q, q2).
  Squares of E1 ∩ E2 and E3 ∩ E4 lie in the interior [1, q-1]^2, so no overlap square sits at x ∈ ∂T^l.
- At such a seam end, x is a corner of both subtiles (e.g. (q1, 0) is the lower-right corner of E1 = [0, q1]^2 and
  the lower-left corner of E3). At a corner of a square tile only one of its squares is at x, so no deeper level of
  the run splits at x.
- So at most one level of the whole tower is a Ford split at x, and N <= 1.

**Consequence.** dev(A) = dev(U) + N <= dev(U) + 1. So **(A2) at U + Λ reduces to dev(U) <= 0 at the junctions and the
c4 = 0 centre**: a statement about two unit pieces at x, i.e. about the slope difference (α_U - α_V)·e of two unit
pieces from different level-1 subtiles. [cert]: it holds with equality at every case to c = 300.

**What needs more than finite piece data.** dev(U) is piece data, but α_U - α_V is a telescoped sum of Def. 9.3 slope
offsets along two branches from T0 whose depth is unbounded (above). The finite table (40 keys) says the sum always
lands on a locally determined value; a proof must show why the long branches cancel. Two facts already in hand:
- Going round the four unit pieces at x (U, U' under A; V, V' under B and C), adjacent ones agree on their common
  edge. This gives dev(U) - dev(U') = (A_U - A_{U'})_ee, a pure Hessian difference. So it suffices to handle one of U, U'.
- dev(U) = (A_U)_ee - Δ_ee g(x) (UL2'). So the statement is Δ_ee g(x) >= (A_U)_ee at junctions.
Not proved.

### 8.8 (A2) reduced to (A1) plus a combinatorial chain statement

**(JC) junction chain [cert].** At every junction x of a generic tile and at the c4 = 0 centre, with A, y and e as in
sec. 8.7: some piece P strictly below A on A's tower at x (x, x - e ∈ T(P), y ∉ T(P)) lies in one chain with a piece Q
containing x and y, i.e. G_P = G_Q (same circle, identical global extension; e.g. via Lemma 0).
`junit_tc.py 300` (log `junit_tc_300.log`): all 1,152 junction (x, y) and all 52 centre (x, y). c <= 600:
`junit_tc_600.log`: all 3,360 junction (x, y) and all 108 centre (x, y), 0 failures (dev(U) = 0, N = 1, dev(A) = 1 at
all 13,440 junction and 432 centre configurations; split identity at all 13,872). `junit_1500.log` (dev(U) = 0, N = 1, dev(A) = 1): all 49,216 junction and 1,072 centre configurations to c = 1500,
split identity at all 50,288. (JC) is purely about tiles and adjacency (no odometer values), like K2.

**Theorem [proved, from (A1) = SG at generic tiles, FD-SG, (JC)].** At every junction and c4 = 0 centre,
dev(A) ∈ {0, 1}; hence (LB) holds there.
*Proof.*
- dev(P) = G_P(y) - g(y) = G_Q(y) - g(y) = 0, since y ∈ T(Q).
- Telescope from A down to P: each level T^l of the chain A ⊃ ... ⊃ P is an SG configuration at x for the tile T^l
  (y ∉ T(A) ⊇ T(T^l), so x ∈ ∂T^l; T^l owns at most two squares at x). Each step contributes 0 at a generic level
  (SG) and FD-SG's ε at an FD level.
- So dev(A) = dev(P) + N_{A→P}(x, y) = N_{A→P}, and N_{A→P} <= 1 (sec. 8.7: one Ford run; a Ford split at x leaves x a
  corner). So dev(A) ∈ {0, 1}.
- Lemma 1 for A (x ∈ ∂T(A), one exit y) gives Lap g(x) = 1 - dev(A) >= 0, which is (LB) at x. ∎

**Non-circularity.** The inputs are:
- SG for the tiles T^l on A's tower: these are smaller circles than C0, statements at x ∈ ∂T^l about their own odometers;
- FD-SG [proved from sec. 4 formulas];
- N <= 1 [proved, tile geometry];
- (JC) [combinatorial].
None uses Lap g_{C0} at U + Λ, nor F, SE or |D| <= 1 at x. The unit-level comparison UL2 and the slope differences of
sec. 8.7 are not needed at all on this route. (Data: N_{A→P} = 1 at every case, so dev(A) = 1 and Lap g(x) = 0, as
Lemma 10.3 says.)

**Status.** (A2) ⟸ (A1) + FD-SG + (JC). The analytic core is (A1) alone; (JC) joins K2 and (M) as a chain-existence
statement (assigned to L21).

**Induction scheme (for R13; well-foundedness in one place).** Induction on the curvature c, over all circles of B.
At stage C (generic, c > 1) the following are assumed for every circle C' with c' < c: Lap g_{C'} = P_{C'} on Z^2
(Lemma 10.3 and the k <= 1 rule), W(C'), and SG(C') (both clauses, generic C') or FD-SG(C') (FD C'). The following
are used for C itself, and are NOT consequences of the induction:
- (M)(C) and K2(C): chain existence [cert; L25];
- (JC)(C): junction chain existence [cert; L21];
- the Mass Lemma [proved, L21] and the sec. 9 restriction [cited];
- the FD base (Lemmas 4.1, 4.2, 4.5, 4.6, FD-ID) [cited/proved] for FD circles.
Proved at stage C:
1. W(C) from (M)(C) and W(C') for the chain circles C' < C (sec. 2).
2. Lap g_C = 1 at k = 2 points from K2(C), Lemma 2, W(C') (sec. 2).
3. (LB) at the junctions and the c4 = 0 centre from (JC)(C) and the sec. 8.8 telescoping. **Every SG instance that
   telescoping uses is SG(C_l) for the circle C_l of a piece T^l on A's tower, and A is a level-1 subtile of T0. So
   c_l <= c_A < c.** No SG(C) is used. FD-SG is proved outright (sec. 8.5). N <= 1 is tile geometry.
4. Lap g_C = P_C on Z^2 from 1-3, the restriction and the induction hypothesis on interior-to-subtile points, and the
   Mass Lemma (sec. 6.1).
5. SG(C) for generic C: OPEN, (A1). It is needed only at later stages (for circles C'' > c). Per L26, SG(C) ⟸
   Lemma 10.3(C) + the two-exit clauses (corner sign (a) and split equality (b)), so the scheme is
   Lemma 10.3(C) ⇐ [SG(C' < C), (M), K2, (JC), Mass, W(C)];  SG(C) ⇐ [Lemma 10.3(C), (a)(C), (b)(C)].
   It is well founded: stage C uses SG only below C.

### 8.9 (O3): every junction of a generic tile is a 2-1-1 split

**Statement (O3).** For generic C, no junction (k = 3 point of int T_C) has a square lying in two subtiles, i.e. in
Q = T_1^+ ∩ T_1^-. Hence the squares at a junction lie in three subtiles with multiplicities 2, 1, 1. That gives the
one-exit subtile A of sec. 8.8 and JC's k = 3 configuration.

**Proof [proved, given the cited vertex form of Annals Claim 7.9 c.isolatetwin and L21's refereed P1].**
- c4 = 0: there is no overlap (Q = ∅), so there is nothing to prove.
- c4 >= 1. A junction x with a square of Q at x lies in W ∩ foot(Q), so x is a vertex of J = ∂Q. Points of int Q are
  interior to T_1^+ and T_1^-, and no other subtile overlaps Q, so k = 0 there.
- By L21's Lemma P1-core, Step 3 (refereed by referee 9; also used in the refereed Mass Lemma), a vertex of J whose two
  J-edges carry the same label is interior to T_1^+ or T_1^-, so not in W. So x is one of the two change vertices,
  where one J-edge e is a +-edge and the other e' a −-edge.
- The squares of Q at x form an arc, and the rest form the complementary arc from o_e ∈ A to o_{e'} ∈ B (property (E)).
  - Q cannot own 3 squares at x: the single remaining square would be o_e = o_{e'} ∈ A ∩ B = ∅.
  - If Q owns 2 squares, the other two are o_e, o_{e'} ∈ A ∪ B.
  - If Q owns exactly one square q, the complementary arc is o_e, m, o_{e'} with m diagonal to q. m shares the vertex
    x with q, so by the vertex form of Claim 7.9 (c.isolatetwin: a square outside T_1^+ ∪ T_1^- meets no vertex of
    foot(Q); its exception |T_3^-| = |T_2^+| = 1 is vacuous for generic circles, referee 9 F4) [cited], m ∈ T_1^+ ∪ T_1^-.
  - In every case all four squares at x lie in T_1^+ ∪ T_1^-, so the only subtile boundaries through x are ∂T_1^±:
    k(x) = 2, not 3. Contradiction.
- So no junction carries a square of Q. Each junction's four squares are then singly owned by three pinch-free
  subtiles, each owning one arc, so the multiplicities are 2, 1, 1. ∎

The cited input is the same one the refereed Mass Lemma's step 4(i) uses for foot(Q) ⊂ int T_0, so this adds no
new citation.

**[cert]** `o3check.py 1500` (log `o3check_1500.log`), all 3,076 generic circles with c <= 1500 (2,808 with overlap):
- O3: 0 junctions with an overlap square; all 12,304 junctions have pattern (2, 1, 1);
- every change vertex has k = 2: 3,544 with one Q-square, 2,072 with two;
- O3b: at all 3,544 one-square change vertices, the diagonal square lies in T_1^+ ∪ T_1^-;
- O3c: the vertex-form isolated twin holds globally, 0 failures.

## 9. (LE) proved

**Statement (L26 DF.md sec. 5, as used in Proposition CJ-Lap).** Let (F, P, x) be an actual Ford corner configuration
(L26 DF.md sec. 2, `cmp_cc.py`):
- F is an actual Ford piece;
- P is the actual piece occupying one of the eight S-adjacent placements h of F's parents next to F, disjoint from F;
- x is a vertex where F owns two squares and P owns one more;
- **x is a 9.6D-failure vertex of h**: for the diagonal pair (F-square, h-square) at x, no subtile of F owning the
  F-square has an L*, R or S relation to h. This is `cmp_cc.py`'s clause, and DF-N step 1 needs it.

  The clause is essential (R15 SS-1). Without it the claim is false: plain placements are occupied by actual pieces
  too (25,760 to c = 150, `cmp_cc_150.log`). At their plain-side vertices F owns two squares and P one more.

Let E' be the sub-block of F owning the square at x edge-adjacent to P's square. Then **P L* E'**: same circle,
lam = (D(E') - D(P))/2 ∈ Λ_{C_{E'}}, and slope difference = A_{C_{E'}} lam. Hence G_{E'} = G_P by LAP Lemma 0 (they
share x).

**Proof of record: `lesym.py`** (log `lesym.log`). It is symbolic in (p1, q1, p2, q2) with q_i >= 1, both orders of
q1, q2, so c = 4 (q1 = q2 = 1) is included. By (SS) (sec. 9.1), x is a same-sign seam end, (q1, 0) or (q2, q), in
Annals' sec. 4 / Prop. 5.4 frame.
1. *Inputs [cited].* Prop. 5.4 with the a30 erratum; Lemma 5.1 (a), (b); the flips between C0 and its two Ford
   parents; Def. 9.3 via L23 9.6. No line flip and no engine are used.
2. *Owners (S2), symbolic for all q.* Each outside square at a same-sign end reduces mod iΛ into exactly one block of
   one right-lattice translate. iΛ contains (q, 0) and (-q1, q), with determinant q^2, so the right translates tile
   Z^2. Hence the owner is R13, R22, R20 or R11 (equal, centroid and slope, to the S-placements H12, H21, H10, H23).
   R15 re-verified both facts in z3: the partners equal the S-placements, and the owners are unique (`r15_le.py`).
3. *The step (S3).* cent(E') - cent(P) = ±q_i i = ±v(line, C_i), and
   slope(E') - slope(P) = A_{C_i}(cent(E') - cent(P)) = ±p_i. This is one left-lattice step of C_i along the line.
4. *Mutants.* The opposite-inside pairing fails 4/4; the printed a30 = -p i is inconsistent; the wrong flip fails 4/4.
5. *Transfer.* Every orientation is reached by ρ and the shifts (LAP 8.5, transfer step 1), and L* pairs map to L*
   pairs. ∎

So (LE) is [proved] for every Ford F, **c = 4 included** (R15 LE-2), given (SS) and the cited inputs.

**Cross-checks (not part of the proof).**
- R14 sec. 12 (7d05b94) and sec. 10: the same four pairs are sympy identities, and they are L via the line
  (`r14_ef.py` (A)). R14's owner identification (B) is [cert], to c = 300 and line slot 3 only.
- L23's engine with a line in slot 3: validated pair by pair on 448 circles (REPORT 10.13), and `r14_96.py` 18/18.
- `lecheck.py`: 58,464 configurations to c = 150 and 1,275,456 to c = 300 (990,864 with c(F) = 4), all one line step.
- R15's census on R14's engine: 3,592 failures to c = 1500, all one line step (3,296 strict L, 296 L* with a unit
  C_i).

**Consequence.** CJ-Lap (L26 DF.md sec. 5) holds given FD-SG, Lemma 0, (LE), and (SS) below. (SS) is needed because at
an opposite-sign end ε = 0 and Lap g = 1.

### 9.1 (SS): every Ford corner configuration is at a same-sign seam end [proved for c > 4; c = 4 by exhaustion]

**Why it is needed.** R14's FIX. CJ-Lap uses FD-SG's same-sign value (ε = 1) at x. At an opposite-sign end ε = 0 and
Lap g = 1, so CJ-Lap and DF-N both need (SS). L21's (SO) step 3 ("E2/E4 rather than E1/E3") is the same fact.

**Statement (intrinsic, stronger).** Let F be a Ford tile and h one of the eight S-adjacent placements of F's Ford
parents (L25 lemma96 / L26 `cmp_df.placements`). Let x be a vertex where F owns exactly two squares. Suppose x is a
9.6D-failure vertex of h: for some diagonal pair (F-square s_a, h-square s_b) at x, no subtile of F owning s_a has an
L*, R or S relation to h. Then x is a same-sign seam end of F: (q1, 0) or (q2, q) in Annals' sec. 4 frame (E2/E4
in L23 10.14's frame). Every actual corner configuration (F, P, x) is such an x, with P occupying h. So it sits at a
same-sign end.

*Proof, c > 4* (`sssym.py`, log `sssym.log`). Frame and inputs as in sec. 9's `lesym.py`: Prop. 5.4 with the erratum,
Lemma 5.1 (a), (b), and Def. 9.3 blocks via L23 9.6. c > 4 means q1 ≠ q2.
- *Placements.* The eight placements are built exactly as L26 builds them, from v_i0 and a_i0 alone, with no flip
  rule:
  - circle C_i;
  - centroid cent0 + i^s (v_i0 + i v_i0)/2;
  - slope sig0 + (-i)^s (a_i0 - i a_i0)/2;
  - squares: C_i's Ford tile [0, q_i)^2 translated to that centroid. The offsets come out integral and linear in
    q1, q2.
- *Step A (sympy, identities in (p1, q1, p2, q2) mod p1 q2 - p2 q1 = 1).* This is the table of (placement, block)
  pairs with a positive relation. Three kinds are tested:
  - L along the line: offset ±(0, q_i), slope ±(p_i, 0). This is L* for a unit circle.
  - L along the other Ford parent when it is a parent: v(C2, C1) = v21. The ± absorbs Lemma 5.1(d)'s sign.
  - S: i^s v(P, C)(1 + i)/2 and (-i)^s a(P, C)(1 - i)/2, as in annals_web.relation.

  The table depends on which Ford parent is the parent of the other, so it is computed for q1 > q2 and for
  q1 < q2. Each order has 10 related pairs.
- *Step B (z3, linear integer arithmetic, all q1, q2 >= 1 in each order).* There is no:
  - side of [0, q]^2;
  - non-corner boundary vertex x other than (q1, 0) and (q2, q);
  - diagonal pair (s_a inside F in block T, s_b outside F in placement H);
  - with (H, T) outside the step-A table.

  That is 704 queries, all unsat. So at every other boundary vertex, every diagonal pair has a relation, and x is
  not a failure vertex. ∎
- *Non-vacuity.*
  - With the two same-sign ends allowed, 8 unrelated configurations are realised. These are the real failures.
  - Deleting any one of the 20 table entries makes step B satisfiable, so every entry is used.

*c = 4 (q1 = q2 = 1) [proved by exhaustion] (R15 SS-3).*
- Neither Ford parent is a parent of the other here, so the L(other) row is empty and c = 4 is a separate case.
- Up to the vertical shift (centre ↦ centre + 2i; in curvature coordinates (c, w) ↦ (c, w + 2ci)) [cited: Annals sec. 5.3; LAP 8.5 step 1], the construction has exactly two
  c = 4 Ford circles, (4, 7 + 4i) and (4, 1 + 4i), one per line slot.
- The statement is intrinsic to F, so checking these two circles is exhaustive, not a sample.
- `sscheck.py 1500` (log `sscheck_1500.log`) covers both: 8 failures, all at same-sign ends; 8 opposite-sign pairs,
  all related (L*). R15's independent census on R14's engine gives the same counts.

*Transfer to the sec. 9-10 orientations (R15 SS-2).* The proof is in the sec. 4 frame: Ford circles tangent to
Re z = 0, Farey labelling. Every Ford circle of the construction is ρ and shifts applied to such a circle (LAP 8.5,
transfer step 1). These maps carry each of the following to its counterpart:
- the S-placements;
- the Def. 9.3 blocks;
- the ± labels (LAP 8.5 step 3);
- 9.6D failures. L*, R and S are defined from (v, a) data, which transform covariantly. Under a shift, A_C changes by
  a constant symmetric M and every slope by M·cent, so "dS = A λ" and the S slope offsets are preserved.

[cert] backing: `sscheck.py 1500` and R15's census cover both lines and both slots.

*Census, all orientations of the sec. 9-10 construction* (`sscheck.py 1500`). For c > 4:
- plain side: 129,408 pairs related by L, and 40,768 by S;
- opposite-sign ends: 1,792 L and 1,792 S;
- failures: 3,584, all at same-sign ends.

L26's count of actual corner configurations (58,464 to c = 150, all same-sign) is consistent with this.

**Consequence.** CJ-Lap is proved, given FD-SG, Lemma 0, (LE) and (SS). These are all proved, except the cited Annals
inputs; c = 4 is covered by exhaustion (9.1) and, for (LE), by lesym's symbolic proof.

### 9.2 (DS): a Diamond tile's seam meets its boundary only at triple points of its world [proved, all k >= 2]

**Statement (L21 JC.md 2.20).** Let C_k be a Diamond circle, k >= 2, with tile T_k, and let x be a boundary vertex of
T_k where:
- T_k owns exactly two squares;
- they lie in two different pieces with no common owner (a seam end of T_k's decomposition on ∂T_k; the twin overlap
  is excluded, as in L21's `gs_check.py`).

Then x is a triple point of T_k's world T_k + L_k: the two outside squares lie in two different translates. With
L21's (W2), this excludes Diamond splits on A's tower (JC 2.20). R15: the exclusion as a whole is [proved given (W2)].
(W2) at generic levels is now proved by L27 (a749e2b), given L25's Lemma S, UPRIME (G) and PA; it stays [cert]
otherwise. LAP 10.4's route through (P) and Lemma 10.4 avoids (W2) below level 0.

*Proof* (`dsz3.py`, log `dsz3.log`; z3, linear integer arithmetic, symbolic k).
- *Setup.* Sec. 4 frame, with the pieces of LAP 8.5 / `diamondz3.py`: D_lo, D_hi and the four unit squares. They
  cover T_k and overlap only in the twin tile (diamondz3 P1).
- *Lattice.* L_k = <(0, -2k), (k+1, k)> (Annals sec. 4). Its six neighbour vectors are ±(0, -2k), ±(k+1, k) and
  ±(-k-1, k).
- *What z3 refutes, for all k >= 2, in each of the four orientations of the two inside squares:*
  - D1: an outside square at such an x lies in none of the six neighbour translates;
  - D2: the two outside squares lie in a common neighbour translate;
  - D3: an outside square lies in two of the neighbour translates.
- *Exhaustive case split (R15 DS-1).* T_k never owns exactly two DIAGONAL squares at a vertex (no pinch points):
  z3 unsat for both diagonals, all k >= 2. This is now asserted in `dsz3.py` (D0), as R15 proved independently. So
  the two inside squares are edge-adjacent, and the four orientations above are all the cases.
- So exactly three world tiles meet at x. This uses D1, D2 and the tiling T_k + L_k (Lemma 4.5 [cited]), which rules
  out non-neighbour translates. Given the tiling, D3 is redundant (R15 DS-2). ∎
- *Where the seam ends are.* Only two orientations are realisable: the tips (±k, k), each between two unit pieces.
  This agrees with FD-SG's Diamond case (LAP 8.5).
- *Non-vacuity.*
  - The tips are two-square boundary vertices for every k >= 2 (z3).
  - Dropping the "different pieces" hypothesis lets D2 hold: one-owner two-square vertices are two-tile points.
  - Removing any one neighbour vector breaks D1 for some choice.
  - A numeric cross-check of the encoding with explicit sets, k = 2..40, gives 78 split vertices, all triple points
    (2 per k), and 78 one-owner vertices, all two-tile points. This matches L21's `gs_check_300.log` (40 / 40).
- *Transfer to the sec. 9-10 orientations.* Use ρ and the shifts (LAP 8.5, step 1). The maps of step 2 carry tiles,
  pieces and world translates to tiles, pieces and world translates, so the triple-point count is invariant.

## 10. (N1): an exact reduction, the proved parts, and the missing lemma

**Statement (L26 DF.md sec. 5, DF-N).** At every junction x of a generic T0, and at the c4 = 0 centre, with A, y, e as in
sec. 8.7: N_{A→P}(x, y) = 1. This is the number of same-sign Ford splits on A's tower at x. L26 proved
(DF) ⟺ (N1), given CJ-Lap (now proved, secs. 9, 9.1).

**Verdict.** (N1) is NOT reached by a finite relation table plus z3, as (SS) and (LE) were. The obstruction is real:
- the tower from A to the split has unbounded length and kind sequence (towerdepth, junit);
- x's position along each level's world interface is not a finite-state datum. The distance from x to the nearer end
  of the interface takes the values 1-8 to c = 600 (POS below), growing with c.

I prove an exact equivalence (N1) ⟺ (FS), prove the Ford and Diamond parts of (FS), and isolate one missing positional
lemma (NG).

**Tower (definitions).** A = Y_0 ⊃ Y_1 ⊃ ..., where Y_{l+1} is the subtile of Y_l owning both of A's squares s1, s2
at x. Units own one square, so there is a first level Y_m whose subtiles separate s1 and s2: the **split level**.

**Theorem 10.1 [proved; step 1: R26 PASS, referee_27 F10]. (N1) ⟺ (FS):** Y_m is a Ford piece F, and the outside squares at x lie in F + v(line, F)
or F - v(line, F) (x is a two-tile point of F's world, along its line).

*Proof.*
1. *Only one split level.* N_{A→P} counts the tower levels at which F's squares at x lie in two subtiles of the
   same sign, F Ford (sec. 8.7; purely combinatorial). Above Y_m one subtile owns both of A's squares, so no level
   there splits. Below Y_m each piece owns one square at x, so its squares at x cannot lie in two subtiles. (Overlap
   squares do not interfere: by 8.7's interiority argument they lie in the interior [1, q−1]^2 of the Ford tile, so
   none sits at x ∈ ∂T^l; R26 F10.) So Y_m is the only level that can count, and
   N_{A→P} = 1 iff Y_m is a Ford piece and x is a same-sign seam end of Y_m. This re-proves N <= 1.
2. *Same-sign ⟺ line neighbour* [machine-proved, `fordiface.py`, log `fordiface.log`; z3, all q1, q2 >= 1]. At the
   four seam ends of F = [0,q]^2 (sec. 4 frame), the outside squares lie in exactly one world translate:
   - F + v30 or F - v30 = F ± v(line, F) at the same-sign ends (q1, 0) and (q2, q);
   - F ± v20 (q1 > q2) or F ± v10 (q1 < q2) at the opposite-sign ends;
   - for q1 = q2 = 1 (c = 4) the opposite-sign ends are triple points, with no outside square in a line translate.

   Non-vacuity: the line translate never serves an opposite-sign end. ∎

**Theorem 10.2 [proved, given (W2); (W2) at generic levels: L27 a749e2b, given L25 Lemma S / UPRIME (G) / PA]. Y_m is
not a Diamond piece.**
- (W2) [cert, L21 JC.md 2.20; `nfs.py` TT below]: x is a two-tile point of the world of every Y_l, l <= m.
- A Diamond split at x would be a seam end on ∂Y_m, hence a triple point (DS, sec. 9.2): a contradiction.

**The missing lemma (NG) [cert; open].** On A's tower at a junction or c4 = 0 centre of a generic T0:
1. (NG-a) no generic Y_l has a seam end at x;
2. (NG-b) if Y_m is Ford, its world neighbour at x is along its line.

(N1) ⟺ (FS) ⟸ (W2) + (NG) [Theorems 10.1, 10.2]. Generic seam ends at two-tile points DO occur in general (L21
`gs_check.py`: 576 to c = 300). So (NG-a) is positional: it depends on where A's x sits, not on Y_l alone.

**What the data say about (NG)** (`nfs.py K`, logs `nfs_150.log`, `nfs_600.log`). At every junction and centre tower:
- TT: x is a two-tile point of every level's world. Its neighbour is Y_l ± v(P_l, C_l) for one parent P_l of C_l:
  the **interface parent**.
- SP: the split level is always Ford, with interface parent the line, and it is same-sign. That is (FS), hence (N1).
- TR: the interface parent obeys a two-case transition rule.
  - If the child's circle is not P_l, then P_{l+1} = P_l (kept).
  - If the child's circle is P_l (the tower enters P_l), then P_{l+1} is a parent of P_l that is not a parent of C_l.
  - Entering a Ford piece always makes the line the interface parent.

  When the tower enters P_l = C_1, the largest parent of a quadruple with no line parent, the new interface parent is
  forced to be the line by Apollonian bookkeeping [proved]: parents(C_1) = {C_2, C_3, C_4} and, if C_1 is Ford,
  {C_2, C_3} are its Farey parents, so C_4 is the line. The other entry cases (P_l = C_2, C_3) are [cert] only.
- POS: x is near an end of each interface (distance 1 in most cases), but not at a fixed distance. To c = 600 the
  distances are 1-8 at generic levels and 1-6 at Ford levels.
- Counts to c = 600: 3,360 junction and 216 centre towers, all TT and SP, so (FS) holds. TR: 392 kept, 3,304
  entered, 2,120 Ford entries all onto the line. There are 18 distinct kind sequences, the longest 8 levels.

**A route to (NG) (not carried out).** A Lemma 9.7 / L27-string statement: "if x is a two-tile point of Y's world
along P, at distance d from the interface end, then the child owning x's squares has x on its own world interface
along P' (rule TR), at a distance determined by d and the string data, and Y's seam ends on that interface sit at
string junctions that x avoids unless Y is Ford and P is the line". That is the positional content of L21's (SO)
steps 2-3 and L27's string recursion. It is not a finite-pattern identity, which is why the z3/sympy method stops
here.

**Status.** (N1) holds iff (NG) does, given (W2). Proved: Theorem 10.1, the Ford orientation step (`fordiface.py`),
the Diamond exclusion given (W2), and the C_1-entry case of TR. Open: (NG-a), (NG-b) in the C_2/C_3-entry cases, and
(W2). [cert] (N1) itself to c = 1500 (`junit_1500.log`), and (FS) with TT and TR to c = 600 (`nfs_600.log`).
No counterexample was found.

### 10.4 Theorem 10.3: (P) ⟹ (N1)

**L21's (P)** (JC.md 2.24, 083a6e0). For generic C and (x, k) ∈ Ω(C):
- (i) one C_i string tile U of T_C owns both squares at x;
- (ii) if C_i is generic, (x_U, k_U) ∈ Ω(C_i); if C_i is Ford, x_U is a same-sign seam end of U; if C_i is
  Diamond, x_U is a one-owner point and the descent continues.

Here Ω(C) is the set of canonical positions (x, k) at which a T0 junction occurs with A of circle C, x being a
two-tile point of A's world with neighbour index k. Ω is built from junctions with A generic only.

**Lemma 10.4 (Diamond continuation) [proved given the cited Diamond piece model (Annals Lemma 4.5/4.6; LAP 8.5's
G_{D_lo} = g_{k-1}, G_{D_hi} = g_{k-1}(· − (0, 2)) + affine) and the LAP 8.5 FD-ID + ρ/shift transfer ([cited] +
[cert]); z3 for DC1, DC2, the in-frame nesting and Lemma 10.4a; `dcz3.py`, log `dcz3.log`; sec. 4 frame].**
(R25, referee_26: PASS WITH FIX. Fixes F1–F5 and G1 applied here. The old label "[machine-proved]" overstated it.)
- DC1: the boundary vertices of T_k with exactly two squares of T_k are the tips (±k, k) and the poles (0, 0),
  (0, 2k).
- DC2: at a pole both squares lie in one diamond piece (D_lo at (0, 0), D_hi at (0, 2k)), and the pole of T_k is the
  pole of that T_{k-1}. So a pole is never a seam end, and the tower descends through diamonds, pole to pole, down
  to T_1.
- DC3: T_1 is the c = 4 Ford tile. Its poles are two-tile points of its world, and its other two side midpoints are
  triple points. By `fordiface.py` (c = 4: the opposite-sign ends are the triple points), the poles are its same-sign
  seam ends.
- *Nesting (R25 F4).* The old query "(0, 2k) = (0, 2(k−1)) + (0, 2)" was a tautology and is removed. It is replaced by
  the real in-frame statement: for k ≥ 3 (z3) the pole of T_k is a two-square, non-tip pole of the owning piece
  (D_lo = T_{k−1}, D_hi = T_{k−1} + (0, 2)), with a mutant (D_hi misplaced by (0, 1)) that is sat. For k = 2..60 the
  descent is checked on explicit sets (118 pole descents, every level one Diamond owner, ending at a pole of T_1).
  - That D_lo's own hierarchy has the same orientation (poles to poles) is the cited input LAP 8.5
    G_{D_lo} = g_{k−1} + FD-ID.
- *DC3's lattice (R25 F5).* L_1 is now computed from the Ford p/q = 1/2 lattice (Lemma 4.1 rules, `fordse.parents`),
  not hard-coded. The frame is pinned by R25's check: the Diamond-frame g_1 equals the Ford 1/2 odometer translated
  by (1, 0), up to affine terms (37 points), and the 90°-rotated Ford odometer does not.
- *Gates (R25 G1).* DC1's hypothesis is satisfiable; the tips and poles are two-square vertices for all k ≥ 2; the
  script exits 1 on any failure. R25's mutants M1–M7 all kill (`dcz3_r26mutants.log`); M8 survives, as expected and
  equivalent.
- **Lemma 10.4a (one-owner ⇒ not a tip) [proved, z3, all k ≥ 2; R25 G2].** At each tip (±k, k) of T_k, the two
  T_k squares lie in two different pieces (units), and each has an owner. So if one Def. 9.3 piece owns both of A's
  squares at a two-square boundary vertex of T_k, that vertex is not a tip. Also (R25 G3): no unit piece holds a
  square at a pole.
- Hence: if a Diamond piece owns both of A's squares at a two-square boundary vertex, the vertex is a pole (DC1 +
  10.4a), and the tower ends with a same-sign split at a c = 4 Ford piece.
- **Scope of the conclusion (R25 F3).** Lemma 10.4 gives the SPLIT only: its existence, its location and its sign. It
  does not give the (EF-4) partners at that split. Those are LAP 14.9.

**Lemma 10.5 (Ford continuation) [machine-proved, `fcz3.py`, log `fcz3.log`; z3, all q1, q2 >= 1].**
- Setting: F = [0,q]^2 with Lemma 4.1's blocks. Each block is its parent's Ford tile placed by a translation, so it
  has the same orientation as F.
- The *line-facing sides* of F are the bottom and top sides. Their outside squares lie in F ∓ (0, q) = F ± v(line, F)
  (FC3).
- At a non-corner vertex of the bottom side, x = (t, 0):
  - if t = q1, x is the same-sign seam end E1|E3;
  - otherwise one block (E1 if t < q1, E3 if t > q1) owns both squares, and x is a non-corner vertex of that block's
    bottom side.
- The top side is the same, with seam end t = q2 (E4|E2).
- By induction on q, a tower holding both squares at a non-corner vertex of a line-facing side of a Ford piece ends in a
  same-sign Ford split. A q = 1 block has no such vertex, so the split comes first.
- Non-vacuity: on the left side at y = q1 the squares split as E1|E4 (opposite sign).

So (P)'s Diamond clause "one-owner, and the descent continues" is **automatically** completed. It needs no extra
hypothesis: one-owner at a two-square boundary vertex forces a pole (DC1), and a pole descends to a same-sign end
(DC2-3).

**Status note (R25, referee_26 sec. 6): Theorem 10.3 is a correct implication (PASS WITH FIX), but SUPERSEDED as the
route to (N1).**
- PCHAIN does not prove L21's (P): it has no C_i *string*-tile clause and no Ω-closure. So 10.3's hypothesis is never
  discharged on the main line (R25 T3).
- **The route to (N1) is now:**
  - (N1) = Theorem 10.1 step 1 + PCHAIN (G')/(D')/(F') at junctions + CEN at the c4 = 0 centre.
  - *Junctions:* (G') no generic split, (D') no Diamond split (via Lemma 10.4/10.4a), (F') the first split is a
    same-sign Ford seam end. So the unique split level is a same-sign Ford seam end, and Theorem 10.1 step 1 gives
    N = 1. fordiface gives (FS) equivalently.
  - *c4 = 0 centre:* CEN (L21 JC 2.41–2.42; proved given L23 11.16 FE) splits T1± same-sign at x, at A itself. Theorem
    10.1 step 1 again gives N = 1.
  - No referee report covers Theorem 10.1 itself. R25 read step 1 and found it sound.
- Theorem 10.3 below is kept as a correct but unused implication, with R25's fixes T1 and T2 applied.

**Theorem 10.3 [proved; superseded as the route to (N1), see the note above].** Assume (P), and the base clause (B):

> (B) at every T0 junction, and at the c4 = 0 centre for each of its two A's:
> - if A is generic, (x, k) ∈ Ω(C_A) (in particular x is a two-tile point of A's world: (W2) at level 0 only);
> - if A is Ford, x is a non-corner vertex of a line-facing side of A (equivalently, by FC3 and `fordiface.py`, x is a
>   two-tile point of A's world along v(line, A));
> - if A is Diamond, x is not a tip (automatic when one piece owns both squares: Lemma 10.4a).

Then (FS) holds, hence (N1) (Theorem 10.1). (W2) is not used below level 0.

*Proof.*
- Follow A's tower. Let Y be a generic level owning both squares, with (x_Y, k) ∈ Ω(C_Y) (by (B) at Y = A).
- By (P)(i) a C_i string tile U owns both squares. U is a piece of Y's hierarchy on A's tower. (R25 T1: (P) is
  stated in T_C's canonical frame. Applying it to the placed Y uses the frame transport, Def. 9.3 equivariance /
  FD-ID for generic circles, which is cited.)
- Every tower level from Y down to, but excluding, U has U below it. By L21's one-piece lemma (JC.md 2.22 [proved]:
  if a piece Z ≠ Y of Y's hierarchy owns both squares, x is not a seam end of Y), none of these levels splits,
  whatever its kind. (R25 T1: JC 2.22 is stated for a generic Y at a two-tile point, but its proof, "Z's level-1
  ancestor owns both squares", uses neither hypothesis. So it is kind-independent.)
- At U:
  - C_i generic: (x_U, k_U) ∈ Ω(C_i) by (P)(ii); repeat. Curvature strictly decreases, so this terminates.
  - C_i Ford: x_U is a same-sign seam end of U by (P)(ii). U is the split level, a same-sign Ford split.
  - C_i Diamond: x_U is one-owner by (P)(ii), so it is not a tip (Lemma 10.4a). Lemma 10.4 finishes with a same-sign
    split at a c = 4 Ford piece.
- If A itself is Ford or Diamond, (B) and Lemma 10.5 (Ford) or Lemma 10.4 (Diamond) give the same conclusion.
- (P)(ii)'s Ford clause may be weakened to "x_U is a non-corner vertex of a line-facing side of U". Lemma 10.5 then
  supplies the split. In the data the split is always at U itself when U is entered from a generic level.
- In every case the unique split level (Theorem 10.1, step 1) is a same-sign Ford seam end, so N = 1. ∎

**The three checks asked for.**
- **(a) Centres.** Ω is built from T0 junctions with A generic, so (P) has no centre base and no Ford/Diamond-A base.
  That is why (B) is stated separately.
  - Junctions with A Ford or Diamond: (B) clauses 2-3 [cert]. To c = 600 (`nfs.py` with kind sequences):
    - A Ford: 1,024 towers split at A itself, and 216 split one level down, at a Ford child.
    - A Diamond: 288 towers, with Diamond runs of length 1-7 before a Ford split.

    **Correction to the first version of this section:** "A Ford ⇒ x is a same-sign seam end of A" is false in
    those 216 Ford-Ford towers. Clause 2 is now the line-facing-side condition, and Lemma 10.5 does the rest.
  - Centres: to c = 600 every centre A (216 towers; 104 to c = 300) is Ford and splits at A itself, same-sign. So
    the centres need only (B) clause 2.
  - If (P) is to carry the centres, Ω(C) must be enlarged by the centre positions (x = cent T0, k) with A of circle
    C, and (P) checked there. Otherwise (B) at centres stays a separate [cert] input.
- **(b) Seam end vs "one C_i tile owns both".**
  - "One C_i tile owns both" implies no seam end at that level and every level above it: this is the one-piece
    lemma.
  - The converse fails: L21 `gs2_check` finds 1,848 two-tile points where two different C_i tiles own the squares
    and Y still does not split. That direction is not needed: (P)(i) is used only as a sufficient condition.
  - Conversely, a seam end at x forces "no single tile owns both" (same lemma, contrapositive). So (P)(i) at a
    generic level is exactly what excludes a generic split, i.e. (NG-a).
- **(c) Tower levels vs string steps.** They are NOT one to one.
  - A string step goes from Y to U, the first tower piece of the direction circle C_i. It is unique, because the
    circles of descendants have strictly smaller curvature, so no C_i piece lies inside another.
  - The tower levels strictly between Y and U are skipped. In `nfs.py`'s transition table (TR) these are the "kept"
    transitions (child circle ≠ interface parent, interface parent unchanged): 392 to c = 600. The "entered"
    transitions (child circle = interface parent: 3,304) are exactly the string steps.
  - The skipped levels are covered by the one-piece lemma, since U lies below them.
  - The interface parent P_l of `nfs.py` is L21's direction circle C_i. TR's "kept" rule is the statement that the
    direction does not change until the tower enters C_i.

**Comparison with (NG).**
- (P)(i) at generic levels ⟹ (NG-a).
- (P)(ii) Ford ⟹ (NG-b): same-sign ⟺ line neighbour by `fordiface.py`.
- (P)(ii) Diamond ⟹ no Diamond split, by Lemma 10.4. This needs neither (W2) nor (DS) below level 0.

So, given (P) and (B), the open combinatorial content for (N1) is (P) itself plus the base (B). (B) is local to T0's
junctions and centre.

## 12. Envelope offsets on the exact grid (L31 shift table): the mechanism, and where a closed form stops

**Task (orchestrator, from L31 `shift_table.md`, 3c52747).** Derive shift = o - min p, per patch family, from the
LPS odometer of the corresponding circle. Here:
- L29's records give U = quadratic + β·(X, Y) + γ + p, with p periodic and of mean 0;
- E = U - p + o is the envelope;
- o is chosen so that touching versions have exactly zero saddle of E_i - E_j (R2').

**12.1 The families are LPS circles, and p is the LPS periodic part [cert].**
- The trace of the v-Hessian is 1/c. The family's circle (c, z), with z = c·(a - b, 2U_XY), is a circle of the band
  packing. I matched every tabulated family to a quadruple of L23's enumeration (`shiftcircles.py`, log `shiftcircles_4800.log`).
- The Ford circles (c = q^2) have shift 0. Traces 1/12, 1/24, 1/40 are the Diamond circles k = 2, 3, 4.
- `diamondp.py` (log `diamondp_4800.log`) computes the periodic part of Lemma 4.5's g_k directly and compares
  multisets: all 29 (k = 2), 17 (k = 3) and 7 (k = 4) W = 4800 records with that curvature have exactly the LPS
  multiset. min p = -47/144, -125/288 and -17/32 come out of the closed form.

**12.2 The contact mechanism [cert, `offsetmech.py`, log `offsetmech_4800.log`].** Take a contact of a family record
r with an exact quadratic record j, with saddle value s and saddle point x_c, where D = the difference of quadratic
plus affine parts. Then some touching lattice point x* (U_r(x*) = U_j(x*)) is a **minimiser of p**, and

    shift = D(x*) - s = ½ (x* - x_c)^T H_D (x* - x_c).

- This holds at 294/294 contacts in all regular families (traces 1/q^2 and 1/12 ... 1/88).
- The only misses are the 5 contacts of the odd families (trace 1/49, and the two trace-0 families). Their tabulated
  "shifts" 17/8, 1, 13/11 are therefore probably not contacts at all: no touching point is a p-minimiser.
- Number of p-minimisers per period (nmin):
  - Ford q: nmin = q, i.e. the q minimisers lie on one lattice line;
  - generic and Diamond families: nmin = 2 (4 for the c = 72 family).
- Reading: for Ford, the saddle sits on the line of minimisers (δ = x* - x_c = 0), so shift = 0. For the other
  families the saddle sits at a half-lattice point between two minimiser classes, and the shift is the quadratic
  excess of D at the nearest minimiser.

**12.3 Diamond closed form [conjecture; fits all 3 Diamond rows].**

    shift(D_k) = (k - 1) / (8 (k + 1)) = c_{k-1} / (8 c_k),

which gives 1/24, 1/16 and 3/40 for k = 2, 3, 4 (c = 12, 24, 40). Predictions: k = 5 (c = 60) 1/12, and k = 6
(c = 84) 5/56.

**Out-of-sample test (`shiftoos.py`, logs `shiftoos_4800_k5.log`, `shiftoos_4800_k6.log`).**
- k = 5: **confirmed.** At W = 4800, the two records whose periodic part is exactly the LPS Diamond k = 5 part
  (min p = -449/720) have contacts with exact (ladder) pieces, and the touching point is a p-minimiser.
  -s - min p = 1/12 at every such contact (2 + 2).
- Why they are missing from L31's table: s = 389/720 ≈ 0.54 lies just outside L31's window (-3/2, 1/2). Recommend
  widening the window to (-3/2, 1).
- k = 6: untested. No W = 4800 (or 3001) record has the Diamond k = 6 periodic part; the five c = 84 records are a
  different circle. It needs a larger W, e.g. L29's 7801 patch data if the k = 6 family appears there.

**12.4 What does NOT give a closed form [cert, negative].**
- *Parent curvatures alone.* With (c1, c2, c3) the parents' curvatures, shift·c is: (1,1,d) → d/8, but (1,4,9) → 1,
  (1,4,12) → 2, (1,4,28) → 3, (1,4,33) → 9/2, (1,9,16) → 2, (1,9,28) → 7/2, (1,12,24) → 6, (1,12,33) → 7. There is
  no common formula.
- *An intrinsic minimiser half-difference.* The smallest |½ δ^T H_v δ| over δ = (m2 - m1 + λ)/2 matches only 3 of 11
  rows (c = 4, 12, 88).
- The partner's Hessian H_j enters through H_D = H_r - H_j. The shift is nevertheless constant across partners, so
  the missing law is **which half-lattice point the saddle occupies relative to the minimiser pair**, as a function
  of the circle and its contact partners.

**12.5 The shift law: smallest non-negative excess [cert, 292/294, `shiftlaw.py`, log `shiftlaw_4800.log`].**
At a contact with saddle point x_c and difference Hessian H_D:

    shift = min { ½ (m - x_c)^T H_D (m - x_c) >= 0 : m a minimiser of p near x_c }.

- This holds at 292 of the 294 regular contacts at W = 4800. The two exceptions are one each at traces 1/12 and 1/16.
- The rule uses only the saddle's position and the two Hessians, not s. So it predicts s, and hence γ:
  s = -(min p + shift).
- Reading: across the touching point the lattice difference U_r - U_j vanishes at the p-minimiser of least
  non-negative excess. So at the p-minimisers where the quadratic part is non-negative, U_r - U_j is >= 0 with
  equality there: one-sided touching on the positive cone of D.
- Saddle points mod 1 (the orchestrator's parity candidate): (0,0) 71, (0,½) 101, (½,0) 122. Parity alone does not
  fix the shift. The excess rule above makes it redundant.
- Open: an intrinsic formula, from the circle alone, for which minimiser the excess picks. The Diamond formula 12.3
  is the case where it can be read off.

**Status.**
- [cert]: the mechanism (12.2), the excess law (12.5), and the identification of p with LPS periodic parts (12.1).
- [cert, out of sample]: the Diamond formula at k = 5.
- [conjecture]: the Diamond formula (12.3).
- Open: the general closed form.
- Proving 12.2 requires the zero-saddle law (R2') itself, which L31 lists as unproved.

## 13. The local laws (R1'), (R2') for Ford pieces: what is proved

Setting: L29's record conventions (LAP 12). A Ford family is one with v-trace 1/q^2. Its periodic part is the LPS
Ford periodic part (12.1), and by FD-ID the record is g_pq transported by a grid symmetry plus a harmonic integer
quadratic (zero for left-line Ford circles) plus an integer affine function (R27 referee_28 FIX 2; L23 11.26). The
periodic part transports up to a constant, so Cor. B and Thm 13.1 are unaffected. The side-wall records all have U_XX = 2 (v_XX = 0) and U_YY = 1/q^2. The wall column X = 0 corresponds to a
line parallel to the x1-axis of Annals' sec. 4 frame.

**Lemma A (Ford dominance) [proved].** g_pq(x) >= p x1 x2 / q on [0,q]^2, with equality on x1 ∈ {0, q}.
*Proof.* Induction on q over Lemma 4.1's layout.
- Base q = 1: g = x1(x1-1)/2 + p x1 x2 on {0,1}^2.
- Boundary layers: g = ⌈p x1 x2 / q⌉.
- E1 = [0,q1]^2: g_{p1q1} >= p1 x1 x2 / q1 >= p x1 x2 / q, since p1/q1 > p/q (p1 q - p q1 = 1).
- E3: g_{p2q2}(x - (q1,0)) + p1 x2 >= x2 [p2 (x1 - q1)/q2 + p1]. The bracket minus p x1/q is linear in x1, equal to
  1/q at x1 = q1 and to 0 at x1 = q. E4 is symmetric.
- E2: g_{p1q1}(x - (q2,q2)) + p2(x1 + x2) - p2 q2 + 1 - p x1 x2/q is >= a bilinear function. Its corner values on
  [q2,q]^2 are q1/q, 0, 0, 0, so it is >= 0.

The identities are checked in sympy (`fordwall.py` part 1). [cert] on Lemma 4.1's implementation for all 490 Ford
circles with q <= 40 (part 2). ∎

**Corollary B (Ford minimisers) [proved].**
- The periodic part is ψ = g - Q - l·x with Q = x1^2/(2q^2) + p x1 x2/q and l = (-1/(2q), 0). l is forced by the
  rules (0,-q) and (q,q1) of Lemma 4.1, using p1 q - p q1 = 1.
- So ψ = [g - p x1 x2/q] + x1(q - x1)/(2q^2), which is >= 0, with equality exactly on x1 ∈ {0, q}.
- Hence min p is attained exactly on the lines x1 ∈ qZ (mod Λ): nmin = q, and the minimisers on any line parallel to
  the x1-axis are spaced exactly q apart. This explains LAP 12.2's nmin = q.

**Theorem 13.1 ((R1') for Ford and ladder wall pieces = wall touching) [proved, given FD-ID and integrality of the
formula].** For a Ford (or q = 1) side-wall record with wall-column function F(0, Y) (integer-valued) and envelope
E(0, Y) = F(0, Y) - p(0, Y) + min p:

    min over Z of F(0, ·)  -  min over R of E(0, ·)  =  1/8,   for every value of beta_Y.

So (R1') ⟺ min_Z F(0, ·) = 0: the piece's formula touches the zero boundary on the wall column.
*Proof.*
- On the minimiser coset Y = t0 + q n (Corollary B), F = E with leading coefficient (1/(2q^2)) q^2 = 1/2. It is
  integer-valued, so it has the form T(n + m) + k (the linear coefficient is ≡ 1/2 mod 1). Its integer minimum is k,
  and its real minimum, which equals min_R E, is k - 1/8.
- Off the coset, F > E >= k - 1/8, and F is an integer, so F >= k. ∎

[cert] `fordwall.py` part 3: 90 side-wall records × 7 shifts of beta_Y, all exactly 1/8.

**Theorem 13.2 ((R2') for Ford-ladder contacts, line form) [proved: line ⟹ zero saddle].** Let a Ford record r
(o = min p) and an exact quadratic record j (p = 0) agree along a full lattice line ℓ, i.e. U_r = U_j on ℓ ∩ Z^2.
Suppose ℓ is a minimiser line of p_r (Corollary B) and D = (quadratic+affine)_r - (quadratic+affine)_j is
nondegenerate. Then the saddle value of E_r - E_j is 0.
*Proof.*
- On ℓ, D = -min p is constant. So ℓ's direction d is D-null, and ∇D(x0)·d = 0.
- In 2D, the H_D-orthogonal complement of a null vector of an indefinite nondegenerate form is span(d). So ℓ passes
  through the critical point x_c, and D(x_c) = -min p.
- The saddle of E_r - E_j = D + min p is therefore 0. ∎

[cert] `fordline.py` (log `fordline_4800.log`): every one of the 142 Ford-ladder zero-saddle contacts at W = 4800
(q = 2..7) has such a line through a touching point. The agreement was checked at 13 consecutive points, in a D-null
direction with p ≡ min p along it.

**13.4 Diamond analogue of Corollary B [machine-proved, `diamondmin.py`, log `diamondmin.log`].**
- ψ = g_k - Q_k - l·x with l = (0, -1/2). This is L_k-periodic identically in (x, k), checked in sympy against all
  three Lemma 4.5 rules.
- min ψ = -k/(4(k+1)), attained in T_k exactly at (±1, 0), (±1, 2k) and (±k, k). z3 proves both the bound and the
  equality set, for all k >= 2, in four sign/parity cases; equality is realised in each case.
- Modulo L_k these are two classes, [(1, 0)] and [(-1, 0)], so nmin = 2.
- Diamond (R1'): **vacuous in the data.** No Diamond record lies within 30 cells of either wall at W = 4800.
  - Side-wall records need v_XX = 0, i.e. a rational null direction of A_C. For A_k this means 2k(k+1) is a square,
    a Pell equation whose solutions are k = 1 (the Ford c = 4) and then k = 8 (c = 144).
  - So a Diamond wall piece, if one exists, is c = 144 or larger. Its 1/8-constant is not determined here.

**13.5 The global step for (R1'): where it stands.**
- *Local identity [proved, elementary].* Suppose U* = F at a wall-adjacent cell (1, Y) and its three non-wall
  neighbours. Since U*(0, Y) = 0,

      F(0, Y) = Lap F(1, Y) - Lap U*(1, Y).

  So "F touches the wall" ⟺ at some owned wall-adjacent cell, Lap U* equals the pattern Laplacian of F there: no
  boundary deficit.
- *Data [cert, `walldeficit.py`, log `walldeficit_4800.log`].* All 91 side-wall records owning column-1 cells have
  F(0, Y) ∈ {0, 1} on those rows, and all of them attain 0. So the deficit is 0 or 1, and 0 occurs.
- *Minimality argument (asked).* Suppose F(0, Y) >= 1 on every owned wall-adjacent row of a record. Lowering U* by
  1 on a region R raises Lap by the number of R's outside neighbours at R's inner boundary cells, and lowers it
  outside. At the wall-adjacent cells the deficit F(0, Y) >= 1 gives exactly one unit of slack. So the natural R is
  the record's owned strip between two consecutive minimiser rows of the wall column (q apart, Corollary B).
- *The obstruction [heuristic; not checked].* Along R's other three sides, Lap U* would need slack too.
  - On a Ford piece the maximal Laplacian value is attained on the web (LPS Lemma 4.2: Lap g = 1, the maximum, on
    the tile boundaries).
  - The web crosses any strip of width q, so lowering a strip pushes the web cells on R's inner boundary over the
    bound.
  - So R must follow the web: a union of whole period tiles adjacent to the wall.
  - I have NOT checked the translation between the LPS convention (Lap g <= 1) and U*'s (L29: Lap <= 3), nor
    whether such an R stays >= L29's lower bound u_R. That is the open step.

  The argument therefore needs R to follow the web of the Ford pattern: R = a union of whole period tiles adjacent to
  the wall. Then the inner-boundary cells are interior tile cells, where Lap F ∈ {0, 1, 2} (Lemma 4.2), and lowering
  is admissible there. Whether such an R stays >= L29's proved lower bound u_R is not decided here. That is the open
  step.

**13.6 The two flagged points, settled, and the minimality argument in its correct form.**
L29's conventions (PIECES.md sec. 1): Lap U(p) = (sum of the 4 neighbours) - 4U(p), with sink = 0. U* is the least
integer function with Lap U <= 3.

- **(a) Translation [proved, given the record structure].** Every record's U-Hessian equals its v-Hessian plus
  diag(2, 0) (L31's vH = (a - 2, b, c)). So F = X^2 + V, where V is the LPS odometer g_C transported by a grid
  symmetry plus a harmonic integer quadratic (zero for left-line Ford circles) plus an integer linear part
  (FD-ID/12.1; R27 FIX 2). The harmonic quadratic has Lap = 0. Lap X^2 = 2, and the Laplacian commutes with grid symmetries and
  kills linear parts. So

      Lap F = 2 + Lap g_C <= 3,

  by Annals' Lap g_C <= 1. Every version is an admissible pattern on Z^2.
- **(b) The lower bound u_R plays no role [proved].** L29 Lemma 2: every admissible function is >= U*. A lowered
  function therefore never needs a separate check against u_R. If it is admissible, it contradicts minimality
  outright.
- **Refined undercut lemma [proved, same proof as L29 Lemma 6].** Let F be an integer function with Lap F <= 3 on Z^2.
  Every 4-connected component C of {p in grid : F(p) < U*(p)} contains a cell adjacent to a sink cell s with
  F(s) < 0.
  *Proof.* Otherwise f = F on C, U* elsewhere, satisfies Lap f <= 3:
  - on C, its neighbours outside C carry U* <= F, and the sink neighbours carry 0 <= F;
  - off C, its neighbours in C carry F < U*.

  Also f < U* on C, which contradicts minimality. ∎
- **Theorem 13.3 (wall touching, reduced to a channel condition) [proved].** Let F be a side-wall record owning at
  least one cell (U* = F there). Suppose min over the wall column of F(0, ·) >= 1. Apply the lemma to F - 1. The
  component of {F - 1 < U*} containing the record's owned cells, where F - 1 = U* - 1, must reach a sink cell s with
  F(s) <= 0, and s is not on the wall column X = 0.

  So (R1') holds for that record unless an undercut channel {F < U* + 1} runs from the record to ANOTHER part of the
  sink (the top wall Y = 0, or the far sides of the full grid) where F <= 0.
- **Where this leaves (R1').** By Theorem 13.1, (R1') ⟺ wall touching. By Theorem 13.3, wall touching ⟸ "no undercut
  channel from the record to another sink side". That is a connectivity statement about U* versus one explicit
  function. It is not proved here. It would follow, for example, from F > U* + 1 on a curve separating the record
  from the other sink sides. The strip-lowering heuristic of 13.5 is superseded: lowering by min(U*, F - 1) needs no
  region choice and no web analysis.
- **Item 2 (deficit at the wall) and Ford-Ford contacts:** not done in this pass.

**13.7 The channel condition is FALSE as stated [cert, `wallchannel.py`, log `wallchannel_4800.log`].**
- Method: full 7200 × 4800 grid at W = 4800, with U* from L1's verified identity (L29 `common29.load_identity`, exact).
  For each of the 91 wall records I took the component of {F < U* + 1} through the record's owned cells.
- 85 of 91 components reach another side of the sink at a sink cell with F <= 0:
  - right and bottom sides: 18;
  - all four sides: 50;
  - right side only: 1;
  - top side: 16.

  Examples: record 0, A = (2, 1, 0), a ladder piece; record 4, A = (2, 1/4, -1/2), Ford q = 2.
- In only 6 records does the component stay at the record's own wall. For those, Theorem 13.3 proves wall touching at
  this width.
- Reason: F is a global quadratic, and away from its domain it falls below U* + 1 on large connected regions. So
  {F < U* + 1} is not local, and Theorem 13.3's reduction is too weak as a global statement.
- **What would be needed.** A domain-restricted version: lower only inside a set B containing the record, with
  F - 1 >= U* on B's boundary off the wall. The minimal such B is exactly the component above, so for 85/91 records
  no B works with F alone.

  A proof must use several pieces at once (lower the record and adjust its neighbours), or the domain structure of
  L29's system. In L29, k_v = max over D_v of (U* - F_v) makes F_v touch U* inside its domain. That is a different
  touching from touching the sink.
- Status: (R1') ⟺ wall touching (Thm 13.1, proved). Wall touching: [cert] (13.5, 91/91). A proof is open, and the
  single-function minimality route is refuted by the data above.

**13.8 Is wall touching the minimality of k_v in L29's system? No [cert, `wallpin.py`, log `wallpin_4800.log`].**
- In L29's system with D_v = the record's owned cells, k_v = max over D_v of (U* - F_v) holds automatically: records
  are normalised so that F = U* on owned cells. So "k_v minimal" by itself carries no wall information.
- The informative test: lower record v alone by 1 (G' = U* - 1 on A = D_v). Then Lap G'(p) = e(p) + out_A(p) on A,
  where out_A counts neighbours outside A, the sink included. G' fails admissibility exactly where e + out_A >= 4.
- At W = 4800, for all 91 wall records, G' is inadmissible **even if the wall's contribution is removed** (sink
  neighbours counted as lowered): 91/91. In 90 of them there are failures off the wall column.
- So each wall record's constant is pinned by its domain boundary (its contacts with neighbouring pieces), not by
  the wall. Wall touching is an independent fact. It is not equivalent to per-piece constant minimality, and it does
  not follow from minimality of that one constant.
- Consequence for a proof: wall touching has to come from the joint structure. For example, the ladder chain's
  zero-saddle contacts (R2') together with the position of the chain's end at the wall, i.e. contact laws plus wall
  geometry, rather than from least action on one piece. Open.

**13.9 Wall touching along the contact chain: the level-indexed implication (`wallchain.py`, log `wallchain_4800.log`).**

**Lemma 13.5 (contact = wall intersection) [proved, sympy].** Let i, j be wall records (U_XX = 2 for both). Then
D = E_i - E_j has no X^2 term, so D = B X (Y - Y_c) + d(Y), with B = (U_XY)_i - (U_XY)_j,
Y_c = -(β_x,i - β_x,j)/B, and d(Y) = D(0, Y) = E_i(0, Y) - E_j(0, Y). The saddle value of D is d(Y_c). Hence:

    zero saddle (R2') of i, j  ⟺  the wall parabolas E_i(0, ·) and E_j(0, ·) meet at the cross row Y = Y_c.

**Implication (level-indexed, named hypotheses).** For consecutive wall records i = level k and j = level k+1 of a
contact chain:
- (T_k) i touches the wall: min E_i(0, ·) = -1/8 (⟺ min_Z F_i(0, ·) = 0, Thm 13.1);
- (Z_k) i and j have a zero envelope saddle;
- (M_k) the cross row Y_c is a meeting point of two parabolas with the two leading coefficients and BOTH minima
  -1/8. For equal leading coefficients (ladder-ladder, or within a Ford family) this says Y_c is the midpoint of the
  two wall vertices.

Then (T_k) + (Z_k) + (M_k) ⟹ (T_{k+1}). Conversely, (T_k) + (T_{k+1}) + (Z_k) ⟹ (M_k). [proved: Lemma 13.5 plus
elementary parabola geometry.]
- The base is (T_0) for the bottom ladder piece P_0. Its tangent cell is (-(W+1), -(c+1), T(c+1)), so (T_0) is
  L31's R1 identity at q = 1.

**Data at W = 4800.**
- 224 zero-saddle pairs among the 91 wall records. In every pair both records touch. All 42 equal-leading-coefficient
  pairs satisfy the midpoint form of (M_k).
- The zero-saddle graph on wall records has one component of 89 records plus 2 isolated ladder records. Every
  component contains a q = 1 record.

**What this does and does not prove (corrected after L31 34fc1b6, RECURSION 2.4b, `selfpin.py`).**
- Lemma 13.5 and the implication stand (proved). L31 confirms the identification on 2647/2647 level pairs. With both
  records touching, a chain zero saddle ⟺ b = b1 + (a + a1 + 1)/2 (Y side) and A = A1 + (B + B1 - 1)/2 (P side). Its
  cross point is the midpoint of the two wall contacts, i.e. (M_k).
- **(M_k) is automatic in the integer cell model** given (T_k), (T_{k+1}) and (Z_k). Lemma 13.5's converse direction
  says exactly this, so (M_k) carries no extra information there.
- **REFUTED (L31 selfpin): my earlier claim that "wall touching at level k+1 pins L31's free abscissa a_k".** At
  W = 1000, k = 4, 489 integer level pairs satisfy every wall touch and every contact. The free datum per level is the
  wall-contact abscissa itself (a for Y, B for P). For k >= 3 the rung degenerates on the mirror line B = a + 1.
- So wall touching does not pin c. What pins c is global minimality (L31 axisfill; sec. 13.11's pinning closure
  measures that object from the U* side).
- Wall touching still has to be proved, for the (C) chain of the Laplacian re-proof: (T_k) for all k, with base
  (T_0) = R1 (P_0's tangent cell) and the step (T_k) + (Z_k) + (M_k) ⟹ (T_{k+1}). Since (M_k) is not given
  independently, the step needs (T_{k+1}) from another source. This is open.

**13.10 Joint least action does not isolate the wall either [cert, `wallpin2.py`, log `wallpin2_4800.log`].** Lower
U* by 1 on the union A of the owned cells of a set of wall records, and test admissibility as in 13.8, with and without
the side wall's contribution.
- (a) Every one of the 224 zero-saddle pairs (k, k+1): inadmissible even with the side wall discounted, 224/224.
- (b) The whole 89-record contact component: still inadmissible with both the side and top walls discounted
  (9,323 failing cells).
- (c) All 91 wall records: the same (9,349 cells).
- (d) All 563 records' owned cells: the same (39,182 cells). The failures sit where A borders unowned cells: the
  residue bands, creases and small pieces that L29's segmentation leaves to free cells.
- Conclusion: no union of record domains is pinned by the wall alone. The joint least-action route to (M_k) fails as
  posed. Lowering is always blocked first at the boundary with the free (residue/crease) cells between pieces.

  A least-action proof of (M_k) would therefore have to lower the free cells along with the records, i.e. work with
  L29's full system (versions plus free cells). The wall is then the only remaining sink contact, but the free cells
  carry no formula, so the argument is no longer about the contact laws.
- **The 2 isolated wall records.**
  - #1: A = (2, 0, 0), β = (-4801, 0), 784,801 cells, rows 3272-3599. This is the band piece U* = X(X - L) of the
    half-strip, v = 0, and it is not a ladder level. It touches the wall identically: F(0, Y) = 0 for all Y. In the data it
    has no zero envelope saddle with any wall record. I did not analyse why: its transition to P_0 is the band
    boundary row c, not a saddle contact. So it is a separate base case.
  - #470: A = (2, 1, -5), the ladder level P_5. It is small (608 cells, rows 80-106, X <= 51), near the top-left
    corner. Its neighbours P_4 and P_6 near the corner are absent from the records: L29's segmentation keeps only
    seeds >= 40 cells and periods <= 12. So it is isolated by missing data, not by a different mechanism. It touches
    the wall (13.5's 91/91), as R1 predicts for a ladder piece.

**13.11 The pinning closure: global, in cells and in pieces [cert, `pinclosure.py`, logs `pinclosure_3001.log`,
`pinclosure_4800.log`].**
- Definition: start from A0 = the owned cells of a ladder contact pair (P_k, P_{k+1}). Repeatedly add every outside
  grid neighbour (free cells and other records alike) of every cell p ∈ A with e(p) + out_A(p) >= 4. Stop when the
  only failures left are at sink cells.

  This is the smallest set, grown outward from the pair, whose joint lowering is blocked only by the wall. It is the
  global-minimality object, seen from U*'s side.
- Results:

| W | pair | abs. A0 | abs. A_final | of quarter | free cells absorbed | records touched / total | pieces (distinct Hessians) in data | final failures (top / side wall) |
|---|---|---|---|---|---|---|---|---|
| 3001 | P0-P1 | 665,958 | 2,364,942 | 70.0% | 578,108 | 251 / 315 | 219 | 495 / 309 |
| 3001 | P3-P4 | 2,702 | 3,354,539 | 99.3% | 811,459 | 313 / 315 | 219 | 503 / 609 |
| 4800 | P0-P1 | 1,413,195 | 7,793,666 | 90.2% | 1,834,127 | 561 / 563 | 370 | 781 / 948 |
| 4800 | P1-P2 | 153,364 | 8,568,114 | 99.2% | 1,838,301 | 561 / 563 | 370 | 792 / 910 |

  All 4800 ladder pairs, in `pinclosure_4800.log`: P0-P1 90.2%, P1-P2 99.2%, P2-P3 99.1%, P3-P4 99.3%, P4-P5 99.2% of the quarter.
  Each touches 561/563 records. W = 600 is not run: its records are system output, not
  true patches.
- **Diameter.** The closure spans the whole quarter (bbox = full quarter) at both widths. That is far above L31's
  lower bound of about W/7 from the wrong-candidate side.
- **Pieces.** The closure touches essentially every record: 99% at 4800 and 99.4% at 3001 for the deeper pair.
  Records grow 315 → 563 (distinct Hessians 219 → 370) as W goes 3001 → 4800 (ratio 1.6). So at piece level the
  closure is not O(log W). It is all pieces, and their number grows roughly linearly in W at these widths.
- **Reading.** Within this definition (growth by failing cells), the least-action pin of a single ladder contact is
  global in cells AND in pieces. This supports L31's picture that c-fixing is non-local.

  Caveat: this closure is one particular saturation. A cleverer certificate, e.g. lowering by a non-constant amount
  or using the contact laws to skip whole pieces, could be smaller. So "Θ(W^2) cells and Θ(#pieces)" is an upper
  description of THIS certificate. It is not a lower bound on every certificate.

**13.12 Wall touching (T_k) for all levels: the two proof routes, and the certified statement.**
- **Route (1), Y-side plus mirror.** The top-wall pieces Y_k satisfy the same tangency law, with U_XX = 1 and leading
  coefficient 1/2 on the row Y = 0. Theorem 13.1's argument applies verbatim with the roles of X and Y exchanged, so
  top-wall touching ⟺ min over X of F(X, 0) = 0.

  But top-wall touching has exactly the same status as side-wall touching: equivalent to the envelope law, and [cert],
  not proved. The mirror relation P_k ↔ Y_k (L31: A1 = b1, B1 = a1 + 1 on mirror levels) transfers touching from one
  side to the other. It does not create touching. So route (1) moves the problem to the other wall without solving it.
- **Route (2), "raise" versus "lower".** U* is the LEAST admissible function. Raising U* on a set never contradicts
  minimality: a larger admissible function is allowed. So only "lower" can give a contradiction, and lowering a record
  (13.8), a contact pair or chain (13.10), or the saturation closure (13.11) is always blocked first away from the
  wall.

  Data on the owned wall-adjacent cells (W = 4800): the triples (Lap F(1,Y), e(1,Y), F(0,Y)) take only the values
  (0,0,0), (2,2,0), (3,3,0), (2,0,1), (3,0,1), (3,2,1). Every record contains a row with F(0, Y) = 0. In the
  (3,3,0) rows, that is the deficit identity Lap F = e at a web cell (Lap g = 1).

  So route (2) gives no contradiction. A proof would need to show that some owned wall-adjacent cell is a web cell of
  the pattern with e = 3 there. That is a statement about where the identity's value-3 cells on the boundary column
  fall relative to the Ford web. Open.
- **Route (3), the certified statement [cert, `tcheck.py`, log `tcheck.log`].** On L29's true-patch records:

| W | side wall: records owning column-1 cells, all touching | top wall: records owning row-1 cells, all touching | ladder levels present |
|---|---|---|---|
| 3001 | 41 / 41 | 24 / 24 | side 0, 1, 3, 4; top 0, 1, 2, 3, 5 |
| 4800 | 91 / 91 | 39 / 39 | side 0-5; top 0-5 |

  No miss at either width or on either wall. W = 600 and 1000 are covered on the ladder by L31's tables (R1:
  1446/1477 widths for P0's tangent cell; the exceptions are where P0 carries the defect line, sec. 2.3 (C')).
- **What remains, precisely.** (T_k) for all k and all W. Equivalently (Thm 13.1): each wall record's integer
  wall-column minimum is 0. Equivalently (deficit identity): some owned wall-adjacent cell has Lap F = e there. The
  base (T_0) is L31's R1 for P_0's tangent cell (an identity, given the tangent cell). The step is not implied by the
  contact laws (13.9, corrected) and is not reachable by single-piece or joint lowering (13.8, 13.10).

**13.13 (T_k) parked (orchestrator), in its sharpest form.**
- If U* = F at a wall-adjacent cell (1, Y) and its three interior neighbours, then F(0, Y) = Lap F(1, Y) - e(1, Y).
  So wall touching ⟺ some owned wall-adjacent cell has e(1, Y) = Lap F(1, Y).
- The open input: where the identity's value-3 cells on the boundary column fall relative to the Ford web.
- [cert] at 3001 and 4800, both walls (13.12); at 600 and 1000 via L31's R1 tables.
- (T_k) belongs to the c(W) theory, not to the main proof of Lemma 10.3.

**What is NOT proved.**
- That the pieces of the least solution U* do touch the wall (min_Z F(0, ·) = 0), and that Ford-ladder contacts are
  line agreements. These are statements about U* globally (least admissible function, Lap <= 3). The local laws are
  now reduced to them, but not derived from them.
- Ford-Ford contacts: Theorem 13.2's argument needs p_r - p_j constant on a common line. Two Ford pieces' minimiser
  lines are parallel only if their line directions agree. Not done.
- Non-Ford families: there the excess law (12.5) replaces the line. A proof would need the analogue of Corollary B,
  i.e. the minimiser pair of p for Diamond and generic circles. For Diamonds this is computable from Lemma 4.5 (the
  natural next step); for generic circles it needs the recursive odometer.

## 14. (R1-base) (L21 JC.md 2.35): step 1, how tight it is

**Statement (L21 JC.md 2.35).** For every generic C and every (x, {s1, s2}) ∈ Ω(C): x ∉ 𝒜(C) ∪ J_u(C). L21's
r1_check shows the stronger x ∉ J_u'(C) for EVERY direction u'. That is (F1-base): x is interior to an edge U|V of the
C_i-level tiling of A's world.

**Probe [cert, `r1probe.py` (a copy of L21 r1_check.py at ae0587d with a marked PROBE block), log `r1probe_600.log`].**
Boundary-path distance from x to the nearest two joints of its own direction. Counts by (d1, d2) over all c <= 600
states (base, lvl 0, and intermediate):

| (d1, d2) | (1,1) | (1,2) | (1,3) | (1,4) | (1,5) | (1,6) | (1,7) | (2,3) | (2,4) | (2,5) | (2,6) | (3,4) | (3,5) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| count | 712 | 872 | 200 | 200 | 24 | 48 | 24 | 144 | 8 | 16 | 8 | 16 | 16 |

- **(R1-base) has no slack.** In 2,152 of 2,288 states (94%), x is ONE boundary step from a joint of its own string.
  In 712 states x is the midpoint of a U|V edge of length 2.
- So any proof must be exact at vertex level. An estimate, or a centroid-level identity (the engines' level), cannot
  give it: a single unit shift would put x on a joint.
- **What this suggests for a proof.** Along ∂A, x is where A's X-level neighbour changes from B to C. The nearest
  joint is the adjacent vertex on one side. A proof would identify that adjacent joint as an X-level vertex (for
  example the end of the A|B or A|C contact) and show it is offset from x by exactly the unit step that the
  Def. 7.1 placements force.

  That needs vertex-level Def. 7.1 data, which L27's DDU has only along one-parameter chains. Not done.
- **Status.** (R1-base) [cert to 600, L21], sharp (no slack). No proof yet. Step 2, identifying the adjacent joint as
  a named X-level vertex, is the next concrete item.

### 14.1 Step 2: the adjacent joint, as a parent-level vertex (`r1probe.py`, logs `r1step2_300.log`, `r1step2_600.log`)
**Setup.**
- For every generic state, take each own-direction joint j at boundary distance 1 from x. Map it to the
  parent-level tiling that produced the state:
  - X's level-1 tiling, for base states;
  - the C_i string tiling, for states reached by a generic step. Its tiles are the ct_tile_at footprints along
    the string and one lattice step off it.
- Classify j by the owners of its 4 squares. N is the tile across the unit edge x–j from A, so the edge x–j lies on
  the A|N contact.
- The r1_check output is unchanged by the added block. VAL, cell for cell, against L21's data: 2,288 generic states,
  x ∉ 𝒜 ∪ J_u in all of them. Also x ∉ J_u' for every direction u'.

**Coverage at 600.**
- 1,832 states are base (lvl 0). 456 are reached by generic steps: 368 at lvl 1, 72 at lvl 2, 16 at lvl 3.
- 2,080 states have at least one distance-1 joint (1,368 have one, 712 have two). 208 have none (d1 >= 2). In total
  that is 2,792 joints.

**Result [cert to 600; at 300 on 528 states].**
- *Correction to eeb18e6.* The first version classified each square at j by a single owner, and filed a square
  claimed by two level-1 subtiles under a separate owner "overlap". That misfiled 336 twin-overlap joints as END
  and produced the false claim "A always owns exactly 1 of the 4 squares at j". The classifier now works on
  footprints, keeping overlaps (r1probe.py STEP 2 block, "fixed after eeb18e6"). The counts below are the corrected
  ones.
- Every distance-1 joint is one of three types:

| type | at j (X level) | T_A at j | 300 | 600 |
|---|---|---|---|---|
| (E) END of the A|N contact | ≥ 3 tiles meet: A, N and a third | convex corner (1 square) | 328 | 1,168 |
| (K) corner of the A|N contact | only A and N; N wraps A's corner (A, N, N, N) | convex corner | 296 | 1,288 |
| (O) twin overlap | only A and N = 1±, 1∓; they overlap on 2 of the 4 squares | reflex corner (3 squares) | 128 | 336 |

- No other configuration occurs: no straight point of T_A, no pinch, no "outside" square, and no overlap except the
  1+/1− twin overlap of (O).
- In (E) and (K), x = j − d is the straight boundary point of T_A one unit before the convex corner j. Here d is the
  unit vector along the A|N edge, pointing from x to j. In (O), x is straight and j is a reflex corner of T_A.
- **Why (K) and (O) must be treated apart from (E).** An argument per label triple (A, B, C) that places "the end of
  the A|B or A|C contact" via the Def. 7.1 placement of the third tile covers only (E).
  - In (K), no third tile is at j. The vertex is a corner of A's own outline that N wraps around, so its position is
    fixed by T_A's shape, not by any placement in X.
  - In (O), no third tile is at j either, and j is a vertex of the A∩N overlap region: a seam end of A's own level-1
    tiling (14.2).
  - (K) is the type my first "other" bucket missed. (O) was hidden inside (E) by the classifier bug.
- Per label pair (A, N) at 600, for (E) and (K): as in the first version of this table, except that (O) is now split
  out of the (1±, 1∓) END counts. The full keyed counts are in the log (STEP2 TRIPLE lines). Every non-END instance
  is listed as a NONEND line.

**[cert] (R1-base) is not intrinsic to T_C. Intrinsic reformulations, tested and refuted (`jcorner.py`, logs `jcorner_300.log`, `jcorner_600.log`).**
- Joints are not only corners of T_C. Over the 840 generic circles to 600:
  - J_u points are convex corners in 17,560 cases, straight boundary points in 14,496, and reflex corners in 10,840;
  - arc ends: 3,360 convex, 1,680 straight.
- "A straight boundary point next to a convex-corner joint is not a joint" is false: 5,536 counterexamples at 600.
- "A straight two-tile point w is not in J_{k(w)}" is false: 11,136 counterexamples.
- So (R1-base) is **not** a property of T_C alone. Which straight points x get is X-level information. A proof must
  carry the junction's position relative to A's corner, and the facts above only say that this position is one unit
  from a corner of T_A (convex in (E) and (K), reflex in (O)).

**Can L23's ratio-cell method (REPORT 11.14) supply vertex-level data for generic C? Assessment: not directly.**
- The method needs every coordinate to be a homogeneous linear form in a fixed, finite set of parameters, with the
  objects being finite unions of rectangles. Then the order type is constant on the cells of a finite arrangement.
  - At Ford this holds with 2 parameters (q1, q2): one ratio, 5 breakpoints, 11 cells.
- For generic C:
  - (i) The placements of A, B, C in X (Def. 7.1, Prop. 5.4 vectors) are affine in the parent data. That is about
    3 projective parameters, not 1, so the cells form a 2-dimensional arrangement. That is still finite, so this part
    is in reach.
  - (ii) The joint j is a corner of T_A, and T_A's boundary is not a bounded union of rectangles. Its corners come
    from A's own recursive decomposition, whose complexity grows with depth. So the method cannot place j relative to
    x without an inductive input.
- What would make it work: an induction in which the germ of ∂T_A near each placement-determined junction point is
  one of finitely many types, with its corner offset given by forms in the parent data. The data above is the base
  of that: the offset is always exactly one unit, to a corner of T_A.
  - Proposed step 3, cheap: for each (E)/(K) instance, identify j inside A's own level-1 tiling (which subtile of A
    owns A's square at j, and whether j is a seam end there). If that is again a finite type list, the induction
    has a shape.
- Status: (R1-base) [cert to 600]. Step 2 [cert to 600]: three types (E), (K), (O), as corrected above. No proof
  yet.

### 14.2 Step 3: the joint inside A's own level-1 tiling (`r1probe.py` STEP 3 block, same logs; `jcorner.py` GERM lines)
**Data [cert to 600, all 2,792 distance-1 joints; 0 irregular].**
- **(E) and (K), 2,456 joints.**
  - The level-1 subtile S of A owning A's square at j also owns both of A's squares at x.
  - Neither j nor x is a seam end of A's level-1 tiling.
  - The boundary distance from j to the nearest seam end beyond j varies from 1 to more than 12, and so does the
    distance from x. Example pairs (j, x): (1,2) 736, (2,3) 464, (3,4) 344, (5,6) 208. These distances are not bounded
    by a type.
- **(O), 336 joints.**
  - j is a seam end of A's level-1 tiling: distance 0 in all 336.
  - A's three squares at j lie in two subtiles: 1± together with 2∓ or 3∓.
  - x's two squares lie in one of those two subtiles, S. **S owns exactly one of A's squares at j** (336/336). By
    label of S: 1±: 52 each; 2±, 3±: 58 each.

**Germ.** Write G(T; x, j) for: x and j are adjacent boundary vertices of T, x is a straight boundary point (T owns 2
adjacent squares at x), and j is a convex corner of T (T owns 1 square at j).
- (D1) *Descent.* If G(T; x, j) holds and one level-1 subtile S of T owns T's square at j and both of T's squares at
  x, then G(T_S; x − t_S, j − t_S) holds.
  - [proved] T_S ⊂ T, so S owns at most T's squares at j, which is 1. S owns both of x's T-squares, which are
    adjacent. And x, j stay adjacent.
- (D2) *(O) reduces to G after one step.* In (O), S owns exactly 1 of A's squares at j [cert]. So G(T_S; x − t_S,
  j − t_S) holds [proved from the cert by the same argument].
- **So the germ list is finite: one germ G, plus the one-step reduction (O) → G.** (R16 FIX, referee_17 sec. 15.)
  D1 applies only when the descent tile is a level-1 subtile owning j's square as well as x's squares. At base level
  this is [cert] (step 3 data). Below base level, the (P) descent tile is ct_predict's C_i string tile. That it also
  owns j's square is **not argued and not certified here**, so "G persists along the whole (P) descent" is withdrawn.
  Only the base-level step is claimed.

**The lemma the induction would need, stated before encoding.**
- **Lemma (R1-G), proposed.** Let C be generic, (x, {s1, s2}) ∈ Ω(C), u the own direction at x, and j ∈ J_u(C)
  at boundary distance 1 from x. Then:
  - (a) [cert, types (E)/(K)/(O)] G(T_C; x, j) holds, or the (O) configuration holds and G holds in x's subtile;
  - (b) j − x = d, the unit vector along the A|N contact, with N given in X by Def. 7.1;
  - (c) x ∉ J_u(C).
- (c) is (R1-base) itself, so (R1-G) is only useful if (c) follows from (a), (b) and finitely many forms. **It does
  not follow from the germ data. [cert, `jcorner.py` GERM lines]:**
  - At 600, look at straight neighbours w of a convex-corner joint c ∈ J_{k(w)} with neither point a seam end and
    both in one subtile, the exact Ω-germ of (E)/(K).
  - w ∈ J_{k(w)} in **3,920 of 15,216** cases (1,056 of 4,152 at 300).
  - So (c) is **not decidable from level-1 intrinsic data** (T_C, its level-1 tiling, the germ). R16's level-2
    refinement (referee_17 sec. 15) does not separate the cases either, so it is not decidable from level-2 intrinsic
    data. X-level data (x is where X's neighbour along ∂A changes from B to C, invisible in A's own world because of
    W2) is the **natural candidate**, not an established requirement. (Wording fixed per R16.)
- **On forms for corner offsets.** The offset j − x is always the unit d (14.1), so it needs no forms. What needs
  forms is the position of x itself: the B|C junction on ∂A. That position is affine in the Def. 7.1 placements of
  B and C relative to A. L23's annals_r2_sym.py placements (read-only) would supply it.
  - But matching it against J_u(C) requires J_u(C) as forms in the same parameters. J_u(C) comes from C_i string
    footprints, which are recursive tiles, not finite unions of rectangles. **This is the point where the ratio-cell
    approach would need an infinite family. So the inductive statement is not of finite type in the sense asked.** I
    stop here as instructed.
- **Finite / not finite, plainly.**
  - The germ list is finite (G, plus (O) → G).
  - A finite-type lemma that decides x ∉ J_u(C) is refuted at the germ level (3,920 counterexamples to the intrinsic
    version).
  - A version carrying X-level placement data needs J_u(C) at vertex level for generic C, which no finite form list
    supplies.

### 14.3 (B-F, c4 > 0): the Ford instance of (R1-base) (L21 JC.md 2.44). Routes assessed (`c4sides.py`, `c4line.py`, logs at 300 and 600)
**Setting.**
- X is generic with c4(X) > 0. A is a Ford level-1 piece of X in slot 2/3, a q × q block.
- Y is the older of X's other two parents; pred is the newer one.
- A side of A is *line-facing* if its outward neighbour in A's world is the line translate (axis vector of length
  q, the ±v30 of L23 11.14). Selection and roles are as in L21 c4p_series.py (logic copied read-only).

**Side table [cert to 600: 1,200 Ford slot-2/3 pieces, 4,800 sides; 408 pieces at 300].** Walk each side of A and
record the owners of the outside squares (X-level pieces, or "out" when outside T_X).
- **Every A has exactly one line-facing side entirely on ∂T_X (out).** 1,200/1,200.
- **No non-line side ever has a change between two X-pieces at an interior vertex.** 0 of 2,400 sides. Each
  non-line side is all out, all one piece, or out plus one piece.
- The other line-facing side has 0 or 1 piece changes. The 808 changes are exactly L21's 808 junctions.
- Only 5 side patterns occur (counts at 600; roles of the pieces across each side):

| pattern | line-facing sides | non-line sides | count |
|---|---|---|---|
| P1 | {Y, pred}, out | {Y, out}, {pred, out} | 176 |
| P2 | {Y, pred}, out | pred, out | 248 |
| P3 | {Y}, out | pred, out | 144 |
| P4 | {pred}, out | {Y, out}, {pred, out} | 384 |
| P5 | {pred}, out | Y, out | 248 |

  ({pred} can be two different pred-pieces: X has two level-1 pieces per parent.)

**Reduction [proved].**
- A is a q-block. So a vertex where A owns exactly two squares is an interior vertex of one side of A.
- It is a k = 3 junction with A as the two-square owner iff its two outside squares lie in T_X and belong to two
  different X-pieces, that is, iff the owner sequence along that side changes there.
- Hence **(B-F, c4 > 0) ⟺ (S'): no interior vertex of a non-line side of A has its two outside squares in two
  different single-owned pieces of X.** (R16 FIX, referee_17 sec. 16.) A junction needs all four squares single-owned.
- (S): *no non-line side of A meets two different pieces of X.* (S) ⟹ (S') [proved], but not conversely: a side
  reading P, out, Q, or a change through a T1± overlap square, violates (S) without being a junction.
- (S) itself is [cert]: 0 of 2,400 non-line sides at 600. The z3 target is (S'), since that is what (B-F) needs;
  (S) is encoded only if it costs nothing extra.

**What sits across x [cert to 600, `c4line.py`].** For each of the 808 junctions, take the depth-2 tile (inside the
X-piece) owning each outside square.
- It is never the line translate of A from A's world. So **X's tiling does not agree with A's world across x**: no
  world argument works.
- On the pred side, in 632/808, the tile is an A-copy at (line vector + e). e is a unit-axis multiple along the side,
  |e| ∈ {1, …, 6}: an A-copy shifted along the side.
- On the other side the tile is a Y-copy, a unit, or one of Y's parents.
- Only A-copies and Y-copies (and Y's parents) occur across x. The chain predecessor's own predecessor never does.
- **Generic tiles across x: in exactly the 144 junctions with Y generic; never when Y is U, F or D (664).**

**Route (a), direct placement. Assessment.**
- (S) is a statement about where contact paths end along ∂A.
  - The cyclic order of contacts around A is combinatorial (the 5 patterns).
  - The position of the one piece change, which L21's table puts at A's own seam ends (offset q1 or q2 on a
    line-facing side), is metric.
- **Y ∈ {U, F, D}: plausibly finite type.** Everything across x is an explicit block or Diamond. Its placement is
  given by Def. 7.1 forms in (A's q1, q2; Y's data; the chain index k on {A, Y}), via L23 annals_r2_sym.py, read-only.
  L21 found x constant along each chain (376/376).
  - So an fcz3-style z3 statement over (q1, q2, Y-parameters, k) is in reach, provided the placements are linear in
    k along the chain. That is not yet checked; it is the first thing to verify.
  - Covers 664/808.
- **Y generic: not finite type by this route.** Across x there is a generic Y-copy, so the transition point is a
  corner of a recursive tile: the same vertex-level gap as general (R1-base) (14.2). 144/808.
- **L21's heuristic (Lemma 5.1 square-root direction map: L-adjacent gaps go to line-facing sides) does not reach
  vertex level.** Pieces in the L-adjacent gaps touch A along line-facing sides AND along non-line sides (patterns P1,
  P4: Y and pred both touch non-line sides). So a direction or sector bound cannot separate line from non-line sides.
  What (S) needs is "at most one piece per non-line side", a contact-count statement. The heuristic is not refuted,
  but it does not decide (S).

**Route (b), along the trace. Assessment.**
- Carrying "where X's neighbour along ∂A changes" through L23's (R2) successor-face step would avoid describing J_u
  directly. But that change point is a k = 3 vertex of X's web, so the property to carry is (R1-base)(c) itself, and
  (R2) is proved for 2,228/6,560 rows.
- For c4 > 0 Ford A there is a cheaper chain to induct along: the Apollonian chain on {A, Y}, along which the
  junction is constant [cert, L21]. That is route (a) with k as a parameter, not (b).

**Choice: route (a), for Y ∈ {U, F, D} only.**
- Finite-type statement to prove: (S) for X on the chain on {A, Y}, with Y ∈ {U, F, D}. Parameters: q1, q2 (A),
  Y's Farey/Diamond data, k.
- First step: check that the Def. 7.1 placements of the pieces across A's sides are affine in k along the chain.
- Y generic (144/808): **no finite-type statement by either route**. Stop there, as instructed.

### 14.4 (B-F, c4 > 0) continued: affinity along {A, Y} chains, the (S) statement for z3, and the (R2) traces of the Y-generic junctions
**(i) Affinity in k [cert to 600; `c4chain.py`, logs `c4chain_300.log`, `c4chain_600.log`].**
- Chains on {A, Y} with ≥ 3 members: 24 at 300, 56 at 600 (Y types U, F, D; no Y-generic chain reaches 3 members by
  600).
- Along each chain, the following are **affine in k**, checked by second differences over every 3 consecutive members:
  - the lattice vectors u (q.nb) of the A, Y and pred slots, both signs;
  - every level-1 piece's doubled centroid offset 2t_P − D_X;
  - every piece's offset t_P − t_A from both A pieces.

  The count is 0 non-affine features out of 1,344 at 600 (each chain × 4 feature families × pieces).
- All X_k frames agree with A's canonical frame up to translation (A's piece is the canonical A tile translated), so
  the comparison is frame-consistent.
- Why it should be true (sketch, not checked): along an Apollonian chain on two fixed circles the curvature satisfies
  c_{k+1} − 2c_k + c_{k−1} = 2(c_A + c_Y), so it is quadratic in k. The Prop. 5.4 vectors are Lemma 5.1 square roots
  of quadratic tangency data, which suggests they are affine in k. annals_r2_sym.py's placements are linear in the
  Prop. 5.4 vectors, so all Def. 7.1 placements would be affine in k. Status: [cert]; the sketch needs the square
  root to be exact (a perfect square in k), which I have not shown.

**(ii) The fcz3-style statement of (S), for Y ∈ {U, F, D}. Stated, not yet encoded.**
- *Parameters.*
  - A: Ford, Farey parents q1 > q2 ≥ 1, q = q1 + q2. Canonical frame of L23 11.14: F = [0,q)², line translates
    F ± (q, 0).
  - Y: unit; or Ford (q_Y, with its Farey data); or Diamond (its k_Y).
  - Chain index k ≥ 1.
- *Placements.* Every piece P of X_k sits at t_P − t_A = α_P + k β_P, where α_P and β_P are integer linear forms in
  (q1, q2, Y-data), read off from annals_r2_sym.py's Def. 7.1 identities and Prop. 5.4 along the chain. To be
  derived symbolically; currently [cert] affine numerically.
- *Shapes near A.* The A± and Y± pieces are explicit: blocks, a Lemma 4.5 Diamond, or units. The two pred pieces are
  copies of T_{X_{k−1}}, which is NOT explicit. So the statement needs an invariant carried along the chain:
  - **(I_k)** Every square of T_{X_k} \ A that is edge-adjacent to A is covered by an explicit depth-≤ d copy of A or
    of Y (or of one of Y's parents), at a position α + kβ.
  - c4line [cert] confirms (I_k) at the two squares across each junction x (A-copies shifted by e, Y-copies, Y's
    parents). Along whole sides it is **untested**; that is the next check.
- *Claim (S'_k)* (the z3 target; (S_k), the stronger form, only if free). Let N = (0, q) and S = (0, −1) be the non-line outward directions. For each of A's two non-line
  sides, the outside squares across it meet at most one level-1 piece of X_k.
- *z3 form.* Given (I_k) with explicit (α, β) forms, (S_k) is a universally quantified statement over integers
  (q1 > q2 ≥ 1, Y-data, k ≥ 1, side position 0 ≤ i < q): the two pieces covering consecutive side squares i, i + 1
  are equal, or one of them is "out". This is linear integer arithmetic once the shapes are explicit, as in fcz3.
- *Induction.* (I_{k−1}) together with the Def. 7.1 placement of pred inside X_k gives (I_k). The base is k = 1,
  with X_0 explicit (base pred types U/F/D in c4p_series).
- **Open inputs:** the symbolic (α, β) and (I_k) along whole sides. Both are finite-type checks.

**(iii) (R2) traces behind the Y-generic junctions [cert to 600; `c4r2trace.py`, logs `c4r2trace_300.log`,
`c4r2trace_600.log`].**
- `c4r2trace.py` is a copy of L27 dgg_chain.py at 8870f90 with two changes:
  - the inL condition on the overlap-adjacent T1+ match (L23 M51 fix);
  - start faces = the junction faces of c4 > 0 circles whose two-square member is a Ford A in slot 2/3.

  It uses L23's annals_succ/annals_odo at 8870f90, read-only.
- L23's enumeration has both orientations (Annals and mirror). The counts are exactly twice the per-orientation ones:
  - Y generic: 288 = 2 × 144;
  - Y ∈ {U, F, D}: 1,328 = 2 × 664.
- **Every one of the 288 Y-generic chains uses only canonical-proved rows (T5 and odd-s T4). None is overlap-adjacent
  and none is even-s T4.** Chain lengths are 2 (176), 3 (96) and 4 (16). Terminals: Ford 160, Diamond 128.
- The control (Y ∈ {U, F, D}): all 1,328 are one step, odd-s T4, ending at a Ford (1,264) or Diamond (64) terminal.
- *Scope of the rows used.* 416 non-terminal steps over the 288 Y-generic chains:
  - 24 at an Annals-orientation Q with no unit parent: [proved] scope at 8870f90;
  - 24 at a mirror Q with no unit parent;
  - 368 at a Q with a unit parent (184 Annals, 184 mirror).

  Per the scope statement at 8870f90 (L23 M55), the last two groups are proved mod P4 (cert 600). L23 M56 (723ff41,
  not in 8870f90) claims P1–P4 at mirror and one-unit-parent Q as proved; I have not checked that.
- **So route (b) for the 144 Y-generic junctions is unblocked, conditional on P4 at mirror/unit-parent Q:** the (R2)
  traces they need pass only through proved row families (T5, odd-s T4).
  - What remains for (b) is to state the X-level datum carried along the trace and check that the (R2) step preserves
    it. Not done.

### 14.5 (B-F, c4 > 0): AFF along {A, Y} chains [proved]; (I_k) along whole sides [cert]; P4 status
**AFF for {A, Y} chains [proved].** This is the argument of L23 REPORT 10.12 (AFF) and L27 W2.md, made directly from
the enumeration recursion, with no square roots.
- In L23's annals_odo.enumerate_quads, the circle N = soddy(A0, C0, A1, A2) is created exactly once. It is the child
  of the quadruple (C0; A0, A1, A2) rotated so that A0 is the replaced parent. Then N.P = (C0, A1, A2) and
  - v(N) = (v21 − i v32, v32, v13 + i v32),
  - a(N) = (a21 + i a32, a32, a13 − i a32),

  with (v21, v32, v13), (a21, a32, a13) the rotated data of C0 (Prop. 5.4 successor; Lemma 5.1(b)).
- Take a chain X_0, X_1, X_2, … on {A, Y}: X_{k+1} has parents X_k, A, Y. X_{k+1} is the child of X_k that replaces
  X_{k−1}. The rotation used is the identity exactly when X_k.P[0] = X_{k−1}.
  - **(R16 FIX, referee_17 sec. 18.)** The first version claimed this for k ≥ 1. That is false at k = 1: X_1.P[0] is
    A or Y whenever X_0 is not X_1's youngest parent (R16: 156 of 272 chains at 600).
  - For k ≥ 2, X_k is created as the child of X_{k−1} replacing X_{k−2}, so X_k.P = (X_{k−1}, A', Y'), and every
    later step uses the identity rotation (R16: 236/236).
  - So: **AFF holds for k ≥ 2 with base X_2, and for k ≥ 1 when X_0 is younger than A and Y.** In the (S') z3
    statement, k = 1 is a separate finite case in the other chains.
- Hence v32 = v(Y', A') and a32 are constant along the chain, and
  - v21(k) = v21(2) − (k − 2) i v32 and v13(k) = v13(2) + (k − 2) i v32;
  - a21(k) = a21(2) + (k − 2) i a32 and a13(k) = a13(2) − (k − 2) i a32

  (for k ≥ 2; base X_1 when X_0 is younger than A and Y).

  These are exactly affine in k, by induction.
- vi0 (annals_odo.vi0) is linear in v. Def. 7.1's piece placements (cent(T_i^±) − cent(T0) = ±(v − iv)/2, and the
  identities of annals_r2_sym.py) are linear in the vi0. So **every piece placement is affine in k, for all k ≥ 1**.
- All quantities live in the one global frame of the enumeration. That is why c4chain found every X_k frame equal to
  A's up to translation.
- This replaces the square-root sketch of 14.4 (i). c4chain [cert] is consistent with it.
- Control (`c4aff.py`, `c4aff_600.log`, rerun after R16 to include the chain start), over (X, A) pairs at 600 with a
  chain pred, pred = X.P[0] in all 600 cases:
  - pred past the chain start (pred.P[0] ∉ {A, Y}): the identity-rotation step holds exactly in 352/352;
  - pred = chain start (pred.P[0] ∈ {A, Y}): it fails in 248/248.

  This agrees with R16's count by chains (156 non-identity first steps).
- *Symbolic (α, β).* With v(2) the X_2 data: α_P = (placement at k = 2) and β_P = (linear form in i·v32, i·a32 from
  Def. 7.1). Explicit per piece; they are not yet expressed in (q1, q2, Y-data). That last translation is the open
  part.

**(I_k) along whole sides [cert to 600; `c4ik.py`, logs `c4ik_300.log`, `c4ik_600.log`].**
- Take every square of T_X \ A edge-adjacent to A, over all 1,200 Ford slot-2/3 pieces in c4 > 0 X. Descend from its
  X-level piece through level-1 subtiles while the tile is generic, until the owning tile is explicit
  (unit/Ford/Diamond).
- Owners are unique at every step: 0 failures.
- **Y ∈ {U, F, D}: depth ≤ 2 always.** The terminal tile is a copy of A (2,832), a copy of Y (3,960), or the explicit
  pred itself (24). Nothing else occurs.
  - So the pred pieces' own pred-copies (the copies of X_{k−2}) never touch A, and every square next to A lies in an
    explicit A- or Y-copy at depth ≤ 2, placed affinely in k by AFF.
  - Counts by depth: 1 (2,008), 2 (4,808).
- **Y generic: depth 2 to 5**, with terminals A (480), parents of Y (768), parents of A (64), other F/D (96). The
  depth is not uniformly bounded by this data. This is consistent with route (b) being the right tool there.

**What (S) needs now, for z3 (Y ∈ {U, F, D}).**
- (1) Explicit shapes: A-copies are q-blocks; Y-copies are unit, block or odd-L1 Diamond. Both are known.
- (2) Placements α + kβ, from AFF.
- (3) **(EXCL)**: the X_{k−2}-copies at depth 2 avoid the 1-neighbourhood of A. They are generic, so this needs a
  coarse containment bound for T_{X_{k−2}} (for example a box or L1 ball about its centroid, affine in k), proved
  along the chain by the same AFF induction.
- With (1)–(3), (S_k) and (I_k) become linear integer arithmetic over (v(1), a(1), v32, a32, k, side position), as in
  fcz3. (3) is the one new lemma.

**P4 status (for 14.4 (iii)).** The 368 unit-parent and 24 mirror non-terminal steps rely on P4 at those Q. L23
REPORT 11.20 (M56, 723ff41) claims P4 at mirror and unit-parent Q. R15 passed it on a first read, and R20 is
refereeing it in full. Cited with that status: route (b)'s trace rows are covered once R20 confirms.

### 14.6 (EXCL): data, and why it is the real obstacle for route (a) (`c4excl.py`, `c4ik.py` OUT lines; logs at 300 and 600)
**(EXCL) itself [cert to 600].**
- Setting: Y ∈ {U, F, D}. For every W-copy inside an X-level pred piece (pred's level-1 subtiles whose circle is not
  A and not Y, i.e. copies of the chain's X_{k−2}), take the L∞ gap in squares to A's block.
- The minimum is 2 (gap 1 would mean touching): 784 instances at gap 2, all with Y = U. So no W-copy square is edge-
  or corner-adjacent to A. 3,680 W-copies at 600.

**A coarse containment bound does not prove it.**
- *Centroid box:* the box of half-width equal to T_W's exact L∞ radius about W's centroid. It overlaps A's
  1-neighbourhood in **144 cases** (Y = U; margins 0 and −1, at c_W from 33 up to 369, with no sign of the margin
  growing). So no box bound, however proved, gives (EXCL).
- *Octagon hull* (L∞ radii per axis plus the L1 radius, exact, about the centroid): disjoint from A's open
  1-neighbourhood in all 3,680 cases [cert]. So (EXCL) would follow from a **metric shape lemma**: T_C lies in the
  octagon about cent(T_C) with radii given by explicit functions of the quadruple data.
  - Observed: L∞ radius / √c ∈ [0.539, 0.651] for generic W.
  - Such a lemma is not in any line's files.
  - The naive induction over Def. 7.1 (R(C) ≤ max_i |offset_i| + R(P_i)) loses too much along a chain: it grows
    quadratically in k, against a true growth that is linear.

**Covering the whole ring by explicit tiles (to get (EXCL) from tile disjointness) does not close either.**
- Inside T_X, ring squares are covered by explicit A-/Y-copies at depth ≤ 2 (14.5).
- Outside T_X (in X's world translates X + λ), the explicit tile is reached only at depth 1 to 9 at 600, growing with
  c: 1–5 for Y = D, 1–6 for F, 1–9 for U. Mixed terminals: A, Y, parents of A, other F/D.
- Not a finite-type cover.

**Status of route (a) for Y ∈ {U, F, D}.**
- AFF [proved], (I_k) inside T_X [cert, depth ≤ 2], (S) [cert], (S') ⟸ (S) [proved].
- The z3 statement of (S') needs (EXCL). (EXCL) is [cert] but needs either a metric octagon lemma for generic tiles
  (new, plausibly provable by a sharper Descartes inequality in the Def. 7.1 induction, not attempted) or an
  unbounded-depth cover.
- **So route (a) is not finite type with present tools. The single missing ingredient is (EXCL), equivalently a
  metric tile-shape lemma.**

### 14.7 (B-F, c4 > 0) by route (b), for all 808 junctions (`c4r2b.py`, `fordt4s.py`, `dterm.py`; logs)
Orchestrator decision: (ii), route (b) for all junctions. Below, everything is labelled as proved for all q, or [cert
to 600]. L23 is used read-only at 8870f90.

**Data [cert to 600; `c4r2b.py`, logs `c4r2b_300.log`, `c4r2b_600.log`].** This is c4r2trace plus probes.
- Start faces are the junction faces of c4 > 0 circles whose two-square member is a Ford A in slot 2/3: 1,616 =
  2 × 808, both orientations. Per Y type this is exactly twice c4line's junction count.
- Every trace uses only T5 and odd-s T4 rows, never even-s T4 and never overlap-adjacent (14.4 (iii)).
- At every non-terminal step the successor face's two-square member is again A (288/288 at the second step). At every
  terminal the two-square member's circle is the junction's A (1,616/1,616).
- **Every terminal is one of four types, and at every terminal x is a non-corner point of a line-facing side of the
  A-copy (1,616/1,616).**

| terminal | instance | s parity | A's role | count |
|---|---|---|---|---|
| Ford Q = A | T4 | odd | centre or Q-copy | 1,264 (Y ∈ {U, F}) |
| Diamond Q = D_2 (c = 12) | T4 | odd | parent tile (A = the c = 4 Ford) | 64 (Y = D) |
| Ford Q = A | T5 | even | centre | 160 (Y generic) |
| Diamond Q = D_2 | T5 | even | parent tile | 128 (Y generic) |

  The Diamond terminal is always c = 12, both copies.

**(PAR) Terminal parity law [proved].**
- At a Ford Q, and at the c = 12 Diamond, take any genuine T4 or T5 instance (annals_succ.instance's pattern; all
  parent slots, all rotations s) whose two-square member at the triple point x is a Ford tile. Then **x lies on that
  tile's line-facing side iff (T4 and s odd) or (T5 and s even)**. Otherwise it lies on a non-line side, never at a
  corner.
- *Ford Q, all q1 > q2 ≥ 1* (`fordt4s.py`, `fordt4s.log`):
  - Configurations are built from L23 annals_fordbase's canonical model in both frame types; an orientation-reversing
    frame map turns i into −i.
  - Each is evaluated on every ratio cell of its own forms. The order type is invariant on a cell, as in L23 11.14
    (INV).
  - The two-square member is always an F-copy, never the parent tile. Slot-3 (line) instances have no two-square
    member.
  - Gates: an independent control at 60 random (q1, q2) must show 0 violations and be non-vacuous; a mutant with the
    parities swapped must be detected. RESULT is FAIL unless every gate passes.
  - **Gated run: RESULT PASS** (`fordt4s.log`).
    - Cell claim: 24/24 genuine configurations.
    - Control: 0 violations in 1,440 evaluations at 60 random (q1, q2). Every configuration shows a single class at all
      60 points, consistent with its single cell.
    - Mutant (parities swapped): detected in 1,440/1,440.

    **(PAR) at Ford Q: [proved].**
- *D_2 (c = 12), both copies* (`dterm.py`, `dterm_600.log`): all T4/T5 patterns, all slots and s are enumerated
  exhaustively at Q. The configuration depends only on (Q, kind, slots, s), so this finite check is a proof for these
  two circles. Diamonds with c > 12 have no Ford parent, so there is nothing to check.

**What is proved for all q.**
- **Case I: A = C2 of X (Annals orientation; C3 in the mirror relabelling).** The four junction faces' source triples
  are exact T4 instances at the C2-quadruple Q2 with s = 1, 3, 3, 1. These are L23 P2 (`annals_76sym.log`), identities
  of linear forms in (v21, v32), [proved] for every circle.
  - If C2 = A is Ford, the step is terminal at Q = A with T4 and odd s, and the two-square member is an A-copy.
  - By (PAR), **x is on a line-facing side of the A-copy: (B-F) holds, for all q, whenever A = C2 is Ford.** This needs
    no Y type and no c4 condition.
  - In the data this case is the 1,264 Ford-terminal control junctions.
- **Case II: A = C3 (c_A < c_Y).** The first step is a T4 instance at Q2 = Y with A as the parent tile (odd s, by P2).
  - Y = D: Y is the c = 12 Diamond, the step is terminal, and (PAR) at D_2 gives (B-F). **Proved, for those circles.**
  - Y generic: the trace continues in Y's world. What carries the conclusion is the **transfer step**: the two-square
    member is the same A-copy translated, so x's position relative to it, and hence "line-facing" (tiles are
    translates of canonical tiles, never rotated), is unchanged along the trace.
    - Proof sketch: the A-copy is a parent tile, which is exactly an L-cell, a Q-piece plus an L_Q vector
      (annals_r2_sym, [proved] identity). The (R2) successor face's member inside it is that piece, by canonical
      (R2) at the proved rows.
    - Status: the sketch rests on canonical (R2) (L23 11.20; R20: PASS WITH FIX, ROOT4 closed by r21_root4, as reported
      by the orchestrator) and on L32's closure corollary (cited, not re-checked here). The transfer itself is [cert
      288/288].
  - At the terminal, (PAR) gives (B-F) **provided the terminal row is T5 with even s or T4 with odd s**. That parity is
    [cert] (288/288) and not derived symbolically for multi-step traces.

**Summary of labels.**
- (B-F, c4 > 0), Case I (A = C2 Ford): **[proved for all q]**, from P2 [proved] and (PAR) at Ford [proved].
- Case II with Y = D: **[proved]** (finite: D_2, plus P2).
- Case II with Y generic (144 junctions): **conditional.** The A-transfer along (R2) is [cert, sketch via L-cells and
  canonical (R2)]; the terminal parity class is [cert]; (PAR) is [proved].
- The identification "every L21 junction is ρ of one of the four junction faces" is [cert 1,616 = 2 × 808]. It is
  L23 P4's ρ table; I have not re-derived it.
- "Every trace from a c4 > 0 Ford junction is a one-step odd-s T4 to a terminal" is **false as stated**. It holds for
  Y ∈ {U, F, D} (proved by P2 + Case I/II-D). For Y generic, traces have 2 to 4 steps and end in T5 with even s.

**What may transfer to generic (R1-base) (for L27).**
- (i) *Mechanism.* At a junction, the source triple is a T4/T5 instance (L23 P2 for the junction faces, with s odd).
  The two-square member's side is decided by the instance's kind and rotation parity alone, as in (PAR): T4 with odd s,
  or T5 with even s, puts x on the side facing the Q-direction that the rotation turns toward.
- (ii) *Transfer.* Along (R2) the two-square member stays the same tile up to translation [cert 1,616], so x's
  position relative to it is a trace invariant.
- (iii) For generic C the analogue of "line-facing" would be "facing the direction of the joint set J_u". (PAR) is
  only proved at Ford Q and at D_2. A generic-Q version would need the T4/T5 triple point's side as a function of
  (kind, s), and that is where the 14.2 negatives say intrinsic data do not suffice.

### 14.7a Case II, Y generic, closed given L27 PCHAIN's inputs (PCHAIN.md secs. 1–2, 4026dd4, read-only)
**Claim.** (B-F, c4 > 0) holds in Case II with Y generic. With Cases I and II-D (14.7) this covers **all 808
junctions, for all q**, given PCHAIN's cited inputs: the transfer lemma (W2 10.12, after R20); DT2(b) (10.16 + R21;
L32); canonical (R2) on T4 odd-s / T5 even-s rows (L23 11.18 / 11.20). R24 is refereeing PCHAIN.

**Proof.**
1. *Tower walk (PCHAIN step 1).* Along x's successor chain, A_{j+1} = A_j or a Def. 9.3 piece of A_j holding both
   squares. So the terminal's two-square member A_n is A or a piece of A's tower.
2. *Rows (PCHAIN step 2, DT2(b)).* Every step is T4 with odd s or T5 with even s, so the terminal row is in that class.
   **This replaces the 288/288 [cert] of the terminal parity class.**
3. *Terminal (PAR) [proved, 14.7].* A_n is a Ford member of a T4-odd or T5-even instance at a Ford Q or at D_2. Hence
   x is a non-corner point of a line-facing side of A_n.
   - A_n is Ford: at a Ford terminal by PCHAIN step 6 (10.12 (E2)). At D_2 it is the c = 4 parent tile.
4. *From A_n back to A.* If A_n = A we are done.
   - Otherwise A_n is a Ford piece on A's tower, so A_n ⊆ A. The Def. 9.3 pieces of a Ford tile are tiles of its
     parents, which are Ford circles tangent to the same line L (or units, which hold one square and cannot hold both).
   - By Lemma 5.1, v(L, C)² = w_L c_C. So the line vectors v(L, A_n) and v(L, A) are parallel: the direction is fixed
     by w_L. Line-facing sides of A_n and A are therefore parallel.
   - A_n owns two squares at x and A owns exactly two (hypothesis), so they are the same two squares. They are
     adjacent across a line-facing side of A_n, so x is a non-corner point of a side of the block A with the same
     normal: a line-facing side of A. ∎
- Data: A_n = A in all 1,616 traces (14.7). So step 4's second branch is never used to 600, but the argument covers it.

**Labels after this.**
- (B-F, c4 > 0) at all junctions: **[proved given PCHAIN's inputs]** (Case II-g), **[proved]** (Cases I, II-D).
- (PAR) [proved].
- The A-transfer along (R2) is PCHAIN step 1. The terminal parity is PCHAIN step 2 plus (PAR).
- **Consistency with PCHAIN's claim** that (B-F) is no longer needed at junctions: PCHAIN's (F') gets the same-sign
  split directly at A_n by L23 11.21(a). This section gets the line-facing position of x on A itself by (PAR). These
  are two consequences of the same parity class, and either one feeds L24 Thm 10.3 / Lemma 10.5.
- *Junction = ρ of a junction face.* This is L23 P4's ρ table: 11.7 M25 [proved, combinatorial] at Annals-orientation
  Q; at mirror and one-unit-parent Q, 11.20 M56 [proved] (R20: PASS WITH FIX, as reported by the orchestrator).
  Here it is [cert 1,616 = 2 × 808] as a check, not re-derived.

### 14.8 Open lemma: metric tile shape (from 14.6)
- **(OCT, open).** T_C ⊆ the octagon about cent(T_C) with L∞ radius ≤ κ∞√c and L1 radius ≤ κ1√c.
- Data: L∞ radius / √c ∈ [0.539, 0.651] over the generic W-copies of 14.6. The exact octagon hull proves (EXCL) in
  3,680/3,680 cases; a centroid box fails in 144.
- The naive Def. 7.1 induction R(C) ≤ max_i (|offset_i| + R(P_i)) grows quadratically in k along a chain, against a
  true linear growth.
- **Probe, partial (`shapek.py`, `shapek_600.log`); now ON HOLD by the orchestrator.** Route (b) replaces (EXCL), so
  OCT is off the critical path. Results to 600 (840 generic circles):
  - The κ needed to close "R∞ ≤ κ√c" under Def. 7.1 with exact offsets (max over pieces of |o_P|∞ / (√c − √c_P)) is
    0.689 (c ≤ 100), 0.702 (≤ 300) and 0.704 (≤ 600), creeping up and below 1/√2 = 0.7071 so far.
  - Bases: Ford 0.5, Diamond ≤ 0.686.
  - So "R∞ ≤ √c/√2" is **plausibly inductive. Verdict: unclear**, since the supremum is not shown to stay ≤ 1/√2. The
    run to 1,200 was stopped at the hold.
  - In L1 the needed κ approaches 1 (Ford bases are exactly 1).
  - True R∞/√c ∈ [0.520, 0.684].
  - The one-level bound max_P (|o_P|∞ + R∞(P)) **equals** the true radius in 840/840 [cert]: the triangle inequality
    loses nothing at one level.
  - Even if proved, a κ = 1/√2 box is looser than the exact-radius box that already fails (EXCL) in 144 cases. So OCT
    in this form would not have rescued route (a).

### 14.9 (EF-4) tile part at post-Diamond Ford splits (R21 referee_22 sec. 6 question) (`ef4diam.py`, `ef4chain.py`; logs)
*Revised after R25 (referee_26 sec. 7): scope E2/E4, the lift bullet E3, ef4chain rebuilt on the current
pchain_check. Everything below is the (EF-4) **tile part** (R25 E1); the slope part is not claimed.*

**1. What the (EF-4) tile part needs there (JC 2.27, L23 11.21 wording).**
- A *post-Diamond split* is the chain terminal of a g*D*F trace with a Diamond centre Q = D_k (k ≥ 2) and a
  Diamond two-square member U = A_n. **U is either a Q copy or Q's big Diamond parent D_{k−1}** (R25 E2/E4: on chains
  to 1,500 the counts are 944 and 816; every T5 case is of the second class). By DT1, x is a pole of U.
- Lemma 10.4 (with 10.4a) descends U's tower pole to pole to the c = 4 Ford tile T_1, where the two squares split into
  two same-sign unit pieces S_1, S_2. Lemma 10.4 gives the split only.
- The tile part at that split: for i = 1, 2, let s_i' be the outside square at x edge-adjacent to s_i,
  e_i = s_i' − s_i, and r_i = 1 (units). Then **the piece of circle C(S_i) at translation t(S_i) + r_i e_i is an
  actual piece of C0's hierarchy and owns s_i', for both i**.
- Translation in Λ is trivial for units (Λ = Z²). The slope part is open everywhere (L23 11.21/11.22).
- L23 11.21(b) covers only the c = 12 centres with U = the c = 4 Ford tile; the Diamond-U case is not in 11.21.

**2. Result.**
- **[proved for 2 ≤ k ≤ 26 (c ≤ 1,500), both chains, both member classes], by exhaustive enumeration** on L23's
  model of the construction (the same footing as 11.21(b)).
  - Each Diamond Q is one finite configuration. `ef4diam.py` enumerates every T4/T5 pattern at Q (all slots,
    s = 0..3, members placed exactly at the instance offsets) whose two-square member is a Q copy or Q's big Diamond
    parent. It descends U's tower and searches the partners in the other two members' hierarchies.
- **All k ≥ 3: [proved] by z3 over k in LAP 14.10.** That section establishes the case constancy for both member
  classes, 24 patterns. So **all k ≥ 2: [proved] given 14.10** (R25 is refereeing 14.10).
- *Partners found* (1,500): each partner is a unit member of the instance itself (depth 0) or a depth-1 unit piece
  of the instance's Q copy. Both are actual pieces: members are actual pieces at the terminal (L23 11.22), and so are
  their Def. 9.3 pieces.
- *Counts at 1,500:* 588 in-scope splits. Q copy: T4 200, T5 100. Big Diamond parent: T4 96, T5 192. 24 patterns:
  2 chains × 2 classes × 6. All pass at every k at which they occur, and each occurs at ≥ 2 values of k ≥ 3. This
  matches R25's EXT run.
- *Affinity in k (used by 14.10) [proved].* Member and depth-1 piece placements are linear in Q's (v, a), which are
  affine in k along a Diamond chain (L23 10.12 AFF). Poles are centroid ± k e with a constant axis (SHAPE, L23 9.7;
  SPLIT / Lemma 10.4).
- **(R25 E3) Within 14.9 the per-pattern case choice is only [cert k ≤ 26].** The choice is: which pole of U is x,
  which member owns which square, which member or piece is the partner, and which unit circle C(S_i) is reached. The
  statement "the partner owns s_i' is an affine equality, so it lifts from 2 values" holds only after that case is
  fixed. 14.10 fixes it by z3 over k.
- *Scope control.* The off-parity patterns (T4 even s, T5 odd s) never occur on chains (DT2(b)). There the split is
  not c = 4 same-sign, and the tile part mostly fails (492 of 588 at 1,500). So the parity filter is load-bearing.

**3. Gates.**
- `ef4diam.py` (logs `ef4diam_300.log`, `ef4diam_1500.log`):
  - non-vacuity: 588 in-scope splits at 1,500, 228 at 300;
  - new gates (R25 NITs): unique tower descent everywhere (0 failures), and every in-scope split is c = 4 same-sign
    (0 failures);
  - lift-coverage gate;
  - mutants, all FAIL: the other child's circle (588/588 detected), plus R25's partner-geometry mutants `--mut-sign`
    (t − r e), `--mut-rot` (e rotated 90°) and `--mut-side` (2r) (`ef4diam_mut_300.log`).
  - RESULT PASS at 300 and 1,500.
- `ef4chain.py` is **rebuilt on L27's current pchain_check.py (842cc26)**, with all its gates (N1–N4, descent,
  same-sign count) and exit 1 on FAIL, plus the L24 block. New gates:
  - A_n class counted (Q copy / big Diamond parent, no OTHER);
  - `--expect N`, the total number of post-Diamond terminals (1,760 at 1,500, R25's count).
  - c ≤ 300 (`ef4chain_300.log`): 192 post-Diamond terminals (Q copy 176, big parent 16), all with both partners;
    every L24 gate passes. **Smoke test only.** The T5-rows gate is now scale-aware (R25 sec. 10 (1)): below the
    first non-terminal T5 row (it appears between c = 300 and 600; 528 T5 rows at 600) it prints "not exercised at
    this K" and is left out of RESULT, so the 300 run reads RESULT PASS with that note. From K ≥ 600 the gate is
    required. The decisive run is 1,500.
  - Mutant `--mutant-ef4` (300): the L24 gate fails (`ef4chain_mut_300.log`).
  - c ≤ 1,500 with `--expect 1760` (`ef4chain_1500.log`): see the status line in 14.10.

**4. Status.** (EF-4) **tile part** at post-Diamond Ford splits: **[proved all k ≥ 2; R25 PASS]** (referee_26 sec. 10,
fad36a2).
- [proved for 2 ≤ k ≤ 26] (both classes);
- [proved for all k ≥ 2] given LAP 14.10;
- [cert] on all 1,760 chain cases to 1,500.

Inputs: AFF (L23 10.12), Def. 7.1/9.3, SHAPE (L23 9.7, re-checked), Lemma 10.4/10.4a, L23 11.22, DT2(b)/DT1 for the
scope. The slope part is open (11.22).

### 14.10 The all-k lift of post-Diamond (EF-4) tile part: case constancy by z3 over k
Script `ef4lift.py`, logs `ef4lift_300.log`, `ef4lift_1500.log`. This closes the k > 26 gap of 14.9 item 2. Revised
after R25 referee_26 sec. 8: big-parent class (c), A1, A2, A3.

- *Shape.* Every Diamond tile D_m is the odd L1 ball of radius m about its centroid vertex D/2. This is **SHAPE
  (L23 9.7 / 10.12, R14 PASS), cited for all m**. It is also gated here on the 52 Diamond and c = 4 tiles to 1,500. It
  is rotation-invariant, so no frame orientation enters. Units are single squares.
- *Member classes (R25 (c)).* Both are covered: U a Q copy, and U Q's big Diamond parent D_{k−1}. That gives 24
  patterns, keyed by (chain, kind, slot roles, member class, U index, ownership bits).
- **(A1) Relative frame.** AFF (L23 10.12) says Q's v and a are affine in k. Hence the member centres and depth-1
  piece squares are affine in k **relative to Q's centroid** cQ = Q.D/2 (an integer point by the shape gate),
  because the instance offsets and the Def. 7.1/9.3 placements are linear in (v, a). AFF says nothing about Q.D
  itself.
  - So every position is recorded relative to cQ: member centres, units, x, s_i, s_i' and the partner squares.
  - C1–C3 are statements about the configuration up to translation (memberships, equalities and adjacencies of
    squares), so they hold in the absolute frame iff they hold in the relative one.
  - Radii are structural: k (Q copy) and k − 1 (big parent).
- *Fits.* Each relative quantity is fitted as a + bk from k = 3, 4 and verified at every k = 3..26.
  - For member and piece positions this is the true affine function (AFF; two points determine it).
  - For x, s_i and s_i' the fits are candidates. C1 + C2 prove that the fitted x(k) is the unique common vertex with
    the recorded ownership for every k ≥ 3, so s_i and s_i' are then the right squares.
- *z3, for all integers k ≥ 3, per pattern* (LIA with absolute values; unsat of each negation):
  - (C1) ownership bits at x(k), for every member and each of the four squares;
  - (C2) x(k) is the unique common vertex of the three members (∀ p ≠ x(k));
  - **(C3) (A2: now sent to z3).** The partner OBJECT, a fixed unit member or a fixed-label depth-1 unit piece of a
    fixed member, is looked up by its label at every k and fitted independently of s_i'. The claim: its square
    equals s_i'(k); s_i' is edge-adjacent to s_i; s_i ∈ U and s_i' ∉ U; and s_i' lies in the partner's member.
  - Result: 24/24 patterns for C1, C2 and C3. The partner exists at every k, since every D_m has its four unit pieces
    (Def. 9.3 / Lemma 4.5), and unit members exist by the instance.
- **(A3) Constancy of C(S_i).**
  - *Input:* F4(ii) of Lemma 10.4 (cited: LAP 8.5's G_{D_lo} = g_{k−1}, G_{D_hi} = g_{k−1}(· − (0, 2)) + affine,
    and FD-ID). The owning piece at a pole of D_m is a TRANSLATE of the canonical D_{m−1} (as L23's model represents
    every Def. 9.3 piece), with the pole carried to the same-named pole (DC2: lo to lo, hi to hi).
  - *Period argument.* Let the state at level m be (pole type, the pole squares' positions relative to the piece's
    centroid). The descent D_m → D_{m−1} applies one k-independent rule to this state: keep the pole type, and
    translate by the fixed D_lo/D_hi offset. Iterating it k − 1 times from U ends at T_1 with the pole type it
    started from. The rule acts on the pole type as the identity, and in the worst case (R25's caution) as an
    involution on {lo, hi}. So the T_1 pole reached, and hence the unit circles of its two pole squares, are periodic
    in k with period ≤ 2.
  - The data show C(S_1), C(S_2) constant over k = 3..26, which covers both parities, in every pattern (24/24). A
    period-≤ 2 function that is constant on both parities is constant. Hence **C(S_i) is constant for all k ≥ 3,
    given F4(ii)**: the same footing as Lemma 10.4 itself.
- *Completeness of the pattern list for all k ≥ 3* (R25 8.3). A pattern's key is a tuple of finite labels, and every
  key is realised at k = 3, 4 (the fits use them). For each instance key (chain, kind, slots), C1/C2 fix the outcome
  (x, the ownership bits, the member class of U) for every k ≥ 3. So no new pattern appears at larger k.
- *Gates:* shape 52/52; non-vacuity (each claim SAT under k ≥ 3); mutants detected in every pattern: x shifted by one
  unit (C1 fails), and the partner shifted by one unit (C3 fails). R25's four C1/C2 mutants (ownership bit, radius + 1,
  L∞ ball, C2 without p ≠ x) also kill (referee_26 8.2). RESULT PASS at 300 and 1,500.
- *Chain cross-check:* `ef4chain_1500.log` (`--expect 1760`): all 20 gates PASS, L27's included. 1,760 post-Diamond
  terminals: 944 with A_n a Q copy, 816 with A_n the big Diamond parent. Every one is a c = 4 same-sign split with both
  partners.

**Status: [proved all k ≥ 2; R25 PASS]** (referee_26 sec. 10, fad36a2: closing check after A1–A3 and the
extension). (EF-4) **tile part** at post-Diamond Ford splits:
- **[proved for all k ≥ 2]**: k = 2 by enumeration (12 in-scope splits at c = 12, both U a Q copy; U = the c = 4 Ford
  is 11.21(b)); k ≥ 3 by the above. Given SHAPE, AFF, L23 11.22, DT1/DT2(b), and Lemma 10.4's cited frame inputs
  (F4(ii): LAP 8.5 G_{D_lo}, FD-ID).
- With L23 11.21 (a)–(d), this covers the (EF-4) tile part at every terminal kind on junction chains. The slope part
  is still open (11.22).

## 11. What fails (smallest counterexamples)

- Annals Lemma 10.2, right/subtile half: false; L23, c = 12. Not re-derived here.
- "The 0/1 value at an uncovered square is a function of the pair": false. In `pairs.py` the same relation type and
  local square configuration occurs with Lap = 0 and Lap = 1 (e.g. S-pairs, configuration with one square uncovered:
  D = 0 with Lap 1, D = ±1 dipole with Lap 0).
- Min form one level deeper (g <= G_P on T0 for depth-2 pieces): false; smallest C0 = (25, 49+20i) (FD), generic
  (28, 49+20i).
- Min form outside T0: false, one step outside T0 at c = 33.
- Chain covering at web points of FD circles: fails at some points (handled by Lemmas 4.2, 4.6).
- Ghost rule at corner points (overlap square + third subtile) without the orientation convention: fails (FD only to
  c = 300).
- "Each S-adjacent seam is covered by the boundary-string chain of the parent-circle subtile": false; it holds for
  288 of 912 S-adjacent subtile pairs to c = 200 (`tsseam.py 200`, log `tsseam_200.log`); first failure c = 28,
  (49+20i), pair T_1^+ / T_2^-.
- "An S-adjacent tile R of A carries A's own global odometer" (G_A = g on T(R), which would make R a piece of A's
  tiling and give F for S-pairs at once): false; g - G_A = -1 at some vertices of T(R) for every adjacent pair to
  c = 150 (`sadjpiece.py 150`, log `sadjpiece_150.log`).
- "Pairs alone give the k = 2 values": false at 88 of 816 k = 2 points to c = 150 even with depth-3 pieces
  (`k3pair.py 150 k2 3`, log `k3pair_150.log`); first at C0 = (33, 49+36i), x = (0, -2). The chains of K2 cover these.
