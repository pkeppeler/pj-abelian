# L26: the comparison route (maximum principle, discrete potential theory) for SE, SG and MT0

Task: prove one of SE-i, SE-ii, SG, MT0 for the new circle C0 from the induction hypothesis by comparison /
maximum-principle arguments, or give a precise reason why comparison cannot do it. Setting and notation as in
`lines/L24/LAP.md` secs. 1, 8 and `docs/referee_12.md` sec. 2.

Labels: **[proved]** = proof written here, every step; **[cert]** = script, range, log; **[cited]** = Annals number and
label (or a refereed project result); **[conjecture]** = not proved.

## 0. Summary

| item | result | status |
|---|---|---|
| Simplest comparison: is u_S = G_S - g superharmonic on int T0 \ T(S)? | **No.** Lap u_S > 0 at 42% of those points, < 0 at 19% (c <= 600) | [cert] `cmp_test.py`, c <= 600 |
| Lemma F0 (flux identity): Σ_{z ∈ N(x) \ T(P)} u_P(z) = 1 - Lap g(x) for every piece P and x ∈ T(P) | exact, at all 115,008 seam ends and 15,072 SG configurations | **[proved]** (from W); [cert] check `cmp_flux.py 300 3` |
| SE-i, SE-ii at seam ends with one exit (N(x) \ T(A) = {y}) | dev = 1 - Lap g(x). So SE there is a statement about Lap g(x) only | **[proved]**: 51,880 of the 115,008 seam ends to c = 300 (x off U + Λ; all 42,736 single-exit SE-ii instances among them) |
| SE at x ∈ U + Λ (a junction or the centre of a tile) | SE ⟺ Lap g(x) ∈ {0, 1}, i.e. SE there **is** (LB) | **[proved]** equivalence; no independent content |
| SE at seam ends with two exits | dev + u_A(z) = 1 - Lap g(x); SE follows from the local sign u_A(z) >= 0 | [proved] reduction; sign open |
| SG with one exit (8,368 of 15,072 configurations to c = 300) | G_S(y) = g(y) | **[proved]** (from W) |
| SG with two exits (corner: 5,552; split: 1,152) | one equation, two unknowns | open; **obstruction** sec. 4 |
| Recurrence R(C) of every pattern 2 + P_C | no forbidden subconfiguration | [cert] 1228 circles, c <= 600 (box burning test); [conjecture] in general |
| Prop. E (two-sided integer extremum principle for u_P off U + Λ) | no finite level-set component of u_P avoids U + Λ | [proved] given R; [cert] c <= 300 (no finite component at all) |
| MT0 reduction | for c4 = 0: MT0 on T0 ⟺ MT0 on ∂T0 ∪ U | [proved] given R(parents), K2, and connectivity of H (Mass Lemma) |
| MT0 on ∂T0 | tight (u_S = 0 at 20% of ∂T0 \ T(S); u_S = -1 one step outside T0 for every (C0, S)) | **obstruction**: no comparison region can carry it (sec. 4.1) |

**Bottom line.**
- Comparison does not prove any of SE-i, SE-ii, SG or MT0 in full.
- It does give an exact identity (F0) that removes most of SE and part of SG:
  - SE is a statement about the values Lap g(x), plus a local sign at the remaining "two-exit" points.
  - At the unknown points U + Λ, SE is the same statement as (LB), not an independent input.
- What remains is a **sign** statement: u_P >= 0 at a neighbour one step off T(P). The obstruction to it is concrete
  (sec. 4.2). The same local data (integer values, the zero set, the Laplacians of g and of G_P, the flux identity) occur:
  - at SG corners, where the values are (0, 0);
  - at interior seam corners of the same shape, where they are (-1, +1).
  The only difference is whether x lies on the web of C0 or on an interior seam. That is chain/quasi-periodicity
  information, not comparison information.

## 1. Setup

- Fix a generic C0, g = g_{C0} (Annals Lemma 10.1 [cited, `l.periodic`]), Λ = Λ_{C0}.
- Pieces P are as in LAP.md sec. 1 (T0, its six neighbours, their iterated subtiles). Each piece P has a global
  extension G_P, and G_P = g on T(P).
