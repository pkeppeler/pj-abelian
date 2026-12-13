# L21 SG: a second route to ghost inheritance, by induction over the decomposition (milestone 1)

Assignment (orchestrator, 17:53): an independent route to SG (LAP.md sec. 8; reduced in LAP sec. 8.4 to "SG on
generic tiles plus an FD cross table"). It must differ from L26's comparison/maximum-principle route; L26 has been
told by message. Labels [proved], [cert], [cited] as before.

**SG** (LAP sec. 8). For a generic tile T (circle C, canonical placement, so G_T = g_C), x ∈ ∂T, y ∈ N(x) \ T, and a
subtile S of T owning at least one of T's squares at x: G_S(y) = G_T(y) = g_C(y). The clauses are: one owner (S owns
all of T's squares at x) and split (T's squares at x are shared by two subtiles; each of them satisfies the equality).

**Milestone-1 result: a clean negative for the decomposition route, with the exact reason, plus one reduction.**

## 1. Independent certificate of SG [cert c <= 300]

`sg_check.py 300 1` (log `sg_check_300.log`). It shares no code with L24's `sginherit.py`: ref8 tiles, referee 10
odometer, own adjacency code. All 18,896 configurations (x ∈ ∂T, y ∉ T, S owning a square of T at x) of generic tiles
with c <= 300 give dev = G_S(y) - g(y) = 0. The 1,728 configurations whose edge xy has its two squares in two
different neighbour tiles are skipped. This agrees with LAP's sginherit (15,072 checks to 300, counted differently).

## 2. Route (a): across the web, through the pair lemma F. Does not close.

