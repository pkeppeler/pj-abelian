# Referee 19 (R18): L23 REPORT 9.6 and 9.7, the Ford and Diamond identifications

Scope: L23 `lines/L23/REPORT.md` sec. 9.6 ("Sec. 4 odometers are Def. 9.3 tile odometers") and sec. 9.7 ("Diamond
base: Lemma 4.5, Lemma 4.6's boundary clause, and diamond sec. 4 = Def. 9.3"), at `84fd893` (branch
`claude/sleepy-newton-ik980m`). Also item 5: whether REPORT 10.12's AFF/SHAPE, as 11.15 uses them, are covered by
referee_14 sec. 10.

Source: arXiv 1309.3267v4 (`gamma.tex`), read from a scratch directory outside the repo. Line numbers below (l.NNN)
refer to that file. No paper text or PDF is committed.

My scripts and logs are in `analysis/referee_19/`. They import nothing from `lines/`, except `r19_mutants.py`, which
edits copies of L23's scripts inside a clean archive.

## 0. Bottom line

| Section | Verdict | One line |
|---|---|---|
| **9.6 Ford** | **PASS WITH FIX** | The identification E_1..E_4 = T_1^+, T_1^-, T_2^+, T_2^- is correct and symbolic for all p and q ≥ 2, in Annals' frame. Four things need fixing: (i) the script never asserts that the piece-to-label map is a bijection (two mutants pass); (ii) the T_3^± footprint condition is cited to an Annals note that never checks it (now proved, 2.5); (iii) the scope sentence for other frames is vague (sec. 4); (iv) the 9.2 table row is stale. |
| **9.7 Diamond** | **PASS WITH FIX** | The identification of the six pieces is correct and symbolic in k. Four fixes: (i) the union T_k = ∪ pieces, which Def. 9.3 requires, is neither stated nor checked (proved here, 3.3); (ii) no bijection assert (one mutant passes); (iii) Lemma 4.5's symbolic part rests on affine families fitted from samples (replaced here by a short hand proof for all k, 3.2); (iv) the completeness of the Lemma 4.6 signatures is [cert] in 9.7 and is closed only by 10.1. |
| Item 5: AFF / SHAPE for 11.15 | **AFF covered; SHAPE needed more (now supplied)** | AFF: referee_14 sec. 10 PASS, which covers the v_i0-affinity that 11.15 uses. SHAPE: referee_14 cited 9.7 without refereeing it. 9.7 plus the union lemma gives chain x. Chain y (the ρ-image) needs a frame transport that neither 9.7 nor referee_14 states. Supplied here (sec. 6), at the level of data and tiles. |

