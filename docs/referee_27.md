# Referee 27 (session R26): L21 JC 2.52, the consolidated (JC) [PROOFMAP N20]

Object: `lines/L21/JC.md` sec. 2.52 (cf97623), with the CEN fixes of b0a6aa9 (sec. 2.53). Read at b56a39e on
`claude/referee-26`. Brief: `docs/lines.md` "R26". Scripts and logs: `analysis/referee_27/`.

Reading order. Secs. 1-2 below were written from JC 2.52-2.53, JC 2.1-2.2, 2.11-2.12, 2.16, 2.27, LAP 1, 8.7-8.8,
10-10.4, 14.9, PCHAIN (all), L23 REPORT 11.21 and 11.24, PROOFMAP, and the verdict sections of referee_21 to
referee_26. I did not open L21's NOTES.md or any L21 self-audit before secs. 1-2 were committed (first commit of
this file).

## 0. Verdicts

| claim | verdict |
|---|---|
| 1. Statement vs consumers (LAP 8.8, LAP Thm 10.3 / N14, PROOFMAP N20; scope) | **PASS WITH FIX** (F1, F2) |
| 2.1 Proof step (1), reduction to (E) | **PASS WITH FIX** (F3, wording) |
| 2.2 Proof step (2), the split is a same-sign Ford seam end | **PASS WITH FIX** (F4, labels) |
| 2.3 Proof step (3), (E) from (EF-4) | **PASS WITH FIX** (F5): the L steps are not what closes (E); tile + LAT + SLOPE are |
| 3. Input table: statements match sources; scope respected | **PASS WITH FIX** (F6: four stale or wrong status/referee labels; F5's N24 / Lemma 5.2 rows) |
| 4. "One open input" | **PASS WITH FIX** (F7): it is the only unproved input, but its tile part is now claimed proved (L24 76452fd, unrefereed), so the open item is the post-Diamond **slope** clause; the unrefereed list is incomplete |
| 5.1 Reruns from a clean archive | **PASS**: all 10 runs byte-identical, exit 0 |
| 8.1 Does 2.52 lean on LAP Thm 10.3 or on (P)? | **No** (PASS); stale cross-references in 2.26 / 2.34 (F9) |
| 8.2 LAP Thm 10.1 step 1 and the sec. 8.7 N <= 1 argument, as inputs | **PASS** (given Lemma 4.1 layout and FD-ID, cited); one wording fix (F10) |
| 8.3 Post-Diamond scope (A_n = D_{k-1} class) | **PASS WITH FIX** (F7 revised) |
| 5.2 Gating | **FAIL for `f1_ef4.py`, `jc_check.py`, `ef_sym.py` as gated certificates** (F8); PASS for `trace_rows.py`, `c4z3.py`, `c4z_derive.py`, `c4z_layout.py` |

**Net status of (JC) after the merge of 551dc9c / aec8c67 (sec. 8 supersedes the b56a39e reading below where they
differ).** [proved] given the table. Every input is now proved; the post-Diamond slope clause has two proofs (L27 PCHAIN
sec. 9, under R28; L23 11.27, given FD-ID, no referee), and the post-Diamond tile part (both member classes) is R25
PASS. Unrefereed on the path: the post-Diamond SLOPE proofs, FD-ID (R27), LAP Theorem 10.1 step 1 (refereed here, sec.
8.2: PASS) and (JC) itself (this report). JC 2.52 takes the repaired route to (N1) (sec. 8.1).

**Net status of (JC) at b56a39e (as first written).** [proved] given the table, except one unproved input: the (EF-4) slope clause at
post-Diamond c = 4 splits. Unrefereed on the path: L24 LAP 14.9 (post-Diamond tile part), FD-ID (L23 11.26; it enters
through Lemma 10.4), and (JC) itself before this report. Lemma 10.4 is refereed (PASS WITH FIX), but its fixes are not
yet in LAP. None of my findings breaks a step; every fix is wording, a label, a citation or gating.

## 1. Statement vs consumers

### 1.1 Who consumes (JC)

- **LAP 8.8, Theorem (LB at junctions and the c4 = 0 centre)** [N4]. It uses: some P strictly below A with
  x, x - e ∈ T(P), y ∉ T(P), and Q ∋ x, y with G_P = G_Q. The telescope then runs over the nested chain
  A ⊃ ... ⊃ P. JC 2.52's Claim is word for word this statement, with A, y, e as in LAP 8.7. **Matches.**
- **L26 DF-N** [N13] uses "only the statement of JC" (PROOFMAP N13 note). Same statement. **Matches.**
- **LAP Theorem 10.3 / (N1)** [N14] does not consume (JC). It consumes (P) and (B) and outputs (FS): the unique
  split on A's tower is a same-sign Ford seam end. JC 2.52's step (2) proves exactly (FS) at every JC point, by a
  different route (PCHAIN + CEN). It does not go through Theorem 10.3. That matters:
  - Theorem 10.3 as written assumes L21's Ω-form (P) and a base (B) with three A-type clauses. Its "A Ford at a
    junction" clause is (B-F, c4 > 0), which is open and which PCHAIN declares not needed.
  - PROOFMAP N14 still cites "LAP 10.4 Thm 10.3 ((P) + (B) ⟹ (FS))" with inputs N21, N22. Read literally, N14 then
    inherits (B-F, c4 > 0) through Theorem 10.3's hypothesis. The fix in N22 ("junction A types: covered by N21's
    chain") says the right thing, but no written statement says "(P-chain) + CEN ⟹ (FS)". JC 2.52 step (2) is that
    statement, and it is not stated as a result.

**F1.** State step (2)'s conclusion as a numbered corollary of 2.52: "(FS) at every junction and at the c4 = 0
centre (for each of T1±): the deepest piece A' on A's tower owning both of A's squares is Ford and x is a same-sign
seam end of A'. Hence N_{A→P} = 1 (LAP Thm 10.1 step 1)." Then PROOFMAP N14 can cite it in place of Theorem 10.3,
and Theorem 10.3's (B) junction clauses drop out of the tree. (A LAP-side note under Theorem 10.3 saying the same
would close it from the other end.)

### 1.2 The Setting, Points and Data

