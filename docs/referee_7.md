# Referee 7: audit of the chain-induction repair of Annals Prop. 4.3 (`lines/L13/C1a_ford_repair.md`)

Audited: `lines/L13/C1a_ford_repair.md` at `dfe04e8` (branch `claude/sleepy-newton-ik980m`), its script
`lines/L13/repair/ford_repair_check.py`, `C1a_hessians.md` sec. 2-3, and the Annals LaTeX source (arXiv e-print
1309.3267, latest version, 2017-07-18 tarball; `gamma.tex`, sec. 4.2 "The Ford circles"). Own scripts and logs:
`analysis/referee_7/`.

## Verdict

**The repair is correct.** I found no fatal error and no gap in the mathematics. Every ceil/floor identity in Lemma L
checks by hand in both layouts, the geometric lemmas W, E, N, P are complete, the burning argument of Step A is valid
as written, and the induction in Step B applies the hypothesis in exactly the form (S) states. An independent
reimplementation (no project imports) confirms the Laplacian values for m <= 100, (IR_m) for m <= 60, and (S) directly
on 8,320 explicitly glued chains (m <= 45).

**Overall: given Annals Lemma 4.1, the first (boundary) clause of Annals Lemma 4.2, Annals Lemma 4.4 and the two fixed
reductions of Prop. 4.3, (a2) is proved for all Ford circles, all q.** The one correction to the write-up's own
accounting: it says "nothing else from the Annals is used" beyond Lemma 4.1, but the reductions and Lemma 4.4 also use
Lap g = 1 on the tile boundary and Lap g <= 1 everywhere (item F1 below). Both are available: the first has a complete
published proof, and the second follows from the write-up's own lemmas in one line. So this is a bookkeeping fix, not
a gap.

| section | verdict |
|---|---|
| 0 reconciliation with "Lemma I" | PASS (rerun reproduces the log; not re-derived by hand) |
| 1 setting, statement (S), Lemma 4.1 transcription | PASS (cosmetic F3) |
| 2.1 Lemma L | PASS |
| 2.2 Lemma W, endpoints, corner neighbours | PASS |
| 2.3 Lemmas E, N | PASS |
| 2.4 Step A | PASS |
| 3 Step B (classification, parent steps, Lemma P, separation, conclusion) | PASS |
| 4 plug-in | PASS WITH FIXES (F1, fixable, no math change) |
| 5 inputs table | PASS WITH FIXES (F1) |
| 6 machine check | PASS (cosmetic F2, F4, F5) |

## Errors and gaps found

| id | location | severity | issue | fix |
|---|---|---|---|---|
| F1 | sec. 4, sec. 5, "Result" paragraph | fixable (bookkeeping) | "Nothing else from the Annals is used" is not true. Reduction 1 ("off K, Lap(g - 1_K) <= Lap g <= 1") and Lemma 4.4 (g superharmonic) need **Lap g_pq <= 1 on all of Z^2**. Reduction 2 needs **Lap g = 1 on dT and its L_pq-translates**. Neither is in the inputs table. | Add Annals Lemma 4.2, first clause (boundary values and periodicity of Lap; the published proof is complete and explicit) as an input. Add one line: Lap g <= 1 on [0,q]^2 by induction on q. The cases are: dT (Lemma 4.2); web points (Lemma L: 1, 0, -2); every other point of int T lies in an open piece interior (Lemma W), where Lap is the parent's Lap at an interior point of the parent. Extend by periodicity. |
| F2 | `ford_repair_check.py`, mutation control | cosmetic | The control lowers Lap at a corner from 0 to -1 with F frozen. A corner always has exactly two frozen neighbours (sec. 2.2), so it cannot burn: 2 > -1 + 2. The control therefore cannot fail to fire. It confirms that the burn loop reads `lap`, and does exercise Step A, but only its corner step. It never tests the arm step or chains. | Optional. My control (unfrozen, chains of length 3, corner of the middle copy) is stronger and also fires every time: 552/552 and 1252/1252. |
| F3 | sec. 1, "for m = 1, g = p x_1 x_2" | cosmetic | Annals' base case is g_{p,1}(x) = x_1(x_1 - 1)/2 + p x_1 x_2. On [0,1]^2 the two agree, and only [0,1]^2 is used. | Say "on [0,1]^2 Annals' g_{p,1} equals p x_1 x_2". |
| F4 | `ford_repair_check.py` docstring | cosmetic | It says "clusters = the groups of sec. 4"; the groups are in sec. 3.2. | Renumber. |
| F5 | `ford_repair_check.py`, Lemma 4.1 consistency for 41 <= q <= 64 | cosmetic | The tile comes from `ford_odometer_cert.tile`. Its consistency check reports through that module's `check`/`log`, whose log file is closed after the import. An inconsistency would therefore surface as an uncaught `ValueError` (I injected one to confirm this), not as a `FAIL` line. The exit status is still nonzero, so no failure can be missed. | Optional: assert directly. My own tile builder asserts consistency of all five prescriptions for m <= 100. |
| F6 | sec. 6, run time | cosmetic | It says about 5.5 min. My Q = 64 rerun took a few minutes. | None needed. |

