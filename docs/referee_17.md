# Referee 17 (written by R16): L23's T1/T2 closures (3f45146), the mirror-orientation circles (REPORT 11.7 M32, 11.11 M34)

Objects:
- `lines/L23/REPORT.md` 5.3 (T1 for i = 1, T2), `annals_t12.py`, `annals_t12.log` (commit 3f45146);
- REPORT 11.7 "Mirror circles" (3f45146) and 11.11(a) (553cedb, M34; read on `claude/sleepy-newton-ik980m`, not yet
  forwarded to me), `annals_mirror_sym.py`, `annals_76sym.py --mirror`.
- Not refereed here: 11.11(b) (one unit parent), the Claim 7.9 ordering fix (task 3: not yet sent), and R14's two
  PASS WITH FIX items (task 4: not yet applied as of 553cedb; see sec. 4).

Source: `gamma.tex` of arXiv 1309.3267v4, fetched into a scratch directory, never committed. Line numbers are of that
file (they agree with referee_14/16: l.1089 Lemma 6.1, l.1478 T6, l.1652 Claim 7.9).

Scripts (`analysis/referee_17/`). Each takes the path of a clean `git archive` copy of `lines/L23` and imports only
L23's tile builder (`annals_odo`, `annals_succ.config`, the parsed figure). All run with `python3 -I`.

| script | log | what |
|---|---|---|
| `r17_t12.py` | `r17_t12.log` | C5 (Annals' "any 5 of the 6 tiles" claim) on the lift of G; mutants of SYM and RING |
| `r17_conj.py 600` | `r17_conj_600.log`, `r17_conj_600_mutant.log` | conjugation vs. L23's relabelling, all 30 labelled tiles, both orientations |
| `r17_conj_sym.py` | `r17_conj_sym.log` | the same, symbolically (sympy, exact), and the induction step |
| `r17_t6lit.py 600` | `r17_t6lit_600.log` | T6 read literally in a mirror circle's own labels |
| `r17_sigma_phi.py 600` | `r17_sigma_phi_600.log` | φ is unique only up to T0's central symmetry |

## 0. Bottom line

1. **T1 (i = 1) closure: PASS WITH FIX.** Steps 1 and 3 are right. Step 2 ("Annals' argument applies verbatim") needs
   two lines it does not have (sec. 1.1). The ordering is clean (sec. 1.4).
2. **T2 closure: PASS WITH FIX.** SYM, RING and the Brouwer/component step are correct (reruns IDENTICAL, mutants
   rejected). The scope sentence "RING lives on G, which the mirror relabelling maps to itself" is false as worded:
   φ is not an automorphism of G (sec. 1.3).
3. **Ordering: PASS.** Neither closure uses T1(C0), T2(C0) or a 6.1 conclusion before it is available. They inherit
   R14's Claim 7.9 circularity through 6.1-EDGE and add none. So their status must read "[proved] modulo the 7.9
   ordering FIX", like T6.
4. **Mirror circles: Annals' normalisation DOES justify the relabelled decomposition.** The relabelling φ (slots
   2<->3, R index t -> (1,0,3,2), signs kept) is exactly the label map induced by conjugation κ(z) = z̄. That is,
   φ when ε = +1 and σ∘φ when ε = -1, where σ is T0's central symmetry and ε is the per-circle sign defined in
   sec. 2. Proof: symbolic plus a finite base, and checked at 210/210 mirror circles at c <= 600, on all 30
   labelled tiles. There is no gap between "conjugate" and "relabel": relabelling is what conjugating does to
   labels.
5. **L23's account of the mirror circles is wrong at one point: FAIL (wording), FIX = retract.** REPORT 11.7 says the
   decomposition "is NOT the reflection of any Annals-order decomposition (all 4 reflections, 54/54 negative)".
   11.11(a) adds "Why conjugation is not the right reduction … Def. 7.1's offset is chiral, so conjugating the tuple
   produces a different decomposition (with +i)". Both are false. κ maps every mirror circle's tile *and* its Def. 9.3
   decomposition piece for piece onto its conjugate circle's, which is in Annals order. The "+i" is absorbed because
   the vectors transform as v ↦ ε·i·v̄ with indices reversed, not as v ↦ v̄. The "4 reflections" check is in no
   committed script.
