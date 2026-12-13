# Referee 25 (R24): L27 PCHAIN.md, Theorem (P-chain), its audit, and pchain_check.py

Target: `lines/L27/PCHAIN.md` and `lines/L27/pchain_check.py` at 4026dd4 (branch head 16359ff). Brief: docs/lines.md
"R24". Files: `analysis/referee_25/`. Item 3 was written and committed (4487c6d,
`analysis/referee_25/item3_before_2_49.md`) before I read JC.md 2.49.

## 0. Verdicts

| item | verdict |
|---|---|
| 1. Theorem (P-chain), as written | **FAIL in step 5, two citation gaps in step 6.** Repairable from inputs that are already proved (fixes F1-F3). With the fixes: **PASS WITH FIX** |
| 2. Audit: (R1), (R1-base), (W2_g), ct_predict, (Ω) closure enter only through (T7-g) | **PASS WITH FIX** (see 2.2; the (EF-4) slope/lattice status there is outdated, corrected in sec. 7.3) |
| 3. Dependencies after (P-chain) | none of the three README open statements is consumed on the path to (FS)/(N1)/JC, given F1-F3. What else stays on the path: sec. 7.3 (corrected) |
| 4. pchain_check.py | reruns byte-identical (1500), counts agree at 300/600. **FAIL as a gated certificate**: no verdict is gated; every mutant exits 0 with no FAIL line |

## 1. The proof, step by step

Independent check used throughout (`r25_pchain_detail.py`, a copy of pchain_check with two added records): for every
chain, (i) the bottom of A's tower computed directly from Def. 9.3 pieces (no chain), and (ii) at every terminal, the
kind and curvature of Q_n and A_n, kind and parity of the instance, and whether A_n splits with equal signs.
Gate `r25_gate.py`. Logs `r25_pchain_detail_600.log`, `r25_pchain_detail_1500.log`, `r25_gate.log` (PASS).

**Result [cert to 1500]:** the tower bottom is a Ford piece splitting x into two same-sign pieces in 12,304 / 12,304
chains (c = 4: 3,952; c > 4: 8,352). So the theorem's conclusion holds on the data. The issues below concern the proof.

### Step 1 (tower walk; transfer lemma + touching cover, W2.md 10.12): PASS
Source says exactly this: (I_j) ⟹ (I_{j+1}) and A_{j+1} = A_j or a Def. 9.3 piece of A_j, given canonical (R2) at the
step and Lemma 7.3 T4/T5 (IH) in the 6.1-EDGE sense. Level-0 passage for A = T1± is in 10.12 "Base". Status: proved,
R20 PASS WITH FIX (referee_21 sec. 10, cover corrected). Scope: generic, mirror and one-unit-parent Q, since it only
uses P1/P2/P4 and (R2), which are cited at that scope (11.20). Data: N1-N3 and "A_j on tower" 24,816 / 24,816.

### Step 2 (rows used; DT2(b) 10.16 + referee_22 sec. 1.6; canonical (R2) L23 11.18, M51-M56): PASS
- DT2(b): proved for every generic Q, Annals or mirror, at most one unit parent (R21, referee_22 sec. 1.0, C1-C7, with
  the fixes listed there: cite 11.20 for one unit parent; the C3 reason). The overlap junction faces go to the T5 face
  of the opposite sign, which is still T5, s even. So every non-terminal row is T4 odd s (P2) or T5 s even (P1).
- Canonical (R2) on exactly these rows: Prop. A + input (a) + Lemma B + 6.1-EDGE + (F2), R15 PASS; P4 at mirror and
  unit-parent Q is 11.20 (R20). Matches PCHAIN's use.

### Step 3 (termination): PASS WITH FIX (F4, citation)
"Centre curvature strictly decreases" has no citation. It follows from P1/P2 (the source instance of a face of G(Q) is
centred on a parent of Q, so of smaller curvature). Cite it.

### Step 4 (G'; 10.14 step 3): PASS
10.14 step 3 says a generic piece is never a member of a Ford or Diamond instance (members are T_Q and parent
placements). Then the generic tower pieces lie above A_n, and A_n holds both squares, so none splits. The step also
needs "no generic piece below a Ford or Diamond piece". 10.14 step 2 gives the Ford case; the Diamond case (D_k's pieces
are D_{k-1}, units, and at k = 1 the c = 4 tile; L23 11.15) is not written. Minor: add it.