No issue rises above "fixable". I looked specifically for the failure modes the brief names (below) and found none.

## 1. Lemma L against the Annals source (by hand)

**Source comparison.** The Annals Lemma 4.1 (`l.fordodo`) prescriptions are identical to the write-up's (B), (E_1)-(E_4),
including the affine terms and index conventions:
* (B) on [0,q]^2 \ [2,q-2]^2;
* E_2: g_{p_1q_1}(x - (q_2,q_2)) + (p_2,p_2)·x - p_2 q_2 + 1;
* E_3: g_{p_2q_2}(x - (q_1,0)) + (0,p_1)·x;
* E_4: g_{p_2q_2}(x - (0,q_1)) + (p_1,0)·x.

The parents are defined there by p_1 q - q_1 p = 1, p_2 q - q_2 p = -1, 0 <= q_1 < q and 0 < q_2 <= q, the same
convention as the write-up. The printed Lemma 4.2 "moreover" computation is the case x = (q_1, h) in
(E_1 ∩ E_3) \ (E_2 ∪ E_4). It assumes no layout, so it serves both the q_1 > q_2 arm (b,h) and the q_1 < q_2 arm (a,h),
as the write-up says. (The source has harmless typos there, "q_{pq}(y)" and "(0,p_1)·x" for "·y".)

**Identities rechecked by hand**, with p_1 q_2 - p_2 q_1 = 1 throughout:
* q_1 > q_2, a = q_2, b = q_1:
  * arm (b,h): Lap = ceil(p_2h/a) - floor(p_1h/b) = 1;
  * arm (b+h,a): I re-derived Lap = -floor(p_2h/a) + ceil(p_1(b+h-a)/b) - p_1 + p_2, which equals the write-up's form.
    Then ceil(p_2h/a - (a-h)/(ab)) - floor(p_2h/a) = 1, using b > a - h;
  * corner (b,a): Lap = 2(p_2 - F), with F = floor(p_2 + 1/b) = p_2 for b >= 2.
* q_1 < q_2, a = q_1, b = q_2:
  * arm (a,h): Lap = 1;
  * arm (b+h,b): Lap = ceil(p_1h/a) - floor(p_1h/a + (a-h)/(ab)) = 1, using (a-h)/(ab) < 1/b < 1/a and frac <= 1 - 1/a;
  * corner (a,a): Lap = 2(ceil(p_1 - 1/b) - p_1) = 0;
  * corner (b,b): I also checked g(b, b-1) directly from E_3, not only by symmetry: it equals p_2 b + 1 - p_2. Lap = 0.
* m = 2: Lap(1,1) = 2p - 2(p+1) = -2.

