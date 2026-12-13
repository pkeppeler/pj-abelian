# L27: (U'), the unit-direction staircase (handed over by L25)

**(U') (L25 CHAINS.md 4.3).** Let C0 be generic with a unit parent C_i, T0' = T0 + u (u = ±v_i0), and π = T0 ∩ T0'
the seam path. Then every unit square having a side on π is a unit piece of C_i (of T0 or T0'), and these squares are
pairwise L\*.

L\* for units: same unit circle, translation λ ∈ Z^2 \ {0}, slope difference A_{C_i} λ. Diagonal pairs are included.

Labels: [proved], [cited], [cert]. Script: `uprime_check.py K` (log `uprime_check_300.log`), reusing
`corner_tower.py`'s string code.

## 0. Result

**A correction first [cert].** For c_i = 1 the lattice-adjacency graph of R14-1 must use the right diagonal δ.
Edges are ±1, ±i, ±δ, where, in the translation-invariant form (R14 sec. 14):

    δ = ±v(U, C_i), with δ^2 = w_U - w_i, where U is the unit circle tangent to C_i that bounds C0's gap.

That is, U = C_i + 2i if C0's centre w0/c0 lies above C_i's centre, and U = C_i - 2i if below; so δ = 1 + i or 1 - i
respectively. On the z = 0 class, which is all that occurs to c = 600 (420 of 420 instances), this means:
- C_i = (1, 1): C0 is always above, so δ = 1 + i;
- C_i = (1, 1 + 2i): C0 is always below, so δ = 1 - i.

An earlier version keyed on the parity of Im z, which is not invariant under the symmetry z ↦ z + i (R14). The code
(`corner_tower.unit_diag(C, C0)`) now uses the invariant rule. corner_tower 300 and uprime_check 300 are unchanged.

With one diagonal for both circles, as in L23 10.8's G1, the string from R^- to R^+ contains tiles that are NOT unit
pieces of C_i in exactly half of the cases:
- 72 of 144 (direction, circle) instances to c = 150 fail;
- all of them are C_i = (1, 1+2i) with the diagonal 1 + i, or (1, 1) with 1 - i.

L23 10.8 reports that 8.1's concatenation passes with either diagonal. That is consistent with this: concatenation
does not see whether string tiles are actual pieces, while (PA) and (U') do. The rule is now in
`corner_tower.unit_diag`, and corner_tower 300 is unchanged by it.

**Theorem (U') [proved, given the cited inputs below].** With the circle-correct diagonal, every unit square with a
side on π is an interior tile of the string ℛ (R^- → R^+, T0 side) or 𝒮 (R^+ → R^-, T0' side). All interior tiles of
ℛ and 𝒮 are unit pieces of C_i, pairwise L\*.

Inputs:
- (PA_1) interior string tiles are pieces (unit pieces of C_i of T0, resp. T0'). This is L23's "proper ancestors"
  induction, needed here with the circle-correct diagonal. Now [proved] by L23 REPORT 10.15(4), refereed PASS by R17
  (docs/referee_18.md; this file's sec. 5 algebra checked there). [cert 360/360 here as well]
- (G) the face structure of Lemma 8.2's proof for the unit triangulation of this diagonal: consecutive crossed faces
  share an edge, and each face's three squares have a common vertex ρ(F). [proved below]
- (π) π is a simple path whose endpoints are the common vertices of the touching triples (R^∓, T0, T0') (Annals
  sec. 7, T4 [cited]; L25 Lemma S's proof).
- 9.7 for consecutive string tiles, and (E) (CH.md sec. 6, which covers unit parents) for the end tiles.

**[cert]** `uprime_check.py 300`: all 360 (generic C0 <= 300, unit parent, direction ±) instances.
- The interior ℛ tiles are EXACTLY the T0-side squares bordering π, and likewise for 𝒮 on the T0' side.
- All are unit pieces of C_i (PA_1).
- All are L\* to one of them.
- SP: T0 ∩ T0' = int ℛ ∩ int 𝒮 as vertex sets.

## 1. Proof

**(G) [proved].** Fix the diagonal δ ∈ {1 + i, 1 - i}. The graph Z^2 with edges ±1, ±i, ±δ is a triangulation of the
plane by triangles {s, s + a, s + a + b}, with a, b ∈ {1, i} and a + b = δ, or the reflected ones. In each triangle
the three unit squares have one common vertex: for δ = 1 + i, the squares s, s + 1, s + 1 + i share the vertex
s + (1, 1). For δ = 1 - i, use the reflection (x, y) → (x, -y), which maps that triangulation to this one. So
ρ(F) is well defined. The rest of Lemma 8.2's face sequence (STRINGS.md (F), crossed faces, consecutive faces sharing
an edge) is lattice-normal-form content, valid for any triangular lattice graph. The segment L = [D_-, D_+] contains
no other centroid because the end tiles' offset v_0i is part of a lattice basis (Lemma 8.1 [cited]).

**Every π-edge is a common side of a crossed pair [proved from (G), (PA_1), (π)].**
- Let F^0, …, F^k be the faces crossed by L, and {R^l, S^m} the crossed edges between consecutive faces, with
  R^l ∈ ℛ interior and S^m ∈ 𝒮 interior (left and right fringe, STRINGS.md (F)).
- For each crossed edge, R^l ∩ S^m is either a common side (edge ±1, ±i), whose two endpoints are ρ(F^j) and
  ρ(F^{j+1}), or a single common vertex (edge ±δ), where ρ(F^j) = ρ(F^{j+1}).
- So the walk ω that steps through these sides goes from ρ(F^0) to ρ(F^k), and every step is a side separating
  R^l ⊆ T0 from S^m ⊆ T0' (PA_1), i.e. an edge of π.
- ρ(F^0) is a vertex of R^-, which owns no square of T0 ∪ T0'. So by L25's Lemma C2, ρ(F^0) is not interior to π.
  It is an endpoint of π, and likewise ρ(F^k).
- A walk inside a simple path that joins its two endpoints traverses every edge. So every π-edge is R^l ∩ S^m for
  some crossed pair, and the two squares bordering it are R^l and S^m. ∎

**(U') follows.**
- A unit square with a side on π borders some π-edge, so it is an interior tile of ℛ (if in T0) or 𝒮 (if in T0').
  By (PA_1) it is a unit piece of C_i.
- L\*: consecutive tiles of each string are L\* (9.7, with the Lemma 10.1 slope). Telescoping makes every ℛ tile L\*
  to R^- and every 𝒮 tile L\* to R^+. R^- and R^+ are L\* by (E) (CH.md sec. 6).
- L\* is an equivalence relation: translations add, and the slope condition is linear in λ. So all of them form one
  class. ∎

## 2. What is still cited or certified
- **(PA_1) with the circle-correct diagonal.** L23's proof of "string tiles are proper ancestors" is by induction
  through DEC and Lemma 8.1's concatenation. For c_i = 1, L23 10.8 used one diagonal for both unit circles. The
  induction should be re-read with unit_diag(C_i, C0). That is L23's domain. **Update:** done by L23 REPORT
  10.15(4), refereed PASS by R17 (docs/referee_18.md). No longer [cert] only; the cert 360/360 to c = 300 stays as a
  cross-check.
- **9.7's slope relation for consecutive unit string tiles** uses the R14-5 base data (L23 10.11) [cited].
- Everything else is proved here or in STRINGS.md / CH.md.

## 3. Consequence for CH
CH.md sec. 2.2 and 2.3 use (U') only for squares bordering π. With this file, (U') rests on (PA_1) with the corrected
diagonal plus cited Annals/L23 inputs. **CH has no open input beyond those cited ones.**

## 4. Second proof (L25)
L25's CHAINS.md sec. 4, Lemma U (commit 6ecf45f), proves (U') differently. It uses 9.8's cross-pair body and 9.7
telescoping instead of (PA_1), assuming 9.8's cross-pair argument holds at c_i = 1 with the circle-correct diagonal
edges of sec. 0 here. If that argument holds, (PA_1) is no longer load-bearing for (U'). The two proofs share the
diagonal correction, the 9.7 telescoping and (E). They differ in how the π-bordering squares are shown to be pieces:
- here by (PA_1) plus the face walk;
- in L25 by the cross-pair structure.

R14 referees both.

## 5. The 1 - i slope step, derived (R14 sec. 14 Finding 3)

**Claim.** Consecutive actual tiles R, R' of a C_i boundary string, with C_i the upper unit circle and
cent R' - cent R = λ = ±(1 - i), satisfy slope(R') - slope(R) = A_{C_i} λ, i.e. they are L\*. This is the same
statement R14-5 proves from base data for the other three steps.

**Derivation [proved, given L23 REPORT 9.4 (Lemma 9.7's decomposition DEC with slopes, symbolic) and Annals Lemma
5.1 (a), (b), (d) [cited, L23-checked]].**
1. **Every step of a string is a quadruple step.**
   - By DEC (L23 9.4), the C_i string of a tile T0 is:
     - i = 1: R_1^-, T_1^-, R_1^+;
     - i = 2: R_2^-, T_2^-, then T_1^+'s C_2 string;
     - i = 3: T_1^+'s C_3 string, then T_2^+'s.
   - By induction on c, every pair of consecutive tiles is a placed copy of a pair (R^-, T^-) or (T^-, R^+) of some
     proper quadruple Q in the descent having C_i as a parent. Its offsets are cent(T_i^-) - cent(R_i^-) = v_ji and
     cent(R_i^+) - cent(T_i^-) = v_ki, with slope offsets a_ji and a_ki ("slopes match", L23 9.4).
   - Placement adds the same translation and the same slope shift to both tiles, so the differences are unchanged.
2. **The step identity (E') a_ji = A_{C_i} v_ji for every tangent parent pair, units included.** Write
   A_C v = (v/c + (w/c) v̄)/2 (CH.md sec. 6). Then (E') ⟺ c_i (w_i + w_j) = v(v + w_i v̄), using 2 v a = w_i + w_j
   (5.1d). The right side is v^2 + w_i |v|^2 = (c_i w_j - c_j w_i) + w_i (c_i + c_j) = c_i (w_i + w_j), by (5.1b)
   v^2 = c_i w_j - c_j w_i and (5.1a) |v|^2 = c_i + c_j. ∎
3. **A diagonal unit step comes only from a unit-unit pair.** |v_ji|^2 = c_i + c_j = 2 forces c_j = 1. So in Q both
   unit circles are parents, and v_ji = v(lower, upper) = ±(1 - i) (or ±(1 + i) in the other orientation), and the
   slope step is a_ji = A_{C_i} v_ji by (E').

So the 1 - i step follows from Lemma 5.1 at the proper quadruples where both unit circles are parents. R14-5's base
data are not needed: the semi-proper base quadruple is never a step of DEC.

[cert] `slope_step_check.py 1500` (log `slope_step_check_1500.log`) checks (5.1a), (5.1b), (5.1d) and (E') at every
stored parent pair of every proper quadruple with c0 <= 1500, PASS. That includes all 52 unit-unit pairs, whose step
vectors are (-1, -1) (26) and (1, -1) (26), the two diagonals of R14's invariant rule.

**Exact inputs.** DEC with slopes (L23 9.4 [proved, symbolic]); Lemma 5.1 (a), (b), (d) [cited; L23 sec. 2 checked
(d) with the corrected base a-vectors]; the identification of string steps with quadruple steps by induction on c
(the "proper ancestors" induction, L23 9.4). Nothing else.