- Put **u_P := G_P - g**. It is integer valued and vanishes on T(P).
- U is the set of unknown points of T0: k(x) >= 3, plus the centre when it lies in W (R12 sec. 2.2).
- At the step for C0 the following are available:
  - **IH** (induction hypothesis, R12 F10): Lap G_{P} = P_{C_P}(· - t) on all of Z^2 for every piece with c_P < c0;
    in particular Lap G_P <= 1 everywhere, and Lap G_P(x) = 1 for x ∈ ∂T(P) (W for C_P).
  - **W(C0)**: Lap g = 1 on ∂T0 + Λ (Theorem W, given (M) in chain form).
  - **K2(C0)**: Lap g = 1 at every k = 2, non-centre point of T0 (chain existence, L25).
  - **Restriction**: Lap g(x) = P_{C_S}(x - t) at x interior to a subtile S (Def. 9.3 [cited, `d.O0`] + IH).
- Hence **Lap g(x) is known at every x ∉ U + Λ**, and Lap g <= 1 there. The values on U + Λ are the open (LB).

## 2. Milestone 1: the simplest comparison, tested

Scripts run from a scratch copy (`git archive HEAD lines analysis`). Tiles and odometers come from L24's builder
`l24common.py` on L23's literal Annals construction (`annals_odo.py`). Generic C0 only.

### 2.1 Superharmonicity and sign of u_S = G_S - g (`cmp_test.py`)

| test | c <= 300 | c <= 600 |
|---|---|---|
| N1: Lap u_S on int T0 \ T(S) | > 0 at 97,680; = 0 at 69,504; < 0 at 35,840 (of 203,024) | > 0 at 530,560; = 0 at 490,664; < 0 at 242,728 (of 1,263,952) |
| N3: min u_S >= 0 on T0 (MT0) | all 1728 (C0, S) | all 5040 |
| N3: min u_S < 0 one step outside T0 | all 1728 | all 5040 |
| N3: max u_S on T0 | in [0.6 c0, 0.8 c0) for 16 (C0, S); in [0.4 c0, 0.6 c0) for 344 | same: 16 and 824 |
| N4: at each junction x (k = 3), y = the exit, A = the two-square subtile: dev = 1 | 1152 / 1152 | 3360 / 3360 |
| N4: component of y in {u_A >= 1} | always reaches the box edge and contains other points of U | same, 3360 |

Logs: `cmp_test_300.log`, `cmp_test_600.log`.

