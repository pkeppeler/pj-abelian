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
| 3. Input table | see sec. 3 |
| 4. Open inputs | see sec. 4 |
| 5. Scripts | see sec. 5 |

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

---

(Secs. 3-5 follow in the second commit.)