| item | JC 2.52 | consumer / source | verdict |
|---|---|---|---|
| generic C0 | three nonzero parents, at most one unit | LAP 8.8 "generic tile"; `l24common.build_all`: FD iff a line parent or >= 2 unit parents | PASS |
| both stored orders | "Both stored orders are included" | the inputs: DT2(b) mirror (R21 1.6), CEN (R22 10.4), 11.20 (R20) | PASS (sec. 3 checks each) |
| junction | x a vertex of T0, four squares in T0, owned by 3 distinct level-1 subtiles | LAP 8.7 "k = 3"; PCHAIN Thm "level-1 junction ... equivalently ρ of one of the four junction faces, P4" | PASS WITH FIX (F2) |
| centre | cent T0 when c4 = 0, A = each of T1± | LAP 8.7 "one of the two"; LAP Thm 10.3 (B) "for each of its two A's"; CEN | PASS (JC proves the stronger "each") |
| A, y, e | A owns two squares at x; y ∉ T(A) a neighbour | LAP 8.7 "y across the seam between the other two" | PASS; y is unique (below) |
| unit-parent count | at most one (C0); chain Q's: 0 or 1 by PCHAIN step 2 coverage | DT2(b), P1/P2/P4 (11.20), CEN (q2 = 1 allowed) | PASS |

**F2 (the "Equivalently").** JC 2.52 asserts "x is a junction ⟺ x = ρ of one of the four junction faces (P4)" with no
argument. Two things are implicit: that no junction has a square in an overlap of two level-1 subtiles (else "owned
by three distinct subtiles" is ill-posed there), and that the four ρ's are exactly the four such points. Cite P2/P4
(L23 11.7, 11.20) for the ρ side, and state that the definition by ownership agrees with LAP's k = 3. My check,
`r27_junction_scope.py` (sec. 5), finds on real tiles to c <= 300 (288 circles; 600 reported in sec. 5): exactly 4 junctions per generic circle, no
ownership-ambiguous junction, junctions = LAP's k = 3 points, and at every junction and centre A's two squares are
edge-adjacent with exactly one exit y. All four (order, unit-parent) classes are witnessed. Gated, with a mutant.
This is [cert]; the proof is P4 plus the touching-triple picture, which L21 should cite rather than leave implicit.

**y and e.** If A owns two edge-adjacent squares at x, the three neighbours of x other than y are corners of A's
squares, so y is unique and both squares have x - e as a corner. If A's two squares were diagonal, no y would exist.
The data exclude that (above), and c4z3 BF proves "vertically stacked" in the c4 = 0 family. Nothing more is needed,
but one sentence in 2.52 would make the uniqueness of y explicit (it is used in step (1): "x - e is a corner of s_i").

## 2. The proof, step by step

### 2.1 Step (1): reduction to (E) [PASS WITH FIX]

What the step must do: from "the split children P_i of A' have actual Lemma 0 translates Q_i ∋ s_i + e" produce
(JC)'s P and Q.

- *A' exists and has two children through x.* Units own one square, so the tower stops. At the split, each of s_1,
  s_2 must lie in exactly one child. That needs "no overlap square at x". At a Ford A' it holds because x ∈ ∂A'
  (y ∉ T(A) ⊇ T(A')) and the overlaps E1 ∩ E2, E3 ∩ E4 lie in [1, q-1]^2 (LAP 8.7, N <= 1 paragraph). At the
  centre it is CEN's uniqueness clause (2.53). Since A' is Ford by step (2), this is enough. Not said in step (1).
- *(E) ⟹ (JC).* P = P_i, Q = Q_i.
  - x, x - e ∈ T(P_i): corners of s_i (uses y unique, sec. 1.2). Correct.
  - x, y ∈ T(Q_i): corners of s_i + e. Correct.
  - y ∉ T(P_i) ⊆ T(A). Correct (vertex footprints nest).
  - P_i strictly below A: P_i is a child of A', and A' is A or below. Correct.
  - G_{P_i} = G_{Q_i} by Lemma 0. Lemma 0's hypotheses are: same circle; T(P) ∩ T(P') ≠ ∅ (here x); and either
    (c' > 1) centroids differ by ±v_{j0}(C') and slopes by ±a_{j0}(C'), same sign, or (c' = 1) slope difference
    A_{C'}·v. Step (1) packs these into the phrase "the Lemma 0 translate". They are supplied by step (3), not by (E)
    as worded ("the Lemma 0 translate ... is an actual piece" presupposes the slope).
- *"On A's tower".* P_i owns only s_i, so it is not on A's tower in LAP 10's sense (pieces owning both squares). It is
  one level below the tower in the nested chain of pieces containing x. LAP 8.8's telescope only needs the nested
  chain A ⊃ ... ⊃ A' ⊃ P_i with T^l owning at most two squares at x, so the conclusion is what LAP 8.8 uses. Wording
  only.
- *At the centre one i suffices.* The Claim needs one P per (A, y). Correct.

**F3.** In step (1): (a) define "the Lemma 0 translate of P_i" as the piece of circle C(P_i) whose centroid and slope
differ from P_i's by ±(v_{L0}, a_{L0}) (c > 1) or by (v, A v) (unit), and say that step (3) supplies this; (b) add
"P_1 ≠ P_2, each s_i in exactly one child (no overlap square at x ∈ ∂A'; LAP 8.7, CEN uniqueness)"; (c) say "P below
A in the nested chain at x" instead of "on A's tower" for P.

### 2.2 Step (2): the split is a same-sign Ford seam end [PASS WITH FIX]

- *Junctions.* (P-chain) as corrected in PCHAIN secs. 6-7 gives (G'), (D'), (F'), with the three terminal cases of A2:
  Q_n Ford (any c) and A_n Ford: same-sign split (11.21 (a), (d)); Q_n Diamond and A_n the c = 4 Ford parent:
  same-sign split (11.21 (b)); Q_n Diamond and A_n Diamond: pole (DT1), then L24 Lemma 10.4. JC 2.52 lists all three.
  The case split is exhaustive: at a Diamond Q the members are two units and a Q copy or Q's Ford/Diamond parent, and
  A_n owns two squares, so it is not a unit. **Correct.**
- *Is A' (step (1)) the split (P-chain) locates?* Yes: (F') says A_n's two squares lie in two pieces, and nothing above
  A_n splits; so A_n is the deepest piece owning both, i.e. A' = A_n (post-Diamond: A' = the c = 4 block). **Correct.**
- *Scope.* R24 (referee_25 step 1) confirms (P-chain)'s scope is generic X, mirror and one unit parent. JC's setting
  is the same. **Correct.**
- *Rows.* "Every chain step is a T4 row with odd s or a T5 row with even s (DT2(b))." Correct as cited (PCHAIN step 2
  and A3; R21 referee_22 sec. 6 B).
- *Centre.* CEN: at x = cent T0, each of T1± owns a vertical pair, each square in exactly one E-block, the pair
  same-sign; split at A itself. R22 (referee_23 sec. 10) PASS WITH FIX, fixes applied (2.53). **Correct.**
- *Labels inside step (2)'s inputs.* L24 Lemma 10.4 is cited as "[proved, machine] | R25 refereeing". R25's report
  (docs/referee_26.md, 6290faa) exists: PASS WITH FIX (F1-F6), net status "proved given the cited Diamond piece model
  (Annals 4.5/4.6) and LAP 8.5's G_{D_lo} = g_{k-1} + FD-ID + ρ/shift transfer ([cited] + [cert])". L24's LAP still
  says "[machine-proved]" (F1-F5 not applied at b56a39e). DT1 (W2 10.15) is "[proved for k >= 3 given AFF, SHAPE,
  SPLIT]" with SPLIT = Lemma 10.4 (referee_21 sec. 12a), not bare [proved].

**F4.** Relabel in 2.52's table: Lemma 10.4 → "[proved given Annals 4.5/4.6, LAP 8.5 transfer and FD-ID (L23 11.26)];
R25 PASS WITH FIX (referee_26), F1-F5 pending in LAP". DT1 → "[proved given AFF (L23 10.12), SHAPE (9.7), SPLIT
(L24 10.4)]". Add FD-ID (N8; L23 11.26, R27 refereeing) to "Unrefereed inputs", since Lemma 10.4's nesting step uses it.

### 2.3 Step (3): (E) from (EF-4) [PASS WITH FIX]

What has to be shown: at A' with split children S_i = P_i, there is an actual piece Q_i of circle C(S_i), owning
s_i + e, Lemma-0-related to S_i.

- *Tile part* (11.21 (a)-(d); 14.9 post-Diamond): the piece of circle C(S_i) at translation t(S_i) + r_i e_i is
  actual and owns s_i'. Here s_i' (the outside square at x edge-adjacent to s_i) is s_i + e: s_i's other
  edge-neighbour at x is A's other square. So e_i = e for both i, and the tile part gives Q_i ∋ s_i + e.
- *LAT* (11.24): r_i e_i = ±v_{L0}(C) ∈ Λ_C (Ford C), or any integer vector (unit C, Λ = Z²).
- *SLOPE* (11.24, given SINST; at the centre outright): slope difference ±a_{L0}(C) = A_C r_i e_i, the same sign.
- These three are exactly Lemma 0's hypotheses (c' > 1: left-lattice adjacency via the line slot j; c' = 1: the R12
  F1 clause), with x ∈ T(S_i) ∩ T(Q_i). So Lemma 0 applies and (E) holds. **This closes step (3) without the L
  steps.**
