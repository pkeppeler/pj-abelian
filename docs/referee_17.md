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

## 3. Task 3: the Claim 7.9 ordering repair (L23 M35, fdcc6f4, REPORT 11.12)

Reruns (clean `git archive` of `claude/sleepy-newton-ik980m` at da6cf29; L23's files are unchanged since fdcc6f4):
- `annals_79.py 600`: IDENTICAL;
- `annals_77graph.py`: IDENTICAL.

Mutants: `r17_m35_mutants.py 300`, log `r17_m35_mutants.log`. All are caught:
- (R) tested against Q4^- shifted by (3,0);
- (R) tested against T̃1^- shifted by (5,0);
- all quotient offsets doubled → lift index 4;
- one edge offset perturbed → E = 19, χ = -1, not orientable.

### 3.1 (a) The reduction "Claim 7.9 ⇐ IH + (R)", line by line: **PASS**

| Step | Verdict | Notes |
|---|---|---|
| 1. IH inputs | **PASS** | All are exactly what the IH gives. (i) \|T1^±\| closed discs: T1 for C1. (ii) T̃1^± = T_{C1} \ (its C4-subtile) are tiles: T1 for Q1 = (C1; C4, C2, C3), slot 1. This is the i = 1 case of T1 *at Q1's level*, so the induction now carries "modulo (R)" at every level. That is fine, but the status line should say "(R) for all circles". (iii) \|T4\| a closed disc containing p: T1 for C4, plus Brouwer for the point reflection about cent(T4) (T2 for C4). If c4 = 0 the claim is empty, and c4 = 1 is a single square. (iv) σ(T1^+) = T1^-: this needs p = cent(T4) to be the midpoint of cent(T1^±), i.e. p = cent(T0). That follows from **Q4^- = S4^+ (5.2, proved from the Def. 7.1/Lemma 7.2 offsets)**, which step 1 uses but does not list. FIX: list it. |
| 2. The curve γ = α·σ(α) | **PASS** | β exists by (ii). σ(α) ends at σ²(b+) = b+, so γ closes. γ meets only open S-squares, their centres, and relative interiors of S-S edges, so it misses \|T4\| and all lattice vertices. Odd winding: the argument change along α is π mod 2π (endpoints antipodal about p), and σ preserves it. \|T4\| is connected, contains p and misses γ. Note: T̃1^+ ∩ T̃1^- may be nonempty at this stage (the 6.1 tiling is not available). Nothing in the proof needs it to be empty. |
| 3. γ = B·A, and the path C | **PASS** | B: m(e) → centre(b-) → β → centre(σb+) → m(σe), all in squares of T̃1^-, so B ⊂ \|T1^-\|. A = σ(B) ⊂ \|T1^+\|. C: e ⊂ \|b+\| ∩ \|b-\|, v ∈ \|T4\|, \|T4\| ⊂ \|T1^+\| ∩ \|T1^-\| (T4 is a subtile of both), and \|T4\| is path-connected. |
| 4. Winding 0 off \|T1^+\| ∪ \|T1^-\| | **PASS** | "Simply connected by the IH" is exactly right: T1 for C1 makes I(T_{C1}) a closed topological disc, hence simply connected. Both homotopies stay inside the discs, so they avoid x. |
| 5. Conclusion | **PASS** | The centre(t)–centre(s) segment avoids γ: int t (T4), int s (∉ U ⊇ S), a lattice vertex, or the relative interior of a T4|outside edge. centre(s) ∉ \|T1^+\| ∪ \|T1^-\|. This gives Annals' vertex form ("s_x ∩ foot(Q4^-) = ∅"), and the edge form and the l.1666ff uses follow. |
| (R) ⇐ touching triple | **PASS** | Q2^+ and S3^- don't overlap S4^+ = T4, so they lie in T̃1^±. Their touching path contains the triple point x ∈ ∂T4 and has >= 2 vertices, so it has an edge at x. Each such edge has a Q2^+ square on one side and an S3^- square on the other (EDGE). The endpoint property is not even needed. |
| (R) itself | **open, honestly labelled** | [cert] 732/732 (rerun IDENTICAL, mutants caught). The symbolic tie to an IH T5 instance needs the six-order case split. I agree that route (ii) (bounded pattern) is unavailable. |

### 3.2 (b) No new circularity: **PASS**

- The inputs are: T1/T2 for C1 and C4, T1 for Q1, Q4^- = S4^+ (symbolic, 5.2), the Def. 7.1 offsets, and (R).
- None of them is T1-T6 for C0, a 6.1 conclusion at this level, Claim 7.6's step (ii) for C0, or 7.9 itself. (R) is
  a statement about C1's and Q1's pieces, to be proved from IH T5 instances.
- Hence 6.1's hypotheses at C0 (P.ints and the tilde paths) now depend only on the IH plus (R). The chain R14 found
  (6.1 hyp ⇐ 7.9 ⇐ T1(C0) ⇐ 6.1) is broken.
- The M33 closures (sec. 1) and T6 sit after 6.1 and inherit "modulo (R)". This agrees with L23's ordering note.
- Orientation: the reduction names only C1, C4, Q1, T4 and σ, so it is label-free. sec. 2.1 (conjugation) covers
  mirror circles in any case.

**Residual FIXes (minor):**
- (i) list Q4^- = S4^+ among step 1's inputs;
- (ii) the status is "modulo (R) at every level of the induction", not just at C0;
- (iii) USES l.144 "The T1/T2 gaps of REPORT 5.3 are closed (M33)" should add "modulo (R), with referee_17 FIXes F1/F2".

## 4. Task 4: R14's two PASS WITH FIX items (applied in fdcc6f4)

| Item | Verdict | Notes |
|---|---|---|
| P3 lift checks (`annals_77graph.py` `lift_checks`) | **PASS** | (S): no loops (a, a, 0), and 18 edge orbits = E from χ. Edges in the lift are determined by their endpoints, so this is simpliciality. (C): T1+ copies reachable within offset radius 6 generate Z² (determinant gcd 1). Since every link is one cycle, all orbits are connected to T1+. (O): a sign search over 2^11 finds an assignment using every oriented edge orbit exactly once. Together with χ = 0 this gives the plane as a Z²-cover of an orientable torus, so the lift is 3-connected (R14's argument). Mutants M77c and M77o are caught. |
| 6.1-EDGE (2) restatement (11.9) | **PASS WITH FIX** | The opposite-cyclic-order sentence and "max over all pairs with disconnected intersection" are both in. The new justification that {T2, T3} qualifies has a hole. "The other arc carries the remaining T1-T2 contacts" holds only if one of the two consecutive components X_a, X_b has an edge, or X has a third component. If X_a = {x} and X_b = {y} are single vertices and there are no other contacts, the complementary arc P2' of ∂T2 may be bordered entirely by T3. Then T2 ∩ T3 = P2' is connected, and {T2, T3} does not qualify. **Patch:** in that case T2 meets only T_S tiles, T1 and T3, so {T1, T3} separates T_S ∪ {T2} from the (infinite) rest of G. G-edges imply intersection (P.ints), so this is a 2-cut, contradicting 3-connectivity (P.graph). Add that sentence. |

## 5. Status after this round

- T6, T1, T2 at C0: [proved] modulo (R) (at every level) and the Ford/Diamond base, plus the FIXes above.
  - F1/F2 (sec. 1.1): the 5-set disc step.
  - Q4S4 listed in 11.12 step 1.
  - The 6.1-EDGE (2) single-vertex patch.
  - The RING scope sentence.
  - Retracting the two mirror statements (sec. 2.4).
- Row 15 correctly keeps T6 at [cited + cert] until (R) is proved.

## 6. Task 2 follow-up: R14's sec. 9 ruling, L21 JC.md 2.38, and "one relation flips"

Sources: docs/referee_16.md sec. 9 (c417fe8); `lines/L21/JC.md` 2.38-2.39 and `mirror_sym.py` (044219f, d3a6a57).
All read on `claude/sleepy-newton-ik980m` at da6cf29.

**Which reading of Annals is right.**
- L23's reading is right in substance: the l.1520 normalisation by conjugation covers the mirror circles. Sec. 2.1
  proves it.
- R14's ruling ("conjugation ... and L23 shows no reflection maps the decompositions, so the mirror half is [cert]
  only") rests on L23's 54/54-negative reflection check. That check is wrong (sec. 2.4). κ maps every mirror circle's
  decomposition onto its conjugate's, piece for piece.
- So the paper's proof of 7.3 has no gap here in the argument. It has **a step we could not follow as written**: the
  paper says the symmetries extend to the vectors "in the obvious way" (sec. lattice-sym). The needed law is
  v' = ε·i·v̄ with indices reversed and the parent order transposed. With it, Def. 7.1 prototiles, the R tiles and
  the double decomposition are conjugation-equivariant. The labelled T6 statement and Fig. f.righttile must then be
  read in the transported labels (sec. 2.3).
- Both repairs (L23 11.11, L21 2.38) are valid direct proofs that bypass this step. They are not needed to rescue
  Annals.

**L21 JC.md 2.38 (items 1-5): PASS.**
- `mirror_sym.py 600` rerun from a clean archive: IDENTICAL. It is consistent with L23's `annals_mirror_sym.py`
  (same flip, 18/18, 6/6, 4/18 control).
- My mutants, monkey-patching L21's R-index map:
  - identity → P1 0/18;
  - (3,2,1,0) with signs kept → P1 0/18;
  - (1,0,3,2) → 18/18.
  So only φ passes, as sec. 2.1 predicts: σ∘φ also needs the sign swap and Q <-> S.
- **Items 4-5 (G(mirror) = σ(G) via 6.1-EDGE): not circular, given one reading.** 6.1-EDGE is applied to the tilde
  tiling of the mirror circle with **E := σ(E_fig)**, a combinatorially defined set (as Annals defines G from the
  figure, l.1567). Its hypotheses are then checked for that E:
  - P.graph, P.periodic: by the isomorphism and the area identity;
  - P.ints, P.threes: from the items 2-3 touching instances via the IH, plus, at T̃1^±, Claim 7.9 / L+. These are now
    IH + (R) (sec. 3), label-free.
  - "G(mirror) = σ(G)", meaning the real intersection graph, is then 6.1's *conclusion*. It is not used before.
- FIX (wording): L21's first bullet ("G's edges are the touching pairs ... so σ(G) ⊆ G(mirror) as a set of faces")
  reads as if G were the real touching graph *before* 6.1. That would be circular. Drop the bullet, or reword it as
  "σ(G)'s faces are touching triples (IH), which supplies P.ints/P.threes".
- Items 4-5 are also modulo (R), through P.ints/P.threes at T̃1^±. L21 does not say so.

**"Exactly one Lemma 5.1(c) relation flips": a complete account, PASS.**
- Among the pairs used, {C1,C2}, {C1,C3}, {C1,C4}, {C2,C3}, only {C2,C3} reverses parenthood between the two
  normalisations. The children (5.1(b)), the superbasis (5.1(a)), the Def. 7.1/leftdecomp/inverse-step placements
  and v(4,1) are slot formulas.
- The only other change is which middle quadruple is the IH one (Q2' = (C3; C2, ...)). Both repairs have it.
- Independent confirmation: sec. 2.1's conjugation check uses the *real* forest vectors (VEC on 1,226 quadruples) and
  real tiles (all 30 labels, 210/210). That would expose any further hidden difference, and there is none.

## 7. Task 3, second round: (R) proved symbolically (L23 M37: 5806e40, 1c1e5b8, 2dbf840)

Reruns (clean `git archive` of `claude/sleepy-newton-ik980m` at L23's M37 state): `annals_79.py 600` IDENTICAL,
including the 12 SYM lines.

Independent check: `r17_R_t5.py 600`, log `r17_R_t5_600.log`; mutant log `r17_R_t5_600_mutant.log`.
- It runs on the *real* Def. 9.3 placements, not L23's symbolic engine.
- For every circle with c4 > 0 in both orientations, at most one unit parent, and for both triples (1,464 triples),
  it takes D0 to be the triple's circle of largest curvature and uses D0's *actual stored quadruple*: its slots and
  v_i0.
- It then requires T5 with (i, j) a **rotation pair**, as Lemma 7.3 states T5 for "(i,j,k) any rotation of (1,2,3)",
  up to i^s.

### 7.1 (a) The winding reduction: **PASS**

Unchanged since fdcc6f4; sec. 3.1 applies. Small FIX still open: list Q4^- = S4^+ (5.2) among step 1's inputs. It
gives p = cent(T4) = cent(T0), hence σ(T1^+) = T1^-.

### 7.2 (b) T5 with i^s is exactly the IH statement for these triples: **PASS WITH FIX**

- On the real data, all 1,464 triples are exact T5 instances of D0's own quadruple with (i, j) in rotation order.
  No triple matches *only* in the wrong cyclic order, and none matches in both orders.
- Mutant: demanding the opposite cyclic sense fails 1,464/1,464.
- The centre is C4 in 360 triples per orientation (= 2 × 180, the c4 > c2, c3 circles), and C2 or C3 in the rest.
  This matches L23's per-order counts.
- **The gap in L23's symbolic check.** `annals_79.sym` accepts any two distinct parents (Di, Dj) of the centre. It
  does not impose that (Di, Dj) is a rotation pair of the centre quadruple's clockwise order. The hits it prints are
  in the right order, but the check as written would also accept wrong-order matches, which are not T5 statements.
- **Proof of the order (for the write-up).** The successor rule (l.847) puts the old child in the replaced parent's
  slot. Q1 = (C1; C4, C2, C3) is the successor of the quadruple of Y, the youngest of C4, C2, C3. So Y's quadruple
  is Q1's cyclic order with X (its third parent) in Y's slot:
  - Y = C4: (X, C2, C3), so (C2, C3) is a rotation pair;
  - Y = C2: (C4, X, C3), so (C3, C4) is;
  - Y = C3 (mirror): (C4, C2, X), so (C4, C2) is.

  These are exactly the printed hits ("centre C4, parents C2, C3"; "centre C2, parents C3, C4"; "centre C3,
  parents C4, C2").
- **FIX:** add the rotation-pair constraint to `annals_79.sym` (and this paragraph to 11.12).
- **T2 / i^s:** this is legitimate. Rotating a touching triple by 90° about cent(T0) maps each tile to a translate of
  itself: T2 for D0 and for the two parent circles, all IH. Touching is invariant under rotation.
- **The Ford/Diamond base enters here.** The centre quadruple is Ford or Diamond in 196 of the 732 triples per
  orientation (132 with centre C2/C3, 64 with centre C4). There, T5 is sec. 4's [cited + cert]. So "(R) [proved]"
  means "proved from the IH, *including the Ford/Diamond base*". That agrees with the stated scope "modulo the
  Ford/Diamond base", but 11.12 should say that the base is used here too.

### 7.3 (c) "Child = larger curvature": **PASS**

- Annals l.840 defines a proper quadruple by c0 > max{c1, c2, c3} (plus clockwise tangency). So every parent has
  strictly smaller curvature than its child, and Lemma 5.1(c), v_01 = i v_10, is a child/parent statement.
- Among the mutually tangent C2, C3, C4, the youngest has the other two among its three parents. They are tangent to
  it and have smaller curvature, and a circle of B has exactly three tangent circles of smaller curvature: its
  parents.
- Equal curvatures can therefore occur only between two circles that are not child/parent in a proper quadruple. In
  scope (c2 >= 4) that means c3 = c4 = 1.
- There the centre is C2 (unique maximum in every one of the 1,464 real triples), and only C2's relations to C3 and C4
  are used.
- `annals_79.sym`'s sign rule v(b, a) = -i v(a, b) when (a, b) is (child, parent), else +i, is exactly 5.1(c) read
  both ways.

### 7.4 Ordering after M37: **clean, modulo the Ford/Diamond base**

- 6.1's hypotheses at C0 now rest on: P1-P4, Claim 7.9 ⇐ (IH: T1/T2 for C1, C4; T1 for Q1) + Q4S4 + (R), and
  (R) ⇐ T5 of the youngest circle's quadruple (IH, or sec. 4).
- None of these is a conclusion at C0. T1(C0), T2(C0) and T6(C0) then follow after 6.1.
- So **T6, T1 and T2 read "[proved] modulo the Ford/Diamond base"**, once the open small FIXes are written:
  - sec. 1.1 F1/F2: the 5-set disc step;
  - sec. 1.2: the RING scope sentence;
  - sec. 3.1: list Q4S4;
  - sec. 4: the 6.1-EDGE (2) single-vertex patch;
  - sec. 7.2: the rotation-pair constraint in `annals_79.sym`.

  None of these changes a conclusion.

### 7.5 L23's concession on the normalisation (REPORT 11.7, 4948833)

L23 struck its l.1592 reading through and wrote "the paper's normalisation does NOT give σ … I concede it".
- That retracts the wrong thing. sec. 2 shows the normalisation *does* give σ (as φ or σ∘φ), on real data and
  symbolically.
- What should be retracted is the "no reflection maps the decompositions (54/54)" sentence, still present in 11.7
  and 11.11.
- Recommended README wording: "the paper's 'possibly conjugating' is a step we could not follow as written; it is
  correct once the conjugation law for the vectors v (v' = ε i v̄, indices reversed) is supplied, and the labelled
  statements (T6, Fig. f.righttile) are read in transported labels; independently, σ is proved directly (L23 11.11,
  L21 2.38)".
- The orchestrator's draft wording "no reflection maps the decompositions" is factually false and should not go in.

## 8. (R) in all six tangency orders, per the orchestrator's brief (L23 M37: 5806e40, 1c1e5b8, 2dbf840); and b261450

Scripts:
- `r17_R_sym.py` (log `r17_R_sym.log`): L23's symbolic (R) step re-implemented **with** the T5 rotation-pair
  constraint, and four mutants per order. It uses L23's linear-form engine and P2's offsets `pc`.
- `r17_R_t5.py 600` (sec. 7): the same on real data.
- `annals_79.py 600`: rerun IDENTICAL (sec. 7).

### 8.1 (a) Exhaustive, and hypotheses only IH + Q4S4 + Def. 7.1 offsets: **PASS**

- **Exhaustive.** C2, C3, C4 are mutually tangent, so curvatures can tie only between two circles that are not
  child/parent (proper = strict, l.840). With c2 >= 4 and c4 > 0 that leaves only c3 = c4 = 1 (or c2 = c4 = 1 in the
  mirror orientation).
  - Annals orientation (C3 a parent of C2, so c2 > c3): c4 lies above c2, between c2 and c3, or below c3. That gives
    three orders, plus the tie, which is in the last order.
  - Mirror: the same with 2 and 3 swapped.
  - Six orders in all, which matches Annals' Fig. f.sixdecompositions. The real data put every one of the 732
    circles in one of them (sec. 7).
- **Hypotheses.** Each order's proof uses:
  - the piece offsets of Q2±, Q3±, S2±, S3±, S4+ relative to each other (Def. 7.1 offsets for C1's decomposition
    and the inverse forest step; S4+ = Q4- is Q4S4);
  - the three known pair vectors v(C2,C4) = v21 + i v32 and v(C4,C3) = v13 - i v32 (the inverse step of the
    successor rule: I re-derived both from `enumerate_quads` by hand), and v(C3,C2) = v32;
  - Lemma 5.1(c) for the reverse vectors;
  - **T5 and T2 for the quadruple of the youngest circle Y ∈ {C2, C3, C4}** (IH, or the Ford/Diamond base).

  No tiling, no 6.1, and no T1-T6 at C0.

### 8.2 (b) Each symbolic step, with mutants per order: **PASS** (the earlier FIX stands)

- Each order gives exact T5 instances for both triples, at s = 1 and s = 3, **with the rotation pair imposed**:
  - Y = C4: (C2, C3);
  - Y = C2: (C3, C4);
  - Y = C3: (C4, C2).

  This derivation is in sec. 7.2, from the successor rule.
- Mutants, per order, all as expected:
  - **MC**, the centre's genealogy with one parent flipped (so 5.1(c) is applied the wrong way round): caught in
    6/6 orders.
  - **MV**, the sign of the inverse-step term flipped in a known vector that the centre's T5 uses (v(C4,C3), or
    v(C2,C4) at a C2 centre): caught in 6/6. (Perturbing v(C4,C3) at a C2 centre changes nothing, and correctly so:
    that T5 uses only C2's relations.)
  - **MR**, rotation pair reversed: caught in 6/6.
  - **MG** (control), genealogy of the pair *not* containing the centre flipped: unchanged in 6/6. This is what makes
    the tie c3 = c4 = 1 safe. There the C3-C4 pair is not child/parent, and the instance (centre C2) never uses it.
- The FIX from sec. 7.2 stands: `annals_79.sym` should impose the rotation pair, as `r17_R_sym.py` does.

### 8.3 (c) "(R) at every level" as an induction: **PASS, not circular**

- Strong induction on the curvature c0 of the child. At level c0 the proof of Claim 7.9, via (R), uses Lemma 7.3 for:
  - C1 (T1, T2);
  - C4 (T1, T2);
  - Q1 = (C1; ...) (T1);
  - the youngest Y ∈ {C2, C3, C4} (T5, T2) and its two named parents (T2).
- All of these have child curvature < c0 (c4, c2, c3 < c1 < c0). Each of those statements was proved at its own
  level by the same scheme: (R) and 7.9 there, then 6.1, then T1-T6.
- The base is Lemma 7.3 at Ford/Diamond quadruples, plus unit and degenerate tiles. It is sec. 4 [cited + cert to
  1500], and its proof does not use (R).
- So the dependency graph is well-founded. It is circular only if some input sat at level >= c0, and none does.
- "T1 for Q1 inductively" is exactly this: Q1's child is C1, at a lower level.

**Status: Claim 7.9 [proved] from the IH. T6, T1 and T2 [proved] modulo the Ford/Diamond base** (sec. 4, used both
as the induction's base and directly in 196/732 (R) instances per orientation), once the listed FIXes are written.
Still open from my FIXes (L23 has not applied them yet; the orchestrator is forwarding):
- Q4S4 as a step-1 input;
- "modulo (R) at every level", now moot because (R) is proved; replace it by the induction statement above;
- the 6.1-EDGE (2) single-vertex patch;
- the rotation-pair constraint in `annals_79.sym`.

### 8.4 b261450 (L23 M38): referee_17 fixes applied: **PASS**

| Item | Status |
|---|---|
| Retraction of "54/54 no reflection" and of "conjugation not valid" in 11.7 and 11.11(a) | Applied. The final position is "Annals' normalisation valid", with G1-G3 and the l.1520/l.1418 cite. "Unique up to σ" is written. |
| T1 F1/F2 (5.3) | Applied. C5 cited, the no-4-tiles proof, the disc and touching steps. The step-1 cite is now 6.1-EDGE (1). |
| T2 RING scope wording | Applied (φ an isomorphism G_m → G, not an automorphism). |
| G3 and downstream flags | Applied. 9.6, 9.10, 10.3 and L21's (T7) are flagged, and the unaudited `annals_96*.py` are named honestly. |
| 11.13 (Ford/Diamond base as a symbolic table) | An assessment, not a proof; nothing to referee. The plan (Presburger cells in (q1, q2); AFF in k for Diamonds) is reasonable. |

## 9. The Ford/Diamond base: citation or gap? (orchestrator item 2; L23 REPORT 11.13)

Source: `gamma.tex` sec. 4 (l.444-821; sec. 4.1 Ford l.451ff, sec. 4.2 Diamond l.721ff), sec. 7 (l.1366-1371, l.1520).

### 9.1 What Annals sec. 4 proves

Only statements about **odometers**:
- Ford: Lemma 4.1 (l.fordodo: existence and uniqueness of g_pq from the boundary formula, the three lattice
  translation rules and the E_i recursion); Lemma 4.2 (l.fordlap: Δ-periodicity, Δ = 1 on ∂[0,q]², the
  1/0/-2 values at E_i boundary crossings); Prop. 4.3 (p.ford: Δ <= 1, quasi-periodicity, maximality); Lemma 4.4
  (l.suffmax).
- Diamond: Lemma 4.5 (l.diamondodo), Lemma 4.6 (l.diamondlap), Prop. 4.7 (p.diamond); the same three kinds of
  statement, with the closed formula on T_k.
- Sec. 5.4 (Props. 5.4/5.5, l.995 and l.1022) identifies the lattice vectors with those in Lemmas 4.1/4.5.

A grep of sec. 4 for tile/tiling/touch/disc finds only descriptive uses: "fundamental domain", "the subtiles E_i
of a Ford tile [0,q]²" (a figure caption), "the fundamental tiles are square shaped". Sec. 4 **states no tile
lemma**:
- no tiling of Z² by T + Λ, and no 6 neighbours;
- no touching pairs or triples;
- no "T0 \ T_i^± is a tile touching T_i^±";
- no T6-type footprint inclusions.

### 9.2 What Annals claims sec. 4 covers

- l.1520, opening Lemma 7.3's proof: "Since we have already addressed the case of Ford circles and diamond circles,
  we may assume ...". So Lemma 7.3 (T1-T6) at Ford and Diamond quadruples is attributed to sec. 4.
- l.1366-1371 asserts that sec. 4's construction "recursively assigns tiles to each Ford circle with decompositions
  T0 = T1^± ∪ T2^±". For Def. 7.1 it says "it is only necessary to check, via p.fordlattice", the containment of the
  degenerate line footprints. That identification is asserted with a one-line indication and no proof.
- Diamond circles get no corresponding sentence at all.

### 9.3 What our chain uses at Ford/Diamond tiles, against what sec. 4 proves

| Statement used at a Ford/Diamond quadruple or circle | Where our chain uses it | In sec. 4? |
|---|---|---|
| Def. 7.1 prototile = sec. 4 tile with the E_i (Ford) / parent pieces (Diamond) as subtiles (LAYOUT) | everything below; the IH quadruples Q1, Q2 and the (R) centres | **No.** Asserted (l.1366-1371, Ford only). Proved by L23 REPORT 9.6 (Ford, symbolic in (p1,q1,p2,q2)) and 9.7 (Diamond, symbolic in k). Used as proved by referee_13; not re-refereed by me. |
| T1: the tile is a disc of area c; T0 \ T_i^± is a tile touching T_i^± | Claim 7.9 reduction step 1 (T1 for Q1 when Q1 is F/D); P.periodic (\|T̃1^+\| = c1 - c4); L+ argument | **No** |
| T2: 90° symmetry | σ in 7.9; the i^s rotations in P1, P2 and (R) | **No** (immediate for the square [0,q)² and for the L1-ball T_k, but not stated) |
| T4, T5: touching triples | P1/P2 (Claim 7.5/7.6 instances with Q1 or Q2 F/D); (R) with an F/D centre (196/732 per orientation, sec. 7.2) | **No** |
| T3 / Thm 7.4: T + Λ a tiling, 6 neighbours, touching = simple path | 9.6 completeness at F/D tiles; L23 10.13/10.14 (LATTICE) | **No.** Sec. 4 has the lattice (Lemmas 4.1/4.5 translation rules; Props. 5.4/5.5), but not the tiling. |
| T6 at Ford circles with q2 >= 2 (T6's hypothesis c1 >= c2 > 1 holds there) | 9.6 pair-list completeness at Ford (L23 10.13) | **No.** Lemma 7.3's own proof also sets Ford aside (l.1520). L23 proves the 9.6 consequence directly from LAYOUT + LATTICE (10.13, 10.14). |

### 9.4 Verdict

- **"Modulo the Ford/Diamond base" is not a citation of a published proof.** The paper defers Lemma 7.3 at Ford and
  Diamond quadruples to sec. 4, and sec. 4 proves only the odometer statements. The tile statements T1-T6 (and the
  Λ-tiling) at Ford/Diamond circles are never stated or proved in Annals. Nor is the identification of sec. 4's
  tiles with Def. 7.1 prototiles: one sentence for Ford, nothing for Diamond. In the agreed register: **a step we
  could not follow as written**. The paper treats these cases as done, but the text it points to does not contain
  them.
- **Mathematically it is elementary, not doubtful.** Given LAYOUT and LATTICE, every statement is about finitely many
  translated axis-parallel squares and rectangles (Ford) or L1-balls (Diamond), with corners affine in (q1, q2) or
  in k. All are [cert] to 1500 (`annals_tiles73.py`).
- **So L23's base tables (11.13) are a necessity for a complete proof, not a hardening.** Until they exist, T1-T6
  (and with them Claim 7.9 and (R)) are [proved] modulo a base that is [cert to 1500] plus an elementary-but-unwritten
  argument, not modulo a published lemma. USES row 15 and the README should say "Ford/Diamond base: not in Annals;
  [cert to 1500]; symbolic tables planned (L23 11.13)", not "[cited]".
- **On 11.13's "residual cited input LAYOUT".** For Ford this looks already discharged by REPORT 9.6. That section
  proves E_1 = T_1^+, E_2 = T_1^-, E_3 = T_2^+, E_4 = T_2^- (positions and slopes) symbolically, and the E_i's squares
  cover [0,q)² (a one-line check). By induction on q this gives Def. 7.1's prototile = [0,q)² with the LAYOUT blocks.
  The Diamond piece structure is proved in 9.7. L23 should either cite 9.6/9.7 there or say what LAYOUT needs beyond
  them, e.g. the sec. 9 frame or symmetry classes (10.14's four classes).
- **Recommended order** (agreeing with 11.13):
  1. Ford T1-T5 + T3/Thm 7.4 + T6 as a cell table in (q1, q2). This also covers the 196 F/D (R)-centres and the F/D
     IH quadruples.
  2. Diamond by the 10.12 AFF harness in k.
  3. The c0 = 4 roots by enumeration.
- **Not re-refereed here:** REPORT 9.6/9.7 themselves (Ford/Diamond identification). They should get a referee pass
  if the base tables lean on them.

## 10. L23 M39 (de32297) and M40 (01dc02d, the Ford base table, REPORT 11.14)

### 10.1 M39: **PASS** (three items)

- Q4^- = S4^+ is now a listed step-1 input of 11.12, with the midpoint argument.
- The 6.1-EDGE (2) single-vertex 2-cut patch is in, verbatim in substance.
- The status wording is interim ("modulo (R) at every level"). It is to be replaced by the sec. 8.3 induction
  statement now that (R) is accepted (sec. 8); the orchestrator has forwarded this.

### 10.2 M40: the Ford base, T1-T5 and Thm 7.4, over ratio cells: **PASS WITH FIX**

Reruns (clean archive of 01dc02d): `annals_fordbase.py 1500` IDENTICAL (5 min).

Scripts:
- `r17_fordbase_checks.py 40` (log `r17_fordbase_checks_40.log`): empirical INV sweep, breakpoint provenance,
  mutants;
- `r17_fordbase_mirror.py 1500` (log `r17_fordbase_mirror_1500.log`): reflection-frame coverage.

| Item | Verdict | Notes |
|---|---|---|
| (a) INV: the predicates depend only on r = q1/q2 | **PASS** | Disc, EDGE-touching, a unique triple point, vertex-disjointness, and "a point touches iff it is a boundary vertex" are all functions of the *real* arrangement of closed rectangles with integer corners. Distinct integer coordinates differ by >= 1, so the lattice data (common vertices and unit edges, path with >= 2 vertices, exactly one common vertex) are read off the real intersection sets (a positive-length arc, a single point, empty). Those are invariant under strictly increasing PL maps of each axis. **Empirical:** every check at all 380 points (q1 > q2, q <= 40, coprime or not) is True, and constant on every cell. **Not cell statements:** \|F\| = q² is quadratic, and T2 is a rotation. Both are by hand: F = [0,q)², so \|F\| = q² = det Λ and F is 90° symmetric. The script's combined check "F disc, \|F\| = q²" is then fine, but 11.14 should say that the area half is by hand. |
| (b) the breakpoints {3/2, 2, 3, 4, 5} are complete | **PASS** | Exact rational enumeration of all pairs within each axis. All five come from the x-forms; the 12 y-forms give none (`r17_fordbase_checks` BP). Every predicate uses only objects in `objects()`; F \ T_i^± has corners among those of F and T. Adding my reflection-frame objects (below) adds no new forms and no new breakpoints. Dropping a form is not a meaningful mutant here: all checks are true at every sampled point, so a coarser cell set would still "pass". Completeness is a proof obligation, met by the exact enumeration and corroborated by the constancy sweep. |
| (c) q2 = 1, and r near 1 | **PASS** | q2 = 1 gives r = q1 in {2, 3, 4, 5} or r > 5: cells with representatives. r close to 1: the cell 1 < r < 3/2 (rep (5,4)). r = 1 (q1 = q2 = 1, c = 4) is outside, with the roots. |
| (d) hand steps | **PASS** | T2: F is a square. T74: F ∩ (F + a(q,0) + b(q2,q)) ≠ ∅ forces \|b\|q < q, so b = 0, then a = 0; and \|F\| = q² = det Λ, so this is a tiling. Vertex-meeting translates have \|a\|, \|b\| <= 1, so the [-3,3]² window suffices. The six neighbours in that basis are ±v30 = ±(1,0), ±v20 = ∓(0,1), ±v10 = ±(-1,1), matching `nbr`. T1 for the line slot (T3^± points on ∂F) is trivial; 11.14 should say so. |
| (e) VAL and the D4 map | **PASS WITH FIX (coverage)** | Lattice-compatibility is right, and in fact implied: matching all three v_i0 under lin already maps Λ onto Λ. **But VAL matches half the Ford circles through an orientation-REVERSING square symmetry**: g1 (q-1-a, b) and g4 (b, a); 178 + 178 of 356 at c <= 600 (instrumented). For a reflection, lin(i v) = -i lin(v). So a real T4/T5 statement (tiles at (v ± i v)/2) becomes a canonical statement at the **conjugate** positions, which the table never checks. T1, T3, T74 and T2 involve no i and are covered. **The missing statements are true:** in all 11 cells, the conjugated T4 holds for i = 1, 2, 3, and the conjugated T5 holds exactly at the role pairs (1,3), (2,1), (3,2) and fails at the others. For the 448 orientation-reversing Ford circles (to 1500), the real slot-rotation pairs become exactly the role pairs (1,3), (2,1), (3,2); the 448 orientation-preserving ones give (1,2), (2,3), (3,1). Real-frame T4 1792/1792 and T5 896/896 (all non-line slots and pairs). **FIX:** add the conjugated objects and checks (T4m, T5m at the three reversed pairs) to `annals_fordbase.py`, and state in 11.14 which frame class uses which. This is the same chirality point as sec. 2 (conjugation, (G1)). |
| Mutants | **PASS** | v30 = (q2,0): 43 failing checks; v01 = -i v10 (T4 tile conjugated): 22 failing. Control: T1+ grown by q2 in y is NOT caught, and correctly so. The T1 checks do not, and need not, pin the piece positions: those are LAYOUT, an input. |

**Unstated input:** 11.14 says "the Def. 7.1 offsets put T_i^± exactly on the LAYOUT blocks (sympy, in the
script's derivation)", but `annals_fordbase.py` contains no sympy and no such derivation. The PIECES are hard-coded,
and VAL ties them to real data [cert]. The symbolic link is REPORT 9.6 (`annals_fordid_sym.py`). FIX: cite it there.

### 10.3 LAYOUT: do REPORT 9.6/9.7 already give it? Have they been refereed?

- **9.6 (Ford):** `annals_fordid_sym.py` rerun IDENTICAL. It checks, symbolically in (p1, q1, p2, q2), that
  E_1, ..., E_4 have exactly the Def. 9.3 (hence Def. 7.1) centroids T_1^+, T_1^-, T_2^+, T_2^- relative to
  cent([0,q]²) = (q/2)(1+i). The inputs are Prop. 5.4's v-vectors (a published proof; the slip noted in REPORT 5.5
  does not affect the conclusion) and Lemma 5.1. The degenerate T_3^± need only the footprint condition.
- **Induction on q:** the parents' prototiles are the q_i-squares (base q = 1: a unit square). Def. 7.1 places them
  on the E_i, and the union of the E_i squares is [0,q)²; I checked this case by case. So **Def. 7.1's prototile of
  a Ford circle is [0,q)² with the LAYOUT blocks: [proved] in Annals' frame.**
- **Other frames:**
  - rotations: Def. 7.1 is linear in v and commutes with multiplication by i;
  - lattice shifts: they leave v unchanged;
  - conjugation: sec. 2 (G1, G2), proved.
- So LAYOUT is no longer a cited input for Ford, contrary to 11.13/11.14 ("[cited: sec. 4, L27 Fact 2]"). FIX:
  replace that with "[proved]: REPORT 9.6 + induction on q + frame equivariance (referee_17 sec. 2)".
- **9.7 (Diamond):** `annals_diamondid_sym.py` rerun IDENTICAL. It proves Def. 9.3's centroid and slope conditions
  for the six diamond pieces identically in k. The piece structure is [proved]; slope offsets are symbolic here, and
  the earlier "[cert] k <= 26" note is superseded.
- **Referee status:** I find no referee pass on 9.6 or 9.7. referee_13 uses them as inputs ("Ford identification
  [proved], L23 9.6") without refereeing them. My reruns are IDENTICAL, and the logic above is a partial read, not
  a full referee. If the Diamond base table leans on 9.7, it should get a pass first.

### 10.4 Status of the Ford/Diamond base after M40

- **Ford:** T1-T5 and Thm 7.4 are [proved] once the conjugated-frame checks (10.2 (e)) are added, with LAYOUT
  [proved] via 9.6.
  - Still to do: T6 at Ford (the double decomposition, same method).
- **Diamond:** still to do (AFF in k).
- **c0 = 4 roots:** enumeration.

## 11. FIX set 91046ce; Diamond table (M43, 841b470/cb08eb2, REPORT 11.15); Ford T6 (M41, 7e1faab)

### 11.1 FIX set 91046ce (with de32297): **PASS**

- The rotation-pair constraint in `annals_79.sym` (`ROTPAIR`, only the ordered pair is accepted). Rerun from a clean
  archive: IDENTICAL to `annals_79_rot_600.log`, 12 hits unchanged.
- The sec. 8.3 induction statement is written. "Modulo (R)" is gone; the status is "modulo the Ford/Diamond base".
- The 196/732 base dependency is counted by script (98 circles per orientation at c <= 600).
- l.840 and l.847 are cited.
- USES row 15: "Ford/Diamond base: NOT in Annals; [cert]; tables in progress". Right.
- 11.13 reduces LAYOUT to 9.6/9.7 plus frame equivariance, as recommended in sec. 10.3.

### 11.2 Diamond table (REPORT 11.15): **PASS WITH FIX (Lemma S's write-up)**

Rerun: `annals_diamondbase.py 1500` IDENTICAL (18 s). Mutants: `r17_diamond_stretch_mut.py`.

**Lemma S: the statement is true; the written proof of (c)/(d) has a wrong step.**
- *Squares are fine.* In the slab Σ = {c+1, ..., c'-1}, every object's squares form a product: the U-interval times a
  fixed W-set, with parity. Moreover, column c's squares belong exactly to the objects spanning Σ. (An object with
  U1 = c would have U1 + 1 = c+1 ∈ Σ, which is excluded.)
- *Footprints are not a product on all of Σ.* An object B with U0 = c' contributes footprint vertices in column c'-1
  (from its squares in column c'). So the written claim "a common vertex inside Σ belongs to a U-invariant common
  set" is false at column c'-1.
- *A correct argument* (it needs exactly gap >= 4):
  - The stretch keeps columns <= a = c+2, shifts columns > a by +2, and inserts two columns that copy the
    square-pattern of columns a-1 and a.
  - Old columns a-1, a, a+1 (= c+1 .. c+3 <= c'-1) all have product square patterns. So every vertex, edge and square
    of the new configuration has a 3x3 neighbourhood with the same object memberships as some old one: the map is a
    local isomorphism.
  - The inserted vertex columns copy columns c+1 and c+2. An isolated common vertex cannot lie there:
    - membership at column c+1 implies membership at column c+3;
    - membership at column c+2 implies membership at column c (both translates' squares lie in the product region).
  - So "exactly one common vertex" and "vertex-disjoint" are preserved. The pinned vertices at column c'-1 move by
    translation with their neighbourhoods. Disc and touching-path are preserved by the PL homeomorphism, as written.
- FIX: replace the "U-invariant common set" sentence by this local-isomorphism argument. Note that columns c'-1
  (objects starting at c') and c (objects ending at c-1, whose vertices sit at c) are the non-product ones.
- *The mechanical check has little power to confirm the threshold* (`r17_diamond_stretch_mut.py`):
  - inserting ONE column (parity-breaking) gives 28 differences: caught;
  - stretching at gaps >= 3, or >= 2 at the boundary, gives 0 differences on this data.

  So the 53 configurations corroborate the lemma but cannot distinguish a valid threshold from an invalid one. The
  proof has to carry it, and with the fix above it does.

**Gap >= 4 vs. |ak + b| >= 6: consistent.**
- For k >= K0, every same-axis difference has fixed sign and |·| >= 6. So every consecutive gap is either constant
  (a = 0) or growing (a > 0) and >= 6 >= 4.
- Going from k' to k = k' + 2 inserts 2a columns per growing gap, i.e. a stretches of 2, each at a gap >= 4.
- The leftmost form shifts by a0 (k - k'), which is even, so the translation preserves parity. 6 is more than needed;
  4 would do.

**K0 = 7 is derived from ALL same-axis pairs.** `itertools.combinations(sorted(crit[ax]), 2)` over the 62 + 56 (chain
x) and 56 + 62 (chain y) critical forms, U0 and U1+1 (W likewise). Pairs with a = 0 are constant gaps. The table runs
k = 2..K0+1 = 8, covering both parities. Verified in the code.

**Parity sublattice:**
- (U, W) = (x+y+1, x-y) for square centres and (x+y, x-y) for vertices. Squares have U - W odd. Edge-neighbours
  differ by (±1, ±1), and square vertices are the centre ± (1,0), ± (0,1). Checked.
- Stretches by 2 and translations by (2,0) or (1,1) preserve U - W parity. An L1-ball of squares about a vertex is a
  discrete rectangle. Checked.

**Inputs and their referee status:**
- 10.12 AFF/SHAPE: PASSed by R14 (referee_14 sec. 10; restated in referee_15 sec. 5.2).
- 9.7 (diamond identification): **never refereed**. R14 cited it as the SHAPE input, and referee_15 and referee_13
  use it as an input. My sec. 10.3 is a rerun plus a partial read, not a referee pass. The Diamond table is "[proved]
  given 9.7", and 9.7 needs a pass.

**By hand:**
- \|T0\| = 2k(k+1);
- T2 (the L1-ball about a vertex is 90° symmetric);
- T74: \|T0\| = det Λ = 2k(k+1). Translates by a(0,2k) + b(k+1,k): \|b\| >= 2 gives an x-shift >= 2k+2 > 2k; \|b\| <= 1
  and \|a\| >= 2 give a y-shift >= 3k > 2k. So only \|a\|, \|b\| <= 1 can meet T0, inside the [-3,3]² window.

### 11.3 Ford T6 (M41) and the vertex-sense negative: **PASS WITH FIX (frame coverage)**

`r17_ford_t6_real.py 1500`, log `r17_ford_t6_real_1500.log`. The real tiles, in the real frame, with R tiles built
from the real v_0i = i v_i0 in slot labels, on every Ford circle with q2 >= 2 to 1500.

- **The two frame classes are the two orientations.** The 376 orientation-preserving circles have the line in slot 3.
  The 376 reversing circles have the line in slot 2 (the Ford analogue of the mirror class).
  - T6's first clause (EDGE/square sense) holds literally in the preserving class, and only **φ-transported** in the
    reversing class: 376/376 each.
  - Each reading fails in the other class, as at generic mirror circles (G3).
  - In the reversing class the literal T6 hypothesis does not even apply: slot 2 is the line, c2 = 0.
- **Coverage gap in M41 (the same as sec. 10.2 (e)).** The cell check runs in canonical and σ labels. σ is
  orientation-preserving, so both checked readings are preserving frames. The reversing half needs the φ-transported
  check, with conjugated R positions (lin(i v) = -i lin(v)).
  - It holds on all real data (above).
  - FIX: add it to `annals_fordbase.py`, together with the T4/T5 conjugated checks of sec. 10.2 (e).
- **The vertex-sense negative: CONFIRMED on real data.** In the correct labels, the non-adjacent vertex contacts are
  exactly T1+/R22, T1-/R20, T2+/R13 and T2-/R11, each a single common vertex, 376/376 in each class.
  - Annals' T6 (l.1478) uses "intersects" in the footprint sense (l.1083). Its hypothesis c1 >= c2 > 1 holds at Ford
    circles with q2 >= 2 in the normalised labels. So **T6 as printed is false at every such Ford circle**. Annals'
    proof avoids this only because it sets Ford aside (l.1520), and sec. 4 does not prove it.
  - Record as an erratum to Lemma 7.3's statement: "T6, first clause, holds at Ford circles only in the EDGE sense".
- **(a) Consumers of T6 at Ford tiles.** A grep of USES.md, L23 REPORT, L21 JC.md and L24 *.md for T6/e.tgooddecomp:
  - USES row 8 and L24 LAP l.211 ("only overlap is T1+ ∩ T1-"): square sense.
  - REPORT 10.13, 9.6 completeness at Ford: the *edge-contact* pair list equals the figure list minus line pairs.
    Corner contacts are handled separately and are irrelevant for otileR [proved, 10.10]. So EDGE sense.
  - REPORT 11.12 / P1 / P2 / (R): at Ford Q1/Q2 they use T1-T5, not T6.
  - L21 JC.md (l.960, l.1214, l.1302): the generic triangulation/induction, where 6.1 is applied at generic C0 only.
    The (R2) matcher marks Ford/Diamond successors as terminal and records R-partners, with no T6.

  No use of the vertex sense at Ford found. L23's claim holds within this audit. Not audited line by line: L25's
  CHAINS/(DF) documents and the 9.10/10.3 texts outside these files.
- **(b) Double decomposition:**
  - One formula for both cases. At r = 2, Q4+ = [2q2, q) x ... and Q4- = [q2, 2q2)² are adjacent and do not overlap.
    For q1 > 2q2 they overlap in [2q2, q1) x [q2, q1-q2), which is nonempty, matching 5.2.
  - The breakpoint 2 is *derived*: the x-forms 2q2 and q1 coincide at r = 2. The breakpoint set is unchanged at
    {3/2, 2, 3, 4, 5} with the 16 y-forms.
  - VAL 9,024/9,024. The pieces involve no i, so the reflection frames are covered by VAL's role-labelled matching.
- **(c) |F| = q²:** by hand (F = [0,q)²), as in sec. 10.2. 11.14 still lists it inside a cell check. FIX the wording.

### 11.4 Status

- The Ford/Diamond base is **[proved]**, given LAYOUT (i), 9.7, and these FIXes:
  - Ford: add the reflection-frame checks (T4m, T5m, T6 φ-transported). They hold on all 11 cells or on all real
    data, so this is coverage, not truth.
  - Diamond: rewrite Lemma S's (c)/(d) step as in 11.2.
- **Open:** LAYOUT (i) (rotation/shift equivariance written out; conjugation is sec. 2), and a referee pass on 9.7.
- Erratum to record: T6 (vertex sense) is false at Ford circles with q2 >= 2.

## 12. L23 M45 (6b79ac7, 812a91c): Ford frame types; log provenance; T6 vertex-sense audit

### 12.1 M45 meets the sec. 10.2 (e) / sec. 11.3 FIX: **PASS**

`annals_fordbase.py 1500` rerun at L23 812a91c (clean archive of branch head 47b1882): IDENTICAL (5 min).
- `objects(vsign, rots)` builds the reversed frame type with v_0i = -i v_i0 (all v_0i-derived objects: R tiles,
  T4/T5 placements) and the stored rotations read in mirror roles.
- Both realised types (det +1 cw, det -1 mirror; 448 circles each) run the full table in all 11 cells. All pass:
  - T1, T3 (frame-type rotations), T4, T5;
  - reversed-type T5 pairs (1,3), (2,1), (3,2), with the non-rotation controls failing;
  - T6 (b), (c) and the EDGE first clause;
  - T74.
- This covers my sec. 10.2 (e) T4/T5 conjugated checks, which they match exactly (`r17_fordbase_mirror`: T4m all i;
  T5m at (1,3), (2,1), (3,2)). It also covers sec. 11.3's φ-transported T6 in the reversed type, which matches
  `r17_ford_t6_real`: PASS in the reversing class, 376/376.
- The literal mirror-label failure is recorded as (G3). The vertex-sense negative is recorded in both types.
- VAL now checks the real R tiles and T4/T5 placements against the symbolic objects of their frame type, 448 + 448,
  0 failures.
- By hand or trivial, and stated so: |F| = q², T2, the line-slot T1. The non-existent sympy claim is removed, and
  PIECES cites 9.6 + 11.16.
- Not refereed here: 11.16 (FE, LAYOUT (i)) and 11.17. Per the orchestrator, R18 has them.

### 12.2 Log provenance (each log's first line now names the L23 commit)

| log | made against | change from the earlier version |
|---|---|---|
| `r17_fordbase_checks_40.log` | L23 812a91c (earlier: 01dc02d) | (1) y-forms now give breakpoints 2 and 3: M41 added the double-decomposition y-forms (12 → 16), e.g. q1-q2 vs q2 at r = 2. The global set is unchanged. (2) "T1+ grown" is now caught (77): M41's T6 EDGE/square checks see the grown T1+ overlap T2+, while 01dc02d had only T1, whose statement is insensitive to it. (3) v30 mutant 43 → 71: more checks per cell (T6, double decomposition). (4) My third mutant (patch the global FB.V0i) is a no-op from M45 on, because `objects()` builds V0i locally. It is replaced by "frame mismatch: vsign = -1 with canonical rotations", caught 55. The orchestrator's 44 was presumably the old mutant at the M41 state 7e1faab; I did not run that state. SWEEP: all 380 points True and constant per cell, unchanged. |
| `r17_fordbase_mirror_1500.log` | L23 812a91c (earlier: 01dc02d) | Only the y-form count 12 → 16 (M41 objects). Every result is identical: T4m, T5m, REAL 1792/896, PAIRS 448/448. |
| `r17_ford_t6_real_1500.log` | L23 812a91c (earlier: the archive of branch head at L23 cb08eb2) | The header only; results identical. It uses `annals_odo`, `annals_succ` and `annals_tiles73` only, not `annals_fordbase`. |

Earlier logs (`r17_conj`, `r17_t6lit`, `r17_sigma_phi`, `r17_R_t5`, `r17_R_sym`, `r17_t12`, `r17_m35_mutants`,
`r17_diamond_stretch_mut`) were made against the L23 commits named in the section that introduces them: HEAD 792594e
(L23 3f45146) for secs. 1-2; 553cedb, fdcc6f4 and the M37 head for secs. 3-8; cb08eb2 for sec. 11.

### 12.3 Audit: T6 first clause in the VERTEX sense at Ford circles with q2 >= 2: **none found**

Read line by line where T6 / "intersect" / corner contacts occur:
- **L25 CHAINS.md:**
  - Step lemma SPLIT (l.238-245): T6 is used only for D generic ("k meets P (at x), so by T6 + Claim 7.5"). D Ford is
    explicitly the separate item (DF).
  - E1/E2 (l.224-236): edge contacts, where Ford is covered by L23 10.13.
  - K2 (l.285-320): T6 on a 2-2 split at x, where the two subtiles share edges, so EDGE sense. (P) uses clause (b),
    which holds at Ford in the vertex sense (M41). K2 is stated for generic T0 anyway (`k2proof` on the 3076 generic
    circles).
  - Lemma BS (l.441-447): generic T only ("BS fails for Ford and Diamond tiles").
  - Sec. 2.3 / (DF) (l.139-195): Ford corner configurations are treated as their own conjecture (DF), not via T6.
- **L23 REPORT:**
  - 3.4 Gap 2 (l.203-204): T6 clause (c), a vertex-set inclusion, which holds at Ford (M41).
  - 4.2 (l.264): Annals' Lemma 10.3 proof cites "Def. 9.3 and T6" at generic circles; that proof is replaced by L24.
  - 9.3/10.10 (l.564, l.1110-1121, l.1176-1184): generic completeness, with corner-only contacts handled separately
    ("irrelevant for otileR").
  - 10.13 (l.1322): Ford edge-contact pairs only.
  - 11.4: Ford q2 = 1, without T6.
- **L21 JC.md** (l.960, l.1214, l.1302): the generic triangulation/induction only.
- **L24** (LAP.md l.211; REPAIR_SUMMARY l.64): the square-overlap sense ("only overlap is T1+ ∩ T1-"), plus a citation
  list.
- **USES.md** rows 8, 15 and l.183: square sense; 9.6 via edge pairs; Ford q2 = 1 without T6.

So no consumer uses T6's first clause in the footprint sense at a Ford circle with q2 >= 2. L23's claim holds. The
only footprint-sense uses at Ford are clauses (b) and (c), which are true there.

## 13. L21 base cases, item 4 (JC.md sec. 2.41, 9cb3df5)

Reruns (clean archive of `claude/sleepy-newton-ik980m` at 47b1882; no `--log`):
- `c4z3.py`: IDENTICAL to `c4z3.log` (z3 installed in the scratch env; 2.5 s).
- `c4z_layout.py 600`: IDENTICAL.
- `c4p_series.py 300` and `600`: every committed line reproduces. The current script prints **10 more lines**, the
  "other owners at x" rows, which the committed logs lack. Those rows are exactly what JC's "finite owner pattern"
  counts rest on, and they check out at 600: 424 (Y, pred) = 2 x (16+44+80+72), and 384 (pred, pred) = 176+208.
  **FIX (L21):** regenerate both c4p logs.

Independent check: `r17_c4z_real.py 600`, log `r17_c4z_real_600.log`. It uses L23's builder (`annals_odo`), not L21's
L27/L24 builders or the L1-L3 encoding, and tests the theorem's *conclusions* on the real tiles of all 108 c4 = 0
generic X to 600:
- **BF:** at every 3-owner vertex, the two-square block's pair is perpendicular to that block's line axis
  (v(L, C_A)): 432/432.
- **JUN:** T1±: one level-2 owner, 216/216. T2±/T3±: a same-sign pair of two different circles, 216/216.
- **CEN:** a same-sign pair, 216/216.
- **Non-vacuity:** at 2-owner vertices, pairs parallel to the line axis occur (3,152). 0 failures.

### 13.1 c4 = 0: the z3 theorem given L1-L3: **PASS**

- **Encoding.**
  - The six boxes in `c4z3.py` are exactly `c4z_layout.canon`, and L1 is checked there by square-set equality under a
    D4 map g: 108/108.
  - The sub-block test inverts the block map correctly: the transpose for h5; (x,y) -> (y, q-1-x) inverts h1.
  - The same-sign partition {E1,E3}, {E4,E2} matches L23 9.6's E1 = T1^+, E2 = T1^-, E3 = T2^+, E4 = T2^-.
  - BF quantifies over all ordered (B, C) and both horizontal pairs. JUN quantifies A's parents and its line slot
    where they are free (m < o).
- **The six non-vacuity controls** do what they say. (vi) in particular shows that L3 is used: 4 JUN cases fail with
  the rule flipped.
- **L1-L3 are exactly what the z3 proof assumes, with one implicit assumption.** z3 encodes only one map per class (h5,
  or h1). The certificate accepts a block when its layout matches with the sign partition under both maps of a
  σ-related pair ({5,7} or {1,3}), and the claims are σ-invariant:
  - σ about the block centre exchanges E1 ↔ E2 and E3 ↔ E4, so it preserves the partition into {E1,E3}, {E4,E2};
  - a one-owner pair stays one-owner.
  So this is sound. JC should say it in one line.
- **The real-data check above confirms the conclusions independently** (BF, JUN, CEN, 0 failures).

### 13.2 Do L2 and L3 follow from the frame class law, so that c4 = 0 is proved outright? **Partly: L2 and L3 yes, L1 no.**

- **L2 (own-slot orientation) follows** from:
  - (i) the frame class law. A Ford tile with its line in its own slot 2 is orientation-reversing relative to the
    canonical Ford frame; slot 3 is orientation-preserving. This is REPORT 11.16 FE, under R18's referee, and my
    `r17_ford_t6_real`: line slot 2 ⟺ REVERSING, slot 3 ⟺ preserving, 376/376 each. fcz3's frame (sec. 4's,
    E1 = [0,q1)², line axis vertical, v(L,C) = -qi) differs from L23's canonical Ford frame by a rotation, so the det
    classes agree.
  - (ii) X's own frame map g is a rotation. `c4z_layout_600.log`: g ∈ {h0, h3}, 54 + 54. So a block's class in X's
    frame equals its absolute class. This is part of L1 [cert].
  - (iii) The line axis is horizontal in X's frame (the "horizontal [cert]" of the c4z3 header). Within a det class,
    the two maps sending sec. 4's vertical line axis to horizontal are {h5, h7} (det -1) or {h1, h3} (det +1). Each
    pair is σ-related, and the claims are σ-invariant.

  So L2 ⟸ 11.16 + L1 (g a rotation, line axis horizontal) + σ-invariance.
- **L3 (which slot) follows from the successor rule (l.847)** plus the stored convention "slot 1 = the largest
  parent". It is a statement about cyclic order only.
  - **T1** (C1, denominator n = a + b, parents C2, C3, L): X's quadruple is the successor of C1's. So C1's parents
    are in X's cyclic order with L in C1's slot: (L, C2, C3). Starting at the larger of C2, C3:
    - a > b gives (C2, C3, L), the line in slot 3;
    - b > a gives (C3, L, C2), the line in slot 2.

    This is exactly L3 for T1.
  - **T2, m = a > o = b:** C2 is the youngest of (L, C2, C3), so C1's quadruple is C2's successor. C2's parents in
    cyclic order are (L, D, C3), with D of denominator a - b. Starting at the larger:
    - a - b > b gives (D, C3, L), slot 3;
    - b > a - b gives (C3, L, D), slot 2.

    So the line is in slot 3 iff o < m - o. This is L3.
  - **T3, m = b > o = a:** C3's parents are (L, C2, D). Starting at the larger:
    - a > b - a gives (C2, D, L), slot 3;
    - otherwise (D, L, C2), slot 2.

    So the line is in slot 3 iff o > m - o. This is L3.
  - Both T2 and T3 match the cert's 208/208.
- **L1 (the canonical level-1 layout, and that g is a rotation) does not follow.** It needs the Def. 7.1 offsets of
  a c4 = 0 X with three Ford parents of one line, symbolically in (a, b). That is the routine-looking computation JC
  names, not done. It would be the same kind of check as L23 11.14's VAL / 9.6.
- **So c4 = 0 is [proved given L1 (cert to 600) and 11.16]**, not outright.
  - The L3 derivation above should be added to JC 2.41, replacing "[cert]".
  - L2 should be cited as 11.16 + L1 (ii)/(iii) + σ-invariance.
  - Proving L1 symbolically would close c4 = 0.

### 13.3 c4 > 0: **PASS (the status [cert only] is correct)**, with two wording FIXes

- **"Positions constant per series": true but mostly vacuous.** At 600, 100 of the 188 series are singletons
  (`series by number of X circles`). So the 376/376 is non-trivial only on the 88 multi-circle series (176 (series,
  label) pairs). FIX: report that.
- **"Series unbounded":** the data show growth (84 → 188 series; distinct A 22 → 42; max k grows with K). That is
  evidence, not proof.
  - A proof sketch: every Ford circle A (q >= 2) is the slot-2/3 parent of some generic c4 > 0 X. One example is a
    child of (A, Y, pred) with a non-line Y, which exists for every A. Each such A gives its own series.
  - So no finite family of per-series AFF statements covers all A. The conclusion stands. FIX: replace "Not finitely
    many series" with that one-line argument, or label it [cert: growth].
- **The reduction to "a compatibility lemma for Def. 7.1 offsets"** is stated as an open lemma, correctly. The owner
  data (now reproduced: 424 + 384 at 600) support the dichotomy (Y-block with pred's T1) / (pred T1+ with pred T1-). It
  is not refereeable as a proof yet.

### 13.4 Item 2 (L24 (R1-base) step 2): not started

## 14. L21 JC.md 2.42 (f5d2954): L1-L3 derived from FE (`c4z_derive.py`): **PASS WITH FIX**

Rerun (clean archive of the branch at 8007422+): `c4z_derive.py` IDENTICAL to `c4z_derive.log` (4 + 12 + 8 cases,
PASS).

- **Copied helpers faithful to 93a6d88: yes.** `p54`, `CLASSES`, `ROTS`, `eq`, `stored_from_vi0` and `class_of`
  are textually identical to `lines/L23/annals_fordframe.py` at 93a6d88 (diffed by eye, line for line).
- **Slots.** L24's `build_all` (`l24common.py:77`) calls `annals_odo.enumerate_quads`, so L21's "stored slots" are
  those slots, as claimed. c4z_derive's `child()` is that code's successor rule, verbatim.
- **STORED vs. FE's CL premise: consistent, and in fact [proved] by construction for every q >= 3, with no base
  needed.**
  - CL derives each Ford child's roles as `croles = {0: 1, kept: 2, other: 3}`: stored slot 1 = Annals label 1 = the
    old child = the larger Ford parent. That is STORED.
  - More simply, `enumerate_quads` gives every child stored parents (C0, A[1], A[2]), where C0 is the parent node's
    child. A proper quadruple has c0 > the other parents (l.840), so C0 is the child's largest parent. So stored
    slot 1 is always the largest parent, for every node below the base.
  - For a Ford circle with q = 3 that is the c = 4 circle (q = 2), its larger Ford parent. So the "q = 3 base
    [cert]" of STORED can be replaced by this one-line argument.
  - The 568/568 data are corroboration.
- **Mutants** (on a copy; all caught by FAIL lines):
  - H swapped (transpose <-> quarter turn): 13 FAILs;
  - the L3 T1 condition flipped: 5;
  - the class law without the conjugation for the mirror class: 3;
  - STORED dropped (all 6 placements of C): the script crashes (KeyError).

  **FIX:** `c4z_derive.py` and `c4z3.py` print "RESULT FAIL" but always exit 0. Add `sys.exit(0 if ok else 1)`, so
  that a failing run is visible to harnesses.
- **The derivation matches my sec. 13.2.** L1's g_X ∈ {z, -iz} are exactly the data's D4 classes 0 and 3, both
  rotations. L2 is the class law composed with g_X. L3 reproduces the successor-rule argument I gave (T1, and T2/T3
  with m > o).
  - Coverage is complete: L1 for both lines and both C placements; L2 for C and for any Ford block B with the same
    line and either placement, own sizes r1 > r2 symbolic; L3 for both placements of B and both orders of o, m - o.
- **Remaining finite bases:**
  - size-2 Ford blocks (c = 4: four unit squares, D4-symmetric, so z3 leaves the orientation free there and
    quantifies it);
  - STORED at q = 3, which is now [proved] as above.
- **Status: c4 = 0 (item 4) is [proved] given L23 11.16 FE** (under R18's referee) and the trivial size-2 base. This
  supersedes sec. 13.2's "L1 not derived". Once 11.16 passes, c4 = 0 is proved outright.

## 15. L24 (R1-base) steps 2-3 (LAP 14.1-14.2, corrected commit 5283a39)

Reruns: `r1probe.py` and `jcorner.py` at 300 and 600, with `L21_DIR` set to a read-only `git archive` of `lines/`
at ae0587d. (It must be the whole `lines/` tree: r1probe loads `../L27` relative to `L21_DIR`, so an L21-only copy
fails to import.) All four logs are IDENTICAL: `r1step2_300/600.log`, `jcorner_300/600.log` (3 min and 2 min at 600).

Own scripts:
- `r17_r1step2.py`, logs `r17_r1step2_300.log` and `r17_r1step2_600.log`;
- `r17_germ.py`, log `r17_germ_300.log`.

The joint sets J_k(C) come from L21's construction (L27 builders; the loop is copied verbatim from jcorner). Everything
else is mine:
- the base-state enumeration (k = 3 junctions of X's level-1 tiling, and the c4 = 0 centre);
- the own direction k (the unique world neighbour T_A + v_k holding both other squares at x);
- the two ∂T_A-neighbours of x;
- the X-level owner pattern at j with overlaps kept (a square may lie in both T1+ and T1-);
- the T_C membership, seam ends, and level-1/level-2 subtile ownership in the germ recount.

### 15.1 Step 2, three X-level types: **PASS on base states** (independent), [cert, cited] on string-step states

- My classifier at 600 finds 1,832 generic base states, equal to L24's base ENTRY count. Their distance-1
  own-direction joints are:
  - **(E) 736, (K) 1,168, (O) 336**, with **0 of any other type**;
  - at 300: 296 / 280 / 128.
- L24's base TRIPLE counts at 600 sum to exactly the same: E 736, K 1,168, O 336. L24's stated totals (E 1,168,
  K 1,288) include the 456 generic-step (C_i string tiling) states, which add E 432 and K 120 and no (O).
- So the corrected classifier is right, as far as an independent footprint-with-overlaps classification of the base
  states can tell.
  - (O) is exactly: only A and N = 1±, 1∓ at j, 2 of the 4 squares in both, A owning 3 (reflex).
  - (E) and (K) are convex corners of T_A.
- Context, not a claim: the non-joint ∂T_A-neighbours of x are straight points of T_A (1,304), or (K)-shaped (120).
- **Not independently checked:** the 456 string-step states (lvl 1-3). Their tiles are L27's `ct_tile_at` footprints;
  I only reran L24's numbers for them. FIX (wording): LAP 14.1 could say that the type list for string-step states
  is [cert] on 456 states with no (O).

### 15.2 Step 3: **PASS WITH FIX**

- **(D1) [proved]: correct.** T_S ⊂ T, so S owns at most T's single square at j. S owns both of x's T-squares. The
  edge x-j keeps a T_S square on one side and a non-T square on the other.
- **(D2): correct given its certificate** ("S owns exactly one of A's squares at j", 336/336; rerun IDENTICAL).
- **"Germ list finite: G plus (O) → G": PASS as a type statement.**
- **FIX: "along the (P) descent of x, G persists until x's squares split" is not yet justified beyond the base
  level.** D1 needs the descent tile to be a level-1 subtile of T_C that owns j's square as well as x's two squares.
  The step-3 certificate shows this at base level only. The (P) generic step goes to the C_i string tile
  `ct_predict` returns, and no argument identifies it as a level-1 subtile containing j's square. Either add that
  argument (e.g. via 9.7's "interior string tiles lie in T_0" plus the step-3 ownership at every level), or downgrade
  the sentence to [cert] at the levels checked.

### 15.3 (R1-G)(c) does not follow from the germ: **PASS (the counterexamples are real)**; the diagnosis is plausible but unproved

- **Counterexamples recomputed with my own code** at 300: germ instances 4,152, of which w ∈ J_{k(w)} in **1,056**,
  exactly L24's numbers. That is my own k(w), seam-end test, same-subtile test and convex/straight tests, with J
  cited. At 600, `jcorner.py`'s rerun is IDENTICAL (3,920 of 15,216); I did not recount 600 with my code.
- **So (c) is not a consequence of T_C plus its level-1 tiling plus the germ.** That claim is right.
- **"The missing input is X-level": plausible, not established.** The data refute an intrinsic *level-1* germ, but a
  finer intrinsic invariant (deeper levels of T_C's own tiling) is not excluded by them.
  - My test (`r17_germ.py`) refines the germ with level-2 ownership: w and c seam ends at level 2, and "one level-2
    subtile". **It does not separate either:** in each level-2 signature both outcomes occur (signature (no, no, yes):
    560 with w ∈ J vs 2,448 not; signature (yes, no, no): 496 vs 648).
  - So level 1 and level 2 are both insufficient. That is consistent with L24's diagnosis, but it is still not a
    proof that no intrinsic statement can work.
  - FIX (wording): LAP 14.2 should say "the extra input is not available at germ level 1 (cert), nor with level-2
    ownership (R16 cert); X-level information is the natural candidate". It should not say "has to be X-level".
- **The ratio-cell assessment** (L23 11.14's method needs J_u(C) at vertex level for generic C, a recursive object):
  agreed. This is the same obstruction as the germ data.

### 15.4 Verdicts

| Claim | Verdict |
|---|---|
| Step 2: exactly three X-level types (E), (K), (O), with corrected counts | **PASS** (base: independent and exact; string-step: [cert], rerun only) |
| Step 3: D1 [proved], D2 [proved from cert], finite germ list | **PASS WITH FIX** (persistence along the descent beyond base level is not justified) |
| (R1-G)(a), (b) [cert] | **PASS** (reruns IDENTICAL) |
| (R1-G)(c) not implied by the germ; 3,920/15,216 | **PASS** (counterexamples real; recount at 300 exact) |
| "The missing input is X-level" | **PASS WITH FIX (wording)**: level 1 and 2 are refuted as sufficient; X-level is not proven necessary |

## 16. L24 LAP 14.3 (3630ece): (B-F, c4 > 0), side table and c4line

Reruns (`L21_DIR` = `lines/` at ae0587d): `c4sides.py` and `c4line.py` at 300 and 600, all four IDENTICAL.

Own script: `r17_c4sides.py 600`, log `r17_c4sides_600.log`. It is built on L23's builder (`annals_odo` at 812a91c),
with no L21, L24 or L27 code. Everything is my own:
- the selection (Ford slot-2/3 pieces of generic c4 > 0 X);
- the side geometry (the line vector from A's own quadruple);
- owner sequences with overlaps kept;
- the junction set (by definition: all four squares single-owned by level-1 pieces, 3 distinct owners, A owning 2);
- the Y/pred roles (Y = the parent of smaller curvature).

### 16.1 (1) The reduction: **PASS WITH FIX**

- **"A is a q-block" is established for every A in scope.** A is a level-1 piece in slot 2/3 whose circle is Ford
  (its quadruple has a line parent). Its tile is the q x q square by Ford LAYOUT ([proved]: REPORT 9.6 + induction
  on q + 11.16 FE; my sec. 10.3, sec. 12). My script also checks squareness on the data: 1,200/1,200.
  - On a square block, a vertex where A owns exactly 2 squares is an interior vertex of exactly one side. Corners
    have 1 square, interior points 4.
- **⟸ is exact.** If no non-line side meets two pieces, there is no junction with A as owner on a non-line side.
- **⟹ is exact only for a weaker (S').** A k = 3 junction needs all four squares *single-owned*. The contrapositive
  of (B-F) therefore gives only (S'): no interior vertex of a non-line side where two consecutive outside squares are
  owned by two different single pieces. (S) as written ("meets two different pieces") also fails for:
  - a side reading P, out, Q (two pieces separated by out squares);
  - a change through a T1± overlap square.

  Neither of these is a junction.
- **The data satisfy even (S)** (0/2,400 non-line sides meet >= 2 pieces; 0 overlap-involving changes), so nothing
  breaks.
- FIX: state the equivalence as (B-F) ⟺ (S'), with (S) ⟹ (S') and (S) [cert]. Or add the two lines that exclude
  out-gaps and overlap squares on non-line sides.

### 16.2 (2) The side table: **PASS** (independent and identical)

My classifier at 600:
- 1,200 Ford slot-2/3 pieces A;
- every A has exactly one line-facing side entirely outside T_X: 1,200/1,200;
- non-line sides: 2,400, with 0 single-piece changes, 0 meeting >= 2 pieces, and no overlap changes;
- the other line-facing side: 808 changes, at 808 of the 2,400 line-facing sides (0 or 1 each).
- **The 808 change vertices are identical, point for point and piece by piece, to the junction set computed by
  definition: 1,200/1,200 pieces equal, 808 junctions.**
  - Caveat: I compared against my own implementation of L21's junction definition, because L21's c4p_series prints
    counts, not points. The count matches L21's 808.
- **Patterns:** exactly five, with L24's counts. Line-facing {Y,pred}/out with non-line {Y,out},{pred,out}: 176.
  {Y,pred}/out with out/pred: 248. {Y}/out with out/pred: 144. out/{pred} with {Y,out},{pred,out}: 384. out/{pred}
  with {Y}/out: 248.

### 16.3 (3) c4line: **PASS** (rerun IDENTICAL, spot-checked)

In `c4line_600.log`:
- the 808 outside-square rows sum to 808;
- the rows with a shifted A-copy (not a world translate, offset |e| along the side) sum to **632**;
- **0** rows have the line translate of A, and 0 have another world translate;
- the generic depth-2 tile across x occurs only with Y generic (144), never with Y of type U, F or D
  (368 + 264 + 32 = 664).

The examples printed (e.g. c = 33, an A-copy at |e| = 1 = q/2 next to a Y = U unit) are consistent with the table.

### 16.4 Assessment notes (no verdict requested)

Route (a), for Y ∈ {U, F, D} via z3 over (q1, q2, Y data, k), needs "placements affine in k along the chain" first,
as L24 says. That is the right first check. The Y-generic 144 are correctly left open.

## 17. L21 JC.md 2.46 (fa02e2c): Lemma C, the Y-centred successor, H_Z

Reruns (clean archive; no `--log`): `r2_bridge.py 300` and `600` IDENTICAL.

Own check: `r17_lemmaC.py`, logs `r17_lemmaC_300.log` and `r17_lemmaC_600.log`.
- Rows: every even-s T4 source triple of `annals_succ.faces`, using L23's enumeration (cited) as r2_bridge does.
- Own code:
  - identification of X, Y = X + i^s v_i0, and Z = X + i^s (v_i0 + v_0i)/2 from Q's own v_i0;
  - the two-square member;
  - W's frame;
  - W's L-complex (Q's six cells with T1+ minus Q4^-, translated by t_W + L, L = span(v01, v02), with an exact
    lattice-membership test);
  - the cell owning each square at x;
  - the face match against `rho_table`.

  For mirror Q the face template is φ-transported: names with slots 2 <-> 3, and offsets (a, b) -> (b - a, b),
  because Annals v_0k = -(stored v_0φ(k)), which is what φ's R-index map (1,0,3,2) encodes.
- At 600: **3,400 rows (X 1,164, Y 1,164, Z 1,072; 1,640 more rows have a Ford/Diamond Q, outside scope), and all
  five checks hold in every row.** At 300: 960 rows (332/332/296), 0 failures. These are L21's counts.
  - C1: exactly 3 cells at x.
  - C2: the cell partition equals the member partition.
  - C3: W's cell is one of W's own six (λ = 0), so U = W's Def. 9.3 piece.
  - C4: H_Z.
  - C5: x - t_W = ρ_Q(f) + λ for a unique face f, whose three members (+ one common lattice vector) are exactly the
    three cells.

### 17.1 (1) Lemma C as a proof: **PASS WITH FIX**

- **Step 2 (Z is a full piece + L).** `annals_r2_sym.py` gives, for every i, both signs and every s = 0..3, an exact
  identity offset = ±w_i + A v01 + B v02 with A, B integers (log printed: 24/24). Two cases are needed:
  - from X: i^s (v_i0 + v_0i)/2;
  - from Y: Z - Y = i^s (v_0i - v_i0)/2 = i^{s+2} (v_i0 - v_0i)/2. I checked the algebra.

  Both are rows of the table, for s = 0 and 2 (hence s + 2 = 2 and 0). PASS.
- **Step 3 ("the third member's cell is disjoint"): justified, as distinctness.** The members of the touching triple
  share no square. The third member's square s at x is not in W. W is a union of cells, and cells are disjoint
  (tiling), so s's cell is not a W-cell. s is not in Z, and Z's cell at x lies inside Z, so s's cell is not that cell
  either. The proof needs only "distinct cell", which is what it shows. The wording "meets neither W's interior nor
  Z's interior" is stronger than proved and not needed. In particular, for Z = T1+ + μ, the cell (T1- + μ') covering
  Q4^- + μ does meet Z.
- **Which (F2) and 6.1-EDGE.**
  - (F2) is used in the square-owner sense: no lattice vertex has its 4 squares in 4 distinct tiles. That is my
    sec. 1.1 (F2) argument from 6.1-EDGE's conclusions (2)-(4) + P.ints at level Q, and the IH supplies it.
  - 6.1-EDGE at level Q is used only for "the tilde cells + L tile the plane" (conclusion (1)).

  Both are in the joint induction. PASS.
- **FIX 1 (frames).** In Y's frame the complex is Y + (tilde cells + L), the translate by w ∉ L. That is a different
  complex from X's. The proof is consistent inside each frame, but "the L-complex" in the statement must read "the
  L-complex centred on W".
- **FIX 2 (hypothesis).** The consequence "the cell partition equals the member partition" (and hence (S1)) needs all
  four squares at x to lie in X ∪ Y ∪ Z, i.e. a two-square member exists. That does not follow from the touching
  triple alone (a fourth tile could own a square at x). It is true on every row (the data; C2), but it should be a
  stated hypothesis of Lemma C, or derived.
- **Face step ("three cells at a vertex form a face"): PASS.** By the cell-complex structure of sec. 1.1 (F2), the
  points lying in 3 cells are exactly the ρ(F). C5 confirms it on all rows.

### 17.2 (2) The circle mismatch is recentring: **PASS** (own matcher)

On the 1,164 Y-two-square rows at 600:
- in Y's frame, Y's cell at x is one of Y's own Def. 9.3 pieces (λ = 0), and it owns both of Y's squares;
- x - t_Y is the vertex of a unique face of G(Q), and that face's members are the three cells.

That is the Y-centred match, unique, found by my code (not annals_succ's matcher). X- and Z-rows behave as L21
says: U = X's piece, or U = Z. Total 3,400/3,400.

### 17.3 (3) H_Z: **[cert] confirmed (C4, 3,400/3,400)**. It is still to be proved, as L21 says.

### 17.4 What the consumers (JC 2.31, 2.34, 2.35) take, and whether (1) + (2) supply it

- **Supplied:**
  - U = the two-square member's hierarchy piece (C3; 2.33's definition, after the recentring correction);
  - x a ρ of Q's triangulation with U as its two-square cell (C5). This is the premise of 2.31's (R1) ("v is itself a
    ρ of the X-level triangulation") and the base position that 2.35's Ω closure uses.
- **Not supplied by Lemma C:** (R2) in the form 2.34 uses ("the successor of τ at v is again a 2-1-1 T4/T5 triple
  with U's child as two-square member").
  - Lemma C gives the face f + λ.
  - That its P1/P2 source triple is a T4/T5 instance follows from P1/P2 (proved).
  - That this source triple's two-square member is U, or U's child, is annals_succ's matcher [cert], not Lemma C.
  - L21's status line should keep that piece as [cert] (it is the existing (R2) cert), not fold it into "proved by
    Lemma C".
- **FIX 3 (wording):** for Z-two-square rows, "x is a face vertex in U's own frame" should read "in the frame of W = X,
  whose complex has U = Z as a cell". It is not the frame of Z's own circle, whose triangulation is one level down.

## 18. L24 LAP 14.5 (9e55339/325b63f): "AFF for {A, Y} chains [proved]"

Rerun: `c4aff.py 600` with `L23_DIR` at 8870f90: IDENTICAL.

Own check: `r17_chain.py 600`, log `r17_chain_600.log`.
- It is my own chain walk on L23's `annals_odo`: Y is the older of X's two non-A parents, and the walk goes back
  through pred while pred's parents contain A and Y; X_0 is the chain start.
- For each step X_{j-1} -> X_j it records two things:
  - whether X_j.P[0] = X_{j-1};
  - whether v(X_j) is the *identity-rotation* child of v(X_{j-1}), i.e. (v21 - i v32, v32, v13 + i v32).

| step | X_j.P[0] = X_{j-1} | identity rotation | count (600) |
|---|---|---|---|
| X_0 -> X_1 | False | False | 156 |
| X_0 -> X_1 | True | False | 164 |
| X_1 -> X_2 | True | **False** | **156** |
| X_1 -> X_2 | True | True | 116 |
| X_j -> X_{j+1}, j >= 2 | True | True | 236 |

### Verdict: **FAIL as stated ("for k >= 1 the rotation is the identity"); PASS WITH FIX ("for k >= 2")**

- The step X_k -> X_{k+1} is the identity rotation iff X_{k+1} replaces X_k.P[0], i.e. iff X_{k-1} = X_k.P[0], i.e.
  iff X_{k-1} is X_k's youngest parent. enumerate_quads makes the youngest parent the node's child, so the youngest
  parent is slot 1.
  - For k - 1 >= 1, X_{k-1} is itself a child of A and Y, so it is younger than both. Hence the identity rotation
    holds for every k >= 2 [proved; 236/236].
  - For k = 1 it holds only if the chain start X_0 is younger than A and Y. In 156 of the 272 step-2 cases at 600,
    X_1.P[0] ∈ {A, Y}. There the step X_1 -> X_2 uses a non-identity rotation, so the formula
    v21(k) = v21(1) - (k-1) i v32 fails at k = 2.
- L24's own control does not see this: c4aff checks the identity step only on the 352 rows "past the chain start"
  (= 116 + 236). It skips exactly the failing ones.
- **FIX:** state AFF for k >= 2 with base X_2 (v32 is then X_2's rotated value). Or say: "for k >= 1 when X_0 is
  younger than A and Y; otherwise from k = 2". The z3 statement in (S) then needs k = 1 as a separate finite case in
  those chains. Nothing else changes, since affinity from k = 2 is proved by the same argument.
- **"Def. 7.1 placements linear in v_i0": PASS.** cent(T_i^±) - cent(T0) = ±(v_kj - i v_kj)/2, vi0 is linear in v
  (Lemma 5.1(b)), and annals_r2_sym's identities are linear. So placements are affine in k wherever v is.
- **"Every piece placement is affine in k": PASS (with the k >= 2 fix).** Note: this is placements only. The pieces'
  shapes change with k (the X_{k-1}-pieces grow); 14.5's (EXCL) is the right place for that.

### (b) L27 W2.md 10.16 (DT2(b)): not refereed here

My context is long after secs. 1-18. I recommend a fresh referee for (b), so that the symbolic face search gets an
unanchored read. I have not read lines/L32.