6. **What Annals really leaves unstated (fixable, not false):**
   - (G1) the transformation law of v under conjugation (sec. lattice-sym, l.1052-1063, says only "in the obvious
     way");
   - (G2) that Def. 7.1 prototiles are conjugation-equivariant;
   - (G3) that T6 and Claim 7.7's figure-defined G are *label* statements. A mirror circle in its own clockwise labels
     satisfies T6's hypothesis c1 >= c2 > 1, but T6's first clause is **false** there (176/176, sec. 2.3). T6 holds at
     mirror circles only in the transported labels. Annals gets this implicitly from the convention c1 >= c2 >= c3
     (l.1418, l.1520).
7. **Positive consequence for L23's open item.** 11.11(a) leaves "5.4/5.5 not re-checked line by line under the
   flipped genealogy". Conjugation closes it: κ carries the whole labelled configuration (T, R, Q, S, including
   Q4^- = S4^+) to the conjugate Annals-order circle. So every labelled statement at a mirror circle (7.9, L+, T1,
   T2, T6, the ρ table) is the κ-image of the Annals-order one. L23's direct route (P1m/P2m) is a valid second proof
   (rerun IDENTICAL).

## 1. Task 1: the T1/T2 closures (REPORT 5.3, 3f45146)

Reruns (clean `git archive HEAD`): `annals_t12.py` IDENTICAL to `annals_t12.log`.

### 1.1 T1 for i = 1

| Step | Verdict | Notes |
|---|---|---|
| 1. T1^+ ∩ T1^- = Q4^- | **PASS** | ⊇ from Q4^- = S4^+ (proved, 5.2). ⊆ because the tilde tiles do not overlap. Cite 6.1-EDGE step **(1)** (11.8, tiling), not 11.9. |
| 2. T0 \ T1^- = T̃1^+ ∪ T2^± ∪ T3^± is a disc touching T1^- | **PASS WITH FIX** | The set identity is right: T2^±, T3^± miss T1^- by the tiling. But "Annals' argument (via the disc-set step of 11.8) applies verbatim" skips two things. See (F1), (F2) below. |
| 3. Point reflection σ | **PASS** | σ(T_i^+) = T_i^- needs only Def. 7.1's offsets ±w_i and the parents' 180° symmetry (IH). So σ(T0) = T0 and σ(T0 \ T1^-) = T0 \ T1^+. It does not use T2(C0). |

**(F1) "5 tiles connected with connected complement" is not checked anywhere in L23. It is now [cert].**
`r17_t12.py` C5, on the L-periodic lift of Claim 7.7's G (window radius 8):
- all six 5-subsets of the cluster, and the full cluster, are connected;
- each has no finite complementary component;
- the left-out tile is G-adjacent to the five.

This is combinatorial on G, so it holds for every generic circle, and for mirror circles through the isomorphism of
sec. 2.

**(F2) From G to the actual tiles.** 11.8's disc-set step is about dual cells of a drawing of G, not about the tiles.
The transfer needs the tiling to be a cell complex dual to G. That follows from 6.1-EDGE (1)-(4) plus one fact the
REPORT has only as [cert] (C77): **no lattice vertex lies in 4 tiles.** It has a two-line proof:
- if x lies in 4 tiles A, B, C, D in cyclic order, then A and C meet at x;
- under EDGE no edge at x lies in both A's and C's footprints, so A ∩ C = {x} (it is a path, hence connected);
- but {A, C} ∈ E by (4), and P.ints requires >= 2 common vertices. Contradiction.

