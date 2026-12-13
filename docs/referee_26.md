# Referee 26 (session R25): L24 LAP Lemma 10.4 (Diamond continuation) and `dcz3.py`

Scope: L24 `lines/L24/LAP.md` sec. 10.4, Lemma 10.4 (around line 1201), its frame (sec. 4 / sec. 8.5 piece model), its
machine proof `lines/L24/dcz3.py` (log `dcz3.log`), and the `fordiface.py` step it uses. Read at 99f9ccf.
Added scope (orchestrator, after Task 1): LAP sec. 10.4 Theorem 10.3, (P) + (B) ⟹ (FS) (sec. 6). Task 2: L24 LAP
14.9, (EF-4) at post-Diamond Ford splits (sec. 7), read at 2648986 (14.9 relabelled; L24 commits 2f56c83, 9d11011,
a9df478, merged e9b0937), with L23 at 8870f90.

Files: `analysis/referee_26/`
- `dcz3_rerun.log`, `fordiface_rerun.log`: reruns from a clean `git archive HEAD lines` copy;
- `r26_dc.py` (log `r26_dc_60.log`): my gates G1-G6 (non-vacuity, tips, units, the real nesting step, the c = 4 frame,
  an explicit-set descent k = 2..60);
- `r26_mutants.py` (log `r26_mutants.log`): eight mutants of `dcz3.py` / its piece model, run on the scratch copy.

## 0. Verdicts