What the data say:
- **u_S is not superharmonic on any natural region.** On int T(S'), Lap u_S = P_{C_S} - P_{C_{S'}} (shifted), and the
  web of C_S crosses the interiors of the other subtiles, where Lap u_S = 1 - P_{C_{S'}} > 0. So the plain
  (continuous-style) minimum principle has nothing to work with.
- **u_S has a fixed sign on T0, but not on any larger set.** It is >= 0 on T0, equals 0 on 20% of ∂T0 \ T(S)
  (`cmp_extremum_300.log`, T1: 18,896 of 92,752 points), and is -1 one step outside T0 for every (C0, S). So ∂T0 lies
  on the free boundary of {u_S >= 0}.
- **u_S is large inside T0**, up to 0.6-0.8 c0. So SE's "dev ∈ {0, 1}" is a statement about the normal derivative
  of u at the edge of its zero set, not a global bound.

### 2.2 The integer maximum principle does hold (`cmp_test.py` N2, `cmp_extremum.py`)

| test | result (c <= 300) |
|---|---|
| N2a: 2 + P_C recurrent (burning test on T_C grown by its diameter), every circle | 498 / 498 (288 generic, 210 FD); to c = 600: 1228 / 1228 (`cmp_test_600.log`) |
| N2b: g recurrent on int T0 \ U, and on int T0 | 288 / 288, 288 / 288; to c = 600: 840 / 840 |
| E1: finite level-set components of u_S in bbox(T0) + 8 | **none at all**: no finite superlevel or sublevel component, 1728 functions |
| E2: finite level-set components of G_S - G_S' (ordered subtile pairs) | none, 8640 pairs |
| T1: u_S at points of U outside T(S) | > 0 at all 3664 |

Log: `cmp_extremum_300.log`.

So u_S and the pair differences behave like discrete harmonic functions: they have no local extrema. Sec. 3 proves
this from recurrence. What it does not give is a way to pin the value 0 or 1 at one point.

## 3. Proved statements

### 3.1 The flux identity

**Lemma F0 [proved].** Let P be a piece, x ∈ T(P) with N(x) ⊄ T(P). Then

    Σ_{z ∈ N(x) \ T(P)} u_P(z) = 1 - Lap g(x).

*Proof.*
1. x has a neighbour z ∉ T(P). The two squares along xz are not both in P (else z ∈ T(P)), so some square at x lies
   outside P: x ∈ ∂T(P) in the sec. 6 sense.
2. G_P(x) = g_{C_P}(x - t) + affine, with x - t ∈ ∂T_{C_P}. So Lap G_P(x) = 1:
   - by W for C_P when c_P < c0 (IH);
   - by W(C0) when P is a level-0 tile T0 + λ;
   - trivially when c_P = 1.
3. u_P = 0 on T(P), in particular at x and at every neighbour of x in T(P). Hence
   Lap u_P(x) = Σ_{z ∈ N(x) \ T(P)} u_P(z).
4. Lap u_P(x) = Lap G_P(x) - Lap g(x) = 1 - Lap g(x). ∎

[cert] `cmp_flux.py 300 3` (log `cmp_flux_300.log`): the identity, with Lap G_A(x) = 1, holds at all 115,008 seam ends
of L24's `seamend.py` enumeration. The analogue with Lap g(x) = 1 holds at all 15,072 SG configurations.

This is L21's K3-red (Lap g(x) = 1 - Δ) and LAP.md's Lemma 1, read the other way round: for every piece, not only
subtiles at junctions.

### 3.2 Consequences for SE

Write n_out = |N(x) \ T(A)| at a seam end (P, B, C, x, y, A).

**Corollary SE1 (one exit) [proved].** If n_out = 1, then dev = G_A(y) - g(y) = 1 - Lap g(x).
- **x ∉ U + Λ.** Lap g(x) = P_{C0}(x) is known (sec. 1), so SE-i there ⟺ P_{C0}(x) ∈ {0, 1}, and SE-ii there ⟺
  P_{C0}(x) = 1. Both are statements about the explicit pattern at the point x. They are [cert] to c = 300:
  - every one-exit seam end off U + Λ has Lap g(x) ∈ {0, 1};
  - every one-exit SE-ii instance (A outside P, no common square, x not a piece centre) has Lap g(x) = 1
    (42,736 instances).
  So **SE-i and SE-ii are [proved] at these seam ends** from W, K2, the restriction and IH. The only extra input is
  the combinatorial value of P there.
- **x ∈ U + Λ.** SE at this seam end says exactly Lap g(x) ∈ {0, 1}. That is (LB) at x together with R2 at x.
  - At the four junctions (A = the two-square subtile, the K3 face) it is L21's K3-red.
  - The 2,192 one-exit seam ends at U + Λ to c = 300 are: A a subtile of P (1152, the K3 face), A deeper in P (936),
    and x the c4 = 0 centre (104).
  So SE at U is not an independent input that could prove (LB): it **is** (LB).

**Corollary SE2 (two exits) [proved].** If N(x) \ T(A) = {y, z}, then dev + u_A(z) = 1 - Lap g(x). Hence, **given
the local sign (LS) u_A >= 0 at y and z**:
- SE-i ⟸ Lap g(x) ∈ {0, 1};
- SE-ii ⟸ Lap g(x) = 1.
MT0 gives (LS) when A is a subtile of T0 and y, z ∈ T0 (4,816 of the 60,936 two-exit seam ends).

Counts to c = 300 (`cmp_flux_300.log`):

| n_out | x | Lap g(x) | (dev, u_A(z)) | count | class |
|---|---|---|---|---|---|
| 1 | not in U + Λ | 1 | (0) | 42,736 | A outside P (all SE-ii one-exit cases) |
| 1 | not in U + Λ | 0 | (1) | 9,144 | subtile of P 4160; overlap 3112; deeper 1200; centre 672 |
| 1 | in U + Λ | 0 | (1) | 2,192 | subtile of P 1152; deeper 936; centre 104 |
| 2 | not in U + Λ | 1 | (0, 0) | 35,904 | A outside P (all SE-ii two-exit cases) |
| 2 | not in U + Λ | 0 | (1, 0) | 18,808 | subtile, overlap, deeper |
| 2 | not in U + Λ | 0 | **(0, 1)** | 896 | A deeper in P |
| 2 | in U + Λ | 0 | (1, 0) | 5,328 | subtile 2304; deeper 3024 |

The (0, 1) row shows that at two-exit points the identity alone does not say which exit carries the 1. That needs the
sign and the geometry.

### 3.3 Consequences for SG

SG (LAP.md sec. 8): T is a generic tile (g = g_T), x ∈ ∂T, y ∈ N(x) \ T, and S is a subtile owning T's squares at x
(all of them, or some of them in the split case). Then u_S(y) = 0.

**Corollary SG1 (one exit) [proved].** If N(x) \ T(S) = {y}, then u_S(y) = 1 - Lap g_T(x) = 0, by Lemma F0 and W
for T's circle. This covers 8,368 of the 15,072 SG configurations to c = 300 (all single-owner configurations at a
straight piece of ∂T).

The other two kinds:
- **corner** (5,552): T owns one square at x. Then N(x) \ T(S) = {y1, y2}, both outside T, and
  u_S(y1) + u_S(y2) = 0.
- **split** (1,152): a seam of T's decomposition ends at x. Then N(x) \ T(S) = {z_in, y}, with z_in ∈ T ∩ T(S'), and
  u_S(z_in) + u_S(y) = 0. Given MT0 (u_S(z_in) >= 0), SG-split ⟺ u_S(z_in) = 0 ⟺ u_S(y) >= 0.

