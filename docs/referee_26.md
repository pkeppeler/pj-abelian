# Referee 26 (session R25): L24 LAP Lemma 10.4 (Diamond continuation) and `dcz3.py`

Scope: L24 `lines/L24/LAP.md` sec. 10.4, Lemma 10.4 (around line 1201), its frame (sec. 4 / sec. 8.5 piece model), its
machine proof `lines/L24/dcz3.py` (log `dcz3.log`), and the `fordiface.py` step it uses. Read at 99f9ccf.
Task 2 ((EF-4) at post-Diamond Ford splits) is not covered here; it waits for L24's proof.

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