All reruns are IDENTICAL. No mathematical error was found in either section. The defects are of three kinds: unstated
steps, checks that cannot catch a dropped or duplicated case, and scope wording. One Annals slip is new
(Lemma 4.5's proof range, 3.2), and one Annals index slip has no consequence (2.5).

## 1. Reruns (item 3)

`bash r19_reruns.sh SCRATCH` (log `r19_reruns.log`) runs on `git archive HEAD | tar -x` of 84fd893:

| Script | Result |
|---|---|
| `annals_fordid_sym.py` | IDENTICAL |
| `annals_diamondid_sym.py` | IDENTICAL |
| `annals_diamond_sym.py 60` | IDENTICAL |
| `annals_diamond_stab.py 60` (10.1; it closes 9.7's [cert] completeness) | IDENTICAL |
| `annals_fd.py 38 26 1500` (9.6/9.7's [cert] parts) | IDENTICAL in content. The committed log ends with `time(1)` output (blank line plus real/user/sys), which cannot be reproduced. NIT: strip it from the log. |

Every script exits 0 and prints PASS.

## 2. REPORT 9.6 (Ford), item by item

The frame is Annals sec. 4.2: C_pq = (q², 1 + 2pq i), Ford parents p1 q − q1 p = 1 and p2 q − q2 p = −1 (l.459), and
Lemma 4.1 (l.519). The quadruple is Prop. 5.4's (C_pq; C_{p1q1}, C_{p2q2}, (0,−1)) (l.995).

| # | Claim in 9.6 | Verdict | Notes |
|---|---|---|---|
| 2.1 | Base q = 1: g_{p,1} on [0,1]² is 0, 0, 0, p, the Def. 9.3 unit odometer of (1, 1 + 2pi) with the corrected base value Im z | **PASS** | g_{p,1} = x1(x1−1)/2 + p x1 x2 (l.538). The circle (1, 1+2z) has z = pi, so Im z = p. Def. 9.3 prints Im(z)/2 (l.1819), the REPORT sec. 2 erratum. My check: the unit pieces of every q ≤ 60 have mixed difference p_i (r19_ford96 N3, 236 unit pieces). |
| 2.2 | Step: by Lemma 4.1 each E_i is a translated parent odometer plus an integer affine function, and the E_i with the outer-layer rule cover [0,q]² consistently | **PASS (cited Lemma 4.1)** | Read against l.519-530. The shifts (0,0), (q2,q2), (q1,0), (0,q1) and the affine terms are integer, so these are odometer translations (l.1795), and Def. 9.3 is invariant under translation by induction. Lemma 4.1's consistency is Annals' proof (complete per REPORT 9.2). My own build of the five prescriptions for all reduced p/q with q ≤ 60 is consistent and covers [0,q]² (N1, 1103 fractions). |
| 2.3 | Centroid and slope conditions, symbolically in (p1, q1, p2, q2): E1 = T_1^+, E2 = T_1^-, E3 = T_2^+, E4 = T_2^- | **PASS WITH FIX** | The identities are right. My independent version (r19_ford96 S4) reads each piece's box, shift and gradient programmatically instead of hand-typing centroids. It gets the same map, and it is a bijection. Measured centroids and slopes of the real g_pq on each E_i equal the targets for all q ≤ 60 (N3). **FIX (script):** `annals_fordid_sym.py` only checks that each listed piece matches some label. It never checks that the four pieces hit the four labels once each. Dropping E4, or replacing E4 by a copy of E1, still prints PASS (sec. 5, F7/F8). Add `assert sorted(labels) == [(1,-1),(1,1),(2,-1),(2,1)]`. **NIT:** the docstring states p1 q2 − p2 q1 = 1 as an input, but the script never imposes it. The identities hold without it, which is stronger, but the docstring should say so. |
| 2.4 | slope(g_pq) = (p/2)(1+i), by telescoping the outer layer | **PASS** | g = 0 on both axes, g(q,y) = py and g(x,q) = px (l.522, the first rule at x1 = q or x2 = q). Summing the x-differences over the q² squares gives p q², and dividing by 2q² gives p/2. The same holds for y. Their numeric check is q < 30; mine is q ≤ 60 (N3). |
| 2.5 | T_3^± is degenerate (Def. 9.3 imposes nothing), and its footprint condition is Annals' note after Def. 7.1 | **PASS WITH FIX** | Annals' note (l.1370) says it "is only necessary to check" the footprint condition, and then does not check it. So the REPORT cites an unproved step. It is true. With v21 = −q1 + q2 i (S2), the footprints are cent0 ± (v21 − i v21)/2 = **(q2, q) and (q1, 0)**. These are lattice points of [0,q]² for all q1, q2 ≥ 1 (S3, symbolic; N4 numeric to 60). **FIX:** state this in 9.6. NIT (Annals): l.1370 writes v_12 where Def. 7.1 (l.1354, i = 3, (j,k) = (1,2)) gives v_21. With v_12 the points would be (0, q2) and (q, q1), also on ∂[0,q]², so the slip has no consequence. |
| 2.6 | Erratum: Prop. 5.4's a(C3,C0) = −p i (l.1007) should be −p | **PASS (confirmed independently)** | (i) Lemma 5.1(d) for the line pair: 2 v30 a30 = w3 + w0 = 2pq i with v30 = −qi forces a30 = −p (S1). (ii) Lemma 4.1's third rule has affine term (−p, 0), i.e. a = −p. (iii) My own sec. 5 forest, with the corrected base: a30 = −p at all 449 Ford circles with q ≤ 38 (N5). |
| 2.7 | (unstated) Prop. 5.4's parent order is Annals' clockwise (proper) order | **PASS, should be stated** | Lemma 5.1(b) is chiral, so the identification depends on it. With the orientation-reversed rule v10 = v13 + i v21, the match fails (S4c; mutant F5). Prop. 5.4 asserts the order (l.995) "from the discussion in sec. 4.2". I checked it two ways: symbolically, by the chirality relation (e) conj(v13) v21 + v13 conj(v21) = −2c1 and its rotations (S2); and on real data, since my forest produces Prop. 5.4's cyclic order at all 449 circles (N5). **Remark:** Prop. 5.4's printed (v, a) is the **negative** of the recursion's data at all 449 circles. That is harmless (REPORT sec. 2, "well-definedness": a common sign swaps T_i^+ and T_i^-), but a user who takes labels from Prop. 5.4 gets T^+ and T^- swapped relative to the forest. |
| 2.8 | "Other orientations of Ford circles: by the sec. 5 symmetries, sec. 9.1, [cert] to 1500; equivariance is the paper's 'obvious way'" | **PASS WITH FIX (wording); see sec. 4** | Every Ford circle tangent to the line Re z = 0 is (q², 1 + 2pq i) for some integer p, so the symbolic proof covers all of them directly, in their own proper labels. That includes conjugates: conj maps Ford(p,q) to Ford(−p,q), with q1 and q2 exchanged. The only other class is the right-line circles, the ρ-images, where ρ: z ↦ 2+2i−z preserves orientation. For their tiles, the transport is now proved (sec. 6). For their odometers it is 10.4's sketch plus the pattern-level [cert] of `annals_fd` SYM. No orientation-reversing transport is used, so the T4/T5 swap pitfall does not arise in 9.6. |
| 2.9 | Diamond paragraph of 9.6 ("structure [proved], slope conditions [cert]", the Liouville argument) | **PASS, superseded** | The piece structure (g_k = g_{k−1} on T_{k−1}, plus t+1 on the shifted copy, unit mixed differences [a−b odd]) is right; I checked each by hand and numerically to k = 60 (r19_diamond97 N2). The Liouville step is correct (a harmonic g − g' of linear growth is affine, and integer-valued affine maps have integer coefficients), but it only yields [cert] for k ≤ 26. 9.7 supersedes this paragraph. **FIX (editorial):** mark it superseded, and update the 9.2 table row ("Diamond: … slope offsets [cert] k ≤ 26") to point to 9.7. |
| 2.10 | "(M) at c_i = 1 (referee 12 F2)" | not refereed | This is not part of the identification, so it is out of my scope. |

## 3. REPORT 9.7 (Diamond), item by item

The frame is Annals sec. 4.3: T_k (l.771), g_k, Lemma 4.5 (l.760), Lemma 4.6 (l.788), and Prop. 5.5's quadruple
(C_k; (1,1+2i), (1,1), C_{k−1}) (l.1022).

| # | Claim in 9.7 | Verdict | Notes |
|---|---|---|---|
| 3.1 | Lemma 4.6 boundary clause: Lap g_k = 1 on T_k \ T_k', by 64 signatures, each a polynomial identity | **PASS (as labelled)** | Code read in full. The symbolic evaluation is right: absolute values are resolved by the recorded signs, the floor by the recorded parity of t, and points outside T_k are reduced by the recorded generator, all relying on Lemma 4.5. Zero-sign constraints are imposed by solving for u or w, and an unsolvable constraint yields `nan`, which counts as failure, so that path is safe. Mutants caught: S1 (wrong parity in the floor), S2 (wrong G3 rule), S3 (wrong boundary family), S5 (a neighbour term dropped). S4 drops the s = 1 layer from the enumeration and is **not caught**. That is inherent: the enumeration is the coverage, and coverage is a separate claim (next row). Independent numeric check: all three clauses of Lemma 4.6 hold for k ≤ 80 with my own extension (N4). |
| 3.1a | Completeness of the signatures: [cert] (no new signature after k = 5, up to 60) | **PASS as [cert]; [proved] only via 10.1** | 9.7 labels this honestly. The all-k step is REPORT 10.1 (`annals_diamond_stab.py`). I reran it (IDENTICAL) and read the argument: 8 runs plus 4 axis points, which I checked are exactly T_k \ T_k'; 132 affine forms with arrangement vertices at k ≤ K* = 4; then periodicity mod 4. It is sound as written, but I did not referee 10.1 line by line. Note that `annals_diamond_stab.py` checks KSIG ≥ K* + 4. It does not re-derive the run list from `annals_diamond_sym.py`'s enumeration, so the two are tied only by reading the code. **FIX:** 9.7 should cite 10.1 for the all-k statement. |
| 3.2 | Lemma 4.5 consistency: numeric k ≤ 60; symbolic on 26 overlap signatures, with x1 fitted as an affine function of k from samples where needed | **PASS WITH FIX** | The fit is a **hidden finite check**: the all-k symbolic claim rests on a line fitted to k ≤ 60. 10.1 later justifies it by the arrangement argument. **A direct proof for all k is short; I suggest replacing the fit with it.** Only the six generator translates of T_k meet T_k: μ = a(0,−2k) + b(k+1,k) needs \|b\|(k+1) ≤ 2k, so b ∈ {0, ±1}, and then a is forced. The overlaps are explicit: **G1** x = (e, 2k), e ∈ {−1,0,1}; **G2** x = (−j, j) for 1 ≤ j ≤ k and (−1−j, j) for 0 ≤ j ≤ k−1; **G3** x = (j, j) for 1 ≤ j ≤ k and (j+1, j) for 0 ≤ j ≤ k−1. On each family the signs and the parity of t are fixed, so the rule is a polynomial identity in (j, k). Sympy confirms all seven (r19_diamond97 S4), and the overlap sets equal these families for k ≤ 80. The cocycle is consistent: a_i·v_j = a_j·v_i, the composition constant is 0, and a_i = A_k v_i (S2). Covering by translates: \|T_k\| = 2k(k+1) = det L_k, with the T74 tiling of 11.15. **Annals slip (new):** l.780 lists (−j, j) for j = 1, …, k−1. The point (−k, k) is also in T_k ∩ (T_k − (k+1, k)), and the identity holds there. A self-test mutant with Annals' range is caught at every k (`r19_diamond97_selftest.log`). **NIT:** 9.7 says Prop. 5.5's a-vectors "equal A_k v, checked", but `annals_diamondid_sym.py` contains no A_k. The check is now S2. |
| 3.3 | Diamond sec. 4 = Def. 9.3 (symbolic in k): T_{k−1} → T_3^-, T_{k−1}+(0,2) → T_3^+, (1,1+2i) units → T_1^∓, (1,1) units → T_2^±, all centroid and slope conditions identically | **PASS WITH FIX** | The identities are right, and my independent sympy check gives the same map and a bijection (S3). Prop. 5.5 satisfies Lemma 5.1(d), and the parent vectors satisfy (d) and (e) (S1). The measured centroid and slope of every piece of the real g_k equal the targets for k ≤ 60 (N2). **FIX 1 (unstated step):** Def. 9.3 needs h_0 = ∪ h_i^±, i.e. T_k = ∪ of the six pieces. Neither 9.6, 9.7 nor the script states or checks this. *Proof.* Use square centres c, half-integers. T_k's squares are the L1-ball \|c1\| + \|c2−k\| ≤ k: a square lies in T_k iff its farthest corner has \|·\|_1 ≤ k+1, and the box constraints then follow. The T_{k−1} copies are the balls about (0, k∓1) of radius k−1, both inside T_k by the triangle inequality. Take c in T_k with c2 > k. If c2 ≥ k+1, then \|c2−k−1\| = \|c2−k\| − 1, so c lies in the upper copy. If c2 = k + ½, then c lies in the upper copy iff \|c1\| ≤ k − 3/2; otherwise \|c1\| = k − ½, which gives the unit squares (k−1, k) and (−k, k). The case c2 < k is symmetric and gives (k−1, k−1) and (−k, k−1). The units are in neither copy. Only the two copies share squares, and they are the largest pair (Def. 7.1's prescribed overlap). ∎ This is checked for k ≤ 150, along with \|T_k\| = 2k(k+1) (N1). **FIX 2 (script):** add a bijection assert. Mutant D7 (one unit dropped) prints PASS. **NIT (hidden choice):** `unit()` picks the branch f'(a) = a or a+1 by evaluating a at k = 10. That is valid for every k ≥ 1, since k−1 ≥ 0 and −k < 0, but say so. |
| 3.4 | Slopes: slope(g_k on T_k) = (k/2)(1−i); unit-square gradients in closed form | **PASS** | Checked by hand. On a square with lower-left (a, b) and t = a−b, the slope is (f'(a) − t/2, t/2), because floor((t+1)²/4) − floor((t−1)²/4) = t. The mixed difference is F(t+1) + F(t−1) − 2F(t) = [t odd]. The mean of a − b over the squares of T_k is −k. Numeric for k ≤ 60 (N2). |
| 3.5 | Induction on k from the base c = 4, "the Ford tile with q = 2" | **PASS** | At k = 1 the parent C_0 is the line (0,−1). g_1 on T_1 = [−1,1]×[0,2] equals g_{1,2}(x + (1,0)) − x2, an integer odometer translation of 9.6's q = 2 tile (N3). The k = 1 instance of 9.7's own identities also works directly: the four units tile T_1, and the line footprints (0,0) and (0,2) lie in T_1. Prop. 5.5 at k = 1 equals Prop. 5.4 at (p,q) = (1,2), including a30 = −1 = −p. |
| 3.6 | Prop. 5.5's order (C1, C2, C3) = ((1,1+2i), (1,1), C_{k−1}) is the clockwise one | **PASS (unstated, now checked)** | Symbolically by (e) (S1). On real data, my forest gives this cyclic order with Prop. 5.5's data, up to one common sign (−1, as for Ford), for k = 1..26 (N5). |
| 3.7 | Frames | **PASS WITH FIX (wording)** | 9.7 is proved for chain x, Annals' frame, for every k. Conjugation maps chain x to itself, swapping the two unit slots (z ↦ z̄ + 2i fixes the axis Im z = 1), so it is never needed. Chain y is the ρ-image (orientation-preserving). 9.7 does not cover it. Its tiles are covered by sec. 6 below; its odometers by 10.4 (sketch) plus `annals_fd` SYM [cert]. |

## 4. What is proved for all q / all k (item 2)

**Ford (9.6).**

The circles here are all left-line Ford circles: (q², 1 + 2pq i), any integer p coprime to q, q ≥ 1. Conjugates are included.

- [proved, symbolic]:
  - E_i ↦ T_1^±, T_2^± (centroids and slopes);
  - the T_3^± footprints (new, 2.5);
  - Prop. 5.4 against Lemma 5.1(d)/(e), with a30 = −p.
- [proved, hand]:
  - base q = 1;
  - odometer translations;
  - slope(g_pq).
- [cited]:
  - Lemma 4.1 (Annals' proof);
  - Prop. 5.4's v-signs (Annals' induction);
  - Lemma 5.1(a)-(c) (definitional).
- [cert]:
  - q < 30 (L23) and q ≤ 60 (mine) for the numeric slope and centroid checks;
  - my forest to q ≤ 38 for Prop. 5.4.
- Right-line Ford circles:
  - the data transport is [proved] here (sec. 6), and so is their tile layout;
  - their odometers are [10.4 sketch + cert 1500].

**Diamond (9.7).**

The circles here are chain x, C_k = (2k(k+1), 2k² − 1 + 2k(k+1) i), for all k ≥ 1.

- [proved, symbolic]:
  - the six pieces' centroids and slopes;
  - Lemma 4.5 (here, 3.2; in L23 via 9.7 + 10.1).
- [proved, hand]:
  - piece restrictions;
  - unit mixed differences;
  - slope of g_k;
  - union lemma (here, 3.3);
  - base k = 1.
- Lemma 4.6 boundary clause:
  - [proved] per signature;
  - completeness [cert] in 9.7, [proved] in 10.1 (rerun, read, not refereed in depth).
- Lemma 4.6 interior clause: cited (DIAMOND.md D0), outside 9.7.
- Chain y:
  - tiles [proved] (sec. 6);
  - odometers [10.4 sketch + cert].

**Hidden finite checks found.**

1. `annals_diamond_sym.py` fits affine families from samples (3.2).
2. `annals_diamondid_sym.py` picks the sign branch at k = 10 (3.3; valid).
3. The signature completeness (3.1a; labelled [cert]).
4. 9.6's Diamond identification via Liouville (2.9; labelled [cert]).

None is presented as a proof without a label, except (1): 9.7 calls the overlap identities "symbolic" without saying
that the family is fitted. 9.7's text does disclose the fit.

**Unstated case splits.** All are handled once stated:

- Ford q1 > q2 versus q1 < q2: the identities are uniform; only the overlap pair changes (E1/E2 versus E3/E4, both being "the largest pair"; N2).
- Ford q = 2 (q1 = q2 = 1, no overlap).
- q_i = 1 (unit parents; N3).
- Diamond k = 1 (line parent; 3.5).

## 5. Mutation tests (item 4)

`r19_mutants.py` applies a text substitution to a copy of each L23 script inside the clean archive and runs it there.
"Caught" means a nonzero exit, a traceback, or RESULT FAIL.

**`annals_fordid_sym.py`** (log `r19_mutants_ford.log`)

| Mutant | Result |
|---|---|
| F1: E3 centroid +1 (wrong offset) | caught |
| F2: E2 slope without the (p2, p2) term | caught |
| F3: printed erratum a30 = −p i | caught (assert "third (b) for a") |
| F4: wrong centroid cent0 = (q/2)(1−i) | caught |
| F5: orientation-reversed (b) | caught (assert) |
| F6: E3 declared a C1 piece (wrong slot) | caught |
| F7: E4 dropped | **MISSED** |
| F8: E4 replaced by a copy of E1 | **MISSED** |

F7 and F8 are missed because nothing asserts a bijection (fix 2.3).

**`annals_diamondid_sym.py`** (log `r19_mutants_diamondid.log`)

| Mutant | Result |
|---|---|
| D1: unit moved, (k−1,k) → (k,k) | caught |
| D2: unit slot 1 → 2 | caught |
| D3: copy at +(0,1) | caught |
| D4: wrong slope on the shifted copy | caught |
| D5: Prop. 5.5 v20, v30 altered (sum still 0) | caught |
| D6: orientation-reversed (b) | caught |
| D7: a unit dropped | **MISSED** |
| D8: unit slope branch dropped | caught |

D7 is missed because there is no bijection or union check (fix 3.3).

**`annals_diamond_sym.py 12`** (log `r19_mutants_diamondsym.log`; KSIG = 12 for speed, since all signatures appear by k = 5)

| Mutant | Result |
|---|---|
| S1: floor parity sign | caught (64 + 20 fail) |
| S2: G3 a-vector, numeric and symbolic | caught |
| S3: boundary equation k + 2s | caught |
| S4: s = 1 layer skipped in the enumeration | **MISSED** |
| S5: one neighbour term dropped | caught |

S4 is missed by design: the enumeration is the coverage, and completeness is 10.1's job.

**My own checks** (log `r19_diamond97_selftest.log`): a wrong G2 constant, a dropped G3 family, Annals' printed
j-range and a misplaced unit are all caught by S4 and N1. `r19_ford96` S4c is a built-in orientation control.

## 6. Item 5: REPORT 10.12 AFF/SHAPE as used by 11.15

What 11.15 needs, for every k ≥ 2 in both chains:

- (a) the v_i0 of D_k are affine in k, so that every object's bounds are affine;
- (b) SHAPE: the Def. 7.1 tile of D_k is the L1-ball of squares of radius k about a lattice vertex, and units are one square.

11.15's MODEL builds its objects from the real tiles of `annals_odo` (Def. 7.1/9.3), so (b) is needed exactly as stated, in both chains. 11.15 uses no a-vectors.

- **AFF: covered.** referee_14 sec. 10 passes 10.12 AFF: Data(2) = formula(2), step(formula(k)) = formula(k+1), and the chain step replaces P1 with the units fixed. 11.15 uses only the v-part. Nothing more is needed.
- **SHAPE: not covered by referee_14.** Its sec. 10 table says outright "I have not refereed 9.7 itself; cited", and its verdict lists "the L23 9.7 diamond identification … not refereed" as an open cited input. After this report:
  - **Chain x (Annals' frame): covered** by 9.7 (3.3, PASS WITH FIX) plus the union lemma of 3.3. The union lemma is exactly SHAPE's induction step: if the D_{k−1} pieces are L1-balls of radius k−1 about (0, k∓1), the union with the four units is the ball of radius k about (0, k). The base k = 1 is the 2×2 square.
  - **Chain y: needs one more step, which neither 9.7 nor referee_14 states.** I supply it:
    - ρ: z ↦ 2+2i−z acts on (c, w) affinely, w ↦ c(2+2i) − w. It commutes with the Soddy step and preserves tangency and clockwise order, so the forest maps to itself slot for slot.
    - The data transform found on real data is v' = e v, a' = e (a − (1+i) conj v), with e = ±i. It commutes symbolically with Annals' successor rule and with Lemma 5.1(b), and it preserves Lemma 5.1(d) for circle-circle and circle-line pairs (`r19_rho_step.py`, log `r19_rho_step.log`).
    - It holds at the c = 4 roots on real data, and in fact at every chain-y circle with k ≤ 26 and every right-line Ford circle with q ≤ 38 (r19_diamond97 N5, r19_ford96 N5r; e = −i throughout).
    - By induction on the forest it holds for all k, and for all right-line Ford circles.
    - Def. 7.1's offsets ±(v − iv)/2 are C-linear in v, so the chain-y prototile is the 90° rotation of the chain-x one: an L1-ball again.
    - Directly: the Def. 7.1 prototile built recursively from the real v-data is the radius-k L1-ball in both chains, for k ≤ 26 (N6).
  - So SHAPE, as 11.15 uses it, is **[proved]** for all k given 9.7 with fix 3.3 and this transport.
- **Not covered, and not needed by 11.15:** the odometer-level transport to chain y and to right-line Ford circles (10.4's "obvious way").
  - The slope offsets pick up e·(−(1+i) conj v_kj + …), which matches the linear map u ↦ (1+i) ū. That is the Hessian of the harmonic quadratic h_w of sec. 5, with a = b = 1.
  - Unit mixed differences transform as Im z does.
  - I checked this algebra by hand, but I did not write it as a proof. Consumers of Def. 9.3 odometers at chain y or at right-line Ford circles (LAP's Theorem W, Lemma 9.8 at Diamonds via 10.12) still rest on 10.4 plus `annals_fd` SYM [cert 1500].

## 7. Fixes, collected (for L23; I edit no line files)

1. 9.6/`annals_fordid_sym.py`: assert that the E-to-label map is a bijection (F7/F8).
2. 9.6: replace "footprint condition is Annals' note" by the computation (q2, q) and (q1, 0). Optionally record Annals' v_12/v_21 index slip at l.1370.
3. 9.6: rewrite the frame sentence along the lines of 2.8: left-line circles are covered directly for all p; right-line circles by the ρ data transport (sec. 6) for tiles, and by 10.4 for odometers.
4. 9.6 diamond paragraph and the 9.2 table row: mark them superseded by 9.7.
5. 9.7: state and prove the union T_k = ∪ pieces (3.3), and add the bijection assert to `annals_diamondid_sym.py` (D7).
6. 9.7: replace the fitted Lemma 4.5 families by the hand families of 3.2. Record Annals' j-range slip (l.780: j = 1..k−1 should be j = 1..k). Cite 10.1 for the completeness of the Lemma 4.6 signatures.
7. 9.7: "a-vectors equal A_k v, checked": point to a script that checks it (r19_diamond97 S2), or check it in `annals_diamondid_sym.py`.
8. 9.6/9.7: state that Prop. 5.4/5.5's parent order is the clockwise one, and that their printed (v, a) are the negatives of the forest's data (harmless).
9. NIT: strip the `time` output from `annals_fd_1500.log`.
10. 10.12/11.15: cite 9.7 + 3.3 + sec. 6 here for SHAPE in both chains. referee_14's "9.7 not refereed" caveat is now discharged, subject to fixes 5 and 6.

## 8. Files (`analysis/referee_19/`)

| File | What |
|---|---|
| `r19_forest.py` | Own sec. 5 recursion with the corrected base (asserts the base satisfies Lemma 5.1(d)) |
| `r19_ford96.py`, `r19_ford96_60_38.log` | 9.6: S1-S4c symbolic, N1-N5r numeric (`python3 r19_ford96.py 60 38`, about 5 s) |
| `r19_diamond97.py`, `r19_diamond97_150_60_80_26.log` | 9.7 and SHAPE: S1-S4 symbolic, N1-N6 numeric (`python3 r19_diamond97.py 150 60 80 26`, about 30 s) |
| `r19_diamond97_selftest.py`, `r19_diamond97_selftest.log` | Mutants of my own S4/N1 checks |
| `r19_rho_step.py`, `r19_rho_step.log` | The ρ data transport commutes with the forest step (symbolic) |
| `r19_mutants.py`, `r19_mutants_{ford,diamondid,diamondsym}.log` | Mutation tests of L23's scripts (`python3 r19_mutants.py CLEAN_L23_DIR ford\|diamondid\|diamondsym`) |
| `r19_reruns.sh`, `r19_reruns.log` | Clean-archive reruns and comparisons |