So SG reduces to one sign: u_S >= 0 at the exits outside T.

### 3.5 SG at generic and at Ford/Diamond tiles: where genericity enters

`cmp_sg.py 300` (log `cmp_sg_300.log`) runs F0 on every SG configuration of every tile T_C with 1 < c <= 300,
**FD tiles included**. W holds for FD circles (Lemmas 4.2, 4.6 + FD-ID), so F0 applies there too.

| tiles | clause | n_out | u_S at the exit inside T ; at the exit(s) outside T | count |
|---|---|---|---|---|
| generic | one-owner | 1 | - ; (0) | 8,368 |
| generic | one-owner | 2 (corner) | - ; (0, 0) | 5,552 |
| generic | split | 2 | (0) ; (0) | 1,152 |
| FD | one-owner | 1 | - ; (0) | 7,592 |
| FD | one-owner | 2 (corner) | - ; (0, 0) | 1,280 |
| FD | split | 2 | (0) ; (0) | 840 |
| FD | split | 2 | **(1) ; (-1)** | **760** |

F0 holds at all 25,544 configurations, FD included.

What this shows:
- **One-owner clause, one exit: [proved]** at every tile (sec. 3.3). Genericity is not needed.
- **One-owner clause, corner:** it holds at FD tiles too. A proof of the corner case must NOT use genericity. The
  obstruction of sec. 4.2 (the depth-2 sibling twin) is what it must get past.
