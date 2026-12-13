# L27: (P) at junctions via the successor chain, with (R1) off the critical path

Labels: [proved], [cited], [cert]. Script: `pchain_check.py K` (log `pchain_check_1500.log`). It builds on W2.md
10.12-10.17 (`ydeep.py`) and SINST.md.

## 0. Why this note

(R1-base) (L21 JC 2.35) is the statement: for generic C, Ω(C) ∩ (𝒜(C) ∪ J_u(C)) = ∅. Its only consumer is L21's
(T7-g) (JC 2.31 / 2.34).
- (T7-g) uses it to make ct_predict applicable: x is a two-tile point of A's world, so the direction u is unique.
- (T7-g) then concludes: one C_i string tile holds both squares, there is no split at U, and the next state is that
  tile.
- (P) (JC 2.26) is built from (T7-g), (T7-D) and (T7-F). (P) + (B) give (FS) and (N1) (L24 Thm 10.3), and JC needs
  (P) + (B) + (EF-4).

I audited the uses of (R1), (R1-base), (W2_g) and ct_predict in JC.md, LAP.md, FINDINGS, the paper and README. Each
enters only through (T7-g)'s conclusion "no split at a generic level, next state = the piece holding both squares".
The successor chain gives that conclusion directly (sec. 1), without the world, the strings or (R1). So for the
proof at junction base states, (R1-base), the (Ω) closure, (W2_g) and the ct_predict closed form are no longer needed.
They stay true and certified (L21, L26) as facts about the string geometry.

The c4 = 0 centre base states are not chains. They are L21's separate base (word F; c4z3 and L23 11.21 (c), proved)
and are unchanged here.

## 1. Theorem (P-chain) [proved, given the cited inputs]