So E-pair intersections are arcs with >= 2 vertices whose distinct endpoints ρ(F) ≠ ρ(F') are the 3-tile points.
Then:
- A finite vertex set K with G[K] connected and no finite component of G - K gives a closed disc. In the dual of a
  triangulation no pinch point is possible: only 3 cells meet at a point, and any two of them share an edge.
- "Touching": T0 = A ∪ B with A, B closed discs, T0 a disc and disjoint interiors. Then χ(A ∩ B) = 1, so A ∩ B is one
  arc. It has >= 2 vertices by P.ints, and it is not all of ∂B.

Suggested text: add these lines to 5.3 step 2, and cite `r17_t12.py` C5 (or move the check into `annals_t12.py`).

### 1.2 T2

| Step | Verdict | Notes |
|---|---|---|
| SYM (sympy identity) | **PASS** | Rerun IDENTICAL. I checked the inputs by hand against e.leftdecomp (l.1423-1442) and Lemma 5.1: v_i0 = (v13 - i v21, v21 - i v32, v32 - i v13), v_0i = i v_i0, w_i = (v_kj - i v_kj)/2 with (k,j) = (3,2), (1,3), (2,1). Mutant: R_i^1, R_i^3 built with v_0k instead of v_0j → rejected. The identity is linear in v21, v32 (exact POLY). Note: ρ(S) = S follows directly from SYM and the parents' 90° symmetry as real sets. The grid argument is then needed only to make ρ act on squares, and it is right: S is finite and has both horizontal and vertical boundary edges, so c* is not an edge midpoint. |
| RING (finite check on G) | **PASS** | Rerun IDENTICAL. N is the set of quotient edges at nonzero offset, which is the set of cluster neighbours. Mutants: a spurious edge T1+ - T3-@(2,0) → rejected; R10 shifted by v_01 → rejected. Deleting figure edges is *not* a valid mutant: each quotient edge appears in the figure several times, through R-R translates (deleting both R20-T edges changes nothing). This is redundancy, not weakness. |
| "Disjoint" and "closed off" | **PASS** | R_i^t ⊆ (tilde tile at nonzero offset) ∪ (Q4^- + offset ⊆ T1^- + offset), so S ∩ T0 = ∅. A square s ∉ T0 edge-adjacent to T0 lies in a tilde tile meeting a cluster tile, hence an E-neighbour at nonzero offset (6.1-EDGE), hence (RING) inside an R. |
| Brouwer / component step | **PASS** | c* ∈ ½Z² (doubled centroid integral). Edge midpoint: excluded above. Square centre: that closed square contains c* ∈ I(T0) in its interior, so it is in T0 and ρ fixes it. Vertex: T0 ∋ s, σ(s); if ρ(T0) ≠ T0 then ρ(s) ∉ T0, but s and ρ(s) are edge-adjacent non-S squares, hence in one component. Contradiction. All four cases are covered. |
| Scope sentence "RING lives on G, which the mirror relabelling of sec. 11.7 maps to itself" | **FIX** | φ is **not** an automorphism of G: T2^± have link length 6 and T3^± have 4 (`annals_77graph.log`), and φ swaps them. Correct statement: φ maps a mirror circle's own graph G_m onto G and permutes the 12 R labels among themselves. So RING (and C5, and SYM, which is label-intrinsic) transfer. The isomorphism itself is sec. 2 (proved), not only [cert]. |

### 1.3 Ordering (the hazard R14 found)

- T1(C0) uses 6.1-EDGE conclusions (1)-(4), Def. 7.1, Q4^- = S4^+ (5.2) and the parents' T2 (IH). These come after
  Claim 7.7, as in Annals.
- T2(C0) uses the above, T1(C0) (disc, 4-connected), SYM and RING.
- Neither uses T2(C0), T3-T6(C0) or Claim 7.9, and neither feeds anything upstream of 6.1.
- **PASS: no new circularity.** But "[proved, given the induction hypothesis and 6.1-EDGE]" currently means "modulo
  R14's Claim 7.9 ordering FIX", since 6.1-EDGE's hypotheses go through 7.9. The 5.3 status lines (and USES) should
  say so until task 3's fix is accepted.

## 2. Task 2: mirror circles and Annals' normalisation

Annals (l.1520, the opening of Lemma 7.3's proof; L23 cites "l.1592", which is T4's proof): "rotating the parents …
and possibly conjugating the original tuple using the symmetries in sec. lattice-sym, we may assume C3 is a parent of
C2 and C2 is a parent of C1". Also l.1418: "we assume c1 ≥ c2 ≥ c3, using the symmetries".

### 2.1 What conjugation does (proved here)

Let κ(z) = z̄. Conjugation maps B to itself (sec. lattice-sym). It reverses orientation, so the clockwise quadruple
(C0; C1, C2, C3) goes to (C̄0; C̄1, C̄3, C̄2): **slots 2 <-> 3**. Write v' for the conjugate quadruple's vectors.

- **(VEC)** v'21 = ε i conj(v13), v'32 = ε i conj(v32), v'13 = ε i conj(v21), with a sign ε = ±1 per lineage.
  - `r17_conj_sym.py` (S1): VEC passes to all three children under Annals' successor rule (sec. 5.3, as built in
    `enumerate_quads`), with the same ε.
  - Base [cert, `r17_conj.py` ALL]: VEC and the (2 3) slot map hold for all 1,226 proper quadruples of the period at
    c <= 600, including the c0 = 9 children of the two roots.
  - The two c0 = 4 roots are self-conjugate with a unit parent in slot 0, so their transposition is (1 3). Recorded,
    not needed.
  - So VEC holds on the whole forest. It is **not** v ↦ v̄, which is presumably the "obvious way" L23 tried.
