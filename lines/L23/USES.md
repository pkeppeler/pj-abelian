# L23 M5: where our proof uses Annals secs. 5-10, and the status of each use

Files audited (as merged on `claude/sleepy-newton-ik980m` at c2141fe):
- `lines/L20/general_repair.md` (Lemma A, Theorem R);
- `lines/L21/P1_single_tiles.md`, `P2_stepB.md`, `P3_chains.md` (with `docs/referee_11.md` sec. 3, the input list);
- `lines/L21/R2_upper.md`;
- `lines/L24/LAP.md`.

Status refers to `lines/L23/REPORT.md` (table sec. 1). Numbering as in REPORT.md: every theorem-like environment
shares one counter per section. In particular c.isolatetwin is Claim 7.9 and l.otile is Lemma 9.8.

**Status key:**
- OK: the form used is true and has a valid proof (Annals', or Annals' with a fix written in REPORT.md);
- CERT: the form used is true to c <= 1500 [cert], with no complete proof yet;
- OUT: outside L23's scope (sec. 4 of Annals), not line-checked by L23;
- **BLOCKING**: the use is not covered for general c.

## 1. Answers to the four specific questions

1. **c.doubledecomp's triple part when C_4 is C_1's youngest parent** (the 816 ill-posed triples): **not used
   anywhere.**
   - All files use only Q_4^- = S_4^+ (P1 (b), P2 (K1), LAP 5, R2_upper 4.2), which is [proved] (REPORT 5.2).
   - The triples are used only inside Annals' own proof of c.applytop: the rho(F) choices (Q_2^+, T_2^+, T_3^-),
     (Q_2^+, T_2^+, S_3^-) and the touching pairs for P.ints and P.threes. None contains Q_4^+ or S_4^-, so none is
     ill-posed (REPORT 5.2; [cert] C96/B96).
2. **c.isolatetwin's VERTEX form: used once**, in `R2_upper.md` sec. 4.2 step 4(i) ("foot(Q) in int T_0: in the
   general case by Claim c.isolatetwin (vertex form ...)"). P1 uses only the edge form (E).
   - Status: **OK.** In my milestone-3 message I said the vertex form's proof was incomplete. That is now closed.
     The symmetric-curve argument proves the vertex form in the same stroke as the edge form (REPORT 5.4, revised):
     the segment from a square of Q to a square meeting Q at a single corner v avoids the dual curve, because the
     curve never passes through lattice vertices.
   - The proof uses T1 (for C_0 and for (C_1, C_4, C_2, C_3)) and step (ii) of Annals' proof, which says that
     T_1^+ \ Q_4^- and T_1^- \ S_4^+ share an edge.
   - Step (ii) fails exactly in the Ford case, where A and B meet only at corners. This is consistent with L21's Ford
     counterexample to the vertex form.
   - R2_upper only needs the weaker "no square outside T_0 meets foot(Q)".
3. **Lemma 10.2's R/S half: not used anywhere.**
   - L20 cites "Lemma 10.2" only for Lap = 1 on the web (the remark, i.e. the L case).
   - LAP replaces the R/S half by its own pair lemma F (CERT, owned by L24) and states that it does not use Lemma 10.2.
   - P1-P3 do not use the Laplacian beyond the lower bounds listed below.
   - **(M) without the Nbar hypothesis: not used.** LAP's Theorem W uses (M) with Nbar(x) in T0 u T0', and at triple
     points chooses the diagonal pair, which satisfies it. R2_upper's only mention of (M) is a mis-citation, see 3(a).
4. **Def. 9.3 with the printed base value Im(z)/2: not used.**
   - R2_upper sec. 1 uses Im z explicitly (referee 10 erratum), and LAP's c = 1 case uses "the integer quadratic form
     of A_C plus an affine function", which is the corrected value.
   - No project script builds odometers from the printed value: gtiles/ref8 build no odometers, and certodo/ref8
     find them by toppling.
   - The printed sec. 5 base a-vectors are also unused. No project file uses a-vectors from the base data except
     `annals_odo.py`, which uses the corrected ones.

