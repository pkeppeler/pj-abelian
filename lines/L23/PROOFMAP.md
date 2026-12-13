# Proof map: the re-proof of Annals Lemma 10.3 (and where it meets Thm 7.4 and Lemma 10.5)

Written by L23 (M68) at the orchestrator's request. This is a map, not a proof. Every node points to the file and
section where its proof or certificate lives. Open questions are listed at the end and not resolved here.

**Numbering.** arXiv 1309.3267v4 (`gamma.tex`), counted as in L24 LAP.md's header:
- Lemma 10.1 `l.periodic`, 10.2 `l.web`, **10.3 `l.interior`**, Remark 10.4, **10.5 `l.maximal`**;
- Lemma 7.3 `l.tiling` (T1-T6), **Thm 7.4 `t.Lambdatiling`**;
- Def. 7.1 `d.T0`, Def. 9.3 `d.O0`.

**Status labels.**
- **P** = proved: a written proof, every step, possibly with machine identities (sympy/z3 over all parameters).
- **P|X** = proved given X.
- **C≤K** = certified to curvature K only. Such nodes are marked **⚠CERT**.
- **cited** = published Annals statement, checked against the LaTeX.

**Edge marks.** **⚠SCOPE** marks an edge where the input is proved on a narrower domain than the consumer uses. Each
one says what covers the gap, if anything.

**Referee column.** Report file, verdict, and the last commit touching the report on
`claude/sleepy-newton-ik980m` (at 8dc46e1). "—" means no referee report covers the node as stated.

**Sources.** Read directly at 8dc46e1:
- `gamma.tex` sec. 10, for the statements of 10.1-10.5;
- L24 LAP.md secs. 0-2, 6, 8.7-8.9, 10, and REPAIR_SUMMARY.md;
- L26 DF.md status block and secs. 0-1, and COMPARE.md sec. 11;
- L25 CHAINS.md sec. 0;
- L27 W2.md status block, PCHAIN.md (all), SINST.md secs. 0-1, CH.md secs. 0 and 7;
- L21 JC.md secs. 2.1-2.2, 2.16, 2.26-2.27, 2.34, 2.44, 2.49-2.51;
- L32 NOTES.md secs. 1, 4, 5, 7.1, 7.5;
- referee reports 12, 13, 15, 22 and 23 (verdict tables);
- L23's own REPORT and logs.

**Update M69:** N8 (FD-ID) is now proved (REPORT 11.26), no longer ⚠CERT.

**Update M70** (status at 58d4333, as relayed by the orchestrator; the referee reports were not re-read here):
- Q9 / N17 resolved (L24 8cc3161, R14 referee_14 secs. 11, 11a, 11b, final PASS).
- Q10 resolved (R19 referee_20 sec. 6, e12f16a).
- PCHAIN: R24 PASS given cited inputs (referee_25 sec. 8).
- JC 2.50 B: [proved] per R21.
- SINST sec. 4: R22 PASS WITH FIXES (referee_23 sec. 9).
- L24 LAP 14.9, (EF-4) after a Diamond level: superseded in M71, see N23b and sec. 0.

**Where this map relies on a summary** (marked "(summary)" in the rows):
- the Lemma 10.5 subtree: README and docs/lines.md, not L20/L21's P1-P3 files;
- the Diamond-corner one-owner clause of SG: REPAIR_SUMMARY.md / LAP 8.5 summary, not the z3 script;
- older referee verdicts (R12-R16), read from their verdict tables only.

---

## 0. Still open or unrefereed on the path to Lemma 10.3 (M71, against 4ab060c)