**Every evaluation point is in the piece named.** I checked each against the piece's ranges: for example,
(b+h, a+1) ∈ E_2 needs b+h >= a and a+1 <= m, and (b+h-a, 1) ∈ [0,b]^2 needs h < a. Every parent-tile point lies in
that parent's outer two layers (x_i ∈ {0, 1, n-1, n}), so (B) applies. Each web point lies on exactly the boundaries
the Laplacian table needs (2 for arms, 3 for corners). For example, (b,a) is not in E_4 because b > a.

**Degenerate cases.**
* a = 1: the arms are empty, and the corner's arm-side neighbours are the endpoints themselves. Checked for both
  layouts, e.g. (b+1, 1) = (m, q_2).
* m = 3 (b = 2): the corner computation needs only b >= 2. Checked.
* Transposition symmetry of g on [0,m]^2: checked. The E_3 and E_4 prescriptions map to each other under
  (x_1, x_2) -> (x_2, x_1), given symmetry of the parent tile, and the base tile p x_1 x_2 is symmetric.

## 2. Lemmas W, E, N (by hand)

* **W.** I redid both case splits from the open boxes:
  * q_1 > q_2: (0,b)^2, (a,m)^2, (b,m)×(0,a), (0,a)×(b,m);
  * q_1 < q_2: (0,a)^2, (b,m)^2, (a,m)×(0,b), (0,b)×(a,m).

  Each listed web point avoids all four open boxes, and every other point of (0,m)^2 lies in one. The corner-neighbour
  claims (two neighbours in open piece interiors) hold in all three corner cases.
* **Endpoint table, all 8 rows.** Each row is correct: e - t·v = (e_1 - ts, e_2 - ts) for diagonal chains and
  (e_1 + ts, e_2 - ts) for anti-diagonal ones, with |t| >= 1. Each arm joins its corner to the listed endpoint in both
  layouts. I checked which arm goes to which of (q_1,0), (0,q_1), (q_2,m), (m,q_2).
* **N.** The four containment regions follow from (ts, ts+m)^2 and (-ts, -ts+m) × (ts, ts+m) with integer points and
  |t| >= 1. Each web point misses each region as stated.
* **Missing cases?**
  * k = 1: Lemmas E and N are vacuous, and Step A uses only the endpoint being on dT.
  * a = 1: covered above.
  * m = 2 copies inside a longer chain: Step A item 3. Centres differ by t(±1, 1), so they are never 4-adjacent, and
    their four neighbours lie on the copies' boundaries, outside Z.
  * m = 1: empty.

  None is missing.

## 3. Step A