- **(S2) Def. 7.1 offsets.**
  - κ((v_kj - i v_kj)/2 at slot m) = ε (v'_k'j' - i v'_k'j')/2 at slot m' = (1, 3, 2)[m].
  - So T_m^± ↦ T_m'^(±ε).
  - By induction on the forest (unit squares and degenerate line tiles are κ-invariant up to translation),
    **T_C̄ = κ(T_C) + τ, piece for piece**. This is (G2), proved without using Lemma 7.3.
- **(S3)** κ(v_i0) = ε v'_i'0 and κ(v_0i) = -ε v'_0i'. So T3-T5's neighbour sets map onto each other: the statements
  are κ-invariant.
- **(S4) e.leftdecomp.** κ(R_i^t) = R_i'^t', with t' = (1,0,3,2)[t] for ε = +1 and (3,2,1,0)[t] for ε = -1.
  - Mutant: the identity R-index map is rejected.
- **[cert, `r17_conj.py 600`]** 210 mirror and 210 Annals-order circles. For each one:
  - the conjugate circle exists in the period and has the other orientation;
  - κ(T_q) is a translate of T_r;
  - all 30 labelled tiles (T, R, Q, S; 26 where C4 is a line) map one to one onto labelled tiles;
  - the label map equals **φ⁻¹ for ε = +1 (105 circles) and (σ∘φ)⁻¹ for ε = -1 (105)**, exactly;
  - Q4^± and S4^± also map correctly (Q4+ ↦ Q4+ or S4-, and so on).
  - Mutant: φ with R index map (0,1,2,3) → 210/210 "NEITHER".

### 2.2 Verdict on "conjugate" vs "relabel"