- *The L steps [N24]* (JC 2.16) are identities between L23's figure pieces R_i^t and T_i^∓ in the engine. They do not
  by themselves say anything about the actual partner's hierarchy slope: right-lattice translates carry no hierarchy
  slope (L23 11.22, R20 PASS). So they cannot replace SLOPE, and given SLOPE they are not needed. 11.24's proof of
  LAT/SLOPE does not cite JC 2.16 either (TWIN, LINE, PAIR, EDIR, INDEP). In JC 2.52, N24 is therefore a
  corroborating identification, not a logical input. Its caveat ("at Ford A' given L23 9.6") is then off the path.
- *Centre.* One partner per split child pair (the T2± child; 11.21 (c), R21 PASS). SLOPE there needs no (S-inst)
  (R20 referee_21 sec. 15). Step (1) needs one i. **Correct.**
- *Which (EF-4) row covers which split.* Ford c > 4: (a); ROOT4: (d); Diamond-centred with A_n the c = 4 Ford parent:
  (b); post-Diamond c = 4: LAP 14.9 (open as a referee'd input, sec. 4); centre: (c). Exhaustive by sec. 2.2.

**F5.** Rewrite step (3) as: "(EF-4) tile part gives an actual piece Q_i of circle C(S_i) owning s_i + e at centroid
S_i + r_i e; LAT and SLOPE give (Δcent, Δslope) = ±(v_{L0}(C), a_{L0}(C)) (unit C: Δslope = A_C Δcent); x lies in both;
so Lemma 0 applies." Move N24 to a remark ("the partner is L23's figure piece R_i^t, an L step via the line; JC 2.16")
and out of the input table's proof rows, or keep it labelled "corroboration, not used". Add Lemma 5.2 [cited, cert
L101] to the table as an input of SLOPE (11.24 uses it for non-unit C).

## 3. The input table

For each row: does the statement as cited match its source, does the label match the cited referee report, and is it
used only within its proved scope. PCHAIN, CEN, DT2(b) and SINST are treated as cited inputs (not re-refereed).

