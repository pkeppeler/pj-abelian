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
| SE-i, SE-ii at seam ends with one exit (N(x) \ T(A) = {y}) | dev = 1 - Lap g(x). So SE there is a statement about Lap g(x) only | **[proved] reduction to [cert] values of P_{C0}** (R13-6): 51,880 of the 115,008 seam ends to c = 300 (x off U + Λ; all 42,736 single-exit SE-ii instances among them) |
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
- What remains is a **sign** statement (LS): u_P >= 0 at a neighbour one step off T(P).
- **LS is pinned down (sec. 6).** It holds at every two-exit configuration without an "FD split step" on P's
  ancestor chain at x: 119,168 of 119,168 to c = 300, 0 conflicts. Every failure (11,336) has such a step.
- **Under that predicate, LS follows from SG and MT0** [proved reduction]. So the analytic core is SG (+ MT0) alone.
- **Obstruction (sec. 4.2).** At a split seam end of a Ford tile, the local data a comparison argument sees match an
  SG configuration, yet the values are (-1, +1). So the sign needs genericity, which comparison does not see.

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

**Corollary SE1 (one exit) [proved identity; the SE conclusions off U + Λ are a [proved] reduction to [cert] values of P_{C0}, R13-6].** If n_out = 1, then dev = G_A(y) - g(y) = 1 - Lap g(x).
- **x ∉ U + Λ.** Lap g(x) = P_{C0}(x) is known (sec. 1), so SE-i there ⟺ P_{C0}(x) ∈ {0, 1}, and SE-ii there ⟺
  P_{C0}(x) = 1. Both are statements about the explicit pattern at the point x. They are [cert] to c = 300:
  - every one-exit seam end off U + Λ has Lap g(x) ∈ {0, 1};
  - every one-exit SE-ii instance (A outside P, no common square, x not a piece centre) has Lap g(x) = 1
    (42,736 instances).
  So at these seam ends SE-i and SE-ii are a **[proved] reduction, from W, K2, the restriction and IH, to the [cert]
  values of P_{C0} there** (R13-6: the values P_{C0}(x) ∈ {0, 1}, and = 1 at the SE-ii instances, are not proved).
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

### 3.4 SG at generic and at Ford/Diamond tiles: where genericity enters

`cmp_sg.py 300` (log `cmp_sg_300.log`) runs F0 on every SG configuration of every tile T_C with 1 < c <= 300,
**FD tiles included**. W holds for FD circles (Lemmas 4.2, 4.6 + FD-ID [proved: L23 REPORT 11.26, referee R27 items 1-2 PASS WITH FIX; exact form "up to a grid rotation, a harmonic quadratic and affine terms"]), so F0 applies there too.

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
  obstruction of sec. 4.2 is what it must get past.
