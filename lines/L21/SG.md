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

**Consequence (reformulation) [proved, given SG for smaller generic circles and L24's FD cross table].** SG for T at
(x, y, S) is equivalent to the unit-level statement

    (SG-unit)  G_U(y) - g_C(y) = -(number of FD-split steps with ε = -1 on the branch from S to U),

for one (equivalently, every) branch ending at a unit piece U at x. Here G_U is the unit circle's integer quadratic
plus the affine part fitted on U's four corners. With the FD cross table taken as given, SG(T) is a statement about
g_C on the unit square U and one step outside T.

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