Let x be a level-1 junction of a generic X (equivalently ρ of one of the four junction faces, P4), and A the level-1
subtile owning two of the four squares at x. Let A = Y_0 ⊋ Y_1 ⊋ ... be A's tower, the Def. 9.3 pieces containing
both squares. Then:
- **(G') no generic split.** Every generic piece on the tower has a child on the tower: both squares lie in one Def.
  9.3 piece.
- **(D') no Diamond split.** The first Diamond piece Y_D (if any) has x at a pole, not a split tip. Below it the pole
  descends to a same-sign split of a c = 4 Ford block.
- **(F') the first split is a same-sign Ford seam end.** The descent ends at a Ford piece whose two squares at x lie
  in two Def. 9.3 pieces with the same sign label.

*Proof.* Follow the canonical successor chain from x's junction face (W2.md 10.12).
1. **Tower walk.** By the transfer lemma with the touching-triple cover (10.12, after R20), A_{j+1} = A_j or A_{j+1}
   is a Def. 9.3 piece of A_j holding both squares. So the A_j run down the tower, one level per strict step. The
   face -> source passage at level 0 is such a step too (10.12 base, A = T1±).
2. **Rows used.** Every step is a T4 row with odd s or a T5 row with even s, by the label automaton DT2(b): junction
   face -> T5 face -> T5 face. DT2(b) is proved in Annals normalisation by `dt2b_sym.py` (10.16, with the sign gate),
   and for mirror Q by R21 (referee_22 sec. 1.6) and L32. Canonical (R2) is proved on these rows (L23 11.18 / M51-M56,
   R15).
   **Coverage of step 2, case by case** (orchestrator's question). DT2(b) is used only at **non-terminal** centre
   quadruples Q: the step from the source instance for Q to the successor face of G(Q).
   - At Ford or Diamond Q the chain stops. The terminal instance's kind and parity come from the previous level's face
     label through P1/P2 at that (generic) level, not from DT2(b). DT2(b) was never needed or stated at Diamond Q.
   - Data (`dt2b_coverage.py 1500`): every non-terminal Q on every chain is generic, in Annals or mirror order, with 0
     or 1 unit parent. "Other" never occurs. All six faces occur as sources in each of the four (order, unit-parent)
     classes:
     - 0 unit parents: 202 per junction face and 132 per T5 face, in each order;
     - 1 unit parent: 588 per junction face and 1,416 per T5 face, in each order.

   | class of Q | needed instance types | successor face named by | status |
   |---|---|---|---|
   | Annals order, no unit parent | T4 odd s (any i), T5 even s (cyclic pair) | `dt2b_sym.py` identities + R21 1.4 (P4, Lemma 7.3 T4/T5 at Q) | [proved] |
   | mirror order, no unit parent | same, in stored labels | R21 1.6 (direct search; placements do not involve v23) and R22's `r23_formal_step.py` (all 12 faces) | [proved] (refereed-side checks); L32 independent |
   | either order, one unit parent | same | the same identities, which are curvature-free (the unit tile is one square at the Def. 7.1 position). P4 and T4/T5 at such Q: L23 11.20, with R20's finite-check fix of the IH split (referee_21 sec. 2.4) | [proved, given 11.20] |

   - Which types are needed at Q is fixed one level up by P1/P2 at q_j (P2m / 11.11(a) at mirror q_j, 11.20 at
     unit-parent q_j): junction faces give T4 with s odd, T5 faces give T5 with s even on a cyclic pair.
   - No case rests on the certificate alone. The data automaton (`annals_succ_unit_600.log`, both orders) and
     `dt2b_coverage` are corroboration.
3. **Termination.** The centre curvature strictly decreases along the chain, so the chain reaches a Ford or Diamond
   centre Q_n.
4. **(G').** A generic piece is never a member of a Ford or Diamond instance (10.14 step 3). So while A_j is generic
   the chain has not ended. Hence every generic tower piece is followed by a strict step to a child on the tower.
5. **(D').** By W2.md 10.14 the chain reaches Y_D and exits by (E1) (a strict step inside Y_D) or by (E2) (Y_D is a
   member of the terminal instance, which is T4 with odd s or T5 with even s, so by DT1 (10.15) x is a pole).
   - Later Diamond levels before the terminal are strict steps, so not splits.
   - At a Diamond terminal, A_n is a Diamond at a pole (DT1), and the descent below it is L24 Lemma 10.4 (proved, z3):
     a pole descends to a same-sign c = 4 Ford split.
6. **(F').** At a Ford terminal, A_n is a member of the instance, so A_n is Ford (no Diamond or generic tile is a
   member of a Ford instance; 10.12 (E2)).
   - L23 11.21 (a) [proved for all q]: in a touching T4/T5 instance of a Ford Q, the two-square member U is a Q copy
     (CLAIM P). U splits at x with the same sign exactly for T4 with odd s and T5 with even s; the other combinations
     are one-owner. See the per-combination list in `annals_ef4_sym.log`: s = 1, 3 T4 split, s = 0, 2 T4 no split,
     rotation-pair T5 s = 0, 2 split, s = 1, 3 no split. Both partners exist in every split case.
   - By step 2 the terminal is T4 odd s or T5 even s. So A_n splits at x, same-sign, with both (EF-4) partners.
   - The pieces above A_n on the tower are not split (steps 4-5). So this is the first split. ∎

**Remark (the parity dichotomy).** For both terminal kinds the rule is the same: T4 with odd s or T5 with even s gives
a pole at a Diamond and a same-sign split at a Ford; the other parities give the opposite. The chain only ever uses
the first class, because junction faces are odd-s T4 (P2) and T5 faces are even-s T5 (P1).

## 2. What this replaces

| item | old route | status now |
|---|---|---|
| (T7-g): no split at a generic level, next state | (R1) + JOINTS (a), (b) + one-piece lemma + ct_predict | (G') [proved] via the chain |
| (R1) avoidance / (R1-base) | [cert to 600] (L21, L26); open as proof (L24's negatives) | **off the critical path** for junctions; stays a [cert] fact about string geometry |
| (Ω) closure | [cert] | not needed |
| (W2_g) at generic levels (two-tile point) | [proved given (R1)] | not needed for (P) |
| (T7-D) entry | W2_D | (D') [proved] (W2.md 10.12-10.15) |
| (T7-F), (B-F, c4 > 0) for Ford A | L24 10.5 + the open (B-F) clause | (F') [proved] via 11.21 (a) + DT2. A Ford A at the base is covered by the same chain, so (B-F, c4 > 0) is not needed at junctions |
| (EF-4) tile part at the terminal | L23 11.21 (proved) | unchanged; now reached with the parity fixed by DT2 |

**Inputs (all cited, with status).**
- Canonical (R2) on T4 odd-s / T5 even-s rows: Prop. A + input (a) + Lemma B + 6.1-EDGE + (F2) (L23; R15 PASS).
- P1/P2/P4 at Annals, mirror and unit-parent Q (L23 11.5, 11.7, 11.20).
- DT2(b) (10.16 + R21; L32).
- DT1 (10.15, R20 PASS).
- L23 11.21 (a) (proved for all q).
- L24 Lemma 10.4 (z3, proved).
- Lemma 7.3 T4/T5 (induction hypothesis) and the 6.1-EDGE touching convention.

## 3. Certificate [cert]

`pchain_check.py 1500` covers every junction face of every generic C0 to 1500 (12,304 chains):
- **Ford terminals:** 8,832. A_n's two squares lie in two pieces in all of them (T4 odd s: 2,368 + 2,368, T5 even s:
  3,664 + 432; split by whether A_n is the base A). The two pieces' sign labels agree in 8,832 / 8,832.
- **Diamond terminals:** 3,472. Every Y_D exit is (E1) (96) or an (E2) pole (1,672), as in ydeep.
- No chain uses an even-s T4 row or an overlap-adjacent row (ydeep).
- **Gates** (R22 standard; RESULT is FAIL unless all hold, each with a witness):
  - every chain reaches a terminal;
  - Ford terminals occur in both row kinds (T4 odd s, T5 even s);
  - every Ford terminal splits, and every split is same-sign;
  - Y_D exits of both kinds (E1, E2) occur, every E2 is a pole, and Y_D is always reached;
  - no even-s T4 or overlap-adjacent row occurs, while rows are witnessed;
  - A_j is always a tower piece.
- **Mutants** (must FAIL, and do; logs at 600):
  - `--mutant-cut`, chains cut after level 0: the terminal gates fail;
  - `--mutant-sign`, the sign test inverted: the same-sign gate fails.

## 4. What remains open around (R1-base)

(R1-base) as a statement about where Ω(C) sits relative to C's string triangulation is still [cert to 600] (L21,
L26) and is not proved here. If a later consumer needs the world-level statement itself (two-tileness of A's world
at x, or that the holding piece is a string tile R^l), the route sketched in my plan applies. That route treats arc
ends as vertices of even-s T4 instances of C, Ω points as odd-s instance vertices, and separates the two classes mod
the lattice, as in the parity dichotomy above. I found no such consumer in the audit.

## 5. Can even-s T4 rows enter anywhere on the path to (P) or JC? (orchestrator's question)

Short answer: not on the routes used here. Checked place by place:
- **Junction base states.**
  - The chain visits only junction faces and T5 faces: DT2(b) [proved: 10.16 + R21 1.6 + R22's formal step].
  - Junction faces' sources are T4 with s odd: P2/P2m, identities with fixed s = 1, 3.
  - T5 faces' sources are T5 with s even: P1, s = 0, 2.
  - So no even-s T4 row occurs on any junction chain [proved]. [cert: 0 such rows in 12,304 chains, gated]
- **c4 = 0 centres.** They are not traced by (R2) chains. The centre base is Def. 7.1 at the c4 = 0 tile plus the
  Ford model (L21 c4z3; L23 11.21 (c), proved for all q). No successor step, so no (R2) row of any kind.
- **Diamond exits.**
  - (E1)/(E2) happen at chain levels, covered above.
  - Below a Diamond terminal the descent is L24 Lemma 10.4 (layout plus z3 in the Diamond's own frame). It uses no
    (R2) step.
- **Ford terminal and (EF-4) partners.** L23 11.21 (a)/(b) works at the terminal instance itself. That instance is T4
  odd s or T5 even s by the automaton, with no successor beyond it.

**So, for (P) as proved in sec. 1 (junction base states) and for the c4 = 0 centre base, JC 2.34's even-s T4 item
(the K'-bridge / nesting lemma) is not consumed.** The same holds for the (EF-4) tile part at the terminals reached.

Caveats, so as not to overclaim:
- I audited (R2)'s uses only along (P), the c4 = 0 centre base and (EF-4) as listed in JC 2.34's "Consequences" and in
  L23 11.21.
- I have not audited other places where JC or LAP may use (R2) or weak (R2), e.g. L21's 2.45 bridge or anything after
  2.45.
- L21, as owner of (T7-g) and JC, should confirm that (P) + (B) + (EF-4) + Lemma 0 + L steps is still the complete
  list for JC. R24 is checking the same.

## 6. Addendum (after L23 REPORT 11.25 / M67 and R21's ruling on 2.49, referee_22 sec. 5)

Sec. 1 is left as first written, so the diff is visible. Three corrections:

**A1. Step 6 at the c = 4 root (ROOT4).**
- Of the 8,832 Ford-centred terminals, 480 have Q = a c = 4 Ford block (L23's independent trace: 8,352 + 480).
- 11.21 (a)'s ratio cells are c > 4 only. The c = 4 case is 11.21 (d), closed by `r22_ef4_c4ford.py`. There CLAIM P and
  the dichotomy hold, but the *other* parity gives an **opposite-sign** split (12/12), not a one-owner.
- So the Remark after the proof is wrong at c = 4. Corrected Remark:
  - T4 with odd s or T5 with even s gives a pole at a Diamond and a same-sign split at a Ford (c > 4: 11.21 (a);
    c = 4: 11.21 (d));
  - the other parities give a split tip at a Diamond, and at a Ford a one-owner (c > 4) or an opposite-sign split
    (c = 4).
- The conclusion of (F') is unchanged: the chain reaches only the good parity, where both cases give a same-sign split
  with both partners.

**A2. Diamond-centred terminals whose two-square member is the c = 4 Ford parent.**
- Step 5 assumed that at a Diamond-centred terminal A_n is a Diamond (at a pole). That is not the only case.
  - In 1,712 of the 3,472 Diamond-centred terminals to 1500, A_n is the c = 4 Ford parent of the c = 12 Diamond Q.
    Data: `pchain_check.py 1500`, "terminal: kind of A_n F, terminal Q Diamond" = 1,712, matching L23.
  - In the other 1,760, A_n is a Diamond.
- In the c = 4 case A_n splits itself, and the split is the first split.
  - L23 11.21 (b) [proved; finite]: in the touching instances of the c = 12 Diamond Q with U = the c = 4 tile, the good
    parity gives a same-sign split (12/12) and the other an opposite-sign split (12/12). Both partners are present.
  - The chain's terminal is at the good parity (DT2), so this is a same-sign Ford split, i.e. (F'), reached through a
    Diamond-centred terminal.
- Corrected step 5/6 split of cases at the terminal Q_n:
  - Q_n Ford, any c (A_n Ford): same-sign split (11.21 (a), (d));
  - Q_n Diamond and A_n Diamond: pole (DT1), then L24 10.4 below;
  - Q_n Diamond and A_n the c = 4 Ford parent: same-sign split (11.21 (b)).
- New gate in `pchain_check.py`: Diamond-centred terminals with A_n = the c = 4 Ford are witnessed, and all split
  same-sign. 1500: T4 odd s 128, T5 even s 1,584, all same-sign. RESULT PASS (log regenerated).

**A3. The transfer lemma's input at each step (R21 on 2.49).**
- W2 10.12's transfer lemma uses the nesting of all three members, including the two non-A members. That is canonical
  (R2) on the step's row.
- Along a chain this is not circular. The row of step j is fixed by the face label F_j, and DT2(b) (proved; sec. 1
  step 2 coverage) fixes the labels inductively: junction face, then T5 faces.
- So every step's row is T4 with odd s or T5 with even s. Canonical (R2) is proved on exactly those rows, by Prop. A +
  input (a) + Lemma B + 6.1-EDGE + (F2) (R15), and that is the instance of (R2) the transfer lemma consumes.
- Step 1 should be read with this explicit: "the transfer at step j uses canonical (R2) on step j's row, which is
  T4-odd or T5-even by DT2(b) applied to F_j".

**A4. (EF-4) at post-Diamond Ford splits (R21's question).**
- (P) needs only the split itself. At a Diamond-centred terminal with A_n a Diamond at a pole, the descent below A_n
  is L24 Lemma 10.4 (proved): the pole descends to a same-sign split of a c = 4 Ford block.
- JC also needs the (EF-4) partners at that split. That split is not a chain terminal: the chain stopped at the Diamond
  Q above it. So 11.21 does not apply. 11.21 (b) covers only the c = 12 centres, i.e. the case of A2 where A_n itself
  is the c = 4 Ford.
- **Status: (EF-4) at post-Diamond c = 4 splits is OPEN as proof.** L24 owns it, building on Lemma 10.4. It is [cert]
  via L21's f1_ef4 (DF words, both partners) to 600. PCHAIN will cite L24's result when it lands.
- A3's (R2) input list also includes (F2) (Prop. A uses it), as in the inputs paragraph above (corrected).

## 7. Addendum after R24 (docs/referee_25.md)

R24's verdict:
- (P-chain) as first written: FAIL in step 5. With F1-F3 (sec. 6 A1/A2 and F3 below): PASS WITH FIX.
- Audit: PASS WITH FIX.
- Item 3: none of (R1-base), even-s T4 (R2) or (B-F, c4 > 0) is consumed, given the fixes.

**F3 (frame of s in 11.21's tables).**
- The s in `annals_ef4_sym.log` (and in the 11.21 (b), (d) listings) is s', the rotation after pulling the instance back
  to Q's canonical frame by a D4 map g.
- For every g in D4, g R g^{-1} = R^{±1}, where R is the rotation by i. So s' ≡ ±s mod 4, and the parity of s is
  preserved.
- So "same-sign exactly at T4 s odd / T5 s even" in those tables is the same parity statement as the chain's s.

**F4 (step 3, termination).** By P1/P2 the source instance of a face of G(Q) is centred on Q or on a parent of Q:
- junction faces: C2;
- T5 faces: C1.

Each step from q_j to Q_j = q_{j+1} passes to a parent circle, of strictly smaller curvature. Curvatures are positive
integers, so the chain terminates.

**Step 4, the missing half (R24).** "No generic piece lies below a Ford or Diamond piece."
- Ford: 10.14 step 2.
- Diamond: D_k's Def. 9.3 pieces are D_{k-1}, the units, and at k = 2 the c = 4 tile (L23 11.15). By induction none is
  generic.

**(EF-4) is not closed by this note (R24 2.2).** Sec. 2's table should not be read as "(EF-4) done". On the JC path:
- (EF-4) tile part at chain terminals: L23 11.21 (a), (b), (d) [proved]; at centres 11.21 (c).
- (EF-4) lattice clause: [proved] by L23 11.24 (R20 PASS). The first version of this line said "hand sketch, not
  claimed", reading 11.21's superseded Status paragraph. Corrected; see sec. 8.
- (EF-4) slope clause: proved given (S-inst) per R20 sec. 15; (S-inst) is closed by SINST (R22 PASS WITH FIX, fixes
  applied). The status of the slope clause is as L23 / R20 state it, not settled here.
- (EF-4) at post-Diamond c = 4 splits: OPEN (sec. 6 A4; L24).

"Off the critical path" in this note refers to (R1-base), the (Ω) closure, (W2_g), ct_predict, (B-F, c4 > 0) and
even-s (R2). It does not mean the (EF-4) clauses or Lemma 10.3 are closed.

**L24 Lemma 10.4 is not yet refereed** (R25 is starting on it). Step 5 and A2/A4 cite it as proved by L24 (z3), pending
that referee.

**Gating (R24 sec. 4).** `pchain_check.py` now exits 1 unless every gate holds. Gates:
- every chain terminal (started = terminal, no UNMATCHED, so also the 40-level cap);
- Ford terminals witnessed in both row kinds;
- every Ford terminal splits;
- every split is same-sign, and the same-sign count equals the Ford-terminal count;
- non-terminal T5 rows witnessed;
- E1 and E2 exits witnessed, every E2 a pole, Y_D always reached;
- no even-s T4 or overlap row, while rows are witnessed;
- A_j always a tower piece;
- Diamond-centred terminals with A_n = the c = 4 Ford are witnessed and all split same-sign.

R24's four mutants, M1 (sign relabel), M2 (parity flip), M3 (annals_succ T4 s + 1) and M4 (no lattice test), applied
with R24's own sed expressions at 600: all four exit 1 with RESULT FAIL, and the unmutated run gives PASS (log
`pchain_check_r25mutants_600.log`). 1500 rerun: RESULT PASS, exit 0.
- Not gated: the pole descent below a Diamond A_n. That is L24 10.4's content and is not traced here.

**Sec. 7, continued (R24's closing check, referee_25 sec. 6).**
- **P4 at mirror Q.** R21 1.6's mirror search leaves out the faces with Q/S members. That is safe only through P4 (ρ's
  distinct mod L_Q, so a match names the successor). The mirror row of the step-2 coverage table and sec. 5 therefore
  also cite P4 at mirror Q (L23 11.11 / 11.20).
- **F1 gate.** The gate added in 40e0d2c (Diamond-centred terminals with A_n = the c = 4 Ford: witnessed, every one
  splits, every split same-sign) is what R24 asks for in 6.1: "their split and signs". It holds at 1500: T4 odd s 128,
  T5 even s 1,584, all same-sign.
- **New gates**, all in `pchain_check.py`, which exits 1 on any failed gate since 4329785:
  - N1-N4, each "all true and witnessed". At 1500: N1-N3 24,816 / 24,816 steps; N4 8,544 / 8,544 strict steps.
  - **Descent below a Diamond A_n.** At every Diamond-centred terminal whose A_n is a Diamond, the rest of A's tower
    below A_n is Diamonds and then a c = 4 Ford block whose two squares lie in two pieces with the same sign label.
    1,760 / 1,760 at 1500. This checks L24 Lemma 10.4's conclusion on the chains' data; it does not prove 10.4.
- **dt2b_coverage gates.** No other class of non-terminal Q occurs, and every one of the 4 classes and 6 faces is
  witnessed. It exits 1 on failure. The full 4 x 6 grid is witnessed at 1500, not at 600, so it is printed as INFO.
  1500: RESULT PASS.
- At K = 300 `pchain_check` FAILs by design: no non-terminal T5 row exists there (R24 noted this), so the "step 2
  exercised" gate cannot be met. Certificates are quoted at 600 and 1500.

## 8. (EF-4) on the JC path: status by terminal kind (read from L23 11.21/11.24, L24 LAP 14.9, SINST)

**Correction to sec. 7.** Sec. 7 called the (EF-4) lattice clause "L23's hand sketch, not claimed". That reading
came from 11.21's "Status" paragraph, which 11.24 (M62) supersedes. 11.24 proves LAT at every chain-terminal kind
(EDIR + LINE + PAIR, or finite with unit C), and R20 (referee_21 sec. 15) gives 11.24 PASS with two wording fixes. R24
read it correctly.

**Is 11.24's LAT the lattice clause JC consumes? Yes.**
- JC 2.27: the partner sits at translation t(S_i) + r_i e_i, and is "lattice-related to S_i (translation in Λ, slope
  difference A v)".
- 11.24: Δcent = r e = ±q_C u_L = ±v_{L0}(C) ∈ Λ_C (EDIR: e is parallel to the line axis, and r = q_C), and
  Δslope = ±a_{L0}(C) = A_C Δcent.
- So "translation in Λ" is LAT and "slope difference A v" is SLOPE, with the same Δcent.
- For a unit C (Diamond- or ROOT4-centred, post-Diamond) Λ_C = Z², so LAT is immediate. SLOPE uses a(P, C) = A_C v(P, C)
  for P a line or unit (REPORT 10.15(1)) in place of Lemma 5.2.

| terminal kind on junction chains | tile part | lattice part (LAT) | slope part (SLOPE) |
|---|---|---|---|
| **Ford, c > 4** (8,352 at 1500) | [proved] 11.21 (a) (`annals_ef4_sym`); R21 PASS WITH FIX (referee_22 sec. 2) | [proved] 11.24 (EDIR + LINE + PAIR; INDEP with the cell step); R20 PASS (referee_21 sec. 15) | [proved given (S-inst)] 11.24 (TWIN = SINST's τ + Lemma 5.2 [cited], [cert] L101); (S-inst): SINST [proved], R22 PASS WITH FIX (fixes applied) |
| **ROOT4, Ford c = 4** (480) | [proved, finite] 11.21 (d) (`annals_ef4_root4`, R21's `r22_ef4_c4ford.py`); R20 / R21 fix items | [proved, finite; unit C, Λ = Z²] 11.24 | [proved given (S-inst)] 11.24: finite exact check 24/24 + J-invariance (10.15(1)); (S-inst) as above |
| **Diamond-centred, A_n = the c = 4 Ford parent** (1,712; 11.21 (b) "Diamond Q") | [proved, finite] 11.21 (b) (`annals_ef4_diam`); R21 PASS WITH FIX (referee_22 sec. 2.6) | [proved, finite; unit C] 11.24 | [proved given (S-inst)] 11.24: finite exact check in Q's a-vectors 24/24 + J-invariance; (S-inst) as above |
| **post-Diamond c = 4 split** (Diamond-centred with A_n a Diamond, descended by L24 10.4; 1,760) | [proved for 2 <= k <= 26]: L24 LAP 14.9 for the Q-copy role and sec. 9 part A for both roles (partner found, unique, at t(S_i) + e_i). For k > 26: [proved given LAP 14.10 (C1)-(C3), both roles (L24 5f646bf + 9f4d1da; R25 PASS, referee_26 sec. 10), and Lemma 10.4 (R25 PASS), on FD-ID (R27)] | [proved: unit C, Λ = Z²] (LAP 14.9 sec. 1: trivial for units) | **[proved for 2 <= k <= 26; for k > 26 proved given LAP 14.10 (R25 PASS) and Lemma 10.4 (R25 PASS), on FD-ID (R27)]**, sec. 9. R28 (referee_29): part A PASS, fixes applied. Not covered by 11.24 or by SINST alone, which stop at the chain terminal; sec. 9 continues along 10.4's descent with τ. |
| **c4 = 0 centre** (216 at 600) | [proved] 11.21 (c) (`annals_ef4_c4z`, 12 sympy cases + 21 cells); R21 PASS WITH FIX | [proved] 11.24 | [proved] 11.24: all pieces are T0's own Def. 9.3 pieces, twin by construction, no (S-inst) needed. VAL 216/216 with hierarchy slopes |

**Summary for JC's (EF-4).**
- Tile and lattice parts: proved at every terminal kind. The post-Diamond tile part is [proved for 2 <= k <= 26; for k > 26 proved given LAP 14.10 (R25 PASS) and Lemma 10.4 (R25 PASS), on FD-ID (R27)].
- Slope part: proved at the chain terminals and the c4 = 0 centre, given (S-inst) (SINST, refereed). At post-Diamond
  c = 4 splits it is [proved for 2 <= k <= 26; for k > 26 proved given LAP 14.10 (R25 PASS) and Lemma 10.4 (R25 PASS), on FD-ID (R27)] (sec. 9; R28 part A PASS).
- Lemma 5.2 (a_i0 = A_C v_i0) is [cited] from Annals with [cert] L101 to 1500; it is used for non-unit C.

## 9. (EF-4) SLOPE at post-Diamond c = 4 splits [proved for 2 <= k <= 26; for k > 26 proved given LAP 14.10 (R25 PASS) and Lemma 10.4 (R25 PASS), on FD-ID (R27)]

Scripts: `postdiam_slope.py K` (part A, the proof check; logs `postdiam_slope_1500.log`, mutants
`postdiam_slope_mutnoconj_1500.log`, `postdiam_slope_mutsign_1500.log`) and `postdiam_chain.py K` (part B, a
certificate on actual pieces; logs `postdiam_chain_1500.log`, mutant `postdiam_chain_mutal_1500.log`). Both exit 1 on
any failed gate.

**Setting.** A post-Diamond split: the chain ends at a Diamond Q = D_k, at the good parity (T4 odd s or T5 even s,
DT2), with a two-square Diamond member U.
- U is a Q copy in 944 of the 1,760 cases at 1500, and the parent D_{k-1} placement in 816. L23 11.25's census
  agrees.
- U is at a pole (DT1). Its tower descends to the c = 4 block, which splits into two same-sign unit pieces S_1, S_2 at
  x.
- The partner P_i is the piece of circle C(S_i) owning s_i', at translation t(S_i) + e_i. It is a member of the
  terminal instance or a Def. 9.3 child of one (LAP 14.9's tile part).
- The SLOPE clause: slope(P_i) - slope(S_i) = A_C(e_i), with C = C(S_i) a unit circle.

**Inputs consumed.**
- SINST H_n at the terminal: the actual members' slope differences are τ of the instance offsets. SINST secs. 0-4
  cover it: the induction runs to the terminal instance, Diamond-centred included, and `sinst_check` verifies SI at
  every terminal row.
- Lemma T (SINST sec. 1): every Def. 9.3 slope offset is τ of its position offset.
- The identity of P_i and of the tower below U: taken from the real tiles for each k <= 26 (part A recomputes them, both
  roles). For k > 26: LAP 14.10 (C1), (C2), (C3), both roles (L24 5f646bf + 9f4d1da; R25 PASS, referee_26 sec. 10), and
  Lemma 10.4 (R25 PASS) on its footing: the Diamond piece model and LAP 8.5 FD-ID (R27). LAP 14.9 is not cited for
  k > 26 (R28 F2).
- Nothing else. Lemma 5.2 and 10.15(1) are not used: the identity is checked exactly, not reduced to a pair-vector
  law.

**Proof for each k (part A, exact).**
1. A formal forest: annals_odo's successor rule applied to formal vectors, i.e. Q(i)-combinations of the root symbols
   V21, V32. Its numeric part equals annals_odo on all 4,024 circles to 1500 (gate), and τ(formal v) equals
   annals_odo's a-vector on every Diamond and c = 4 quadruple (gate; this is Lemma T on the data).
2. For each Diamond D_k (k = 2..26, both chains) and each touching T4/T5 instance at the good parity with a two-square
   Diamond member U, of either role: descend U's tower on the real tiles to the split, and find each partner.
   F = cent(P_i) - cent(S_i) as a formal combination is the sum of the instance offset and the Def. 9.3 offsets
   along both paths.
3. By SINST H_n and Lemma T, slope(P_i) - slope(S_i) = τ(F), evaluated at the root a-vectors. This holds exactly
   because every summand of F is a formal offset whose twin is the corresponding slope offset (the Corollary of SINST
   sec. 1).
4. Check numerically (exact rationals) that F evaluates to e_i and that τ(F) = A_C(e_i): **1,176 / 1,176**. That is
   600 with U a Q copy (k = 2..26) and 576 with U the parent D_{k-1} (k = 3..26), both partners, all 12 patterns per
   (k, role).

   For each such k this is a proof of the SLOPE clause, given the inputs above.

**All k (structural, given L24's case constancy).**
- **The chain step is rotation 0, by induction (R28 F3).** In annals_odo the child of D_m's quadruple that reflects
  P[0](D_m) is produced by rotation 0. P[0](D_m) = D_{m-1} is the generator, and D_{m+1} reflects it, so
  P[0](D_{m+1}) = D_m and the induction continues. So D_{m+1} = M D_m with M = I + N and N v = (-i v32, 0, i v32).
  Then N^2 = 0 algebraically, because the middle entry of N v is 0. Hence D_k = D_2 + (k - 2) N D_2 is affine in k. The
  gates ("rotation 0 everywhere", "D_{k+1} - 2 D_k + D_{k-1} = 0", 46 chain triples) stay as checks.
- **v32 is constant along the chain** (M leaves v32 unchanged). So DC2's D_lo / D_hi, which sit at ∓(v32 - i v32)/2 from
  the parent's centroid, has a fixed Def. 9.3 label at every level (R28 F2).
- Per pattern key (chain, kind, s, role of U, label of S_i), for k = 2..26 (gates):
  - the Def. 9.3 label taken at every Diamond level of the descent is the same;
  - C(S_i) and e_i are the same;
  - F's formal coefficients are an exact quadratic in k (Lagrange through 3 values, checked at all values).
- What the all-k step needs, per pattern (R28 sec. 3.3):
  - (a) the instance has x(k) as its unique common vertex and U owns the same two squares: LAP 14.10 (C1), (C2), z3
    for all k >= 3, both roles.
  - (b) the Diamond-level descent label is the same at every level: Lemma 10.4 DC2 plus the v32 sentence above.
  - (c) the D_2 -> c = 4 label, S_i's label, C(S_i) and e_i: fixed by (a) and (b).
  - (d) the partner's member and label: follows by affinity. Once (a)-(c) fix the case, "position = t(S_i) + e_i" is
    an equality of affine functions of k, true at >= 2 values. So 14.10's "partner constant" record is not an input.
- Given these, F is a sum of affine-in-m Def. 9.3 offsets over the k - 2 Diamond levels plus affine terms. So F is
  quadratic in k, and τ(F) evaluated at the root a-vectors is a quadratic polynomial in k.
- It equals the constant A_C(e_i) at 25 (or 24) values of k, so it equals it for all k.
- **Label: [proved for 2 <= k <= 26; for k > 26 proved given LAP 14.10 (R25 PASS) and Lemma 10.4 (R25 PASS), on FD-ID (R27)].** No data beyond k = 26 is used here. R28's own τ-free check passes to c = 3280 (referee_29),
  as corroboration.

**Part B, a certificate on actual pieces [cert to 1500].**
- On the real junction chains, `postdiam_chain.py` tracks the three members as actual pieces (sinst_check's trace)
  and descends U's actual tower with actual slopes S(C) + Σ al.
- All 1,760 post-Diamond splits (U a Q copy 944, parent 816) split into two pieces. All 3,520 partners are unique and
  satisfy slope(P) - slope(S) = A_C(e) exactly.
- This check does not use τ, so it is independent of part A's formalism.

**Gates added after R28 (referee_29 sec. 5, N1-N6).**
- N1: for every Def. 9.3 child, the numeric part of the formal offset equals the actual doubled-centroid offset.
- N2: no T4 instance is skipped. The 300 skipped good-parity T5 instances (no common vertex at all) are counted.
- N3: no good-parity descent ends without a two-piece split.
- N4: witness counts for the N^2 gate (46 chain triples) and for the bottom-split gate (588).
- N5 (part B): Diamond-centred terminals = 1,760 post-Diamond splits + 1,712 with U the c = 4 Ford parent = 3,472.
- N6: the docstring now says "either role".
- 1500: RESULT PASS for both scripts. R28's five mutants (A-dropform, A-otherC, A-halfstep, B-dropchild, B-otherC) are
  killed (referee_29 sec. 5).

**Mutants (all FAIL, exit 1).**
- `--mut-noconj`, τ without conjugation: 882 of 1,176 fail.
- `--mut-sign`, comparing with A_C(-e): 882 fail. The 294 that survive have A_C(e) = 0, a unit circle with e in its
  kernel.
- `--mut-al` (part B), the descent without the Def. 9.3 slope shift: 3,080 of 3,520 fail.

**A finding for L24 / R25** (found independently by R25 as E4, docs/referee_26.md sec. 7.4; L24 has since extended LAP
14.10 to both roles). LAP 14.9 sec. 2 enumerates instances "whose two-square member is a Q copy". In 816 of the
1,760 post-Diamond splits at 1500, U is instead the parent D_{k-1} placement (L23 11.25: 176 T4 + 640 T5). LAP 14.9's
chain check (`ef4chain`) covers all 1,760, but its pattern-table proof may not cover the parent role. Part A here
covers both roles for the tile identity (partner found, unique, at t(S_i) + e_i, at every k = 3..26) as well as for
SLOPE. So for k <= 26 part A supplies the parent-role tile identity.

**Status in sec. 8's table.** The post-Diamond SLOPE cell is [proved for 2 <= k <= 26; for k > 26 proved given LAP 14.10 (R25 PASS) and Lemma 10.4 (R25 PASS), on FD-ID (R27)]. R28 (referee_29): part A PASS; F1-F5 and N1-N6
applied; R28 is confirming the k > 26 label in an addendum.
