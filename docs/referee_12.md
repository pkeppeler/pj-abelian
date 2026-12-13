# Referee 12: audit of the Lemma 10.3 repairs (L24 `LAP.md`, L21 `R2_upper.md`)

Objects: `lines/L24/LAP.md` secs. 1-6 and `lines/L21/R2_upper.md` secs. 2 and 4, at commit a580779.
Source: Levine-Pegden-Smart, arXiv 1309.3267v4 ("Annals"), `gamma.tex`, fetched into a scratch directory outside the
repo. Only labels and short phrases are quoted here.

Labels: **[proved]** = every step checked by hand here; **[cert]** = machine, with script and log; **[cited]** =
Annals statement, checked against the LaTeX.

Scripts (`analysis/referee_12/`) import only `analysis/referee_8/ref8_tiles.py`, and from it only `build` (tiles and
subtile shifts). The pattern recursion, the odometer, the alignment and every check are new code.
- `ref12_check.py`: own torus-toppling odometer and every bookkeeping check below. Log `ref12_check_1500.log`.
- `ref12_edges.py`: the edge fact E (sec. 1.4). Log `ref12_edges_1500.log`.
- `rerun_*.log`: L21's and L24's own scripts, rerun from a fresh clone.

## Verdicts

| Item | Verdict |
|---|---|
| L24 sec. 1: Lemmas 0, 1, 2 | **PASS WITH FIXES** (F1: Lemma 0 for unit circles) |
| L24 sec. 2: Theorem W, given (M) and the FD base | **PASS WITH FIXES** (F2-F4: the c_i = 1 citation, the intersection hypothesis, the FD identification) |
| L24 sec. 2: Lemma 10.2-GA [cert] and its consequence 10.2* | **PASS**. The certificate reproduces exactly; the deduction is correct |
| L24 sec. 2: K2 deduction (chain ⇒ Lap = 1) | **PASS** (chain existence not audited, out of scope) |
| L24 sec. 3: MT0 ⇒ R2 | **PASS** |
| L24 sec. 4: ghost-rule "equivalence" | **PASS WITH FIXES** (F5: it is one implication, not an equivalence; F6: an unstated edge fact, [cert] here) |
| L24 sec. 5: Lemma CNT and the period-sum corollary | **PASS WITH FIXES** (F7: CNT is proved only given the count (\*), which is [cert]; L21's Mass Lemma replaces it) |
| L24 sec. 6: reduction theorem | **PASS WITH FIXES** (F8-F11: missing hypotheses, (\*) used, the induction statement, the symmetry remark) |
| L21 sec. 2: Theorem R2-red | **PASS** |
| L21 sec. 4.2: Mass Lemma | **PASS** (by hand, every step; F12 is wording only) |
| L21 sec. 4.3: Route B (Theorem R2-B) | **PASS** |
| Combined chain (sec. 2 below) | **PASS**: airtight with the fixed hypotheses. Open and cited inputs are listed in sec. 2.4 |
| Annals citations (sec. 3 below) | All numbers and labels correct. One misattribution (F2) |
| Machine (sec. 4 below) | All checks **PASS** for all 4024 circles with c <= 1500. L21's and L24's scripts reproduce |

No FAIL. None of the fixes changes a conclusion. Two of them (F8, F9) change what the sec. 6 theorem must assume.

## 1. Item-by-item audit

### 1.1 L24 sec. 1: setup

- **Lemma 0 [proved, with F1].**
  - The proof is correct for c' > 1. In detail:
    - h_{P'}(x) = h_P(x - v) + a·x + β, with v the centroid difference and a the slope difference (uniqueness
      sentence after Lemma 9.5; slopes are additive under translation).
    - So G_{P'}(x) = g'(x - v - t) + (α + a)·x + const.
    - Lemma 10.1 with a_{j0} = A_{C'} v_{j0} (eq. `e.ai0vi0`, inside the proof of Lemma 5.2) gives
      g'(y - v) = g'(y) - a·y + const.
    - Hence G_{P'} - G_P is constant, and it vanishes on T(P) ∩ T(P').
  - **F1.** For c' = 1, left-lattice adjacency is undefined (Def. 9.3 treats unit circles as base cases, and
    adjacency needs a proper quadruple). Restate the hypothesis for unit circles as "slope difference =
    A_{C'}·(centroid difference)". The same computation then works, since A_{C'} is integral and g' is q_{A'} plus an
    affine function. This is the form the four-unit-tile case of (M) needs.
- **Lemma 1 [proved].** It is the identity Lap g(x) = Σ_y (G_P(y) + δ_P(y)) - 4 G_P(x), with δ_P = 0 on T(P).
- **Lemma 2 [proved].** All members of a chain share G', so g = G' on N̄(x). And x ∈ ∂T(P) gives
  x - t ∈ ∂T_{C'}.

### 1.2 L24 sec. 2: Theorem W

- **Induction.** It is well founded: W(C0) uses W(C') only for chain circles C' that are proper ancestors, so
  c' < c0.
- **Generic step.** The step "a member containing x lies in T0 or T0', and x ∈ ∂T0 ∩ ∂T0', so x is on its
  boundary" is correct. If x were interior to the member, all four squares would lie in T0 and x would be interior
  to T0.
- **F2 (citation).** The Moreover clause of Lemma 9.8 (`l.otile`) is stated only for c_i > 1. The c_i = 1 case
  ("four tile odometers for C_i = (1, 1+2z) ... cyclically left-lattice adjacent") is a sentence in the **proof of
  Lemma 10.2** (`l.web`), attributed there to the proof of 9.8. (M) as written in LAP.md merges the two. Cite both,
  and note that "cyclically left-lattice adjacent" for unit tiles needs the F1 reading.
- **F3 (hypothesis).** As quoted, (M) says only that N̄(x) lies in the union of the pair. Lemma 0 needs
  T(P) ∩ T(P') ≠ ∅.
  - In the Annals' proof the pair are touching string tiles, so the intersection is a path with at least 2 vertices,
    but the Moreover clause does not say so.
  - Fix: state (M) in the chain form ("a chain of one circle C', c' < c0, covers N̄(x)"). That is what
    `thickweb.py` certifies, and it is all the proof of W uses.
- **F4 (FD base).**
  - Lemmas 4.2 and 4.6 concern the sec. 4 functions g_pq and g_k. W and the sec. 6 reduction need them for the
    sec. 9-10 odometer g_C.
  - Props. 5.4 and 5.5 (`p.fordlattice`, `p.diamondlattice`) say the lattice and slope vectors are "exactly the
    vectors appearing in" Lemmas 4.1 and 4.5. With uniqueness of tile odometers (sentence after 9.5) and of gluing
    (Lemma 9.2), this identifies g_C with g_pq (resp. g_k) up to translation and affine terms. But it also needs
    "g_pq restricted to [0,q]^2 is a Def. 9.3 tile odometer with E_i as subodometers", which the Annals assert (sec. 7
    remark after Def. 7.1; proofs of 9.8 and 10.3) and never prove.
  - Status: [cited, implicit] + [cert]. L23 checks it to c <= 1500, and my W check (sec. 4) covers all 948 FD
    circles with c <= 1500.
  - List it as an explicit input.
- **Minor.** c = 1 is simpler as in L21: one vertex class and period sum c·tr A_C = 1. This removes the reference to
  L23's BASE check.
- **Status of W.** [proved] given (M) in chain form and F4.
  - (M)'s published justification is the one sentence LAP.md itself flags ("c_i > 1 implies no vertex lies in 4
    tiles"). That sentence does not show the neighbours of x lie in the string tiles. I agree with L24's caveat.
  - So (M) is effectively [cited, proof insufficient] + [cert] (chain form c <= 400; the statement W itself
    c <= 1500 below).

**10.2-GA / 10.2\*.**
- The deduction is correct: with all four squares covered, every edge xy is covered, so G_{p1} = G_{p2} on N(x) and
  g = G_{p1} on N̄(x). With x ∈ ∂T(p1), Lemma 2 applies.
- Note that S-pairs are counted in both orders in `pairs.py`: 155,456 = 2 × 77,728 ordered pairs.

**K2.** The deduction is Lemma 2. PASS.

### 1.3 L24 sec. 3: MT0 ⇒ R2 [proved]

- x ∈ int T0 has N(x) ⊂ T0, and some subtile S has x ∈ T(S).
- MT0 gives δ_S <= 0 on N(x). So Lemma 1 gives Lap g(x) <= Lap g_{C_S}(x - t) <= 1, by induction on all of Z^2.
- The web needs W (or just its upper half). This is stated.

### 1.4 L24 sec. 4: ghost rule

- **F5.** GR ⇒ Lemma 10.3 at k >= 2 non-overlap points is correct. The converse is not: Lemma 10.3 fixes only
  Σ_y δ_S(y), not the individual values (LAP.md's own last clause says as much). Replace "equivalence" with
  "GR implies Lemma 10.3 at k >= 2 points without overlap squares".
- **F6.** The count "the separating edges not at S's arc number k - 2" needs the following.

  **(E)** If x, y ∈ T(S) are adjacent, some square of S contains the edge xy.

  - Without (E), a y ∈ T(S) reached only through far squares would drop out of Lemma 1's sum while GR counts its edge.
  - (E) does not follow from I(S) being a disc: a U-shaped disc can have both ends of a non-carried edge on its
    boundary.
  - [cert] for every tile T_C with c <= 1500 (`ref12_edges.py`: 7,129,592 foot edges, 0 uncarried) and for every
    placed subtile (`ref12_check.py`, 8,813,808 edges, 0).
  - (E) is not used anywhere in the main chain. Only the GR equivalence uses it.

### 1.5 L24 sec. 5: CNT

- **(a) Pick equivalence [proved].** It needs exactly six triple points on ∂T0 and no vertex in four tiles
  (Thm 7.4 + the Moreover clause of Lemma 6.1 `l.topological` [cited]).
  - L21's equivalence is simpler and needs neither: interior vertices are pairwise inequivalent, every other class
    meets ∂T, and the index is c.
- **(b) Induction [proved given (\*)].**
  - Points with k <= 1 are interior to a subtile; points interior to a subtile have k <= 1; two subtile interiors
    meet only in int Q. I checked all three by hand, from the non-overlap of subtiles other than T_1^± (`c.applytop`)
    and Q = Q_4^- = S_4^+ (`c.doubledecomp` + T6).
  - The inclusion-exclusion step is correct: Σ_S c_S = c0 + c4 (Descartes), n = 6, and the overlap term is
    -(c4 - 1)[c4 >= 1], which is 0 for c4 = 1.
- **F7.** (\*) (Σ_{k>=2}(k - 2) = 4; "cent is a k >= 2 point iff c4 = 0") is only [cert] in LAP.md. Both are
  **proved** in L21's Mass Lemma: (J') gives Σ_W(k - 2) = n - 2, and the centre argument gives cent ∈ W iff no
  overlap. Cite L21. CNT is then [proved] for every C.
  - The finer claim "exactly four k = 3 points, no k = 4" remains [cert]. With F9 it is no longer needed.
- **Period-sum corollary [proved].** g - q_A - b·x is Λ-periodic (Lemma 10.1). Lap q_A = tr A_C = r = 1/c, from
  (1.3) and `l.closure` item "Δu ≡ trace A". The Laplacian of a periodic function sums to 0 over a period.

### 1.6 L24 sec. 6: reduction

The arithmetic is correct. Σ_period(Lap g - P) = 0, and Lap g = P at every point except the unknowns, so the unknown
values sum to Σ_U P. For generic C this is 0. Fixes:

- **F8.** The hypotheses list only K2 and (K3±). The proof also uses W (so (M)), the FD base (Lemmas 4.1/4.2,
  4.5/4.6, plus the F4 identification), and the sec. 9 restriction. List them.
- **F9.** The proof uses (\*) [cert] in two ways: "no other k >= 2 points" and, implicitly, "no k = 4 points".
  - (K3+) as stated is "Lap >= 0 at k = 3 points". A generic k = 4 point (P = -1) would be both unconstrained and
    of nonzero P, and the argument would break.
  - Fix: use L21's Mass Lemma for Σ_period P = 1, and state the one-sided input as **(LB) Lap g(x) >= 3 - k(x) -
    1[x = cent] at every x ∈ W with k >= 3, and at cent when cent ∈ W** (or uniformly <=). Then no count of k = 3
    points is needed, and the theorem is [proved].
- **F10.** The induction must carry the full statement "Lap g_C = P_C on Z^2". Lemma 10.3 alone does not give the
  values interior to subtiles of C_S at deeper levels. The proof uses the full statement, but the theorem and the
  induction hypothesis say "Lemma 10.3".
- **F11.** In the symmetry remark, "L_a + L_b = 0" holds only when c4 >= 1. When c4 = 0 the centre is also unknown:
  2(L_a + L_b) + L_cent = 0.

### 1.7 L21 sec. 2: Theorem R2-red [proved]

- Base cases: c = 1 (one class) and c = 4 (all c = 4 circles are Ford q = 2; `l.fordodo`, `l.fordlap`).
- Interior-to-piece points by restriction and induction on Z^2.
- Other points by (D): g_C(x) = g~_S(x), g_C <= g~_S on N(x), so Lap g_C(x) <= Lap g_P(x - t) <= 1.
- Correct as stated. (D) itself is out of scope.

### 1.8 L21 sec. 4.2: Mass Lemma [proved]

I checked every step by hand.
- **Equivalence with the period sum.** Correct.
- **Interior-to-subtile sum.** Σ(c_S - 1) - [Q](c4 - 1) = c - n + [Q], using |T0| = Σ|S| - [Q]c4 (K1) and T1.
- **Centre.**
  - Without overlap: ρ maps T_i^+ to T_i^-, so a square at c0, or c0 interior to a subtile, would force an overlap.
  - With overlap: Q is 90°-symmetric about c0, so c0 is not in W.
- **Euler on H.**
  - Faces: each region boundary ⊂ H, and every non-H vertex of int T0 is interior to a region, so the faces are the
    r region interiors plus the outer face.
  - Connectivity: each region ≠ Q meets ∂T0 at a vertex, which then lies on that region's boundary cycle, and
    ∂Q ∩ ∂A ≠ ∅.
  - So Σ(deg - 2) = 2r - 2.
- **Degrees.** Regions are discs, hence pinch-free, so a W point off foot(Q) has degree k. The two change vertices
  have degree k + 1 (from P1, refereed by referee 9). Other ∂Q vertices have degree 2, and there are no further
  H-vertices.
- **Boundary.**
  - The crosscut argument is correct: T0 \ R is a tile, hence edge-connected, and a second run would cut it.
  - So D = number of runs = n.
- **Result.** Σ_W(k - 2) = 2(n + [Q]) - 2 - 2[Q] - n = n - 2.
- **F12 (wording).** "c_0 ∈ int Q" should read "c_0 ∈ int I(Q)". When c4 = 1, Q is one square and c_0 is its centre,
  not a vertex. The conclusion c_0 ∉ W is unaffected.
- **Cited inputs:** T1 (with the overlap version T0 \ (T_1^+ \ Q_4^-) from referee 9), T2, Thm 7.4, `c.isolatetwin`
  (vertex form), `c.doubledecomp`, T6; project inputs K1, G3, and P1's change-vertex structure.

### 1.9 L21 sec. 4.3: Route B [proved]

- Lap g >= P pointwise:
  - on the web by LB2;
  - at k >= 2 points by LB1;
  - at interior-to-subtile points exactly, by restriction and induction.
- Σ_period Lap g = 1 (quasi-periodicity and tr A = 1/c). Σ_period P = 1 (Mass Lemma).
- A nonnegative periodic function with zero period sum vanishes.

## 2. The combined chain

### 2.1 Statement checked

For every C ∈ B, Lap g_C = P_C on Z^2 (hence Lemma 10.3 and Lap g_C <= 1). This follows from:
- **W**, which needs (M) in chain form and the FD base;
- **K2**;
- **(LB)** or its uniform reverse;
- the **Mass Lemma**;
- the sec. 9 restriction;
- the FD base cases.

### 2.2 Proof, as I would write it [proved]

Induction on c. Units: one class, Lap ≡ 1. FD circles: sec. 4 (Lemmas 4.1, 4.2, 4.5, 4.6) with F4.

For generic C0 (well founded: every circle used below is strictly smaller):
1. **W(C0)** from (M) and W of chain circles, which are proper ancestors.
2. **Partition of int T0** [proved, sec. 1.5]. int T0 is the disjoint union of:
   - points interior to a subtile (k <= 1);
   - W = {k >= 2}.
3. **Interior-to-subtile points.** Lap g = Lap g_{C_S}(x - t) = P. On int Q both subtiles give P_{C4}, consistently.
4. **k = 2, x ≠ cent.** Lap = 1 = P, by K2 + Lemma 2 + W(C').
5. **The unknowns.** The remaining points are exactly U = {x ∈ W : k >= 3} ∪ ({cent} ∩ W).
   - cent ∈ W iff c4 = 0 [proved, L21]. With overlap, c0 ∈ int I(Q); for c4 = 1 it is not a vertex at all.
   - So **"the unknowns are exactly the k >= 3 points and the centre" follows**, with the centre included iff
     c4 = 0.
6. **Sum.** Σ_U Lap g = Σ_period Lap g - Σ_known P = 1 - (1 - Σ_U P) = Σ_U P, using the Mass Lemma. The argument
   does not need Σ_U P = 0 (that would require there to be no k = 4 point, which is only [cert]).
7. **Conclusion.** Under (LB), Lap - P >= 0 on U with zero sum, so Lap = P on U.

### 2.3 Specific points asked about

- **Well-foundedness.** Yes. Every generic step uses only parents, C4, and chain circles that are proper ancestors.
  FD and unit circles are base cases at every level, not only at the bottom.
- **FD base.** It is used for W(C') of FD chain circles and for Lap = P on FD subtiles. Lemmas 4.2/4.6 give the web
  and junction values; Lemma 4.1/4.5 give the interior-to-E_i values. The g_C ≡ g_pq/g_k identification (F4) is the
  only implicit step.
- **The overlap Q.** It is handled correctly in both lines: int T_1^+ ∩ int T_1^- = int Q as vertex sets, and both
  restrictions give the C4 pattern. For c4 = 1, int Q = ∅ and the term is 0.
- **The centre.** It must be in U when c4 = 0. When c4 >= 1 it is either interior to Q (covered by induction) or
  not a vertex.

### 2.4 Inputs, final list

**Open (not proved for all c):**
1. **K2**: a covering chain with x on a member's boundary, at every k = 2, x ≠ cent point of every generic circle.
   [cert] c <= 600 (L24). The statement Lap = 1 there is [cert] c <= 1500 (mine).
2. **(LB)**: Lap g >= 3 - k - 1[cent] at every k >= 3 point and at cent when cent ∈ W, for every generic circle (or
   the uniform reverse inequality). [cert] c <= 1500 as equality (mine).
3. **(M) in chain form**: cited, but its published justification is insufficient (L24's caveat, L23 reviewing).
   [cert] c <= 400 in chain form (L24 `thickweb.py`); its consequence W is [cert] c <= 1500 (mine, all circles
   including FD).

**Cited (Annals, checked against the LaTeX):**
- Def. 7.1 `d.T0`; Lemma 7.2 `l.prototile`.
- Lemma 7.3 `l.tiling` T1 (including T0 \ T_i^± a tile, and the overlap version), T2, T3, T6.
- Thm 7.4 `t.Lambdatiling`, with Lemma 6.1 `l.topological`.
- Claims 7.6 `c.doubledecomp`, 7.7 `c.applytop`, 7.9 `c.isolatetwin`.
- Def. 9.3 `d.O0`, with the uniqueness sentence after Lemma 9.5; Lemmas 9.4 `l.Oancestor`, 9.5 `l.osym`.
- Lemma 10.1 `l.periodic`, with (1.5) `e.periodic` and `e.ai0vi0` (proof of Lemma 5.2 `l.lattice1`); (1.3) (A_C,
  trace 1/c).
- Lemmas 4.1 `l.fordodo`, 4.2 `l.fordlap`, 4.5 `l.diamondodo`, 4.6 `l.diamondlap`; Props. 5.4 `p.fordlattice`,
  5.5 `p.diamondlattice`.
- Implicit: the FD identification (F4), [cert].

**Project inputs (refereed elsewhere):** K1 (L21 P2), G3 (referee 8), P1's change-vertex structure (referee 9), the
overlap version of T1 (referee 9 sec. 2).

**Not needed** once F7/F9 are applied: L24's (\*) count, GR, MT0, 10.2-GA, (D).

## 3. Citations against the LaTeX

- I recounted the numbering from `gamma.tex` (theorem counter shared by all environments, reset per section).
- Every number and label in LAP.md's header, LAP.md's body and R2_upper.md matches:
  - Def. 9.1 `d.comp` … Lemma 9.10 `l.hasodom`;
  - 10.1 `l.periodic`, 10.2 `l.web`, 10.3 `l.interior`, Remark 10.4, 10.5 `l.maximal`;
  - 4.1 `l.fordodo`, 4.2 `l.fordlap`, 4.6 `l.diamondlap`;
  - 7.3 `l.tiling` (T1-T6), 7.4 `t.Lambdatiling`, 7.9 `c.isolatetwin`;
  - (1.5) = `e.periodic`.
- Hypotheses:
  - Lemma 9.8's Moreover clause needs c_i > 1, hence F2.
  - T6 needs c_1 >= c_2 > 1, which holds for generic circles (at most one unit parent).
  - Lemma 10.3's k counts boundaries of subtiles, where ∂ of a tile is the sec. 6 vertex boundary (points lying also
    in a square outside the tile). This is not the sec. 4 "distance < 2" boundary.
  - The two notions agree on the rectangles E_i and on [0,q]^2, which is all sec. 4 uses. They could differ on a
    tile with a one-square notch. Every project script uses the sec. 6 notion, as the Annals intend for secs. 7-10.
- The "no pinch" tile property cited in LAP.md sec. 4 is in the proof of Lemma 10.2, as stated.

## 4. Machine checks

### 4.1 Independent (`ref12_check.py 1500`, 312 s, PASS, 0 failures; all 4024 circles, 3076 generic, 948 FD)

**Odometer.**
- g = ceil(q_A + b·x) + ψ, with ψ the toppling odometer on Z^2/Λ, Λ = Z v10 + Z v20.
- Asserted along the way: |det Λ| = c, tr A = 1/c, A v_i0 integral.
- Aligned to T_C using **only** W and the restriction values, not the Lemma 10.3 formula. The alignment was unique
  for all 4024 circles.

| check | count |
|---|---|
| S1 Σ_period Lap g = 1 (holds by construction; toppling conserves the sum) | 4024 |
| R: every non-degenerate subtile restriction is the parent's own aligned odometer plus an integer affine function (units: g_U with twist Im z) | 22,348 subtiles |
| W: Lap = 1 on ∂T_C | 4024 |
| I: Lap at interior-to-subtile points = parent value, both owners on int Q | 4024 circles, 0 failures |
| K2: Lap = 1 at every k = 2, x ≠ cent point | 0 failures |
| U bookkeeping: 1 - #∂-classes - #K2 - Σ_I Lap (computed from the other points only) = Σ_U Lap = Σ_U P | 4024 |
| U generic: Σ_U Lap = 0 | 3076 |
| U values = 3 - k - 1[cent] | 4024 |
| M: own pattern P sums to 1 over a period; P = Lap g on foot(T_C) | 4024 |
| M: junction count Σ_W(k - 2) = n - 2 | 4024 (n = 6: 3126; n = 4: 898) |
| M: generic, cent ∈ W iff c4 = 0 | 3076 |
| E: uncarried foot edges of placed subtiles | 0 of 8,813,808 |

Shape of U:
- Generic circles: four k = 3 points (2808 circles), plus the centre with k = 2 when c4 = 0 (268 circles). No
  generic k = 4 point.
- FD circles: two k = 3 points (896); two k = 4 points (48 diamonds); the k = 4 centre (2, c = 4); the k = 2 centre
  plus two k = 4 points (2).

`ref12_edges.py 1500`: (E) holds on all 4024 canonical tiles (7,129,592 foot edges).

### 4.2 Reruns from a clean clone of a580779

| script | result |
|---|---|
| L21 `mass_check.py 1500 ref8` | identical to the committed log; PASS, 4024 circles |
| L21 `mass_check.py 1500 gtiles` | identical; PASS |
| L24 `counts.py 1500` | identical except timing; 3076 generic, n3 = 4, n4 = 0, Σ(k - 2) = 4, identity failures [] |
| L24 `pairs.py 300` | identical except timing; GA L 22,352 / R 19,680 / S 2 × 77,728, D01 312,128, 0 failures |

Logs: `analysis/referee_12/rerun_*.log`.

## 5. Summary for the orchestrator

- No FAIL. The reduction W + K2 + (LB) + Mass Lemma ⇒ exact Lemma 10.3 for every circle is correct and well founded,
  given the hypothesis list in sec. 2.4.
- The repairs needed are of statement, not substance:
  - Cite the c_i = 1 case of (M) to the proof of 10.2, and state (M) in chain form (F2, F3).
  - Make the FD identification an explicit input (F4).
  - In LAP.md sec. 6, replace (\*) by L21's Mass Lemma and (K3±) by (LB) at every k >= 3 point and at the centre
    (F8, F9).
  - Carry "Lap = P on Z^2" as the induction statement (F10).
- Open: K2 chain existence, (LB), and (M) (under L23's review). Everything else in the chain is [proved] or [cited].

## Addendum (after L23 d79637d and L24 3ae1984 / d9dfc1b, merged in 892287d)

Scope: the revised LAP.md sec. 2 ((M) with the hypothesis N̄(x) ⊆ T0 ∪ T0', and the "diagonal pair" at seam ends),
the new sec. 6.2 (pair lemma F, (J), corollary (K3+), Theorem 10.3), and the orchestrator's questions (a) and (b).
Sec. 8 (where F's induction stalls, SE) was read for context only. L21's new material is outside scope ((D)/K3.md).

### A.1 Theorem W, revised: PASS

F2 and F3 are resolved by the restatement: (M) now carries the hypothesis and is labelled [cert], not cited.

**The seam-end case [proved].**
- Setup. Let x ∈ ∂T0 lie in three tiles. No vertex lies in four tiles, and each tile's squares at x form one arc. So
  the cyclic owners are A, A, B, C, with C's square between B's and the second A square.
- C's square has exactly two edges at x: one shared with B's square, one with an A square.
- So all four edges at x belong to squares of A ∪ B, and N̄(x) ⊆ A ∪ B. The same holds dropping B instead of C.
- A and B touch, so B = A ± v_{j0}, and the slopes of g|A, g|B differ by ±a_{j0} (Lemma 10.1). The pair is
  left-lattice adjacent, and after a Λ-translation (with the roles swapped if the sign is minus) (M) applies with its
  hypothesis satisfied.
- x ∈ ∂A ∩ ∂B, so any chain member containing x has x on its boundary, and Lemma 2 + W(C') finish.
- When x lies in two tiles, all four squares are in A ∪ B, and the same argument applies.

**[cert] `ref12_seam.py 1500` (new, `ref12_seam_1500.log`), all 4024 tiles, PASS:**
- 557,664 boundary vertices: 533,520 lie in 2 tiles, 24,144 lie in 3 (= 6 per tile), none in 4.
- Every tile's squares at x form one arc, and every 3-tile split is 2,1,1.
- For each of the 48,288 diagonal pairs (both choices of the dropped tile) and each 2-tile point, N̄(x) lies in the
  union, and the two tiles differ by ±v_{j0}.

This also certifies the six-triple-points count used in CNT (a).

**Remaining fixes for W:**
- F1 (the unit-circle form of Lemma 0, used by the c_i = 1 clause of (M)) and F4 (the FD identification) still
  apply.
- The c_i = 1 clause should still be attributed to the proof of Lemma 10.2 (F2, citation only).
- **(M) moves to the open list**, per the orchestrator: true with the hypothesis, [cert] to c = 1500 (L23); its proof
  needs L23's diagonal lemma (S2), now owned by L24. It is not a cited input.

**Citation hygiene.** LAP.md cites `thickweb_1500.log`, which is not in the repo (only `thickweb_400.log`), and
`k3pair_600.log`, which is listed in `lines/L24/.gitignore`. Commit both, or cite the committed ranges (c <= 400 for
thickweb; c <= 150 for k3pair). See A.3 for my rerun of k3pair 600.

### A.2 Question (b): the corollary in sec. 6.2 [proved]

Claim: Lap g(x) = 1 + Σ_{y ∈ N(x) \ T(p1)} D(y). It is correct. Lemma 1 for p1 gives
Lap g(x) = Lap G_{p1}(x) + Σ_{y ∉ T(p1)} (g - G_{p1})(y), and:
- **W.** Lap G_{p1}(x) = Lap g_{C(p1)}(x - t) with x - t ∈ ∂T_{C(p1)} (x ∈ ∂T(p1) is part of (J)). So W(C(p1))
  gives 1. C(p1) is smaller than c0: p1 ≠ T0 because x ∈ int T0, and no neighbour tile contains an interior point
  of T0.
- **Every such y lies in T(p2).** (J) has N̄(x) ⊆ T(p1) ∪ T(p2), and pieces carry the restriction of g, so
  g(y) = G_{p2}(y) and (g - G_{p1})(y) = D(y).
- **F's hypothesis x ∈ T(p1) ∩ T(p2).** The statement of (J) omits it, but `k3pair.py` draws both pieces from those
  containing x (line 40). **Fix:** add "x ∈ T(p1) ∩ T(p2)" to (J).
- **The bound.** F kills covered edges, (J) leaves at most one uncovered y, and |D| <= 1 makes that term >= -1. So
  Lap g(x) >= 0.

### A.3 Question (a): does sec. 6 still need a count?

- **Proved, needs no count.** int T0 splits into points interior to subtiles and W = {k >= 2}, so the unknown set is
  U = {x ∈ W : k >= 3} ∪ ({cent} ∩ W). The centre is in W iff c4 = 0 (L21). So "(by (\*) there are no others with
  k >= 2)" is not needed for that part.
- **What is still needed.** (J), and hence (K3+), is stated and checked only at k = 3 points (`k3pair.py` line 35
  selects k == 3, plus the centre when k = 2).
  - A generic k >= 4 point would be in U with no bound. And Σ_U Lap = Σ_U P would then be negative, so the
    "each is 0" step fails.
  - The Mass Lemma (Σ_W(k - 2) = 4) does not exclude k = 4 points: two k = 4 points also sum to 4.
  - So sec. 6 needs exactly one of:
    - (i) "generic tiles have no k >= 4 point" ([cert]: `counts.py 1500`, and my `ref12_check.py 1500`: 3076 of
      3076 generic tiles have U = four k = 3 points, plus the centre iff c4 = 0); or
    - (ii) (J) stated for **every** x ∈ U, any k (so including k >= 4 and the centre for any k).
  - Neither is proved. Both are [cert] to c <= 1500: k = 4 points are absent, so (ii) holds vacuously there.
- **Recommended form: (ii).** It is the honest statement of what the pair search must deliver, and it makes the count
  a consequence. If Lap g >= 0 on all of U, then Σ_U Lap = Σ_U P <= 0 forces Lap = 0 and P = 0 on U. Hence no k = 4
  point, and the centre has k = 2.
- **Does (J) cover every k >= 3 point it needs?** Yes, under (i), as [cert] at c <= 150 (committed log, which I
  reran identically from a clean clone) and at c <= 600 (see below). Under (ii), its scope must be widened in the
  statement. In the computed range that changes nothing.
- **"Exactly four junctions".** Neither the reduction nor (J) uses it. Only LAP.md's prose and the symmetry remark do.
- **Sec. 6.1's hypotheses.** F8 (list W/(M), the FD base and the restriction) and F10 (induction on Lap = P over
  Z^2) still apply. F11 (the symmetry remark when c4 = 0) also stands.

### A.4 Theorem 10.3 (sec. 6.2): PASS as a reduction

- The chain is: W (sec. 2, via (M)) + K2 (chains) + corollary (F, (J)) + sec. 6.1 counting (the Mass Lemma, plus (i)
  or (ii) above) ⇒ Lap g_C = P_C for every C.
- I checked it end to end. It is well founded:
  - W(C0) uses smaller chain circles;
  - K2 and the corollary use W of piece circles smaller than c0;
  - the subtile values use induction.
- The status label should read **[proved] from F, (M), K2-existence, (J) on all of U (or (J) + "no k >= 4"), the FD
  base including F4, and the Mass Lemma**. Every input except the Mass Lemma, the cited Annals statements and the
  FD lemmas is [cert] only.

### A.5 Revised list of inputs (replaces sec. 2.4's "Open")

**Open, [cert] only:**
1. (M) with the hypothesis N̄(x) ⊆ T0 ∪ T0': [cert] c <= 1500 (L23); its proof needs (S2).
2. K2 chain existence: [cert] c <= 600 (L24 `thick_600.log`).
3. The junction bound. Either route closes it, and each is [cert] only:
   - the one-sided bound (LB) at every x ∈ U; or
   - F (pair lemma: [cert] depth <= 2 c <= 300, depth 3 c <= 200) + (J) on all of U ([cert] c <= 150 committed;
     c <= 600 per my rerun below).
4. If (J) is kept at k = 3 only: "no generic k >= 4 point" ([cert] c <= 1500).

**Cited and project inputs:** as in sec. 2.4, minus (M), plus the FD identification (F4, [cert]).

### A.6 Reruns for the addendum (from a clean clone of 892287d)

- `k3pair.py 150 k2 3`: identical to the committed `k3pair_150.log` apart from timing. Log
  `analysis/referee_12/rerun_k3pair_150.log`.
- `k3pair.py 600 k2 3` (691 s; its own log is gitignored in lines/L24). Log
  `analysis/referee_12/rerun_k3pair_600.log`.
  - All 3360 junctions (k = 3) and all 108 c4 = 0 centres have best bound 0, i.e. (J) holds.
  - k = 2 points: 20,896 have bound 1; 776 have bound 0 (these need K2's chains).
  - So the c <= 600 claim for (J) reproduces.
- `ref12_seam.py 1500` (A.1): PASS.

## Addendum 2: L21 `K3.md` sec. 1.1 (Lemma 4T, Corollaries 1 and 2)

Read against the cited statements as L23 records them: USES.md row 4 (c.applytop), REPORT sec. 5 (Lemma 7.3 /
Thm 7.4) and sec. 6 (Lemma 6.1, edge-graph footprints). I also re-read the Annals text of Lemma 6.1 (`l.topological`)
and the (P.ints) paragraph of the proof of Lemma 7.3.

| item | verdict |
|---|---|
| (1) Lemma 4T: "the intersection is a path" plus (P.ints), in the edge-graph reading | **PASS** |
| (2) Corollary 1, the foot(Q) case: k <= 3 at the change vertices | **FIX**. P1 Step 3 does not state it. The missing argument is short and given below, so the claim holds |
| (3) Corollary 2: parity of k(cent) when c_4 = 0 | **PASS** (one wording fix) |

### (1) Lemma 4T [proved, given cited Lemma 6.1 (L23's fix) and c.applytop]

- **The two readings agree on vertex sets.** (P.ints) counts vertices of foot(T) ∩ foot(T'). The induced footprint
  and the edge-graph footprint have the same vertex set (the corners of T's squares). So (P.ints), as verified in
  the Annals for every pair of Ẽ, holds in the edge-graph reading.
- **Lemma 6.1's conclusion in the edge-graph reading:**
  - two intersecting tiles form a pair in Ẽ;
  - their footprint intersection (common vertices and common edges) is a path.
- **The step.** If foot(X_1) ∩ foot(X_3) has two or more vertices, the path is connected and contains x, so some
  edge at x lies in both edge graphs. An edge at x is a side of exactly the two squares at x on either side of it. It
  is in X_1's edge graph iff one of those squares is in X_1, i.e. iff it borders NE (X_1's only square at x). The
  same holds for X_3 and SW. No edge at x borders both. So the intersection is {x}, contradicting (P.ints).
- **Conclusion.** Lemma 4T is correct. It is also exactly where the induced reading would fail: an induced footprint
  could contain a chord at x. L23 certifies that no chords occur (L61 = 0), so nothing changes in practice.
- **Dependency to record.** (P.ints) for Ẽ is verified in the Annals through Claims 7.5 and 7.6's touching pairs. L23
  (USES item 1) notes that this uses c.doubledecomp's triple part, which is ill-posed in 816 cases, and records
  c.applytop as OK with [cert] 1500. Lemma 4T therefore inherits c.applytop's status ("cited, with the fixes L23
  lists, [cert]"), not more.

### (2) Corollary 1, case x ∈ W ∩ foot(Q)

- **What P1 proves, and what it does not.**
  - Step 3 shows X = W ∩ foot(Q) ⊂ {x_0, ρx_0}, the two change vertices of J = ∂Q.
  - Steps 1-2 show that at a change vertex the two J-edges carry labels + and -: across one, the outside square is
    in A; across the other, in B.
  - Neither step mentions k or the number of subtiles at x. So "k <= 3 by P1 Step 3" is asserted, not proved.
- **Missing argument [proved].** Let y ∈ X, so y is a change vertex.
  - Q has 1, 2 or 3 squares at y, forming one arc (Fact 2).
  - It cannot have 3: the two J-edges at y would then both border the single non-Q square, and that square's label
    would be the same on both, so y would not be a change vertex.
  - So the squares at y are: one or two squares of Q, the square o_e ∈ A, the square o_{e'} ∈ B, and (if Q has only
    one square) one more square m.
  - Every subtile whose footprint contains y owns a square at y. The squares of Q, A and B all belong to T_1^+ ∪ T_1^-.
  - So at most one square at y, namely m, lies in a subtile other than T_1^±. Hence k(y) <= 3.
  - The argument uses (E) (P1 input (d)) through the labels.
- **Fix.** Replace "(P1, Lemma P1-core Step 3 and the change-vertex structure), so k <= 3" with this argument, or
  with a pointer to it.
- **The other case** (x ∉ foot(Q)) is correct. A square at x lies in two subtiles only if it is a square of Q, which
  would put x in foot(Q). Squares of T_1^+ outside Q lie in T_1^+ \ Q_4^-.
- **Wording.** When c_4 = 0, Q_4^- is degenerate and its footprint is a single point, which can be the centre. The
  dichotomy should be "some square at x lies in Q" versus "none does" (with Q = ∅ when c_4 = 0), not "x ∈ foot(Q)".
  For c_4 = 0 the first case applies at every x, and T̃ is the subtile tiling itself.

### (3) Corollary 2 [proved]

- With c_4 = 0 there is no overlap, and cent ∈ W (L21 Mass Lemma, "the centre", audited above).
- ρ (rotation by 180° about cent) fixes cent and maps T_i^± to T_i^∓, so it permutes the subtiles through cent with
  no fixed point (T_i^+ ≠ T_i^- as square sets, since they do not overlap and both are non-empty). The orbits have
  size 2, so k(cent) is even.
- k(cent) >= 2 because cent ∈ W, and k(cent) <= 3 by Corollary 1 (first case, with the wording fix above). So
  k(cent) = 2.
- Sound.

### Consequence for the open list

- With fix (2) written in, "no generic k >= 4 point" and "k(cent) = 2 when c_4 = 0" are [proved].
  - They rest on cited Lemma 6.1 (with L23's edge-graph fix), c.applytop (status as L23 records it: proof with
    listed fixes, [cert] 1500), P1 (refereed by referee 9) and the Mass Lemma.
  - With the junction count (J'), this gives (\*): exactly four k = 3 points.
- Consistent with my machine data (`ref12_check_1500.log`): every one of the 3076 generic tiles has U = four k = 3
  points, plus the k = 2 centre iff c_4 = 0 (268 of them).
- **The final open list loses item 4 ("no k >= 4").** It becomes:
  1. (M) with the hypothesis (needs (S2));
  2. K2 chain existence;
  3. the junction bound: (LB) at the four junctions and the c_4 = 0 centre, or F + (J) there.
- (J) at k = 3 only is now enough, because U has no other points.