## 2. The table

| # | where | Annals statement cited | exact form used | status |
|---|---|---|---|---|
| 1 | P1 3.1 (a), (c); P3 4 item 1; R11 input 1; R2_upper 4.2 | Lemma 7.3 T1 (tiles are discs; T_0 \ T_i^+- is a tile) | T_1^+- discs (via C_1); A = T_1^+ \ Q_4^- a disc (T1 for (C_1, C_4, C_2, C_3)); T_0 \ T_i^+- a tile (G3, step 4(iii)) | OK (cert 1500; proof correct, T1 for i = 1 needs the symmetric tilde collection, REPORT 5.3) |
| 2 | R2_upper 4.2 step 4(iii) | "Annals' proof of T1 gives" T_0 \ (T_1^+ \ Q_4^-) a tile | union of five tilde tiles is a disc | OK: this is literally the published argument ("any 5 tilde tiles"). [cert] `annals_t1x.py 1500`: all 3752 overlapping circles, both signs, PASS |
| 3 | P1 3.1 (b); P2 (K1); LAP 5; R2_upper 4.2 | c.doubledecomp | Q_4^- = S_4^+ only | OK [proved] REPORT 5.2 |
| 4 | P1 3.1 (b), (e); P2 (K1); R11 input 2 | c.applytop | T_1^+ \ Q_4^-, T_1^-, T_2^+-, T_3^+- belong to one tiling (non-overlap; only overlap is Q) | OK. [cert] 1500 (C77 on L = i Lambda). The proof uses Lemma 6.1 (fixable footprint gap, REPORT 6), Claim 7.5, the well-posed part of 7.6, and the L^+ argument, whose last inference is fixed (P1 Step 2 / REPORT 5.5). |
| 5 | P1 3.1 (d) | c.isolatetwin, edge form (E) | every square sharing an edge with Q lies in T_1^+ u T_1^- | OK [proved] REPORT 5.4, given T1 and step (ii) (cert) |
| 6 | R2_upper 4.2 step 4(i) | c.isolatetwin, vertex form | foot(Q) in int T_0 | OK [proved] REPORT 5.4 (revised), same inputs |
| 7 | P1 Step 2 | proof of c.applytop, "L^+ is a path" | L^+ is one arc of dQ (P1 re-proves it) | OK (P1's own proof; Annals' last inference fixed) |
| 8 | P1 3.1, P2, LAP 5, L20 sec. 6, R8 | T6 / "only overlap is T_1^+ n T_1^-" | subtiles overlap only in Q | OK (follows from c.applytop; [cert] annals_odo E96 overlap check) |
| 9 | P1 3.1 (rho), LAP 6.1 | uniqueness of tiles/odometers up to translation; Lemma 9.5 (l.osym, central symmetry) | rho swaps T_i^+ and T_i^-; x -> h(2cent - x) is an odometer translation | OK. Tiles: immediate from Def. 7.1 by induction. Odometers: [proved] by induction on Def. 9.3. The base (0,0,0,m) maps to (m,0,0,0), which differs by m(1 - y_1 - y_2), affine. Gluing preserves it, since constants are unique given connected intersections. Not separately certified. |
| 10 | P3 4 item 3; R11 input 3; LAP 2 and 5; R2_upper 1 | Thm 7.4 | T_C + Lambda a tiling by discs; exactly 6 neighbours; no vertex in 4 tiles (T3, c > 1); web connectivity; covering | OK ([cert] 1500 T74, T3; proof correct up to the v_0i -> v_i0 typo, REPORT 5.3) |
| 11 | P3 4 item 4; R11 input 4; P1 Laplacian note; R2_upper 1; LAP 1 | sec. 9 subodometer restriction (Def. 9.3) | Lap g_C at int of an iterated subtile = that subtile's own Lap; g_C on foot(S) = g_P(. - t) + affine | OK [proved] REPORT 3.2 (row 1'), given Def. 9.3 with the corrected base value and existence (row 15) |
| 12 | **P1 / P3 / R11 input 5 (G4, G5); R2_upper (LB1)** | **Lemma 10.3, lower bound only (R3)** | Lap g_P >= 3 - k - 1[cent] at k >= 2 points of int T_P, every P | **PROVED for general c, pending referee R14** (was BLOCKING). CERT 1500 (annals_odo L103, exact). Published proof invalid (REPORT 4.2). L24 reduces it to F, (M), K2, (J), (*), all CERT. Owned by L24. |
| 13 | **P3 4 item 6; R11 input 6; L20 Thm R step 2; LAP W; R2_upper (LB2)** | **remark after Lemma 10.2 (web)**, lower bound | Lap g_C >= 1 (LAP: = 1) on the web | **BLOCKING for general c** (narrowly). CERT 1500 (annals_odo WEB). LAP's Theorem W is proved given (M) with the Nbar hypothesis, and (M) is CERT 1500. Its proof needs the diagonal lemma (S2), open, owned by L24 (REPORT 3.3). |
| 14 | P3 4 item 7; R11 input 7; R2_upper 1; LAP 0, 5 | Lemma 10.1 | Lap g_C Lambda-periodic; g_C quasi-periodic with a_i0 = A_C v_i0; growth g <= q_A + o(\|x\|^2) | OK (REPORT 3.1; [cert] L101) |
| 15 | P3 4 item 8; R11 input 8; R2_upper 1 | existence of the integer tile odometers and their gluing (Lemma 9.10, Lemma 9.8 main part, secs. 8-10) | an integer g_C with the tile structure exists | **PROVED for general c given cited Annals lemmas** (in particular Lemma 7.3's T6 layout, generic and Ford: [cited, proof-read; cert to 1500]; T6 is [proved] modulo the Ford/Diamond base (REPORT 11.10-11.12, refereed PASS by R16), and that base is NOT in Annals: it is now [proved] at Ford in the EDGE sense (**lifted per orchestrator, M60; R19 to confirm**; tables 11.14/11.16 proved for all q by CL + R19's SEQ/RT/DD, T6 (b)/(c) by hand; vertex-sense failure at the 4 Ford corners stays a recorded smaller item), with Diamond (11.15) T1-T5/Thm 7.4 for all k (T6 not claimed at Diamond); all refereed PASS WITH FIX with fixes applied: 9.6/9.7 R18, 11.14/11.15 R16, 11.16 and the double decomposition R19 (M57); see REPORT 11.17); referee R14 PASS with fixes for the 8.1 package; 9.6 parts refereed PASS (referee_14 sec. 10). CERT 1500 (annals_odo E96, L101; annals_96fd: every 9.6 pair compatible). **Lemma 8.1: PROVED for every c_i >= 1** (c_i > 1: REPORT 10.7 (CROSS) + L27 (U), (F), (S81c); c_i = 1: literally false, fixed with the unit-string diagonal δ, chosen per occurrence (the role of C_i in C0's gap), not per circle, REPORT 10.8/10.15 (2)-(3); M84 wording per L8 TRELLIS_CHECK sec. 6 item 2; alternative citation Trellis `BoundaryStringConcatenation` (`horientation`) + `UnitOccurrenceOrientationUnique`). Lemma 8.1 offsets: +v_ji and i·v_ik (sec. 3, M84). Referee R14: PASS with fixes; fixes R14-2/3/4/5/7/8 are all written (REPORT 10.7, 10.8, 10.11). **9.8's l.stringpair step: PROVED for every c_i** (REPORT 10.9, 10.11). **Unit-odometer left-lattice adjacency (R14-5): defined and proved compatible** (REPORT 10.11). Proved earlier: 9.7 all i (symbolic), string tiles are proper ancestors, 9.10 gaps (REPORT 3.4), 8.1 offsets. **Lemma 9.6 (REPORT 10.10, 10.12, 10.13)**, as used by otileR's induction, is **proved given the cited T6 layout** of Lemma 7.3 for every circle: generic (symbolic identities, REPORT 9.3); Ford c > 4 (the edge pairs are exactly the non-line figure pairs, so the same identities apply; Ford layout [cited via 7.3/sec. 4, cert to 1500 on all 896]); Diamonds (all k) and c = 4 [proved outright, REPORT 10.12]; corner contacts irrelevant [proved]. |
| 16 | LAP 2 (FD base of W), LAP 5, 6 (FD circles); R2_upper 2 (c = 4) | sec. 4: Lemmas 4.1, 4.2 (Ford odometer and Laplacian), 4.6 (Diamond) | Lap = 1 on the FD tile boundary; FD patterns | M6 (REPORT sec. 9): Ford W base (Lemma 4.2 first clause): OK (complete proof). Ford 10.3 base (moreover values): Annals proof partial, L13 proves the values it uses; [cert] q <= 38. Diamond W base (Lemma 4.6 boundary clause): **CERT only** (k <= 26; 'analogous computations' not written). Diamond interior: OK (DIAMOND.md D0). sec. 4 = sec. 9 patterns [cert] to 1500. |
| 17 | P1 3.2, 3.3; P2; R11 input 2 | Lemma 5.1, p.fordlattice, p.diamondlattice, sec. 5 symmetry reduction | lattice rules; Ford/diamond vectors; tiles in other orientations | Lemma 5.1: OK with the corrected base a-vectors ([cert] L51, 1500; the a-vectors do not enter tiles). p.fordlattice: sign slip, conclusion right. p.diamondlattice: read, not separately certified (its vectors are re-derived in P1 3.3). Symmetry reduction: OUT, as P1 states. |
| 18 | L20 Thm R step 3 | Lemma 4.4 | rigidity implies maximality | superseded by Lemma BR' (R11 fix 3.2); no longer an input |
| 19 | L20 G4 (sec. 2) | Lemma 10.3, exact value | d = k - s + 1[cent] | superseded: R11 sec. 3 shows only the lower bound (row 12) is needed |
| 20 | LAP 1 (Lemma 0) | "tile odometers of one circle are unique up to odometer translation" (sentence after Lemma 9.5) | uniqueness | OK (immediate by induction from Def. 9.3; see row 9) |

### 3(a). Citation slips in our own files (cosmetic)
- `R2_upper.md` sec. 1 justifies the sec. 9 restriction with "L23: Lemma 9.5's 'Moreover' holds with one added
  hypothesis". The restriction is Def. 9.3 (row 11), proved in REPORT 3.2, and does not use (M). Also, 9.5 should
  read 9.8 (my old numbering).
- `general_repair.md` (L20) sec. 6.1 still lists Lemma 4.4 and the exact Lemma 10.3. Both are superseded (rows 18,
  19), and it predates REPORT.md. Its "Lemma 10.2 (Lap = 1 on the web)" means the remark (row 13), not the
  statement of 10.2.
- `general_repair.md` line 216 cites c.isolatetwin as "Q_4^- surrounded by T_1^+ u T_1^-". That is explanatory (F2),
  not an input.

## 3. Line-check of Lemmas 8.1, 8.2, 9.6, 9.7 (rows 11, 15)

The sec. 9 restriction (row 11) itself uses only Def. 9.3 and existence. These four lemmas enter through existence
(row 15) and through (M).
- **Lemma 8.1 (l.boundarystring).**
  - Statement: the offsets e.rioffset, as printed cent(R_i^+) - cent(T_i^-) = v_ki and cent(T_i^-) - cent(R_i^-) =
    -v_ji, and the concatenation of strings.
  - The offsets (corrected M84; this text was pre-M6 and carried the paper's typo; L8 TRELLIS_CHECK sec. 6 item 1):
    - cent(T_i^-) - cent(R_i^-) = **+v_ji** (typo e.rioffset, REPORT 9.4);
    - cent(R_i^+) - cent(T_i^-) = **i·v_ik**, which is -v_ki for i = 1 and +v_ki for i = 2, 3, by the genealogy sign
      v(child, parent) = i·v(parent, child);
    - slopes: the a-offsets the same way, R^+ - T^- = i·a_ik.
    - [proved, symbolic] in `annals_strings_sym.py` / `annals_96sym.py` (REPORT 9.4). Reproduced: L8's
      `tools/trellis_recon/o81sign.py lines/L23` gives exactly these for i = 1, 2, 3 (rerun M84, output identical to
      `o81sign.log`). They agree with Trellis `BoundaryStringConcatenation` (i·v_ik, v_ji).
    - `annals_fig.py` does NOT build its R tiles from these formulas: it uses the e.leftdecomp shifts of T_i^± by the
      v_i0 (R_i0 = T_i^+ + v_k0, R_i1 = T_i^+ - v_j0, R_i2 = T_i^- - v_k0, R_i3 = T_i^- + v_j0; `annals_fig.py`
      l.41-46). Its match with the figure certifies the e.leftdecomp layout, not the e.rioffset formulas. (Corrected
      M84, L8 sec. 6 item 1; the earlier sentence was wrong.)
  - The concatenation: the Pick argument (a lattice triangle of area det/2 contains no other lattice point) is
    correct.
  - The step "the concatenation fails only if the triangle contains another centre" uses the string definition's
    left half-plane condition and uniqueness of strings. Plausible, not written out.
    - **Superseded (M84 note).** That reduction is wrong as stated (REPORT 10.3) and is not used. The concatenation
      is proved in REPORT 10.7 (c_i > 1, (CROSS) + L27 (U), (F), (S81c)) and 10.8 / 10.15 (c_i = 1).
    - At c_i = 1 it is not a planar lemma about a fixed graph: the unit string graph is the grid plus ±δ, and δ
      depends on the occurrence (the role of C_i in C0's gap: δ = ±v(U, C_i), U the other unit circle; each unit
      circle plays both roles; REPORT 10.15 (2)-(3)). This agrees with L8's witness (`witness.log`, root (4, 1+4i):
      the (1,1) string uses (1,1), the (1,1+2i) string uses (1,-1)) and with Trellis's
      `UnitOccurrenceOrientationUnique` (orientation per occurrence (q, i, side)). Alternative citation for the whole
      step: Trellis `BoundaryStringConcatenation` with its `horientation` hypotheses plus
      `UnitOccurrenceOrientationUnique`.
  - Verdict: correct with a thin step.
- **Lemma 8.2 (l.stringpair).**
  - Uses that the touching graph of T_0 + Lambda is the triangular lattice (Thm 7.4, six neighbours, faces = touching
    triples). The affine straight-line drawing and the face sequence along the segment are correct.
  - Consecutive faces share an edge (touching tiles, one per string) or a vertex (a tile in both strings).
  - The joining path through the intersection of the interiors is asserted. It is valid when consecutive rho(F) are
    joined inside one touching pair, which T3 gives.
  - Verdict: correct in outline.
- **Lemma 9.6 (l.induct-adjacency).**
  - The reduction (the R_i^t cover dT_0 by T4 and Lemma 6.1; T6 restricts the pairs) is correct.
  - "It can be checked by hand using the lattice rules that such pairs are left- or subtile-lattice adjacent" is not
    written out.
  - Its content for the pairs that occur is [cert] (`annals_96.py 1500`: 18,456 S-pairs, 6,152 R-pairs, 6,152 seam
    pairs).
  - Verdict (revised M13, REPORT 10.10): true for generic circles [cert to 1500]. The lattice computation is now
    written out symbolically (REPORT 9.3) for the touching pairs of the figure. FALSE for Ford and Diamond tiles
    (L25: corner contacts at Ford tiles, unit-unit edge contacts at circles with two unit parents). All failing pairs
    are still compatible [cert to 1500], which is what otileR needs.
- **Lemma 9.7 (l.odomboundarystring).** See REPORT sec. 7: i = 1 correct, i = 3 correct as an induction, i = 2
  "similar" (by the 2 <-> 3 symmetry of the rotation, routine). "Interior string tiles are proper ancestors" is
  asserted after Lemma 8.1, not proved; it is consistent at every seam point to 1500.

None of these is a false statement. The thin steps are routine and do not affect the restriction (row 11), which is
proved from Def. 9.3 directly.

## 4. Bottom line
- **BLOCKING for general c:** rows 12 and 13 (owned by L24). Row 15 is resolved after M17: proved given cited Annals lemmas (Lemma 7.3 T6, generic and Ford), with the 9.6 parts not yet refereed. Original reasons for rows 12, 13 and 15: the lower bound of Lemma 10.3 (R3), and the web value (via (M)'s
  diagonal lemma (S2)). Rows 12 and 13 are owned by L24; row 15 (Lemma 8.1 concatenation) by L23. All three are [cert] to 1500.
- Every other cited input is OK, or superseded, or OUT (sec. 4, for which Ford (a2) has an independent proof).
- None of the ill-posed or false Annals statements (c.doubledecomp's 816 triples, Lemma 10.2's R/S half, (M) without
  Nbar, Def. 9.3's printed base, the printed sec. 5 a-vectors) is used anywhere in our proof.

## 5. Row 15 final: exactly what the existence proof cites from Annals (M19)
Line numbers are in the arXiv LaTeX of 1309.3267v4 (gamma.tex). "Proved here" refers to REPORT sections. Everything
not listed is proved here or by L27.

**Cited (statement used, Annals' proof proof-read, [cert] to c = 1500):**
1. **Lemma 5.1, the lattice rules** e.lattice (l.898-907), including **e.lattice.determinant** (l.907).
   - Used for the sign in 10.7 (R14-2) and throughout the symbolic identities.
   - Base data corrected (REPORT sec. 2 errata).
   - [cert] L72, L101.
2. **Lemma 6.1, topological** (l.1089). Used only inside Lemma 7.3. Proof correct with a fixable gap (REPORT sec. 6).
3. **Lemma 7.3, tiling** (l.1458), the parts used:
   - **T1** e.tarea (l.1462): tiles, area, T_0 \ T_i^± a tile;
   - **T2** e.t90: 90-degree symmetry, used for sigma(T0) = T0^i (10.9);
   - **T3** e.ttile (l.1469): the touching triple T0, T0 + v_i0, T0 - v_j0, and "no vertex in 4 tiles" for c > 1;
   - **T4** e.ttouch1 (l.1472) and **T5** e.ttouch2 (l.1475): R^± touch T0 and T0^i (10.9 step 4, 10.10);
   - **T6** e.tgooddecomp (l.1478): the pair-list completeness behind Lemma 9.6, generic circles. **M30: [proved] inside the joint T1-T6 induction (REPORT 11.5-11.10: Claims 7.5/7.6 symbolic, Lemma 6.1-EDGE proved (literal 6.1 is FALSE, 11.6), P3/P4/P6), modulo the Ford/Diamond base only** (M35-M42). R16 referee_17 secs. 7-8: (R) PASS; Claim 7.9 is proved from the IH by strong induction on c0. **Ford/Diamond base: NOT in Annals** **Erratum (M47, R16 referee_17 sec. 11.3): T6's first clause as printed (vertex/footprint sense) is FALSE at Ford circles with q2 >= 2, at exactly 4 single-vertex corners (T1+/R22, T1-/R20, T2+/R13, T2-/R11), 376/376 per frame class to 1500. The EDGE sense holds and is the sense every audited consumer uses (R16 audit; L25 CHAINS/(DF) and the 9.10/10.3 texts: audit in progress).** Diamond table: [proved] given 9.7 (refereed R18, PASS WITH FIX, applied M50). (R16 sec. 9: sec. 4 proves only odometer statements). It is [cert to 1500]; symbolic tables: Ford T1-T5, Thm 7.4 and T6 (EDGE sense) done (REPORT 11.14); Diamond T1-T5 and Thm 7.4 done for all k (REPORT 11.15; T6 not claimed at Diamond); frame equivariance (LAYOUT (i)) [proved] in REPORT 11.16 (M44). Referee status of every input of the base tables: REPORT 11.17. Refereed (M57): 9.6, 9.7 (R18); 11.14/11.15 (R16); 11.16 and the double decomposition (R19: CL premise, signed SEQ, RT, DD proved for all q; T6 (b), (c) by hand). 11.20 is with R20. The T1/T2 gaps of REPORT 5.3 are closed (M33). Scope: both orientations and one unit parent (REPORT 11.11). ~~Row 15 keeps T6 at [cert] for the Ford/Diamond base until its tables are complete~~ (referee_16 sec. 6). **Lifted per orchestrator (M60); R19 to confirm:** the Ford tables are proved for all q (CL, SEQ, RT, DD by R19; T6 (b), (c) by hand, 11.14), so T6 at Ford in the EDGE sense is [proved]. The vertex-sense failure at the 4 Ford corners (11.14 erratum) stays a recorded smaller item. T6 is not claimed at Diamond (11.15).
   - All [cert] `annals_tiles73.py 1500`. Proof correct with fixable gaps (REPORT sec. 5).
4. **Thm 7.4 / t.Lambdatiling** (l.1489): the tiling T_C + Lambda_C, 6 neighbours, touching = simple induced path
   (l.1083 convention).
5. **Lemma 9.2, gluing** (l.1805), with Def. 9.1 d.comp (l.1800). Proof correct with typos fixed (REPORT sec. 7).
6. **Sec. 4, Ford and Diamond tiles and odometers**: fordodo, fordlap, diamondodo, diamondlap (l.519, 590, 760, 788),
   via s.degenerate (l.445).
   - Identified with Def. 9.3 symbolically (REPORT 9.6-9.7).
   - Used for the Ford LAYOUT (10.14) and the Diamond SHAPE (10.12).

**Annals statements used only in corrected form (correction proved here):**
- Def. 9.3 d.O0 (l.1815): base value Im z.
- Lemma 8.1 l.boundarystring (l.1733): G1 strings for c_i = 1 (10.8), concatenation proof replaced (10.7 + L27).
- Lemma 8.2 l.stringpair (l.1762): c = 1 case (10.9).
- Lemma 9.6 l.induct-adjacency (l.1890): false at Ford/Diamond. Used in the corrected form of 10.10, 10.12, 10.13.
- Lemma 9.7 l.odomboundarystring (l.1924) (9.4, 10.8).
- Lemma 9.8 l.otile (l.1986): l.1999 sentence repaired (10.9, 10.11).
- "Left-lattice adjacent" (l.1855): extended to unit odometers (R14-5).
- l.otileR (l.2025) and l.hasodom (l.2032): as in Annals, given the above.

**Refereeing status (R14 sec. 10).** Row 15 PASS. R14 cites, without refereeing, the Diamond SHAPE / sec. 4 = Def. 9.3
identification (REPORT 9.7, [proved] symbolic in k). **REPORT 9.7 has not been independently refereed.**

**Mirror-circle labels (M38, referee_17 sec. 2.3).** T6, Fig. f.righttile and Claim 7.7's G are *label* statements.
At a mirror circle (c(P1) > c(P3) > c(P2) in clockwise slot order) they hold only in the φ-transported labels:
slots 2<->3, R index (1,0,3,2), or σ∘φ. T6's first clause read literally fails there (176/176). Downstream consumers
that must transport labels at mirror circles:
- Lemma 9.6 pair-list completeness (REPORT 9.3/10.10);
- Lemma 9.10;
- Lemma 10.3;
- L21's (T7) successor recursion.
Already transporting: `annals_succ.faces`, `annals_rho.py --mirror`, `annals_76sym.py --mirror`,
`annals_mirror_sym.py`. Not audited: the 9.6 scripts (`annals_96*.py`), which use their own figure pair lists. They
were certified on all circles to 1500 against real tiles, so their *conclusions* hold. But any text citing "T6's
figure pairs" at a mirror circle means the φ-image.

**Scope point (closed in M21).** T6 is stated under c_1 >= c_2 > 1, so it does not cover Ford circles whose second parent
is a unit. For those, Lemma 9.6 as otileR uses it is now **[proved] for all q without T6** (REPORT 11.4,
`annals_96fordunit.py`: affine chains plus an exact block-separation criterion).
