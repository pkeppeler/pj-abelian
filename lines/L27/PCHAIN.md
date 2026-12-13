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
- Canonical (R2) on T4 odd-s / T5 even-s rows: Prop. A + input (a) + Lemma B + 6.1-EDGE (L23; R15 PASS).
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