- They are the same thing. Conjugating the tuple moves the tile by a reflection, and the induced map on labels is φ
  (or σ∘φ). L23's search found φ as "the unique relabelling (288 tried)". `r17_sigma_phi.py`: σ∘φ also gives 12
  single-vertex faces (210/210), while a T-sign swap without Q <-> S fails. So "unique" should read "unique up to σ"
  (σ∘φ is outside L23's search space).
- So Annals' normalisation is **sound**, given (G1) VEC and (G2) equivariance, which Annals does not state and which
  are now proved (sec. 2.1).
- The only real content of "relabel" is (G3): Lemma 7.3's T6, Fig. f.righttile and Claim 7.7's G carry labels, and
  the WLOG changes the labels.

### 2.3 (G3): T6 read literally at a mirror circle is false

`r17_t6lit.py 600`, on the 176 circles of each orientation with c4 > 0. In a mirror circle's own clockwise labels,
c1 > c3 > c2 > 1, so T6's hypothesis "c1 ≥ c2 > 1" (l.1478) holds. Results:
- **T6, first clause: FAILS on 176/176 mirror circles.** T1^+ meets T3^+ (not drawn adjacent in Fig. f.righttile).
  Also R31 meets T3^-, and R33 meets T3^+ (probe at c <= 300, 54/54).
- T6, second clause: holds, but only **vacuously** (T1^+ ∩ T2^+ = ∅ on 176/176).
- Third clause: holds.
- Relabelled by φ, all three clauses hold on 176/176. Annals-order circles hold literally, 176/176.

So T6 as printed is a statement about normalised labels, and users at mirror circles must apply it transported.
L23's 11.11(a) already says "Mirror circles use the relabelled statement (e.g. foot(T1^+) ∩ foot(T3^+) ⊆
foot(Q3^+) ∩ foot(T3^+))". That is right, and this is the evidence that it is *necessary*, not a convenience.

FIX for L23:
- state T6 at mirror circles explicitly as the φ-image;
- note that its literal reading fails there;
- in USES, flag every downstream consumer of T6 / G / ρ at mirror circles (9.6 completeness, 9.10, 10.3, L21's (T7)).
  `annals_succ.faces` and `annals_rho --mirror` already relabel. I have not audited other consumers.

### 2.4 L23's text: items to fix

| Location | Verdict | Fix |
|---|---|---|
| REPORT 11.7 (3f45146): "Their tile is a reflection of an Annals-order tile, but the Def. 9.3 subtile decomposition is NOT the reflection of any Annals-order decomposition. All 4 reflections were checked, 54/54 negative." | **FAIL** | Retract. It is the κ-reflection of the conjugate circle's decomposition, piece for piece (sec. 2.1). The check is not in any committed script, so it cannot be audited. It probably compared pieces under identical labels. |
| REPORT 11.11(a) (553cedb): "Why conjugation is not the right reduction … Def. 7.1's offset is chiral, so conjugating the tuple produces a different decomposition (with +i) … does not literally reduce Lemma 7.3" | **FAIL** | Retract. Replace with sec. 2.1: conjugation does reduce it, with VEC and the label transport φ / σ∘φ. |
| "l.1592" (11.7 and 11.11) | FIX | l.1520 (and l.1418). |
| 11.7 / 11.11: "exactly one relabelling … φ" | FIX | "unique up to σ". |
| 11.11(a): "5.4/5.5 not yet re-checked under the flipped genealogy" (open) | **closed by sec. 2.1** | κ maps the whole labelled configuration, Q4^- = S4^+ included, to the conjugate Annals-order circle. Claim 7.9, L+, T1, T2 and T6 at a mirror circle are the κ-images of those at its conjugate. The conjugate has the same c0, so the induction is unaffected. |
| 11.11(a): direct route (v23 = -i v32, P1m 18/18, P2m 6/6, VAL --mirror 2,384) | **PASS** | Reruns IDENTICAL (`annals_mirror_sym.py`, `annals_76sym.py 600 --mirror`, clean archive of 553cedb). An independent second proof of P1-P2 at mirror circles. |
| 5.3 scope sentence on RING | FIX | sec. 1.2. |

## 3. Task 3 (Claim 7.9 ordering fix)

Not yet received. It will be refereed first when it arrives.

## 4. Task 4 (R14's two PASS WITH FIX items)

As of 553cedb, neither is applied:
- no lift connectivity / orientability / simpliciality in P3 (`r16_p3.py` content);
- no opposite-cyclic-order sentence or "max over all intersecting pairs" in 11.9 (2).

To be confirmed when L23 applies them.