- **Split clause.** Let z_in be the exit inside T: the first vertex of ∂T past the seam end, in T(S') \ T(S).
  - F0 gives u_S(y) = -u_S(z_in), and u_S(z_in) = G_S(z_in) - G_S'(z_in), a pair difference of the two subtiles
    of T at a point of T. So **the split clause ⟺ G_S(z_in) = G_S'(z_in)** [proved equivalence].
  - The FD failure is exactly this difference being +1, with -1 at the outside exit. The failure is a statement
    about the two subtiles inside T, not about the outside.
  - Given MT0 (u_S >= 0 on T), the split clause ⟺ u_S(z_in) <= 0, an upper bound on a pair difference at one
    boundary point. Genericity must enter here and nowhere else in SG.

### 3.5 The integer maximum principle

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
- **Explicit configuration [cert] (`cmp_cousin.py`, GHOST lines; checked directly).** Take C0 = (28, 49+20i) and
  x = (3, 0) (L24 coordinates).
  - x ∈ ∂T0: T0 owns the NW and SW squares at x. Both lie in the depth-1 subtile S9 = (9, 17+6i), a **Ford** circle.
  - S9's decomposition splits them: a C = 4 piece owns NW, the unit piece P = (1, 1) owns SW. So x is a split seam
    end on ∂S9 = ∂T0.
  - P's two exits are x + e1 = (4, 0), outside T0, and x + e2 = (3, 1), in the C = 4 piece.
  At this x:
  - Lap g(x) = 1 (web) and Lap G_P(x) = 1;
  - u_P = 0 on T(P);
  - u_P at the two exits is **(-1 outside T0, +1 inside)**.
  Every local datum (i)-(iii) is that of a generic SG split or corner configuration, where the values are 0
  (2,944 of 2,944 one-square corners at depth 0-1 to c = 150, and all 1,152 generic splits to c = 300).
- Counts: one-square corners at points with Lap g = 1 give (-1, +1) at 912 points (all at depth 2) and (0, 0) at
  7,504 depth-2 points (c <= 150). Every depth-0 and depth-1 corner gives (0, 0).
- Both kinds of functions satisfy (i)-(iv). Prop. E holds for every u_P, and E1 finds no finite level-set component
  for any of them.
- **Conclusion.** No argument built only from (i)-(iv) at and around x can prove SG at corners/splits, or (LS) at
  two-exit seam ends. It would also prove the false value 0 at the configuration above.

What separates the two configurations is not analytic. The ancestor at which x is a split seam end is a Ford/Diamond
tile in the counterexample, and generic at the SG configurations. This is L24's FD failure of SG's split clause
(-1 for one of the two subtiles), transported down one level. Sec. 6 certifies that it is the only source of
failure.

A proof of the sign must therefore use the genericity of the tile whose decomposition splits at x. In practice that
means its explicit structure: L24's symbolic FD table, or the Annals gluing with non-FD parents. The Laplacian
cannot see it.

(Correction to the first version of this section, af578a5: there the configuration was described as an interior
seam point with a sibling owning three squares. A direct check shows x is on ∂T0 and the decisive feature is the
Ford split one level down.)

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

So the analytic core of H(c), as far as comparison can see, is **one sign statement, LS: u_P >= 0 at the exits of a
two-exit point.**
- Sec. 6 reduces LS (off FD split steps) to SG + MT0 on the ancestor chain.
- The core is therefore SG on generic tiles plus MT0, with the FD steps handled by L24's explicit table.

Inputs used above: W(C0) and W(C') (given (M); FD-ID [proved, L23 REPORT 11.26 / R27]); K2 (chain existence, L25); IH (R12 F10); Def. 9.3 restriction
[cited, `d.O0`]; Lemma 10.1 [cited, `l.periodic`]; L21's Mass Lemma (H connected) [cited, refereed R12 sec. 1.8];
Lemma C (L16) [proved there]; R(C) [cert] / [conjecture].

## 6. LS pinned down: the separating predicate and the reduction to SG + MT0

**Configurations.** P is a piece of depth >= 1 (to depth 3, around T0, generic C0). x ∈ T(P) has exactly two exits
(neighbours of x not in T(P)). LS(P, x) means u_P >= 0 at both exits. This class contains the SG corners and splits,
the SE two-exit points, and the sec. 4.2 configuration.

**Predicate φ(P, x) (local: it reads only the squares at x, the exits, and the ancestor chain of P).** Let
P = Q_0, Q_1, Q_2, ... be the ancestors, up to the level-0 tile, stopping below the first ancestor whose footprint
contains both exits. φ holds iff some step Q_j → Q_{j+1} in this range is an **FD split step**:
- Q_{j+1}'s circle is Ford or Diamond;
- Q_j owns only part of Q_{j+1}'s squares at x;
- some exit lies outside T(Q_{j+1}).

**[cert]** `cmp_ls.py 300 3` (log `cmp_ls_300.log`; also 150):

| φ | LS holds | LS fails |
|---|---|---|
| false | 119,168 | **0** |
| true | 32,216 | 11,336 |

So ¬φ ⟹ LS with no conflict. φ is necessary for failure but not sufficient. At an FD split only one of the two
subtiles gets -1 (L24), and which one is a property of the explicit FD odometer, not of ownership. The separating
data are local: radius 1 around x, plus the chain of ancestors at x. So this is **not** the unbounded-radius negative
that killed the automata.

**Proposition LS-red [proved].** Let P, x be as above with ¬φ(P, x), and z an exit. Let Q_m be the first ancestor
with z ∈ T(Q_m) (or the level-0 tile if none). Assume:
- SG (both clauses) for each generic tile Q_{j+1}, j < m - 1, and the one-owner clause for FD ones;
- MT0 for the circle of Q_m.
Then u_P(z) >= 0.

*Proof.*
1. Telescope:
   u_P(z) = Σ_{j=0}^{m-2} (G_{Q_j} - G_{Q_{j+1}})(z) + (G_{Q_{m-1}} - G_{Q_m})(z) + u_{Q_m}(z).
2. The last term is 0:
   - if z ∈ T(Q_m), because G_{Q_m} = g on T(Q_m);
   - if Q_m is a level-0 tile, because G = g on all of Z^2 for level-0 tiles (Lemma 10.1).
3. The terms j <= m - 2 vanish. For such j, z ∉ T(Q_{j+1}) and x ∈ ∂T(Q_{j+1}), and Q_j is a subtile of Q_{j+1}
   owning some of its squares at x. This is an SG configuration for the tile Q_{j+1}: Q_j and Q_{j+1} carry their
   global extensions G by affine transport of the canonical tile and its subodometer. So the term is 0:
   - by SG's one-owner clause if Q_j owns all of Q_{j+1}'s squares at x;
   - by its split clause otherwise. Then Q_{j+1} is generic by ¬φ, since an FD split step needs an exit outside
     T(Q_{j+1}), and z is one.
4. The term j = m - 1 is >= 0. z ∈ T(Q_m), Q_{m-1} is a subtile of Q_m, and MT0 for Q_m's circle, transported, gives
   G_{Q_{m-1}} >= G_{Q_m} on T(Q_m).
   - When Q_m is the level-0 tile, j = m - 1 is either this MT0 step (z ∈ T0) or another SG step (z outside every
     ancestor); either way it is >= 0. ∎

**Consequences.**
- **SE two-exit [reduced].** At seam ends with ¬φ, SE-i and SE-ii follow from F0, the Lap g values, SG and MT0.
- **With sec. 3.2, SE is no longer an input of H(c).** It is a consequence of SG + MT0 + Lemma 10.3 values, except at
  configurations with an FD split step. There the deviation is shifted by L24's explicit FD ε (L21's tower lemma
  says the same from the decomposition side).
- **Circularity.** At the top step (Q_m or Q_{j+1} a level-0 tile T0 + λ), LS for pieces of C0 uses SG and MT0 for
  C0 itself, not only for smaller circles. So H(c) must carry SG and MT0 at the current circle, proved before SE is
  used.

**Item 2 (prove LS under the predicate).** LS-red is the proof modulo SG and MT0. Comparison adds nothing beyond it:
- Prop. E (no finite level-set components) **is** proved from recurrence via Lemma C (sec. 3.5, E-up/E-down; both
  directions for pair differences). So E1/E2 are consequences of R(C), as asked.
- But E is satisfied equally by the failing FD configurations (sec. 4.2). So it cannot force the sign once φ is
  false. ¬φ is a statement about which ancestors are FD, which no Laplacian-level identity encodes.
- What remains is SG on generic tiles (the split clause genuinely needs genericity, sec. 3.4) and MT0 (reduced to
  ∂T0 ∪ U by E-down, and on ∂T0 to the split sign).

## 7. Files

| file | what | log |
|---|---|---|
| `cmp_test.py K [MARG]` | N1 superharmonicity, N2 recurrence (patterns, g on int T0), N3 sign/size of u_S on T0, ∂T0, U and one step outside, N4 superlevel component of the junction exit | `cmp_test_300.log`, `cmp_test_600.log` |
| `cmp_extremum.py K [MARG]` | E1 finite level-set components of u_S, E2 of G_S - G_S', T1 tightness on ∂T0 and at U | `cmp_extremum_300.log` |
| `cmp_flux.py K [DMAX]` | Lemma F0 at every seam end of L24's `seamend.py` enumeration and every SG configuration of `sginherit.py`; tables of sec. 3.2-3.3 | `cmp_flux_300.log` |
| `cmp_sg.py K` | F0 at every SG configuration, generic and FD tiles (sec. 3.4) | `cmp_sg_300.log` |
| `cmp_ls.py K [DMAX]` | LS at every two-exit configuration; the predicate φ (FD split step on the ancestor chain); sec. 6 | `cmp_ls_300.log` |
| `cmp_ch2.py K [--fd]` | independent CH certificate via L25's L*-chains (sec. 9.5); needs lines/L25 | `cmp_ch2_300.log`, `cmp_ch2_fd_150.log` |
| `cmp_sgm.py K [--fd]` | SG-CH: CH by global-extension values, telescoped level terms (sec. 9.3) | `cmp_sgm_300.log`, `cmp_sgm_fd_150.log` |
| `cmp_recur.py K` | the naive "isolated defects" criterion for R(C) (fails: P = -2 occurs, adjacent P <= 0 points everywhere) | `cmp_recur_300.log` |
| `cmp_cousin.py K [DMAX]` | GHOST: u_P at the two exits of one-square corners (the sec. 4.2 configuration); pair table for cousins | `cmp_cousin_150.log` |

All scripts import L24's `l24common.py` (and `seamend.py` for the piece trees), run from a scratch copy.

## 8. Relation to L24's Unit Lemma (LAP.md sec. 8.6, L24 01424ed)

**(a) + (b) ⟺ generic SG ⟺ (with FD-SG) UL1.**
1. [proved] At generic tiles, SG ⟺ (a) + (b), with (b) in its equality form G_S(z_in) = G_S'(z_in):
   - one-exit cases: F0, sec. 3.3;
   - corner: F0 gives u(y1) + u(y2) = 0, so SG ⟺ (a);
   - split: u_S(y) = -u_S(z_in), so SG ⟺ (b) with equality. The form (b) <= is equivalent only given MT0.
2. [proved, modulo the overlap convention] SG at all tiles (generic SG + L24's FD-SG) ⟹ UL1. Telescope
   G_T(y) - G_U(y) = Σ_l (G_{T^l} - G_{T^{l+1}})(y) along the chain.
   - Each level is an SG configuration for T^l: y ∉ T(T^l), so x ∈ ∂T^l, and T^{l+1} owns some of T^l's squares
     at x.
   - T^l owns at most two squares at x (with three, x would have no exit), so its squares lie in one subtile or two:
     the one-owner clause or the split clause applies.
   - Generic levels give 0. Ford levels give FD-SG's value, 1 at same-sign Ford seam ends, else 0. The sum is
     N_{T→U}.
   - Not checked by hand: a level where a square at x lies in both T_1^± (overlap) needs SG's split clause read with
     the overlap convention. L24's `ulcheck` certifies UL1 there.
   - UL1 ⟹ SG is L24's direction.
3. So UL1 is the same content as (a) + (b) + FD-SG. Comparison's contribution is the reduction of SG to the two
   one-vertex statements (a) and (b).

**Inputs at U + Λ (LAP.md sec. 6.2 warning).**
- LS-red (sec. 6) uses SG at the ancestors and MT0 at the first ancestor containing the exit. At the top step these
  are SG(T0) and MT0(C0). It never uses Lap g at U + Λ. MT0 at U gives the R2 side (Lap <= 1), not (LB). So **the
  sign LS is non-circular at U**.
- **The upper half of SE-i at x ∈ U + Λ is circular on the F0 route.** F0 gives dev = 1 - Lap g(x) - (other exit),
  which needs Lap g(x) at U, and that is (LB).
- UL2' (L24) expresses dev through a directional second difference Δ_ee g(x) whose three values come from explicit
  unit quadratics, not from Lap g at U. It is the non-circular replacement for that half. The comparison route does
  not supply it.

## 9. (A1): SG at generic tiles from a chain statement plus SG for smaller circles

**Assignment (orchestrator, after e4ae1b5).** Prove SG at generic tiles, i.e. (a) + (b), from piece data, without
Lap g at U + Λ, F, SE or |D| <= 1.

**Result.** No symbolic formula. Instead, an exact reduction of SG for the new circle to:
- a purely combinatorial chain statement (CH), of the same kind as (M) and K2 (L25's domain);
- SG for strictly smaller circles (the induction), including L24's FD-SG at Ford/Diamond levels.

CH holds at all 15,072 SG configurations to c = 300. The reduction fails, as it must, at Ford/Diamond tiles. The
overlap levels need no separate convention.

**Inputs used in this section (and nothing else):**
- the definition of pieces and global extensions: Def. 9.3 [cited, `d.O0`], affine placement; G_P = g on T(P);
- SG at strictly smaller circles: the one-owner clause at every tile, the split clause at generic tiles, and FD-SG
  (L24 LAP.md sec. 8.5) at Ford/Diamond tiles;
- CH below [cert].

Nothing about Lap g, no F, no SE, no |D| <= 1, no MT0.

### 9.1 The chain statement

**CH(T, x, S, y).** T is a level-0 tile (T0 or a neighbour), x ∈ ∂T, S is a subtile of T owning at least one of T's
squares at x, and y ∈ N(x) \ T(T). Then there is a **chain** (pieces of T0 and its six neighbours, of one circle,
all with the same global extension G') such that:
- some member P1 lies in S's hierarchy (S itself allowed) and has x ∈ T(P1);
- some member P2 has y ∈ T(P2);
- N_{S→P1}(x, y) = 0: no level between S and P1 is a Ford tile whose squares at x lie in two same-sign subtiles
  (L24's count, LAP.md sec. 8.6).

CH involves no odometer values. It is a statement about the tiles, their hierarchies and the left-lattice relations
that make pieces share a global extension (Lemma 0).

### 9.2 Reduction

**Proposition SG-CH [proved].** Assume SG for all tiles of circles c < c0 (generic: both clauses; FD: FD-SG values).
Then CH(T, x, S, y) implies G_S(y) = g(y).

*Proof.*
1. g(y) = G_{P2}(y) = G'(y) = G_{P1}(y), since y ∈ T(P2) and all members share G'. So
   u_S(y) = G_S(y) - G_{P1}(y).
2. Let S = Q_0 ⊃ Q_1 ⊃ ... ⊃ Q_m = P1 be the path in S's hierarchy. Then
   u_S(y) = Σ_{l<m} (G_{Q_l} - G_{Q_{l+1}})(y).
3. Each term is an SG configuration of the smaller tile Q_l:
   - y ∉ T(Q_l), because y ∉ T(T) ⊇ T(Q_l);
   - x ∈ T(P1) ⊆ T(Q_{l+1}) ⊆ T(Q_l), and x has the neighbour y outside, so x ∈ ∂T(Q_l);
   - Q_{l+1} is a subtile of Q_l owning at least one of Q_l's squares at x (a square of P1 at x).
4. Q_l's placed hierarchy is the affine image of the canonical tile of its circle. The image adds the same affine
   function to G_{Q_l} and G_{Q_{l+1}}, so the term equals the canonical SG quantity.
5. Value of each term, with c(Q_l) < c0 (induction):
   - if Q_{l+1} owns all of Q_l's squares at x: 0 by the one-owner clause. At FD tiles this is NOT covered by FD-SG,
     which is about the split clause (R13-5). The one-owner clause at FD levels has status: one exit [proved, SG1];
     Ford corners [proved, R13 sec. 2.2]; Diamond corners [cert]. (I2) must carry it (sec. 11.1);
   - overlap (corrected, R13-8). If both of Q_l's squares at x lie in T_1^+ ∩ T_1^-, each of T_1^± owns all of
     them, and the one-owner clause applies to whichever is on the path. In the **mixed** case (one square in
     T_1^+ ∩ T_1^-, the other in T_1^- only), T_1^+ owns only part. That step is covered at generic levels by SG in
     its "owns >= 1 square" form, which (I2) carries and CH quantifies over. At FD levels it cannot occur, by the
     Ford/Diamond layout;
   - otherwise Q_l's squares at x lie in two subtiles: 0 by the split clause if Q_l is generic, or by FD-SG unless
     Q_l is a same-sign Ford seam end, which N_{S→P1} = 0 excludes.
6. So u_S(y) = 0. ∎

The corner clause (a) needs only CH at one of its two exits: F0 (sum over the two exits = 0, sec. 3.3) gives the
other. That route uses W for the circles involved, so it is kept separate. The certificate below finds CH at both
exits individually anyway.

### 9.3 Certificates

`cmp_sgm.py 300` (log `cmp_sgm_300.log`): all 15,072 SG configurations of generic C0 <= 300.

| configuration | count | CH via one chain covering x and all exits | CH per exit |
|---|---|---|---|
| one-owner, 1 exit | 8,368 | 8,368 | - |
| one-owner, corner (2 exits) | 5,552 | 5,192 | the other 360: both exits, separately |
| split (b) | 1,152 | 1,152 | - |

- The 360 corners without a common chain are all triple points of the C0-tiling where T owns one square. These are
  the points where (M) uses the diagonal pair and drops T's one-square tile, so no (M)-chain contains a piece of T.
  Each exit is still reached by its own chain.
- Every level term is 0 (19,904 exit evaluations, 35,576 level terms; FD levels 18,104 of them, split levels
  3,896). So N_{S→P1} = 0 at every path found.
- The identity u_S(y) = Σ level terms is checked at every evaluation.
- Chains are found with P1 up to 4 levels below S. L24's sgchain (S itself in the chain) reaches only 1,728 of
  3,280. Telescoping through S's tower is what closes the gap.

**Control at Ford/Diamond tiles** (`cmp_sgm.py 150 --fd`, log `cmp_sgm_fd_150.log`).
- CH fails at 1,640 FD configurations: 1,136 straight one-exit, 144 corners, 360 splits. These include every
  configuration where FD-SG gives -1.
- Wherever CH holds at an FD tile, the route gives u_S(y) = 0, which is the true value (2,572 evaluations).
- So the route never yields a wrong value. It breaks exactly where it must. The FD web needs Annals Lemmas 4.2 / 4.6
  instead of (M), and the same is true here.

### 9.5 Independent certificate of CH (`cmp_ch2.py`)

Chains come from L25's combinatorial machinery (`lines/L25/l25common.py`, on the merged branch):
- pieces are L25's placed records;
- two pieces are linked iff they are L*-related (same circle, centroid difference in Λ_C \ {0}, slope difference
  A_C λ: LAP Lemma 0) and their footprints meet;
- chains are the connected components of that graph.
No odometer values are used. cmp_sgm instead groups by global-extension values. The neighbour placements are
±(v_i0, a_i0) from `annals_odo.vi0`. The N = 0 count is computed from labels: Ford levels whose squares at x lie in
two subtiles of the same sign.

| run | configuration (per exit) | CH found, N = 0 | CH not found |
|---|---|---|---|
| generic, c <= 300 (`cmp_ch2_300.log`) | one-owner, 1 exit | 8,368 | 0 |
| | corner, per exit | 11,104 (= 5,552 × 2) | 0 |
| | split | 1,152 | 0 |
| FD control, c <= 150 (`cmp_ch2_fd_150.log`) | one-owner, 1 exit | 1,164 | 1,136 |
| | corner, per exit | 1,192 | 88 |
| | split | 416 | 360 |

**Agreement with cmp_sgm (sec. 9.3).**
- Generic: both find CH at all 15,072 configurations (20,624 exit evaluations), so 0 disagreements.
- FD control: the failure counts coincide category by category: 1,136 one-exit; 88 corner exits (cmp_sgm's 44 + 44
  single-exit misses among its 144 corners); 360 splits.
- Wherever CH holds, N = 0 in both.

Where the two searches differ: cmp_ch2 uses only L*-links between pieces whose footprints meet, so its chains are
the ones Lemma 0 produces. That is the form a proof of CH (L27) has to produce.

### 9.4 What this does and does not settle

- **(A1) is reduced to CH + induction.**
  - SG at generic tiles has no analytic content beyond SG at smaller circles and FD-SG.
  - The remaining input CH is combinatorial: chain existence at web points, in the per-exit form with a member in
    the subtile's tower. It is the same kind of statement as (M) in chain form and K2, which L25 owns.
  - It needs exactly the two features found earlier: the tile is generic (CH fails at FD), and the neighbour across
    the web is a different tile (the chain uses Lemma 10.1's quasi-periodicity through left-lattice adjacency).
- **Not done.** A proof of CH. And no symbolic formula for G_S - G_S' at z_in, which the orchestrator suggested.
  The chain route makes that formula unnecessary if CH is proved, since it gives the value 0 directly.
- **Circularity.** None. SG-CH uses SG only at strictly smaller circles, and CH has no odometer content. W, K2, MT0,
  Lap g at U, F, SE, |D| <= 1: none is used.
- **Relation to (M).** CH is weaker than (M) in chain form in one way and different in another.
  - Weaker: CH needs the chain to cover only x and the exit, not all of N̄(x).
  - Different: CH needs a member in S's tower at x. (M) only covers vertices, so its members need not own T's square
    at x.
  - Data to c = 300: of the 14,712 configurations reached by one chain covering x and all exits, that chain also
    covers all of N̄(x) in 12,928 and does not in 1,784.
  - The 360 triple-point corners need the per-exit form.
  - So CH is a separate combinatorial ask for L25, close to but not implied by (M) as certified.

## 10. Does Lemma 10.3(C) for the tile's own circle help SG(C)? (orchestrator, after L24 M2)

Scheme: Lemma 10.3(C) ⇐ SG(C') for C' < C (+ FD-SG, JC, K2, Mass, W). So SG(C) may use Lap g_C = P_C on all of
Z^2. Question: which clauses of SG(C) become easier?

**Answer: none of (a), (b) shrinks. The remaining content is still exactly (a) + (b), equivalently CH (sec. 9).**
1. **SG configurations never see the new Laplacian values.**
   - F0 at x ∈ ∂T uses only Lap g_C(x) and Lap G_S(x). Both are 1 by W(C) and W(C_S), which were available before.
   - The values Lemma 10.3(C) adds are at C's interior junctions and centre (U(C)), which are not on ∂T.
   - The one-exit cases were already proved (sec. 3.3). Corner: u(y1) + u(y2) = 0, as before.
2. **(a) and (b) do not involve g at all.**
   - (b) is G_S(z_in) = G_S'(z_in), with S, S' subtiles of T.
   - In (a), the exits y_i lie outside T, where g = G_R for the piece R of a neighbouring tile T + v owning y_i. So
     (a) is G_S(y_i) = G_R(y_i).
   - Both are equalities between global extensions of smaller circles, placed by the Def. 9.3 / Lemma 10.1 data.
     Lemma 10.3(C) is a statement about g_C and constrains neither side.
3. **LS-red within C's world is circular for SG.**
   - For a depth-1 subtile S and an exit y outside T, the telescope reaches T after one step:
     u_S(y) = (G_S - G_T)(y) + u_T(y), with u_T ≡ 0.
   - The one term is SG(T) itself.
4. **What does improve: MT0(C).**
   - With Lap g_C known at U(C), E-down (sec. 3.5) runs on Y = int T with no exceptional points, given R(C), a
     property of the now-known pattern P_C ([cert]).
   - So MT0(C) ⟺ MT0(C) on ∂T: the U part disappears.
   - On ∂T, MT0 at the first point past a split seam end is again the split sign (b) (sec. 4.1). So nothing new for
     SG.
5. **Nothing needs SG(C) before Lemma 10.3(C).**
   - SG-CH (sec. 9) uses SG only at tiles in S's hierarchy, whose circles are strictly smaller than C, plus the
     combinatorial CH.
   - F0, SE1, SG1 use W only.
   - LS-red (sec. 6) uses SG(T0) and MT0(C0) at its top step. It is needed only for SE, and SE is no longer an input
     of the chain once L24's M2 proves (A2) from (A1) directly. If it is ever used, it must come after SG(C0) and
     MT0(C0).

## 11. The consolidated induction scheme (orchestrator request; to match L24 LAP.md sec. 8.8)

(Requested as "sec. 10". Sec. 10 already holds the Lemma 10.3(C)-inside-SG(C) analysis, so the scheme is here.)

Notation: B is the set of circles. Stage C handles one circle, and every circle used at stage C has strictly smaller
curvature, so the induction on c is well founded. The canonical tile is T = T_C, g = g_C. A **piece** is an iterated
subtile of T or of one of its six neighbours T + v_{i0}, with global extension G_P (LAP sec. 1).

### 11.1 The statement carried, IND(C)

- **(I1) Lemma 10.3(C), full form:** Lap g_C = P_C on all of Z^2 (R12 F10). It contains W(C): Lap g_C = 1 on
  ∂T + Λ.
- **(I2) SG(C):**
  - C generic: for x ∈ ∂T, y ∈ N(x) \ T(T), and S a subtile owning some of T's squares at x, G_S(y) = G_T(y).
  - C Ford/Diamond: the values of FD-SG (LAP 8.5) for the split clause, AND the one-owner clause (value 0)
    (R13-5). The one-owner clause at FD tiles has status: one exit [proved, SG1 = F0 + W]; Ford corners [proved,
    R13 sec. 2.2]; Diamond corners [cert, `cmp_sg.py`: all FD one-owner corners give (0, 0)].
  - Every placed piece of circle C inherits (I2) by affine transport (sec. 9.2, step 4).

### 11.2 Stage C, assuming IND(C') for all c' < c

**Base circles.**
- Units: Lap ≡ 1 (period sum c·tr A = 1); SG is vacuous (no subtiles).
- Ford/Diamond:
  - (I1) from Annals Lemmas 4.1, 4.2, 4.5, 4.6 [cited] with FD-ID [proved: L23 REPORT 11.26, referee R27 items 1-2 PASS WITH FIX; exact form "up to a grid rotation, a harmonic quadratic and affine terms"];
  - (I2) = FD-SG [proved, L24 8.5, from the sec. 4 formulas].

**Generic C, in this order:**

| step | proves | uses at stage C (beyond IND(C'), c' < c) | inputs from IND(C') |
|---|---|---|---|
| 1 | W(C) | **(M)(C)** in chain form [comb]; Lemma 2 [proved] | W(C') for the chain circle |
| 2 | Lap g = P at points interior to a subtile | Def. 9.3 restriction [cited] | (I1) for the parents |
| 3 | Lap g = 1 at k = 2, non-centre points | **K2(C)** [comb]; Lemma 2 | W(C') for the chain circle |
| 4 | (LB) at the four junctions and the c4 = 0 centre | **JC(C)** [comb]; N <= 1 [proved, FD-ID layout]; L24's 8.8 theorem (telescoping + Lemma 1 for A) | (I2) for every tile on A's tower (all circles < c, FD-SG at Ford levels); W(C_A) for Lemma 1 |
| 5 | (I1) for C | Mass Lemma [proved, L21; refereed R12]; period sum (Lemma 10.1, (1.3)); **no generic k >= 4 point (NK4)** [proved, L21 K3.md sec. 1.1: Lemma 4T + Cor. 1; PASS, R12 addendum 2; given cited Lemma 6.1 (with L23's edge-graph fix) and Claim 7.7 `c.applytop`]; R12 sec. 2.2 / LAP 6.1 counting | steps 1-4 |
| 6 | (I2) for C | **CH(C)** [comb]; Prop. SG-CH (sec. 9.2) | (I2) for every tile in S's hierarchy (circles < c; FD-SG at FD levels) |

Step 6 does not use steps 1-5. It can run at any point of the stage.

### 11.3 No statement at stage C is used before it is proved

- **SG(C)** (step 6) is used nowhere at stage C.
  - Step 4 telescopes along A's tower. A is a subtile of T (c_A < c), so every tile there has circle < c.
  - Step 6 telescopes along S's tower, which also has circles < c.
  - SG(C) is first used at later stages, for pieces of circle C inside larger tiles.
- **Lemma 10.3(C)** (step 5) is used nowhere at stage C.
  - Steps 1-4 compute Lap g_C at given points from W and Lap of smaller circles' extensions (Lemma 1, Lemma 2). They
    never take Lap g_C at U as an input.
  - Step 6 does not involve Lap g_C at all (sec. 10).
- **W(C)** (step 1) needs only (M)(C) and W of smaller chain circles. It is used at stage C only in step 5, where ∂T
  supplies the period's web values. Lemma 1 / Lemma 2 at steps 3-4 use W of the piece's circle (< c), not W(C).
- **F0** (sec. 3.1) is not used in the main line.
  - It is Lemma 1 rewritten for a piece P, and needs W(C_P) only.
  - In step 4 its one-exit case is exactly L24's "Lemma 1 for A", with W(C_A) from IND(C').
  - F0 for a level-0 tile would need W(C) (step 1). Nothing in steps 1-6 uses that.
  - Its other uses (SG1, the corner shortcut, SE1, LS-red) are alternatives, not needed once CH and JC are inputs.

### 11.4 Inputs, classified

**Combinatorial (no odometer values; certified, open in general):**

| input | owner | cert |
|---|---|---|
| (M)(C) in chain form, web points | L25 | thickweb, c <= 400; W itself to 1500 (R12) |
| K2(C), k = 2 points | L25 | thick, c <= 600 |
| JC(C), junctions and c4 = 0 centre | L27 / L21 | junit_tc, c <= 300 (600 in progress) |
| CH(C), SG configurations, per exit | L27 | cmp_sgm, c <= 300 (15,072 / 15,072) |

**Cited Annals statements (checked against the LaTeX by R12):**
- Def. 9.3 `d.O0` (subodometers, restriction, placement);
- Lemma 9.2 `l.gluing`;
- Lemma 9.4 `l.Oancestor` (iterated subtiles are tile odometers, so pieces are well defined);
- the uniqueness sentence after Lemma 9.5 (for Lemma 0);
- Lemma 10.1 `l.periodic` with `e.ai0vi0` (Lemma 0; level-0 tiles have G = g; period sum);
- (1.3) (tr A_C = 1/c);
- Lemmas 4.1, 4.2, 4.5, 4.6 and Props. 5.4, 5.5 (FD base; FD-SG);
- for the Mass Lemma and the partition of int T: Lemma 7.3 (T1, T2, T6), Thm. 7.4, Lemma 6.1 `l.topological`,
  Claims 7.6, 7.7, 7.9.
- Lemma 9.6 `l.induct-adjacency` is not used at the top level of the scheme. It **does enter through K2's proof**:
  L25's CHAINS.md (13db1b7) proves K2 via DIAG, which uses Lemma 9.6.
  - L25 found 9.6 false for Ford tiles. It is only certified per circle at generic tiles.
  - Correction (R13-7): DIAG also decomposes Ford pieces, and there it rests on (DF) instead of 9.6. So K2 and (M)
    depend on (DF) as well as on 9.6 at generic tiles. No conclusion changes. (DF) is reduced in `DF.md` to the
    static statement (CC') / (CJ) [cert].

**Proved combinatorial input:** NK4 (no generic k >= 4 point in W; also k(cent) = 2 when c4 = 0). L21 K3.md
sec. 1.1 (Lemma 4T, Cors. 1-2) [proved; PASS, R12 addendum 2; given cited Lemma 6.1 `l.topological` with L23's edge-graph reading, and
Claim 7.7 `c.applytop` with its verification of (P.ints)]. Earlier versions of this table listed it as open.

**Exact hypotheses of the step-4 inputs (L24's wording, LAP 8.8):**
- **JC(C).** Let x be a junction of T (k = 3, no overlap square at x), or cent T when c4 = 0. Let A be a subtile
  owning two squares at x (at the centre, either one), y the neighbour across the seam between the other two, and
  e = y - x. Then some piece P strictly below A on A's tower at x, with x, x - e ∈ T(P) and y ∉ T(P), satisfies
  G_P = G_Q for a piece Q with x, y ∈ T(Q) (same circle, identical global extension). P and Q may come from T's
  hierarchy or from the neighbours'.
- **N <= 1.** For any chain of pieces T^0 ⊃ T^1 ⊃ ... through x (each a subtile of the previous) with y ∉ T(T^0),
  at most one level is a Ford tile whose squares at x lie in two same-sign subtiles. It uses only FD-ID for the
  Ford tile layout (Lemma 4.1: E_i squares; E1 ∩ E2 and E3 ∩ E4 inside [1, q-1]^2), and the fact that Ford pieces
  have only Ford or unit subtiles.
- **Lemma 1 for A at step 4** needs W(C_A) and that y is A's only exit at x. At a junction A owns two adjacent
  squares on the -e side, so y is the only exit. At the c4 = 0 centre the arcs are (2, 2), and the same holds.

**FD-ID** (sec. 4 odometers = sec. 9-10 odometers for FD circles, up to a grid rotation, a harmonic quadratic and affine
terms): **[proved]**, L23 REPORT 11.26, referee R27 items 1-2 PASS WITH FIX (2026-12-13). Previously [cited, implicit] +
[cert to 1500]; the certificate stands as a cross-check.

**Project results used [proved]:**
- Lemmas 0, 1, 2 (LAP 1; R12 1.1);
- the Mass Lemma (L21; R12 1.8);
- the counting reduction (LAP 6.1; R12 2.2);
- FD-SG (LAP 8.5);
- N <= 1 and the (A2) theorem (LAP 8.7-8.8);
- Prop. SG-CH (sec. 9.2).

**Not used anywhere in the scheme:** F, SE-i/ii, |D| <= 1, MT0, GR, (*), 10.2-GA, R(C), Prop. E, LS-red, UL2, the
comparison/maximum-principle results of secs. 2-6. Those remain diagnostics and alternative routes.

**Conclusion.** Given the four open combinatorial inputs (M), K2, JC, CH (NK4 is proved; FD-ID is now proved, L23 REPORT 11.26), Lemma 10.3 holds for every
circle, with every step [proved] or [cited]. **No analytic statement remains open in this scheme.**