| item | verdict |
|---|---|
| 1. Statement, and its uses (PCHAIN (D') step 5 / A2 / A4; LAP Theorem 10.3) | **PASS WITH FIX** (F1, F2, F3) |
| 2. Reduction to z3: hypotheses, "all k >= 2", fordiface step | **PASS WITH FIX** (F4, F5). Uniform in k, no finite-k gap. Two inputs are used but not encoded or cited in the lemma |
| 3. `dcz3.py` as a certificate: rerun, mutants, non-vacuity, scope | **PASS WITH FIX** (F6, NITs) |
| 4. Proved / cited / certified | table in sec. 4 |
| 5. Theorem 10.3 ((P) + (B) ⟹ (FS)) as an implication | **PASS WITH FIX** (T1, T2) |
| 5'. Theorem 10.3 as the route to (N1) [N14] with (P) from PCHAIN | **FAIL as cited** (T3): PCHAIN does not prove L21's (P). Repair: (N1) follows from PCHAIN + CEN + Thm 10.1 directly, without Thm 10.3 |
| 6. Task 2 (EF-4) post-Diamond, item 1 (requirement) | **PASS WITH FIX** (E1, E2) |
| 6. item 2 (affine-in-k lift) | **not a proof for all k**: affinity proved, case constancy certified only. L24's relabelled status at 2648986 is right; one leftover bullet still claims more (E3) |
| 6. item 3 (inputs) | **PASS** (statuses in sec. 7.3) |
| 6. item 4 (gating, scope) | **FAIL as written** (E4: the enumeration misses 816 of the 1,760 chain cases). PASS WITH FIX once extended; I ran the extension and it passes to c = 1,500 |

Net status of Lemma 10.4: **proved, given the cited Diamond piece model (Annals Lemma 4.5 / 4.6) and the FD-ID +
ρ/shift transfer of LAP 8.5 ([cited] + [cert])**. That is the same footing as (DS) (R15, referee_15 sec. 3). The
label "[machine-proved]" overstates it: the z3 part proves DC1 and the ownership half of DC2. The nesting step and
DC3's frame are inputs that are taken as given.

## 1. The statement and where it is used

Lemma 10.4 says: DC1, a two-square boundary vertex of T_k (k >= 2) is a tip (±k, k) or a pole (0, 0), (0, 2k). DC2, at a
pole both T_k squares lie in D_lo (resp. D_hi) only, and the pole is a pole of that T_{k-1} copy. DC3, the c = 4 tile
T_1 has its poles at its same-sign seam ends. Conclusion: a Diamond piece that owns both of A's squares at a non-tip
two-square boundary vertex descends pole to pole to a same-sign c = 4 Ford split, with no split above that.

**Uses.**
- *PCHAIN step 5 and Addendum A2* (Q_n Diamond, A_n Diamond): DT1 gives x at a pole of A_n. Lemma 10.4 then gives
  (a) no split at any Diamond level below A_n (DC2: one owner at every level), and (b) the first split is a same-sign
  split of a c = 4 Ford block. PCHAIN needs exactly (a) and (b). **Matches.** x is a two-square boundary vertex of A_n
  because A_n owns both of A's squares and sits inside A.
- *PCHAIN A4 / JC T7-D*: the lemma gives the split only, not the (EF-4) partners at it. PCHAIN A4 says so (open,
  Task 2). JC's T7-D row ("continuation: [proved] L24 Lemma 10.4") is correct for the split and must not be read as
  covering (EF-4) there.
- *LAP Theorem 10.3, Diamond clause*: (P)(ii) gives "x_U is a one-owner point" at a Diamond U. Lemma 10.4 needs "non-tip
  two-square boundary vertex". "Two-square boundary vertex" holds (U ⊂ A owns both of A's two squares at x). **"One-owner
  ⇒ not a tip" is not in the lemma or in `dcz3.py`.** The lemma's prose says "(DS) excludes the tips", but (DS) is
  about the world (triple points), not ownership. The needed fact is that the two T_k squares at each tip lie in two
  different unit pieces. That is true and easy: my G2 proves it in z3 for all k >= 2 (both tips, no piece holds both
  squares, every square has an owner). Theorem 10.3's "A Diamond: x not a tip" clause (B) needs nothing more.

**F1 (status label).** Change "[machine-proved, dcz3.py]" to "[proved given Annals Lemma 4.5/4.6 (piece model), LAP
8.5's G_{D_lo} = g_{k-1}, G_{D_hi} = g_{k-1}(· - (0, 2)) + affine, and the FD-ID + ρ/shift transfer ([cited] + [cert]);
z3 for DC1, DC2]".
**F2.** Add the step "one-owner ⇒ not a tip (the tip squares lie in two different unit pieces)" with a proof (G2, or
read off the piece list as in FD-SG's Diamond proof), and cite it from Theorem 10.3's Diamond clause.
**F3.** Say in the statement that the conclusion is the split only, and that the (EF-4) partners at that split are
not given by this lemma.

## 2. The reduction

**What z3 proves, symbolically in k (not finitely many k).** `k` is a z3 Int with `k >= 2`, and T_k, the pieces and
the vertex are linear integer arithmetic with |·| as If-terms (`diamondz3.inT`, `sqT`, `piece_has`). So:
- DC1: {k >= 2, exactly two T_k squares at x, x not a tip or pole} is unsat, for all k at once.
- DC2, ownership: at each pole, every T_k square there is in the named diamond piece and not in the other. Unsat for
  all k >= 2. Also (silent in the log) the poles are two-square vertices for all k.
This is a genuine uniform proof. The descent k → k-1 → ... → 1 is a finite induction in prose. It needs, at each
level, that the pole is again a non-tip two-square vertex of the owning piece *in that piece's own hierarchy*.

**F4 (the nesting step is not encoded).** `dcz3.py`'s "DC2 (0,2k) = (0, 2(k-1)) + (0,2)" query is `2(k-1) + 2 ≠ 2k`,
a tautology: it tests nothing about tiles. The real content has two parts.
- (i) *In the sec. 4 frame:* (0, 0) is a two-square, non-tip vertex of D_lo = T_{k-1}, and (0, 2k) of D_hi = T_{k-1} +
  (0, 2). My G4 proves this in z3 for all k >= 3 (exactly two squares; not a tip; is a pole, all stated as negations,
  unsat). It has a mutant: D_hi misplaced by (0, 1) gives sat. k = 2 is in G6.
- (ii) *The frame of the sub-hierarchy:* D_lo's own Def. 9.3 pieces are the Lemma 4.5 pieces of T_{k-1} in the same
  orientation (or in one that maps poles to poles). T_k is symmetric under the 90° rotation about (0, k), which swaps
  poles and tips. So tile shape alone cannot tell them apart; only the hierarchy can, and its orientation must be
  pinned. That is LAP 8.5's G_{D_lo} = g_{k-1} (translation, no rotation) together with FD-ID ([cited, implicit] +
  [cert]; R13/R14 refereed 8.5). Lemma 10.4 uses this but does not say so.
Fix: replace the tautological query with G4 (i) and cite (ii).

**F5 (DC3's lattice is an unencoded input, and it is load-bearing).** DC3 decides which side midpoints of T_1 are
same-sign by computing which are two-tile points of T_1 + L_1, with L_1 = <(0,-2), (2,1)> hard-coded (Annals' L_k at k
= 1). Mutant M6 rotates L_1 by 90°: DC3 then makes (±1, 1) the two-tile points and the poles triple, and the script
fails. So the whole same-sign conclusion rests on "the world of the c = 4 piece D_lo (k = 2) in this frame is T_1 +
L_1". The lemma neither proves nor cites it. Annals' L_k is stated for the Diamond chain, and R13-2 notes that k = 1
is really Ford q = 2. **I checked it (G5):**
- the Diamond-frame g_1 (closed form plus the Lemma 4.5 rules at k = 1, `diamondsg.g`) equals the Ford p/q = 1/2
  odometer of Lemma 4.1 (`fordse.g_near`) translated by (1, 0), up to the affine function -x2, on all 37 nearby
  points where both are defined;
- the 90°-rotated Ford odometer is not affine-equivalent, so the orientation is pinned;
- under the translation, the Ford same-sign ends (q1, 0) = (1, 0) and (q2, q) = (1, 2) go to the poles (0, 0), (0, 2);
- L_1 equals the Prop. 5.4 lattice at q1 = q2 = 1.
So DC3 is correct. Its justification should cite G_{D_lo} = g_1 (LAP 8.5) and the Ford identification at q = 2, not
Annals' L_k at k = 1 alone. G5 gives the same-sign ends directly from Lemma 4.1's layout, without the world argument.

**Hypotheses encoded?**
- k >= 2: yes, in every query.
- Two-square boundary vertex: yes (DC1's nT == 2).
- "Not a tip": encoded as the case split DC1. Tips are excluded by the user of the lemma, through F2.
- One owner below the pole: DC2 checks D_lo vs D_hi only. Unit pieces at a pole are excluded by P1c for k >= 3 and by
  diamondsg at k = 2, not in dcz3. My G3 checks it in z3 for all k >= 2 (unsat). NIT.
- Nothing the lemma must prove is assumed, except the nesting frame (F4 ii) and L_1 (F5), which are inputs, not
  conclusions. Neither is circular.

**The fordiface step.** `fordiface.py` (z3, all q1, q2 >= 1, three order cells) proves: at the same-sign ends both
outside squares lie in F ± v30 and in no other neighbour translate; at the opposite-sign ends, in F ± v10 or ± v20;
at q1 = q2 = 1 the opposite-sign ends are triple points with neither outside square in a line translate. The
non-vacuity line (no line translate serves an opposite-sign end, for any q) is a real gate. Rerun identical. Lemma
10.4 uses only the c = 4 cell, which is concrete (no free variables), so z3 is just evaluating there. Inputs: the
Prop. 5.4 lattice [cited], and the sec. 9 sign labels of the Lemma 4.1 blocks (E1|E3, E4|E2 same-sign) from FD-SG /
(SS) (R13, R15 refereed). **Status: machine-proved, given those. PASS.** No earlier referee report checks fordiface as
an item; this is the first. With G5, DC3 no longer needs it.

## 3. `dcz3.py` as a certificate

- **Rerun** from `git archive HEAD lines` (z3 5.5.0 installed for this; 0.2 s): `dcz3_rerun.log` byte-identical to
  `dcz3.log`. `fordiface.py` likewise identical.
- **Mutants** (`r26_mutants.log`); "killed" means RESULT FAIL with the failing query returning `sat`, not `unknown`,
  not a timeout:

| mutant | result |
|---|---|
| M1 poles dropped from DC1's allowed ends | killed, DC1 sat |
| M2 tip sign flipped, (k, k) → (k, -k) | killed, DC1 sat |
| M3 hypothesis nT == 2 → nT == 3 | killed, DC1 sat |
| M4 D_lo shifted by (1, 0) in the piece model | killed, DC2 sat at (0, 0) |
| M5 D_hi placed on D_lo (no +(0, 2)) | killed, DC2 sat at both poles |
| M6 c = 4 lattice rotated 90° | killed, DC3 flips (poles triple, (±1, 1) two-tile) |
| M7 tile shape tightened (\|x1\|+\|x2-k\| <= k) | killed, DC1 sat; the built-in owner-swap mutants also turn unsat |
| M8 DC1 range k >= 2 → k >= 1 | survives, as expected: at k = 1 the side midpoints are the "tips" (±1, 1) and the poles, all in the allowed set. An equivalent mutant, not a gap |

  No `unknown` and no timeout anywhere.
- **Non-vacuity.**
  - `dcz3.py` has partial gates. The poles are two-square vertices for all k (asserted, but not printed: NIT). The
    owner-swap "mutants" are sat, but they are weak: they assert a statement that is false by construction.
  - **There is no gate that DC1's hypothesis is satisfiable, and none that the tips are two-square vertices.** G1
    supplies both: {k >= 2, nT == 2} is sat, and each tip and pole is a two-square vertex for all k >= 2.
  - **F6:** add G1 and print the DC2 pole check.
- **Scope.**
  - Diamonds: the base chain C_k, k >= 2, in Annals' sec. 4 frame. This includes the two c = 12 Diamonds (k = 2),
    where D_lo = T_1 directly.
  - Other placements: all Diamond circles of the sec. 9-10 construction, by LAP 8.5's transfer (ρ and shifts;
    [cited] orbit + equivariance, [cert] L23 725/725, L21 P1 to 1500). The conclusion (pole vs tip, same-sign vs
    opposite-sign) is invariant under any grid symmetry that carries the hierarchy with it (8.5 step 3). So even a
    conjugated placement would not matter.
  - Annals vs mirror q, and one-unit-parent Q: the lemma is about the Diamond piece's own hierarchy, which depends
    only on its circle. The class of the outer Q does not enter. The c = 4 tile has two unit parents, and its sign
    labels come from FD-SG's Ford q >= 2 case, which includes q = 2.
  - Corroboration in the real construction: R24's `r25_pchain_detail_1500.log` has all 1,760 Diamond-A_n chains
    ending in a same-sign c = 4 split. My G6 explicit-set descent covers k = 2..60 (118 pole descents, every level
    one-owner diamond, ending split at a pole of a c = 4 copy).

## 4. What is proved, cited, certified

| piece | status | source |
|---|---|---|
| DC1 (two-square boundary vertices = tips, poles), all k >= 2 | **proved** (z3, symbolic k) | dcz3; gate G1 |
| DC2 ownership at poles (D_lo / D_hi only, not the other diamond) | **proved** (z3, symbolic k) | dcz3 |
| No unit piece at a pole, all k >= 2 | **proved** (z3) | P1c (k >= 3), diamondsg (k = 2); G3 here |
| Tips split between two units (one-owner ⇒ not a tip) | **proved** here (z3), absent from L24 | G2 (F2) |
| Nesting, frame part: pole of T_k is a non-tip two-square vertex of D_lo / D_hi | **proved** here (z3, k >= 3; explicit k = 2); dcz3's own query is a tautology | G4, G6 (F4 i) |
| Nesting, hierarchy orientation (D_lo's pieces are T_{k-1}'s, poles to poles) | **cited** (LAP 8.5 G_{D_lo} = g_{k-1}, FD-ID implicit in Annals), **cert** (fdtable 400, L23 WEB) | F4 ii |
| Piece model of T_k (D_lo, D_hi, four units) | **cited** Annals Lemma 4.5/4.6; cover **proved** k >= 3 (P1), finite k = 2 | diamondz3, diamondsg |
| DC3: T_1 = c = 4 Ford tile, poles = same-sign seam ends | **proved** given the frame input; the input L_1 is **cited only implicitly** in L24; checked here (G5) | dcz3 DC3, G5 (F5) |
| fordiface c = 4 cell (same-sign ⟺ two-tile; opposite-sign triple) | **proved** (z3, concrete), given Prop. 5.4 [cited] and the sec. 9 block labels (FD-SG/(SS), refereed) | fordiface |
| Transfer to every Diamond placement | **cited** (orbit, equivariance) + **cert** (L23 725/725; L21 P1 1500) | LAP 8.5 steps 1-3 |
| Descent to a same-sign c = 4 split in the real construction | **cert** to 1500 (1,760 / 1,760) | R24 r25_pchain_detail |
| (EF-4) partners at that split | **not given** by Lemma 10.4 (open; Task 2) | PCHAIN A4 |

## 5. Fixes, in one list

- F1: restate the status as "proved given the cited Diamond model and the 8.5 transfer", not "machine-proved".
- F2: add "one-owner ⇒ not a tip" with a proof (G2), and cite it in Theorem 10.3's Diamond clause.
- F3: say the conclusion is the split only, not (EF-4).
- F4: replace the tautological nesting query with G4's form, and cite G_{D_lo} = g_{k-1} + FD-ID for the
  sub-hierarchy's orientation.
- F5: justify L_1 at k = 1 (cite LAP 8.5 G_{D_lo} = g_1 and the Ford q = 2 identification, or include G5).
- F6: add a satisfiability gate for DC1's hypothesis and a two-square gate for the tips (G1); print the DC2 pole check.
- NIT: check unit pieces at the poles inside dcz3 (G3), not only through P1c (k >= 3).

None of these changes the conclusion. Lemma 10.4 supports what PCHAIN (D') and Theorem 10.3 take from it, once F1-F5
are written in.

## 6. LAP sec. 10.4, Theorem 10.3: (P) + (B) ⟹ (FS)

Read at 2648986. Sec. 10.4 is unchanged since 99f9ccf. (P) is taken as given, per the orchestrator.

**The implication, step by step.**
- *Start.* Y = A generic with (x, k) ∈ Ω(C_A). At a T0 junction with A generic this is true by the definition of Ω
  (Ω is built from those junctions). So (B) clause 1 is a tautology there, not an input. PASS.
- *(P)(i): a C_i string tile U owns both squares, and U is on A's tower.* PASS. U is a piece of Y's hierarchy owning
  both squares, hence a tower piece. This needs (P) to be transported from T_C's canonical frame to the placed Y
  (Def. 9.3 equivariance / FD-ID for generic circles). Implicit; it should be cited (T1).
- *Levels strictly between Y and U do not split (one-piece lemma, JC 2.22).* PASS. JC 2.22's setting is "generic Y at
  a two-tile point", but its proof ("Z's level-1 ancestor owns both squares") uses neither, so applying it "whatever
  the kind" is valid. Say so.
- *At U.*
  - Generic: repeat with (x_U, k_U) ∈ Ω(C_i). Termination: curvature strictly decreases. PASS.
  - Ford: x_U is a same-sign seam end. U owns both squares and its children separate them, so U is the split level.
    PASS.
  - Diamond: x_U is one-owner, so Lemma 10.4 applies. This needs "one-owner ⇒ not a tip", which is missing from L24
    (F2 above; proved here as G2). With it, PASS.
- *A Ford or Diamond (via (B), Lemmas 10.5, 10.4).* PASS. For A Diamond, x is a two-square boundary vertex because A
  owns exactly two squares there.
- *Conclusion (FS).* At the unique split level F (Theorem 10.1 step 1), x is a same-sign seam end. Then fordiface
  puts the outside squares in F ± v(line, F). Those squares are outside A, hence outside F, so this is exactly (FS).
  PASS.
- **T1:** cite the frame transport for (P), and the kind-independence of the one-piece lemma.
- **T2:** add "one-owner ⇒ not a tip" (= F2) to the Diamond clause.

**T3: the route to (N1) as now cited is a type mismatch.** PROOFMAP N14 reads "(N1) via Theorem 10.3, with (P) from
PCHAIN". But PCHAIN does not prove L21's (P) (JC 2.24).
- PCHAIN proves (G') / (D') / (F') along the tower. It proves neither (P)(i)'s "C_i *string* tile" clause nor
  (P)(ii)'s Ω-closure, and JC 2.51 (a) says these are not needed.
- So Theorem 10.3's hypothesis is never discharged as stated. The conclusion still holds, by a shorter route that
  bypasses Theorem 10.3:
  - *junctions:* (G') + (D') + (F') say the unique split level on A's tower is a same-sign Ford seam end. Theorem
    10.1 step 1 then gives N = 1, i.e. (N1). Equivalently, fordiface gives (FS).
  - *c4 = 0 centre:* CEN (JC 2.41-2.42; proved given L23 11.16 FE, R19 PASS WITH FIX) says T1± each split same-sign at
    x. That is the split at A itself, so Theorem 10.1 step 1 again gives (N1).
- Theorem 10.3 is then a correct implication that the main line no longer uses. **Fix:** re-cite N14 as "Theorem
  10.1 step 1 + PCHAIN (junctions) + CEN (centre)", and mark Theorem 10.3 as superseded. Also: no referee report
  covers Theorem 10.1 itself. Its step 1 relies on sec. 8.7's N ≤ 1 argument (FD-ID for the Ford layout). I read
  step 1 and it is sound as a combinatorial argument. Step 2 is fordiface (PASS above).

## 7. Task 2: L24 LAP 14.9, (EF-4) tile part at post-Diamond Ford splits

Files (`analysis/referee_26/`): `r26_task2.py` (log `r26_task2_1500.log`) builds a probe of `ef4chain.py`, an
extension of `ef4diam.py`, and four mutants, all in scratch.
Reruns from clean extracts (L24 at 2648986, L23 at 8870f90): `ef4diam.py` 300 and 1500 and `ef4chain.py` 300 and 1500
are byte-identical to their logs. `ef4chain_mut_300.log` is a filtered excerpt of the full mutant run: the lines it
keeps match.

### 7.1 The requirement (item 1): PASS WITH FIX
JC 2.27 states (EF-4) in three parts:
- the piece of circle C(S_i) at t_abs(S_i) + r_i e_i is an actual piece of C0's hierarchy;
- it owns s_i';
- it is lattice-related to S_i (translation in Λ, slope difference A v).

L24 14.9 restates the first two exactly (r_i = 1 for units). The translation-in-Λ part is trivial for units (Λ = Z²).
The slope part is not claimed, as at every other terminal (11.21 / 11.22). So "(EF-4) holds at post-Diamond splits"
must always be written as "(EF-4) **tile part**".
- **E1:** keep "tile part" in every citation, e.g. PCHAIN A4 and JC.
- **E2:** 14.9 sec. 1 says "the two-square member U = A_n is a Q copy". **False in 816 of 1,760 chain cases** (sec.
  7.4).

### 7.2 The affine-in-k lift (item 2): not a proof for all k
- *Is affinity proved?* Yes, for placements. Member and depth-1 piece centroids are affine in k by AFF (L23 10.12;
  R14 PASS) and Def. 7.1. Poles are affine given SHAPE / SPLIT (cited; inputs refereed with DDU by R15).
- *Does "seen at 24 values of k" plus affinity give all k?* **No.** The conditions that pick the case are not
  equalities of affine functions. They are linear-integer membership predicates in (position, k):
  - x is the unique common vertex of the three members;
  - which pole x is;
  - which member owns which square;
  - which unit circle C(S_i) is reached after k − 1 Diamond descents. That can depend on k through the 180°
    rotation of T^- pieces; L24's own `ucol` side fact, "(x + y) mod 2", is about exactly this.
  Agreement at finitely many k does not make such predicates constant. Only the final "partner square = s_i'" step is
  an affine equality, and it lifts only after the case is fixed. L24's relabelled status says exactly this ("case
  constancy [cert k ≤ 26]"). R14's REL pigeonhole (L23 10.12) does not transfer: it bounds affine *targets*, not the
  case selection.
- **E3:** 14.9 still has a bullet saying ""It owns s_i'" is an equality of two affine functions of k, so it holds for
  all k once it holds at 2 values". That is true only after case constancy. Qualify it or delete it.
- **Route to a proof:** everything here is linear integer arithmetic in k once the placements are affine (Diamond
  tiles as in `diamondz3.inT`, unit squares). A z3 encoding with symbolic k per pattern, as for dcz3/dsz3, would
  prove case constancy outright.

### 7.3 Inputs (item 3): PASS

| input | status |
|---|---|
| AFF (L23 10.12) | proved, R14 PASS |
| Lemma 10.4 (descent to the c = 4 split) | proved given the cited Diamond model and 8.5 transfer (this report, PASS WITH FIX) |
| Def. 7.1 / 9.3 placements | cited (Annals) |
| L23 11.22, members are actual pieces at the terminal | refereed (R20 referee_21 item 5; R21 referee_22 row 9 PASS) |
| DT2(b) (scope: only T4 odd s / T5 even s at terminals) | proved, R21 |
| DT1 (x is a pole of A_n) | proved given AFF, SHAPE, SPLIT; R20 PASS |
| L23's `annals_odo` / `annals_succ.instance` as the model of the construction | the same implementation trust as 11.21 (b) "proved; finite" |

"Proved for k ≤ 26 by exhaustive enumeration" is a finite exact computation on that model. That matches the
project's convention for 11.21 (b).

### 7.4 Gating and scope (item 4): FAIL as written, PASS WITH FIX

**E4 (scope hole).** `ef4diam.py` admits only instances whose two-square member is a Q copy
(`two[0][0] != Q.C: continue`). My probe of `ef4chain.py` 1500 records, at every post-Diamond terminal, whether A_n is
Q:

| A_n | T4 odd s | T5 even s | total |
|---|---|---|---|
| a Q copy | 944 | 0 | 944 |
| Q's big Diamond parent D_{k-1} (c = 12..84 under Q = 24..112) | 176 | **640** | 816 |

- So 816 / 1,760 (46%) of the real post-Diamond splits lie outside the enumeration that 14.9 calls a proof. That
  includes **every** T5 case on chains.
- Conversely, ef4diam's four T5 Q-copy patterns never occur on a chain.
- `ef4chain` checks all 1,760 and they pass, so the claim is [cert to 1500] for everything. Only the "[proved k ≤ 26]"
  scope is wrong.

**Fix, run here.** I allowed the big Diamond parent as the two-square member (`r26_task2.py` EXT, 1500).
- 288 more in-scope splits (T4 odd 96, T5 even 192) and 12 more patterns. Every pattern passes at every k it occurs
  at, and every pattern with k ≥ 3 occurs at ≥ 2 values of k. RESULT PASS, 588 in-scope splits in all.
- With that extension, "[proved for 2 ≤ k ≤ 26]" is justified for both member classes.
- L24 should adopt it and state the two classes.

**Mutants** (`r26_task2_1500.log`, K = 300). All four give RESULT FAIL, with the in-scope "(EF-4) both partners" count
false on all 120 splits:
- partner offset t − r e instead of t + r e;
- e rotated 90°;
- side r doubled;
- scope parity flipped.
L24's own mutant (the other child's circle) is weaker. Mine show the partner geometry is load-bearing.

**Gates.** Non-vacuity is real (300 in-scope splits at 1500). The off-parity scope control fails (EF-4) (300 / 300 at
1500), so the parity filter is load-bearing. NITs:
- `ef4diam.py` records "split tile c = 4 and same sign" and "tower: not a unique owner" but does not gate on them.
  Both are clean in the logs.
- `ef4chain.py` is a copy of an *older* `pchain_check.py`. It lacks the current N1-N4, descent and same-sign-count
  gates, and it exits 0 on FAIL. "Every gate passes, pchain_check's own included" means the older gate set.

### 7.5 Status of (EF-4) tile part at post-Diamond splits

| claim | status |
|---|---|
| all 1,760 chain cases to c = 1,500, both partners | **cert** (ef4chain) |
| 2 ≤ k ≤ 26, A_n a Q copy (T4 odd s) | **proved** (finite enumeration on L23's model) |
| 2 ≤ k ≤ 26, A_n = Q's big Diamond parent (T4 odd s, T5 even s) | **not covered by L24**; proved once ef4diam is extended (my EXT run passes) |
| all k | **cert only**: affinity proved, case constancy certified to k = 26 |
| slope part | open (as at all terminals) |

## 8. Task 2 update: the all-k lift (`ef4lift.py`, LAP 14.9 items 4-5, 76452fd / merged 4ab060c)

**Theorem 10.3 coverage (orchestrator's question).** Sec. 6 above, written before that question arrived (ee304ad),
referees Theorem 10.3 **as a whole**: every step of the proof, (B), the conclusion (FS), and its role for N14. It
does not cover only the Diamond clause. Verdict: the implication PASSES WITH FIX (T1, T2). As the cited route to
(N1) it FAILS (T3): PCHAIN does not prove L21's (P). (N1) follows from PCHAIN + CEN + Theorem 10.1 step 1 directly.

Files: `analysis/referee_26/r26_lift.py` (log `r26_lift_1500.log`).
Reruns: `ef4lift.py` 300 and 1500 are byte-identical to their logs (L24 at 94ca643, L23 at 8870f90; 11 s at 1500).

**Claim:** (EF-4) tile part at post-Diamond splits [proved for all k ≥ 2]: k = 2 by enumeration, k ≥ 3 by z3 on 12
patterns.

### 8.1 (a) "Fit from two k, then AFF makes it exact": PASS WITH FIX
- *What AFF (L23 10.12) gives* (R14 PASS, referee_14 sec. 10): along a Diamond chain, Q's parent vectors v and
  slopes a are affine in k. The proof is an induction: data(2) = formula(2), and the chain step maps formula(k) to
  formula(k+1) symbolically.
- *What follows:*
  - Member centres relative to Q's centroid are affine in k, since the instance offsets are linear in v.
  - Depth-1 Def. 9.3 piece positions are affine too, since placements are linear in (v, a).
  - Radii are k (Q copy) and k − 1 (big parent): structural.
- *What AFF does not give:* Q's own centroid Q.D (L23's canonical placement). The fitted absolute positions are
  therefore "line through Q.D(3), Q.D(4)" + (true relative part). That is an integer translate of the true
  configuration (Q.D is even: shape gate), and C1 / C2 are translation-invariant, so the conclusion is unaffected.
  But the argument is not written: "AFF makes it affine" is stated for absolute positions, where it is not what AFF
  says. **Fix A1:** state the lift relative to Q's centroid.
- *x and s_i:* they need not be affine a priori. They are fitted candidates, and C1 + C2 prove that the fitted x(k) is
  the unique common vertex with the stated ownership for every k ≥ 3. That is sound.
- *Partners:* a depth-1 partner is a fixed labelled piece of a fixed member. It exists for every k (D_k always has
  its four unit pieces), and its square is affine by AFF + Def. 9.3. s_i'(k) is affine because x(k) is proved. The
  two agree at the 24 values k = 3..26, hence identically. This is a valid proof, but only in prose. **The script's
  C3 clause is built and never sent to a solver** (dead code), and it is weaker than the claim anyway (it only
  asserts s_i' ≠ s_i). **Fix A2:** remove C3 and write the argument, or encode the partner square as an affine
  identity.

### 8.2 (b) The z3 encoding of C1 / C2: PASS
- C1: every member × square-at-x(k) membership equals the recorded bit. The Diamond members are odd L1 balls with
  affine centre and radius, and the units are affine single squares. The negation is unsat for k ≥ 3.
- C2: (px, py) are free z3 Ints. "p is a vertex of all three members and p ≠ x(k)" is unsat for k ≥ 3, which is a
  genuine ∀p ∀k statement.
- The only hidden assumption is the shape: "every Diamond tile is the odd L1 ball of radius m". It is gated 52/52 to
  1500, and for all k it is SHAPE (L23 9.7 / 10.12, R14 PASS). Say "cited (SHAPE)", not "re-checked here", for k > 26.
- **My mutants** (`r26_lift_1500.log`): all four make RESULT FAIL.

  | mutant | C1 | C2 |
  |---|---|---|
  | M1: one ownership bit flipped | false 12/12 | true |
  | M2: radius r → r + 1 | false 12/12 | false 12/12 |
  | M3: L∞ ball instead of L1 | false 8/12 (the shape is load-bearing) | true |
  | M4: C2 without "p ≠ x" | true | false 12/12 |

- L24's own gates are real: non-vacuity (each claim SAT at some k ≥ 3), and x shifted by one makes C1 fail in every
  pattern.

### 8.3 (c) Are the 12 patterns all of them? FAIL as written (the same hole as E4)
`ef4lift.py` keeps the filter `M[two[0]][0] != Q.C: continue`. It lifts only the Q-copy class. My probe (sec. 7.4)
shows 816 of the 1,760 real post-Diamond splits to 1500 have A_n = Q's big Diamond parent D_{k−1}. That includes all
640 T5 even-s cases. None of them is in the 12 patterns.

**Fix, run here** (EXT in `r26_lift.py`, K = 1500): admit the big Diamond parent as the two-square member.
- 24 patterns. All affine fits are verified, the discrete data are constant, and C1 and C2 are unsat-negated for all
  k ≥ 3 in 24 / 24.
- The shape, non-vacuity and mutant gates pass. RESULT PASS.

So the method closes the gap with no new idea. L24 must adopt the extension and state 24 patterns (two member
classes).

Completeness of the pattern list beyond k = 26: a pattern is (chain, kind, slot roles, U index, ownership bits). All
of these are finite labels, and every one is realised already at k = 3, 4 (each fit uses those). A new pattern could
appear only if some bit vector changed at larger k. C1 rules that out for each existing pattern: the bits are fixed
for all k. Every instance key (chain, kind, slots) is enumerated at every k, and C1/C2 then fix its outcome. So yes,
given the extension, the list is complete for all k ≥ 3.

### 8.4 (d) The k = 2 enumeration: PASS
At k = 2 (Q = the two c = 12 Diamonds), the big parent is the c = 4 Ford tile. So a Diamond A_n is necessarily a Q
copy, and A_n = c = 4 Ford is the separate case 11.21 (b). `ef4diam.py` enumerates every slot and s = 0..3. The data
are complete relative to L23's instance model (P1 / P2): 12 in-scope splits at c = 12, all pass.

### 8.5 (e) Inputs
- SHAPE: R14 PASS. AFF: R14 PASS. L23 11.22: R20 / R21 PASS. DT2(b): R21. DT1: R20. All fine.
- **Lemma 10.4 (PASS WITH FIX).** The lift uses it for C(S_i): "DC2 descends through the same-labelled D_{m−1} piece
  to the same T_1 layout, so C(S_i) is constant along the chain".
  - DC2 proves which piece (D_lo / D_hi) owns the pole, as a set. It does not prove the label or the internal
    orientation of that piece. That is exactly Task 1's F4 (ii) (the sub-hierarchy frame: cited via LAP 8.5's
    G_{D_lo} = g_{k−1} and FD-ID).
  - With that input, the descent applies one k-independent rule per level. So the unit circle reached is periodic in
    k with period at most 2, and the data show it constant on k = 3..26 (both parities). That closes it, **but the
    period argument is not written, and the input is cited, not proved.**
  - **Fix A3:** write the period argument and cite F4 (ii) explicitly. Until L24 applies 10.4's F1-F5, C(S_i)
    constancy is "proved given the cited frame input", the same footing as Lemma 10.4 itself.

### 8.6 Ruling
| question | verdict |
|---|---|
| (a) fit + AFF | PASS WITH FIX (A1 relative frame; A2 C3 is dead code, partner step is prose-only) |
| (b) C1 / C2 encoding | PASS (SHAPE cited for k > 26) |
| (c) 12 patterns complete | **FAIL**: the big-parent class (816 / 1,760 chain cases, all T5) is missing. The extension run here passes with 24 patterns |
| (d) k = 2 | PASS |
| (e) inputs | PASS WITH FIX (A3: C(S_i) constancy rests on 10.4's F4 (ii) plus an unwritten period-2 argument) |

**Net status of the post-Diamond (EF-4) tile part:**
- as written: proved for the Q-copy class only (944 / 1,760 chain cases to 1500), for all k;
- after L24 adopts the 24-pattern extension and A1-A3: **proved for all k ≥ 2, given SHAPE, AFF, 11.22, DT1 / DT2(b)
  and Lemma 10.4's cited frame inputs (FD-ID)**;
- [cert] to 1500 for all 1,760 chain cases meanwhile (ef4chain);
- the slope part is open, as everywhere.

Sec. 7.5's "all k: cert only" is superseded by this section.

## 9. Spot-check of L24's Lemma 10.4 fixes (0f950e6, read at b038d35)

- **F1** (status label): closed. The lemma now reads "proved given the cited Diamond piece model … and the LAP 8.5
  FD-ID + ρ/shift transfer".
- **F2** (one-owner ⇒ not a tip): closed. Lemma 10.4a is in dcz3 (z3, all k ≥ 2) and cited in Theorem 10.3's
  Diamond clause and in (B).
- **F3** (split only): closed. The scope sentence is present.
- **F4** (nesting): closed. The tautological query is gone. The in-frame z3 statement (k ≥ 3) with its mutant, and
  the explicit k = 2..60 descent, are in dcz3. The sub-hierarchy orientation is now cited explicitly (8.5
  G_{D_lo} = g_{k−1} + FD-ID).
- **F5** (DC3's lattice): closed. L_1 is computed from the Ford 1/2 lattice and compared with the one used. The frame
  is pinned (g_1 = Ford 1/2 at +(1, 0) up to affine terms; the 90° rotation is not).
- **G1 / G3 / exit status:** closed. The DC1 satisfiability gate is in; the tips and poles are two-square vertices; no
  unit piece sits at a pole; the script exits 1 on failure.
- **Rerun** of the new `dcz3.py` from a clean `git archive`: exit 0, byte-identical to the new `dcz3.log`.
- **My mutant suite** rerun against it (`r26_mutants_0f950e6.log`): M1-M7 RESULT FAIL, M8 survives (equivalent), no
  unknown or timeout. M6 is now caught twice: by DC3 and by the new "L1 computed = L1 used" gate.

**Lemma 10.4: PASS** (fixes F1-F5, G1 applied). Status: proved given the cited Diamond model and the 8.5 transfer.

Still open on L24's side (not 10.4):
- 14.9 items 2 and 4 still say "[proved for all k ≥ 2]", and 14.9 sec. 1 still says "U = A_n is a Q copy". Both stay
  wrong until the big-parent extension lands (E2, E4; sec. 8.3).
- Sec. 8 above already referees `ef4lift.py` (now LAP 14.10), Q-copy case: (a) PASS WITH FIX (A1, A2), (b) PASS,
  (c) FAIL (missing class), (d) PASS, (e) PASS WITH FIX (A3). The extension will be refereed as a new section (10)
  when its hash arrives.

## 10. Closing check of L24 5f646bf (merged 551dc9c)

The orchestrator asked for this as "sec. 9"; sec. 9 already holds the 10.4 spot-check (ede2ac6), so it is sec. 10.
Files: `analysis/referee_26/r26_close.py` (log `r26_close_300.log`). Reruns are from a clean `git archive` of lines/
(L24 at 551dc9c, L23 at 8870f90).

### 10.1 Reruns and gates
| script | rerun | verdict |
|---|---|---|
| `ef4diam.py` 300, 1500 | byte-identical; 588 in-scope splits at 1500 (Q copy T4 200 / T5 100; big parent T4 96 / T5 192); new tower-unique and c = 4 same-sign gates PASS | PASS |
| `ef4diam.py 300 --mut-sign / --mut-rot / --mut-side` | RESULT FAIL each, matching `ef4diam_mut_300.log` | PASS |
| `ef4lift.py` 300, 1500 | byte-identical; 24 patterns (12 per class); C1, C2, C3 unsat-negated for all k ≥ 3, 24/24; gates PASS | PASS |
| `ef4chain.py 300` | byte-identical; RESULT FAIL from the one L27 gate (10.3 below), exit 1 | see 10.3 |
| `ef4chain.py 1500 --expect 1760` | **RESULT PASS, 20/20 gates**: 944 Q copy + 816 big parent = 1,760, all c = 4 same-sign with both partners. **But the committed `ef4chain_1500.log` is stale.** It lacks the seven "Y_D exit" lines and two gates ("Y_D exits witnessed: E1 and E2", "every E2 exit a pole"), so it shows 18 gates, not the 20 LAP 14.10 cites. | **FIX C1: regenerate the log** |

**My mutants on the extended `ef4lift.py`** (`r26_close_300.log`): all five give RESULT FAIL, with no `unknown`.
- M1: one ownership bit flipped.
- M2: radius + 1.
- M3: L∞ ball instead of L1.
- M4: C2 without "p ≠ x".
- M5 (new, on C3): the partner square claimed one step further along e.

So C3 is load-bearing and really reaches the solver. L24's own x-shift and partner-shift mutants also kill.

### 10.2 Sec. 8 fixes and the earlier ones
| fix | status |
|---|---|
| (c) / E4: big-parent class | **closed**. Both scripts are extended in L24's own code, and 14.9 / 14.10 state the two classes and the counts |
| E2: "U = A_n is a Q copy" | **closed** (14.9 sec. 1 rewritten) |
| E3: lift bullet | **closed** (qualified) |
| A1: relative frame | **closed** (14.10 and the script comment: positions relative to cQ = Q.D/2, which is integral by the shape gate; C1-C3 translation-invariant) |
| A2: C3 dead code | **closed**. C3 is now a real z3 clause: the partner object is looked up by label at every k and fitted independently of s_i'; its square = s_i', edge-adjacent, s_i ∈ U, s_i' ∉ U, s_i' in the partner's member. M5 kills it |
| A3: C(S_i) constancy | **closed, given F4(ii)**. Pieces are translates in L23's model, and DC2 sends lo to lo, hi to hi. So the pole-type map is the identity (the involution case is allowed for). C(S_i) has period ≤ 2 in k, is constant on k = 3..26 (both parities), hence constant. The argument is sound; its input F4(ii) (LAP 8.5 G_{D_lo} + FD-ID) is cited, as stated |
| ef4chain gates (sec. 7.4 NIT) | **closed**: rebuilt on pchain_check 842cc26, all gates, exit 1 on FAIL, A_n class gate, --expect 1760 |
| T1, T2, T3 (Theorem 10.3) | **closed**. Frame transport cited; one-piece lemma noted kind-independent; Lemma 10.4a in the Diamond clause; Theorem 10.3 marked superseded; (N1) route = Theorem 10.1 step 1 + PCHAIN + CEN (LAP l. 1271) |

### 10.3 Ruling on L27's "non-terminal T5 rows witnessed" gate at K = 300
- The gate is a coverage gate. It checks that PCHAIN step 2's non-terminal T5 transitions are exercised by the run.
  Below 300 no chain has a non-terminal T5 row, so at 300 the run genuinely does not exercise step 2. Reporting FAIL
  there is the gate telling the truth, not a defect.
- **Ruling: acceptable. Do not weaken or drop the gate.** The cleanest form is scale-aware *reporting*, not a
  scale-aware pass:
  - print "not exercised at this K" for that gate;
  - make the RESULT line "PASS (step 2 not exercised at K = 300)";
  - exit 0 only when every other gate passes.
- Until then, cite `ef4chain_300.log` as a smoke test, not as a certificate; only the 1500 run is the certificate.
  L24's own block (192 post-Diamond terminals at 300, all with both partners) is exercised and passes at 300, so
  nothing in L24's claim depends on that gate.

### 10.4 Still open
- **C1 (fix):** regenerate `ef4chain_1500.log`. The committed log is from before the Y_D block. The script passes 20/20
  on rerun, but the log does not show it.
- **NIT:** `ef4diam.py` and `ef4lift.py` exit 0 on RESULT FAIL (`ef4diam.py 300 --mut-sign` exits 0). Add
  `sys.exit(1)`, as dcz3 and ef4chain now do.
- **NIT:** the ef4chain_300 reporting, per 10.3.
- Cited, not open: SHAPE, AFF, 11.22, DT1 / DT2(b), and Lemma 10.4's frame input F4(ii) (LAP 8.5 G_{D_lo}, FD-ID).
- Open as mathematics: the (EF-4) **slope part**, at every terminal, as before (now R28's brief).

**Verdict.** The post-Diamond (EF-4) tile part is **PASS: proved for all k ≥ 2, given the cited inputs above**:
- k = 2 by enumeration;
- k ≥ 3 by z3 over k on 24 patterns, both member classes;
- [cert] on all 1,760 chain cases to 1500.

The one required fix (C1) is clerical: a stale log.