- **Split clause.** Let z_in be the exit inside T: the first vertex of ∂T past the seam end, in T(S') \ T(S).
  - F0 gives u_S(y) = -u_S(z_in), and u_S(z_in) = G_S(z_in) - G_S'(z_in), a pair difference of the two subtiles
    of T at a point of T. So **the split clause ⟺ G_S(z_in) = G_S'(z_in)** [proved equivalence].
  - The FD failure is exactly this difference being +1, with -1 at the outside exit. The failure is a statement
    about the two subtiles inside T, not about the outside.
  - Given MT0 (u_S >= 0 on T), the split clause ⟺ u_S(z_in) <= 0, an upper bound on a pair difference at one
    boundary point. Genericity must enter here and nowhere else in SG.

### 3.4 The integer maximum principle

**Lemma C [cited, lines/L16/NOTES.md sec. 4.4, proved there].** For finite Y with outer vertex boundary ∂Y: if
2 + Lap v <= 3 on Y and o is recurrent on Y (no nonempty A ⊂ Y with 2 + Lap o(p) < deg_A(p) for all p ∈ A), then
max_Y (o - v) <= max_{∂Y} (o - v).

**R(C) [cert; conjecture in general].** The configuration 2 + P_C has no finite forbidden subconfiguration in Z^2.
- [cert]: `cmp_test.py` N2a burns every box T_C ± diam, for all 498 circles with c <= 300.
- Equivalent form [proved]: R(C) fails iff there is a finite F with Lap(g_C - 1_F) <= 1.
  - If F is forbidden, then at p ∈ F, Lap(g - 1_F)(p) = Lap g(p) + 4 - deg_F(p) <= 1.
  - Off F, Lap(g - 1_F) <= Lap g <= 1.
  - The converse is the same computation.
  So R(C) says g_C is **locally minimal** among functions with Lap <= 1, the discrete form of the maximality in Annals
  Lemma 10.5 [`l.maximal`].
- A naive combinatorial sufficient condition does not hold (`cmp_recur.py 300`, log `cmp_recur_300.log`): "the
  defect points P <= 0 are isolated" fails. P = -2
  occurs (Ford c = 4 centre), and adjacent points with P <= 0 occur in every circle with c <= 300.

**Proposition E-up [proved, given R(C_P)].** For every piece P and every finite Y ⊂ Z^2 \ (U + Λ):
max_Y u_P <= max_{∂Y} u_P.
*Proof.* Apply Lemma C with o = G_P and v = g.
- o is recurrent on Y: its configuration is 2 + P_{C_P}(· - t), so this is R(C_P).
- 2 + Lap g <= 3 on Y, because Lap g <= 1 off U + Λ (sec. 1). ∎

**Proposition E-down [proved for c4 = 0, given R(C_i) for the three parents, K2(C0), and connectivity of the graph H
of L21's Mass Lemma (lines/L21/R2_upper.md sec. 4.2; refereed, R12 sec. 1.8)].** Let S be a subtile of T0 and
Y = int T0 \ U. Then max_Y (g - G_S) <= max_{∂Y} (g - G_S), with ∂Y ⊂ ∂T0 ∪ U.

*Proof.*
1. Suppose not. Let M = max_Y (g - G_S) and let A be the set where it is attained.
2. As in Lemma C: every neighbour of p ∈ A outside A has value <= M - 1 (integers). So
   Lap(g - G_S)(p) <= deg_A(p) - 4, and Lap g(p) <= Lap G_S(p) + deg_A(p) - 4 <= deg_A(p) - 3, by IH.
   That is: 2 + Lap g(p) < deg_A(p) for every p ∈ A.
3. **A contains no k = 2 point.**
   - Let p ∈ A with k(p) = 2. Then p is not the centre (with c4 = 0 the centre is in U), so Lap g(p) = 1 (K2), and
     step 2 forces deg_A(p) = 4: all four neighbours of p are in A ⊂ Y.
   - With c4 = 0, the squares at p form two arcs, owned by two subtiles. So exactly two edges at p separate squares
     of different subtiles: the edges of H at p.
   - Their far ends z are vertices of squares of both subtiles, so k(z) >= 2. Since z ∈ A ⊂ Y, z ∉ U, so k(z) = 2.
   - Walking along H-edges therefore stays inside A ∩ {k = 2}, and every vertex on the walk has H-degree 2. The walk
     is finite, so it closes into a cycle all of whose vertices have H-degree 2 with both edges on the cycle. Such a
     cycle is a connected component of H.
   - But H is connected and contains ∂T0, which is disjoint from int T0. Contradiction.
4. **So every p ∈ A has k(p) <= 1.** With c4 = 0, such a p is interior to exactly one subtile S(p) (R12 sec. 1.5).
   Fix S' and let A' = A ∩ int T(S') ≠ ∅.
   - Let p ∈ A' and r a neighbour of p in A. Then r ∈ T(S'). If r ∉ int T(S'), r would be a vertex of an S' square
     while interior to another subtile, which needs a shared square, impossible for c4 = 0. So r ∈ A', and
     deg_{A'}(p) = deg_A(p).
   - g = G_{S'} on N̄(p), so 2 + Lap G_{S'}(p) < deg_{A'}(p) for every p ∈ A'. A' is forbidden for 2 + P_{C_{S'}},
     contradicting R(C_{S'}). ∎

**Corollary MT0-red [proved under the same hypotheses].** For c4 = 0: g <= G_S on T0 ⟺ g <= G_S on ∂T0 ∪ U.
The four junctions and the centre need G_S >= g there for the subtiles S not containing them ([cert]: u_S > 0 at
all 3664 such (point, S) to c = 300).
- For c4 >= 1, step 4 breaks: a point of ∂T(T_1^+) can be interior to T_1^- with k = 1, and the two parents'
  configurations meet across ∂Q.
- The full statement is [cert] for c4 >= 1 (N2b: g is recurrent on int T0 for all 288 generic circles to 300).

**Corollary (pair differences) [proved, given R(C_S), R(C_S')].** D = G_S - G_S' has no finite level-set component in
Z^2 (Lemma C both ways, on all of Z^2, using Lap G <= 1 everywhere). [cert] E2: 8640 pairs, c <= 300.

## 4. The obstruction

### 4.1 MT0: comparison stops at ∂T0

E-down moves MT0 to ∂T0 ∪ U and cannot move it further:
- **Any comparison region for MT0 must have ∂T0 \ T(S) on its boundary.** A region Y ⊇ T0 with ∂Y outside T0 would
  need g - G_S <= 0 on ∂Y. But u_S = -1 one step outside T0 for every (C0, S) (N3: 1728 / 1728 to c = 300, 5040 / 5040 to
  c = 600).
- **Inside T0 the inequality is tight.** u_S = 0 at 20% of the points of ∂T0 \ T(S). So no barrier with a margin
  exists either.
- **The only a priori values of u_S are on T(S)**, where it is 0. Every other value of u_S on T0 is an instance of
  MT0 itself.
- **Lemma F0 turns MT0 at the first point beyond S along ∂T0 into a sign outside T0.** At x ∈ ∂T0 ∩ T(S) with exits
  z_in ∈ T0 and z_out ∉ T0: u_S(z_in) + u_S(z_out) = 0 (Lap g(x) = 1 by W). So MT0 at z_in ⟺ u_S(z_out) <= 0. That
  is the split-SG sign again.
- So comparison reduces MT0 to the same one-step sign statements as SG (sec. 3.3). It cannot produce them.

### 4.2 SE/SG: the same local data with different values

- After F0, every residual case of SE and SG is "two exits, one linear equation":
  - u(y1) + u(y2) = 0 at SG corners and at SE-ii two-exit points with Lap g(x) = 1;
  - u(y1) + u(y2) = 1 at SE two-exit points with Lap g(x) = 0.
- A comparison argument can use only:
  - (i) integrality;
  - (ii) u_P = 0 on T(P);
  - (iii) Lap g and Lap G_P off U + Λ (so also F0);
  - (iv) recurrence, i.e. Prop. E.
- **Explicit configuration [cert] (`cmp_cousin.py`, GHOST lines).** Take C0 = (28, 49+20i) and x = (3, 0) (L24
  coordinates). Here x is interior to T0, inside the C = 9 subtile S9 = (9, 17+6i), where:
  - P is the depth-2 unit piece (1, 1) owning the SW square at x;
  - a C = 4 sibling piece owns the other three squares.
  At this x:
  - Lap g(x) = 1 (x is a k = 2 point of S9's own decomposition);
  - Lap G_P(x) = 1;
  - u_P = 0 at x, x - e1 and x - e2 (T(P));
  - u_P at the two exits x + e1, x + e2 is **{-1, +1}**.
  This is exactly the local picture of an SG corner: S owns one square at x ∈ ∂T, Lap g(x) = Lap G_S(x) = 1, two
  exits, sum 0. At the SG corners the values are (0, 0) (2,944 of 2,944 to c = 150).
- Counts:
  - "one-square corner of a piece at a point with Lap g = 1": depth-2 pieces give (-1, +1) at 912 points and (0, 0) at
    7,504 (c <= 150);
  - every depth-0 and depth-1 corner gives (0, 0).
- Both functions satisfy (i)-(iv). Prop. E holds for every u_P, and E1 finds no finite level-set components for any
  of them.
- **Conclusion.** No argument built only from (i)-(iv) at and around x can prove SG at corners, or (LS) at two-exit
  seam ends. It would prove the false (0, 0) at the depth-2 configuration too.

What separates the two configurations is not analytic:
- at an SG corner, the other three squares belong to a **different tile** across the web, and g is glued across it
  by quasi-periodicity (Lemma 10.1);
- in the counterexample they belong to a **sibling** inside the same tile.

A proof of the sign must therefore use cross-tile information, through Lemma 10.1, (M)-type chains or boundary
strings. That is exactly the configuration where L24's induction stalls (LAP.md sec. 8, "a seam of one tile ending
where an adjacent tile sits").

The same split appears in L24's own data:
- F holds for L/R/S pairs and fails for cousin pairs (`pairsall_200.log`);
- MT0 holds at depth 1 and fails at depth 2 (`mt0deep_100.log`).
The sign is a property of the hierarchy level and the adjacency type, invisible to the Laplacian.

### 4.3 Why the maximum principle cannot pin 0 versus 1

Prop. E is the strongest pointwise statement comparison gives: no finite level-set component avoids U + Λ.
- **At a junction**, the component of the exit y in {u_A >= 1} always reaches infinity and contains other points of
  U (N4, all 1152 junctions to 300). A Lemma C fence around y with values <= 1 would need values of u_A off T(A),
  and those are the unknowns.
- **At a seam end off U + Λ**, the values that F0 does not fix (the two-exit cases) are one step from T(A). A fence
  separating y from both infinity and U + Λ always crosses points where u_A is an instance of the same open sign
  statement.

So comparison is circular here in the precise sense that every fence passes through the unknowns.

## 5. What this changes for H(c)

1. **SE is not an independent input.**
   - At one-exit seam ends, SE-i and SE-ii follow from the Lap g values: from IH, W, K2 off U + Λ, and from
     Lemma 10.3 for C0 itself at U + Λ.
   - At two-exit seam ends they follow from the Lap g values plus the local sign (LS).
   - So in H(c), SE-i and SE-ii can be replaced by **(LS)**: u_A >= 0 at the exits of x.
   - At U + Λ, SE is (LB). Using SE to prove (LB) is circular unless SE is proved by some route that never computes
     Lap g at U. Neither the boundary-string route nor descent has such a route yet.
2. **SG needs only its two-exit cases** (corner and split), and those are the same sign. One-exit SG is [proved].
3. **MT0 reduces to ∂T0 ∪ U** (c4 = 0, given R, K2). On ∂T0 it is again the split-SG sign.

So the analytic core of H(c), as far as comparison can see, is **one sign statement: u_P >= 0 at a neighbour one step
off T(P), at points where T(P) has a convex corner (two exits).** It holds for depth-0 and depth-1 pieces and fails
for depth-2 pieces inside a tile (sec. 4.2). Its proof needs cross-tile (quasi-periodicity / chain) information.

Inputs used above: W(C0) and W(C') (given (M), FD-ID); K2 (chain existence, L25); IH (R12 F10); Def. 9.3 restriction
[cited, `d.O0`]; Lemma 10.1 [cited, `l.periodic`]; L21's Mass Lemma (H connected) [cited, refereed R12 sec. 1.8];
Lemma C (L16) [proved there]; R(C) [cert] / [conjecture].

## 6. Files

| file | what | log |
|---|---|---|
| `cmp_test.py K [MARG]` | N1 superharmonicity, N2 recurrence (patterns, g on int T0), N3 sign/size of u_S on T0, ∂T0, U and one step outside, N4 superlevel component of the junction exit | `cmp_test_300.log`, `cmp_test_600.log` |
| `cmp_extremum.py K [MARG]` | E1 finite level-set components of u_S, E2 of G_S - G_S', T1 tightness on ∂T0 and at U | `cmp_extremum_300.log` |
| `cmp_flux.py K [DMAX]` | Lemma F0 at every seam end of L24's `seamend.py` enumeration and every SG configuration of `sginherit.py`; tables of sec. 3.2-3.3 | `cmp_flux_300.log` |
| `cmp_sg.py K` | F0 at every SG configuration, generic and FD tiles (sec. 3.5) | `cmp_sg_300.log` |
| `cmp_recur.py K` | the naive "isolated defects" criterion for R(C) (fails: P = -2 occurs, adjacent P <= 0 points everywhere) | `cmp_recur_300.log` |
| `cmp_cousin.py K [DMAX]` | GHOST: u_P at the two exits of one-square corners (the sec. 4.2 configuration); pair table for cousins | `cmp_cousin_150.log` |

All scripts import L24's `l24common.py` (and `seamend.py` for the piece trees), run from a scratch copy.