* **Dhar rule and order.** The rule (burn when #unburnt neighbours <= Lap + 2) matches
  Lap(g - 1_Y)(x) = Lap g(x) + 4 - #(neighbours in Y) > 1. The order the write-up uses is valid:
  * endpoint burnt (Lemma E);
  * arm points in sequence, each with Lap = 1 and a burnt predecessor, so at most 3 unburnt neighbours;
  * corners last: Lap = 0, with at most the 2 frozen neighbours unburnt.

  Freezing is monotone, so the unfrozen run burns at least the web.
* **Lap at a web point of T_j when other copies overlap T_j (the brief's question 3).**
  * Lap is a function of the single ambient g. A web point x of T_j is in int T_j, so its four neighbours are in T_j,
    where g = g_pm(· - o_j) + affine. Hence Lap g(x) = Lap g_pm(x - o_j), whatever other copies contain x.
  * Different copies cannot prescribe different Laplacians: on T_i ∩ T_j they describe the same function, which differs
    from each translated tile by an affine function.
  * My script checks this concretely. It glues the ambient function from the copies (fitting the affine correction on
    each overlap and verifying it at every overlap point), computes Lap from the glued function, and checks that it
    equals each copy's tile Laplacian at every interior point of every copy (8,320 chains).
  * The same holds at deeper levels, because each piece E_i^j is a closed box on which the ambient g is
    parent + affine (Lemma 4.1).
  * L13's script also uses the top tile's actual Laplacian at absolute coordinates (`lap[x]`), not a per-copy value, so
    it tests the real ambient situation.

## 4. Step B

* **Classification table, all four rows, rechecked.**
  * Big groups:
    * diagonal, q_1 > q_2: C_1-copies at j(q_2, q_2), j = 0..k, because E_2^j = E_1^{j+1};
    * anti-diagonal, q_1 < q_2: C_2-copies at (q_1, 0) + j(-q_1, q_1), j = 0..k, because E_4^j = E_3^{j+1}.
  * Pairs:
    * {E_3^j, E_4^j}: step (-q_1, q_1);
    * {E_1^j, E_2^j}: step (q_2, q_2).
* **Parent steps.**
  * q_2(C_1) = q_2 when q_1 > q_2: p_2 q_1 - q_2 p_1 = -1 and 0 < q_2 <= q_1, which matches Annals' defining range for
    the second parent.
  * q_1(C_2) = q_1 when q_1 < q_2: p_1 q_2 - q_1 p_2 = 1 and 0 <= q_1 < q_2.
  * Both hold, and the parents are unique in those ranges.
* **Lemma P.**
  * Same-copy overlaps: I checked all 6 pairs in each layout. Only E_1/E_2 overlap (q_1 > q_2) and only E_3/E_4
    overlap (q_1 < q_2), and every row puts that pair in one group.
  * Cross-copy: T_i ∩ T_j ⊂ T_{j-1} ∩ T_j ∩ T_i ∩ T_{i+1} holds by interval arithmetic in both orientations. The
    consecutive overlaps are E_1^j = E_2^{j-1} (diagonal) and E_3^j = E_4^{j-1} (anti-diagonal), as stated.
  * The case analysis is complete. In the "other" layout, the only cross-copy coincidences are identical pieces: E_1
    boxes of side q_1 at spacing q_2 > q_1, or E_3 boxes of side q_2 at spacing q_1 > q_2.
  * E_3 and E_4 never meet int E_1 or int E_2.
* **Separation.** Correct. If two open integer boxes are disjoint, then in some coordinate b <= a', so the interior
  integer points differ by at least 2 there.
* **Does the induction hypothesis apply exactly?** Yes.
  * Same ambient g: each group is a chain of placed copies in the same ambient g, with the step (S) requires, of a tile
    with m' < m.
  * Outside of the group burnt: after Step A the unburnt set is F = ⋃ Z_G.
  * No adjacency between groups. Formally: let Y be the final unburnt set (the greatest valid subset of Z). Then
    Y ⊂ F. For x ∈ Y ∩ Z_G, every neighbour of x in Y lies in Z_G, by separation. So Y ∩ Z_G is a valid set for the
    chain G with its outside burnt, and the induction hypothesis makes it empty.

  The write-up's sec. 3.3 says this in words, and it is right.

## 5. Plug-in

* **What the reduction needs.** I checked `C1a_hessians.md` sec. 3 against the source. After reductions 1 and 2,
  Y = X^C is nonempty, finite, and lies in an L_pq-translate of [1, q-1]^2. On Y, Lap(g + 1_X) <= 1 is
  Lap(g - 1_Y) <= 1. (IR_q) forbids exactly this for all Y, with no shape hypothesis. (S) with k = 1 is (IR_q) word for
  word.
* **Reductions 1 and 2.** I re-derived both:
  * one component K of X^C. Z^2 \ K is connected, because every other component touches X;
  * N = (∂[0,q]^2) + L_pq is 4-connected, carries Lap g = 1, and has complement ⨆ ([1,q-1]^2 + L_pq).

  Both are correct, given F1.
* **Lemma 4.4.** I read the proof in the source. The step "h - g unbounded implies arbitrarily large components of
  {f - g = 1}" is left implicit there. It holds. Let u = h - g >= 0, with Lap u <= C' := 1 - min Lap g. At a point w
  with u(w) <= U, the sum of u over the neighbours of w is at most 4U + C', so each neighbour has u <= 4U + C'. Hence
  u <= U_d at graph distance d from {u = 0}, where U_0 = 0 and U_{d+1} = 4U_d + C'. If the components of {u >= 1} had
  bounded size, d would be bounded, and so would u.
* **(a2) from maximality.** I checked `C1a_hessians.md` sec. 2 only at the level of the statement: the m(C) = A_C + I
  normalisation, and the "maximal implies not in int Gamma_3" argument. It is sound as written. I did not re-audit the
  family-1-3 identifications beyond confirming A_pq + diag(0, 2) = [[1/q^2, c], [c, 2]].

## 6. Machine check (`ford_repair_check.py`)

* **Reruns.** I ran it on a scratch copy, so the repo logs were not touched.
  * Q = 30: PASS, 21,391 chains, 6 s.
  * Q = 64: PASS, 1259 tiles, 435,575 chains, 689,687 referee-5 clusters, mutation control 44/44.

  These match `ford_repair_check.log` exactly. Logs: `rerun_ford_repair_check_Q30.log`,
  `rerun_ford_repair_check_Q64.log`.
* **Does it check what sec. 6 says?** Yes.
  * (L): checks the Laplacians and every neighbour value against the closed-form outer layer of the parents.
  * (W): computes the web set-theoretically, in two independent ways, and compares it with the formula.
  * (A): runs an actual Dhar burn with the top tile's Laplacian, F frozen, and everything outside Z burnt. It also
    checks endpoints and web points against other copies.
  * (B): checks that the groups cover the sub-pieces, checks separation with 4-neighbourhoods, and at the next level
    checks the chain step against the sub-tile's own parents.
* **No circularity.** Nothing assumes its conclusion. The tile comes from an independent Lemma 4.1 recursion with
  consistency checks.
* **Not vacuous.** The tiles are genuinely large, and the burn uses real values.
* **Limits.**
  * The mutation control is weak (F2).
  * The machine check is a finite certificate (q <= 64). The all-q claim rests on the hand proof, which I verified
    separately.
* **Reconciliation (sec. 0).** `reconcile_stepA.py` reruns identically (`rerun_reconcile_stepA.log`). I did not
  re-derive its claims by hand. Nothing in the proof depends on them.

## 7. Independent check (`analysis/referee_7/indep_check.py`)

Written from the Annals source only. It imports nothing from the project.
1. **Tile.** Builds g_pm on [0,m]^2 from Lemma 4.1 and asserts that all five prescriptions agree pointwise and cover
   the square. m <= 100.
2. **Web Laplacians.** For every Ford tile with m <= 100 (3043 tiles), it computes Lap at every point of int T. It
   checks Lap <= 1 everywhere. At each point in no open piece interior, it counts boundaries and checks Lap = 1, 0, -2
   for 2, 3, 4 boundaries, and that no other count occurs. This is Lemma L plus Lemma W, obtained without the web
   formula.
3. **(IR_m).** Dhar burning of int T, with dT burnt, burns everything for all 1101 tiles with m <= 60.
4. **(S) on explicit chains.**
   * Setup: for every tile with 3 <= m <= 30, both orientations and k = 1..6 (3312 chains), plus m <= 45, k <= 4
     (5008 chains), it glues an ambient integer function from the k copies. The affine corrections are fitted on each
     overlap and verified exactly at every overlap point, with integer coefficients.
   * It then computes Lap from that function, checks it against every copy's tile Laplacian, and burns Z with the
     outside burnt. **Z burns completely in every case.** This tests (S) itself, not the steps of its proof.
   * Negative control: lowering Lap by 1 at a corner of the middle copy (k = 3), with no freezing, leaves points
     unburnt in 552/552 and 1252/1252 chains. The test is not vacuous.
5. **Sanity control.** Lap - 2 everywhere on 3/8 leaves points unburnt.

Logs:
* `indep_check.log` (`python3 indep_check.py 100 60 30 6`, 1m41s): PASS;
* `indep_check_m45.log` (`python3 indep_check.py 3 3 45 4`): PASS.

## 8. What was checked how

| item | by hand | by machine (own) | by machine (L13, rerun) |
|---|---|---|---|
| Lemma 4.1 transcription vs source | yes | tile consistency m <= 100 | m <= 64 |
| Lemma L, both layouts, a = 1, m = 3, m = 2 | yes, every identity | m <= 100 | m <= 64 |
| Lemma W, corner neighbours | yes | via 2. above | m <= 64 |
| Lemma E (8 rows), Lemma N (4 regions) | yes | implicitly via (S) | q <= 64 |
| Step A order / Dhar rule / ambient Lap | yes | glued-ambient Lap check | q <= 64 |
| Step B table, parent steps, Lemma P, separation | yes | implicitly via (S) | q <= 64 |
| (S) itself | (proof above) | 8320 chains, m <= 45 | 435,575 chains inside tiles q <= 64 |
| Prop. 4.3 reductions, Lemma 4.4 | yes (re-derived) | no | no |
| `C1a_hessians.md` sec. 2 (a2 from maximality) | statement level | no | no |
| sec. 0 reconciliation | no | no | rerun identical |

Downloaded source: kept in the scratchpad only. Nothing from it is committed beyond the short formula quotes above.

---

# Part D: audit of `analysis/diamond_orch/DIAMOND.md` (diamond circles), second item

Audited at `5b4cb5b`, against the Annals source, sec. 4.3: Lemma 4.5 (`l.diamondodo`), Lemma 4.6 (`l.diamondlap`) and
Prop. 4.7 (`p.diamond`). Own script: `analysis/referee_7/diamond_allk.py` (log `diamond_allk.log`).

## D verdict

**Correct.** Lemma D0 and Lemma D check by hand. The reduction is sound.

Better: the inputs DIAMOND.md leaves at "certified k <= 200" can be proved for all k:
* the web clause of Lemma 4.6;
* the existence and consistency of g_k (Lemma 4.5, whose published proof is a sketch);
* covering by T_k + L_k;
* connectivity of the web network.

The web clause and Lemma 4.5 consistency are proved for all k in `diamond_allk.py`, by exact polynomial identities per
parity class (method below). Covering and connectivity have a short hand proof (D3).

**So (a2) for every diamond circle, all k, is proved, given only Annals Lemma 4.4 and the two fixed reductions of
Prop. 4.3. Lemma 4.5 and Lemma 4.6 are no longer citations.**

| item | verdict |
|---|---|
| setting vs Annals text (T_k, T_k^0, closed form, rules, L_k) | PASS (matches) |
| Lemma D0 | PASS (by hand) |
| Lemma D | PASS (by hand) |
| reduction to one tile interior | PASS WITH FIXES (D-F2: disjointness is not needed; covering is) |
| status line ("web clause certified for k <= 200 only") | superseded: now proved for all k (D3, D4) |
| scripts `diamond_ir.py`, `diamond_web.py` | PASS (rerun: k <= 120 and k <= 200) |

## D1. Setting against the source

All of these match Annals Lemma 4.5 and 4.6 exactly:
* T_k = {max(|x_1|, |x_2 - k|, |x_1| + |x_2 - k| - 1) <= k};
* the interior T_k^0 (Annals: T_k') = {|x_1| + |x_2 - k| <= k - 1};
* g_k = |x_1|(|x_1| - 1)/2 - floor((x_1 - x_2)^2/4) on T_k;
* the three rules, with constants -k(k-2), +k(k+1)/2 and -k(k+1)/2;
* L_k = <(0,-2k), (k+1,k)>;
* the interior Laplacian (-1)^(x_1+x_2) - 1_{0}(x_1).

**Annals typo (harmless).** The proof of Lemma 4.5 lists the overlap T_k ∩ (T_k - u_2) as x = (-j, j), j = 1..k-1, and
x = (-1-j, j), j = 0..k-1. The first family runs to j = k: x = (-k, k) has x + u_2 = (1, 2k) ∈ T_k. So the overlap has
2k points, not 2k - 1. `diamond_allk.py` checks consistency including j = k.

## D2. Lemmas D0 and D (by hand)

* **D0.**
  * Every point of T_k^0 has its four neighbours in T_k: they satisfy s <= k and max <= k.
  * The second difference of |x_1|(|x_1|-1)/2 is 1 off x_1 = 0 and 0 at x_1 = 0. I checked x_1 = -1, 0, 1 explicitly.
  * Both x_1 ± 1 and x_2 ± 1 move t = x_1 - x_2 by ±1, which gives the factor -2 on the bracket. The bracket is 0 for
    t even and 1 for t odd.
  * Parity of t = parity of x_1 + x_2. Correct.
* **D.**
  * Y is finite, so the extremal point exists.
  * Case |y_1| >= 1: the right and up neighbours raise phi by 1. L = -1 forces both the left and the down neighbour into
    Y. d has even parity and x_1 != 0, so L(d) = +1 and d needs all 4 neighbours. The neighbour (y_1+1, y_2-1) ties
    phi and has larger |x_1|, a contradiction.
  * The reflection x_1 -> -x_1 preserves T_k^0, L, phi and the tie-break, so "take y_1 >= 1" is legitimate.
  * Case y_1 = 0: correct. Every maximiser has x_1 = 0. L(y) = -2 forces y_2 odd and d ∈ Y. L(d) = 0 needs 3
    neighbours. (±1, y_2 - 1) would be maximisers with x_1 != 0, so they are not in Y.
  * All Laplacian values used are at points of Y ⊂ T_k^0, where D0 applies.
* **Strength.** The argument uses only the formula on Y. It is valid for any finite Y on which D0 holds.

## D3. Covering and connectivity, all k (by hand)

* **Overlaps.** Write x = (a, k+b). The lattice vectors w with T_k ∩ (T_k + w) nonempty are exactly 0, ±u_1, ±u_2,
  ±u_3:
  * w = m(k+1, k) + n(0, -2k) needs |w_1| <= 2k, so |m| <= 1, and |w_2| <= 2k, which then forces w into that list.
* **Overlap sizes.**
  * |T_k ∩ (T_k - u_1)| = 3: the points (0, 2k) and (±1, 2k).
  * |T_k ∩ (T_k - u_2)| = 2k: the conditions reduce to a + b ∈ {-k, -k-1} with a ∈ [-k, -1], k points each.
  * |T_k ∩ (T_k - u_3)| = 2k, by the mirror x_1 -> -x_1, which swaps u_2 and u_3.
* **Covering T_k + L_k = Z^2.**
  * |T_k| = (2k^2 + 2k + 1) + 4k = 2k^2 + 6k + 1, and det L_k = 2k(k+1).
  * Let r_c be the number of points of T_k in residue class c. Then the number of classes met by T_k is
    |T_k| - Σ(r_c - 1) = |T_k| - Σ C(r_c, 2) + Σ (r_c - 1)(r_c - 2)/2.
  * Σ C(r_c, 2) = 3 + 2k + 2k = 4k + 3.
  * There are two classes with r = 3: {(-1, 2k), (-1, 0), (k, k)} (steps u_1, then u_2) and its mirror
    {(1, 2k), (1, 0), (-k, k)}.
  * So the number of classes met is at least 2k^2 + 6k + 1 - (4k + 3) + 2 = det. Every class meets T_k.
* **Reduction 2 without disjointness.**
  * A neighbour of a point of T_k^0 + v lies in T_k + v. If it is not in T_k^0 + v, it is in R_k + v ⊂ N.
  * So each component of Z^2 \ N lies in a single T_k^0 + v. By covering, every point off N is in some T_k^0 + v.
  * Disjointness of the interiors is true (`diamond_web.py`, and it follows from the count above) but not needed.
* **N connected.**
  * The ring R_k = layers k and k+1 (without the 4 outer tips) is 4-connected. Consecutive layer-k points (j, k-j) and
    (j+1, k-j-1) are joined through the layer-(k+1) point (j+1, k-j). At the 4 tips, layer k joins across quadrants,
    e.g. (k, 0) to (k, ±1).
  * R_k meets R_k + u for u = u_1, u_2, u_3: the overlap points above have s ∈ {k, k+1}, so they are web points.
  * So the union over L_k is connected.

## D4. Lemma 4.5 consistency and the web clause, all k (`diamond_allk.py`, exact)

* **Method.**
  * Every quantity is evaluated on families of points affine in (k, j).
  * For each |x_1|, a weak sign is *proved* on the family's domain. The domain is a cone in (k, j), and the sign is
    checked at the vertex and along the extreme rays.
  * Membership in T_k (8 linear inequalities) is proved the same way.
  * floor(t^2/4) = (t^2 - (t mod 2))/4, with t mod 2 fixed by (k mod 2, j mod 2).
  * On each parity class, every claimed identity is then a polynomial in (K, J) of degree <= 2 in each variable, so a
    3 x 3 grid check proves it for all k.
* **Lemma 4.5 (i).**
  * The rules close: R_{u1}(x) + R_{u2}(x+u_1) + R_{u3}(x+u_1+u_2) = 0, and the u_1 and u_2 rules commute (polynomial
    identities).
  * The closed form is consistent on all 7 overlap families, with all k and all j in range.
  * With D3 (only 0, ±u_i give overlaps), this proves that g_k is well defined on Z^2. That is the existence half of
    Annals Lemma 4.5, whose printed proof says "the first and third conditions follow similarly".
* **Lemma 4.6 web clause (ii).**
  * The 16 families of R_k: 4 quadrants × layers k and k+1, plus the 4 tips.
  * Every neighbour value comes from the closed form or from one rule applied to a point proved to be in T_k.
  * Where several representations exist, they agree (296 representations).
  * Lap = 1 holds as a polynomial identity on every family and parity class.
* **Non-vacuity.** Three mutations each make the script fail: a rule constant + 1, the Lap target 1 -> 0, and the u_1
  constant k(k-2) -> k(k-1). The log records this.

## D-F list

| id | location | severity | issue |
|---|---|---|---|
| D-F1 | Status | fixable, now fixed by this audit | DIAMOND.md leaves the web clause, connectivity and tiling at "certified for k <= 200". D3 and D4 prove them for all k. Lemma 4.5 existence (a sketch in the Annals) is also proved. Suggest citing D3/D4 and dropping "certified only". |
| D-F2 | reduction, 4th bullet | cosmetic | "Interiors pairwise disjoint" is listed as needed. What is needed is covering (D3). Disjointness is true but unused. |
| D-F3 | "Lap g_k <= 1 everywhere (Lemma D0 plus the web clause)" | cosmetic | This also needs covering, to reach every point. Fine given D3. |

## D overall

* (a2) for every diamond circle C_k, all k >= 1, is proved, given Annals Lemma 4.4 and the two fixed Prop. 4.3
  reductions. Lemma D0, D, D3 and D4 replace Lemmas 4.5 and 4.6.
* Reruns: `diamond_ir.py 120` PASS and `diamond_web.py 200` PASS. Logs: `rerun_diamond_ir_120.log`,
  `rerun_diamond_web_200.log`.
* Not checked: whether the diamond circles as parametrised (C_k = (2k(k+1), 2k^2 - 1, 2k(k+1))) are exactly the circles
  the band-packing argument needs, beyond the curvature list 4, 12, 24, ....