### Step 5 (D'; 10.14, DT1 10.15, L24 Lemma 10.4): FAIL as written (F1)
- PCHAIN: "At a Diamond terminal, A_n is a Diamond at a pole (DT1)". **False in 1,712 of 3,472 Diamond-terminal
  chains at 1500** (448 / 960 at 600). There Q_n is one of the two c = 12 Diamonds and A_n is the **c = 4 Ford tile**,
  which splits at x (T4 s odd 128, T5 s even 1,584; all same-sign; A_n is the tower bottom).
- DT1 says nothing about a Ford member. Step 6 covers Ford terminals only. So these chains are covered by no step.
  pchain_check records this case (`terminal: kind of A_n F, terminal Q Diamond 1712`) but never checks its signs.
- **F1:** cite L23 11.21(b) (proved, finite; R21 PASS WITH FIX, referee_22 sec. 2.6). Its log
  `annals_ef4_diam_1500.log` lists the same-sign splits with U = the c = 4 tile exactly at T4 s ∈ {1, 3} and T5
  s ∈ {0, 2}, and 12 opposite-sign combinations at the other parities. DT2 gives the first class, so A_n splits
  same-sign. The "first Diamond at a pole" half of (D') is unaffected.
- The other parts check: (E1)/(E2) exits are 10.14 (R20 PASS); DT1 is 10.15 (proved given AFF, SHAPE, SPLIT; R20 PASS,
  referee_21 sec. 12a). L24 Lemma 10.4 (`dcz3.py`): source says exactly "a pole descends pole to pole to the c = 4
  tile, whose poles are its same-sign seam ends (via fordiface)". Rerun byte-identical (`dcz3_rerun.log`). **Status:
  machine-proved, no referee report names it** (grep of docs/referee_*.md for dcz3 / "Lemma 10.4": none). The JC
  table calls it [proved] too. Data: the 1,760 Diamond-A_n chains all bottom out in a same-sign c = 4 split.

### Step 6 (F'; L23 11.21(a), annals_ef4_sym.log): PASS WITH FIX (F2, F3)
- Correct as far as it goes: CLAIM P (U is a Q copy), and the per-combination list gives same-sign splits exactly at
  T4 s odd and T5 s even, both partners. R21 PASS WITH FIX.
- **F2 (scope, ROOT4):** 11.21(a) is for r = q1/q2 > 1 only, i.e. Ford Q with c > 4. 480 of the 8,832 Ford terminals
  at 1500 (288 at 600) have Q_n = c = 4 (ROOT4), which (a) does not cover (R21 referee_22 sec. 2.4 found exactly this
  gap in 11.21). Cite 11.21(d) (`annals_ef4_root4_300.log`; second check `r22_ef4_c4ford.py`). Its log has the same
  parity rule (same-sign at T4 s odd, T5 s even; 12 opposite-sign combinations otherwise; 144 such faces exist at 600,
  R21's census), so the parity filter is load-bearing there.
- **F3 (frame):** the s in `annals_ef4_sym.log` is s', the rotation after pulling the instance back to Q's canonical
  frame by a D4 map g. PCHAIN reads it as the instance's s without comment. It is fine, since g R g^{-1} = R^{±1} for
  every g in D4, so parity is preserved, but say it.
- "Pieces above A_n are not split": trivially true, since A_n holds both squares. PASS.

### Remaining cited inputs
Lemma 7.3 T4/T5 (IH) with 6.1-EDGE: cited as in 10.12; that is the Lemma 7.3 re-proof, modulo its Ford/Diamond
base tables (README), a dependency PCHAIN shares with the whole route.

## 2. The audit

### 2.1 Every use found
Searched `lines/L21/JC.md`, `lines/L24/*`, `lines/L26/*`, `docs/paper/*`, `README.md`.
- **JC.md:** (W2_g) and ct_predict appear in 2.23-2.26 (engines), 2.31 ("v_U ∉ 𝒜 ⟹ (W2_g), so ct_predict applies"),
  2.34 table ((T7-g) row). (R1)/(R1-base) appear in 2.31-2.35, 2.44 ((B-F) = Ford case of (R1-base)), 2.46-2.47
  (Lemma C supplies the (R1) premise). (Ω) closure: 2.26 (cert) and 2.35 (reduction (R1) ⟸ (R1-base) + closure).
  All of these feed (T7-g) or (B-F). (T7-g) feeds (P)(G), and (P) feeds L24 Thm 10.3 and JC (2.34 "Consequences").
- **L24 LAP.md:** sec. 10.4 Thm 10.3 consumes (P) and (B); sec. 14 is proof attempts at (R1-base), (B-F). One
  ct_predict use (14, D1/D2) is inside an (R1-base) attempt. `r1probe.py`, `jcorner.py`, `c4line.py`: probes.
- **L26:** `r1_cmp.py`, `p_cert.py`: certificates only. **paper / README:** status rows (paper rows 26-31).

### 2.2 What the consumers need
- L24 Thm 10.1 needs only the split level and that it is a same-sign Ford seam end ((FS); step 1 of 10.1 is purely
  about the tower). Thm 10.2 ((W2) ⟹ no Diamond split) is replaced by (D').
- JC 2.1/2.2 need A' (the deepest piece holding both squares), its split children, and (E) = (EF-4).
- (EF-4)'s tile part at chain terminals is 11.21 (a), (b), (d) (and (c) at centres). The world statement (two-tileness
  of A's world, or that the next state is a string tile R^l) is used by nobody except inside (T7-g) and (B-F) themselves.
- So the audit holds: (P-chain) + F1-F3 supplies everything (T7-g) and (B-F) gave to (P), (FS), (N1) and JC.
- **FIX:** PCHAIN sec. 2 says "(EF-4) tile part ... unchanged". The (EF-4) **lattice** clause (hand sketch, "not
  claimed") and **slope** clause (OPEN, 11.22) are still consumed by JC [**outdated: I read 11.21's status line; 11.24 (R20 PASS) and SINST (R22) supersede it, see sec. 7.3**]. PCHAIN should say so, so that nobody reads
  "off the critical path" as "Lemma 10.3 closed".

## 3. Dependencies after (P-chain)

**My answer** (committed before reading 2.49):
- **(R1-base):** not consumed. Its only consumer, (T7-g), is replaced by (G').
- **Canonical (R2) on even-s T4 rows (JC 2.34):** not consumed.
  - Chains never use such a row (DT2(b), proved). The gate confirms 0 even-s T4 rows in 12,304 chains.
  - Base states: junction faces are T4 with s odd (P2).
  - c4 = 0 centres: no chain (word F; c4z3, 11.21(c)).
  - Diamond exits: L24 10.4 is a layout argument with no successor faces.
  - Even-s T4 instances do occur at terminals (11.21 tables; opposite-sign faces at ROOT4 and c = 12), but no
    junction chain reaches them.
  - It is consumed only if L21's string-tile trace (2.34) is kept as the route.
- **Ford base c4 > 0 (B-F):** not consumed. Ford-A junctions run the same chain (Ford terminals: 11.21(a)/(d); c = 12
  terminals with A_n the c = 4 tile: 11.21(b), F1).
- **Still on the path:** the (EF-4) lattice and slope clauses (JC), PCHAIN's F1-F3, and the unrefereed L24 Lemma 10.4.

**Comparison with JC 2.49** (674ca66). 2.49 is not a post-PCHAIN dependency audit. It proves 2.34's even-s T4 step
for L21's own route, given one [cert] input (the successor face is one of the 8 Claim-7.5 faces). Its consumer list
((T7-g), (R1) at U, (R1-base), (T7-D), (T7-F)) agrees with mine. It also agrees that (EF-4) is the only consumer
needing actual pieces, and that (EF-4) is not an even-s step. No factual disagreement. One difference of framing:
2.49 shows that even-s T4 rows **are** reached on L21's trace, while PCHAIN's chain never reaches them. So the
two routes are different objects at the same x, and "even-s T4 is off the path" holds only for the PCHAIN route.

## 4. pchain_check.py

- **Reruns** (clean `git archive HEAD lines`): 1500 is byte-identical to `pchain_check_1500.log` (51 s). 300 and 600
  have no committed log. Their counts agree with ydeep and f1_omega2 (3,360 chains at 600; Ford 2,400, Diamond 960).
  Logs: `pchain_rerun_300.log`, `pchain_rerun_600.log`.
- **Mutants** (`r25_mutants.sh 600`, log `r25_mutants_600.log`):
  - M1, sign relabel: 2,400 Ford terminals read "signs same False".
  - M2, parity rule flipped in the row classifier: "even-s T4 used: True".
  - M3, a cited input broken (annals_succ.instance returns s + 1 for T4): "even-s T4 used: True".
  - M4, lattice test removed from the successor matcher: 1,168 chains are silently dropped as UNMATCHED.
  - **pchain_check exits 0 and prints no FAIL line in all four.** Each mutant shows up only by diffing logs. My gate
    FAILS on all four and PASSES on the unmutated runs.
- **Ungated claims** (the script asserts nothing; it has no RESULT line):
  - Every chain ends at a terminal: not checked. UNMATCHED and the 40-level cap both drop a chain silently.
  - "Ford split signs same" counts only chains with two holders. It is never compared with the Ford-terminal count.
  - "No even-s T4 / overlap row": printed, not asserted.
  - Counts > 0 per category: not asserted. At 300 there is no non-terminal T5 row, so my strict gate flags that.
  - Diamond-terminal Ford A_n splits (F1): not checked at all.
  - The pole descent below a Diamond A_n: not checked.
- **FIX:** add a gate like `r25_gate.py`, plus the tower-bottom and Diamond-terminal records of `r25_pchain_detail.py`.

## 5. Fix list for L27

- F1: in step 5, treat Diamond terminals with A_n the c = 4 tile, citing 11.21(b) and its parity listing.
- F2: in step 6, cite 11.21(d) for ROOT4 terminals.
- F3: in step 6, add the D4 parity-invariance sentence.
- F4: in step 3, cite P1/P2 for termination.
- In step 4, add the Diamond-pieces sentence.
- In sec. 2, mark the (EF-4) lattice and slope clauses as still open.
- Mark L24 Lemma 10.4 as not yet refereed.
- Gate pchain_check.

## 6. Addendum: PCHAIN changes up to 18c11ca (87185d1 gates and sec. 5; a41a6ca step-2 coverage), and JC 2.50/2.51

Sec. 1-5 above referee 4026dd4. The terminal-step citation fixes L27 announced are not in 18c11ca. **F1, F2 and F3 are
still open.** 18c11ca's PCHAIN still says "At a Diamond terminal, A_n is a Diamond at a pole".

**6.1 Gates (87185d1): item 4 now PASS WITH FIX.**
- Rerun from `git archive 18c11ca lines` at 1500 is byte-identical to the committed log, RESULT PASS
  (`pchain_rerun_1500_18c11ca.log`). So is `dt2b_coverage.py 1500`.
- My four mutants against 18c11ca (`r25_mutants_600_18c11ca.log`) all print RESULT FAIL now: M1 sign relabel, M2
  parity flip, M3 annals_succ s + 1, M4 matcher without the lattice test (UNMATCHED trips "every chain terminal").
- Still ungated:
  - the 1,712 Diamond-terminal chains with a Ford A_n (F1): their split and signs are not checked;
  - N1-N4 are printed, not gated;
  - the descent below a Diamond A_n is not checked;
  - the process exits 0 on FAIL, so only the RESULT line signals a failure.
- `dt2b_coverage.py`: "Other class never occurs" is read off the log. No gate asserts it.

**6.2 Step-2 coverage (a41a6ca), the orchestrator's open question: PASS.** The successor-face names on the 6 faces
(4 junction faces to the 2 T5 faces, T5 to T5) are proved by DT2(b) at every **non-terminal** Q on a chain:
- such Q are generic, in Annals or mirror order, with 0 or 1 unit parent (dt2b_coverage 1500: all 4 classes, all 6
  faces witnessed, nothing else);
- Annals order: `dt2b_sym.py` plus R21 1.4;
- mirror order: R21 1.6;
- one unit parent: the same curvature-free identities, plus 11.20 (R21 C7 FIX applied);
- R21 1.6's mirror search left out the faces with Q/S members. That is harmless only via P4 (distinct ρ mod L_Q, so a
  match names the successor). Cite P4 at mirror Q (11.11/11.20) there.

At terminal Q, DT2(b) is not needed: the terminal instance's kind and parity are fixed by P1/P2 one level up. Agreed.
So JC 2.50's "[cert to 1500]" face-graph closure is [proved via DT2(b)], given P1/P2/P4 at these Q and the IH.

**6.3 PCHAIN sec. 5 and JC 2.50/2.51 against my item 3 (written first, 4487c6d): agree.**
- All three conclude that no even-s T4 row is consumed on the junction route, and that the c4 = 0 centre has no (R2)
  step.
- 2.50's consumer table adds rows 7-9: the transfer lemma, the (EF-4) tile part, and (S-inst). These need the
  **non-U members as actual pieces**. On the chain route they are only ever produced by T5 and odd-s T4 steps, which
  L23 proves with full identification.
- R21's ruling on 2.49 (referee_22 sec. 5.1) counts even-s faces that step into Ford terminals: 1,372 at 600. It does
  not say whether a (P) trace takes such a step. DT2(b) answers that: no junction chain does. So R21's FAIL bites
  L21's own 2.34 route, not the PCHAIN route. No disagreement.
- Still on the path, as in sec. 3: the (EF-4) lattice and slope clauses ((S-inst), 11.22), F1-F3, and the unrefereed
  L24 Lemma 10.4.
- PCHAIN sec. 5's caveat says it did not audit JC after 2.45. I did (2.46-2.49 consumers, sec. 2): nothing further
  consumes (R1)-type or even-s inputs.

## 7. Closing check at 1a2f614 (PCHAIN addendum sec. 6, 40e0d2c and 955bb34)

**7.1 Fixes.**

| fix | status | reason |
|---|---|---|
| F1: Diamond-centred terminals with A_n the c = 4 Ford | **CLOSED** | A2 gives the three-way case split at Q_n (Ford; Diamond with A_n Diamond; Diamond with A_n the c = 4 parent) and cites 11.21(b) with its parity dichotomy (12 same-sign / 12 opposite-sign). The counts match my independent run (T4 odd 128 + T5 even 1,584 = 1,712), and a new gate covers them. Sec. 1 step 5 is left as first written, and A2 is marked as its correction. |
| F2: ROOT4 terminals | **CLOSED** | A1 cites 11.21(d) (r22_ef4_c4ford). The Remark is corrected: the other parity gives an opposite-sign split at c = 4, not a one-owner. 480 matches my count. |
| F3: s' in 11.21(a)'s canonical frame vs the instance's s | **OPEN** | Not addressed. The one-line fix stands: for g in D4, g R g^{-1} = R^{±1}, so the parity of s is preserved. (A1 and A2 do not need it: 11.21(b) and (d) enumerate real tiles with real s.) |
| F4: termination citation | **OPEN** | Step 3 still has no citation. Cite P1/P2: the source instance of a face of G(Q) is centred on a parent of Q. |

A3, which makes the transfer step's (R2) instance explicit (row fixed by DT2(b) applied to F_j), is correct and
answers R21's 2.49 point for this route. (F2) is restored in the inputs list. The step-4 Diamond-pieces sentence is
still missing (minor).

**7.2 Gates and mutants at 1a2f614** (`r25_mutants.sh 600 1a2f614`, log `r25_mutants_600_1a2f614.log`).
- Clean baseline: RESULT PASS.
- M1-M4: RESULT FAIL each (sign relabel, parity flip, annals_succ s + 1, matcher without lattice test).
- New M5, aimed at the new gate (Diamond-centred Ford A_n sign test inverted): RESULT FAIL.

Against my sec. 4 list:
| item | status |
|---|---|
| UNMATCHED and the 40-level cap | gated, via "every chain terminal" (terminal = started, no UNMATCHED; a capped chain is not terminal) |
| signs vs counts | gated: every Ford terminal splits, 0 opposite-sign, > 0 witnessed |
| no-even-s | gated, with rows witnessed |
| Diamond-terminal Ford splits | gated (A2). Nit: the gate does not assert that A_n has c = 4; it only puts c in the label |
| category counts > 0 | gated for Ford rows of both kinds, E1/E2, and Diamond-Ford. Not per row type: a non-terminal T5 row is not required, which is fine, since it is absent at 300 |
| pole descent below a Diamond A_n | **still ungated** (it is L24 10.4's content; my r25_pchain_detail tower-bottom check covers it, 12,304/12,304) |
| N1 | enforced by a crash at `(n,) = own` |
| N2-N4 | printed, not gated |
| exit code | still 0 on FAIL, so only the RESULT line signals a failure |

**7.3 Correction to sec. 2.2 and sec. 3 (slope and lattice clauses).** My "lattice clause not claimed / slope clause
OPEN (11.22)" came from 11.21's status lines. That is an older status:
- 11.24 (S-id) now gives the lattice clause [proved] (EDIR + LINE + PAIR), and the slope clause [proved given
  (S-inst)] at Ford c > 4, Diamond c = 12 and ROOT4 terminals; at the c4 = 0 centre it is [proved] outright. R20
  passed 11.22-11.24 (referee_21 sec. 15, two wording FIXes).
- (S-inst) along traces is L27 SINST sec. 2. R22 passed it with all six fixes CLOSED (referee_23 sec. 8).
- What R22 did not cover: SINST sec. 4 ((S-trace), Lemma F) and the `--mutant-R` control, added after its review.
- So on the chain route the (EF-4) lattice and slope clauses at chain terminals are proved given cited inputs, with
  SINST sec. 4 not yet refereed.

**What does stay open, and I missed it in sec. 2.2/3:** PCHAIN A4.
- In the 1,760 chains with a Diamond A_n at a Diamond-centred terminal, the first split lies **below** the chain
  terminal (L24 10.4's c = 4 block). So 11.21 does not supply its (EF-4) partners.
- My sec. 2.2 said "(EF-4)'s tile part at chain terminals is 11.21". That is true, but it does not cover these splits,
  which are not chain terminals. JC needs partners there.
- Status: OPEN as proof, [cert] via f1_ef4 to 600 (L24 owns it).
- Corrected list of what stays on the path after (P-chain):
  - (EF-4) at post-Diamond c = 4 splits (A4), the whole clause;
  - F3, F4 (write-up);
  - L24 Lemma 10.4 (now with R25);
  - SINST sec. 4 (not refereed).
- My answer to item 3 (none of the three README statements is consumed) is unchanged.

## 8. Final check at 4329785 (PCHAIN sec. 7)

- **F3: CLOSED.** It states s' ≡ ±s mod 4 from g R g^{-1} = R^{±1}, and applies it to the 11.21(a), (b) and (d) tables.
- **F4: CLOSED.** By P1/P2 the source instance is centred on a parent of the face's circle (C2 for junction faces, C1
  for T5 faces), and curvatures are positive integers that strictly decrease.
- **Step-4 sentence: CLOSED** (L23 11.15: D_k's pieces are D_{k-1}, the units, and the c = 4 tile at k = 2).
- **Exit code: confirmed.** `r25_mutants.sh 600 4329785` (log `r25_mutants_600_4329785.log`): the clean baseline
  exits 0, and M1-M5 each exit 1.
- **Nit:** sec. 7 still calls the (EF-4) lattice clause "hand sketch, not claimed (11.21 Status)". L23 11.24 now
  proves it (EDIR + LINE + PAIR; R20 PASS, referee_21 sec. 15). Cite 11.24.
- Still open on the path, outside this note: (EF-4) at post-Diamond c = 4 splits (A4; L24 LAP 14.9, R25 refereeing),
  L24 Lemma 10.4 (R25), and SINST sec. 4 (not refereed).

Final verdict on (P-chain) at 4329785: **PASS**, given the cited inputs as listed in PCHAIN sec. 7. The bypass of
(R1-base), the (Ω) closure, (W2_g), ct_predict, (B-F, c4 > 0) and even-s (R2) is real.
