# R24 item 3, written before reading L21 JC.md 2.49 (674ca66)

Path to Lemma 10.3 (paper row 26): (FS) => (N1) (L24 Thm 10.1), and JC <= (FS split location) + (EF-4) + Lemma 0 + L steps (JC 2.2, 2.27).
PCHAIN (with the fixes in referee_25 item 1) gives (FS) at every level-1 junction of a generic X directly
(first split = same-sign Ford seam end), and the c4 = 0 centre is L21's word-F base (c4z3, 11.21(c), proved).

1. (R1-base): consumed only by (T7-g) -> (P)(G) -> {L24 Thm 10.3, JC}. Both consumers need only the split level
   and that it is a same-sign Ford seam end (L24 Thm 10.1 step 1; JC 2.1/2.2 use A' = deepest two-square piece and its
   split children). Not consumed after PCHAIN. Only other mention: LAP 14 (attempts at a proof) and L26 certs.
2. Canonical (R2) on even-s T4 rows: not consumed by PCHAIN's chain (DT2(b) proved: junction face (odd-s T4, P2) ->
   T5 faces only). Other places a chain could meet even-s T4:
   - base states: junction faces are odd-s T4 by P2 (proved) -> no;
   - c4 = 0 centres: no chain at all (A splits at once, word F; c4z3 / 11.21(c)) -> no;
   - Diamond exits: continuation is L24 Lemma 10.4 (layout, z3), no successor faces -> no;
   - terminals: even-s T4 instance combinations exist at Ford/Diamond Q (11.21 tables: no split at Ford r > 1,
     opposite-sign split at ROOT4 (144 faces at 600) and c = 12 (40)), but no junction chain reaches them (DT2(b)).
   So not consumed on the path, given DT2(b). It IS consumed if anyone keeps L21's string-tile trace (2.34 table).
3. Ford base c4 > 0 (B-F): consumed only by L24 Thm 10.3 (B) clause 2 -> Lemma 10.5. PCHAIN covers Ford A
   junctions by the same chain (Ford terminal: 11.21(a)/(d); Diamond c = 12 terminal with A_n the c = 4 tile:
   11.21(b)). Not consumed.
Still consumed and open on the path (not one of the three): the (EF-4) lattice clause (hand sketch, "not claimed")
and slope clause (OPEN, 11.22), via JC. And PCHAIN's own write-up gaps (item 1).