| input (JC 2.52 row) | statement vs source | label vs report | scope as used | verdict |
|---|---|---|---|---|
| Lemma 0 [N25] | matches LAP 1 (incl. the unit clause, R12 F1) | R12 PASS WITH FIXES: matches PROOFMAP N25 | used for c' > 1 via ±(v_{L0}, a_{L0}) and for units via a = A v; both clauses exist | PASS |
| (P) at junctions [N21], PCHAIN 1, 6, 7 | (G'), (D'), (F') with A1-A4, F3, F4: matches | R24 final PASS at 4329785 (referee_25 sec. 8), "given cited inputs". Table says "PASS WITH FIX (fixes applied)": same thing, older wording | generic X, Annals/mirror, <= 1 unit: R24 step 1 | PASS (NIT: cite referee_25 sec. 8's final PASS) |
| canonical (R2) on T5 / odd-s T4 | matches L23 11.18 / M51-M56 | "(F2): R16, not independently checked" is **wrong**: R15 sec. 10 checked (F2) and passed it (referee_15 lines 653-675; PROOFMAP N29 says so) | rows fixed by DT2(b) | PASS WITH FIX (F6a) |
| DT2(b) | matches W2 10.16 | R21 referee_22 sec. 1.0: C3, C4, C7 PASS WITH FIX, applied (W2 status row) | non-terminal Q only, which are generic: inside R21's "every generic Q, Annals or mirror, <= 1 unit" | PASS (NIT: say PASS WITH FIX, applied) |
| no even-s T4 step on any chain | JC 2.50 B / PCHAIN step 2 | R21 referee_22 sec. 6: B PASS, [proved] | junction chains only | PASS |
| transfer lemma | W2 10.12, given canonical (R2) on the step's row (PCHAIN A3) | R20 referee_21 sec. 10 PASS WITH FIX: matches | rows T4 odd / T5 even | PASS |
| DT1 | W2 10.15 | R20 referee_21 sec. 12a PASS, but R20's status is "[proved for k >= 3 given AFF, SHAPE, SPLIT]", SPLIT cited to L24 10.4 | Diamond terminals | PASS WITH FIX (F4: carry the "given") |
| CLAIM P / parity, 11.21 (a), (d), (b) | matches | R21 PASS WITH FIX (applied); (d) is M63, endorsed in referee_21 sec. 15 | (a) c > 4, (d) c = 4, (b) the two c = 12 Diamonds: JC cites all three, so no ⚠SCOPE gap | PASS |
| Diamond pole descent, L24 10.4 | matches (DC1-DC3) | **stale**: "[proved, machine] / R25 refereeing". R25 = referee_26: PASS WITH FIX, net "proved given Annals 4.5/4.6, LAP 8.5's G_{D_lo} = g_{k-1} + FD-ID + ρ/shift transfer"; F1-F5 not applied in LAP at b56a39e | split only, not (EF-4) (R25 F3): JC uses it for the split only | PASS WITH FIX (F4) |
| P1/P2/P4 at Annals, mirror, one-unit Q | matches 11.5, 11.7, 11.11, 11.20 | **stale**: "11.20: R20 refereeing". R20 = referee_21: PASS WITH FIX (φ with M; ROOT4 IH case), applied M63 (PROOFMAP N26-N28) | as cited | PASS WITH FIX (F6b) |
| Lemma 7.3 T4/T5 at Q | "induction hypothesis" | — | it is N30 (Thm 7.4 joint induction on c0, P given N31-N33), proved on its own, not the 10.3 induction | PASS (NIT: cite N30, so it does not read as 10.3's IH) |
| base (B), centre: CEN [N22] | matches 2.41-2.42, 2.53 | R22 referee_23 sec. 10 PASS WITH FIX, applied (2.53): matches | all q, Annals/mirror, <= 1 unit (R22 10.4) | PASS |
| (EF-4) tile part | 11.21 (a)-(d): matches | R21 PASS WITH FIX (applied) | Ford c > 4, ROOT4, c = 12 Diamond, centre (one partner per split): all as used | PASS |
| (EF-4) LAT, SLOPE | 11.24; SINST | R20 referee_21 sec. 15 PASS with FIX 1 (applied M66); SINST R22 PASS WITH FIX, fixes CLOSED (referee_23 l. 244) | SLOPE at Ford/Diamond/ROOT4 given SINST; centre outright; **not** at post-Diamond splits (SINST stops at the terminal): JC marks that open | PASS; add Lemma 5.2 [cited, cert L101] (F5) |
| (EF-4) at post-Diamond c = 4 splits | PCHAIN 6 A4 | stale since 2f56c83 / 1b0eedf / 76452fd: LAP 14.9 now claims the tile part [proved all k >= 2] and LAT (units); slope open | — | PASS WITH FIX (F7) |
| L steps [N24] | matches JC 2.16 | 9.6: R18 PASS WITH FIX: matches | not needed (sec. 2.3) | PASS; move out of the proof rows (F5) |

**Data lines.** All four agree with the committed logs: `jc_check_300.log` (1152 / 104), `f1_ef4_300.log` and
`f1_ef4_600.log` (1152 + 104; 3360 + 216, centre exactly one partner, 108 / 108), `trace_rows_1500.log` (12,304
starts, gated PASS), L27 `pchain_check_1500.log` (RESULT PASS, descent gate 1,760).

**"Not used" list.** Agrees with PCHAIN sec. 2 and R24 item 3. Nothing in steps (1)-(3) reads (R1), (R1-base), (Ω),
(W2_g), ct_predict, (B-F, c4 > 0) or even-s (R2). One caveat: the certificate `f1_ef4.py` is built on the old
Ω / ct_predict engine (f1_omega2), not on the chain. That is fine for a certificate (it checks the partner against
the real C0 hierarchy), but it means `f1_ef4.py` is not a check of PCHAIN's route; `pchain_check.py` and L24's
`ef4chain.py` are.

**F6.** (a) (F2) row: "R15 sec. 10 PASS" (not "not independently checked"). (b) P1/P2/P4 row: "11.20: R20 PASS WITH
FIX (referee_21), applied M63"; remove 11.20 from "Unrefereed inputs". (c) NITs: PCHAIN row cite referee_25 sec. 8
final PASS; DT2(b) row "PASS WITH FIX, applied"; Lemma 7.3 row cite N30.

## 4. Open inputs

**Is "(EF-4) at post-Diamond c = 4 splits" the only open input?** As a mathematical gap, yes. Going row by row
through sec. 3, every other input is proved or cited, and each is used inside its proved scope. But the row's
content has changed, and the list of unrefereed inputs is incomplete.

*What L24 now claims (LAP 14.9, 76452fd).*
- Tile part: [proved for all k >= 2]. k = 2 by exhaustive enumeration; k >= 3 by `ef4lift.py` (z3 over k, 12 patterns:
  ownership at x(k), unique common vertex). Inputs: AFF (L23 10.12), Def. 7.1/9.3, SHAPE (L23 9.7, re-gated 52/52),
  Lemma 10.4, L23 11.22 (members actual), DT2(b)/DT1. **Unrefereed** (R25's task 2 is waiting for it).
- LAT: trivial, the S_i and partners are units (Λ = Z²).
- SLOPE: **open**, "not claimed" (LAP 14.9 sec. 1; PCHAIN sec. 8 table).

*Why the slope clause cannot be dropped.* S_i and Q_i are units, so Lemma 0 applies only through its unit clause:
slope difference = A_{C(S_i)}·e (R12 F1). Without it G_{S_i} and G_{Q_i} may differ by a non-constant affine function,
and dev(P) = 0 in LAP 8.8 fails. The L steps do not help (sec. 2.3).

*What is still needed, exactly.*
- **(SLOPE-PD).** At every post-Diamond c = 4 split on a junction chain (terminal Q = D_k, k >= 2; A_n a Diamond copy
  at a pole; Lemma 10.4's descent to the c = 4 block T_1 with unit children S_1, S_2), for each i:
  α(Q_i) - α(S_i) = A_{C(S_i)} e, with α the **hierarchy** slope (the Def. 9.3 slope offsets summed along the piece's
  label path from T0), Q_i the 14.9 partner (a unit member of the terminal instance, or a level-1 unit piece of the
  other Q copy), and C(S_i) the common unit circle.
- A route, as PCHAIN sec. 8 suggests: (S-inst) gives the members' actual slopes at the terminal; extend it down 10.4's
  descent (pole to pole through D_{m-1} pieces, Def. 9.3 slope offsets ±(a + ia)/2 of each D_m; τ maps these as SINST's
  Lemma T does), so that S_i's slope is a fixed Q(i)-combination of Q's a-vectors; then the 12-pattern identity in
  Q's (v, a) at k = 2 and, by AFF for a along the Diamond chain, for all k (same two-point lift as `ef4lift.py`).
- Plus a referee for LAP 14.9's tile part (including `ef4lift.py`'s claim that the 12 patterns exhaust the
  instances at every k, not only k <= 26: the pattern list is (slot, s) data and should be k-independent by
  construction, but that should be said).

*Certificate for (SLOPE-PD) as it stands.* `f1_ef4.py` checks Lemma-0 relatedness with **hierarchy slopes**
(`lattice_rel` on full_world's `al`) at every split it reaches. Its 600 log has 512 junction base states whose tower
word contains D (post-Diamond splits), all PASS. L24's `ef4chain.py` (1,760 at 1500) checks the tile part only. So
the post-Diamond slope clause is [cert to 600] (512 splits), no further. (I started an f1_ef4 run at 1500 and stopped it after the merge:
L27 and L23 now certify this clause at 1500, sec. 8.4.)

*Unrefereed inputs on the path, complete list.*
- LAP 14.9 tile part (above);
- FD-ID (L23 11.26, N8; R27 refereeing): Lemma 10.4's nesting step uses G_{D_lo} = g_{k-1} and FD-ID (R25 F4 ii);
- (JC) as a whole: this report.
Lemma 10.4 and 11.20 should leave the list (refereed), with 10.4 marked "fixes F1-F5 pending in LAP".

**F7.** Replace the post-Diamond row by three: tile [proved all k >= 2, LAP 14.9 (76452fd); R25 pending]; LAT [proved,
units]; SLOPE **OPEN** (L27), [cert to 600, f1_ef4, 512 splits]. Change "Status of (JC)" to "[proved] given the table,
except the slope clause at post-Diamond c = 4 splits", and the unrefereed list as above.

## 5. Scripts

### 5.1 Reruns [PASS]

Clean copy: `git archive HEAD | tar -x` of b56a39e into the scratchpad. Each script ran from there with
`python3 -B`, without `--log`; z3 5.5.0, sympy 1.14.0. Outputs in `analysis/referee_27/reruns/`, summary and timings in
`reruns/DIFF_SUMMARY.txt`, driver `r27_rerun_all.sh`.

| script (as cited by 2.52 / 2.41-2.42 / 2.16) | run | vs committed log | exit |
|---|---|---|---|
| `c4z3.py` | — | IDENTICAL | 0 |
| `c4z_derive.py` | — | IDENTICAL | 0 |
| `c4z_layout.py` | 600 | IDENTICAL | 0 |
| `ef_sym.py` | — | IDENTICAL | 0 |
| `jc_check.py` | 300 | IDENTICAL | 0 |
| `f1_ef4.py` | 300, 600 | IDENTICAL, IDENTICAL | 0, 0 |
| `trace_rows.py` | 300, 600, 1500 | IDENTICAL x 3 | 0 |

Not rerun: L27 `pchain_check.py` (L27's script; R24 reran it byte-identical at 1500 and gated it, referee_25 secs. 4,
8).

### 5.2 Gating and mutants

Mutants: `r27_mutants.py` (one exact replacement each, applied to a copy in a clean tree, run without `--log`), log
`r27_mutants.log`. Each mutant encodes a wrong statement the script is supposed to rule out.

| mutant | script | wrong statement | exit | RESULT | killed? |
|---|---|---|---|---|---|
| MJ1 | jc_check 300 | P must contain y | 1 | FAIL (1256 no chain) | yes |
| MJ2 | jc_check 300 | "same chain" against a wrong extension | 1 | FAIL (1204) | yes |
| MJ3 | jc_check 300 | no junction checked (vacuity) | **0** | **PASS** | **no** |
| ME1 | f1_ef4 300 | partner at S_i - r e | **0** | FAIL | only by text |
| ME2 | f1_ef4 300 | slope difference -A v | **0** | FAIL | only by text |
| ME3 | f1_ef4 300 | partner at S_i + e (unit step) | **0** | FAIL | only by text |
| ME4 | f1_ef4 300 | no base state checked (vacuity) | **0** | **PASS** | **no** |
| MT1 | trace_rows 600 | row parity flipped | 1 | FAIL (1,168 even-s steps) | yes |
| MC1 | c4z3 | opposite-sign pairs called same-sign | 1 | FAIL | yes |
| MD1 | c4z_derive | L3 flipped (line slot 2 iff a > b) | 1 | FAIL | yes |
| ML1 | c4z_layout 300 | L3 T1 rule flipped | 1 | FAIL | yes |
| MS1 | ef_sym | engine queried on the wrong pair | 0 | no RESULT line | **no verdict exists** |

R22's mutants CM1-CM5 on c4z3 / c4z_derive (referee_23 sec. 10.3) and R21's on trace_rows still apply; I did not
repeat them.

**Findings.**
- `f1_ef4.py`: prints RESULT FAIL but **always exits 0** (no `sys.exit`). No non-vacuity gate: with every base state
  removed it prints PASS (ME4). The centre requirement "at least one partner" is enforced, but nothing gates that
  centre states, post-Diamond splits (D in the word) or both junction kinds are witnessed. The docstring's "(P)
  asserts ... a Ford one-owner step occurs only at the base level" is counted, not enforced. This is the script behind
  the post-Diamond slope certificate (sec. 4), so its gates matter.
- `jc_check.py`: exits 1 on FAIL (good), but has no non-vacuity gate (MJ3 PASSes with zero junctions).
- `ef_sym.py`: prints relations, no RESULT, no exit code. With F5 it is off the proof path; as a certificate of JC 2.16
  it has nothing to trip.
- `trace_rows.py`, `c4z3.py`, `c4z_derive.py`, `c4z_layout.py`: gated, exit 1 on FAIL, non-vacuity gates present
  (start count, case counts, witnessed rules), and my mutants are killed. PASS.

**F8.** `f1_ef4.py`: `sys.exit(0 if not fails else 1)`; gates "base states > 0 for junction and centre",
"post-Diamond splits witnessed (> 0) and all pass", "centre states: each has >= 1 partner, and both partner patterns
occur". `jc_check.py`: a gate "junction and centre (x, y) counts > 0" (ideally = 4 x circles, as trace_rows does).
`ef_sym.py`: either gate the six expected L relations (four via C3, two via C2) with an exit code, or label it
"record, not a certificate". Regenerate logs after the change; the counts should not move.

### 5.3 My own check

`r27_junction_scope.py` (logs `r27_junction_scope_300.log`, `_600.log`; mutant `_mut_100.log`): on real tiles
(L27 full_world, read-only), every generic circle to 600 (840 circles; 210 in each of {Annals, mirror} x {0, 1 unit
parent}) has exactly 4 junctions; none has a square in two level-1 subtiles; junctions are exactly LAP's k = 3 points;
at all 3,360 junctions and all 216 centre (A) cases, A owns an edge-adjacent pair and x has exactly one exit y. Gated
(exit 1); the mutant (junction = >= 2 owners) FAILs. This supports F2's equivalence as [cert]; it is not a proof.

## 6. What I could not check

- LAP 14.9's tile-part proof and `ef4lift.py`: R25's task; read only for what it claims.
- FD-ID (L23 11.26): R27's task.
- That the (EF-4) tile part's partner (11.21) is the same object as step (1)'s "translate owning s_i + e" was checked
  by definition (e_i = e, r_i = side, circle C(S_i)); I did not rerun L23's 11.21/11.24 scripts (R20, R21 did).
- `pchain_check.py` not rerun (sec. 5.1).

## 7. Fixes, in one list

- F1: state (FS)/N = 1 at all JC points as a corollary of step (2); let PROOFMAP N14 cite it instead of LAP Thm 10.3.
- F2: cite P2/P4 for "junction ⟺ ρ of a junction face"; say ownership is unambiguous there (no overlap square).
- F3: step (1) wording: define the Lemma 0 translate with its slope; no overlap square at x ∈ ∂A'; "P below A in the
  nested chain".
- F4: Lemma 10.4 and DT1 labels (R25's net status; DT1 given SPLIT); add FD-ID to the unrefereed list.
- F5: step (3) via tile + LAT + SLOPE + Lemma 0; N24 to a remark; add Lemma 5.2 [cited].
- F6: (F2) row (R15 sec. 10 PASS), 11.20 row (R20 PASS WITH FIX, applied); NITs.
- F7: split the post-Diamond row into tile / LAT / SLOPE; the open input is the slope clause; complete the
  unrefereed list.
- F8: gate `f1_ef4.py` (exit code, non-vacuity, post-Diamond witnessed), `jc_check.py` (non-vacuity), `ef_sym.py`.

## 8. Update after the orchestrator's two messages (merge of origin/claude/sleepy-newton-ik980m at aec8c67)

Read at 583852f (my merge of aec8c67, which contains 551dc9c, 0f950e6, 5f646bf, 344b6c5). Changes since b56a39e that touch
JC's inputs: L24 Lemma 10.4 fixes F1-F5 + G1 + Lemma 10.4a (0f950e6; R25 spot-check PASS, referee_26 sec. 9); LAP
Theorem 10.3 marked superseded (5f646bf); post-Diamond tile part extended to the big-parent class (5f646bf; R25
closing check PASS, referee_26 sec. 10); post-Diamond SLOPE proofs in L27 PCHAIN sec. 9 (344b6c5, R28 refereeing) and
L23 REPORT 11.27 (M73/M75, given FD-ID). Per the orchestrator I cite the two SLOPE proofs with their status and did not
read them in depth. JC.md itself changed only in 2.52's post-Diamond row (L21, before the merge).

### 8.1 (a) Does JC 2.52 take the repaired route? Yes.

- 2.52 step (2) uses PCHAIN (G') / (D') / (F') at junctions and CEN at the centre. It never cites L24 Theorem 10.3, L21's
  Ω-form (P) (JC 2.24/2.26), the string-tile clause or the Ω-closure. Its "Not used" list excludes (R1), (Ω),
  ct_predict, (W2_g) explicitly. So 2.52 is exactly R25's repaired route "(N1) = Thm 10.1 step 1 + PCHAIN + CEN" up to
  the last step, and F1 (state (FS)/N = 1 as a corollary) is what makes that explicit.
- **(B-F, c4 > 0) is off the path from JC's side: confirmed.** 2.52 never reads Theorem 10.3's base (B) junction
  clauses. A junction A of any kind (generic, Ford, Diamond) enters PCHAIN at the face → source passage (W2 10.12 base,
  A = T1±) and is handled by the same chain (PCHAIN sec. 2 table, row "(T7-F), (B-F, c4 > 0) for Ford A"; R24 item 3).
  The centre is CEN, which needs no (B-F). Also R25's T2 / Lemma 10.4a ("one-owner ⇒ not a tip") is not consumed by
  2.52: on the chain route the pole comes from DT1, not from a one-owner hypothesis.
- **Stale text elsewhere in JC.md** that still routes through Theorem 10.3:
  - 2.34 "Consequences" (l. 1320): "(P) + (B) ⟹ (FS) ⟹ (N1) [proved, L24 Thm 10.3]" and "JC ⟸ (P) + (B) + (EF-4) + ...";
  - 2.26 base (B) "By type of A (L24 LAP Thm 10.3, base clause (B) ...)" (l. 1050);
  - 2.50 A row 5 (l. 2101) lists Theorem 10.3 as an (R2) consumer; that row is an audit of (R2) reads and stays correct,
    but should note "superseded (LAP 10.4 status note)".
  None of these is read by 2.52. **F9:** add a one-line pointer at 2.34 "Consequences" and at 2.26 (B): "superseded for
  the main line by 2.52 (PCHAIN + CEN + LAP Thm 10.1 step 1; LAP 10.4 status note)".

### 8.2 (b) LAP Theorem 10.1 step 1 and the sec. 8.7 N <= 1 argument, refereed as inputs of JC

What JC's consumers take from them.
- *LAP 8.8 with JC's witness.* The telescope runs over A ⊃ ... ⊃ A' ⊃ P_i with P_i a split child. The levels counted
  are A down to A'. Above A' each level has a child owning both squares (A' is the deepest such), so no level above A'
  splits; at A' the split is a same-sign Ford seam end (step (2)). So N_{A→P_i} = 1 follows from 2.52 alone, using only
  the **"above Y_m"** half of Theorem 10.1 step 1, which is immediate from the definition of Y_m.
- *DF-N [N13] and (N1) [N14] with P = a unit U* (LAP 8.7's setting). Here the levels between the split and U count too,
  so the **"below Y_m"** half is needed: no level below the split splits.

Theorem 10.1 step 1, line by line (LAP l. 1152-1157).
- "Above Y_m one subtile owns both of A's squares, so no level there splits." Correct by the definition of Y_m. If
  both squares lie in an overlap of two subtiles, two subtiles own both; still not a split. PASS.
- "Below Y_m each piece owns one square at x, so its squares at x cannot lie in two subtiles." Correct for "two of its
  squares in two subtiles". The only way a one-square piece could look split is that one square lying in an overlap of
  two of its subtiles. The parenthesis dismisses this by definition ("an overlap square ... is not a split"). The real
  reason it cannot arise is sec. 8.7: below a Ford split every piece is Ford or a unit (Annals sec. 4: a Ford circle's
  parents are Ford circles, units or the line); in a Ford tile T^l the overlap squares E1 ∩ E2, E3 ∩ E4 lie in
  [1, q-1]^2, and x ∈ ∂T^l because y ∉ T^l, so no overlap square has x as a corner. Below a post-Diamond c = 4 split
  the pieces are units, which have no subtiles. So the configuration does not occur, and the definitional escape is
  not needed. PASS, with F10.
- "So Y_m is the only level that can count, and N = 1 iff Y_m is Ford and x a same-sign seam end." PASS given the
  counting definition (only same-sign Ford splits count; LAP 8.7/8.8 via FD-SG's ε).

Sec. 8.7's N <= 1 argument (LAP 8.7, paragraph "N_{A→U}(x, y) <= 1 at every seam end").
- (i) Ford circles have only Ford (incl. unit) or line parents, so A's tower meets at most one maximal Ford run.
  [cited, Annals sec. 4] PASS. NIT: "Ford or line" should read "Ford, unit or line" (the c = 4 Ford circle has two
  unit parents; units are Ford circles of the line, so this is wording).
- (ii) In a Ford tile [0, q]^2, squares at x ∈ ∂T^l lie in two subtiles only at the four seam ends. Lemma 4.1 layout
  [cited], and the identification of the Def. 9.3 hierarchy's Ford pieces with the sec. 4 layout (FD-ID, L23 11.26,
  under R27, cited here). PASS given those.
- (iii) Overlap squares interior: from Lemma 4.1's E-boxes, E1 ∩ E2 = [q2, q1)^2 and E3 ∩ E4 likewise, inside
  [1, q-1]^2 when q2 >= 1. PASS. (c4z3 encodes the same boxes; R22 checked them.)
- (iv) At a seam end x is a corner of both subtiles, so each deeper level owns one square at x and cannot split. PASS.
- Conclusion N <= 1. PASS, given Lemma 4.1 and FD-ID (cited).

**Verdict (b): PASS.** Theorem 10.1 step 1 and the 8.7 argument are sound, given Annals Lemma 4.1 [cited] and FD-ID
[cited; R27]. **F10:** replace the parenthesis in Theorem 10.1 step 1 by a pointer to 8.7 (ii)-(iii): below the split
every piece is Ford or a unit and no overlap square touches x ∈ ∂T^l; and fix 8.7 (i)'s "Ford or line" to "Ford, unit or
line". For JC 2.52's own consumer (LAP 8.8 with P = P_i) only the "above" half is used, and that needs nothing.

### 8.3 The post-Diamond (EF-4) row, revised (replaces F7)

The orchestrator's point: 816 of the 1,760 post-Diamond terminals to 1500 have A_n = the big Diamond parent D_{k-1},
not a Q copy. Checked against the sources:
- LAP 14.9 / 14.10 at 5f646bf: two member classes, 24 patterns (12 per class), z3 over k >= 3, k = 2 enumeration; R25's
  closing check (referee_26 sec. 10): **PASS, proved for all k >= 2** given SHAPE, AFF, L23 11.22, DT1 / DT2(b) and Lemma
  10.4's frame input (LAP 8.5 G_{D_lo}, FD-ID); one clerical fix (stale `ef4chain_1500.log`).
- 2.52 step (3) and the table cite the post-Diamond tile part without naming the class. Step (2)'s case list
  ("Q_n Diamond and A_n Diamond: pole (DT1), then L24 10.4") does include A_n = D_{k-1}: that member is a Diamond at a
  pole, and Lemma 10.4 applies to any Diamond piece owning both squares at a non-tip two-square vertex. So step (2) is
  unaffected; only the (EF-4) row's scope wording must name both classes.
- My sec. 4 statement of (SLOPE-PD) said "A_n a Diamond copy at a pole" and "Q_i ... a level-1 unit piece of the other Q
  copy". For the big-parent class the partners come from L24's 24-pattern table instead; (SLOPE-PD) must quantify over
  both classes. As the orchestrator says, L23 11.27 (M75) and PCHAIN sec. 9 now claim it for both (PCHAIN sec. 9:
  "U is a Q copy in 944 ... and the parent D_{k-1} placement in 816").

**F7 (revised).** Replace 2.52's post-Diamond row by:

| input | where | status | referee |
|---|---|---|---|
| (EF-4) tile part at post-Diamond c = 4 splits, both member classes (A_n a Q copy: 944; A_n = D_{k-1}: 816 of 1,760 at 1500) | LAP 14.9-14.10 (5f646bf) | [proved, all k >= 2] given SHAPE, AFF, 11.22, DT1/DT2(b), Lemma 10.4 (FD-ID) | R25 PASS (referee_26 secs. 8, 10); C1 log fix |
| LAT there | LAP 14.9 | [proved] (units, Λ = Z²) | — (trivial) |
| SLOPE there, both classes | L27 PCHAIN sec. 9 (344b6c5); L23 REPORT 11.27 (M73, M75) | PCHAIN 9: [proved k <= 26; all k given L24's case constancy (ef4lift, R25 PASS)]; 11.27: [proved given FD-ID] | PCHAIN 9: R28 refereeing; 11.27: none |

and "Status of (JC)": "[proved] given the table; unrefereed inputs: post-Diamond SLOPE (R28 for PCHAIN 9), FD-ID (R27),
LAP Thm 10.1 step 1 (this report, sec. 8.2)". Remove "one open input". Remove 10.4 and 11.20 from the unrefereed list
(both refereed; 10.4's fixes now applied, 0f950e6).

**F4 (update).** Lemma 10.4's label: its fixes are applied (0f950e6) and R25's spot-check is PASS (referee_26 sec. 9):
"[proved given the Diamond piece model and LAP 8.5's transfer (FD-ID)]; R25 PASS". DT1's "given SPLIT" stands.

### 8.4 Certificates after the merge

- My reruns (sec. 5.1) were at b56a39e. None of the L21 scripts cited by 2.52 changed in the merge (`git diff b56a39e
  583852f -- lines/L21/*.py` is empty), so they stand.
- `f1_ef4.py` is still the only certificate of the post-Diamond slope clause on hierarchy slopes from L21's side (512
  splits at 600); L27's `postdiam_chain.py` (1500) and L23's `annals_ef4_pdslope.py` (1500) now certify it at 1500. I did
  not rerun those (R28 / their referees). F8 (gate f1_ef4) still applies.

### 8.5 Fixes added by this section

- F9: pointers at JC 2.34 "Consequences" and 2.26 (B) to say Theorem 10.3 is superseded on the main line.
- F10: LAP Theorem 10.1 step 1: cite 8.7 (ii)-(iii) instead of the definitional parenthesis; 8.7 (i) "Ford, unit or line".
- F7 and F4 revised as above.

## 9. Closing check of L21 JC 2.54 (f201bf4, merged 3bee2af)

Read at 3bee2af (fast-forward of `claude/referee-26` to origin/claude/sleepy-newton-ik980m). Reruns and mutants are from
a fresh `git archive` of 3bee2af, run without `--log`. Files: `analysis/referee_27/closing/`.

### 9.1 Fixes

| fix | where in JC | status |
|---|---|---|
| F1 (FS)/N = 1 as a corollary | 2.54, Corollary 2.54.1 | **CLOSED** (proof checked in 9.2) |
| F2 junction ⟺ ρ of a junction face; ownership | 2.54 "Statement additions" | **CLOSED**. P2/P4 cited for the ρ side; ownership honestly labelled [cert] (my check), no proof claimed |
| F3 step (1) wording | 2.54 "Step (1), reworded" | **CLOSED**: Lemma 0 translate defined with its slope; P_1 ≠ P_2 with the overlap argument (LAP 8.7 at junctions, CEN uniqueness at the centre); "below A in the nested chain" |
| F4 labels: Lemma 10.4, DT1, FD-ID | 2.54 table | **CLOSED** (10.4 now cites 0f950e6 and R25's spot-check; DT1 "given AFF, SHAPE, SPLIT") |
| F5 step (3) via tile + LAT + SLOPE + Lemma 0; N24 a remark; Lemma 5.2 | 2.54 "Step (3), rewritten", table | **CLOSED** |
| F6 (F2) row, 11.20 row, NITs | 2.54 table | **CLOSED** (R15 sec. 10; R20 referee_21; referee_25 sec. 8; DT2(b) "applied"; N30) |
| F7 post-Diamond row split three ways, both classes | 2.54 table | **CLOSED** |
| F8 gating | `jc_check.py`, `f1_ef4.py`, `ef_sym.py` | **CLOSED** (9.3) |
| F9 Thm 10.3 pointers | 2.26 (B) (l. 1049), 2.34 "Consequences" (l. 1318), 2.50 A row 5 (l. 2104) | **CLOSED** |

**Stale, no action asked by me beyond noting it.** 2.54's "Unrefereed inputs" lists post-Diamond SLOPE (PCHAIN sec. 9,
"R28 refereeing") and FD-ID ("R27 refereeing"). Both now have reports: R28 = docs/referee_29.md (PCHAIN sec. 9;
restated verdicts PASS WITH FIX, citation-level fixes) and R27 = docs/referee_28.md ("FD-ID [proved], PASS WITH FIX").
L23 11.27 (the second SLOPE proof) still has no referee, which does not matter while PCHAIN sec. 9 carries the clause.
The 2.52 table, kept for the record, is marked superseded at its head, which is enough.

### 9.2 Corollary 2.54.1, the proof

- *First bullet* (A' Ford, x a same-sign seam end): this is 2.52 step (2), PCHAIN (G'), (D'), (F') with secs. 6-7 at
  junctions, CEN at the centre. Correct, as in sec. 2.2.
- *N = 1 for P a split child*: the counted levels are A down to A'. Above A' a child owns both squares (A' is the deepest
  such), so none splits; A' splits same-sign. That is the "above Y_m" half of LAP Thm 10.1 step 1 and is immediate.
  Correct.
- *N = 1 for P a unit below the split*: the levels between A' and P must not split. Below a Ford split every piece is
  Ford or a unit (8.7 (i)); a Ford level T^l has x ∈ ∂T^l (y ∉ T^l) and its overlap squares lie in [1, q-1]² (8.7
  (iii)), so no overlap square sits at x; at the seam end x is a corner of both children (8.7 (ii), (iv)), so each later
  level owns one square at x and cannot split. Below a post-Diamond c = 4 split the pieces are units. Correct.
  **NIT:** the corollary cites 8.7 (ii)-(iii); the argument also uses (i) (only Ford or unit pieces below a Ford piece)
  and the corner fact (iv). Cite "8.7 (i)-(iv)". Not a gap: both are in the 8.7 paragraph I refereed in sec. 8.2.
- *No Diamond split counted*: (D') excludes Diamond splits on the tower, so the count is of same-sign Ford splits only.
  Correct.

**Verdict: Corollary 2.54.1 PASS** (one citation NIT). F10 (LAP's own wording of Thm 10.1 step 1 and 8.7 (i)) is L24's;
I did not check whether L24 has applied it.

### 9.3 Reruns and mutants at 3bee2af

Reruns (log `closing/rerun_summary.txt`): `c4z3`, `c4z_derive`, `ef_sym`, `c4z_layout 600`, `jc_check 300`,
`f1_ef4 300` and `600`, `trace_rows 300`, `600`, `1500`. **All 10 exit 0 and are byte-identical to the committed logs.**
New gates seen in the output:
- `jc_check 300`: "non-vacuity: junction pairs checked 1152, centre pairs checked 104: PASS";
- `f1_ef4 600`: junction states with both partners 3,360, centre states with exactly one partner 216, post-Diamond
  splits 512 (all partners PASS), three gates PASS; exit 1 on FAIL;
- `ef_sym`: the six LEFT pairs checked (four (EF) steps via C3, two via C2), all others "none"; RESULT PASS.

Mutants (`r27_mutants.py`, unchanged, log `closing/r27_mutants_3bee2af.log`):

| mutant | at b56a39e | at 3bee2af |
|---|---|---|
| MJ1, MJ2 (jc_check) | exit 1 | exit 1, FAIL |
| MJ3 (jc_check, vacuity) | **exit 0, PASS** | **exit 1, FAIL** (non-vacuity gate) |
| ME1, ME2, ME3 (f1_ef4) | **exit 0**, RESULT FAIL | **exit 1**, FAIL |
| ME4 (f1_ef4, vacuity) | **exit 0, PASS** | **exit 1, FAIL** (three count gates) |
| MT1 (trace_rows), MC1 (c4z3), MD1 (c4z_derive), ML1 (c4z_layout) | exit 1 | exit 1, FAIL |
| MS1 (ef_sym) | exit 0, no verdict | **exit 1, FAIL** |

Every mutant is now killed with exit 1. L21's report (all exit 1) is confirmed.
NIT: `f1_ef4.py` gates "centre states with exactly one partner > 0" but not that both centre partner patterns
((True, False) and (False, True)) occur; the 600 log shows 108 / 108, so the data are fine. Optional.

### 9.4 Closing verdict

All of F1-F9 are **CLOSED**. Corollary 2.54.1 **PASS**. Gating **PASS** (the sec. 5.2 FAIL is withdrawn). Two NITs
(cite 8.7 (i)-(iv) in the corollary; optionally gate both centre partner patterns) and one stale list (R27, R28 now
reported). With these, (JC) [N20] as stated in 2.52 + 2.54 is **[proved] given its table**, every input proved and now
refereed, except L23 11.27, which is a second proof and not needed.
