# L26: (DF-a), the corner-only Ford patterns of DIAG's SPLIT step

Assignment (orchestrator, after 8112b35). L25's ledger (CHAINS.md secs. 0.3 and 2.5) splits (DF) into two parts:
- **(DF-b)** = (CC') ⟺ (N1), treated in DF.md;
- **(DF-a)**: every corner-only Ford pattern that DIAG / DIAG' uses in a SPLIT S-step satisfies its L/S identity.

L25 calls (DF-a) a finite sympy check that has not been done. This file does it, and finds that (DF-a) has no content
at c > 4.

Labels: [proved], [cert] (script, range, log), [cited].

## 1. Result

| item | status |
|---|---|
| Corner-contact S-patterns of Ford circles with c > 4 | exactly 4 per line slot (8 in all), each occurring at every Ford circle of its slot; [cert] c <= 600 (`dfa_check.py`) |
| Their relation | **all 8 are noREL**, numerically at every circle, and **none is a symbolic identity** (R14's `sym_check`, generic quadruple data, both line slots) |
| These 8 patterns | 4 per line slot. At each Ford circle they are L25's 4 Ford corner configurations, i.e. (DF-b) |
| REL corner-only patterns at c > 4 | **none**. So (DF-a) is vacuous at c > 4 |
| c = 4 (two circles) | 4 REL and 4 noREL corner pairs per circle, checked exhaustively; [cert = proof, finite] |
| SPLIT steps that DIAG actually makes at Ford pieces | only at c = 4 (220 to c = 300, all admissible); none at c > 4; [cert] `cmp_split.py 300` |

**Theorem (DF-a) [proved, modulo the completeness of the corner-pattern list for all c, which is the cited Ford case
of T6 / L23 10.13 COMP, as for R14's edge patterns].** Let DIAG' make a SPLIT S-step at a Ford piece D, with partner
P and subtile k. Then exactly one of three cases holds:
- (k, P) has edge contact. It is admissible by the edge identities (L23 10.13 + R14 sec. 10, 36/36 sympy identities,
  both line slots).
- (k, P) has corner contact only, and c(D) = 4. It is admissible or not by the finite c = 4 table below. The
  non-admissible ones are the c = 4 corner configurations.
- (k, P) has corner contact only, and c(D) > 4. Then (k, P) is one of the 8 noREL patterns, i.e. a (DF-b) corner
  configuration.

So (DF-a) adds nothing beyond the finite c = 4 table. Everything else that can go wrong in a Ford SPLIT step is
(DF-b).

*Proof.* The corner-contact S-pairs of a Ford circle with c > 4 are exactly the 8 patterns listed (completeness, as
above). Each is noREL, since none is a symbolic identity. The numeric relation agrees at every circle, so it is a
fact about the pattern, not about a circle. The c = 4 circles are finite. ∎

## 2. Certificates

`dfa_check.py K` (logs `dfa_check_150.log`, `dfa_check_600.log`).
- It runs R14's independent engine `analysis/referee_14/r14_96.py`: own Def. 7.1 tiles, own v/a data, rel_L / rel_S,
  and the symbolic setup with Lemma 5.1 (a)-(c) in either line slot. It needs sympy.
- For every Ford circle with c > 4, every S-placement h of a non-line parent (C_i, rotation s), and every subtile k of
  the canonical tile meeting h in corner contact only, it records R14's pattern key (line slot, "S", i, s, j, sign)
  and the numeric relation.
- It then evaluates R14's `sym_check` on each pattern.

Results to c <= 600:

| line slot | pattern (S, i, s, j, sign) | circles | numeric | symbolic |
|---|---|---|---|---|
| 2 | (S, 0, 1, 2, +1), (S, 0, 3, 2, -1), (S, 2, 0, 0, -1), (S, 2, 2, 0, +1) | all of slot 2 | noREL | not identities |
| 3 | (S, 0, 0, 1, -1), (S, 0, 2, 1, +1), (S, 1, 1, 0, +1), (S, 1, 3, 0, -1) | all of slot 3 | noREL | not identities |

RESULT DF-a PASS: 8 patterns, 0 REL, 0 disagreements.

At c = 4 there are 16 corner pairs over the two circles, 8 per circle: 4 REL and 4 noREL each. All 16 meet in
exactly one vertex.
They are listed individually in the logs.

`cmp_split.py K` wraps L25's own DIAG and runs `k2proof.py` and `mproof.py` (log `cmp_split_300.log`):
- SPLIT steps occur only at Diamond pieces (74, corner contact, admissible; covered by L23 10.12's pattern table) and
  at Ford pieces with c = 4 (220, corner contact, admissible);
- no SPLIT step occurs at a Ford piece with c > 4 to c = 300.
This agrees with the theorem: a SPLIT at a Ford piece with c > 4 could only be edge contact or a (DF-b) corner
configuration, and the latter is never reached.

## 3. L25's claim "DF-N does not cover (DF-a)"

- **Correct as a statement about scope.** DF-N concerns only the noREL corner configurations, i.e. (DF-b).
- **But (DF-a) turns out to be empty at c > 4.** There is no REL corner-only Ford pattern there. So the identities
  (DF-a) asks for do not exist to be checked. The only corner-only patterns are the noREL ones, and they are (DF-b).
- At c = 4, (DF-a) is a finite table, [cert = proof].
- So **(DF) = (DF-b) + a finite c = 4 check**, and (DF-b) ⟺ (N1) by DF-N.