Let T' be the neighbour tile owning both squares of the edge xy.
- **Case I:** one subtile S' of T' owns both squares, so g(y) = G_{S'}(y), and SG is the covered-edge clause of F
  for the pair (S, S').
- **Case II:** they lie in two subtiles of T', so x is a seam end of T''s decomposition.

| | configurations (c <= 300) |
|---|---|
| case I, (S, S') left-lattice adjacent | 4,688 |
| case I, (S, S') not L, R or S related (cousins) | 12,440 |
| case II | 1,768 |

So F for L/R/S pairs (part of H(c)) gives SG only in the 4,688 L-cases, where in fact Lemma 0 suffices. At 12,440
configurations the cross-web pair is a cousin pair, where F is false in general (LAP sec. 8.1). Route (a) fails. This
agrees with LAP's `sgchain` ("about half of the SG configurations": neither S's chain nor any L/R/S pair reaches y).
Note: Annals' Fig. `f.righttile` pairs (L- or S-adjacent by L23's symbolic Lemma 9.6) are pairs around T_0 in the
tiling by iΛ, not the cross-web pairs of the Λ-tiling. That is why they do not help here.

## 3. Route (b): down S's own tower, using SG for smaller circles

Follow S's tower at x: S = S^0 ⊃ S^1 ⊃ ... ⊃ U, each S^{m+1} a subtile of S^m owning one of S^m's squares at x
(all branches), down to unit pieces U. Write dev(S^m) = G_{S^m}(y) - g(y). x ∈ ∂S^m and y ∉ S^m throughout.

**Tower lemma [proved, given SG for generic circles of curvature < c].** If S^m is generic, then
dev(S^{m+1}) = dev(S^m), in both the one-owner and the split case.
*Proof.* SG for the tile S^m (circle c_{S^m} < c, transported by the affine map that places S^m, as in LAP 8.4's
transport argument) gives G_{S^{m+1}}(y) = G_{S^m}(y). ∎

[cert] `sg_check.py 300`, tower statistics over all 26,688 branches:
- every step at a generic piece keeps dev (15,824 single-owner steps, 1,824 split steps);
- every single-owner step at an FD piece keeps dev (23,680 at 0→0, 2,288 at -1→-1);
- split steps at FD pieces keep dev at 4,816 and change it 0 → -1 at 8,944;
- per branch: 17,744 never change, and 8,944 change exactly once, at an FD split, by -1.

**Consequence (reformulation) [proved, given SG for smaller generic circles, L24's FD cross table, and SG's
one-owner clause at FD tiles (R13-5)].** SG for T at
(x, y, S) is equivalent to the unit-level statement

    (SG-unit)  G_U(y) - g_C(y) = -(number of FD-split steps with ε = -1 on the branch from S to U),

for one (equivalently, every) branch ending at a unit piece U at x. Here G_U is the unit circle's integer quadratic
plus the affine part fitted on U's four corners. With the FD cross table taken as given, SG(T) is a statement about
g_C on the unit square U and one step outside T.

**Hypotheses, completed per R13-5 (docs/referee_13.md sec. 2.2, fix list).** The single-owner steps of the tower at
FD pieces (counted above: 23,680 at 0→0, 2,288 at -1→-1) use SG's one-owner clause for FD circles. This is not part
of "SG for smaller generic circles + FD cross table" and must be listed separately:
- one exit: [proved], SG1;
- Ford corners (two exits): [proved], R13 sec. 2.2;
- Diamond corners: [cert] only.

So the reformulation is [proved] modulo the Diamond corner clause [cert].

**Where genericity enters.** Exactly at the split steps of FD pieces in the tower. That is LAP's observation, seen from
inside: the -1 is created at FD crosses, never at generic ones. For T itself FD, the very first step is such a split,
and SG fails (sginherit). So the hypothesis "T generic" is used once, at the top step. Below that, the FD pieces of the
tower create the correction that SG-unit must absorb.

## 4. Why route (b) does not close: SG-unit is not easier [proved partial identity; negative]

At the unit level, statement W (Lap g_C = 1 on ∂T, LAP Thm W, chain form open with L25) and Lap G_U ≡ 1 give one
linear relation (LAP Lemma 1 for the piece U):

    Σ_{y' ∈ N(x) \ foot(U)} (g_C - G_U)(y') = 0.

- If T has 2 squares at x (U and U_2), there is one outside neighbour y and one neighbour n inside U_2 but outside U.
  The relation reads dev_U(y) = (G_{U_2} - G_U)(n): SG-unit at y is equivalent to an internal comparison of the two
  adjacent unit pieces of T at x, one step past U. That is again a seam-end comparison, inside T this time.
- If T has 1 square at x, both outside neighbours y_1, y_2 appear, and W gives only dev_U(y_1) + dev_U(y_2) = 0.
- If T has 3 squares at x, no neighbour is outside T, and SG is vacuous.

So the decomposition route trades SG at (x, y) for a unit-level gap between neighbouring pieces at a seam end. That is
the same kind of statement as SE, now with no smaller circle left to induct on. **Clean negative:** induction over
the decomposition (route (b)), or across the web (route (a)), does not prove SG. It reduces SG to SG-unit, a statement
about g_C on two unit squares at a boundary point, plus the FD table. That statement is not reachable by the gluing
lemmas (9.1/9.2 only fix g on each piece, not how the pieces' extensions compare one step outside). It needs
quantitative information about g_C, i.e. the comparison/potential-theory input of L26, or an explicit formula.

What may still be useful:
- the tower lemma (sec. 3) makes SG-unit the only content of SG beyond the FD table;
- SG-unit is a two-square, one-point statement, i.e. a finite local pattern for each (unit circle, unit circle,
  position) type. It may be the right target for L26's comparison argument, or for a finite-type check;
- the W relation of sec. 4 halves it, when T has two squares at x, to an internal comparison.

## 5. Files

| file | what |
|---|---|
| `sg_check.py 300 1` → `sg_check_300.log` | SG certificate; case I/II split and the cross-web relations; tower statistics |

## 6. Cross-check with L26 (message 17:56; lines/L26/COMPARE.md secs. 3.1-4.2, 933677f)

L26 independently states the same W relation as sec. 4 above, as a flux identity: at x ∈ ∂T, the sum over the exits z
of G_S(z) - g(z) is 1 - Lap g(x) = 0. So SG with one owner and one exit is immediate at every tile (this is the
"T has 2 squares at x, S owns both" case). L26 locates genericity in the split clause only. There SG is equivalent to
G_S(z_in) = G_{S'}(z_in) at the first ∂T vertex past the seam end, which is +1 inside / -1 outside at FD tiles.

This matches sec. 3: in the tower, dev changes only at FD split steps. Both routes leave the same residual:
- the generic split clause, i.e. an internal seam-end comparison of two sibling pieces at ∂T;
- the one-square "corner" case, which L26 shows cannot be decided from the local data of the tile alone.

I have no further decomposition-based handle on it (sec. 4).

## 7. Locality test for the unit-level gap (orchestrator task after milestone 1) [cert]

Object: unit pieces U, V containing a vertex x (from T_0, its six neighbours and their full hierarchies down to unit
pieces), an exit y of U (neighbour of x outside foot(U)), and V owning a square of the edge xy. The gap is
D = G_U(y) - G_V(y) = G_U(y) - g(y). This is the quantity of SG-unit, of L24's unit-level base for SE, and of L26's
residual signs, i.e. of the Unit Lemma (UL) L24 is writing. `unit_locality.py` (ref8 tiles, referee 10 odometer, own
hierarchy). Generic circles, every vertex of foot(T_0). 111,904 records to c <= 100 and 985,792 to c <= 200. D ranges
over {-1, 0, 1, 2}.

Question: is D a function of bounded data, namely the label paths of the two towers below lca(U, V), truncated at
depth d, plus the local square pattern at x?

Keys tried, and how many keys conflict (two values of D):

| key (always with: same root tile?, local pattern at x) | c <= 100 | c <= 200 |
|---|---|---|
| tower labels (i, ±) only, complete paths | 660 of 37,700 conflict | 3,480 of 189,840 |
| labels + per-level order type of (c_1, c_2, c_3), c_4 = 0 flag, FD/unit kind; complete paths | 636 of 43,164 | 3,912 of 277,688 |
| the above + unit circles z_U, z_V | - | 3,488 |
| labels + exact curvatures c only, along both paths (no w, hence no positions or orientation) | - | 4,216 |
| labels + types + **orientation flags** (w_1 > c, w_2 > c for each circle on both paths); complete paths | 0 of 44,896 | **0 of 295,184** |
| exact circles (c, w) along both paths, i.e. curvature AND position, hence orientation | 0 | 0 |

Finding 1: **orientation is the missing ingredient.** The combinatorial type of the towers (labels, order types,
and even the exact curvatures c of all circles involved) does not determine D. The exact circles (c, w) do, and so
do the order types plus the orientation flags of w. So the deciding extra information is orientation, not metric
size. The smallest conflict is C_0 = (28, 7+20i) against its mirror image
(28, 49+36i) at mirrored points, D = +1 against -1. With each circle's orientation class (on which side of the band
its centre lies, in both coordinates), complete towers determine D. The sign of D is orientation-dependent, which is
consistent with D being a difference of two explicit unit quadratics whose twist and frame depend on the circles'
positions in the band.

Truncation, with orientation flags (conflicting keys / keys):

| d | top-d, c <= 100 | bottom-d, c <= 100 | top-d, c <= 200 | bottom-d, c <= 200 |
|---|---|---|---|---|
| 1 | 2,792 / 11,280 | 344 / 1,716 | 6,344 / 19,344 | 424 / 1,740 |
| 2 | 2,584 / 27,320 | 88 / 14,784 | 10,392 / 68,872 | 232 / 27,120 |
| 3 | 1,728 / 39,000 | **0** / 32,832 | 12,696 / 134,744 | 72 / 102,184 |
| 4 | 896 / 43,712 | 0 / 43,648 | 20,864 / 199,552 | 32 / 204,976 |
| 5 | **0** / 44,896 | 0 | 19,840 / 268,696 | **0** / 282,960 |
| 6 | 0 | 0 | **0** / 295,184 | 0 |

Finding 2: **bounded locality not shown** (see the c <= 300 update below). The bottom-d key (the d levels of both towers just above the unit pieces, plus
orientation) needs d = 3 at c <= 100 and d = 5 at c <= 200. The number of keys grows several-fold at each doubling of
c. So, on this data, bounded data near the units is not shown to suffice. The unbounded quantity is the tower depth above the
units that still matters, which is the same quantity as L24's growing piece-tower depth (`towerdepth`), not a new
one. Bottom truncation beats top truncation: the relevant information sits near the units, in a window that widens
with c.

Finding 3 (corrected after L26's message of 18:00): **L26's twin is separated by the tower, not by the first bit.**
- The twin (C_0 = (28, 49+20i), x = (3, 0)) lies on ∂T_0. Both T_0 squares at x lie in the Ford subtile (9, 17+6i),
  which splits them: a C = 4 piece owns one, and the unit piece owns the other.
- In my records, the outside exit (4, 0) has V in the neighbour tile T_0 + v_10 (same-root-tile = False, like the SG
  corners) and D = -1. The inside exit (3, 1) has D = +1.
- So the first key bit does NOT separate it from the SG corners (D = 0). The tower data does: U's tower passes
  through an FD split step (the Ford piece (9, 17+6i) splitting T_0's squares at x). That is exactly the tower
  lemma's "FD split, 0 → -1" (sec. 3), as L26 also found: its sign u >= 0 holds whenever the ancestor chain has no FD
  split step (119,168 of 119,168 to c <= 300).
- The complete orientation key has no conflicts, so it does separate the twin.
- An earlier version of this paragraph claimed the same-root-tile bit separates it. That was wrong: I had read off a
  different record at the same x.

Consequence for UL: a proof cannot be a finite table over bounded local data. It must handle towers of arbitrary
depth, e.g. by L24's telescoping of affine data from lca(U, V), which is a sum over the whole tower. The orientation
flags must enter explicitly, presumably through the twist Im z of each unit circle and the sec. 5 symmetry frame.

c <= 300 (`unit_locality_orient_300.log`):
- bottom-d with orientation: 216 conflicting keys of 170,128 at d = 3, 88 of 445,464 at d = 4, and 0 from d = 5
  (908,032 keys);
- top-d needs d = 8.

So the bottom depth needed is 3, 5, 5 at c <= 100, 200, 300. It grew once and then held between 200 and 300. That is
too few points to call it bounded, and the key count keeps growing about twofold (bottom-5: 282,960 → 908,032). The
honest reading is "not shown to stabilise". If the d = 5 window held for all c, the remaining infinity would be the
number of orientation-decorated label words of length 5, which is finite. Then a finite table would exist in
principle. That is the one hopeful sign, and it is worth one more data point (c <= 600) before anyone builds on it.

## 8. Independent certificate of L24's Unit Lemma (LAP.md sec. 8.6) [cert c <= 300]

`ul_check.py 300` (log `ul_check_300.log`, 5 min). No L23/L24 code: ref8 tiles, referee 10 odometer, and my own
hierarchy of T_0 and its six neighbours down to unit pieces. N_{T→U} is implemented from LAP 8.6's wording: Ford levels
whose squares at x lie in exactly two subtiles of the same sign. x ranges over foot(T_0); generic circles only.
Counts are over all (T, U, x, y) and (seam end, U, V) combinations, every unit U and V, which is why they are larger
than L24's.
- **UL1: PASS.** 8,208,640 cases: N = 0 at 7,377,440, N = 1 at 831,200. G_T(y) - G_U(y) = N every time.
- **UL2: PASS.** Away from the junctions: 201,090,008 cases, value 0 at 90,482,048 and value 1 at 110,607,960. At
  junctions and c_4 = 0 centres: 21,248 cases, value 1 every time. The value always equals dev(A).