| # | input | node | state | who |
|---|---|---|---|---|
| ~~a~~ | FD-ID: **closed**. [proved; R27 PASS WITH FIX, fixes applied] (docs/referee_28.md 7518eda; FIX 1/4/5 M77, FIX 6/7 M78) | N8 (REPORT 11.26) | proved, refereed | — |
| b | post-Diamond (EF-4), tile part | N23b (L24 LAP 14.9) | **Q-copy case** (U = A_n a Q copy): proved for all k (under R25). **Big-parent case** (A_n = the big Diamond parent D_{k-1}: 816 of 1,760 terminals at 1500, all 640 T5 included): proved for all k, L24 5f646bf (24 patterns, z3 over k), under R25's closing check | R25 |
| c | post-Diamond (EF-4), SLOPE part | N23b | **Q-copy case: proved given FD-ID (under referee)**, L23 REPORT 11.27 (M73), FD-ID closed-form route. **Big-parent case: proved given FD-ID and the big-parent tile part (L24 5f646bf, under R25)** (11.27 extended in M75). Coverage gate (M76): all 1,760 chain post-Diamond terminals (944 + 816, with multiplicity) map to the 600 enumerated cases. A second route (τ + AFF) by L27, independent, not compared | needs a referee; L27 (second route) |
| d | Lemma 10.4 (Diamond continuation) fixes | N14 / N21 input (LAP 10.4) | PASS WITH FIX; fixes pending | L24; R25 |
| e | consolidated JC (JC 2.52) | N20 | unrefereed | R26 |
| ~~f~~ | LAP Thm 10.3: superseded, off the path (M74, R25 referee_26 secs. 6-7) | N14 | — | — |
| i | LAP Theorem 10.1 (step 1, with 8.7's N ≤ 1, which uses FD-ID): no referee report of its own. R25 read step 1 (sound); step 2 is fordiface (passes) | N14 | proved, unrefereed | R26 (asked by the orchestrator) |
| ~~g~~ | CEN at the c4 = 0 centre: **closed**. R22 refereed CEN as such (docs/referee_23.md sec. 10, 91fd9f5: PASS WITH FIX); L21 applied the fixes in b0a6aa9 (JC 2.53) | N22 | proved, refereed | — |
| h | PCHAIN citation fixes: ROOT4 → L23 11.21 (d); Diamond-centred terminals with U = the c = 4 Ford parent → 11.21 (b) | N21 (sec. 3.2) | citation-level; both targets proved and refereed (R21) | L27 addendum |

Differences from the orchestrator's list (4ab060c): **g** and **h** are added (g closed in M72). Nothing on the orchestrator's list is
missing from the tree. Not on the 10.3 path, so not listed: Lemma 10.5 (Q12); route B for even-s rows (Q11; off the
critical path on route A); (R1) (Q13).

---

## 1. The top of the tree

```
Lemma 10.3 (l.interior), in the full form Lap g_C = P_C on Z^2   [N0]
  = IND(C)(I1), by induction on curvature, carried together with SG(C) = (I2)   [N0, N15]
  ├─ W(C): Lap = 1 on the web                                  [N1] ← (M) chain form [N10]
  ├─ interior-of-subtile points                                [N2] ← Def. 9.3 restriction (cited) + IH
  ├─ K2: Lap = 1 at k = 2, x ≠ cent                            [N3] ← K2 chains [N12] ← (DF-b) [N13] ← (N1) [N14]
  ├─ (LB) at junctions and the c4 = 0 centre                   [N4] ← (JC) [N20], SG(c' < c) [N15], FD-SG [N17], N ≤ 1
  ├─ no generic k ≥ 4 point (NK4)                              [N5] ← Lemma 6.1-EDGE, Claim 7.7
  ├─ Mass Lemma Σ P = 1 and the period sum Σ Lap g = 1        [N6, N7]
  └─ FD base (Lemmas 4.1, 4.2, 4.5, 4.6 + FD-ID)               [N8]
(JC) [N20] ← (P) [N21] + base (B) [N22] + (EF-4) [N23] + Lemma 0 [N25] + L steps [N24]
(P) [N21] ← PCHAIN: transfer lemma, DT2(b), canonical (R2) on T5 / odd-s T4 rows [N26], DT1, L24 10.4, L23 11.21
Lemma 7.3 / Thm 7.4 [N30] feed N5, N6, N10, N12, N26 (tile geometry, partition, triangulation G, IH for P1/P2/P4)
Lemma 10.5 (l.maximal) [N40] consumes the lower half of 10.3 (R3) [N0]
```

The induction is well founded: stage C uses SG only for circles < c, and Lap g_C at junctions only as a conclusion
(LAP 8.8 "Induction scheme"; COMPARE 11.3; R13 secs. 8-9).

---

## 2. Nodes

### 2.1 Lemma 10.3 and its direct inputs

| id | statement (one line) | where | status | referee | direct inputs |
|---|---|---|---|---|---|
| N0 | Lap g_C = P_C on Z^2 for every C ∈ B (gives 10.3, R2: Lap ≤ 1, R3: Lap ≥ 3 − k − 1[cent]) | L24 LAP 6.1; COMPARE 11.2 step 5; REPAIR_SUMMARY | P\|(N1, N2, N3, N4, N5, N6, N7, N8) | R12 PASS WITH FIXES (F8-F11), d845ff5; scheme R13 secs. 8-9, 47bb51e | N1-N8 |
| N1 | W(C): Lap g_C = 1 on ∂T + Λ | LAP 2 | P\|N10, W(C') of smaller chain circles | R12 PASS WITH FIXES (F2-F4) | N10, N25 |
| N2 | at points interior to a subtile, Lap g = P of the subtile's circle | LAP 6.1 proof; COMPARE 11.2 step 2 | P\|Def. 9.3 restriction (cited), IH | R12 | cited `d.O0`, `l.Oancestor` |
| N3 | Lap g_C = 1 at k = 2, x ≠ cent | LAP 2 (Lemma 2) | P\|N12 | R12 PASS (deduction) | N12, N25 |
| N4 | (LB) Lap g ≥ 0 at the 4 junctions and the c4 = 0 centre | LAP 8.8 theorem (telescope along A's tower; Lemma 1 for A) | P\|N20, N15 (c' < c), N17, N ≤ 1 (LAP 8.7, P) | R13 secs. 8.5, 9 (chain not circular), 47bb51e | N20, N15, N17 |
| N5 | NK4: no generic k ≥ 4 point; k(cent) = 2 when c4 = 0 | L21 K3.md 1.1 (Lemma 4T, Cors. 1-2) | P\|Lemma 6.1 (L23 6.1-EDGE reading), Claim 7.7 | R12 addendum 2 PASS | N30 (6.1-EDGE, 7.7) |
| N6 | Mass Lemma: Σ_period P_C = 1 | L21 R2_upper.md 4.2 | P\|Lemma 7.3 T1/T2/T6, Thm 7.4, 6.1, Claims 7.6/7.7/7.9 | R12 PASS (by hand) | N30 |
| N7 | Σ_period Lap g_C = 1 | LAP 5 | P\|Lemma 10.1 (cited), (1.3) tr A = 1/c | R12 | cited |
| N8 | FD base: Lap g = P at Ford/Diamond circles; FD-ID: the sec. 9-10 odometer equals the sec. 4 one after a grid rotation, up to a harmonic quadratic (traceless Hessian: 0 in the base frame, [[1,1],[1,-1]] for ρ, J per period) plus affine | Annals Lemmas 4.1/4.2/4.5/4.6 (cited); FD-ID: L23 REPORT 11.26 (M69), from 9.6/9.7 | 4.x cited; **FD-ID: P** given 9.6/9.7 (R18), cited 9.2 / uniqueness after 9.5 / 10.1 / 4.1-4.5 rules / 5.2, R18's ρ v-transport (referee_19 sec. 6), 10.15(1); gate C≤1500 (948/948, mutant fails) | FD-ID: R27 (referee_28, 7518eda) PASS WITH FIX, fixes applied (M77, M78); 9.6/9.7: R18 | 9.6, 9.7, cited |

### 2.2 The chain-existence inputs (M), K2, (DF)

| id | statement | where | status | referee | direct inputs |
|---|---|---|---|---|---|
| N10 | (M) in chain form at every web point (N̄(x) ⊆ T0 ∪ T0') | L25 CHAINS 0.1, 4 | P\|cited (Lemma S, T, U, C0, C1) | R15 PASS WITH FIXES (sec. 5), 6869b01 | N11, N25, N30 (Thm 7.4, T3, T4), cited 8.1/8.2/9.5/9.7/9.8 |
| N11 | 9.7 induction at unit circles under the invariant diagonal δ (L* along unit strings, (PA_1), 8.1 at c_i = 1) | L23 REPORT 10.15 (M60 fixes) | P | R17 (referee_18) PASS WITH FIX R18-1, applied L23 M60; c3268fb | DEC/O81 (L23 9.4), 10.7, Lemma 5.1, l.osym |
| N12 | K2: a covering chain at every k = 2, x ≠ cent point | L25 CHAINS 3, 2.5 (DIAG' step lemma) | P\|cited + **(DF-b)** | R15 PASS WITH NITS | N13, Lemma 9.6 edge form (L23 9.3 generic, 10.12 Diamond, 10.13 Ford), T6 [N30], Claims 7.6/7.7 |
| N13 | (DF) = (DF-a) + (DF-b): DIAG's S-steps at Ford pieces are admissible | L26 DF.md status block; DFA.md | (DF-a) P (R15 sec. 9); (DF-b) P\|(CC') | R14 sec. 12 (DF-N PASS WITH FIX); R15 secs. 1-2, 9 | N13a, N14 |
| N13a | CJ-Lap: Lap g = 0 at every Ford corner configuration | L26 DF.md 5 | P\|(SS), (LE), FD-SG, Lemma 0 | R15 (SS) PASS WITH FIXES, (LE) PASS WITH FIXES | (SS) LAP 9.1, (LE) lesym |
| N14 | (N1): N_{A→P} = 1, the unique split on A's tower is a same-sign Ford seam end | **M74 (R25 referee_26 secs. 6-7):** LAP Theorem 10.1 step 1 (only one split level; uses 8.7's N ≤ 1, which uses FD-ID for the Ford layout) + PCHAIN (G')/(D')/(F') at junctions + CEN at the c4 = 0 centre. Step 2 of Thm 10.1 is fordiface (z3). LAP Theorem 10.3 ((P) + (B) ⟹ (FS)) is **superseded**: PCHAIN does not prove L21's (P) (no string-tile clause, no Ω-closure), so it is off the path | P\|N21, N22, FD-ID [N8], 8.7 | Thm 10.1: no report of its own (R25 read step 1: sound; step 2 passes); R26 asked to cover step 1 and 8.7 | N21, N22, N8, L24 8.7, 10.4 (dcz3), fordiface (z3) |

Edge N13 ← N14 is DF-N: (CC') ⟺ (N1), given CJ-Lap (L26 DF.md 5). That edge also reads **the statement of (JC)**
(DF.md status: "DF-N uses ... only the statement of JC"). So N13 depends on N20 too.

### 2.3 SG and CH (the (I2) half of the induction)

| id | statement | where | status | referee | direct inputs |
|---|---|---|---|---|---|
| N15 | SG(C): ghost inheritance on generic tiles, both clauses; FD-SG at FD tiles | L26 COMPARE 9.2 (Prop. SG-CH), 11.1 | P\|N16, SG(c' < c), FD one-owner clause | R13 sec. 8.6 (viii) PASS WITH FIXES (R13-5, R13-8) | N16, N17 |
| N16 | CH(C): the chain statement behind SG | L27 CH.md 0, 2, 7 ((N0) proved) | P\|(LS), (END), (PA), (U') | R15 item 4 (Fact 1' = CH 7.2) PASS; CH sec. 2 audited in R13 sec. 9 | N10's Lemmas S/U, N11 |
| N17 | FD-SG (split clause at Ford/Diamond tiles) and the FD one-owner clause | LAP 8.5 | split: P (R13); one-owner: one exit P, Ford corners P (R13 sec. 2.2), Diamond corners **P given FD-ID** (per-key polynomial identity + z3 key-list completeness, all k; L24 8cc3161) | R13 PASS WITH FIXES (R13-1..R13-4); Diamond corners R14 (referee_14 secs. 11, 11a, 11b) final PASS | Lemmas 4.1/4.5 (cited), FD-ID [N8] |

### 2.4 (JC) and its reduction

| id | statement | where | status | referee | direct inputs |
|---|---|---|---|---|---|
| N20 | (JC): at each junction and the c4 = 0 centre, a piece strictly below A on A's tower at x is in one chain with a piece containing x and y | L21 JC 2.2 (reduction to (E)), 2.27; LAP 8.8 | P\|N21, N22, N23, N24, N25 (JC 2.34 "Consequences"; 2.51) | — as a whole. R13 sec. 9 audited JC 1-2.6 and listed (E) open at 7fbd3c7 | N21-N25 |
| N21 | (P) at junctions = PCHAIN Theorem: (G') no generic split, (D') no Diamond split, (F') the first split is a same-sign Ford seam end | L27 PCHAIN.md 1; JC 2.50-2.51 | P\|PCHAIN's cited inputs; **⚠ two citation gaps** (sec. 3) | R24 (referee_25 sec. 8): PASS given cited inputs; JC 2.50 B [proved] per R21 | N26, transfer lemma W2 10.12, DT1 W2 10.15, DT2(b) W2 10.16 / L32, L24 10.4, L23 11.21 |
| N22 | base (B): the c4 = 0 centre (CEN: both T1± split same-sign at x) and the junction A types | L21 JC 2.40-2.42, 2.53 (c4z3, c4z_derive, from L23 11.16 FE); junction A types: covered by N21's chain (PCHAIN sec. 2) | centre P\|L23 11.16 FE + size-2 base; junctions P\|N21 | R19 (referee_20 sec. 2.4: FE copies faithful); CEN: R22 referee_23 sec. 10 (91fd9f5) PASS WITH FIX, applied b0a6aa9 | N31 |
| N23b | (EF-4) at post-Diamond Ford splits: a g*D*F trace ends at a Diamond centre D_k with U = A_n a Diamond: a Q copy, or (816 of 1,760 at 1500) the big Diamond parent D_{k-1} (R25); Lemma 10.4 descends pole to pole to a c = 4 same-sign split into units; both partners are actual pieces (the unit member, or a level-1 unit piece of the other Q copy) | L24 LAP 14.9 (`ef4diam.py`, `ef4chain.py`, `ef4lift.py`) | tile: Q-copy case P for all k ≥ 2 (k = 2 enumeration; k ≥ 3 z3 over k, given AFF (L23 10.12), SHAPE (9.7), Lemma 10.4); big-parent case P for all k (L24 5f646bf, 24 patterns, z3 over k), under R25's closing check; LAT trivial (units); SLOPE: Q-copy case P given FD-ID (L23 11.27, M73); big-parent case P given FD-ID + big-parent tile part (L24 5f646bf, under R25) (M75) | tile: Q-copy case R25; big-parent case L24 5f646bf (24 patterns, z3 over k), under R25's closing check; SLOPE: — | AFF, SHAPE, Lemma 10.4, L23 11.22, DT1/DT2(b) |
| N23 | (EF-4): at the terminal split, U Ford at a same-sign seam end (clause 1); both partners are actual pieces (tile part), lattice-related with slope difference A_C v (LAT, SLOPE) | clause 1: PCHAIN (F') + L23 11.25; tile: L23 11.21 (a)-(d); LAT/SLOPE: L23 11.24; slopes along the trace: L27 SINST | clause 1 P\|N21 (with the sec. 3 gaps); tile P; LAT P; SLOPE P at the c4 = 0 centre, P\|SINST at Ford/Diamond/ROOT4 | tile: R21 (referee_22) PASS WITH FIX, applied M65, 09c825e; 11.22-11.24: R20 (referee_21 sec. 15) PASS with FIX 1, applied M66, 247cdf8; SINST: R22 (referee_23) PASS WITH FIX, 7dd8539 | N26, N31, N32, N33, R19 SEQ/RT/DD, Lemma 5.2 (cited) |
| N24 | the four L steps (R11,T1-), (R20,T2-), (R13,T1+), (R22,T2+) are left-lattice via the line parent | L21 JC 2.16 (L23 annals_96sym engine) | P generic; at Ford A' P\|L23 9.6 | 9.6: R18 (referee_19) PASS WITH FIX | L23 9.3, 9.6 |
| N25 | Lemma 0: L*-related pieces have one global extension | LAP 1 | P\|Lemma 10.1, uniqueness after 9.5 (cited) | R12 PASS WITH FIXES (F1: unit circles) | cited |

### 2.5 The successor machinery (R2) and the Lemma 7.3 / Thm 7.4 package

| id | statement | where | status | referee | direct inputs |
|---|---|---|---|---|---|
| N26 | canonical (R2) on T5 and odd-s T4 rows: the successor face's members are "=" or "sub" of the source members | L23 REPORT 11.18 (Prop. A local, input (a), Lemma B), 11.20 | P at every generic Q (Annals, mirror, one unit parent) | R15 PASS (secs. 10-11.5, addendum 13), 6869b01; 11.20: R20 (referee_21) PASS WITH FIX, applied M63 | N27, N28, N29, N30 |
| N27 | P1/P2: the Claim 7.5/7.6 source triples are exact T4/T5 instances | L23 11.5; mirror 11.11(a) (P1m/P2m); unit parent 11.20 | P | R14 (referee_16) PASS, c417fe8; R16 (referee_17), cc31fc6; R20 | Lemma 5.1, Def. 7.1 |
| N28 | P3/P4: G is a torus triangulation with 12 faces and unique ρ's; distinct ρ's follow from 6.1-EDGE + (F2) | L23 11.7; 11.11(a) (G_m = (φ, M)(G)); 11.20 | P | R14 PASS WITH FIX; R20 FIXES applied M63 | N29 |
| N29 | Lemma 6.1-EDGE (EDGE-path version of 6.1) and (F2) "no lattice vertex in 4 cells" | L23 11.8-11.9; referee_17 sec. 1.1 | P | R14 / R16; (F2): R16 proved, R15 sec. 10 checked | Annals 6.1 (corrected) |
| N30 | Lemma 7.3 T1-T6 and Thm 7.4 at generic C0, by joint induction on c0 | L23 REPORT 11.5-11.12 ((R) / Claim 7.9 in 11.12) | P\|base N31-N33 | R16 (referee_17) PASS on (R)/7.9, FIXes applied M42; R14 PASS on P1-P4 | N27-N29, N31-N33 |
| N31 | Ford base: T1-T6 (EDGE sense), Thm 7.4, LAYOUT, FE, double decomposition, for Ford circles with c > 4 | L23 11.14, 11.16 | P for all q (c > 4) | R16 PASS WITH FIX (referee_17); R19 (referee_20) PASS WITH FIX, applied M57, e12f16a | R19's SEQ/RT/DD, 9.6 |
| N32 | Diamond base: T1-T5, Thm 7.4 for all k ≥ 2 | L23 11.15 | P\|9.7 | R16 PASS WITH FIX; 9.7: R18 (referee_19) | 9.7 |
| N33 | ROOT4 base: T3-T5 at the two c0 = 4 roots (two units and a line); and (EF-4) at ROOT4 centres (L23 11.21 (d)) | R20 `analysis/referee_21/r21_root4.py`; L23 11.20 (iv), 11.12 note, 11.21 (d) | P (finite, two quadruples mod translation) | R20 (its own check); R21 `r22_ef4_c4ford.py` (11.21 (d)); **second independent check: R22 docs/referee_23.md secs. 11-12 (517d62b, c677f92), base T3-T5 and 11.21 (d) PASS with its own code** | — |
| N34 | T6 at Ford in the EDGE sense; ERRATUM: T6's vertex-sense first clause fails at Ford q2 ≥ 2 (4 corners) | L23 11.14 | EDGE: P (lifted per orchestrator M60, R19 to confirm); vertex failure: P | R16 sec. 11.3; R19 | N31 |

### 2.6 Where Thm 7.4 and Lemma 10.5 meet 10.3

| id | statement | where | status | referee | direct inputs |
|---|---|---|---|---|---|
| N40 | Lemma 10.5 (l.maximal), (a2): g_C is maximal for every C | L20 / L21 (G1-G5 cluster induction); Ford and Diamond: referee 5 / L13 (summary) | Ford, Diamond P; general **P\|cited lemmas incl. R3 = lower half of N0; ⚠CERT ≤ 600 (two programs)** (README "Proof steps" table, summary) | referees 5, 8, 9, 11 (summary) | N0 (R3), N30, Lemma 10.2's true half (W) |
| N41 | Thm 7.4 (Λ tiling) | L23 11.14 (Ford), 11.15 (Diamond), 11.5-11.12 (generic) | as N30-N32 | as N30-N32 | consumed by N6, N10 (Lemma S), N30 |

---

## 3. Flags

### 3.1 Nodes that are ⚠CERT only, or have a ⚠CERT component on the main line

| node | what is certified only | range | consumer |
|---|---|---|---|
| N40 | Lemma 10.5 for general circles | 600 | the lower half of the main theorem |
| (off the main line) | even-s route: H_Z on the 308 K_σ rows (JC 2.49); (W) depth-2 witnesses (W2 10.5-10.8, superseded by W2 10.13); (R1) / (R1-base) (JC 2.35) | 600-1500 | none on the chain route (PCHAIN sec. 2) |

The 1500-range certificates of N21 (pchain_check, L23 annals_ef4_trace), N23 (annals_ef4_slope2) and SINST
(sinst_check) are corroboration of proved nodes, not load-bearing.

### 3.2 ⚠SCOPE edges (input proved on a narrower domain than its use)

| edge | narrower input | wider use | covered by |
|---|---|---|---|
| N21 (PCHAIN step 6) ← L23 11.21 (a) | (a)'s ratio cells: Ford Q with c > 4 (r = q1/q2 > 1) | Ford terminals include ROOT4 (c = 4): 480 of 8,832 at 1500 | L23 11.21 (d) and R21's `r22_ef4_c4ford.py`. Not yet cited in PCHAIN. At c = 4 the wrong parity gives an opposite-sign split, not one-owner, so PCHAIN's Remark is wrong there; the conclusion stands. L23 11.25 |
| N21 (PCHAIN step 5) ← DT1 / L24 10.4 | Diamond terminal with A_n a Diamond at a pole | Diamond-centred terminals where U = A_n is the c = 4 Ford parent of the c = 12 Diamond: 1,712 of 3,472 at 1500 | L23 11.21 (b), with the parity gate. Not yet named in PCHAIN. L23 11.25 |
| N30 IH ← N31 | Ford base: c > 4 | Q2 = ROOT4 when c2 = 4 (72/420 at 600) | N33 (R20), cited in L23 11.20 (iv) and 11.12 (M63) |
| N26 ← N28 at mirror q | "G_m = φ(G)" with offsets kept: false for 8 of 12 faces | mirror q | (φ, M), M(a, b) = (b − a, b) (R20; L23 11.11(a) M63). No L23/L21/L32 script reads mirror offsets (L23 11.21 (d), JC 2.48, L27 W2 10.17) |
| N21 ← DT2(b) at mirror Q | L27 W2 10.16: Annals normalisation | mirror Q | L32 NOTES (independent proof, φ on L-coordinates; awaiting referee) and R21 referee_22 sec. 1.6 |
| N24 at Ford A' | JC 2.16: L23 engine identities for a proper quadruple, with C3 a circle | C3 = the line (Ford A') | L23 9.6's identification (R18) |
| N12 ← Lemma 9.6 | 9.6 is FALSE at Ford tiles (L25) | DIAG through Ford pieces | (DF) [N13] replaces 9.6 there (R13-7) |
| N34 / consumers of T6 | T6's first clause holds only in the EDGE sense at Ford | every T6 consumer | audit: all consumers use EDGE (R16 sec. 11.3; L23 11.14) |
| N23 ← SINST | (S-inst) holds for actual members along junction traces | the c4 = 0 centre | not needed there: its pieces are T0's own Def. 9.3 pieces (L23 11.24) |
| N26 ← 6.1-EDGE (4) | vertex sense holds at generic Q | Lemma B's use | used only at generic Q (L23 11.19 "Sense of meet") |

### 3.3 The third junction type: even-s T4 rows of (R2)

"Third junction type" here means canonical (R2) on even-s T4 rows: 3,400 rows at 600, the open family of L23 11.18.
There are two routes. Neither is resolved here.

**Route A, the chain route. Pending R24 (PCHAIN) and R21 (JC 2.50-2.51).**
- PCHAIN step 2 and JC 2.50 B: every step of every junction chain is a T5 or an odd-s T4 row.
  - Proof: DT2(b)'s label automaton (junction face → T5 face → T5 face). L27 W2 10.16 covers Annals normalisation;
    L32 NOTES 1-2 covers all generic circles.
  - Data [⚠CERT ≤ 1500]: trace_rows 0/12,304 even-s steps; L23 annals_ef4_trace, same chains, only odd-s T4 and
    even-s T5 terminals.
- So even-s rows are never consumed. Canonical (R2) on the rows that are used is N26 (proved).
- JC 2.51 (b): "2.46-2.49 are off the critical path".

**Route B, the even-s route. JC 2.49 with L32 NOTES 7.5.**
- Lemma C' (JC 2.47) + (P4+) for the 8 Claim-7.5 faces + L32 7.5 ("the successor face is a Claim-7.5 face", P, no
  NL needed): 2.34 on even-s rows is P on K-rows. On the 308 K_σ rows it is ⚠CERT (H_Z).
- R21's caveat (JC 2.50 A, rows 7-9): this route identifies only U. The transfer lemma (W2 10.12), the (EF-4) tile
  part (L23 11.21) and (S-inst) (SINST) consume the non-U members as actual pieces ("third-member actuality"). Route B
  does not supply that.
- L32 7.1-7.4: the nesting lemma NL that would supply it is open (depth-2 identities do not close).

**Consequence for the map.** On route A, N20 needs no even-s input. On route B, the edges from N26 to the transfer
lemma, to N23 and to SINST would need third-member actuality on even-s rows, which is open.

---

## 4. Open questions (not resolved here), with owners

| # | question | owner |
|---|---|---|
| 1 | ~~Referee PCHAIN~~: done, R24 PASS given cited inputs (referee_25 sec. 8) | — |
| 2 | PCHAIN citation fixes: ROOT4 terminals → L23 11.21 (d); Diamond-centred terminals with U = c = 4 Ford parent → 11.21 (b); the parity Remark at c = 4 (opposite-sign, not one-owner) | L27 (sent by the orchestrator) |
| 3 | JC 2.50 B ruled [proved] by R21; JC 2.51 per R21's report | R21 |
| 4 | Referee L32 NOTES (DT2(b) for all generic circles; 7.5) | orchestrator to assign |
| 5 | (JC) [N20] as a consolidated statement (JC 2.2 + 2.27 + 2.34 with PCHAIN replacing (T7-g)) has no referee report of its own | L21 / orchestrator |
| 6 | (N1) [N14] via LAP 10.4 Thm 10.3, with (P) now from PCHAIN: no referee report covers LAP sec. 10 | L24 / orchestrator |
| 7 | CEN at the c4 = 0 centre (L21 c4z3 / c4z_derive): not refereed as such (R19 checked only the FE copies) | L21 |
| 8 | FD-ID [N8]: now proved, L23 REPORT 11.26 (M69); needs a referee | orchestrator to assign a referee |
| 9 | ~~Diamond-corner one-owner clause~~: resolved, proved given FD-ID (L24 8cc3161; R14 final PASS) | — |
| 10 | ~~T6 EDGE-sense lift~~: confirmed by R19 (referee_20 sec. 6, e12f16a: EDGE sense, q2 >= 2, no clause on [cert]; clean rerun IDENTICAL) | — |
| 11 | Route B (even-s) third-member actuality / NL, only if route A fails review | L21 / L32 |
| 12 | Lemma 10.5 [N40] for general circles: proof given 10.3's lower half; mapped here from summaries only | L20 / L21 |
| 13 | (R1) / (R1-base): off the critical path for junctions if PCHAIN holds; stays a ⚠CERT fact | L27 / L24 (README) |
| 14 | README / REPAIR_SUMMARY status lines predate R17-R22. E.g. REPAIR_SUMMARY still lists (M)'s (U'), (JC) and CH as open. They should be refreshed against this map | orchestrator |
| 15 | Placed as N23b (M71): L24 76452fd claims the tile part for all k ≥ 2 (R25 reviewing); the SLOPE part is open (L27) | R25 / L27 |
