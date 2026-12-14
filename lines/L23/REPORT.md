# L23: line-check of the Annals inputs (Lemma 7.3, Thm 7.4, secs. 8-9, Lemmas 10.1-10.3)

Brief: `docs/lines.md`, section L23. Background: `docs/referee_8.md` secs. 2, 3, 8 and `lines/L20/general_repair.md`
sec. 6, which list the Annals statements that the general-circle proof of (a2) cites.

Source: Levine-Pegden-Smart, *The Apollonian structure of integer superharmonic matrices*, Ann. of Math. 186 (2017),
arXiv 1309.3267 v4 ("Annals"), read from the arXiv LaTeX (`gamma.tex`, figure sources `tile4.tikz`, `tile5.tikz`).
The source sits in a scratch directory outside the repo and is not committed. This file has summaries and short
quotes only. Numbering is counted from the `\section` commands; every theorem-like environment (lemma, claim, remark,
definition, ...) shares one counter per section. My milestone messages 1-2 numbered sec. 9 wrongly (9.1 gluing,
9.2 d.O0, 9.5 otile, 9.6 hasodom); the correct numbers are: Lemma 5.1 `l.lattice`, Lemma 5.2 `l.lattice1`, Lemma 6.1 `l.topological`, Def. 7.1, Lemma 7.2
`l.prototile`, Lemma 7.3 `l.tiling`, Thm 7.4 `t.Lambdatiling`, Claims 7.5 `c.outtouch`, 7.6 `c.doubledecomp`,
7.7 `c.applytop`, 7.9 `c.isolatetwin` (7.8 and 7.10 are remarks), Lemma 8.1 `l.boundarystring`, Lemma 8.2 `l.stringpair`, Def. 9.1 `d.comp`,
Lemma 9.2 `l.gluing`, Def. 9.3 `d.O0`, Lemma 9.6 `l.induct-adjacency`, Lemma 9.7 `l.odomboundarystring`,
Lemma 9.8 `l.otile`, Lemma 9.10 `l.hasodom`, Lemma 10.1 `l.periodic`, Lemma 10.2 `l.web`, Lemma 10.3 `l.interior`.

Labels: **[proved]** proof written here; **[cert]** exact computation, with script, range and log;
**[cited]** taken from Annals without a complete check here.

## STATUS (2026-12-14, M85): line paused

**Paused.** The re-proof of the Annals lemmas is off the critical path. The authors' Lean formalization (Trellis) plus
L8's 42 bridge theorems cover every Annals statement our proof uses (README fd7de31; weekly build and axiom check,
first run passed, run 49285120764). This file stays as an independent second route, in the state below. No work is
in progress: every script, log and section is committed, and no background jobs are running.

- **Proved and refereed (PASS, or PASS WITH FIX with the fixes applied):**
  - FD-ID (11.26; R27 PASS, FIX 1-7 applied; NIT 5 M80).
  - Post-Diamond (EF-4) SLOPE, both cases (11.27; R27 PASS WITH FIX, FIX 8 / NIT 4 applied M79; coverage gate
    NIT 6-7 M81-M83, closed by R27 secs. 11-13).
  - Ford/Diamond base of Lemma 7.3 (11.14-11.16; R16, R19).
  - Lemma 9.6 / 9.7 parts (R18), the 8.1 package with c_i = 1 under δ (10.7, 10.8, 10.15; R14, R17).
  - Lemma 6.1-EDGE and T6 (11.8-11.10; R16).
  - (EF-4) tile part (11.21; R21 PASS WITH FIX, applied M65).
  - (EF-4) LAT and SLOPE at Ford, Diamond and ROOT4 terminals (11.22-11.24; R20 PASS WITH FIX, applied M66), given
    (S-inst), which L27's SINST proves (R22 PASS WITH FIX; PROOFMAP N23).
  - Canonical (R2) on all T5 and odd-s T4 rows (11.18 / 11.20; R15).
- **Certified only [cert], no proof here:** the Lemma 10.3 statement to c = 1500 (sec. 0 item 3: the published proof
  is invalid and I have no general repair); canonical (R2) on even-s T4 rows to 600 (off the path: DT2(b) parity,
  only odd-s T4 and even-s T5 are reached); 11.23's figure-slope check (corroboration).
- **Recorded failures, not repaired:** Lemma 10.2 as stated (sec. 4.1); T6 in the vertex sense at the 4 Ford corners
  (11.14; the edge sense is proved and is the one used).
- **Open L23 referee items:** none. R27 closed NIT 7 in sec. 13 (9a8c8c9). The M84 text fixes from L8's Trellis
  reconcile (9d36e57) have not been refereed.
- **Open items on the 10.3 path held by other lines (PROOFMAP sec. 0):** d (Lemma 10.4 fixes; L24 / R25), e (JC 2.52;
  R26), h (PCHAIN citation fixes; L27), i (LAP Thm 10.1; R26).
- **Unanswered:** the orchestrator's ROOT4 scope question (c = 4 terminals), deferred by the orchestrator.

## 0. Summary

1. **The conclusions hold on every real tile up to c = 1500** [cert]. `annals_odo.py` is a third implementation
   (it imports nothing from gtiles or ref8_tiles). It runs the Annals construction literally for all 4024 circles
   of one vertical period with 1 < c <= 1500:
   - tile odometers glued from subodometers (Def. 9.3), with gluing constants found and then checked;
   - the global odometer glued from the six left-lattice translates (Lemma 10.1).

   It checks the Laplacian of the result against the Lemma 10.3 rule, the k <= 1 restriction rule and the web
   remark. All pass, and the pattern agrees with `gtiles.py` on every circle. This extends the c <= 600 odometer
   cross-check (`lines/L20/crosscheck.py`) to c <= 1500.
2. **Annals Lemma 10.2 is false as stated** (its right/subtile-lattice half). Smallest counterexample: c = 12
   (sec. 4.1). The left-lattice half, and the "1" half of the right/subtile case, hold in every test.
3. **The published proof of Lemma 10.3 is invalid.** It rests on Lemma 10.2, and three of its four cases fail on
   real tiles independently of that (smallest counterexamples c = 28, 33, 52; sec. 4.2). The statement of 10.3 is
   true to c = 1500 [cert]. **For general c, Lemma 10.3 has no valid proof**, and I do not have a repair.
   - Through Lemma 10.3, the same holds for the superharmonicity Δg_C <= 1 of the Annals odometers (our (a1)) and
     for the Laplacian values that Theorem R / Lemma A need (our (a2)).
   - Both are now [cert] for c <= 1500 and unproved beyond.
4. **Sec. 7 is sound** on everything machine-checkable to c = 1500:
   - Lemma 7.3 (T1-T6), Thm 7.4, Claims 7.5-7.7, 7.9 and the L^+ path claim all hold [cert];
   - the 18-tile layout of Fig. `f.righttile` is the actual layout of every circle in scope.

   The proof has fixable gaps: the footprint convention in Lemma 6.1, and Claim 7.6 being ill-posed when C_4 is
   the youngest parent of C_1. There are also typos: Thm 7.4's proof uses v_0i for v_i0.
5. **Errata in the definitions** (fixable; secs. 5 and 9):
   - the base a-vectors printed in sec. 5 contradict Lemma 5.1(d);
   - the base value of the unit-circle odometer in Def. 9.3 is off by a factor 2.

   With the printed values the construction fails at c = 4 (sec. 2).

## 1. Verdict table

| # | statement | verdict | evidence |
|---|---|---|---|
| 1 | **Lemma 10.3** (Lap g = 3 - k - 1[cent] for k >= 2) | **statement true to c = 1500; published proof invalid; no proof for general c** | [cert] `annals_odo.py 1500` (L103); proof failures [cert] `annals_web.py 1500`, sec. 4.2 |
| 1' | k <= 1 rule (sec. 9 subodometer restriction) | **correct** (given Def. 9.3) | [proved] sec. 3.2; [cert] `annals_odo.py 1500` (K01) |
| 1'' | convention: degenerate subtiles not counted in k | **moot**: degenerate footprints always lie on dT0 | [proved] from T1; [cert] 0 interior occurrences to 1500 |
| 2 | **Lemma 10.2** (adjacency Laplacian lemma) | **FALSE as stated** (R/S half); L half and "1" half true in all tests | [cert] `annals_web.py 1500`: 127,440 counterexamples; smallest c = 12, checked by hand (sec. 4.1) |
| 3 | **remark after 10.2** (Lap g = 1 on the web) | **statement true to 1500; proof correct with a fixable gap** (Lemma 9.8 "Moreover" needs Nbar(x) in T0 u T0') | [cert] `annals_odo.py 1500` (WEB), `annals_moreover.py 1500`; sec. 3.3 |
| 4 | **Lemma 10.1** (periodic global odometer) | **correct** (typos in Lemma 9.2's proof) | [cert] `annals_odo.py 1500` (L101); proof read, sec. 3.1 |
| 5 | **Lemma 7.3** T1-T6 | **statements true to c = 1500; proof correct with fixable gaps** | [cert] `annals_tiles73.py 1500`; sec. 5 |
| 5a | Claim 7.5 (c.outtouch) | correct (adjacency = shared boundary portion) | [cert] 1500 |
| 5b | Claim 7.6 (c.doubledecomp), Q_4^- = S_4^+ | Q_4^- = S_4^+ [proved]; triple claim **ill-posed** when C_4 is C_1's youngest parent (Q_4^+-, S_4^+- then overlap); every use in the proof holds | [proved] sec. 5.2; [cert] 1500 |
| 5c | Claim 7.7 (c.applytop) | correct on real tiles | [cert] 1500 (tilde tiling on L = i Lambda) |
| 5d | Claim 7.9 (c.isolatetwin), L^+ is a path | claimed only outside Ford/Diamond (excluded by the text). Both forms true; proof correct with a fixable gap (fix covers both forms) | [cert] 1500; [proved] fix sec. 5.4 |
| 6 | **Thm 7.4** (T_C + Lambda_C a tiling by discs, 6 neighbours) | **correct** (proof typo v_0i for v_i0) | [cert] `annals_tiles73.py 1500` (T74), and gtiles / ref8 |
| 7 | **Lemma 6.1** (topological lemma) | **correct with a fixable gap** (footprint as induced subgraph; use the square-edge graph) | [proved] fix, sec. 6; [cert] no chord edges or phantom squares on any tile to 1500 |
| 8 | **Lemma 5.1** (lattice rules), Lemma 5.2 | **correct, given the corrected base a-vectors** (the printed ones break (d)) | [proved] base fix, sec. 2; [cert] `annals_tiles73.py 1500` (L51) |
| 9 | Lemma 7.2 (prototiles) | correct | [cert] `annals_odo.py 1500` (L72) |
| 10 | **Def. 9.3** (tile odometers) | **base value wrong** (Im(z)/2 should be Im(z)) | [proved] sec. 2 |
| 11 | **Lemma 9.10** (existence of tile odometers) | **statement true to 1500; proof correct with fixable gaps** (missing slope consistency, proved here) | [cert] `annals_odo.py 1500` (E96, SLOPE), `annals_96.py 1500`; [proved] sec. 3.4 |
| 12 | Lemma 9.8 (left-lattice compatibility) and its Moreover clause (M) | compatibility true to 1500. (M) **false as stated** (12,504 seam-end points); **true with Nbar(x) in T0 u T0'**, even with C_i string tiles; the published one-sentence proof is **inadequate** (the diagonal lemma (S2) is missing) | [cert] `annals_odo.py` (L101), `annals_moreover.py 1500`; sec. 3.3 |
| 13 | Lemmas 8.1, 8.2, 9.6, 9.7 (boundary strings) | read; no error found; [cited] beyond their consequences, which are [cert] through 9.8/9.10/10.1 | sec. 7 |
| 14 | well-definedness of v(C,C') (sec. 5) | only up to a common sign of (v, a); harmless (every adjacency relation is sign-symmetric) | [cert] `annals_web.py` WELLDEF |

## 2. Sec. 5 and Def. 9.3: errata in the base data [proved, cert]

**Base a-vectors.**
- The paper sets, for the base quadruple ((1,1+2z),(1,1+2z+2i),(0,1),(0,-1)): a(C3,C2) = 1, a(C2,C1) = z,
  a(C1,C3) = -1-z.
- Its proof of Lemma 5.1(d) (`e.lattice.matrix`: 2 v_ij a_ij = w_i + w_j, w = c times the centre, the unit normal
  for a line) begins "we first observe that it holds for the base case". It does not:
  - with v21 = 1 it forces a21 = (w2 + w1)/2 = (1 + 1 + 2z + 2i)/2 = 1 + z + i, not z;
  - with v13 = -1 it forces a13 = -(w1 + w3)/2 = -z - i, not -1-z;
  - then a32 = -1 by (a).
- With the printed values, the successor rule gives a_i0 != A_C v_i0 already for both circles of curvature 4 and for
  most circles after that (`annals_odo.py 100 --paper-base`, log `annals_odo_paperbase.log`: FAIL at c = 4, 4, 9).
- A brute-force search over small base triples finds (1+i, -1, -i) as the only one that works at z = 0.
- With it, Lemma 5.1(a), (d), (e) hold for all six tangent pairs of every quadruple to c = 1500
  (`annals_tiles73.py`, L51), and a_i0 = A_C v_i0 (Lemma 5.2) holds exactly.

**Base odometer value.** Def. 9.3 gives the unit circle (1, 1+2z) the odometer 0, 0, 0, Im(z)/2 on 0, 1, i, 1+i.
- For the unit circle, L_C = Z^2, so an odometer is q_A(x) + b.x + const exactly.
- Its mixed difference h(1+i) - h(1) - h(i) + h(0) is therefore (A_C)_12.
- With centre 1 + 2z = (1+2k) + 2mi (k = Re z, m = Im z): A_C = (1/2)[[2+2k, 2m], [2m, -2k]], so (A_C)_12 = m = Im z.
- The printed Im(z)/2 is not even an integer for the unit circle (1, 1+2i) of the base period.
- We use Im(z); the check BASE in `annals_odo.py` asserts it.

**Well-definedness.**
- Sec. 5 says the recursion assigns v(C,C') "well-defined" to every tangent pair. In fact different quadruples
  give some pairs (v, a) and others (-v, -a) (e.g. both unit circles; a line and a Ford circle).
- Lemma 5.1(d) fixes (v, a) only up to a common sign.
- This is harmless. Left/right-lattice adjacency uses +-v with matching +-a, and subtile-lattice adjacency uses
  i^s(v_i0 + v_0i) with (-i)^s(...), so a common sign change is absorbed by s -> s + 2.
- `annals_web.py` stores both signs and checks that no other disagreement occurs (WELLDEF).

## 3. Secs. 9-10: what is correct

### 3.1 Lemma 10.1 [cert, proof read]
- The proof glues the translates h(k,l) = h(x - k v10 - l v20) + (k a10 + l a20).x by Lemma 9.2, then extends
  the cocycle g(x+v) = g(x) + a.x + g(v) from the generators to Lambda. The extension is the usual one: if it holds
  for v and w, then setting x = v gives g(v+w) = g(v) + v^T A w + g(w), and so it holds for v + w. Correct.
- Lemma 9.2's proof has typos:
  - the cycle identity should read d(h0,h1) + d(h1,h2) + d(h2,h0) = 0;
  - the glued function should be h(x) + f(T(h)), not h0(x - y) + f(T(h)), which drops the linear term.
- Certified for c <= 1500 (`annals_odo.py`, L101):
  - each of the six translates by +-(v_i0, a_i0) is compatible with h0, meeting it in >= 2 vertices;
  - the translates are pairwise consistent (no cocycle defect);
  - a_i0 = A_C v_i0 exactly;
  - every neighbour of a vertex of T0 is covered by T0 and its six neighbours;
  - Lap g is Lambda-periodic with period sum 1 = c tr A_C;
  - Lap g <= 1.

### 3.2 The k <= 1 rule [proved]
Let x in int T0 with k(x) <= 1, where k counts the non-degenerate subtiles whose boundary contains x.
- If k = 0, then x lies in the footprint of some subtile and on no boundary, so x is interior to it.
- If k = 1, then x is on dA for exactly one A. Some square at x is not in A, since x is interior to T0. That square
  lies in some other subtile B, and x is not on dB, so x is in int B.
- In both cases Nbar(x) lies in the domain of the subodometer h_B. By Def. 9.3, g = h_B + const there.
- h_B is h_P(x - t) + alpha.x + b, and alpha.x is harmonic, so Lap g(x) = Lap h_P(x - t). That is the parent's
  pattern at the corresponding interior point, recursively.

[cert] `annals_odo.py 1500` (K01) checks this value against the glued g at every such point.

**Degenerate subtiles.** T1 for a degenerate T_i^+- says T0 \ T_i^+- = T0 touches T_i^+-. For a degenerate tile,
"touches" means foot(T_i^+-) is in dT0. So degenerate footprints never lie in int T0, and whether they count
towards k is irrelevant [proved; cert: 0 occurrences to 1500].

### 3.3 The web remark and the Moreover clause of Lemma 9.8 [cert; proof correct with a fixable gap]
- Lap g = 1 at every boundary vertex of T0, for c <= 1500 [cert, WEB]. Independently, the left-lattice case of
  Lemma 10.2 holds in all 981,572 instances tested (`annals_web.py 1500`).
- Annals proves it as the left-lattice case of Lemma 10.2, by induction through the "Moreover" clause of Lemma 9.8
  (l.otile), referred to below as (M): if c_i > 1, any vertex x in T(h0) n T(h0') lies, together with all of its
  lattice neighbours, in the union of the domains of some pair of proper ancestor odometers of h0 and h0' which are
  left-lattice adjacent.
- Its whole justification is one sentence: c_i > 1 implies that no vertex lies in 4 tiles of the T_i + Lambda_{C_i}
  tiling, "justifying the Moreover clause".

**(M) as stated is FALSE** [cert]. At the two ends of every seam T0 n T0', Nbar(x) is not contained in T0 u T0'
(a third tile of the tiling meets x), so it cannot lie in two sub-pieces. Up to c = 1500 there are 12,504 such
points (`annals_moreover.py 1500`, log `annals_moreover_1500.log`). The smallest is the Diamond circle c = 12,
w = 17+12i, u = v_10 = 4, x = (2,-1).

**(M) with the hypothesis Nbar(x) in T(h0) u T(h0') is TRUE to c = 1500** [cert], at all 429,764 seam points. That
hypothesis is exactly the one Lemma 10.2 assumes; at a triple point of the tiling one uses the diagonal pair of
tiles.
- Moreover, the pair can always be taken from the C_i boundary strings: two string tiles of circle C_i, one of T0 and
  one of T0', left-lattice adjacent, with squares on a common diagonal at x (hence covering Nbar(x)). This holds at
  all 429,764 points.
- Following (M) down, the recursion always ends at a left-lattice pair along a parent of curvature 1 (309,312 points)
  or 0 (120,452). The paper names only the c_i = 1 base case; the c_i = 0 (Ford) case is dismissed in Lemma 9.8 as
  "easy to verify from sec. 4" and should be named in 10.2 as well.

**The published sentence does NOT prove (M).**
- It bounds the number of C_i-tiles meeting at x (at most 3), and the body of Lemma 9.8 shows that touching string
  tiles (R^l, S^m) are left-lattice adjacent.
- To conclude, it would need every square at x to lie in a string tile. That is false at 26,464 of the 429,764
  points (19,872 in non-Ford/Diamond tiles). Smallest general case: c = 28, w = 49+20i, u = -(4+4i), x = (-1,-2).
  There one square at x lies in T0 u T0' but in no C_i-ancestor: it belongs to a piece of another circle.
- At all those points a diagonal string pair still exists, so (M) survives, but the sentence does not show it.

**What a proof of (M) needs** (stated, not proved):
- (S1) The seam T0 n T0' (vertex sets) equals the intersection of the interiors of the strings R (in T0) and S (in
  T0'). This is asserted in the proof of Lemma 9.8 from Lemma 8.2. I read it as correct in outline.
- (S2) The diagonal lemma: for every seam point x with Nbar(x) in T0 u T0', some touching string pair (R^l, S^m) has
  squares at x on a common diagonal. This is the missing step; [cert] to 1500.
  - A route: R^l and S^m are tiles of one tiling touching along a path through x, so their squares at x are two
    disjoint arcs, and if together they cover >= 3 squares a diagonal exists.
  - If each covers exactly one square, adjacent across the seam, the other two squares must be shown to lie in a
    string tile of the other side, which by the 26,464 exceptions is not automatic. One must instead pick a
    different touching pair of the seam through x and show that one of the pairs through x has a diagonal.
- (S3) Touching cross pairs (R^l, S^m) are left-lattice adjacent. This is proved in the body of Lemma 9.8 (the slope
  telescoping argument), which I checked line by line; it is correct given Lemma 9.7.
- L24's K2 (interior k = 2 points) is the same diagonal lemma for the two subtiles' boundary strings and needs the
  same (S2).

### 3.4 Lemma 9.10 (existence of tile odometers) [cert; gaps fixed here]
- [cert] E96: the six subodometers of Def. 9.3 have a common extension for every circle to c = 1500. The
  constants are found from one common vertex and checked on all common vertices.
- [cert] `annals_96.py 1500`, the adjacency claims of the proof in label-free form:
  - every intersecting (T_i^s, T_j^-s) with i != j is subtile-lattice adjacent (18,456 pairs);
  - every same-sign intersection (T_1^s, T_m^s) lies in foot(X), where X is the piece of T_1^s for C_m, and X is
    right-lattice adjacent to T_m^s (6,152);
  - seam pieces of different circles are subtile-lattice adjacent (6,152), and no same-circle pieces meet on the
    seam.
- **Gap 1, slope consistency (fixed).** Def. 9.3 measures the subodometer slopes from slope(h0), but slope(h0) is
  defined only after gluing, and the proof never checks that the glued h0 has the reference slope sigma.
  - Proof [proved]: slope is additive over squares and the six subtiles cover T0 with only the overlap
    Q := T_1^+ n T_1^- counted twice, so c0 slope(h0) = sum_i c_i (slope(h_i^+) + slope(h_i^-)) - c4 slope(h0|Q).
  - The +- terms cancel, leaving 2(c1+c2+c3) sigma - c4 slope(h0|Q).
  - slope(h0|Q) = sigma (Gap 2), so slope(h0) = (2(c1+c2+c3) - c4) sigma / c0 = sigma by the Soddy relation.
  - [cert] SLOPE.
- **Gap 2, the overlap (fixed).** The proof checks compatibility of h_1^+ and h_1^- only on (Q_2^+ n S_3^-) and
  (Q_3^+ n S_2^-). By T6 their common domain also contains foot(Q_4^-).
  - By Lemma 7.2's construction T_1^+ = T_1^- + (v32 - i v32), with slope shift a32 + i a32.
  - Inside T_1^- the piece S_4^+ has slope slope(h_1^-) + (a32 + i a32)/2.
  - Inside T_1^+ the piece Q_4^- has slope slope(h_1^+) - (a32 + i a32)/2 = slope(h_1^-) + (a32 + i a32)/2.
  - So h_1^+|Q_4^- and h_1^-|S_4^+ are tile odometers of C_4 on the same tile with the same slope. By uniqueness
    up to translation they differ by a constant [proved].
  - That constant agrees with the seam constants because the pieces meet (the touching triples of Claim 7.6)
    [cert, E96].

## 4. Secs. 9-10: what fails

### 4.1 Lemma 10.2 is false as stated
**Statement (Annals).** h^1, h^2 compatible tile odometers (tangent or identical circles), h = h^1 u h^2,
x in T(h^1) n T(h^2), Nbar(x) in T(h^1) u T(h^2).
- If h^1, h^2 are left-lattice adjacent: Lap h(x) = 1.
- If they are right- or subtile-lattice adjacent: Lap h(x) = 0 if x in s_y "not contained in" T(h^1) u T(h^2)
  for some square s_y, and 1 otherwise.

**Smallest counterexample (checked by hand from the glued g).**
- Circle: Diamond, c = 12, w = 17 + 12i, parents (4, 7+4i), (1, 1), (1, 1+2i). The canonical tile in our
  coordinates (squares by lower-left corner) is {(-2,-1), (-2,0), (-1,-2), (-1,-1), (-1,0), (-1,1), (0,-2), (0,-1),
  (0,0), (0,1), (1,-1), (1,0)}.
- h^1 = T_1^+ = the 2x2 block {(-2,-1), (-2,0), (-1,-1), (-1,0)}, a tile of (4, 7+4i).
- h^2 = T_3^- = {(-1,-2)}, a unit tile of (1, 1+2i).
- They are subtile-lattice adjacent: the centroid difference is cent(T_3^-) - cent(T_1^+) = (0.5, -1.5) =
  i^2 (v_i0 + v_0i)/2 with v_i0 = v(C3,C1) = 1+2i and v_0i = i v_i0 (Lemma 5.1(c)), and the slope relation holds.
  The centroid relation was checked by hand, the slope relation by the script from the definitions.
- x = (-1,-1): NE and NW are in T_1^+, SE is in T_3^-, SW = (-2,-2) is outside T0. Nbar(x) is covered.
- The lemma predicts Lap h(x) = 0. But g(x) = 0, with neighbours g(0,-1) = 0, g(-2,-1) = 1, g(-1,0) = 0,
  g(-1,-2) = 0, so Lap h(x) = 1. (x is on dT0, a web point.)

**Interior counterexample in a non-Ford, non-Diamond tile.** c = 28, w = 49 + 20i, x = (1, 2):
- h^1 = T_3^+ (c = 4), h^2 = a unit piece of T_1^- (level 2), subtile-lattice adjacent;
- three squares are covered and SE is uncovered;
- the lemma says 0, the truth is 1.

**Scale (`annals_web.py 1500`, log `annals_web_1500.log`).** Pairs tested: every pair of placements among T0, its
six neighbours, their subodometers and their sub-subodometers that is L, R or S related.
- Right/subtile pairs with an uncovered square: Lap = 0 in 101,792 cases (10,096 R + 91,696 S) and Lap = 1 in
  127,440 cases (all S).
  - 46,688 of the failures are at interior points of non-Ford/Diamond tiles.
  - Both readings of "contained" (square of h^1 or h^2; all four corners in the vertex union) fail identically.
- What survives, with 0 failures:
  - the L case (981,572 tests);
  - the "1" half (pair L/R/S, all four squares at x in h^1 u h^2, then Lap = 1; 401,688 R/S tests).
- Where the proof breaks: the R/S induction step replaces h^1 by a subodometer h' and asserts that "the condition
  on s_y is unchanged". Squares of h^1 \ h' at x become uncovered. In the counterexamples the reduced pair is
  left-lattice adjacent (value 1) while the condition says 0.

### 4.2 The proof of Lemma 10.3 fails in three of its four cases
The statement holds to c = 1500 [cert, `annals_odo.py`]. The proof (Ford/Diamond excluded, as in Annals) fails as
follows. Counts are for c <= 1500, non-Ford/Diamond circles, `annals_web.py 1500`.

- **(k = 3).** The paper says the two subtiles covering Nbar(x) are subtile-lattice adjacent, then applies Lemma
  10.2's 0-clause. At 2,608 of 12,304 k = 3 points, no pair of subtiles covering a diagonal at x is subtile-lattice
  adjacent.
  - Smallest: c = 28, w = 49 + 20i, parents (9, 17+6i), (1, 1), (4, 7+4i), x = (0,0).
  - Squares NE, NW, SW, SE lie in T_1^-, T_1^+, T_3^-, T_1^-; the diagonal pairs are (T_1^-, T_3^-) (same sign)
    and (T_1^+, T_1^-).
  - And the 0-clause it uses is false in general (4.1).
- **(k = 2, pair not {T_1^+, T_1^-}).** The paper says the pair is subtile-lattice adjacent "by Def. 9.3 and T6".
  At 36,816 points the pair is (T_1^s, T_m^s) with the same sign. The paper's own Lemma 9.10 treats exactly these
  pairs as not subtile-lattice adjacent, handling them through the right-lattice pair (Q_m, T_m).
  - Smallest: c = 52, w = 97 + 28i, x = (0, 4).
- **(k = 2 on dT_1^+ n dT_1^-).** The paper picks two double-decomposition tiles covering Nbar(x), which are
  subtile- or right-lattice adjacent, and applies 10.2 to get 1. At 5,616 of 18,024 such points the two tiles do
  not cover all four squares (the other square at x lies in a third piece). So even granting Lemma 10.2, its
  0-clause would give 0, not the true value 1.
  - Smallest: c = 33, w = 49 + 36i, x = (0, -2).
  - The paper's side remark that the remaining pairs {Q_2^+, S_2^-}, {S_3^-, Q_3^+} only occur when c_i = 0
    (i in {3,4}), "in which case C0 is a Ford circle", is also wrong: c_4 = 0 makes C_1, not C_0, a Ford circle.
    (No such pair meets on the seam to c = 1500: `annals_96.py`, C96.)
- **(centre).** x = cent(T0) on dT_1^+ n dT_1^- forces c_4 = 0, since otherwise Q_4^- is centred at cent(T0) and
  contains it in its interior [proved: cent(S_4^+) = cent(T_1^-) + (v32 - i v32)/2 = cent(T0)]. The paper then
  evaluates by the Ford formula of sec. 4. Not line-checked beyond [cert].

**Consequence.** For general c, Lemma 10.3 is [cited, published proof invalid]; for c <= 1500 it is [cert]. Annals
derives the superharmonicity Δg_C <= 1 (Thm 1.2's existence half; our (a1)) from Lemmas 10.2-10.3, so that also
rests on this proof for general c, and so do the exact Laplacian values used by L20's Lemma A / Theorem R (our (a2)).

**What a repair needs** (not done): a proof of the interior rule that does not go through the pairwise dichotomy.
- A purely local per-piece formula does not exist. The half-boundary Laplacian of a tile odometer at a boundary
  vertex, corrected by its slope term, takes unboundedly many values (tested to c = 300 with a scratch script, not
  committed).
- The facts that survive every test, and could be the induction statement:
  - Lemma 10.2*: an L/R/S pair covering all four squares at x gives Lap = 1;
  - the L case;
  - at interior points of T0, the 0-clause for pairs of first-level subtiles (0 failures in 90,992 tests on
    non-Ford/Diamond tiles; on dT0 it fails in all 24,608).
- The k = 3 and seam cases would need a new argument, for instance a three-piece version of Lemma 10.2 proved by
  the same subodometer descent.

## 5. Sec. 7: Lemma 7.3, Thm 7.4 [cert to 1500; proof read]

### 5.1 Statements
`annals_tiles73.py 1500`, run in 4 shards (logs `annals_tiles73_1500_s{0..3}.log`, summed in `annals_tiles73_1500.log`).
Every circle 1 < c <= 1500 (4024 circles); the double-decomposition checks cover the 3076 in-scope circles with
c_4 > 0. The 268 with c_4 = 0 have no T_1^+- overlap, and the Q_4 checks are vacuous there.

| check | content | result |
|---|---|---|
| T1 | T0 a disc, area c0; T0 \ T_i^+- a disc touching T_i^+- (degenerate: point on dT0) | PASS |
| T2 | 90-degree symmetry about the centroid | PASS |
| T3 | (T0, T0 + v_i0, T0 - v_j0) touching triple, all rotations | PASS |
| T4 | (T0, T0 + v_i0, T_i) touching triple, cent(T_i) - cent(T0) = (v_i0 + v_0i)/2 | PASS |
| T5 | (T0, T_i, T_j) touching triple | PASS |
| T6 | the two footprint inclusions (label-free form) | PASS |
| T74 | T0 + Lambda a tiling; exactly 6 neighbours; each intersection a path with >= 2 vertices | PASS |

"Touch" is taken literally: no common square, dT1 n dT2 induces a simple path of Z^2 with >= 2 vertices; a
touching triple also has exactly one common boundary vertex.

### 5.2 The claims in the proof
- **Claim 7.5** (c.outtouch). Every triple of the 18 tiles {T_i^+-, R_i^t} (e.leftdecomp) that pairwise share a
  portion of boundary (>= 2 common vertices), not all T's and not all unit squares, is a touching triple [cert].
  The paper's "drawn adjacently" is figure-based. `annals_fig.py` parses the figure source `tile4.tikz` (polygons
  and labels) and compares adjacency graphs (WL signature, colours = T/R and curvature rank). The 18-tile layout of
  **every** circle in scope (two parents > 1, not Ford/Diamond) equals the figure's [cert, `annals_fig_1500.log`].
- **Claim 7.6** (c.doubledecomp).
  - Q_4^- = S_4^+ [proved]: by Lemma 7.2, T_1^+ = T_1^- + (v32 - i v32), so cent(Q_4^-) = cent(T_1) +
    (v32 - i v32) - (v32 - i v32)/2 = cent(S_4^+), and the tile of C_4 is unique up to translation. Also [cert] it
    equals the overlap T_1^+ n T_1^-.
  - The touching-triple part holds for every triple not inside one T_1^+- and containing no overlapping pair
    [cert].
  - It is **ill-posed** in one of the six tangency orders. When C_4 is the youngest parent of C_1 (smallest c = 96),
    Q_4^+ overlaps Q_4^- = S_4^+, which overlaps S_4^-. So triples such as (Q_4^+, Q_4^-, S_4^-) cannot be touching,
    while Fig. `f.doubledecomp` (drawn with C_4 smallest) gives no guidance. The paper says the claim "does not
    depend on the relative size of C_4", which is not literally true.
  - Every triple the proof actually uses survives: the touching triples behind rho(F), the right/subtile pairs of
    Lemma 9.10, and the seam pieces (`annals_96.py`, C96, B96) [cert].
  - Fix: restrict the claim to triples with no overlapping pair.
- **Claim 7.7** (c.applytop), checked on the correct lattice L = span(v_0i) = i Lambda:
  - the tilde collection (T_1^+ \ Q_4^-, T_1^-, T_2^+-, T_3^+-) + L is a tiling;
  - every intersecting pair meets in a simple path with >= 2 vertices;
  - no vertex is in 4 tiles;
  - average degree 6.

  [cert] (One earlier run of mine used Lambda instead of i Lambda and reported spurious 4-tile vertices at
  c = 8k^2+1. That was a bug in my script, retracted.)
- **Claim 7.9** (c.isolatetwin): no square outside T_1^+ u T_1^- meets foot(Q_4^-) [cert, no exceptions needed to
  1500].
- **L^+ is a path:** the edges of dQ_4^- with both incident squares in T_1^+ form a path, and L^+ u L^- = dQ_4^-
  [cert].

### 5.4 Claim 7.9 (c.isolatetwin) in detail
**What Annals claims.**
- Text: if s_x is not in T_1^- u T_1^+, then s_x n foot(Q_4^-) is empty, unless |T_3^-| = |T_2^+| = 1. This is the
  *vertex* form (s_x and foot are vertex sets).
- Scope: the proof of Claim 7.7, inside the proof of Lemma 7.3, which opens by excluding Ford and Diamond circles
  ("already addressed"). So the claim is made only for proper quadruples with no line and at most one unit parent,
  normalised so that c_1 > c_2 >= 4. Ford/Diamond are excluded explicitly, not covered by "similarly".
- In that scope the exception |T_3^-| = |T_2^+| = 1 is vacuous, since |T_2^+| = c_2 >= 4.
- So L21's Ford counterexample to the vertex form is outside what Annals claims. The edge form used later ("L^+ u L^-
  equals the edge set of dQ_4^-") is a consequence.

**Statement: true to c = 1500** [cert, `annals_tiles73.py`, C78/LP, 0 violations in the 3076 in-scope circles with
c_4 > 0]:
- vertex form: no square outside T_1^+ u T_1^- has a vertex in foot(Q_4^-);
- edge form;
- L^+, L^- are paths.

The 268 circles with c_4 = 0 (C_1 Ford, Q_4 degenerate) have no overlap and the claim is empty there.

**Proof: thin; correct with a fixable gap, which I fix here for both forms.** The written argument:
- (i) T_1^+ \ Q_4^- and T_1^- \ S_4^+ are tiles touching T_4 := Q_4^- = S_4^+, by T1 for (C_1, C_4, C_2, C_3).
  Correct, also when Q_4^+- overlap.
- (ii) Their intersection contains edges, so the union S has a connected dual. Correct, from Claim 7.6 / Lemma 7.3
  ([cert] C96).
- (iii) "S is centrally symmetric about cent(S_4^+), so the squares of S surround T_4". This needs two steps.
  - (a) A centrally symmetric, connected set of squares not containing the centre p contains a closed dual curve
    gamma (through square centres and midpoints of S-S edges) with odd, hence nonzero, winding number about p: a
    dual path from a square to its image, followed by its rotation. T_4 is connected, contains p and is disjoint from
    gamma, so every point of I(T_4) has nonzero winding. [proved; standard, not stated in Annals.]
  - (b) No square outside S u T_4 touches T_4. This is not argued in Annals.
- Fix for (b), both forms [proved].
  - Let s be a square not in T_1^+ u T_1^- sharing an edge, or only a vertex v, with a square t of T_4.
  - The segment from the centre of t to the centre of s runs through the interiors of t and s and (in the vertex
    case) through v. gamma meets none of these: it runs only through interiors of S-squares and midpoints of S-S
    edges, never through a lattice vertex. So s has the same nonzero winding as t.
  - gamma lies in the interior of the disc I(T_0), so winding is 0 outside I(T_0) and on dI(T_0). Hence s is in
    T_0, and so s lies in some T_j^+- (j = 2, 3).
  - An edge-connected set of non-S squares cannot cross gamma: a square containing a point of gamma is an S-square.
    So all of T_j^+- has nonzero winding, and all its vertices lie in the open disc, i.e. in int T_0.
  - Then T_j^+- misses dT_0 and T_0 \ T_j^+- is an annulus, contradicting T1 (as in referee 8's G3).
  - This proves the vertex form, and with it the edge form, in the general case.
- The argument needs (ii). (ii) fails for Ford tiles, where T_1^+ \ Q and T_1^- \ Q meet only at corners, which
  explains L21's Ford counterexample to the vertex form.
- [cert] Both forms hold in scope to 1500.

**Verdict:** correct with a fixable gap, for both the vertex and the edge form (fix above, [proved] given T1 and
step (ii)). Ford/Diamond are excluded by the text, and there step (ii) fails.

### 5.5 Smaller slips (referee 9, checked against the LaTeX)
- The note after Def. 7.1 writes foot(T_3^+-) = cent(T_0) +- (1/2)(v_12 - i v_12). For i = 3 the rotation is
  (3,1,2), so it should be v_21. Typo, confirmed.
- Proof of p.fordlattice: the chain v_30 = v_32 - i v_13 = v_32 + i v_13 = -i q_2 - i q_1 has a sign slip. With the
  rule v_30 = v_32 - i v_13 and v_13 = +q_1 (as referee 9 says), v_30 = -i q_2 - i q_1 = -i q directly. The middle
  step is wrong, the conclusion right. Typo.
- Last inference in Claim 7.7 (the L^+ path argument): "T_1^+ \ Q_4^- cannot be simply connected". From the
  enclosed s_2 or s_4 it only follows that the union (T_1^+ \ Q_4^-) u Q_4^- = T_1^+ encloses a non-T_1^+ square,
  i.e. T_1^+ is not a disc, which still contradicts the induction hypothesis (T1 for the quadruple of C_1). Fixable;
  agrees with referee 9.

### 5.3 Gaps in the written proof (fixable)
- **T1 for i = 1 (gap).** The proof says T0 \ T_i^+- is a tile because "any 5 of the 6 tilde tiles" induce a
  connected subgraph with connected complement. For T_1^+ the relevant union is (T_1^- \ S_4^+) u T_2^+- u T_3^+-,
  which uses T_1^- \ S_4^+, not a tilde tile. **Closed in M33 [proved, given the induction hypothesis and
  6.1-EDGE].** Proof:
  1. T_1^+ n T_1^- = Q_4^-.
     - ⊇: Q_4^- is a subtile of T_1^+, and Q_4^- = S_4^+ (sec. 5.2, proved) is a subtile of T_1^-.
     - ⊆: the tilde tiles are pairwise disjoint (6.1-EDGE step (1), the tiling, sec. 11.8), so
       (T_1^+ \ Q_4^-) n T_1^- is empty.
  2. Likewise T_2^+-, T_3^+- are disjoint from T_1^-. So T0 \ T_1^- = (T_1^+ \ Q_4^-) u T_2^+- u T_3^+-, which IS a
     union of 5 tilde tiles. It is a disc touching T_1^- (M38, closing referee_17's two FIXes):
     - (F1) "Any 5 of the 6 cluster tiles induce a connected subgraph of G with no finite complementary component,
       and the left-out tile is adjacent to them" is a finite check on G's lift. It is [cert] in R16's
       `r17_t12.py` C5, for every generic circle, and for mirror circles through φ.
     - (F2) From G to the tiles: 6.1-EDGE (1)-(4) make the tiling a cell complex dual to G, once no lattice vertex
       lies in 4 tiles. Proof of that (R16):
       - if x lies in 4 tiles A, B, C, D in cyclic order, then A and C meet at x;
       - under EDGE no edge at x is in both footprints, so A ∩ C = {x} (a path, hence connected);
       - but {A, C} ∈ E by (4), and P.ints needs >= 2 common vertices. Contradiction.
     - Then a finite vertex set K with G[K] connected and no finite component of G - K is a closed disc. There are
       no pinch points: only 3 cells meet at a point, and any two of them share an edge.
     - "Touching": T0 = A ∪ B with closed discs A, B with disjoint interiors and T0 a disc. Then χ(A ∩ B) = 1, so
       A ∩ B is one arc. It has >= 2 vertices by P.ints, and it is not all of ∂B.
     The same holds for i = 2, 3 with either sign.
  3. Point symmetry. Let σ be the point reflection about cent(T0).
     - Each T_i^+- is a translate of T_{C_i}, which is 90-degree, hence 180-degree, symmetric (T2 for the parents,
       induction).
     - Def. 7.1 places cent(T_i^+-) at cent(T0) +- w_i (`annals_t12.py` SYM).
     - So σ(T_i^+) = T_i^-, σ(T0) = T0, and σ(T0 \ T_1^-) = T0 \ T_1^+.
     - σ preserves "disc" and "touching", so T0 \ T_1^+ is a disc touching T_1^+.
  - This uses only the parents' T2, not T0's, so it is not circular.
- **T2's proof (gap).** Annals' proof ("T0 is the bounded component of the complement of S \ dS", with
  S = u R_i^t) is a sketch: neither "surround" nor the uniqueness of the component is argued. **Closed in M33
  [proved, given the induction hypothesis and 6.1-EDGE]** (`annals_t12.py`, log `annals_t12.log`). Let ρ be the
  90-degree rotation about c* = cent(T0).
  1. **S is ρ-invariant.**
     - SYM, an exact sympy identity (POLY degree 1 in v21, v32): i * (cent(R_i^t) - c*) = cent(R_i^{t+1}) - c*,
       for each i and t mod 4.
     - Each R_i^t is a translate of T_{C_i}, which is 90-degree symmetric about its own centroid (induction).
     - Hence ρ(R_i^t) = R_i^{t+1}, and ρ(S) = S.
     - ρ preserves the square grid: otherwise c* is an edge midpoint and ρ(S) would have boundary on half-integer
       lines, while S's lies on integer lines.
  2. **T0 is a 4-connected component of Z^2 \ S.**
     - Disjoint: S n T0 is empty, because each R_i^t is a translate of a piece by a nonzero vector of L, and the
       tilde tiles + L tile the plane (6.1-EDGE).
     - Closed off: let s be a square edge-adjacent to T0 with s not in T0. The tile containing s meets T0, so by
       6.1-EDGE (meeting pairs = E-pairs) it is an E-neighbour of the cluster at nonzero offset. RING, a finite
       check on G, says these are exactly the 12 R placements. So s is in S.
     - T0 is 4-connected (T1).
  3. **ρ(T0) = T0.**
     - T0 is a closed disc (T1) and σ-symmetric (step 3 of T1 above). By Brouwer, σ has a fixed point in it, and
       the only fixed point is c*. So c* lies in the closed polygon of T0.
     - ρ(T0) is again a 4-component of Z^2 \ S (step 1), and its closure also contains c*.
     - If c* is a square centre, that square lies in both, so the components coincide.
     - If c* is a vertex, T0 contains a square s at c* and also σ(s). If ρ(T0) != T0, then ρ(T0) contains the
       other diagonal pair, so all 4 squares at c* are outside S. But s and ρ(s) are edge-adjacent, so they lie in
       one component. Contradiction.
  - This uses only the parents' T2 and the tiling, not T0's T2, so it is not circular.
  - Scope: generic circles in both orientations. SYM is a universal identity, and label-intrinsic. RING is a check
    on G. At a mirror circle, φ is an *isomorphism* from that circle's own graph G_m onto G, not an automorphism of
    G: T2^± have link length 6 and T3^± have 4, and φ swaps them. φ permutes the 12 R labels among themselves, so
    RING transfers (M38, per referee_17 sec. 1.2).
- **Thm 7.4's proof** joins tiles that "differ by +-v_0i". Those are not even in T_C + Lambda in general, since
  i Lambda != Lambda: for the Ford circle q = 2, i(2+i) is not in Lambda. Read +-v_i0, matching T3.
- **Claim 7.6:** see 5.2.

## 6. Lemma 6.1 (the topological lemma): correct with a fixable gap
- The footprint foot(T) is defined as the **induced** subgraph of Z^2 on the vertices of T's squares, and
  hypothesis P.threes asks for paths in foot(T1) n foot(T2).
- The contraction step uses that a closed walk in foot(T) winding around a square s forces s in T ("a single tile,
  which is simply connected"). With induced footprints this can fail. A disc tile with a one-square notch (a U)
  has an induced edge across the notch, and a walk using it winds around the missing square.
- **Fix [proved]:** take foot(T) to be the graph of edges of squares of T. Every walk then lies in I(T), which is
  simply connected, so the winding argument is valid.
  - The paths used in sec. 7 are paths along common boundaries of touching tiles, which lie in both edge graphs.
  - So the applications are unaffected, provided every "simple path" in the touching relation is taken along
    common boundary edges.
- [cert] On real tiles the distinction never arises:
  - no tile (and no tilde tile) to c = 1500 has a chord edge (both ends in foot(T), neither incident square in T)
    or a phantom square (not in T, all four corners in foot(T)): L61 = 0;
  - every touching path found uses only common boundary edges.

  So also the slope in Def. 9.3 (an average over "squares contained in T") agrees with the average over T's squares.
- The rest of the proof (dual-cycle contraction, maximal S* argument, drawing argument) I read and found correct
  in outline. The "cut-vertex" step needs the dual cycle C' to remain simple after the contraction, which holds for
  a face C'' whose intersection with C is contiguous.

## 7. Secs. 8-9, boundary strings and adjacency reduction [cited, consequences cert]
- **Lemma 8.1.** Pick's-theorem argument correct: a lattice triangle of area det/2 has no other lattice points.
- **Lemma 8.2.** Uses Thm 7.4 (the touching graph is the triangular lattice). Correct in outline.
- **Lemma 9.6** (l.induct-adjacency). "It can be checked by hand ... that such pairs are left- or subtile-lattice
  adjacent" is not written out. Its label-free content for the pairs that occur is [cert] (`annals_96.py`).
- **Lemma 9.7** (l.odomboundarystring), line-checked against the LaTeX.
  - Case i = 1: correct. It uses c_1 > c_2, c_3 (strict, true outside the Diamond case) and the sign in Lemma 5.1(e)
    to fix the direction of the string.
  - Case i = 3: correct as an induction. The string is the concatenation of the C_3 boundary strings of T_1^+ and
    T_2^+ (Lemma 8.1), with the offsets e.string-tiles / e.string-slopes, which I re-derived from Lemma 5.1.
  - Case i = 2: "similar", not written out.
  - The induction implicitly gives that the interior string tiles are iterated subtiles of T0 (proper ancestors),
    which (M) needs. This is stated after Lemma 8.1 ("it is not hard ... to show inductively") and not proved
    separately. [cited]; consistent with every seam point to 1500 (sec. 3.3).
- **Lemma 9.8** (l.otile). Compatibility [cert] (L101); the Moreover clause: see 3.3.

These are used only for existence (tile odometers glue, the global odometer is periodic). For c <= 1500 that is
replaced by the direct certificate of sec. 3, which does not use them.

## 9. M6: sec. 4 (Ford/Diamond) and the existence inputs (secs. 8-9)

### 9.1 Sec. 4, run literally [cert] (`annals_fd.py 38 26 1500`, log `annals_fd_1500.log`)
- **Lemma 4.1 (l.fordodo).** Built from its own prescriptions for every reduced p/q with q <= 38:
  - the outer two layers ceil(p x1 x2 / q);
  - E_1..E_4 copied from the parents;
  - the three translation rules.
  All five prescriptions are consistent and cover [0,q]^2 (451 squares), and the extension is consistent on a
  window (449).
- **Lemma 4.2 (l.fordlap).**
  - Lap is periodic and Lap = 1 on d[0,q]^2.
  - The "moreover" values as printed, Lap = 1, 0, -2 at points of [1,q-1]^2 on 2, 3, 4 of the dE_i, hold in all
    9744 + 896 + 1 cases. k = 4 occurs only at q = 2, the centre, and that is [proved]: a point on dE_1, dE_2, dE_3,
    dE_4 forces q_1 = q_2.
  - Lap <= 1 everywhere, and a = A_pq v on the generators.
- **Lemma 4.5 (l.diamondodo) and Lemma 4.6 (l.diamondlap), k <= 26.**
  - The closed form and the three translation rules are consistent.
  - Lap is periodic, Lap = 1 on T_k \ T_k', and Lap = (-1)^(x1+x2) - [x1 = 0] on T_k'.
  - Lap <= 1.
- **Sec. 4 = sec. 9.** For every Ford circle (q^2, 1 + 2pq i) (449) and every diamond circle (26) in the tree, the
  sec. 4 Laplacian pattern equals the pattern of the sec. 9-10 construction (`annals_odo.py`, built from units and
  lines by Def. 9.3) with the identity alignment. So the sec. 4 odometers are the Def. 9.3 tile odometers, up to an
  odometer translation, in this range.
- **Sec. 5 symmetry reduction, at pattern level.** Every Ford and diamond circle of the period has the pattern of a
  sec. 4 odometer of the same curvature, up to the identity or a 90-degree rotation. That covers 898 Ford (450
  identity, 448 rotated) and 50 diamond (25 + 25).
  - A 90-degree rotation R is what (c, z) -> (c, -z) does to A_C: A_{-C} = R^T A_C R. So g o R is an integer
    odometer for the image circle with the rotated Laplacian. [proved; the claim that the sec. 9 construction is
    equivariant is the paper's "obvious way", certified here.]
  - The shift rule g_{C'} = g_C + h_w is correct as printed: h_w is integer valued, Lap h_w = 0, and its quadratic
    part is A_{C'} - A_C.

### 9.2 Sec. 4: proofs
| statement | Annals' proof | our documents | verdict |
|---|---|---|---|
| Lemma 4.1 | complete (Cases 1-3 read; Case 3's ceil argument holds, including the equality case x_1 = q_1) | used by L13 as complete (R7) | correct |
| Lemma 4.2, first clause (periodic; Lap = 1 on d[0,q]^2) | complete, written | L13 (R7) | correct; this is the Ford base of LAP's Theorem W |
| Lemma 4.2, moreover (1/0/-2) | one case written, the rest "similarly" | L13 `C1a_ford_repair.md` proves the values it uses, for all q (R7) | correct; [cert] q <= 38. For LAP's 10.3 induction base, check that L13's list covers every k = 2, 3 configuration of the three E-layouts (I have not cross-checked L13's list against LAP's needs) |
| Lemma 4.5 | one consistency case stated ("we then compute"), the others "similarly" | not covered | correct ([cert] k <= 26); proof is routine algebra, not written |
| Lemma 4.6, third clause (interior formula) | "by inspection" | `DIAMOND.md` Lemma D0 [proved] | correct |
| Lemma 4.6, first two clauses (periodic; Lap = 1 on T_k \ T_k') | "analogous computations", not written | not covered | correct ([cert] k <= 26); **proof missing**: this is the diamond base of LAP's Theorem W |
| sec. 4 odometers are Def. 9.3 tile odometers | asserted (Lemma 9.10, after Def. 7.1, proofs of 9.8 and 10.3), never proved | - | **Ford: [proved]** (sec. 9.6; Prop. 5.4 erratum a30 = -p). **Diamond: [proved]** (sec. 9.7; the earlier "slope offsets [cert] k <= 26 via Liouville" of sec. 9.6 is superseded, M50 per R18) |
| Props. 4.3, 4.7 (maximality) | 4.3's Claim false (L13); 4.7 sketch | replaced by Lemma BR' (R8b), L13, DIAMOND.md | not needed |

### 9.3 Lemma 9.6's "checked by hand" [proved, symbolic, for the touching pairs of the figure at generic circles; scope corrected in sec. 10.10] (`annals_96sym.py`, log `annals_96sym.log`)
- The basis is v21, v32 (and a21, a32) with Gaussian-rational coefficients, using only Lemma 5.1 (a), (b), (c). The
  flip is v(child, parent) = i v(parent, child), with the paper's normalisation C3 parent of C2 parent of C1. Under
  these:
  - every R_s^t is subtile-lattice adjacent to h0 (the first statement of 9.6, all 12);
  - every T-R pair drawn adjacent in Fig. f.righttile (18 pairs) is left- or subtile-lattice adjacent.
- These hold as identities, so for every circle at once.
- The pairs come from the figure. Their completeness is T6's first clause (Lemma 7.3, via Lemma 6.1 in Claim 7.7),
  and the figure layout equals the real layout for every in-scope circle to 1500 (`annals_fig.py`).
- Mutation test: replacing R_i^1 = T_i^+ - v_0j by T_i^+ + v_0j makes 7 pairs fail.
- The T-T pairs: (T_i^s, T_j^-s), i != j, are subtile-lattice adjacent (Lemma 9.10's claim), and (T_1^s, T_m^s)
  and (T_1^+, T_1^-) have no relation (handled by the double decomposition).

### 9.4 Lemma 8.1 offsets, Lemma 9.7 for all i, string tiles are proper ancestors [proved, symbolic] (`annals_strings_sym.py`)
- **e.rioffset has a sign typo.** cent(T_i^-) - cent(R_i^-) = **+v_ji**, not -v_ji. This holds symbolically for
  i = 1, 2, 3, and numerically on all circles c <= 200.
  - cent(R_i^+) - cent(T_i^-) = v_ki is as printed, up to the common sign of the pair (v, a). Precisely (M84, L8
    TRELLIS_CHECK sec. 6 item 1, `o81sign.py` rerun on this file's scripts): it is i·v_ik, i.e. -v_ki for i = 1 and
    +v_ki for i = 2, 3 (genealogy sign), with slope offset i·a_ik; this is Trellis's form.
  - Slopes match.
  - Also in the statement of Lemma 9.7 the slope offset of h_{R_i^+-} is printed as (v_i0 +- v_0i)/2. It should be
    (a_i0 +- a_0i)/2. Typo.
- **Decomposition of the C_i boundary string of T0** (positions and slopes):
  - i = 1: R_1^-, T_1^-, R_1^+ are consecutive tiles: offsets v(C2,C1) and v(C3,C1), both C_1-lattice neighbours.
  - i = 2: R_2^- -> T_2^- is two consecutive tiles (offset v(C3,C2), a C_2-lattice neighbour); T_2^- -> R_2^+ is
    the C_2 boundary string of T_1^+. So "i = 2 is similar to i = 3" is true, but the decomposition is not the
    literal 2 <-> 3 image: only C_1 has C_2 as a parent.
  - i = 3: R_3^- -> T_3^- is the C_3 boundary string of T_1^+, and T_3^- -> R_3^+ that of T_2^+ (as Annals says).
- **String tiles are proper ancestors [proved, given Lemma 8.1's concatenation].** By induction on c, using DEC:
  - the interior tiles of T0's C_i string are T_i^- (a subtile) together with the interior tiles of the C_i strings
    of T_1^+ or T_2^+;
  - by induction those are proper ancestors of those subtiles;
  - 2-tile halves have no interior tiles.
- **Lemma 8.1's concatenation step: still a sketch.** Annals' reduction ("fails only if the triangle cent(T_i^-),
  cent(R_i^-), cent(R_i^+) contains another tile centre") plus Pick is correct as a heuristic.
  - A proof needs the face description of strings used in Lemma 8.2's proof (the string is the left fringe of the
    faces of the triangular touching graph met by the open segment).
  - It also needs the fact that a unimodular triangle (area det/2, Pick: no other lattice points) does not change
    the left fringe.
  - I have not written this. It is a planar statement about the triangular lattice, independent of the circles.
  - Status [cited, plausible]; its consequences are [cert] to 1500 (the (M) string check, 429,764 seam points).
  - **Superseded (M84 note, L8 TRELLIS_CHECK sec. 6 item 2).** Do not cite this bullet. The Annals reduction is wrong
    (10.3); the concatenation is proved in 10.7 (c_i > 1) and 10.8 / 10.15 (c_i = 1). At c_i = 1 the "independent of
    the circles" sentence is false: the diagonal δ of the unit string graph is chosen per occurrence (10.15 (2)-(3)),
    as L8's witness at root (4, 1+4i) shows. Equivalent external citation: Trellis `BoundaryStringConcatenation`
    (`horientation` hypotheses) + `UnitOccurrenceOrientationUnique`.

### 9.6 Sec. 4 odometers are Def. 9.3 tile odometers (referee 12 F4)
LAP's Theorem W and its sec. 6 reduction apply Lemmas 4.2 and 4.6, which are about the sec. 4 functions g_pq and g_k,
to the sec. 9-10 odometer g_C. That needs the identification "g_pq on [0,q]^2 (resp. g_k on T_k) is a Def. 9.3 tile
odometer whose subodometers are the E_i (resp. the parent and unit pieces)". Annals asserts this and never proves it.

**Ford: [proved]** (`annals_fordid_sym.py`, log `annals_fordid_sym.log`). Induction on q, base q = 1.
- Base q = 1: g_{p,1} on [0,1]^2 is 0, 0, 0, p, the Def. 9.3 unit odometer of (1, 1 + 2pi), since Im z = p (with the
  corrected base value, sec. 2).
- Step: by Lemma 4.1, g on each E_i is a parent odometer translated plus an integer affine function, and the
  E_i together with the outer-layer rule cover [0,q]^2 consistently.
- It remains to check Def. 9.3's centroid and slope conditions. This is done symbolically in (p1, q1, p2, q2), with
  p = p1 + p2, q = q1 + q2, from Prop. 5.4's vectors and Lemma 5.1 (a), (b):
  - E_1 = T_1^+, E_2 = T_1^-, E_3 = T_2^+, E_4 = T_2^-, positions and slopes all identically;
  - the reference slope is slope(g_pq) = (p/2)(1+i). [proved] by telescoping the outer-layer formula: g = 0 on the
    two axes, g(q,y) = p y, g(x,q) = p x. Also asserted numerically for q < 30.
- T_3^+- is degenerate (Def. 9.3 imposes nothing). **M50 (R18 referee_19 sec. 2.5):** Annals' note after Def. 7.1
  (l.1370) says the footprint condition "is only necessary to check", but never checks it. It is true. With
  v21 = -q1 + q2 i, the line footprints are cent0 ± (v21 - i v21)/2 = (q2, q) and (q1, 0). These are lattice points of
  [0,q]² for all q1, q2 >= 1. [proved, R18 S3]. Annals NIT: l.1370 writes v_12 where Def. 7.1 gives v_21. That points
  to (0, q2), (q, q1), also on ∂[0,q]², so it has no consequence.
- **M50: bijection.** `annals_fordid_sym.py` now asserts that E_1..E_4 -> {T_1^±, T_2^±} is a bijection. R18's
  mutants F7/F8 (E4 dropped, E4 = a copy of E1) previously passed.
- **M50: parent order and signs.** Prop. 5.4's parent order is Annals' clockwise (proper) order; Lemma 5.1(b) is
  chiral, and R18 checked this (S2, S4c, N5). Prop. 5.4's printed (v, a) are the NEGATIVES of the forest's data. That
  is harmless (a common sign swaps T_i^+ and T_i^-), but labels taken from Prop. 5.4 have T^± swapped relative to the
  forest.
- **New erratum (Prop. 5.4, p.fordlattice).** a(C3,C0) is printed as -p i; it is -p.
  - With -p i, sum_i a_i0 = p - p i != 0, against Lemma 5.1.
  - A_pq (0,-q) = (-p, 0).
  - Lemma 4.1's own rule g(x + (0,-q)) = g(x) + (-p, 0).x uses -p.
  - The script asserts that the printed value breaks the third Lemma 5.1(b) relation.
- **Frames (rewritten M50, R18 sec. 2.8).**
  - Every left-line Ford circle (q², 1 + 2pq i), any integer p coprime to q, is covered DIRECTLY, in its own proper
    labels. Conjugates are included: conj maps Ford(p,q) to Ford(-p,q), exchanging q1 and q2.
  - The right-line Ford circles are the ρ-images, with ρ: z -> 2+2i-z orientation-preserving.
    - Tiles: the data transport is [proved] (R18 sec. 6: v' = ε i v; 11.16 FE).
    - Odometers: a' = ε i (a - (1+i) conj v). This transport is REPORT 10.4's sketch plus the pattern-level [cert] of
      `annals_fd` SYM. It is not 9.6.
  - No orientation-reversing transport is used in 9.6.
- (old wording, superseded:) Other orientations of Ford circles: by the sec. 5 symmetries (90-degree rotation, shifts), sec. 9.1, [cert] to 1500;
  equivariance of Def. 9.3 under the rotation is the paper's "obvious way".

**Diamond: structure [proved], slope conditions [cert]. SUPERSEDED by sec. 9.7 (M50, R18 sec. 2.9); kept for the record.**
- Pieces of the parent C_{k-1}.
  - On T_{k-1} (offset 0 in Annals' frame centred at (0,k)), g_k = g_{k-1} literally: the closed form does not
    depend on k.
  - On T_{k-1} + (0,2), g_k(x) - g_{k-1}(x - (0,2)) = floor((t+2)^2/4) - floor(t^2/4) = t + 1, with t = x1 - x2.
    That is affine with integer gradient.
- Unit pieces. The mixed difference of g_k on a square with lower-left corner (a, b) is [a - b odd] (DIAMOND.md D0's
  computation). The four unit squares, (k-1, k), (-k, k-1) (a - b odd) and (k-1, k-1), (-k, k) (a - b even), so get
  mixed difference 1, the unit odometer of (1, 1+2i), and 0, that of (1, 1). This matches P1 sec. 3.3's placement of
  the unit subtiles.
- The Def. 9.3 slope offsets for the diamond pieces (Prop. 5.5's a-vectors) are not checked symbolically. They are
  [cert] for k <= 26.
- Why that certificate is an identification and not just agreement of patterns: if g and g' are integer odometers for
  the same A_C on the same lattice with Lap g = Lap g' (after a translation), then g - g' is harmonic and Lambda-
  periodic up to an affine function, hence affine (Liouville). An integer-valued affine function has integer
  coefficients, so g' is an odometer translation of g.
- Applied to DCMP and FCMP in `annals_fd.py`: the sec. 4 odometers coincide with the sec. 9-10 ones up to odometer
  translation for all Ford q <= 38 and diamond k <= 26, so their restrictions are Def. 9.3 tile odometers there.

**(M) at c_i = 1 (referee 12 F2).** Noted: the c_i = 1 base case (four cyclically left-lattice adjacent unit tiles)
is in the proof of Lemma 10.2, not in Lemma 9.8's Moreover clause, which assumes c_i > 1. My `annals_moreover.py` skips
c_i <= 1 directions (4,660 to 1500, "skip_ci<=1"). The c_i = 1 situation is checked only through the WEB certificate.

### 9.7 Diamond base: Lemma 4.5, Lemma 4.6's boundary clause, and diamond sec. 4 = Def. 9.3 (M6c)
- **Lemma 4.6 boundary clause (Lap g_k = 1 on T_k \ T_k').** `annals_diamond_sym.py 60`, log `annals_diamond_sym_60.log`.
  - Each boundary vertex gets a signature: the boundary equation s, signs, parities of x1 and k, and for each
    neighbour whether it is in T_k or which of the six generators/inverses brings it back, with that point's sign and
    parity.
  - On a signature, Lap - 1 is a polynomial in (u, w), x1 = 2u + e, k = 2w + f, once the zero-sign constraints are
    imposed. All 64 signatures give the zero polynomial, so Lap = 1 at every point of every verified signature, for
    every k.
  - Mutation test: changing one generator constant by 1 makes 18 signatures fail.
- **Lemma 4.5 consistency.** Numerically for k <= 60. Symbolically on the 26 overlap signatures (generator, signs,
  parities); on families where x1 is an affine function of k, that function is fitted from the samples and imposed.
  **M50: that fit is a hidden finite check (R18 sec. 3.2).** It is replaced by R18's all-k proof:
  - Only the six generator translates of T_k meet T_k: μ = a(0,-2k) + b(k+1,k) needs |b|(k+1) <= 2k, so b ∈ {0, ±1},
    and then a is forced.
  - The overlaps are seven explicit families:
    - G1: x = (e, 2k), e ∈ {-1, 0, 1};
    - G2: x = (-j, j), 1 <= j <= k, and (-1-j, j), 0 <= j <= k-1;
    - G3: x = (j, j), 1 <= j <= k, and (j+1, j), 0 <= j <= k-1.
  - On each family the signs and the parity are fixed, so the rule is a polynomial identity in (j, k). Each is a sympy
    identity (R18 `r19_diamond97.py` S4). The cocycle conditions and a_i = A_k v_i are R18's S2.
  - **Annals slip (new, R18):** l.780 lists (-j, j) for j = 1..k-1. It should be j = 1..k: the point (-k, k) is
    also in the overlap, and the identity holds there.
- **Completeness of the signatures: [cert] here; [proved] in REPORT 10.1** (`annals_diamond_stab.py`, the arrangement
  argument; R18 reran it IDENTICAL but did not referee it line by line). No new boundary signature appears after
  k = 5, and no new overlap signature after k = 4, up to k = 60.
- **Union lemma (M50, R18 sec. 3.3; Def. 9.3 needs T_k = the union of the six pieces).** It was unstated before; R18
  proved it by hand:
  - T_k's squares are the L1-ball |c1| + |c2 - k| <= k in square centres.
  - The two T_{k-1} copies are the radius-(k-1) balls about (0, k ∓ 1), both inside T_k.
  - A square with c2 > k lies in the upper copy, except the units (k-1, k) and (-k, k); symmetrically below.
  - Only the two copies share squares, and they are the largest pair (Def. 7.1's overlap).
  - [proved, R18], checked for k <= 150.
- **M50: bijection.** `annals_diamondid_sym.py` now asserts that the six pieces map bijectively onto
  {T_1^±, T_2^±, T_3^±}. R18's mutant D7 (one unit dropped) previously passed. The sign-branch choice in `unit()` at
  k = 10 is valid for every k >= 1 (commented).
- **Diamond sec. 4 = Def. 9.3 [proved]** (`annals_diamondid_sym.py`), symbolically in k from Prop. 5.5's vectors (its
  a-vectors sum to 0 and equal A_k v: the latter is checked in R18's `r19_diamond97.py` S2, not in
  `annals_diamondid_sym.py`). Prop. 5.5's order is the clockwise one, and its printed data is the negative of the
  forest's (R18 3.6):
  - the two C_{k-1} pieces are T_3^-+;
  - the (1, 1+2i) unit squares are T_1^-+;
  - the (1, 1) unit squares are T_2^+-;
  - all centroid and slope conditions hold identically.

  The slopes are [proved] in the docstring:
  - slope(g_k on T_k) = (k/2)(1 - i), from the x1 -> -x1 symmetry and floor((t+1)^2/4) - floor((t-1)^2/4) = t;
  - each unit square's gradient has a closed form.

  Together with the piece structure of sec. 9.6 and the unit mixed differences, this makes g_k a Def. 9.3 tile
  odometer. It is proved by induction on k, from the base c = 4, which is the Ford tile with q = 2.

### 9.8 Ford 10.3 base vs L13, diamond k-rule, Lemma 8.1 concatenation (M6d)
**Cross-check of L13 against LAP sec. 6's FD base.** LAP's counting reduction needs, for each FD circle, "Lap g_C = P_C
on Z^2". P_C is the predicted pattern: 1 on dT, 3 - k - 1[cent] at k >= 2, and recursion inside subtiles.

Ford: covered, no gap. L13 `C1a_ford_repair.md` proves the following for all q:
- Lemma W (sec. 2.2): web(T) = int T minus the open piece interiors consists exactly of the four arms and two corners,
  in both layouts q_1 > q_2 and q_1 < q_2, and web(T) = {(1,1)} for q = 2.
- Lemma L (sec. 2.1): Lap = 1 on arms, 0 at corners, -2 at the q = 2 centre. The degenerate cases a = 1 and m = 3
  are covered.
- Lap = 1 on dT is Lemma 4.2's first clause, with a complete published proof.

I checked that the 10.3 counts agree on these points, using the E_i as the Def. 9.3 subtiles (sec. 9.6) and not
counting degenerate T_3 (whose footprint is on dT0):
- arms have k = 2;
- corners have k = 3: in the q_1 > q_2 layout, (b,a) lies on dE_1, dE_2, dE_3 and not on E_4, since b > a; in the
  q_1 < q_2 layout, (a,a) lies on dE_1, dE_3, dE_4;
- the q = 2 centre has k = 4;
- for q >= 3 the centre lies in int E_1 (and int E_2), so it is not a web point.

So L13's values are exactly 3 - k - 1[cent] at every k >= 2 point. Points on <= 1 boundary follow from the restriction.
Other Ford orientations: sec. 9.1 symmetry [cert] (equivariance of Def. 9.3 under the rotation is the "obvious way").

Diamond: Lemma 4.6's formula is not the k-rule, and the equality was not written.
- [cert] `annals_diamond_krule.py 100`, log `annals_diamond_krule_100.log`: at every point of T_k' on >= 2 of the six
  piece boundaries (only k = 2 and k = 4 occur), (-1)^(x1+x2) - [x1 = 0] = 3 - k - 1[cent], for k <= 100.
- At points on <= 1 boundary the agreement is automatic: the pieces are translates of g_{k-1} plus affine terms, and
  the formula is invariant under (0,2).
- A symbolic proof would use the same signature method as sec. 9.7. Not done.

**Lemma 8.1's concatenation step, stated precisely (S81).** Let Lambda = Z w1 + Z w2 and w3 = -w1 - w2. Let G be the
graph on Lambda with edges +-w1, +-w2, +-w3 (the touching graph of a regular tiling, Thm 7.4 / Lemma 8.2), drawn with
straight edges, so its faces are the lattice triangles of area det/2. Annals' string from A to B is a sequence
A = P^0, ..., P^n = B of G-adjacent points such that every interior P^m lies in the closed left half-plane H of the
ray AB and is G-adjacent to a point outside H.
- (i) The string from A to B exists and is unique. This is asserted in Annals ("not hard to show").
- (ii) **[S81]** If M is strictly left of AB, the triangle AMB has area det/2, and **A and B are not G-adjacent**, then
  string(A,B) = string(A,M) followed by string(M,B).

The non-adjacency hypothesis is necessary, and Annals omits it.
- If A and B are adjacent, (A, B) is a string.
- Unimodularity puts M at lattice height 1 to the left of the line AB. M need not be the third vertex of the face
  on AB: any height-1 point qualifies, e.g. d = (1,0), M = (5,1) in normal form (correction from L27).
- M's neighbours lie on its own row, the row above, or the line AB, so none is strictly right. Hence M is never an
  interior string point, the concatenation through M is not the string, and (ii) fails.

Our uses satisfy the hypothesis: R_i^+ - R_i^- = v_0i is never a C_i-lattice neighbour vector. [cert]
`annals_s81.py 1500`: 9,742 (circle, parent) pairs with c_i > 1, 0 violations. For c_i = 1 the C_i tiling is Z^2 and
the base case is Annals' four-unit-tile argument.

I have not proved (i) or (ii). A proof should use the face-sequence description from the proof of Lemma 8.2: the
interior string points are the vertices in H of the faces met by the open segment AB. (ii) then says that the
unimodular triangle AMB, which contains no other lattice point by Pick, does not change the left fringe. This is a
statement about one lattice, independent of the circles.

### 9.9 Row 15 and row 16 after M6
- **Existence (row 15):** [proved], except Lemma 8.1's concatenation step, now stated precisely as S81 (sec. 9.8). The
  hypothesis S81 needs (non-adjacent endpoints) is [cert] to 1500.
- **FD base (row 16):** [proved] for Ford: the sec. 4 to Def. 9.3 identification, Lemma 4.2 with L13's values, and
  10.3 counts.
- **FD base (row 16), Diamond:**
  - [proved]: the identification, Lemma 4.6's boundary clause and Lemma 4.5 on all verified signatures (stability of
    the signature list is [cert] to k = 60), and the interior formula (DIAMOND.md);
  - [cert]: the diamond k-rule equality, to k = 100.

## 10. M7: closing the residue (signature stability, diamond k-rule, S81, equivariance)

### 10.1 Diamond signature stability [proved] (`annals_diamond_stab.py 60`, log `annals_diamond_stab.log`)
- A boundary or overlap signature is determined by:
  - the parities of (x1, k);
  - the sign vector of a finite list F of 132 affine forms in (x1, x2, k). These are membership in T_k and T_k' for
    x, for each neighbour x + d, and for each n - v and x + v (v one of the six generators/inverses, affine in k),
    and the signs of the first coordinates.
- The generator choice is a function of the membership bits, since candidates are tried in a fixed order.
- On each of the 8 boundary runs (x1 = sx j, x2 - k = sy(k + s - j)) and the 4 axis points, every form is affine in
  (j, k). All lines are a j + b k + c = 0 with integer coefficients and |a| <= 2.
- K* = the largest k at a vertex of these arrangements (pairwise intersections, axis roots) = **4**.
- For k > K* the slice order is fixed, so the set of (sign vector, parities) at level k depends only on k mod 4.
- Every signature therefore occurs at some k <= K* + 4 = 8. The enumeration in `annals_diamond_sym.py` runs to
  k = 60, so its list is complete.
- With the per-signature identities (sec. 9.7), **Lemma 4.6's boundary clause and Lemma 4.5 hold for every k**.
- Periodicity re-checked numerically for 9 <= k <= 17.
- Note on Lemma 4.5's overlap families: there x1 is affine in k, fitted from samples. By the same arrangement
  argument the family is one line for k > K*, so two samples beyond K* determine it and the rest confirm it.

### 10.2 Diamond k-rule for all k [proved] (`annals_diamond_krule2.py`, log `annals_diamond_krule2.log`)
- Both sides depend only on the combo:
  - the set of the six piece boundaries containing x;
  - [x1 = 0];
  - [x = (0,k)];
  - the parity of x1 + x2.
- The combo is decided by 38 affine forms in (x1, x2, k) and parities.
- The critical k (triple intersections of the planes {f = 0}, coincidences of parallel lines) are all <= K* = 5.
- So every combo occurs by k = K* + 8 = 13. Exactly four combos occur (k = 2 and k = 4 points, and the centre at
  k = 2), and on each the formula equals 3 - k - 1[cent].

### 10.3 S81: Annals' argument is wrong as stated; corrected form [cert], instances [cert] (`s81_check.py`, `annals_s81_inst.py`)
**Annals' Pick argument is invalid.** Lemma 8.1's proof says the concatenation "fails only if the triangle
cent(T_i^-), cent(R_i^-), cent(R_i^+) contains another tile centre", and Pick rules that out. That is false in
general.
- Counterexample, in the standard triangular lattice (edges +-(1,0), +-(0,1), +-(1,1), the normal form of every
  touching graph under an orientation-preserving linear map): A = (0,0), B = (-1,1), M = (0,-1).
  - A and B are not adjacent; M is strictly left; the triangle AMB has area det/2.
  - string(A,B) = (A, (-1,0), B), while the concatenation is (A, (0,-1), (-1,-1), (-1,0), B).
- `s81_check.py 12 3`: 2,172 of 2,534 non-adjacent unimodular instances fail the triangle-only form.

**Corrected S81 (S81c).** If A and B are not adjacent, M is strictly left of AB, the triangle AMB has area det/2,
**and M lies on string(A,B)**, then string(A,B) = string(A,M) + string(M,B).
- [cert]: all 362 instances with B - A <= 12, plus uniqueness of simple strings for all 624 directions. Strings
  must be taken simple: Annals' "unique" can only mean that.
- Not proved in general. I found no short argument; the face-sequence description of Lemma 8.2's proof is the route.

**What Lemma 8.1 needs: the instances [cert].** For every circle C0 with c0 <= 1500 and every parent C_i with c_i > 1
(9,742 instances), in the coordinates of the C_i tiling:
- T_i^- lies on the string from R_i^- to R_i^+;
- that string is the concatenation of R_i^- -> T_i^- and T_i^- -> R_i^+.

Strings have length up to 22. So Lemma 8.1's conclusion holds in every instance to 1500, but the published proof
does not show it, and a general proof needs "T_i^- lies on the string" from the geometry of the Def. 7.1 offsets.
Status: **[cert] only; a genuine gap in Annals' proof of Lemma 8.1** (not just a missing hypothesis), so S81
remains open for general c.

### 10.4 Equivariance of Def. 9.3 under the sec. 5 rotation (FD orientations): sketch [proved], plus [cert]
- rho: (c, z) -> (c, -z) preserves tangency and clockwise order, so proper quadruples map to proper quadruples.
- Lemma 5.1(d) gives v' = +-i v and a' = +-i a, with the same sign for v and a.
- The successor rules and Lemma 5.1(b) are C-linear in v and in a separately. So the image quadruple's data are
  (eps i v, eps i a) throughout, with one sign eps per tree, which is harmless.
- Def. 7.1/9.3 offsets +-(v - i v)/2 and +-(a + i a)/2 then scale by eps i. So T_{rho C} = i T_C (rotation by 90
  degrees), and h_{rho C} = h_C o R^{-1} with R the rotation, whose slope rotates by i.
- Unit base: (1, 1 + 2z) -> (1, 1 + 2z') with z' = -1 - z, and Im z' = -Im z, which is the mixed difference of the
  rotated unit odometer. Lines go to lines.
- rho maps B_0 to B_{-1}; the shift (c,z) -> (c, z + 2c) maps back and adds the harmonic h_w (sec. 5, checked).
- **Not written:** that the forest of B_{-1} is the image of B_0's with the same base data up to sign. The base
  quadruple maps to a parent rotation of a semi-proper quadruple, and Annals' base data are themselves misprinted
  (sec. 2).
- The orientation-reversing symmetry (c, z) -> (c, conj z) does not preserve "clockwise". Annals uses it only to
  normalise labels.
- [cert]: every Ford/diamond circle of B_0 to c = 1500 has the pattern of a sec. 4 odometer up to the identity or a
  90-degree rotation (`annals_fd.py`, SYM).


### 10.5 M8: toward S81 for general c (time-boxed exploration)
The statement needed is (INST): "T_i^- lies on the C_i string from R_i^- to R_i^+, and that string is the
concatenation at T_i^-". It splits into two planar lemmas about one lattice and one circle-dependent inequality.

- **(F) Left-fringe characterisation [cert]** (`s81_fringe.py 14`, all 834 non-adjacent directions B - A with
  coordinates <= 14, in the standard triangular lattice).
  - Statement: for A, B not adjacent, the interior points of the unique simple string from A to B are exactly the
    points M != A, B in the closed left half-plane such that either M lies on the open segment AB, or the open
    segment AB crosses an edge MN with N strictly right.
  - This is the face-sequence description used in Annals' proof of Lemma 8.2: the left vertices of the faces met by
    the open segment.
  - Not proved here. It implies uniqueness of simple strings (task 3), since the fringe set determines the string,
    but the ordering along the fringe still needs a short argument.
- **(S81c) [cert]**, sec. 10.3.
- **(CROSS), the invariant [cert, all 9,742 instances to c = 1500].** An edge from T_i^- to a C_i-neighbour strictly
  right of the ray R_i^- R_i^+ crosses the open segment (`annals_s81_inst.py`, CROSS). By (F) this gives T_i^- on
  the string.
- **Where T_i^- sits, and which edge crosses.**
  - i = 1 (C_1 the youngest parent): always the edge (T_1^-, T_1^- + v(C_4, C_1)), in 4,022 of 4,022 instances.
  - i = 1 is in fact [proved]. R_1^- = T_1^- - v(C_2,C_1) and R_1^+ = T_1^- +- v(C_3,C_1) are two neighbours of
    T_1^- at 120 degrees (non-adjacent; `annals_s81.py`). So R_1^-, T_1^-, R_1^+ and W = T_1^- + v(C_4,C_1) form a
    rhombus, and the segment R_1^- R_1^+ crosses the edge T_1^- W.
  - In normal form this is one finite configuration up to lattice symmetry. Its string (R_1^-, T_1^-, R_1^+) and
    its uniqueness are covered by the exhaustive `s81_check.py` search.
  - i = 2, 3: T_i^- is the second point of the string (i = 2, 1,914 cases) or the second-to-last (i = 3, 1,914), or
    in the middle (946 each).
  - The crossing edge is not of a single relation type. It depends on the curvature rank of C_i among the parents
    (2 or 3) and on whether C_4 is a parent of C_i: four patterns, each involving C_4 or C_i's other parents.
- **Proof route for (CROSS) at i = 2, 3 (not done).** The crossing is a conjunction of sign conditions on cross
  products of lattice vectors v(.,.). Each cross product reduces, via Lemma 5.1 and |v_ij|^2 = c_i + c_j, to a
  linear combination of curvatures. So (CROSS) becomes curvature inequalities, one set per tangency order (the six
  orders of Fig. f.sixdecompositions), provable from c_1 > c_2 > c_3 and the Descartes relation. Cost estimate:
  moderate (24 sign conditions times the orders). Not started.
- **Clean negative so far:** no single invariant fixes the crossing edge for i = 2, 3, so there is no uniform
  one-line proof. The structure is a finite case analysis over tangency orders.

**Status of row 15 (existence), for general c (as of M8): BLOCKING** until (F), (S81c) and (CROSS) are proved. *Update M12: all three are proved ((CROSS) sec. 10.7; (F), (S81c) by L27), and the c_i = 1 case is fixed (secs. 10.8-10.9). Update M13: Lemma 9.6, which otileR uses, is false at Ford/Diamond pieces; row 15 is BLOCKING again, narrowly (sec. 10.10).* All three are
[cert]: (F) and (S81c) on the standard lattice to size 12-14, and (CROSS) and INST on every instance to c = 1500.
Annals' own argument for Lemma 8.1 is invalid (sec. 10.3).

**Base-forest correspondence for the rotation (task 4):** not started.


### 10.6 M9: (CROSS) for i = 2, 3: reduction and partial proof
Notation: A = R_i^-, M = T_i^-, B = R_i^+, all in the C_i tiling, whose touching graph is the triangular lattice on
Lambda_{C_i}. The edge vectors are +-v(P, C_i) for the three parents P of C_i.

**Step 1 (M is strictly left) [proved, all i].**
- cr(B - A, M - A) = cr(v_0i, v_ji) = -Re(conj(v_i0) v_ji). Lemma 5.1(b) gives v_i0 = v_ik - i v_ji, and
  i conj(v_ji) v_ji is imaginary, so this equals -Re(conj(v_ik) v_ji).
- The rotation of Lemma 5.1(e) gives Re(conj(v_ik) v_ji) = -c_i.
- So cr = c_i > 0. Also det(A - M, B - M) = det(Lambda_{C_i}), i.e. the triangle AMB is unimodular.

**Step 2 (reduction of (CROSS) to a wedge condition) [proved].**
- By Pick, the unimodular triangle AMB has no lattice point other than its vertices, including on its sides.
- Hence an edge MN whose direction lies strictly inside the angle AMB leaves the triangle through the open side AB.
  So N is strictly right of AB and MN crosses the open segment AB.
- Conversely, if no edge direction is strictly inside the angle, then every edge MN avoids the open triangle, and no
  edge from M crosses AB.
- So (CROSS) holds iff A - M and B - M do NOT lie in a common closed sector cone(e, e') of two consecutive edge
  directions.

**Step 3 (the pattern) [cert, all 9,742 instances to 1500; `annals_s81_inst.py`, WEDGE].** In normal form, the
pattern depends only on the curvature rank of C_i among C0's parents:
| rank of C_i | A - M, B - M | edge directions strictly inside the angle AMB |
|---|---|---|
| 1 (youngest; i = 1) | both edges (v(C_j,C_i), v(C_k,C_i), both parents of C_i) | 1 |
| 2 (middle) | one edge (to the oldest parent), one non-edge | 2 |
| 3 (oldest) | two non-edges | 3 |

In particular every instance has |det| = 1 in normal form, and the angle is never inside a closed sector.

**Step 4 (half-angle and sector lemmas) [proved, sketch].**
- Lemma 5.1(d) gives v(X,C)^2 = c_C c_X (z_X - z_C). So arg v(X,C) = (1/2) arg(z_X - z_C) mod pi: the direction of
  v(X,C) is half the angle of X's tangency point on C.
- The three parents' tangency points cut C into three arcs. Under the half-angle map the six edge directions
  +-v(P,C) are the images of the three parents, and the six sectors are the images of the three arcs, each taken
  twice (antipodally).
- A circle X tangent to C that is not a parent of C touches C inside one arc. So +-v(X,C) lies strictly inside the
  corresponding pair of opposite sectors.
- Proof: the tangency point lies strictly between two parents' points, and arg is monotone along the arc.

**Step 5 (rank 2, reduced to one orientation fact).** Take C_i = C2 (paper normalisation), with oldest parent C3 and
the other parents of C2 being C5, C6.
- One of A - M, B - M is +-e, e = v(C3,C2), an edge. The other, x, is +-v(C1,C2), and det(e, x) = +-1 because C1
  and C3 are tangent.
- In normal form e = (1,0) and x = (m, 1). Then m = 0 would make x an edge, impossible since C1 is not a parent of C2.
- The angle AMB contains an edge direction iff x lies in the sector adjacent to -e, i.e. m <= -1.
- Equivalently, det(f, x) > 0 for the parent vector f = +-v(C5 or C6, C2) with det(e, f) = 1.
- By step 4 this is an ordering of tangency points on C2: C1's tangency point lies on the arc of C2 between C3's
  point and the point of C2's other parent on the same side as C0.
- That is plausible from the picture (C1 sits in the curvilinear triangle C2, C3, C4 next to C0). The sign bookkeeping
  (the +- of the half-angle map against the signs fixed by Lemma 5.1(c), (e)) is not written. Status [cert].

**Rank 3 (C_i = C3): not reduced.** Both A - M and B - M are non-edges (v(C1,C3), v(C2,C3) up to sign). (CROSS) needs
their half-angle images to straddle a parent direction of C3, an ordering of the tangency points of C1, C2 and C3's
parents on C3. Same method as rank 2. Not written; [cert].

**Answer to "does every sign condition reduce to curvatures?":** No.
- The conditions in step 1 (left side, unimodularity) reduce to curvatures exactly.
- The wedge conditions for ranks 2 and 3 involve the vectors of C_i's own parents (C5, C6 for rank 2). Their cross
  products with v(C1,C_i) are not determined by the curvature order alone.
- They are determined by the cyclic order of tangency points on C_i (step 4), a statement about the Apollonian
  configuration. A proof by curvature inequalities alone is not available.
- The route that works is step 4 plus a short ordering argument about where C1 and C2 touch C_i relative to C_i's
  parents.


### 10.7 M10: (CROSS) proved for every slot i [proved] (`annals_cross_sym.py 1500`, log `annals_cross_sym_1500.log`)
This replaces the rank-by-rank route of 10.6 steps 3-5. No curvature input, no tangency-order case analysis.

Notation: q = (C0; P1, P2, P3) with (v21, v32, v13) as in `enumerate_quads`, parent slot i, C_i = P_{i+1}.
A = R_i^-, B = R_i^+, M = T_i^- (Def. 7.1 offsets, as in `annals_s81_inst.py`). Put alpha = A - M, beta = B - M,
and (a, b) = (alpha, -beta).

- **ALPHA [proved, symbolic].** (alpha, beta) = (-v21, i v13), (-v32, i v21), (-v13, i v32) for i = 0, 1, 2. These are
  lattice vectors of Lambda_{C_i} (not necessarily parent vectors of C_i), with definite signs. [Wording per R14 nit.]
- **MOVE [proved, symbolic].** Every quadruple with C_i as a parent is reached from C_i's own quadruple Q_i by a forest
  path whose steps all keep C_i (forest uniqueness). The two C_i-keeping children of q act by
  (alpha, beta) -> (alpha - beta, beta) and (alpha, beta - alpha). In (a, b) these are the mediant moves
  (a + b, b) and (a, a + b).
- **BASE [proved, symbolic].** Let Q_i have parent vectors e = vi0(Q_i), with e1 + e2 + e3 = 0. The child of Q_i
  replacing P_k has (a, b) = (-e_{k+1}, e_{k+2}).
  - -e_{k+1} = e_k + e_{k+2} lies strictly inside cone(e_k, e_{k+2}), so the cyclic order of the six edge
    directions is e_k, -e_{k+1}, e_{k+2}, -e_k, e_{k+1}, -e_{k+2}.
  - Hence -e_{k+1} and e_{k+2} are consecutive, and (a, b) spans one closed sector S.
- **Invariant.** A closed convex cone is closed under +. By BASE and MOVE, a and -beta = b lie in one closed sector S
  of consecutive edge directions for every instance (UNI). Also det(a, b) is preserved by the moves, so it equals
  det(e_{k+2}, e_k) != 0: the triangle AMB is unimodular. This recovers |det| in step 1 without Lemma 5.1(e).
  **Sign (R14-2).** cross(B - A, M - A) = -det(a, b) = det(e_{k+2}, e_k) = det(e_1, e_2)(Q_i), since the three
  cyclic determinants of e1 + e2 + e3 = 0 are equal. It is positive by e.lattice.determinant for Q_i, and = 1 for the
  semi-proper base Q_i (e = (-1-i, 1, i)). So "M strictly left of AB" does use Lemma 5.1's determinant sign. [cert by
  R14: cross = c_i on all 11,174 instances.]
- **CONE [proved, symbolic].**
  - Setup: S = cone(p, r) with p, r consecutive, a = l1 p + l2 r and b = m1 p + m2 r (all coefficients >= 0),
    D = l1 m2 - l2 m1 != 0, t = sign D.
  - Then t(p - r) = t(m1 + m2)/D * a + t(l1 + l2)/D * (-b), and both coefficients are > 0.
  - p - r = +-(third direction) is an edge direction, since for S = cone(e_k, -e_{k+1}) we get
    p - r = e_k + e_{k+1} = -e_{k+2}.
  - So an edge direction lies strictly inside the angle between alpha and beta, i.e. the angle AMB.
- **Conclusion.** By the Pick reduction (10.6 step 2), the edge from M in that direction has its far end strictly right
  of AB and crosses the open segment AB. That is (CROSS) for i = 1, 2, 3 and every curvature rank.
  - The rank table of 10.6 step 3 is a corollary: rank 1 = the first step (a, b both edges), rank 2 = one coordinate
    still an edge, rank 3 = both strictly inside S.
- **Checks.**
  - Symbolic: generic Gaussian vectors, sympy, exact.
  - Numeric, all 9,742 instances to c = 1500: UNI holds, and the (a, b) obtained by running MOVE from BASE along the
    actual forest path equals the instance's (a, b) (MOVEN).
  - Mutation test: flipping the sign in 2T_i^-, swapping the two move rules, or using beta instead of -beta each make
    the script FAIL. The last gives UNI = 0, which is (CROSS) itself.
- **Cross-check with L27's exact criterion [cert]** (`annals_crit3.py 1500`, log `annals_crit3_1500.log`). L27 STRINGS.md
  sec. 6, criterion 3, holds on all 9,742 instances: det(B - A, M - A) = 1, e* is unique, and
  0 < cross(M - A, e*) < cross(B - A, e*). This independently confirms T_i^- on the string by L27's route.
- **Answer to M9's question, revised.** The condition does not reduce to curvature inequalities, and it does not need
  to. It is a sign invariant of the Stern-Brocot descent around C_i. 10.6 steps 3-5 are superseded; step 4 (the
  half-angle lemma) is no longer used.
- **Scope.** c_i >= 1: for c_i = 1, Q_i is the semi-proper base quadruple (BASE is generic). The c_i = 1 case also
  needs G1 strings, because the statement is false as literally defined (sec. 10.8). c_i = 0 is excluded by Lemma
  8.1's hypothesis.
- **From (CROSS) to Lemma 8.1 (R14-3).**
  1. (CROSS) gives an edge from M strictly inside the angle AMB. Its far end is strictly right of AB, and M is
     strictly left: cross > 0, by R14-2.
  2. So M is in L27's left fringe, and by (F) M is an interior point of string(A, B).
  3. In normal form the triangle has cross = det Lambda = 1, so L27's (S81c) applies.
  4. Hence string(A, B) = string(A, M) + string(M, B), which is Lemma 8.1's concatenation.
- **Non-adjacency of A, B (R14-4) [proved].** (S81c) needs A, B non-adjacent.
  - Suppose B - A were an edge. In normal form A = 0 and B = e1, and M is at height 1 (unimodular, left).
  - Every edge from M ends at height >= 0, so none crosses the open segment AB. That contradicts (CROSS).
  - This is ADJ's mechanism. It upgrades `annals_s81.py`'s [cert] to [proved].

### 10.8 M11: Lemma 8.1 for parents of curvature 1: false as stated, fixed [proved + cert] (`annals_s81_c1.py 1500`, log `annals_s81_c1_1500.log`)
**Scope.**
- Lemma 8.1 (l.boundarystring) and Lemma 9.7 assume only c_i > 0, so unit circles (c_i = 1) are included. Lines
  (c_i = 0) are excluded.
- Lemma 9.8's proof uses 9.7 for every c_i > 0. It excludes only c_i = 0 (Ford).
- The base case c_i = 1 of left-lattice adjacency, which cites "the proof of Lemma 9.8" plus a hand check of four
  unit-circle tiles, sits in the proof of Lemma 10.2 (l.web, l.2135). [Citation corrected per R14-8; earlier text
  said 9.10.]
- These are invocations of Lemma 8.1 with c_i = 1, and they form an INFINITE family, not finitely many
  configurations: 1,432 instances to c = 1500, with B - A unbounded. The only C_i that occur are (1, 1) and
  (1, 1+2i).

**The literal statement is false [proved, smallest case; cert for all instances to 1500].**
- For c = 1 the tile is one square s_x and Lambda = Z^2. "Touch" (the boundaries meet in a simple path with >= 2
  vertices) means sharing an edge, so the touching graph is the 4-neighbour grid. Annals' proof of l.stringpair says
  as much ("triangular ... unless c_0 = 1").
- Smallest counterexample: C0 = (4, 1+4i), C_i = (1, 1), A = 0, M = (0,1), B = (1,2), d = B - A.
  - An interior string point P needs 0 <= h(P) := cr(d, P) = y - 2x and a 4-neighbour with h < 0.
  - A 4-step lowers h by at most 2, so h in {0, 1}.
  - From A the only such neighbour is (0,1). From (0,1) there is none, and B is not adjacent to it.
  - So no string from R_i^- to R_i^+ exists, and the "C_i boundary string" is undefined.
- In general the admissible band has width max(|d_x|, |d_y|) < |d_x| + |d_y|, so it is not 4-connected whenever d
  is not axis-parallel.
- Exhaustive check: no 4-grid string A -> B in any of the 1,432 instances. Annals' remark that strings exist uniquely
  in any regular tiling is false for the square tiling.
- With 8-neighbour (king) adjacency instead, strings exist but there are two of them, so uniqueness fails. That is
  not a fix either.

**Fix [proved].**
- For c_i = 1, take strings in the triangular graph G1 on Z^2 with edges +-1, +-i, +-(1+i). These are +-v(P, C) for
  the parent vectors e = vi0(base) = (-1-i, 1, i) of the base quadruple.
- That is all Lemma 9.8's slope argument uses: consecutive string tiles differ by +-v(C_i, C_i^n).
- G1 is the standard triangular normal form, so L27's (U), (F), (S81c) and the Pick reduction (10.6 step 2) apply
  verbatim.
- The mediant invariant of 10.7 has the base cases it needs:
  - C_i = (1, 1) is the centre of the base quadruple, so BASE (symbolic, generic) applies with e = vi0(base). The
    child replacing (1, 1+2i) has curvature 1. It belongs to the semi-proper forest but is not a proper instance, and
    its descendants are covered by the second base case, by translation. [Wording per R14-8.]
  - C_i = (1, 1+2i) is slot 0 of the base quadruple, where (a, b) = (alpha, -beta) = (-1, i), consecutive in G1.
  - MOVE then applies unchanged.
- Hence (CROSS) and the concatenation hold in G1 for every c_i = 1 instance.
- Cert to 1500: G1 strings are unique, the concatenation holds, and UNI(G1) holds in all 1,432 instances.
- **G1 is forced, not a choice (R14-8).** Lemma 9.8's slope argument needs every string step to be +-v(C_i, C_i^n),
  and 1 - i is not a parent vector of a unit circle. The planar diagonal G1' = grid + +-(1, -1) also passes the
  string cert, but that is irrelevant: G1' strings are not admissible.

**Lemma 9.8's l.stringpair step for c_i = 1:** done in sec. 10.9 [proved; cert].

### 10.9 M12: the l.stringpair step of Lemma 9.8 for c_i = 1 with G1 strings [proved; cert] (`annals_stringpair_c1.py 1500`, log `annals_stringpair_c1_1500.log`)
**Statement (SP).**
- Setting: q a proper quadruple with c0 > 1, and a parent C_i with c_i = 1. T0^i = T0 + v_i0. R^-+ are the unit
  squares with cent = cent T0 + (v_i0 -+ v_0i)/2.
- R is the G1-string from R^- to R^+, and S the G1-string from R^+ to R^-. int(.) is the union of the footprints (4
  vertices each) of the interior tiles.
- Claim: foot(T0) ∩ foot(T0^i) = int(R) ∩ int(S).
- This is the step "so T_0 ∩ T_0^i equals the intersection of the interiors" in Annals' proof of Lemma 9.8.

**Cert, of the statement itself, on all 1,432 instances to c = 1500.**
- RS: R and S exist, are unique, and S = sigma(R).
- IN: int(R) tiles ⊆ T0 and int(S) tiles ⊆ T0^i.
- SP itself, with P := foot(T0) ∩ foot(T0^i) an induced simple 4-path.
- ENDP: R^- and R^+ each meet P in exactly one point, and these are P's two endpoints.
- SUB: R^-+ are squares of third C0-tiles.
- NB: 48,668 R/S edge-sharing pairs, all of them G1 edges.

**Proof, for all c.** The inputs are L27's (U) and (F), secs. 10.7-10.8, Lemma 9.7's induction, and Lemma 7.3 / Thm 7.4
(touching, 90-degree symmetry, intersections are simple paths).
1. *Reflection.* Let sigma(x) = cent R^- + cent R^+ - x, the point reflection in cent T0 + v_i0/2.
   - sigma preserves G1 and maps the left of the ray R^- -> R^+ to the left of the ray R^+ -> R^-. So sigma(R) is
     a G1-string from R^+ to R^-, and by (U) it equals S.
   - T0 is 180-degree symmetric about cent T0, so sigma(T0) = T0 + v_i0 = T0^i.
2. *IN.* With G1 strings, Lemma 9.7's induction runs unchanged for c_i = 1: the concatenation is 10.8, and the
   subtile offset identities are generic (sec. 9.4).
   - So the interior tiles of R are T_i^- or interior tiles of boundary strings of subtiles, hence lie in T0.
   - Apply sigma to get int(S) ⊆ T0^i.
   - So int(R) ∩ int(S) ⊆ P. This is the inclusion "⊇" of the statement.
3. *A walk inside W := int(R) ∩ int(S).*
   - d = cent R^+ - cent R^- = v_0i is primitive, since the triangle AMB is unimodular (10.7). So the segment
     [cent R^-, cent R^+] meets no other lattice point, and it crosses faces F^0, ..., F^k of G1 through edges.
   - By (F), the left end of each crossed edge is an interior tile of R. Since S = sigma(R), the right end is an
     interior tile of S.
   - G1 has two face types, {s_x, s_{x+1}, s_{x+1+i}} and {s_x, s_{x+i}, s_{x+1+i}}. Their three squares share
     exactly one vertex, rho(F) = x+1+i, and for an edge-sharing pair of squares in a face, rho lies on the shared
     edge.
   - So for consecutive faces, rho(F^j) and rho(F^{j+1}) both lie in foot(U) ∩ foot(U'), where {U, U'} is the crossed
     edge. That set is one grid edge (if U, U' share an edge) or one vertex (a diagonal pair). Either way the two
     points are equal or grid-adjacent, inside W.
   - Hence W contains a grid walk from a := rho(F^0) to b := rho(F^k), with a ∈ foot(R^-) and b ∈ foot(R^+).
4. *a and b are the endpoints of P.*
   - a ∈ P by step 2. R^- touches T0 and T0^i (Lemma 7.3), so its square is in neither.
   - The four squares at a therefore include R^- and squares of both T0 and T0^i (those of U, U').
   - If a had two P-edges, they would either be collinear, forcing all four squares into T0 ∪ T0^i (impossible), or
     perpendicular. In the perpendicular case one tile owns the two diagonal squares at a and nothing else there,
     so I(T0) or I(T0^i) is pinched at a. That is impossible for a closed topological disk.
   - So a has P-degree 1, and likewise b.
   - a ≠ b: otherwise cent R^-+ would both be within sup-distance 1/2 of a, so |d|_inf <= 1, but |d|^2 =
     c0 + c_i >= 5.
5. *Conclusion.* P is an induced simple path (Thm 7.4: touching tiles meet in a simple path, taken as the induced
   subgraph). A grid walk inside V(P) between its two endpoints visits every vertex. So W ⊇ V(P), and with step 2,
   W = P. ∎

**Remarks.**
- Annals' l.stringpair proof (the face walk) is the right idea and transfers to G1. Its "c_0 = 1: easy to verify
  directly" refers to the C0 tiling; the gap filled here is that the strings for c_i = 1 must be G1 strings
  (sec. 10.8).
- The final "so T0 ∩ T0^i equals the intersection" in Annals also silently uses steps 4-5 (endpoints, induced path),
  for c_i > 1 as well. For c_i > 1 the same argument works with the triangular tiling of C_i: R^- lies in a C_i tile
  touching both T0 and T0^i, and the pinch argument is unchanged. I have not run a separate cert for c_i > 1.

### 10.10 M13: Lemma 9.6 versus L25's Ford/Diamond counterexample (`annals_96fd.py 1500`, log `annals_96fd_1500.log`)
**(a) The statement, from the LaTeX.**
- l.induct-adjacency has two parts:
  - (R) If h, h0 are right-lattice adjacent, then any subodometer of h intersecting h0 is subtile-lattice adjacent
    to h0.
  - (S) If h is subtile-lattice adjacent to h0, then for any subodometer h_i^+- of h0 intersecting h, the pair is L,
    or h S h_i^+-, or h_i^+- S h.
- No hypothesis excludes Ford or Diamond circles. "Intersecting" is not defined; the natural reading is that the
  footprints share a vertex.
- The proof uses the R_i^t of e.leftdecomp, T4, Lemma 6.1 and Fig. f.righttile. That is, it uses Lemma 7.3's
  generic tile structure, whose proof explicitly sets Ford/Diamond aside ("we have already addressed the case of Ford
  circles and diamond circles"). So the proof covers generic circles only, while the statement claims all circles.
- **L25's counterexample is confirmed independently:**
  - Setup: C0 = (4, 1+4i), T0 = the 2 x 2 block [-1,1] x [0,2], right-lattice neighbour along v_01.
  - Its unit subodometer (1,-), of the circle (1,1), meets T0 at one vertex.
  - Its centroid offset matches none of the four S rotations, so the statement fails even before slopes are compared.
  - The subodometers of that neighbour sharing an edge with T0 are S-adjacent.

**(b) What my symbolic proof (sec. 9.3) covers.**
- At generic circles (Annals' normalisation C3 ∈ parents(C2), C2 ∈ parents(C1), no line, at most one unit), it
  covers the 12 placements R_s^t (S-adjacent to h0) and the 18 T-R pairs drawn as touching in Fig. f.righttile
  (L or S). These are identities, valid for every such circle.
- It does not cover:
  1. completeness of the pair list, i.e. that every subodometer meeting the partner is one of the figure's touching
     pairs. That is T6 of Lemma 7.3, which is [cert] (`annals_fig.py`, figure = real layout to 1500) and proof-read
     (sec. 5), not proved here;
  2. corner-only contacts;
  3. Ford and Diamond circles.
- So USES' "9.6 proved (symbolic)" overstated it. Corrected: generic 9.6 is [cert] to 1500 (`annals_96fd.py`: 36,912 R
  pairs and 55,368 S pairs, all satisfying the conclusion, matching L25). The figure-pair identities are [proved]. A
  full proof needs the T6 layout for all generic circles. Note that at generic circles every contact to 1500 is an
  edge contact, so (2) does not arise there.

**(c) Does the failure matter? Classification of every 9.6 pair to 1500** (contact type, and compatibility in the sense
of Def. 9.1):
| part | kind | conclusion of 9.6 | contact | compatible | count |
|---|---|---|---|---|---|
| R | Ford | fails | corner (one vertex) | yes | 3,592 |
| S | Ford | fails | corner | yes | 3,592 |
| S | Ford (c = 4 only) | fails | **edge** | yes | 8 |
| S | Diamond | fails | **edge** | yes | 200 |
| all other | all | holds | edge or corner | yes | 109,840 |
- 208 edge-contact failures in total: exactly 4 per circle with two unit parents (50 Diamonds and the two c = 4 Ford
  circles to 1500). Each is a pair of unit tiles of the two different unit circles (1,1) and (1,1+2i), which no L/S
  relation can connect.
- **Where 9.6 is used:**
  - otileR (9.9), by induction: the compatibility of R- and S-adjacent pairs is reduced to smaller pairs. 9.6 is the
    reduction step.
  - Hence 9.8, through the well-definedness of f_0^i ("inductive application of otileR"), and 9.10 (row 15).
  - Annals' proof of 10.2 (already broken; L25's DIAG) and L25's (DF) gap.
  - The recursion reaches Ford and Diamond pieces for every circle with such ancestors. So yes, row 15 is affected.
- **Corner-only failures are harmless [proved].**
  - The partners touch (R-pairs: T0, T0 + v_0i, from 90-degree symmetry and Lemma 7.3; S-pairs: ttouch1 and its
    rotations), so T(h) ∩ T(h0) is a simple path P with >= 2 vertices.
  - Every vertex of P lies on a P-edge. The square on the decomposed side of that edge lies in a subodometer with
    EDGE contact containing the edge.
  - So the edge-contact subodometers cover P, consecutive P-edges share a vertex, and the offset constants they give
    agree. A subodometer meeting the partner in one vertex adds no condition: Def. 9.1 is vacuous on a single point.
  - Hence otileR's induction needs 9.6 only for edge-contact subodometers.
- **What remains (gap, narrow).** The 208 edge-contact failures: unit-unit pairs at circles with two unit parents.
  - All are compatible [cert to 1500], so otileR's conclusion holds there.
  - The induction cannot reach them through L/S relations, so a proof must check them directly.
  - For Diamonds this is an infinite family. The route is the explicit diamond odometers of sec. 4 (identified with
    Def. 9.3 in sec. 9.7), a finite symbolic computation in k of the same kind as `annals_diamond_krule2.py`. The
    c = 4 Ford cases are two explicit circles (8 pairs, cert).
- **Status:** row 15 goes back from "PROVED pending R14" to BLOCKING, narrowly: Diamond unit-unit compatibility, plus
  the T6 layout for generic 9.6. Everything else in row 15 stands.

**Note for the Lemma 10.3 chain statements (L27 CH/CC, L21 JC, L26 cmp_ch2) [added M16].**
- Those statements need "the tower piece at x and the piece across are LEFT-lattice adjacent".
- 9.6's S-part conclusion is weaker: a trichotomy (L, or S in either direction).
- What is proved symbolically (sec. 9.3, generic circles, both the centroid and the slope half) is WHICH relation holds
  for each of the 18 figure pairs:
  - LEFT-lattice: (R_1^0, T_1^-), (R_1^1, T_1^-), (R_1^2, T_1^+), (R_1^3, T_1^+), (R_2^0, T_2^-), (R_2^2, T_2^+), with
    P = C2, C3, C2, C3, C3, C3;
  - S (one direction, stated per pair in the log): the other 12.
- So L holds exactly for those six (tower subtile, boundary placement) pairs, and the chain statements can use L only
  when their pair is one of them. For the other pairs only S is available.
- At Diamond circles (sec. 10.12) the per-pattern relation is also determined: S for 20 patterns, L for 4, L* of one
  unit circle for 4.
- Reusable code: `annals_96sym.py`, which has the vector tables v[(i,j)], a[(i,j)] in the {v21, v32} basis and the
  relation tests (L/R/S on centroid AND slope offsets), reads the figure from `fig_tile4_adjacency.txt`, and imports
  `annals_tiles73.py` and `annals_odo.py`. Also `annals_strings_sym.py` (same style, 8.1/9.7 offsets), and for Diamonds
  `annals_96diamond.py`.

**Generic 9.6, precisely [M16].**
- [proved]: the symbolic identities for the 12 placements R_s^t (S-adjacent to h0) and the 18 figure T-R pairs.
- [cited, proof-read]: completeness of the pair list, which is Lemma 7.3's T6. Also [cert] by `annals_fig.py`: the
  figure equals the real layout for every generic circle to 1500.
- Corner-only contacts would not be covered by T6, but they are irrelevant for otileR (sec. 10.10) and do not occur at
  generic circles to 1500.
- So generic 9.6, as otileR uses it, is **proved given the cited T6**, the same footing as the other cited Annals
  lemmas.

### 10.11 M14: R14's fixes written in (R14-5, R14-7, and 10.9 for c_i > 1); R14-2/3/4/8 are in 10.7-10.8
- **R14-5: left-lattice adjacency for unit odometers [proved]** (`annals_unitL.py`, log `annals_unitL.log`).
  - Annals' definition (l.1855) needs a proper quadruple.
  - Definition for c = 1: unit tile odometers h, h' of one unit circle C are left-lattice adjacent if
    h'(x) = h(x - e) + (A_C e).x + const, with e = +-v_i0 for the semi-proper (translated base) data
    v = (-1-i, 1, i).
  - This agrees with Annals' form, since a_i0 = A_C v_i0 holds at the base (BASEA, exact).
  - Under this definition, L-adjacent unit odometers are compatible (COMP, symbolic in z and the translation):
    - e = 1, i (edge contact): h' - h is constant on the shared edge. The difference of the two edge values reduces to
      (A_C)_12 - Im z = 0, which is the BASE identity (sec. 3).
    - e = 1 + i: one common vertex, so compatibility is trivial.
  - Slopes telescope along a G1 string by linearity of A_C. That is exactly what Lemma 9.8's slope sum uses at
    c_i = 1.
- **R14-7: 10.9 step 5 without assuming P induced [proved]; R14's one-line proof is wrong.**
  - Step 5 as written needs every grid walk inside V(P) between P's endpoints to cover V(P), i.e. P induced.
  - R14's proposed proof ("a chord plus the P-arc encloses squares belonging to neither disk") fails. Take T0 with a
    width-1 column of squares (0,0), (0,-1), ..., and let T0^i wrap the column's tip on three sides with the squares
    (-1,1), (0,1), (1,1), (-1,0), (1,0), (-1,-1), (1,-1), .... Both are disks with disjoint interiors.
  - The seam ... (0,-1), (0,0), (0,1), (1,1), (1,0), (1,-1) ... is a simple path. But the grid edge (0,0)-(1,0)
    joins two non-consecutive seam vertices, and the enclosed square (0,0) lies in T0, not in neither tile.
  - Annals' convention (l.1083) takes footprint intersections as INDUCED subgraphs. Under that reading "touch"
    requires the induced seam to be a simple path, so this configuration is not a touching pair, and Thm 7.4 gives
    "induced" by definition. The convention is easy to miss, so the step is better made independent of it.
  - **Fix (convention-free).** Each step of the face walk joins rho(F^j) and rho(F^{j+1}) along foot(U) ∩ foot(U')
    for a crossed pair U ∈ int(R) ⊆ T0, U' ∈ int(S) ⊆ T0^i.
    - c_i = 1, edge-sharing pair: one grid edge with U on one side and U' on the other.
    - c_i = 1, diagonal pair: rho(F^j) = rho(F^{j+1}), no step.
    - c_i > 1: the touching path ∂U ∩ ∂U', each of whose edges has a U-square on one side and a U'-square on the
      other.
  - So every edge the walk uses separates a T0 square from a T0^i square, i.e. it is an edge of the seam P. A walk along
    the edges of the simple path P from one endpoint to the other traverses all of P. No chord is ever used, so
    inducedness is not needed.
  - [cert anyway: P is induced in all 1,432 c_i = 1 instances (SP) and in R14's 9,742 c_i > 1 seams.]
- **10.9 for c_i > 1 (repairs Annals l.1999 for every c_i).** Two substitutions, as R14 proposed:
  - Step 3: rho(F^j) and rho(F^{j+1}) both lie on foot(U) ∩ foot(U'), the touching path of the crossed pair. This is
    a simple path inside W (Thm 7.4), so consecutive rho's are joined inside W. This is Annals' l.stringpair argument.
  - Step 4, a != b: if a = b, then R^-, R^+, U and U' would be four distinct C_i tiles at one vertex. That is excluded
    for c_i > 1 ("no vertex in 4 tiles", l.1999 / T3).
  - The pinch argument is unchanged: R^- touches T0 and T0^i (T4 / l.1999).
  - Steps 1, 2 and 5 are unchanged. [cert: R14 S1, seam = meet of the interiors, 9,742/9,742.]
- **R14-6** (Lemma 8.2 at c_0 = 1) is closed by 10.9, per R14 sec. 8.2.
- **Lemma 8.1 package status:**
  - Proved for every c_i >= 1: c_i > 1 by 10.7 + L27; c_i = 1 by 10.8 with G1 strings.
  - The l.stringpair step of 9.8 is proved for every c_i (10.9 + this section).
  - R14: PASS with fixes, all now written.
  - Row 15 as a whole still depends on Lemma 9.6 (sec. 10.10): the 208 unit-unit edge pairs at circles with two unit
    parents. R14's review predates that finding.

### 10.12 M15: Lemma 9.6 at Diamond circles, for all k [proved] (`annals_96diamond.py 1500`, log `annals_96diamond_1500.log`)
This closes the Diamond part of the gap in sec. 10.10.

Setting: the Diamond circles are two chains D_k^{+-}, c = 2k(k+1), k >= 2, each D_{k+1} the child of D_k's quadruple
that keeps both unit parents.

Steps:
- **AFF [proved].** q.v and q.a are affine in k. The affine formula is invariant under the forest step (v21 -> v21 - i v32,
  v13 -> v13 + i v32, and the same for a), symbolically in k. With the k = 2 data this holds for every k by
  induction.
- **PAT [by construction, checked].** Every 9.6 pair at D_k has a k-independent label pattern, and its relative data
  X(k) = (2 Δcent, Δslope) is affine in k: Def. 9.3's placements are linear in v, a, and cent(T0) and sigma cancel.
- **REL [proved].** 28 patterns per chain satisfy 9.6's conclusion at every k = 2..26.
  - The conclusion is an equality of X(k) with one of <= 16 affine targets. 25 > 16, so some target matches at >= 2
    values of k, hence identically.
  - Relations used: S (20 patterns), L (4, Diamond-Diamond), and L* (4, unit-unit of the SAME unit circle).
  - Same-circle unit L* pairs are compatible: the unit odometer is the restriction of Q(x) = x·A x/2 - (A_11 x_1 +
    A_22 x_2)/2 (it takes the values 0, 0, 0, A_12 = Im z on s_0, the BASE identity). Then
    h(x - lam) + (A lam).x = Q(x) + const.
- **NOREL [proved].** Exactly 4 patterns per chain fail 9.6's conclusion. All are unit-unit pairs of the two DIFFERENT
  unit circles, with constant offset and constant slope difference in k (edge contact). So their compatibility is
  one finite computation, the same for every k, and it holds.
- **SEP [proved, given SHAPE].** 76 patterns per chain never meet in range, and they never meet for any k > 26.
  - SHAPE: the pieces are odd-L1 balls (units: radius 0; D_m: radius m about a vertex). This is checked to k = 26 and
    holds for all k by the diamond identification of sec. 9.7.
  - Meeting needs doubled-centre L1 distance <= 2(m1 + m2) + 4.
  - Most patterns have an affine margin that is non-decreasing and > 4 beyond the range.
  - 12 are borderline (margin 4) with an axis-aligned offset (|Δ| <= 1 on one axis, constant). Then the facing tips
    are 3 or more apart, so the pieces don't meet.
  - 4 have index projections separated by >= 2, the gap affine and non-decreasing. All 4 have a Diamond partner. The
    unit-partner branch of PROJ had a parity slip (R14 NIT). It was never reached and is now removed; the log is
    unchanged.
  - REL's pigeonhole needs T + 1 values of k (T <= 16 targets; 25 are checked). The docstring's "2T + 1" was wrong
    (R14 NIT) and is corrected.

**Reachability (does otileR's induction use these pairs?) [argument].** Yes, at least for 2 of the 4 patterns per
chain.
- The NOREL patterns are the S-placements of the unit parent in slot P2 at s = 1, 3, and in slot P3 at s = 0, 2.
- s = 0 is R_i^+ and s = 3 is R_i^-, since i^3 (v + iv)/2 = (v - iv)/2. So (P3, s = 0) and (P2, s = 3) are exactly the
  pairs (h_{R_i^±}, h0) whose compatibility Lemma 9.8's proof takes from "inductive application of otileR to the
  sublattice adjacency of h_{R^±} to h0", when C0 is a Diamond and C_i a unit parent.
- 9.8 at a Diamond C0 is invoked whenever otileR's induction from a larger circle reaches an L-adjacent pair of Diamond
  pieces (e.g. the L figure pairs with a Diamond T_1^±).
- The s = 1, 2 placements arise in otileR's own S-part recursion. Not traced numerically.
- So the gap was genuinely needed, and the computation below is not just a robustness check.

**Label.** [proved] for all k. The argument is symbolic in k where it matters (AFF: affine formula plus step invariance,
sympy). The finite checks at k = 2..26 lift to all k by affinity (an affine quantity equal at 2 values is constant;
pigeonhole for REL) and by the affine separation margins (SEP). It is not merely [cert] in range. The SHAPE input (tiles
are odd-L1 balls) uses the sec. 9.7 diamond identification for all k.

**Consequence.** At every Diamond circle, every Lemma 9.6 pair either satisfies the conclusion (L, L* of one circle,
or S), or is one of the 4 unit-unit edge pairs, which are compatible. The two c = 4 Ford circles are explicit finite
cases: their 8 edge pairs are compatible by the exact check in `annals_96fd.py`, which is a proof for those two
circles. So the 208 edge failures of sec. 10.10 are all covered, for every k.

**What remains of Lemma 9.6 for otileR (honest scope).**
- Generic circles: the conclusion holds [cert to 1500]. The identities for the figure's pairs are proved (sec. 9.3);
  completeness of the pair list rests on the T6 layout (Lemma 7.3, [cert] + proof-read).
- Ford circles with c > 4: edge-contact pairs satisfy the conclusion [cert to 1500: 0 edge failures among 896 Ford
  circles], and corner failures are harmless [proved, 10.10]. The Ford circles are a two-parameter family (Farey
  data), not one affine chain, so the argument above does not apply directly. A proof would use the explicit Ford
  tiles and odometers of sec. 4 (identified with Def. 9.3 symbolically, sec. 9.6).
- Diamonds and c = 4: [proved] (this section).

### 10.13 M17: Lemma 9.6 at Ford circles c > 4 [proved given the cited layout; layout cert] (`annals_96ford.py 1500`, log `annals_96ford_1500.log`)
- **Structure first.** The edge-contact 9.6 pairs at all 896 Ford circles with 4 < c <= 1500 fall into exactly 4 layout
  signatures: line in slot 3 or slot 2 (mirror images), each with second parent Ford or unit. Within a signature, the
  labelled pair list and the relation found are identical for every circle.
- **Reduction to sec. 9.3 [proved].**
  - With the line in slot 3, the quadruple is in Annals' normalisation: C1 = q.P[0] youngest, C2 a parent of C1,
    C3 = the line a parent of C2 (checked).
  - Under the labels of `annals_96sym.py` (S-placement (C_i, s) = R_i^{(s+1) mod 4}; subodometer (j, ±) = T_j^±; right-
    neighbour subtiles = R_j^t by e.leftdecomp), every Ford edge pair is one of the pairs 96sym proves:
    - R-part: the 8 placements R_1^t, R_2^t, each S-adjacent to h0. 96sym proves this for all 12.
    - S-part: the 10 figure T-R pairs not involving the line (T_3, R_3^t). The relation on the real circle is
      exactly 96sym's: L for (R10,T1-), (R11,T1-), (R12,T1+), (R13,T1+), (R20,T2-), (R22,T2+); S for the other 4.
  - 96sym's identities use only Lemma 5.1(a)-(c) in the basis {v21, v32, a21, a32}. These hold for proper quadruples
    with a line (sec. 5, corrected base; [cert] L72/L101). For a unit C2, the L relation is R14-5's unit
    left-lattice adjacency (sec. 10.11).
  - So for every Ford circle in this normalisation, 9.6's conclusion holds for these pairs as an identity.
  - Line in slot 2 [proved; replaces an earlier heuristic]. The earlier "mirror by sec. 5 conjugation" argument was
    heuristic: conjugation reverses clockwise, so the image quadruple is not proper (R14 sec. 10). It is replaced by
    R14's direct check, `analysis/referee_14/r14_96.py`. Every one of the 36 Ford edge-pair patterns (18 per line
    slot) is a sympy identity in its OWN parent normalisation. For slot 2 that is L ∈ par(C1), L ∈ par(C3),
    C3 ∈ par(C1), with v(4,1) = -(v(L,1) + v(3,1)). Mutants hold in 0/36. Rerun here from a scratch copy:
    "Ford patterns: 36, not identities: 0, RESULTFORD PASS". The mapping in `annals_96ford.py` stays as a numeric
    cross-check.
- **Completeness (COMP) [cert to 1500].** The Ford edge-pair list equals the figure list minus the line pairs, in all
  896 circles. This is the Ford case of Lemma 7.3's T6. Lemma 7.3's statement covers Ford circles; its proof
  delegates them to sec. 4 ("already addressed"). So it has the same footing as generic T6: [cited], plus [cert] here.
  A self-contained proof would derive the layout from the explicit Ford blocks (sec. 4; L21 P1 sec. 3.2). Not written.
- **Corner contacts** at Ford circles (the 7,184 9.6 failures of sec. 10.10) are irrelevant for otileR [proved,
  10.10].
- **Conclusion for Lemma 9.6 as otileR uses it.** Every circle is now [proved] given the cited T6 layout (generic and
  Ford):
  - generic: secs. 9.3, 10.10;
  - Ford c > 4: this section;
  - Diamond, all k, and Ford c = 4: sec. 10.12, which needs no layout citation (the SEP/SHAPE argument).
- **Not done (requested for L26/L27):** a standalone lemma describing where a Ford block's decomposition seam meets
  ∂F. The COMP data above (which subtiles of F touch which neighbour placements) is the raw input. Flagged as next.

### 10.14 M18: Ford seam lemma, vertex level (for (DF), L25 CHAINS.md 2.3) [proved from LAYOUT + LATTICE; all of it cert] (`annals_fordseam.py 1500`, log `annals_fordseam_1500.log`)
**Canonical frame.**
- C0 is a Ford circle with Farey parents of sizes q1 > q2, q1 + q2 = q (q2 = 1 when the second parent is a unit).
- Line (1,0), line in slot 3. This is Annals' normalisation: C1 = the q1-circle, C2 = the q2-circle, C3 = the line.
- F = [0,q)^2, as local squares named by their lower-left corner. Corners at a vertex are NE/NW/SW/SE.
- The other classes are images under a symmetry of the square: the other line transposes the frame, and line in slot
  2 mirrors it. Exactly 4 classes occur, 224 circles each to 1500.

**LAYOUT** (sec. 4 Ford tile with its Def. 9.3 subtiles; REPORT 9.6). The owner of local square (a,b):
| block | condition |
|---|---|
| T2- (q2-block) | a < q2 and b < q2 |
| T1+ (q1-block) | a >= q2 and b < q1 |
| T1- (q1-block) | a < q1 and b >= q2 |
| T2+ (q2-block) | a >= q1 and b >= q1 |

T1+ and T1- overlap on [q2,q1)^2.

**LATTICE.** Lambda = <(q,0), (q2,q)> (L27 CH.md sec. 7 Fact 2 in this frame). The right-lattice tiling uses
iLambda = <(0,q), (-q,q2)>.

**Lemma (Ford seam) [proved from LAYOUT + LATTICE, elementary].** F's decomposition seam meets ∂F in exactly 4
vertices. At each, F owns exactly 2 squares, from two different blocks:
| end | inside (F) | outside, LEFT tiling F + Lambda | outside, RIGHT tiling F + iLambda (S-partners of F) |
|---|---|---|---|
| E1 x = (q2,0) | NE T1+, NW T2- | SW, SE in F - (q2,q), local (2q2-1,q-1), (2q2,q-1): SW = T1- if 2q2-1 < q1 else T2+; SE = T1- if 2q2 < q1 else T2+ | SW, SE in F - (0,q), local (q2-1,q-1), (q2,q-1): both T1- |
| E2 x = (0,q2) | NE T1-, SE T2- | NW, SW in F - (q,0), local (q-1,q2), (q-1,q2-1): both T1+ | NW in F + (-q,q2), local (q-1,0): T1+; SW in F + (-q,q2-q), local (q-1,q-1): T2+ |
| E3 x = (q1,q) | SW T1-, SE T2+ | NW, NE in F + (q2,q), local (q1-q2-1,0), (q1-q2,0): NW = T2- if q1-q2-1 < q2 else T1+; NE = T2- if q1-q2 < q2 else T1+ | NW, NE in F + (0,q), local (q1-1,0), (q1,0): both T1+ |
| E4 x = (q,q1) | NW T2+, SW T1+ | NE, SE in F + (q,0), local (0,q1), (0,q1-1): both T1- | NE in F + (q,q1), local (0,0): T2-; SE in F + (q,-q2), local (0,q-1): T1- |

Proof: each named square, moved by the stated lattice vector, lands in [0,q)^2, and LAYOUT gives its owner. The ends
are where LAYOUT's owner changes along ∂F, and the 4 corners of F are single-block. No other vertex of ∂F has inside
squares from two blocks: along each side the owner changes exactly once.

**Relations at the seam ends** (annals_web L/R/S, plus L* and the unit L of R14-5; identical in all 896 circles, for
q2 = 1 and q2 > 1, and for 2q2 < q1 and 2q2 >= q1). For the RIGHT-tiling (S-partner) owner of each outside square:
- **to F:** always S. They are S-partners.
- **to the inside piece owning the OPPOSITE square:**
  - E1: SE (T1- vs T2-) S; SW (T1- vs T1+) L.
  - E3: NW (T1+ vs T2+) S; NE (T1+ vs T1-) L.
  - **E2: NW (T1+ vs T2-) none; SW (T2+ vs T1-) none.**
  - **E4: NE (T2- vs T1+) none; SE (T1- vs T2+) none.**
- So exactly 4 (outside square, opposite inside square) pairs per Ford circle have NO admissible relation, at the two
  seam ends E2 and E4. These are L25's "Ford corner configurations" (4 per Ford circle, CHAINS.md 2.3), now located
  and described.
- For the LEFT-tiling owners, the relation to F is none (they are pieces of left neighbours), and to the opposite
  piece it is mostly none, with L at E1 SE and E3 NW when 2q2 >= q1.

**Status.**
- The lemma is [proved] from LAYOUT + LATTICE.
- LAYOUT and LATTICE are [proved/cited]: the sec. 4 Ford identification and L27 Fact 2.
- The whole table, including the relations, is [cert] on all 896 Ford circles 4 < c <= 1500.
- The relation column is [cert] only. A proof would be the 96sym-style identities for these specific pairs. They are
  not among the 18 figure pairs.

## 11. Self-proving Lemma 7.3 T6 (M20: inventory and plan)

### 11.1 T6 as stated (e.tgooddecomp, l.1478; proof l.1606-1614)
- **Statement.** If c_1 >= c_2 > 1, then among the labelled tiles of Fig. f.righttile (l.1414), the subtile T_i^±
  intersects only those drawn adjacent to it or with overlap. Moreover:
  - foot(T_1^+) ∩ foot(T_2^+) ⊆ foot(Q_2^+) ∩ foot(T_2^+);
  - foot(T_1^+) ∩ foot(T_1^-) ⊆ (foot(Q_2^+) ∩ foot(S_3^-)) ∪ foot(Q_4^-) ∪ (foot(Q_3^+) ∩ foot(S_2^-)).
- **Annals' proof.** "Both are consequences of the application of Lemma 6.1": the conclusion of Lemma 6.1 for the
  tilde tiling of Claim 7.7. The first part is "intersecting pairs are exactly the pairs in E". The inclusions follow
  from "the intersection of an E-pair is a path between rho(F) and rho(F')", with the rho chosen in Claim 7.7's proof.
- **Scope.** The proof of Lemma 7.3 (l.1520) sets Ford and Diamond circles aside and assumes no line and at most one
  unit parent (c_0 > 4, c_1 > c_2 >= 4 after normalisation). T6 is used generically (9.6 completeness, 9.10, 10.3).

### 11.2 Every Annals input T6 depends on, and its status here
| input | where | status in this repo |
|---|---|---|
| Lemma 7.3 T1-T5 for the smaller quadruples (C_1,C_4,C_2,C_3), (C_2,C_3,C_5,C_6) | induction (l.1520) | proved jointly with T6 by the same induction; [cert] to 1500 (`annals_tiles73.py`) |
| Lemma 5.1 lattice rules, e.lattice.determinant | l.898-907 | cited; symbolic engine `annals_96sym.py` uses only (a)-(c) |
| Lemma 7.2 (subtile translation integrality) / Def. 7.1 offsets | l.1346-1349 (d.T0, e.tdecomp) | [proved] symbolic (secs. 9.3-9.4) |
| e.leftdecomp, the R_i^t | l.1423 | [proved] symbolic (9.3) |
| e.soddy (area identity 2c_1 + 2c_2 + 2c_3 - c_4 = c_0) | l.285 | algebraic identity (Descartes), to be checked symbolically |
| Claim 7.5 c.outtouch | l.1524 | statement [cert]; reduction to T4/T5 instances "one can check": TO DO symbolically |
| Claim 7.6 c.doubledecomp | l.1538 | **ill-posed** in one tangency order (sec. 5.2); fix = restrict to triples with no overlapping pair [cert]; Q_4^- = S_4^+ [proved]; reduction to T4/T5: TO DO symbolically |
| Claim 7.9 c.isolatetwin | l.1652 | **[proved]** (sec. 5.4), given T1 and step (ii) (Claim 7.6) |
| L^+ path argument | l.1675-1682 | proof read; last inference fixed (sec. 5.5); [cert] |
| Claim 7.7 c.applytop (verification of P.graph, P.periodic, P.ints, P.threes) | l.1558, proof l.1645-1684 | [cert]; each hypothesis to be proved (plan below) |
| Lemma 6.1 l.topological | l.1089, proof l.1109ff | statement [cert] in application; proof correct with a fixable gap (sec. 6: edge-graph footprints), rest **read in outline only** |
| Fig. f.righttile / f.doubledecomp adjacency ("drawn adjacently") | tile4.tikz, l.1514 | figure parsed (`fig_tile4_adjacency.txt`); real layout = figure [cert] (`annals_fig.py`) |
| Fig. f.sixdecompositions (tangency orders) | l.1639 | relevant to Claim 7.6's scope (sec. 5.2) |

### 11.3 Plan (proof by induction on the forest, T1-T6 together, as Annals)
- **P1. Claim 7.5, symbolic [planned].**
  - Task: for each triple of mutually adjacent tiles of Fig. f.righttile not all in T_0, show that the offsets are
    exactly those of a T4 or T5 instance for (C_1,C_4,C_2,C_3) or (C_2,C_3,C_5,C_6).
  - Method: identities in the {v21, v32, a21, a32} basis, reusing the 96sym engine. All 18 tiles are covered.
  - Base case: all three tiles unit squares, a finite check.
  - Checker: symbolic, plus the existing cert to 1500.
- **P2. Claim 7.6, restricted, symbolic [planned].**
  - Task: the same reduction for Fig. f.doubledecomp, restricted to triples not inside one T_1^± and with no
    overlapping pair.
  - Parse f.doubledecomp's adjacency the way tile4 was parsed.
  - Show the restriction keeps every triple that Claim 7.7's proof uses (the rho choices and P.ints pairs).
- **P3. P.graph and P.periodic [planned, finite + symbolic].**
  - P.graph: G is the L-periodic graph on the tilde tiles with the figure's adjacencies. It is a finite quotient
    graph, and 3-connected planar triangulation is a finite check on the quotient plus its periodic embedding.
  - P.periodic: the area identity, by symbolic Descartes plus c_4 = |Q_4|.
- **P4. P.ints, P.threes [planned].**
  - Both come from P1, P2, Claim 7.9 [proved] and the L^+ argument (fix of 5.5).
  - Write out the rho assignment for every face of G, symbolically by label.
  - Show consecutive rho's are joined inside one touching pair, by naming the pair per face pair: a finite table over
    the quotient faces.
- **P5. Lemma 6.1, full proof [risk item].** Write a complete proof under the edge-graph footprint convention (sec. 6).
  - Plan A: Annals' homotopy argument, written out in full, including the cut-vertex step.
  - Plan B, if A stalls: a degree/area argument. The tiles' disks, glued along the paths required by P.threes, form
    a periodic cell complex whose quotient is a torus (Euler characteristic from the triangulation). The covering
    map has degree 1 by P.periodic's area identity, hence is a homeomorphism.
  - Either way, a checker on the real data to c >= 600: tiling, intersections = E pairs, each a path between the
    rho's (already in `annals_tiles73.py` T74/C77; extended to the rho paths).
  - If Lemma 6.1 as stated is false, give a counterexample with a certificate (as for 8.1).
- **P6. T6 from Lemma 6.1 [planned, short].** The conclusion gives "intersecting ⇒ E-pair" (first part of T6). The
  paths between the rho of P4 give the two inclusions, with the rho choices named in P4.
- **P7. Ford circles with a unit parent (q2 = 1; outside T6's hypothesis c_2 > 1) [planned, elementary].**
  - Ford tiles and Ford lattices are explicit: LAYOUT and LATTICE, sec. 10.14.
  - So 9.6's pair-list completeness at Ford circles follows directly: neighbouring tiles are explicit blocks. This also
    replaces "Ford layout cited" in sec. 10.13.
- **Order and checkpoints.**
  - M21: P1 + P2. M22: P3 + P4 + P6. M23: P5. P7 fits into M21 or M22.
  - Each step gets a checker to c >= 600 (symbolic where possible), with any counterexample certified.
- **Risk.**
  - P5 is the topological core. Plan B avoids Annals' contraction argument but needs a careful cell-complex
    construction.
  - P2 needs the six tangency orders. The restriction (no overlapping pair) might not suffice in a tangency order not
    yet examined. The cert to 1500 says it does in all occurring orders.

### 11.4 M21 (P7): Lemma 9.6 at Ford circles with a unit parent, all q [proved] (`annals_96fordunit.py 1500`, log `annals_96fordunit_1500.log`)
- **Scope.** These circles lie outside T6's hypothesis (c_2 > 1). There are 4 successor chains (two lines × two unit
  circles), q = 3, 4, ..., with 144 circles to 1500. Until now their 9.6 pair-list completeness was [cert] only.
- **Method** (as 10.12, with an exact separation criterion):
  - AFF: (v, a) are affine in q and invariant under the forest step (sympy).
  - PAT: all 56 candidate label pairs per chain are enumerated with no meeting condition, so the list is
    q-independent. Their relative data AND block intervals are affine in q.
  - SHAPE: every piece is an axis-parallel square block. For all q this follows from REPORT 10.14 LAYOUT (sec. 4 =
    Def. 9.3, REPORT 9.6); it is checked in range.
  - For blocks, "share a vertex" holds exactly when both axis gaps are <= 1, and "corner only" exactly when both
    equal 1.
- **Result, per chain:**
  - 20 patterns satisfy 9.6's conclusion at all 36 values of q, hence identically (pigeonhole, T + 1 = 17 <= 36);
  - 8 are corner-only for every q (both affine gaps equal 1 throughout, hence constant). These are harmless for
    otileR (10.10). They are the Ford corner contacts.
  - 28 never meet: an axis gap >= 2 that is affine and non-decreasing, so separated for every q.
  - There are no edge-contact failures.
- **Consequence.** Lemma 9.6, as otileR uses it, is [proved] at Ford circles with a unit parent for all q, with no
  appeal to T6. This closes the scope hole of USES sec. 5.

### 11.5 M22 (P1, P2): Claims 7.5 and 7.6, symbolic
**P1, Claim 7.5 (c.outtouch) [proved, given the induction hypothesis]** (`annals_75sym.py`, log `annals_75sym.log`).
- Fig. f.righttile has 22 triangles. The 18 that contain an R tile are Claim 7.5's scope.
- Each of these 18 triples is an EXACT instance of T4 or T5, at some rotation s, for one of the two smaller
  quadruples:
  - Q1 = (C1; C4, C2, C3): 6 T4 and 6 T5 instances;
  - Q2 = (C2; C3, C5, C6): 4 T4 and 2 T5 instances, using only v(C3,C2).
- So by the induction hypothesis (Lemma 7.3 T4/T5 for Q1 and Q2, plus T2 for the rotation) each triple is a touching
  triple.
- No T3 instance and no C5/C6 vector is needed. The all-unit exception does not arise, since c1 > c2 >= 4.
- Mutation: shifting R10 by v21 destroys all 3 of R10's matches.
- POLY: every offset is linear (degree 1) in the two parameters v21, v32 ∈ Z[i], with Gaussian-rational
  coefficients. Each match is an identity of linear forms, hence valid for every circle in scope.

**P2, Claim 7.6 (c.doubledecomp) [proved in the restricted form the proof uses]** (`annals_76sym.py 600`, log
`annals_76sym_600.log`; figure facts `fig_tile5_adjacency.txt`, derived only).
- Q1's vectors in q's basis come from the inverse forest step: u21 = v(C2,C4) = v21 + i v32, u32 = v32,
  u13 = v(C4,C3) = v13 - i v32. With these, the Def. 7.1 piece offsets Q_i^± and S_i^± are linear in (v21, v32).
- VAL: these offsets equal the real Def. 9.3 placements for all 2,384 pieces of the generic circles to 600 (exact).
  This validates the inverse-step derivation and the cyclic relabelling (C4, C2, C3).
- S_4^+ = Q_4^- is an identity.
- Every triple of pairwise adjacent figure tiles among the C2/C3 pieces {T2±, T3±, Q2±, Q3±, S2±, S3±} (not inside one
  T1±, no overlapping pair) is an exact T4 instance for Q2 = (C2; C3, C5, C6), using only v(C3,C2). There are 6:
  - (Q2+, T2+, T3-), (Q2+, S3-, T2+): the two rho triples of Claim 7.7;
  - (Q2-, Q3+, T2-), (Q3+, S2-, T2-), (S2+, S3-, T2+), (S2-, T2-, T3+).
- These do not involve C4, so they are independent of C4's tangency order (Fig. f.sixdecompositions). This is the
  form Claim 7.7's proof uses. Triples containing a C4 piece (4 in the figure) are reported and not used; that is
  where the ill-posedness of sec. 5.2 lives.
- POLY: linear in (v21, v32), as in P1.

**Induction hypothesis used.** Lemma 7.3 T2/T4/T5 for Q1 and Q2. When Q2 (or Q1) is a Ford or Diamond quadruple, this
is sec. 4's explicit case: [cited], and [cert] in `annals_tiles73.py` (T4/T5 for all circles to 1500).

### 11.6 M23a (P5): Lemma 6.1 counterexample harness, and Plan A vs Plan B (`lemma61_harness.py 8`, log `lemma61_harness_8.log`)
**Harness.**
- Exhaustive over ONE tile per period:
  - T a polyomino whose region I(T) is a closed disk, n <= 8 squares (1,082 tiles);
  - L a lattice with det L = n, all reduced bases;
  - E the hexagonal triangulation with edge vectors ±e1, ±e2, ±(e1 + e2), all 3 choices.
- P.graph and P.periodic hold by construction. P.ints is tested, and P.threes with a search over L-periodic rho.
- Two conventions for "path in foot(T1) ∩ foot(T2)":
  - IND, Annals' literal one (l.1083: footprints are induced subgraphs);
  - EDGE, the fix of sec. 6: footprints are the graphs of the tile's square edges.

**Result 1: Lemma 6.1 is FALSE as literally stated (IND) [cert, with certificate].**
- 4,734 counterexamples for n <= 8. The smallest is n = 5:
  - T = the U-pentomino {(0,0), (0,1), (1,0), (2,0), (2,1)} (a disk, notch at (1,1));
  - L = <(-1,-2), (-2,1)>, det -5; E with e3 = e1 + e2 = (-3,-1);
  - rho = (0,0) on the face orbit {0, e1, e3}, and (0,1) on {0, e2, e3}.
- All four hypotheses hold under IND. The induced footprint of T contains the notch square's 4 corners (a phantom
  square), and the rho-paths run through it.
- The conclusion fails: T and T + (2,-1) (an E-neighbour, -e2) share the square (2,0), so T + L is not a tiling.
- Under EDGE, P.threes fails for this configuration, as it should.
- This is the defect sec. 6 suspected, now with a certificate. The fix (edge-graph footprints) is NECESSARY. Every
  application in sec. 7 must use paths along common edges of squares (sec. 6 [cert]: L61 = 0 on real tiles to 1500).

**Result 2: the EDGE version survives the search** [cert, small]. 1,624 configurations satisfy the hypotheses, and
the conclusion holds in all of them. Limitation: one tile per period. Claim 7.7 needs 6 tiles per period; extending
the harness to k > 1 tiles per period is the next step.

**Statement and convention (M23b; paraphrase with short quotes, per the brief's no-verbatim rule).**
- Lemma 6.1 (l.topological, l.1089-1099). Let T be an infinite collection of tiles and E a set of pairs from T, such
  that:
  - P.graph: (T, E) is "a 3-connected planar triangulation";
  - P.periodic: T and E are invariant under a full-rank lattice L ⊆ Z[i], and Σ_{T ∈ T/L} |T| = |det L|;
  - P.ints: for every E-pair, foot(T1) ∩ foot(T2) "contains at least 2 vertices";
  - P.threes: one can choose rho(F) ∈ foot(T1) ∩ foot(T2) ∩ foot(T3) for every face F, such that for faces F =
    {T1,T2,T3} and F' = {T1,T2,T4}, rho(F) and rho(F') "lie on some path contained in foot(T1) ∩ foot(T2)".
- Then T is a tiling, every intersecting pair is in E, and foot(T1) ∩ foot(T2) "is a path joining rho(F) and
  rho(F')".
- Convention (l.1083). foot(T) is "the subgraph of Γ induced by the union of squares" of T, and foot(T1) ∩ foot(T2)
  is "the induced subgraph on the intersection of the vertex sets". This is IND.
- **Why EDGE excludes the U-pentomino.** Take the pair (T, T + e1), e1 = (-1,-2).
  - The common vertices are (0,0), (1,0), (2,0).
  - IND adds the induced edge (0,0)-(1,0). It is an edge of T, but on the T + e1 side it borders the notch of
    T + e1, a phantom square.
  - EDGE keeps only (1,0)-(2,0), so rho(F1) = (0,0) is isolated in the common-edge graph and P.threes fails. With IND
    the path exists, and the hypotheses hold for a non-tiling.

**k tiles per period (M23b)** (`lemma61k_harness.py NMAX K`; logs `lemma61k_harness_7.log` (EDGE),
`lemma61k_harness_IND_6.log` (IND control)).
- Configurations: 1 or 2 disk polyomino tiles per period, total area = det L <= 7, all lattices, second-tile offsets
  in a window. E is geometric (>= 2 common vertices).
- P.graph is tested combinatorially on the torus quotient: every edge in 2 triangles, every vertex link one cycle,
  V - E + F = 0.
- P.threes is tested with a periodic rho search. 6.1* adds: each boundary walk W_T, built from shortest common-edge
  paths, is simple.
- EDGE, n <= 7: 552 (k = 1) and 1,844 (k = 2) configurations satisfy the 6.1 hypotheses. 6.1* holds in exactly the
  same ones, and the conclusion holds in ALL of them. **0 counterexamples.**
- IND control, n <= 6: 408 counterexamples (160 with k = 1, 44 configurations with k = 2), so the harness has power.
  The "W_T simple" variant fails under IND too, so the extra hypothesis does NOT replace EDGE. (The IND log's labels
  read "(EDGE)" because they are static text; the convention is set by CONV=IND.)
- Observation: under EDGE, "W_T simple" held whenever the 6.1 hypotheses did. So 6.1* may be no stronger than 6.1-EDGE
  on these classes. The proof will still assume it, and the application will verify it (P4).

**Downstream uses of Lemma 6.1 in the T6 chain, all to be read in the EDGE form.**
1. **Claim 7.7 (l.1645-1684)**, the application to the tilde tiling. Its P.threes paths are:
   - (a) common boundaries of touching pairs from Claims 7.5/7.6, i.e. of the T4/T5 instances of P1/P2;
   - (b) for the two overlap faces, (S3- ∩ Q2+) ∪ V(L+) ∪ (Q3+ ∩ S2-). Every edge of L+ has one incident square in
     Q4^- = S4^+ ⊆ T1^- and the other in T1^+ \ Q4^-, so it is a common edge of T̃1^+ and T1^-: EDGE-native.
   - For (a) to be EDGE paths, "touch" must mean the EDGE version (the common square edges form a simple path whose
     vertex set is foot ∩ foot). The induction (T1-T5) is therefore carried in the EDGE sense. Its conclusions are
     produced by 6.1-EDGE, so the induction closes. [cert] on real tiles: the two notions agree (sec. 6, L61 = 0 to
     1500).
2. **T1 (tarea), T3, T4, T5 proofs (l.1586-1604):** use only 6.1's conclusion (tiling; intersecting pairs = E; paths).
3. **T6 (l.1606-1614):** uses the conclusion, with the rho of item 1.
4. **Thm 7.4 / t.Lambdatiling (l.1495):** a second application, to the C0 tiling with G-edges ±v (read v_i0, sec.
   5.3). Its P.threes paths come from T3 (touching triples): EDGE in the same sense as 1(a).
5. **Lemma 9.6 (l.1910), Lemma 9.8 (l.1999):** cite "the application in sec. 7 of Lemma 6.1", i.e. the conclusions
   of 1 and 4.
- Under Annals' literal (IND) convention, items 1 and 4 would be invoking a false lemma. With EDGE they invoke
  6.1-EDGE / 6.1*, which is what P5 proves.

**Plan A vs Plan B (decision).**
- Plan A, Annals' homotopy proof, written out under EDGE:
  - its contraction step needs closed walks in foot(T) to lie in I(T), which EDGE gives (sec. 6);
  - the cut-vertex and maximal-S* steps remain long, and were read in outline only.
- Plan B, degree argument [sketch, cleaner]:
  - Build an L-equivariant map f from the plane, cut into the dual cells of the abstract triangulation G (one cell
    per tile), to the plane: send the dual vertex of a face F to rho(F), the dual edge F|F' to the chosen path in
    foot(T1) ∩ foot(T2), and extend over cell(T) into the disk I(T). The extension exists because, under EDGE, the
    boundary walk W_T lies in I(T).
  - f has degree 1 (equivariant for the same lattice).
  - For every square s: Σ_{T ∋ s} w_T(s) = 1, where w_T is the winding number of W_T. Squares outside I(T) get 0,
    because I(T) is simply connected.
  - The area hypothesis gives Σ_T Σ_{s∈T} (1 - w_T(s)) = Σ_T |T| - det L = 0 per period.
  - Hence: **if each W_T is a simple closed curve** (so w_T <= 1), every w_T(s) = 1. Each square then lies in exactly
    one tile, so T is a tiling and W_T = ∂I(T).
  - The remaining conclusions (intersecting pairs ⊆ E, intersections = paths) then follow locally from
    ∂I(T) = concatenation of the 6 paths, plus "no vertex in a non-E tile". That local argument is still to be
    written.
- **Choice: Plan B**, proving a variant Lemma 6.1* = EDGE + "each W_T is a simple closed curve".
  - In the application (Claim 7.7) every path is the common boundary of a touching pair of smaller tiles (Claims
    7.5/7.6, P1-P2), so "W_T simple" becomes a finite statement about the rho-paths: a P4 table.
  - The extra hypothesis is checkable and provable; Annals' Lemma 6.1 as stated is false.
  - The harness will be extended to k tiles per period and to Lemma 6.1*: hypotheses + "W_T simple" ⇒ conclusion.

### 10.15 M24: unit circles at c_i = 1: the 1-i slope step, the invariant diagonal, (PA_1), and corrections to 10.8/10.11 (`annals_unitstep.py`, `annals_pa1_c1.py`, `annals_s81_c1.py`, `annals_stringpair_c1.py`)

**(1) The slope relation along unit strings, including the 1-i step [proved; refereed R17 (referee_18) PASS WITH FIX R18-1, applied M60].**
- Claim: if X, Y are consecutive tiles of a C_i boundary string with C_i a unit circle, their odometers (restrictions
  of h0, or the R^± placements at the ends) satisfy slope(Y) - slope(X) = A_{C_i} (cent Y - cent X).
  - This is L*: unit odometers related this way are restrictions of one quadratic Q, hence compatible (10.12).
  - It is what 9.7 "respects", 9.8's slope sum, L27's (PA_1) route and L25's Lemma U need. It covers all steps,
    including the diagonal ±(1-i) of the upper unit circle, which R14-5's base list (10.11) did not.
- **Reduction (M60: replaced, R17 referee_18 sec. 2.3, FIX R18-1).** The earlier text claimed every consecutive pair
  lies in a base 3-tile string of a c0 = 4 quadruple. **That is false**: it misses DEC's 2-tile halves where C_i is
  the middle parent, e.g. at Ford quadruples (big, unit, line) and at (big, lower, upper). R17's witness: C0 = (28,
  49+20i), C_i = (1, 1), pair 4 created at the Ford circle (9, 17+6i). Census: 2,652 of 6,676 pairs (generic C0 <=
  600) are created at c0 > 4. R16 sec. 8 had accepted the false sentence. Corrected reduction:
  - By DEC (sec. 9.4) and induction, every consecutive pair of T0's C_i string is a 2-tile half (R^-, T_i^-) or
    (T_i^-, R^+) of some proper quadruple Q in the descent having C_i as a parent.
  - By 9.4's offsets (O81, symbolic for any proper Q), its (Δcent, Δslope) is ±(v(P, C_i), a(P, C_i)), where P is a
    parent of Q with c_P <= c_i. For a unit C_i, P is one of the two lines or U (the other unit circle).
  - So L* for the pair is the identity a(P, C_i) = A_{C_i} v(P, C_i), a property of the ordered pair (P, C_i) alone.
    The 8 BASE pairs below contain each of the three P for each unit circle, and the identity is J-invariant (A + J
    against a + Jv, "All translates" below). Hence it holds for every pair.
  - Second proof: L27 UPRIME sec. 5 (c7562d4). Its step 1 is this reduction; its step 2 proves a_ji = A_{C_i} v_ji
    symbolically from Lemma 5.1 (a), (b), (d). R17 checked its algebra.
  - [cert, R17 `r18_dec.py`, classes -1, 0, 1, 2]: every pair is ±(v, a)(P, C_i) with P in {lines, U}, and L*.
- **Base, exact.** At the two c0 = 4 circles of a period, both unit slots, both steps: 8 pairs. Here slope(R^±) =
  slope(h0) + (a_i0 ∓ i a_i0)/2 and slope(T_i^-) is its Def. 9.3 slope. All 8 satisfy the relation exactly, including
  the steps (1,-1) of C_i = (1,1+2i) (`annals_unitstep.py`, BASE).
- **All translates.** The vertical translation z -> z + i of the packing changes, for every circle,
  A_C -> A_C + J with J(x,y) = (y,x), i.e. J z = i·conj(z), since x2 -> x2 + 2 for all.
  - The base a-data change by exactly Jv (a21 += i, a32 unchanged, a13 -= i).
  - J intertwines the successor rules: J(v21 - i v32) = Jv21 + i Jv32. So a -> a + Jv for every quadruple, by
    induction.
  - Def. 9.3 slope offsets transform as J applied to centroid offsets: J((v - iv)/2) = (Jv + iJv)/2.
  - Hence slope(Y) - slope(X) - A_C (cent Y - cent X) is translation-invariant, and the base check covers all c0 = 4
    circles.
- [cert] Along every actual unit string to c = 1500 (unit_diag graph, slopes as Def. 9.3 averages): 19,524 axis
  steps and 13,856 diagonal steps, all exact.
- Note: a unit piece's Def. 9.3 "slope" is the average gradient over its square, (bottom/left differences) + (m/2)(1,1)
  with m = Im z. That is 1/2 off the edge differences when Im z is odd (for the upper circle in the z = 0 class only;
  M60, R17 NIT); the computation must use the average.

**(2) The diagonal is circle-dependent, in translation-invariant form.**
- The string graph of a unit circle C_i is the grid plus ±δ, with δ = ±v(U, C_i), where U is the other unit circle
  bounding C0's gap (R14 sec. 14; L27 fbdb4ee: δ^2 = w_U - w_i).
  - For the lower circle of a pair this is 1 + i (from v(parent) = -1-i).
  - For the upper circle it is i(-1-i) = 1 - i.
- L27's first rule (parity of Im z) is not translation-invariant, since z -> z + i swaps the roles. The invariant form
  above is the one to use; on the period used here they agree. (M60, R17 NIT: `annals_unitstep.py`, `annals_s81_c1.py`
  and `annals_stringpair_c1.py` still key the diagonal on parity; valid in the z = 0 class they enumerate, noted in
  their docstrings. R17 checked the invariant rule in classes -1, 0, 1, 2.)
- **Correction to 10.8.** "1 - i is not a parent vector of a unit circle", and R14-8's "G1 forced" read for both
  circles, are wrong for the upper circle. The correct statement: each unit circle uses grid + ±δ(C_i), forced by the
  same reason (string steps must be ±v(C_i, P)).

**(3) Lemma 8.1 at c_i = 1 under δ: the corrected base case [proved].**
(M60, R17 NIT R18-3: "lower/upper" below means the ROLE of C_i, C0 in the gap above C_i (δ = 1+i) or below it
(δ = 1-i). Each unit circle plays both roles; only in the z = 0 class do the names coincide with the circles.)
- Lower role: unchanged (BASE at the base quadruple, e = (-1-i, 1, i)), restricted to the instances descending
  through the base's two line-replacing children ((a, b) = (-i, -1-i) and (1+i, 1)); the third child leads to
  upper-role instances.
- Upper role: my 10.8 base case "slot 0 of the base quadruple, (a,b) = (-1, i), consecutive" is FALSE in its own
  hexagon (cyclic order 1, i, -1+i, -1, -i, 1-i). But the base quadruple is not an instance (its centre has c = 1).
- Every instance descends from one of the base's two children that keep the upper circle. By MOVE these have
  (a,b) = (-1+i, i) and (-1, -1+i), both consecutive, so M10 starts one level down. (R14 certifies UNI 180/180.)
- [cert, `annals_s81_c1.py` rerun with δ, 1,432 instances to 1500]: unique strings, concatenation and UNI all hold.

**(4) (PA_1) "interior string tiles are proper ancestors" [proved under δ; cert].**
- The induction (DEC plus 8.1's concatenation in the δ-graph, item (3)) is unchanged once each unit circle uses its
  own δ. (M60, R18-2: the earlier "base = the 3-tile strings of (1)" and "the diagonal enters only through the base
  strings" are withdrawn with (1)'s old reduction. The diagonal enters through every 2-tile half with P = U, which
  occur at c0 > 4, e.g. (12; 4, 1, 1), and through 8.1's concatenation; (PA_1)'s proof does not depend on it.)
- **T0' side (M60, R18-4).** The same holds for 𝒮, the string from R^+ to R^- on the T0' side, which all three users
  need. σ, the point reflection in cent T0 + v_i0/2, maps T0 to T0', the δ-graph to itself and ℛ to 𝒮 (10.9 step 1).
  By l.osym and the ± symmetry of Def. 9.3's offsets (T_i^± -> T_i^∓, by induction), σ maps T0's hierarchy onto
  T0''s with the same labels, and L* is σ-invariant (λ and slope differences both change sign).
- [cert, `annals_pa1_c1.py 600`]:
  - with δ, every interior tile is a unit piece of C_i in all instances;
  - with 1+i for both circles it fails for the upper circle in 286/286 (e.g. C0 = (4,1+4i), tile (-1,1));
  - with 1-i for both it fails for the lower circle in 286/286.

**(5) 10.9 and 10.11 under δ.**
- 10.9 (stringpair): the face types of the 1-i graph are reflections of G1's. Each still has a unique common vertex
  rho, so the proof is unchanged. [cert] Rerun with δ: RS, IN, SP, ENDP, SUB all 1,432/1,432 to 1500.
- 10.11 / R14-5: "unit left-lattice adjacency" uses each circle's own vectors: lower ±(-1-i, 1, i), upper
  ±(1, i, 1-i). The slope part for all of them is (1).

**Consequence.** The 1-i step is [proved] by (1). So L25's Lemma U route to (U') no longer has a certified-only step
there, and L27's (PA_1) route is also [proved] under δ.

### 11.7 M25: P3 (P.graph, P.periodic) and P4 (rho table) [proved, combinatorial] (`annals_77graph.py`, log `annals_77graph.log`)
**P3: P.graph.**
- G is Claim 7.7's graph: vertices are the 6 tilde-tile orbits mod L = span(v_0i), edges are the figure's adjacency or
  overlap pairs, with offsets from e.leftdecomp. It is a triangulated torus:
  - V = 6, E = 18, F = 12, so V - E + F = 0;
  - every vertex link is a single cycle, of length 8, 8, 6, 6, 4, 4 for T1±, T2±, T3±;
  - every edge lies in exactly 2 triangles.
- Its L-periodic lift is a planar triangulation, and it is 3-connected because every link is a chordless cycle of
  length >= 4.
- This is purely combinatorial: the offsets are integer combinations of v_01, v_02 (v_03 = -v_01 - v_02, since
  Σ v_i0 = (1-i)(v21 + v32 + v13) = 0). So it holds for every generic circle at once, given that G is DEFINED from the
  figure (Annals l.1567).

**P3: P.periodic.**
- |T̃1^+| = |T1^+| - |Q4^-| = c1 - c4 (T1 inductive, Q4^- ⊆ T1^+). So Σ|T̃| = 2c1 + 2c2 + 2c3 - c4 = c0 by Descartes
  (c0 + c4 = 2(c1 + c2 + c3)).
- |det L| = |det iΛ| = |det Λ| = c0 (Lemma 5.1, e.lattice.determinant).

**P4: the rho table** (machine-readable lines "FACE ... | SOURCE ..." in the log; this is what L21's (T7) should be
checked against). All 12 face orbits have a source:
- 8 faces: a Claim 7.5 triangle, with its exact T4/T5 instance for Q1 or Q2 (P1). rho(F) is that touching triple's
  common vertex.
- 2 T-only faces, (T1+, T2+, T3-) and (T1-, T2-, T3+): the P2 triples (Q2+, T2+, T3-) and its central reflection
  (S2-, T2-, T3+).
- 2 overlap faces, (T1+, T1-, T2±): the P2 triples (Q2+, S3-, T2+) and (Q3+, S2-, T2-), with the L+ argument for the
  path between them (Annals l.1675ff; edges EDGE-native, 11.6).

**P4 vertex positions (M26)** (`annals_rho.py 600`, log `annals_rho_600.log`).
- The actual rho(F) for every face orbit on every generic circle to 600 (210 circles x 12 faces = 2,520): the source
  triple placed on the real tiles has a UNIQUE common vertex in every case.
- One machine-readable line per (circle, face): `RHO c0 w0 | face | source | 2 rho - D0` (the doubled offset from
  cent T0).
- Consumers: L21's (T7) and L27's Diamond-entry case.

**P4 one level down (M28, for L21's (T7-g))** (`annals_rho.py 600 --down`, log `annals_rho_down_600.log`).
- At each rho = x, the source-triple member owning 2 of the 4 squares at x is decomposed ONE level (its Def. 9.3
  subtiles). Reported per (circle, face): the sub-piece owning each of its two squares, and two readings of the
  sub-triple:
  - (ii-a): the sub-piece plus the other two members;
  - (ii-b): every member replaced by its sub-piece at x.
- Totals to 600 (2,520 lines):
  - (i) "one sub-piece owns both squares" holds in 1,564 and FAILS in 956;
  - when (i) holds, (ii-a) is a T4/T5 instance in 296 cases and (ii-b) in 144.
- The failures of (i) are concentrated on the faces whose two-square member is split by its own seam at x: the
  T-only/overlap faces (144/210 split each) and (T1+, T2+, T3+)/(T1-, T2-, T3-) (122/210).
- Reading: at the literal one-level reading, neither (i) nor (ii) holds in general. L21's "parent-string tile U" must
  therefore be a C_i boundary-string tile at its own depth, not a one-level Def. 9.3 subtile. The definition needs
  fixing with L21 before (T7-g) can be a finite check. The tool reports the owners at any level and can be extended
  to descend to the string tile once U is pinned down.

**Successor faces (M29-M32; resolved at c <= 600, see M32 below)** (`annals_succ.py`, log `annals_succ_600.log`).
- **Canonical overlap successor [cert to 600, every generic circle].** (Q2+, S3-, T2+) and (Q3+, S2-, T2-), the P2
  triples and Annals l.1662's choice, ARE T4 instances for Q2. L21's first-found candidates (Q2+, T1-, T2+) and
  (S2-, T1+, T2-) are NOT T4/T5 instances: they mix levels, a C1 tile with C2 pieces. Canonical: the P2 triples.
- **A = T2 faces.** Their source triple is a T4 instance for Q2 with T2± as the centre tile. So the next step is the
  same tables (P1/P2/P4) applied with Q2 as the new q: Q2's own figure, with circles C3, C5, C6 as parents. No new
  case, provided Q2 is generic; Ford/Diamond Q2 is terminal.
- **Successor face per face: not yet resolved.** The first attempt maps x into Q's frame (centre tile, rotation
  i^-s) and compares with G(Q)'s 12 representative rho's. It matches only a few rows, for two known reasons:
  - G(Q)'s lattice is span(v_0i) while T4 is stated with v_i0 (Annals' T4 proof uses v_0i, l.1594), so the
    rotation convention needs i^{-(s+1)};
  - faces must be matched modulo L_Q (and via the full face orbit), not by representative offset.
  - Also, the script's generic test demands Annals' slot order, so some generic Q are wrongly reported as terminal.
    Ford/Diamond terminality must be decided by the circle type.
  - These are fixes to the matcher, not to the mathematics.
- **Matcher, second pass (M31) [cert to 600, partial].**
  - Method: for each rotation r, d = 2x - X_c is rotated by i^r. A face f of G(Q) is accepted when both hold:
    - the doubled offset is in L_Q (the inL test);
    - each of the 4 squares at x lands, in Q's frame, in a Q-tile of f's source triple. A square owned by X must land
      inside Q (T/Q/S pieces). A square owned by another piece must land outside Q's T-pieces (R pieces, or nothing).
  - Results, K = 600:
    - Self-test [PASS]: the two non-overlap junction faces (T1+,T2+,T3-) and (T1-,T2-,T3+) realise the P2 triples
      (Q2+,T2+,T3-) and (S2-,T2-,T3+) at every generic circle, 210/210 each. L21 reported 208/208; their bound differs.
    - The rotation is now unique in every matched row. r - s takes only these values per source face:
      - r - s = 2 for the T1-face pairs and (T2+,T2-,T3±);
      - r - s = 3 for the two T5 faces;
      - r - s = 0 for the T-only faces with a generic Q.
    - Ambiguous: 26 + 26 rows, both at the T4 faces (T1+,T1-@(1,1),T2±) with a two-square member. Three faces fit
      there, at r - s = 0, 1, 3.
    - Per-face outcome counts: matched (12 face-rows), mirror (Q generic but not in Annals' slot order), Ford/Diamond
      terminal. No face is unmatched.
  - **Red flag (M31), resolved in M32: the rotation search was the wrong frame.** Every successor landed in only 2
    face orbits because the filter tested containment, not face identity.
- **Matcher, third pass (M32) [cert to 600; every row resolved].**
  - **Frame.** Tiles are translates. The centre X of the T4/T5 instance is T_Q + t_X in q's frame, so q's frame maps
    to Q's frame by the translation -t_X, with no rotation (asserted: the moved X equals T_Q's square set, every row).
    rho positions are unique per face (P4), so x' = x - t_X fixes the face f of G(Q) and its lattice shift λ ∈ L_Q.
  - **Identity test, piece by piece.** Every member of f + λ must be contained in exactly one source member, and the
    three source members must be hit one-to-one. Each member is recorded as "=" (the same tile) or "sub" (a Def. 9.3
    subtile).
  - **Mirror circles (NEW, scope).**
    - Half the non-unit generic circles have parents in transposed curvature order: c(P0) > c(P2) > c(P1) in the
      code's slot order. That is 54/108 at c <= 300.
    - `generic()` excluded them, so the P3/P4 runs (annals_77graph, annals_rho) covered only the Annals-order half.
    - **FINAL POSITION (M38, after R16's referee_17 sec. 2): Annals' normalisation is valid.** The WLOG is at
      l.1520 (and l.1418), not l.1592 as cited earlier.
      - Conjugation κ(z) = z̄ maps every mirror circle's tile *and* its Def. 9.3 decomposition, piece for piece, onto
        the conjugate Annals-order circle's. R16 checks this at 210/210 on all 30 labelled tiles
        (`r17_conj.py 600`).
      - The vectors transform as v -> ε·i·conj(v), with indices reversed, not as v -> conj(v). The induced label
        map is φ for ε = +1, and σ∘φ for ε = -1, where σ is T0's central symmetry.
      - What Annals leaves unstated, all fixable and not false, now proved by R16:
        - (G1) the v-law under conjugation;
        - (G2) conjugation-equivariance of the Def. 7.1 prototiles;
        - (G3) that T6 and Claim 7.7's G are *label* statements. T6 read literally in a mirror circle's own labels
          fails (176/176, `r17_t6lit.py`); it holds in the transported labels.
    - ~~M33: "Annals handles them by normalisation, so only a machine-coverage gap."~~ ~~M36: "conceded to R14:
      the normalisation does not give the relabelling".~~ Both superseded by the final position above.
    - ~~"The Def. 9.3 decomposition is NOT the reflection of any Annals-order decomposition (all 4 reflections,
      54/54 negative)."~~ **RETRACTED (M38).** It is false per R16 (κ maps the decompositions piece for piece). The
      check was an uncommitted inline script, so it cannot be audited, and I do not stand by it.
    - An exhaustive search over 288 relabellings (permutations of slots, ± swap, R-index permutation) finds, within
      that space, exactly one that gives all 12 single-vertex faces. Overall it is **unique up to σ**: σ∘φ also
      works (R16, `r17_sigma_phi.py`), but lies outside the search space. The one found is slots 2<->3 and R index t -> (1,0,3,2), with no ± swap (`faces()`,
      `mren()` in annals_succ.py).
    - Under it, the self-test, overlap canonicity and the matcher all pass on mirror circles, as listed below.
    - P4 on mirror circles [cert to 600] (`annals_rho.py 600 --mirror`, log `annals_rho_mirror_600.log`):
      - every relabelled face has a unique common vertex, 2,520/2,520;
      - the 12 rho's are pairwise distinct on all 420 circles.
    - P3 (annals_77graph) is purely combinatorial on the figure's adjacency list. It transfers under the relabelling,
      which is a graph isomorphism of the 6 orbits.
    - Still open: P2's VAL (figure offsets equal real placements) has run only on Annals-order circles. For mirror
      circles it is now implied face by face by the rho check, but not yet edge by edge. **So T6's write-up
      (11.5-11.10) should state its scope as "both orientations, mirror via the relabelling (cert)".** Referee note
      for R14.
  - Results, K = 600: 420 circles x 12 faces = 5,040 rows. 210 Annals-order circles and 210 mirror circles serve as q.
    - SELFTEST [PASS]: the junction faces give the P2 triples, 210/210 for each face, for each orientation.
    - Overlap canonicity, both orientations, 210/210: (Q2+,S3-,T2+) and (Q3+,S2-,T2-) are T4/T5 instances.
      (Q2+,T1-,T2+) and (S2-,T1+,T2-) are not.
    - Matched uniquely and one-to-one: 2,496 rows. Q is Annals-order in 864 and mirror in 1,632.
      **0 ambiguous, 0 no-match, 0 not-one-to-one.**
    - Ford/Diamond terminal: 1,776. R-tile partners are recorded.
    - Q with one unit parent: 768. These are outside P4's scope; the orchestrator's item 3 (L27's Diamond-entry
      base cases) covers them.
  - **Member pattern (matches L21 JC.md 2.33).**
    - T5 instances: X is refined (sub), and the other two members are kept (=).
    - T4 instances: X and the same-circle neighbour are refined, and the P_i member is kept.
    - So every successor member sits at depth 0 or 1 below the current face.
    - Per face, the pattern splits by circle only between "X refined + R refined" and "X refined + T refined", for
      example 124/176 at the T1-pair faces.

**Open: P.threes paths and "W_T simple".**
- P.threes needs, for each edge orbit, a touching pair of pieces whose common path contains both adjacent rho's.
  That holds edge by edge from P1/P2 (the rho's are common vertices of touching triples containing the pair) and the
  L+ argument.
- But Lemma 6.1*'s extra hypothesis "W_T simple" requires that NON-consecutive boundary paths of a tile do not meet.
  In this application that is the same kind of non-intersection statement T6 asserts. Lemma 6.1* would therefore be
  **circular here**; see the plan revision in the M25 message.

### 11.8 M27 (P5, option (a)): Lemma 6.1-EDGE, Annals' homotopy proof written out under EDGE (`lemma61_cutvertex.py 7`, log `lemma61_cutvertex_7.log`)
**Statement (6.1-EDGE).** Lemma 6.1 with footprints read as the graphs of square edges (sec. 6), so that every path
in P.threes runs along common square edges. Hypotheses P.graph, P.periodic, P.ints, P.threes for Claim 7.7 are P3/P4
(11.7). Conclusion as in Annals.

**Proof, step by step (Annals l.1109ff, reorganised), with status.**
- **(1) Tiling.**
  - By P.periodic the average multiplicity is 1, so it suffices that every square s is covered.
  - Fix an L-periodic drawing of G. Take a simple cycle C of the dual G* whose walk l(C) has winding 1 about s
    (exists by periodicity and bounded tile size), and with the number |K| of enclosed G-vertices minimal.
  - (1a) Contraction step: if |K| >= 2, some T ∈ K has dual cell meeting C in ONE contiguous arc, and C' (C pulled
    across T) is a simple cycle bounding K \ {T}. **[proved]**, as follows.
    - The cells of K form a closed disk D (a planar regular cell decomposition).
    - H = cells meeting ∂D is connected: cells that are consecutive along ∂D share a G-edge.
    - A cell meeting ∂D in k >= 2 arcs splits D into k components. Cells of H in different components share no G-edge
      (a shared edge would connect the components), so such a cell is a cut vertex of G[H].
    - A finite connected graph with >= 2 vertices has a non-cut vertex (a leaf block of the block-cut tree), which
      meets ∂D in exactly one arc.
    - A disk minus a cell attached along a single boundary arc is a disk.
    - This is Annals' cut-vertex argument with the two missing facts (H connected, the arc count) supplied.
    - [cert, exhaustive on Claim 7.7's actual G, the same for every generic circle (P3)]: all 93,601 disk sets of <= 7
      tiles around a seed. Every discontiguous boundary cell is a cut vertex of G[H]; every disk set with |K| >= 2 has
      a contiguous cell whose removal leaves a disk set. Mutant: the annulus formed by a full vertex link is rejected
      as a disk set.
  - (1b) Winding. wind(l(C')) = wind(l(C)) - wind(l(C'')) about s, where l(C'') is T's dual-cell walk.
    - **Under EDGE**, l(C'') runs along edges of T's squares, so it lies in I(T), a closed disk. Its winding about s is
      therefore 0 unless s ∈ T.
    - By minimality l(C') does not enclose s, so wind(l(C'')) = wind(l(C)) = 1, hence s ∈ T. **[proved]**
    - (Annals' last sentence "contradicting the minimality" is a slip: the conclusion is "s is covered by T". Under
      the IND convention, l(C'') may leave I(T) through a phantom square. That is exactly the U-pentomino
      counterexample of 11.6.)
- **(2) E-pair intersections are paths.** Annals' maximal-|S*| argument with 3-connectivity (P.graph, 11.7) uses only
  the tiling of (1) and the bounded tile size. **[read; holds under EDGE verbatim]**
- **(3) The rho's are the endpoints.** The diagonal-pinch argument: a tile cannot own exactly two opposite squares at a
  vertex (I(T) is a disk). **[proved]** (cf. 10.9 step 4).
- **(4) Non-adjacent tiles do not meet.** Annals' drawing argument uses "adjacent tiles share an edge", which is (2)
  plus P.ints under EDGE. **[read; holds]**
- Real-data check of the conclusions: [cert] `annals_tiles73.py` C77 to 1500 (tiling, intersections = E-pairs, each a
  simple path, no vertex in 4 tiles).

**The degree identity (correct, recorded for later use).**
- For an L-equivariant map built from the dual cells: Σ_{T ∋ s} w_T(s) = 1 for every square s.
- Together with the area count: Σ_T Σ_{s ∈ T} (1 - w_T(s)) = 0 per period.
- It gives the tiling as soon as w_T <= 1. In Claim 7.7 that bound is not available a priori, hence (a) instead of (b).

**Status.**
- (1) is [proved] (with the cut-vertex step proved and checked exhaustively on G); (3) is [proved].
- (2) and (4) are Annals' arguments, read and correct under EDGE.
- Lemma 6.1-EDGE is thus proved modulo a careful write-up of (2) and (4), which do not involve the risk step. Next:
  P6 (T6 from 6.1-EDGE plus the P4 rho table).

### 11.9 M30: Lemma 6.1-EDGE steps (2) and (4) written out [proved]
Setting: (1) is done (11.8), so T is a tiling by tiles with I(T) closed disks, pairwise with disjoint interiors.

**(2) For an E-pair, foot(T1) ∩ foot(T2) is a path.**
- ∂I(T1) and ∂I(T2) are simple closed lattice curves. Since the interiors are disjoint, I(T1) ∩ I(T2) =
  ∂I(T1) ∩ ∂I(T2) =: X.
- If X had >= 2 components, take two consecutive ones. *Consecutive* is well defined on both boundaries: for two
  closed disks with disjoint interiors, the components of ∂T1 ∩ ∂T2 occur in opposite cyclic orders on ∂T1 and ∂T2.
  This is the non-crossing property of disjoint disks; R14's FIX (referee_16 sec. 4), added in M35. The arc
  P1 ⊆ ∂T1 and the arc P2 ⊆ ∂T2 between them (same endpoints) form a simple closed curve C, whose interior S misses
  I(T1) ∪ I(T2).
  - By the Jordan curve theorem for lattice curves, S is a nonempty union of open squares.
  - Choose, **among all pairs of tiles whose intersection is disconnected** (not only E-pairs; R14's FIX), the pair
    and the components with |S| maximal. This is possible because tiles have bounded size by P.periodic, so |S| is
    bounded.
- Let T_S be the tiles covering S (tiling). A tile T ∉ T_S ∪ {T1, T2} meets a tile of T_S only at points of C not
  covered by T1 or T2, i.e. only at the two common endpoints of P1, P2. At each endpoint at most one square lies
  outside C, T1 and T2.
- By P.ints, a G-neighbour of a T_S tile shares >= 2 vertices with it. So the only possible neighbours outside
  T_S ∪ {T1, T2} are tiles containing both endpoints, and there is at most one such tile T3.
- So {T1, T2, T3} separates T_S from the rest. Since G is 3-connected, T3 exists, and T3 ∩ T2 ⊇ both endpoints.
- The pair {T2, T3} qualifies, because T2 ∩ T3 is disconnected. It contains both endpoints, but neither arc of ∂T2
  between them lies in ∂T3:
  - P2 borders S, whose squares are in T_S, not T3;
  - the other arc carries the remaining T1-T2 contacts.
  **Single-vertex case (M39, R16's patch, referee_17 sec. 4).** The last bullet fails if both consecutive components
  are single vertices, X_a = {x} and X_b = {y}, with no other T1-T2 contacts. Then the complementary arc P2' of ∂T2
  may be bordered entirely by T3, and T2 ∩ T3 = P2' is connected, so {T2, T3} does not qualify. In that case T2
  meets only T_S tiles, T1 and T3. So {T1, T3} separates T_S ∪ {T2} from the infinite rest of G (G-edges imply
  intersection, P.ints). That is a 2-cut, contradicting 3-connectivity (P.graph).
  T3 is only known to *meet* T2 here; that it is an E-pair is conclusion (4), so maximality must range over all such
  pairs.
- The curve formed by P2 and an arc of ∂T3 encloses S ∪ I(T1) minus their boundaries, which is strictly larger than
  S. This contradicts maximality for the pair {T2, T3}. (This is Annals' argument with the Jordan facts made explicit.)
- Hence X is connected: a single arc of both boundary curves, which is a path along common square edges (each edge of
  the arc has a T1 square on one side and a T2 square on the other: EDGE). It is not all of ∂T1, since then T1 would
  enclose T2 or vice versa, against the tiling and the area count.

**(3)** As in 11.8 (pinch). So the path's endpoints are rho(F) and rho(F').

**(4) Non-E pairs do not meet.**
- Draw G with v_T in the interior of I(T), and each G-edge {T, T'} as a curve inside the interior of the union of a
  T square and a T' square that share a common edge. Common edges exist by (2) and P.ints.
- Distinct G-edges can be drawn disjoint except at their ends. This is a planar drawing in which the link cycle C_T of
  T is a closed curve through the neighbours' squares, disjoint from I(T) (non-overlap), and enclosing v_T. Hence
  I(T) lies in the open star of v_T.
- Open stars of non-adjacent vertices of a planar triangulation are disjoint: no face contains both, and faces have
  disjoint interiors. So I(T) ∩ I(T') = ∅ for every non-E pair, and they share no vertex. (Annals' argument; the
  star-disjointness is the step it leaves implicit.)

**Status.** Lemma 6.1-EDGE is **[proved]**: (1) and (3) in 11.8, (2) and (4) here. It uses only P.graph,
P.periodic, P.ints and P.threes in the EDGE reading, which P3/P4 (11.7) supply for Claim 7.7.

### 11.10 M30 (P6): T6 from Lemma 6.1-EDGE [proved, given the induction hypothesis]
T6 has two clauses. Let 6.1-EDGE be applied to the tilde tiling (Claim 7.7; hypotheses P3/P4).
- **First clause** ("T_i^± meets only the tiles drawn adjacent to it or with overlap").
  - For the tilde tiles this is 6.1-EDGE's "intersecting pairs are E-pairs" (E = figure adjacency, by the
    definition of G).
  - For T1^+ = T̃1^+ ∪ Q4^-: a labelled tile X ≠ T1^± is a tilde tile or a translate of one. So its squares are
    outside T1^+ ∪ T1^- (tiling; Q4^- ⊆ T1^-).
  - By Claim 7.9 [proved, 5.4] no such square meets foot(Q4^-). So X meets T1^+ iff X meets T̃1^+, iff {T̃1^+, X}
    ∈ E.
- **Second clause, foot(T1^+) ∩ foot(T2^+) ⊆ foot(Q2^+) ∩ foot(T2^+).**
  - By 6.1-EDGE (2)-(3), foot(T̃1^+) ∩ foot(T2^+) is a path whose endpoints are rho(F), rho(F') for the two faces on
    the edge {T1^+, T2^+}. These are (T1+, T2+, T3-) and (T1+, T1-, T2+).
  - By P4 these rho's are the common vertices of the touching triples (Q2+, T2+, T3-) and (Q2+, S3-, T2+). Both lie in
    the touching path foot(Q2^+) ∩ foot(T2^+), which is P.threes' chosen path between them.
  - A path between the two endpoints of a simple path, inside it, is all of it. So the intersection equals
    foot(Q2^+) ∩ foot(T2^+), and adding Q4^- contributes nothing new by Claim 7.9.
- **Third inclusion, foot(T1^+) ∩ foot(T1^-) ⊆ (foot(Q2^+) ∩ foot(S3^-)) ∪ foot(Q4^-) ∪ (foot(Q3^+) ∩ foot(S2^-)).**
  - The same argument for the edge {T̃1^+, T1^-}: its path joins the rho's of the overlap faces (T1+, T1-, T2±).
  - P.threes' chosen path between them is (S3- ∩ Q2+) ∪ V(L+) ∪ (Q3+ ∩ S2-), with V(L+) ⊆ foot(Q4^-).
  - So the intersection is contained in that union, and the Q4^- part of T1^+ adds only foot(Q4^-).
- **Inputs.**
  - Proved here: Claims 7.5 and 7.6-restricted (P1/P2), L+ (5.5; independent of 7.9 per R14), P3/P4, and 6.1-EDGE.
  - **Claim 7.9 is needed BEFORE 6.1 (P.ints, tilde paths). Per R14 (referee_16), 5.4's proof is out of order.
    11.12 re-proves it from the induction hypothesis alone (reduction + (R), both proved; M35-M37).**
  - The induction hypothesis: T1-T5 (EDGE sense) for Q1 and Q2. At Ford/Diamond Q this is sec. 4: [cited; cert
    `annals_tiles73.py` to 1500].
- **So Lemma 7.3 T6 is [proved]**, inside the joint induction, for every generic circle, modulo that same
  Ford/Diamond base. (The referee_16 ordering issue at Claim 7.9 is repaired in 11.12, M35-M37, pending R16.)

### 11.11 M34: scope of 11.5-11.10. Mirror orientation [proved] and one unit parent [cert to 600]
(`annals_mirror_sym.py`, log `annals_mirror_sym.log`; `annals_76sym.py 600 --mirror [--unit]`, logs
`annals_76sym_mirror_600.log`, `annals_76sym_mirror_unit_600.log`; `annals_rho.py 600 --mirror --unit`, log
`annals_rho_mirror_unit_600.log`; `annals_succ.py 600 --unit`, log `annals_succ_unit_600.log`)

The machine runs of 11.5-11.10 used only circles with no unit parent whose stored slots are in Annals' curvature
order. Annals' scope (l.1520, l.1418) also has (a) the transposed orientation, which Annals reaches by "possibly conjugating",
and (b) circles with exactly one unit parent (c_3 = 1, c_0 > 4). Each makes up half of the circles in scope at
c <= 600 (210 + 210 + 210 + 210).

**(a) Mirror orientation [proved for P1-P4, same footing as 11.10; 5.4/5.5 re-check open].**
- ~~*Why conjugation is not the right reduction* (54/54 negative; "Def. 7.1's offset is chiral, so conjugating
  produces a different decomposition (with +i)").~~ **RETRACTED (M38)**, per referee_17 sec. 2.
  - Conjugation does reduce Lemma 7.3 at mirror circles to normal form. The vectors transform as
    v -> ε·i·conj(v) with indices reversed, and this absorbs the "+i".
  - The induced label map is φ (ε = +1) or σ∘φ (ε = -1).
  - First proof of the mirror case: R16's conjugation argument, (G1)-(G3) (see 11.7).
  - The route below is an independent **second proof** of P1-P4 at mirror circles. R16 reran it IDENTICAL.
- *What actually changes.* Work in stored slot labels (C1, C2, C3) = (P1, P2, P3), so Annals' (C1, C2, C3) =
  stored (1, 3, 2). The genealogy is: 2 and 3 are parents of 1, and 2 is a parent of 3. Lemma 5.1(c) then gives
  v12 = i v21 and v13 = i v31 as before, and **v23 = -i v32 (the only change)**. Q2 becomes (3; 2, ...).
  - Def. 7.1 / e.leftdecomp placements and the double decomposition never use v23. So all 18 + 12 piece placements
    are the same linear forms in both orientations (VAL --mirror: 2,384/2,384 real placements, 0 failures).
- *The graph.* (Corrected M63, R20 referee_21 sec. 1.3.) G_m = (φ, M)(G): φ relabels slots 2<->3 and the R index
  t -> (1,0,3,2), signs kept, on the 18 labelled figure tiles; on the quotient graph the face/edge offsets in the
  stored basis (v01, v02) transform by **M(a, b) = (b - a, b)** (det -1), the map κ induces on L. The earlier
  wording "G_m = φ(G)" with offsets kept is **false** for 8 of the 12 faces (R20 `r21_faces.py`: offsets kept are
  right on 1,680 of 5,040 mirror rows). (φ, M) is an isomorphism of periodic graphs, so P3 (torus triangulation,
  lift checks) and P.periodic (area identity, order-free) transfer. **Warning:** in mirror rows of
  `annals_rho.FACES`-derived tables, the "@(a,b)" strings are labels, not offsets; any consumer that reads them as
  offsets must apply M. L23's own scripts (`annals_rho.py`, `annals_succ.py` and the ef4 scripts) take positions from
  the relabelled source triples and use the face strings as labels only, so no committed result changes. The same
  sentence in referee_17 sec. 1.2 (R16's text) is wrong in the same way.
- *P1, P2 under the mirror genealogy [proved, exact, POLY degree 1 in v21, v32].*
  - P1m: all 18 relabelled Claim 7.5 triangles are exact T3/T4/T5 instances for Q1 = (1; 2, 3, 4) or Q2 = (3; 2).
  - P2m: all 6 relabelled C2/C3 triples are exact T4 instances for Q2 = (3; 2).
  - Control: without φ, 4/18 triangles fail. So φ is the relabelling the identities force, not a fit to data.
- *P4.* The source table maps under φ. [cert to 600]: 2,520/2,520 unique vertices, and 12 distinct rho on every
  circle.
- *Remaining inputs.*
  - Claim 7.9 (5.4) and the L+ argument (5.5) are stated with labels. As far as I can see, their proofs use T1 for
    Q1 and the Q4/S4 identity, both independent of v23, so they should transfer under φ.
    - **Not yet re-checked line by line under the flipped genealogy.** Their mirror-circle conclusions are covered
      only by the [cert] rho/matcher runs. Open item; referee note.
  - 6.1-EDGE (11.8-11.9) is generic in G.
  - So 11.10 applies verbatim to G_m: **T6 holds at mirror circles, with the statement's labels relabelled by
    φ** (e.g. foot(T_1^+) n foot(T_3^+) ⊆ foot(Q_3^+) n foot(T_3^+)).
  - **(G3), M38.** This relabelling is *necessary*, not a convenience. Read literally in a mirror circle's own labels,
    where the hypothesis c1 >= c2 > 1 holds, T6's first clause FAILS on 176/176 mirror circles (R16
    `r17_t6lit.py 600`): T1^+ meets T3^+, which is not drawn adjacent. The second clause holds only vacuously.
    Every downstream user of T6, G or ρ at a mirror circle must apply the φ-image (USES sec. 5).
- Uniqueness of φ among the 288 slot/sign/R-index relabellings is [cert] (12 single-vertex faces). Overall it is
  unique only up to σ (σ∘φ also works; R16). Uniqueness is not needed
  for the proof.

**(b) One unit parent (c_3 = 1, c_0 > 4).**
- *Which statement was uncovered.* It was P4 (and the P3/P4-based runs of 11.5-11.10), not the successor itself.
  `generic()` excluded these circles from the face table, so the matcher had no G(Q) to match against. The 768
  "unit-parent Q" rows of `annals_succ_600.log` are all of this kind.
- *Symbolic side.*
  - P1/P2 are identities in v21, v32 and do not see c_3, so they hold here [proved].
  - Claim 7.5's exception (all three tiles unit squares) is vacuous, since c_1 > c_2 >= 4.
  - Q2 = (C2; C3, C5, C6) then has a unit parent. When Q2 is Ford/Diamond the step is terminal (sec. 4 / P7).
- *[cert to 600, both orientations]:*
  - VAL 2,440 + 2,440 real placements, 0 failures;
  - P4: 2,520 + 2,520 unique vertices, 12 distinct rho on every circle;
  - matcher (`--unit`): 10,080 rows over 840 circles. 5,976 match uniquely and one-to-one (2,988 per orientation),
    4,104 are Ford/Diamond terminal, and 0 are ambiguous, unmatched or non-bijective. The junction self-test
    passes 420/420 per face and orientation, and overlap canonicity holds 420/420.
- *Status:* T6 at one-unit-parent circles [proved, same footing as 11.10]. The only circle-dependent input of
  11.10 is P4's face table, which is label-identical here [cert to 600]. No separate clause is needed.

**Net scope of T6 after M34:** every circle in Annals' scope (both orientations, at most one unit parent),
[proved] inside the joint induction, modulo the Ford/Diamond base and the open re-check of 5.4/5.5 under the
mirror genealogy (cert meanwhile). Mirror circles use the relabelled statement.

### 11.12 M35: Claim 7.9 ordering (R14 referee_16, main finding) and the PASS-WITH-FIX items
**The finding is correct.**
- 6.1's hypotheses for the tilde tiling come from Claim 7.9 (Annals l.1666-1672): P.ints, and keeping the rho's and
  paths in the tilde footprints at T~1^±.
- My proof of 7.9 (5.4, step (iii)(b)) used T1 for C0 ("γ ⊂ int I(T0)"), and T1(C0) is a conclusion of 6.1 at the
  same level. So 11.10's "7.9 (5.4) proved" was out of order.

**Repair, route (i): 7.9 from the induction hypothesis plus one local statement (R) [the reduction is proved].**
Notation: U = T1^+ ∪ T1^-; T4 = Q4^- = S4^+; T~1^+ = T1^+ \ T4 and T~1^- = T1^- \ T4; σ is the point reflection
about p = cent(T4).

> (R) Some square b+ ∈ T~1^+ and some square b- ∈ T~1^- share an edge e that has an endpoint on ∂T4.

*Claim 7.9 (vertex form, hence edge form) follows from the induction hypothesis and (R).* Proof:
1. Induction-hypothesis inputs, all for smaller circles:
   - |T1^±| are closed discs (T1 for C1);
   - T~1^± are tiles, i.e. dual-connected (T1 for Q1: "T0 \ T_i^± is a tile");
   - |T4| is a closed disc containing p (T1 and T2 for C4, with Brouwer as in M33);
   - σ maps T1^+ to T1^- and fixes T4 (T2 for C1, plus the Def. 7.1 offsets). This needs **Q4^- = S4^+ (5.2,
     proved)**: cent(T4) = cent(T1^+) - w4 = cent(T1^-) + w4, so p = cent(T4) is the midpoint of cent(T1^±), i.e.
     cent(T0). (Input listed per R16, referee_17 sec. 3.)
2. The curve γ. Take a dual path β in T~1^- from b- to σ(b+). Then
   α = b+ →(across e)→ b- →β→ σ(b+), and γ = α·σ(α) is a closed curve.
   - γ runs through interiors of S-squares and midpoints of S-S edges, where S = T~1^+ ∪ T~1^-. So γ misses |T4|
     (an S-S edge midpoint lies in no closed T4 square) and misses p.
   - γ is σ-invariant, so its winding about p is odd. |T4| is connected and contains p, so the winding is odd about
     the centre of every square of T4.
3. γ splits as γ = B·A.
   - B ⊂ |T1^-| runs from m(e) to m(σe): across e, then along β, ending at σ(b+) ∈ T~1^-.
   - A = σ(B) ⊂ |T1^+| runs from m(σe) back to m(e).
   - m(e) and m(σe) are joined inside |T1^+| ∩ |T1^-| by a path C: along e to its endpoint v ∈ ∂T4, through |T4| to
     σ(v), then along σe. Here e ⊂ |b+| ∩ |b-|, and |T4| lies in both discs.
4. Let x be any point outside |T1^+| ∪ |T1^-|. Each disc is simply connected and avoids x, so B ≃ C rel endpoints
   in |T1^-| and A ≃ C^-1 rel endpoints in |T1^+|. Hence γ ≃ C·C^-1 in R² \ {x}, and the winding about x is 0.
5. Conclusion. Let s ∉ U share a vertex, or an edge, with a square t ∈ T4.
   - The segment from centre(t) to centre(s) runs through int t, int s, and possibly their common vertex or edge.
     None of these is on γ: the common edge is a T4-to-outside edge, not an S-S edge.
   - So the winding about centre(s) equals the winding about centre(t), which is odd. Step 4 says it is 0.
     Contradiction.
   - No T1(C0), no 6.1 at this level, and no step (ii) of 5.4 is used.

**(R): status.**
- (R) follows from either triple (Q2^+, S3^-, S4^+) or (Q3^+, S2^-, S4^+) being a touching triple:
  - Q2^+ ⊂ T~1^+ and S3^- ⊂ T~1^-, since in a touching triple there is no common square with S4^+ = T4;
  - the path Q2^+ ∩ S3^- ends at the triple point, which lies on ∂S4^+;
  - so its last edge is an edge e as in (R) (EDGE).
- [cert to 600] `annals_79.py 600`, log `annals_79_600.log`: both triples are touching triples, and (R) holds on all
  732 circles with c4 > 0. That is 366 per orientation, at most one unit parent. There are 0 failures. The 108 with
  no Q4 (c4 = 0) have an empty Claim 7.9.
- **[proved, exact, POLY degree 1 in v21, v32] (M37): (R) holds in all six tangency orders** (`annals_79.py`,
  SYM lines of the log).
  - Genealogy among C2, C3, C4: in a tangent pair, the child has the larger curvature (Annals l.840). With c2 > c3 (Annals
    orientation) there are three cases, c4 > c2 > c3, c2 > c4 > c3 and c2 > c3 > c4, and three more in the mirror
    orientation. These are Annals' six tangency orders. All occur. Among the 732 circles with c4 > 0 at
    c <= 600, per orientation: c2>c3>c4 78 (+14 ties c3 = c4 = 1), c2>c4>c3 94, c4>c2>c3 180 (mirror: the same
    counts with 2 and 3 swapped). No order admits neither triple: SYM gives both triples in every order.
  - Reverse vectors come from Lemma 5.1(c), v(child, parent) = i v(parent, child). The known vectors are
    v(C2,C4) = v21 + i v32 and v(C4,C3) = v13 - i v32 (inverse step, VAL) and v(C3,C2) = v32.
  - In every case, both (Q2+, S3-, S4+) and (Q3+, S2-, S4+) are EXACT T5 instances, up to the rotation i^s from T2.
    The quadruple is the one whose child is the youngest Y of C2, C3, C4: C4 if c4 > c2, c3, otherwise the younger
    of C2 and C3. Its other two circles are its parents.
  - **Rotation pair (M42, referee_17 FIX).** T5 (l.1475) is stated for (i, j, k) a rotation of the centre
    quadruple's clockwise order. By the successor rule (l.847), Y's parent order is Q1's (C4, C2, C3) with Y's third
    parent in Y's slot. So the pair (i, j) must be:
    - (C2, C3) for Y = C4;
    - (C3, C4) for Y = C2;
    - (C4, C2) for Y = C3.
    `annals_79.py` now accepts only that ordered pair. All 12 hits are unchanged (log `annals_79_rot_600.log`; the
    M37 log `annals_79_600.log` is kept beside it). R16's independent `r17_R_t5.py` finds 1,464/1,464 rotation-pair
    instances on the real tiles, and its opposite-sense mutant fails 1,464/1,464.
  - That quadruple's child has curvature < c0, so its T5 is in the induction hypothesis, or in the Ford/Diamond base.
    **The base is used directly** (M42, counted by `annals_79.py`): the centre quadruple is Ford/Diamond in 98 circles
    per orientation at c <= 600, i.e. 196 of the 732 triples per orientation.
  - Ties occur only as c3 = c4 = 1 (Diamond Q1; 24 per orientation to 1500). The instance there is centred at C2
    and uses only C2's relations to C3 and C4, so it is covered.
  - Correction of M35: the "mixed child/parent flips" reported there were an artefact. That run built reverse
    vectors by negation instead of by 5.1(c).
- **So Claim 7.9 is [proved] from the induction hypothesis alone** (11.12 reduction + (R)). This removes the
  ordering problem in referee_16's main finding.
  - The reduction is refereed: PASS, no new circularity (R16, referee_17 sec. 3).
  - The six-order proof of (R): PASS (R16, referee_17 secs. 7-8), with the rotation-pair FIX applied above.
  - **Induction statement (referee_17 sec. 8.3).** The proof is a strong induction on the curvature c0 of the child.
    - At level c0, Claim 7.9 via (R) uses Lemma 7.3 for: C1 (T1, T2); C4 (T1, T2); Q1, whose child is C1 (T1); the
      youngest Y of C2, C3, C4 (T5, T2); and Y's two named parents (T2).
    - Every one of these has child curvature < c0, since c4, c2, c3 < c1 < c0. Each was proved at its own level by
      the same scheme: (R) and 7.9 there, then 6.1, then T1-T6.
    - The base is Lemma 7.3 at Ford/Diamond quadruples, plus unit and degenerate tiles. Its proof does not use (R).
      (M63, R20 referee_21 sec. 2.4: the base also contains **ROOT4**, the two c0 = 4 roots (two units and a line),
      which occur as the youngest quadruple when c2 = 4. 11.14/11.16 (c > 4) and 11.15 (k >= 2) do not cover them;
      T3-T5 there are a finite exact check, R20 `analysis/referee_21/r21_root4.py` (EDGE sense, every pair and
      rotation, 72/72; mutant fails), also [cert] by `annals_tiles73.py` at c = 4.)
    - So the dependency graph is well-founded.
- Route (ii), the finite identity check R14 suggested, was tried and **fails as an identity check**.
  - The G(Q1)-neighbours of Q4^- at nonzero offset are only partially inside T1^-, with contacts of 2 to 16
    vertices at c <= 300 and growing.
  - So there is no bounded pattern, and no finiteness argument of the AFF kind is available for that form.
  - The (R) route above replaces it: (R) is a single local statement at one triple point.

**Effect on T6 (M37, wording M42).** T6 (and T1, T2 at C0) is [proved] inside the joint induction, by the strong
induction on c0 stated above, **modulo the Ford/Diamond base only**.
- The base is **not in Annals** (R16, referee_17 sec. 9): sec. 4 proves only odometer statements, while l.1520
  attributes Lemma 7.3 at Ford/Diamond to it.
- Status of the base: [cert to 1500], and the symbolic tables are in progress. Ford T1-T5 and Thm 7.4 are done
  (11.14, M40); Ford T6 (EDGE sense) is done (M41); Diamond and the frame equivariance are still open.
- Ordering check of M33 (T1 for i = 1, and T2):
  - both use 6.1's conclusions at level C0 (tilde disjointness; meeting pairs = E-pairs for RING), so they inherit
    whatever 6.1 rests on (now: the Ford/Diamond base only);
  - they introduce **no new ordering hazard**: they are drawn after 6.1, and before 6.1 they use only the parents' T2
    and the Def. 7.1 offsets.

**R14's item 6 (M36): the L+ / overlap faces, Claim 7.9 and 5.4/5.5, re-read in φ labels.** ("σ labels" in M36 meant
the relabelling φ. σ is reserved for T0's central symmetry.)
- **First proof (R16, referee_17 sec. 2.4).** κ carries the whole labelled configuration (T, R, Q, S, with
  Q4^- = S4^+) to the conjugate Annals-order circle, which has the same c0. So 7.9, L+, T1, T2 and T6 at a mirror
  circle are the κ-images of the Annals-order statements.
- The direct re-read below is a second proof.
- φ: slots 2<->3, R index t -> (1,0,3,2), signs kept. In stored labels the mirror genealogy changes only
  v23 = -i v32 (11.11(a)).
- **11.12's reduction (7.9 ⇐ IH + (R)) is label-free.** Each input is checked here:
  - T1/T2 for C1 and C4, and T1 for Q1 ("T_{C1} \ T_4^± is a tile"): these name C1 and C4 only, and φ fixes both
    (C1 is stored slot 1, the largest parent in both orientations; "4" is the parent of C1 outside q's parents).
  - σ(T1^+) = T1^-: uses cent(T1^±) = cent(T0) ± w_1 with w_1 = (v32 - i v32)/2. This is a Def. 7.1 form, the same
    in both orientations (VAL --mirror).
  - Q4^- = S4^+: the Q4S4 identity uses the inverse-step vectors u21, u32, u13, never v23, and VAL --mirror confirms
    the placements.
  - The winding argument itself is pure topology.
- **(R) in σ labels.** φ maps the two triples onto each other: (Q2+, S3-, S4+) <-> (Q3+, S2-, S4+). So "(R) follows
  from either triple" is φ-invariant.
  - [cert] `annals_79.py` applies mren on mirror circles: 366/366 there, both triples touching, (R) holds.
  - The symbolic T5-pattern test uses v(C2,C4), v(C4,C3) and v(C3,C2), and leaves the child/parent flips free. So
    it does not see v23, and the mixed-flip finding is the same in both orientations.
- **5.5 / L+ (R14's version, independent of 7.9).** It uses only T1 for Q1 (T~1^+ is a disc) and the two triple
  points (Q2+, S3-, S4+), (Q3+, S2-, S4+), which φ swaps. The overlap-face path
  (S3- ∩ Q2+) ∪ V(L+) ∪ (Q3+ ∩ S2-) maps to itself under φ, with its two end pieces exchanged. So it is label-free
  up to φ.
- **5.4 (the T1(C0)-based proof).** It is still valid *after* 6.1, for T6's own use (R14: that use is fine), and is
  label-free: T0, T1^±, T_j^± for j = 2, 3, in which φ just permutes j.
- **Conclusion.** No step of 7.9 / (R) / L+ / the overlap faces depends on the orientation, except through φ's
  renaming. In σ labels, item 6 is [proved] to the same extent as in Annals labels ((R) proved for the mirror orders too,
  M37).
- (R)'s six-tangency-order tie is done in M37 (SYM; mirror orders included).

**R14's PASS-WITH-FIX items, done.**
- P3 (11.7): `annals_77graph.py` now checks the lift. (S) simplicial: no loops, 18 distinct edge orbits. (C)
  connected: the copies of T1+ reached generate Z² (index 1). (O) orientable: a coherent orientation of the 12 face
  orbits exists. With χ = 0, the lift is a simplicial triangulation of the plane, hence 3-connected. Log rerun; the
  earlier lines are unchanged.
- 6.1-EDGE (2) (11.9): the opposite-cyclic-order fact is stated, and the maximum now ranges over all pairs with
  disconnected intersection, with the reason {T2, T3} qualifies.

### 11.13 M38: can the Ford/Diamond base of T6 be a finite symbolic table? (assessment, no new proof)
This is the last cited input of T6: Lemma 7.3 T1-T6 at Ford and Diamond quadruples (sec. 4), currently [cert to
1500, `annals_tiles73.py`]. **Assessment: yes, provable, by methods already used here. Not done.**
- **Ford (one parent a line, other parents q1 > q2 >= 1, q = q1 + q2).**
  - LAYOUT (10.14) makes the tile the q x q square, with four axis-parallel blocks given by linear inequalities in
    (q1, q2). LATTICE gives Λ = <(q,0), (q2,q)>.
  - Every T1-T6 statement is a statement about intersections of translated rectangles: disjointness, shared
    boundary paths, three-way corner points, footprint inclusions. Their corners are linear forms in (q1, q2).
  - So each statement is decided by the sign pattern of finitely many linear forms. The parameter cone
    q1 > q2 >= 2 splits into finitely many cells (polyhedral; Presburger arithmetic). A finite symbolic table per
    cell proves it for all q, in the same style as P7 (11.4, the q2 = 1 Ford-unit chains, already [proved]) and
    the Ford seam lemma (10.14).
  - Estimated size: about 12 rectangles, all pairs and triples, and a handful of cells.
- **Diamond (two unit parents; chain index k).** The tiles are affine in k. 10.12 already proves Lemma 9.6 at
  Diamonds for all k by pigeonhole on T+1 values plus exact block separation. T1-T6 are the same kind of
  statement (finite unions of affine blocks), so the same AFF argument applies.
- **c0 = 4 and the roots:** finite, already [cert], and can be [proved] by enumeration.
- **LAYOUT (corrected M42, per R16 referee_17 sec. 9.4).** Earlier text called this a residual cited input. For
  Ford it is largely discharged already.
  - REPORT 9.6 proves, symbolically and by induction on q, that the sec. 4 subtiles are the Def. 9.3 pieces:
    E_1 = T_1^+, E_2 = T_1^-, E_3 = T_2^+, E_4 = T_2^-, positions and slopes.
  - The E_i are the four rectangles of sec. 4, which cover [0,q)². That is exactly the LAYOUT block table, in
    sec. 4's frame.
  - What LAYOUT still needs beyond 9.6:
    - (i) the other orientations, i.e. the D4 frame classes (10.14's four classes; ε = ±1 in 11.14). 9.6 covers
      them only by "the sec. 5 symmetries [cert]". This is the same equivariance R16 proved for conjugation
      ((G1)/(G2), referee_17 sec. 2.1); the rotation and shift symmetries still need it written;
    - (ii) the double-decomposition identification of 11.14 (M41), which is 9.6 applied to C1, i.e. at level q1.
  - Diamond: 9.7 proves the piece structure symbolically in k.
  - So "LAYOUT" reduces to the frame-equivariance item (i).
  - **Update M45 (R16 referee_17 sec. 10): LAYOUT for Ford is [proved], not cited.**
    - Proof: 9.6 (`annals_fordid_sym.py`, rerun IDENTICAL by R16), plus induction on q (the parent tiles are
      q_i-squares, and the E_i cover [0,q)²), plus frame equivariance (11.16 FE: rotation is linear; conjugation as
      in referee_17 sec. 2).
    - Ford: nothing remains of (i), beyond the referee of 9.6 and of 11.16.
    - Diamond: both chains are handled directly in 11.15's real frames, so no frame map is needed. 9.7 gives the
      piece structure in each chain. Nothing remains beyond the referee of 9.7.
- Recommendation: Ford table first (it also feeds 9.6/(DF)), then Diamond via 10.12's harness, then LAYOUT.

### 11.14 M40: Ford base of Lemma 7.3, T1-T5 and Thm 7.4, as a finite table over ratio cells (`annals_fordbase.py 1500`, log `annals_fordbase_1500.log`)
**Setting (canonical Ford frame).**
- Annals' labels: 1 = the q1-circle, 2 = the q2-circle, 3 = the line; q1 > q2 >= 1, q = q1 + q2.
- F = [0,q)²; T1+ = [q2,q) x [0,q1), T1- = [0,q1) x [q2,q), T2- = [0,q2)², T2+ = [q1,q)². T3± are the points (0,q2) and
  (q,q1), which are the seam ends E2 and E4 of 10.14.
- v10 = (-q1, q), v20 = (-q2, -q), v30 = (q, 0), and v_0i = i v_i0. Parent tiles are q_i x q_i squares.
- Solving Lemma 5.1 gives v21 = -i q1 - q2, v32 = q2, v13 = i q1. That PIECES = the Def. 7.1 decomposition is REPORT
  9.6 (E_i = T_i^±, `annals_fordid_sym.py`) together with 11.16 FE for the frame. (M45 correction: an earlier sentence
  claimed "a sympy derivation in the script"; there is none.)
- This is the frame of a VAL map of sign η = -1. A map of sign η = +1 is its composition with the central symmetry
  σ: v -> -v and T_i^± -> T_i^∓. (M57, R19 referee_20 sec. 3.6: η is a frame choice, **not a class of circles**:
  -1 is in D4, so every circle has an η = -1 map. Earlier text called this sign ε and spoke of an "ε = +1 class";
  η is not referee_17's VEC lineage sign ε of (S2)-(S4).)

**VAL [cert to 1500].** Every real Ford circle with 4 < c <= 1500 maps, by a D4 frame map that also matches the
lattice, onto the symbolic model, with F, all labelled pieces and all v_i0 matching. That is 896 circles, 0 failures
(M57: 448 first matched at η = -1, 448 at η = +1, 0 rejected maps; before M57 a double σ in the η = +1 branch of
`canpiece` rejected 448 valid η = +1 maps and all 896 ended at η = -1, R19 referee_20 sec. 3.6. Harmless: VAL is an
existence check and the bug only rejected).
All 1,648 parent tiles are q_i-squares.

**Frame types (M45, R16 referee_17 sec. 10, FIX 1).**
- Half the Ford circles reach the canonical frame only by an *orientation-reversing* D4 map. For those,
  lin(i v) = -i lin(v), so every v_0i-derived object lands at the conjugate position: the R tiles and the T4/T5
  placements.
- The table is therefore run in both frame types realised by the data. Only two occur: (det +1, Annals labels
  clockwise in stored order) and (det -1, mirror labels), 448 circles each.
  - In the reversed type: v_0i = -i v_i0, and the stored rotations read in Annals roles are (1,3,2), (3,2,1),
    (2,1,3).
  - **Link to 11.16's four classes.** The two clockwise classes of 11.16 (L = (1,0): g_C = i z; L = (-1,0): g_C = -z)
    are rotations, so they are frame type det +1. The two mirror classes (g_C = -i conj z, conj z) are reflections,
    so they are frame type det -1. The sign η of the VAL map absorbs the remaining rotation by ±1, ±i.
- VAL now also checks that the real R tiles and T4/T5 placements, mapped to the canonical frame, equal the
  symbolic ones of their frame type: 448 + 448, 0 failures.
- In the reversed type, T6 is checked in the φ-transported labels (R index (1,0,3,2); the roles are fixed by
  size). That T6 read *literally* in mirror labels fails is recorded as a check in every cell ((G3), referee_17
  sec. 2.3).

**Method [proved, modulo the cell enumeration being exact, which it is: exact rational arithmetic].**
- (INV) Every coordinate of every rectangle and point used is a *homogeneous* linear form in (q1, q2).
  - The checked properties are: disc; EDGE-touching (the common footprint graph is a simple path with >= 2
    vertices; a degenerate point touches iff it is a boundary vertex); unique triple point; vertex-disjointness.
  - All of these are topological properties of finite unions of axis-parallel rectangles. They are preserved by a
    strictly increasing PL map of each axis, so they depend only on the order type of the x-forms and the y-forms.
  - That order type depends only on r = q1/q2.
- (CELLS) Two forms of the same axis coincide only at finitely many ratios. The script computes them exactly from
  all pairs (56 x-forms, 16 y-forms at HEAD; 56 and 14 without the 12 Q/S objects, which add only the y-forms 2q2
  and q1 - q2 and no x-form; M57, R19 referee_20 sec. 3.4, correcting a stale "12 y-forms"): r ∈ {3/2, 2, 3, 4, 5},
  with or without Q/S.
  - That gives 11 cells: 5 breakpoints, 5 open intervals, and r > 5. Each is evaluated at one integer point.
  - Ford-unit circles (q2 = 1) are included, since their ratio r = q1 lies in some cell.
- **Results (M45: both frame types): all 11 cells pass every claimed check, in each frame type:**
  - T1: F is a disc, and F \ T_i^± is a disc EDGE-touching T_i^±, for i = 1, 2. Line-slot T1 is trivial: F minus a
    point is F, and the point lies on ∂F.
  - T3: all 3 rotations of the frame type;
  - T4: i = 1, 2, 3, the line included as a point;
  - T5: the 3 rotation pairs (i, j);
  - T74: the 6 neighbours touch F, and all other translates with coefficients in [-3,3]² are vertex-disjoint.
- **Control:** T5 at the 3 non-rotation pairs fails in every cell. Lemma 7.3 does not claim those, since (i,j,k) is
  a rotation. This is recorded in the log.
- **By hand, not by cells:**
  - |F| = q² **[proved by hand, not certified]** (F = [0,q)²), and T2 (F is a square, so it is 90-degree symmetric). Neither area nor rotation is order-type
    invariant, so the cell argument is not used for them; the script's concrete checks of both are corroboration
    only.
  - Thm 7.4's tiling: F ∩ (F + a(q,0) + b(q2,q)) ≠ ∅ forces |bq| < q, so b = 0, then |aq| < q, so a = 0. And
    |F| = det Λ.
  - Translates with a coefficient outside [-3,3] are disjoint by the same gaps.

**Status.**
- T1-T5 and Thm 7.4 at Ford quadruples are [proved] given LAYOUT + LATTICE and the v_i0 identification. Those three
  are [proved] (M45): LAYOUT by 9.6 + induction + 11.16; LATTICE and v_i0 by 11.16 CL. All are [cert to 1500] (VAL).
  Referee status: REPORT 11.17.
- **T6 at Ford (M41, q2 >= 2, the same script and log).**
  - Double decomposition, fitted from the real tiles. One formula covers both cases 2q2 > q1 and 2q2 < q1:
    - Q2+ = [q1,q) x [q1-q2,q1), Q2- = [q2,2q2) x [0,q2);
    - Q4+ = [2q2,q) x [0,q1-q2), Q4- = S4+ = [q2,q1)²;
    - S2+ = [q1-q2,q1) x [q1,q), S2- = [0,q2) x [q2,2q2);
    - S4- = [0,q1-q2) x [2q2,q);
    - line points Q3+ = (q2,q2), Q3- = (q,q1-q2), S3+ = (0,2q2), S3- = (q1,q1).
  - Q4± overlap exactly when q1 > 2q2 (C4 youngest), as in 5.2 (hand proof: Q4+ ∩ Q4- = [2q2,q1) x [q2,q1-q2),
    R19 referee_20 sec. 3.3).
  - **The formula, with labels, is [proved] for all q and all four classes**: R19's DD (referee_20 sec. 3.2,
    `r20_fe_signed.py`), symbolically from Def. 7.1 at C1 plus FE, 24 cases, both q1 > 2q2 and q1 < 2q2 (M57).
    VAL [cert to 1500] corroborates: 9,024/9,024 = 12 x 752 pieces match the real tiles under the accepted maps (the
    log counter counts only those since M57; it read 13,536 before, including maps later rejected).
  - Checked in every cell, in canonical labels AND σ-labels (an extra reading; σ is a symmetry of the model):
    - first clause in the EDGE/square sense (a piece T_i^± shares an edge or a square only with figure-adjacent tiles):
      PASS;
    - (b) foot(T1+) ∩ foot(T2+) ⊆ foot(Q2+) ∩ foot(T2+): PASS;
    - (c) foot(T1+) ∩ foot(T1-) ⊆ (Q2+ ∩ S3-) ∪ Q4- ∪ (Q3+ ∩ S2-): PASS.
  - **(b), (c) are proved by hand, not by the cells (M57, R19 referee_20 sec. 3.5, FIX 5).** They are inclusions of
    lattice-vertex sets, and lattice-point inclusion is not in general order-type invariant ([0,2] x {0} contains the
    lattice point (1,0); its order-equivalent [0,1] x {0} has none). So INV does not cover them, and the cell table
    is corroboration only. For all q:
    - (b) [proved]: closed T1+ = [q2,q] x [0,q1] and closed T2+ = [q1,q]² meet in the segment [q1,q] x {q1}, which is
      the top edge of closed Q2+ = [q1,q] x [q1-q2,q1] and lies in T2+. So foot(T1+) ∩ foot(T2+) ⊆ foot(Q2+) ∩ foot(T2+).
    - (c) [proved]: T1+ ∩ T1- = ([q2,q] ∩ [0,q1]) x ([0,q1] ∩ [q2,q]) = [q2,q1]², the closed Q4-. So
      foot(T1+) ∩ foot(T1-) = foot(Q4-), and the other two terms of (c) are not needed at Ford.
    - In σ-labels both are the σ-images. In the mirror frame type the T, Q, S objects are the same canonical sets (φ
      moves only R indices), so the same proof applies.
  - **ERRATUM to Annals Lemma 7.3 (T6, l.1478), M47, confirmed by R16 on real data (referee_17 sec. 11.3).** T6 as
    printed uses "intersects" in the footprint (vertex) sense (l.1083). Its hypothesis c1 >= c2 > 1 covers the Ford
    circles with q2 >= 2 in normalised labels, and there T6's first clause is **false**. It fails at exactly four
    corners: T1+/R22, T1-/R20, T2+/R13, T2-/R11, each a single common vertex, 376/376 per frame class to 1500.
    - The EDGE/square sense holds, and it is the sense every consumer uses. R16's consumer audit (sec. 11.3 (a))
      covers USES row 8, L24 LAP, REPORT 10.13/9.6, 11.12/P1/P2/(R) and L21 JC.md.
    - Audit still in progress (R16): L25 CHAINS/(DF) and the 9.10/10.3 texts.
  - **Negative, a checked fact:** T6's first clause in the VERTEX (footprint) sense is **FALSE at every Ford circle**.
    - The non-adjacent vertex contacts are exactly 4 single-vertex corners: T1+/R22, T1-/R20, T2+/R13, T2-/R11. That
      is 1 common vertex, no common edge and no common square, in all 11 cells and both labellings.
    - Four Ford pieces meet at a lattice vertex, which cannot happen in a generic tilde tiling (R16's "no vertex in 4
      tiles").
    - This matches the earlier Ford corner contacts (11.4, NOREL; USES row 15 "corner contacts irrelevant").
    - Consumers of T6 at Ford/Ford-adjacent quadruples must use the EDGE sense. The generic 6.1-EDGE argument is not
      affected: it applies 6.1 only at generic C0. At Ford Q1/Q2 the induction hypothesis uses T1-T5 (P1/P2, 11.12),
      not T6's vertex clause.
- **Status after M41.** At Ford quadruples, T1-T5, Thm 7.4 and T6 (EDGE sense; (b), (c)) are [proved] given LAYOUT +
  LATTICE + the v_i0 and double-decomposition identifications.
- **Status (M57, after R19 referee_20).** LAYOUT, LATTICE, the v_i0 identification, the signed piece labels, the
  R/T4/T5 placements in both frame types, and the double decomposition are all **[proved] for all q**: 11.16 CL (with
  R19's proof of its premise) for LATTICE/v_i0; R19's SEQ (signed pieces, 12 cases, all four classes) and RT (R tiles
  and T4/T5 placements equal `objects()` of the frame type, 12 cases) for LAYOUT and the placements; R19's DD (24
  cases) for the double decomposition. These rest on Def. 7.1 / Lemma 5.1 [cited], the successor rule of
  `annals_odo.enumerate_quads` [cited, Annals sec. 5.3], and the exact base (the four q = 3 circles). So T1-T5,
  Thm 7.4 and T6 (EDGE sense; (b), (c) by hand) at Ford are [proved]. VAL to 1500 is corroboration.
  Refereed: R16 (referee_17, PASS WITH FIX, T6 erratum) and R19 (referee_20, PASS WITH FIX, fixes applied M57).
- **Not yet done (as of M41; both later done):** the Diamond base (done, 11.15); LAYOUT and the double-decomposition
  identification (done: 11.16 and R19's SEQ/RT/DD, M57).

### 11.15 M43: Diamond base of Lemma 7.3 (T1-T5, Thm 7.4) for all k, via a stretching lemma (`annals_diamondbase.py 1500`, log `annals_diamondbase_1500.log`)
**Scope.** Diamond circles D_k: c = 2k(k+1), k >= 2, in two chains. Their parents are D_{k-1} and the two unit circles.
T6 is not claimed: its hypothesis c1 >= c2 > 1 fails, since two parents are units. So the table covers T1-T5 and
Thm 7.4.

**Rotated coordinates.** A unit square with lower-left corner (x, y) has centre coordinates (U, W) = (x+y+1, x-y). A
lattice vertex (x, y) has (U, W) = (x+y, x-y).
- Square centres are the lattice points with U - W odd; vertices are those with U - W even.
- Two squares share an edge iff their centres differ by (±1, ±1). A square's 4 vertices are its centre ± (1, 0) and
  ± (0, 1).
- A *discrete rectangle* is R = {(U, W) : U0 <= U <= U1, W0 <= W <= W1, U - W odd}, viewed as a set of squares.
- A unit square is one; an L1-ball of squares about a lattice vertex is one (|dx| + |dy| <= m iff max(|U'|, |W'|) <= m
  in centred coordinates).

**MODEL + VAL [cert to 1500; affine for all k by 10.12 AFF].** In both chains, every object is built from the real data:
- T0;
- its six pieces;
- T0 ± v_i0;
- the T4/T5 placements of the parent tiles, at the Lemma 7.3 centroids;
- the lattice translates with coefficients in [-3,3]².
That is 67 objects. Each is exactly a discrete rectangle, with all four bounds affine in k (fitted at k = 2, 3 and
verified at all k = 2..26 in each chain).
- For all k, affinity follows from 10.12's AFF (v_i0 affine in k, proved by the forest step) and the linear
  placement rules.
- The shapes follow from 10.12's SHAPE (units: one square; D_m: L1-ball about a vertex, proved by 9.7).

**Critical values.** For each axis, the critical values are the forms U0 and U1 + 1 of every object (W0 and W1 + 1
for W). A *gap* is the difference of two consecutive critical values.

**Lemma S (stretching).** Let a configuration of finitely many discrete rectangles have consecutive critical
U-values c < c' with c' - c >= 4. Put a = c + 2. Shift every bound that exceeds a (U0 > a, or U1 + 1 > a) by +2. Then
each of the following predicates has the same value before and after:
- (a) a union or difference of the objects is a disc;
- (b) EDGE-touching: no common square, and the common footprint graph is a simple path with >= 2 vertices;
- (c) a triple has exactly one common footprint vertex;
- (d) two objects are vertex-disjoint;
- (e) the set of common edges of two objects is empty or not.
The same holds for W.

*Proof.*
- Let Σ = {c+1 <= U <= c'-1}, the open slab between the two critical values. By construction no object bound lies in
  it, so each object's squares in Σ form a set {U ∈ Σ} x (a fixed W-set with the parity condition). That set is
  invariant under U -> U + 2, which preserves U - W parity.
- The stretch inserts the two columns U = a+1, a+2 (a square column and a vertex column) and maps the configuration
  for U <= a identically and for U > a by U -> U + 2.
- Consider any structure the predicates use: square sets, footprint vertices and edges, the square graph, and the
  common-footprint graph of two objects. Restricted to Σ, each is a product of the U-interval with a fixed W-pattern,
  periodic of period 2 in U.
- So the stretch replaces the U-interval [c+1, c'-1] by [c+1, c'+1], i.e. it lengthens a product strip by one
  period, and is the identity on the rest.
- On the plane region this is realised by a homeomorphism: affine along U inside a neighbourhood of Σ, identity
  left of it, translation right of it. It maps squares, edges and vertices of each object onto those of its image
  (each period goes to two periods). Hence:
  - (a) "disc" is preserved: the union region is mapped homeomorphically.
  - (b) A common footprint graph meets Σ in a product of paths in U with a fixed set in W. Lengthening every U-path
    by two vertices preserves being a simple path, the vertex count >= 2, and "no common square".
  - (c) and (d): **corrected M47, per R16 referee_17 sec. 11.2.** The earlier sentence ("a common vertex inside Σ
    belongs to a U-invariant common set") was false at column c'-1: an object with U0 = c' contributes footprint
    vertices there. Correct argument (it is where gap >= 4 is used):
    - The square patterns are products (U-interval x fixed W-set) on old columns c+1 .. c'-1. The non-product
      columns are c'-1 for *vertices* (objects starting at c') and c (objects ending at c-1, whose vertices sit at
      c); squares are product on all of Σ.
    - The stretch keeps columns <= a = c+2, shifts columns > a by +2, and the two inserted columns copy the square
      patterns of columns a-1 = c+1 and a = c+2.
    - Old columns c+1, c+2, c+3 (all <= c'-1, since c' - c >= 4) have product square patterns. So every vertex, edge
      and square of the new configuration has a 3x3 neighbourhood with the same object memberships as some old one:
      the map is a local isomorphism.
    - No isolated common vertex lies in the inserted vertex columns, which copy columns c+1 and c+2. Membership at
      column c+1 implies membership at column c+3, and membership at column c+2 implies membership at column c,
      since both translates' squares lie in the product region.
    - The pinned vertices at column c'-1 move by translation together with their neighbourhoods. So "exactly one
      common vertex" and "vertex-disjoint" are preserved.
  - (e) is preserved likewise.
- Translations by (2, 0) or (1, 1) in (U, W) are lattice symmetries preserving parity, so the absolute position does
  not matter either. ∎

*Mechanical check (in the script); corroboration only.* It cannot confirm the threshold: R16's mutants
(`r17_diamond_stretch_mut.py`) show no difference at gap >= 3, or >= 2 at the boundary, on this data. Only a
one-column, parity-breaking insert is caught. So the proof above carries the gap >= 4 threshold. For k = 2..6 in both
chains, every U- and W-gap >= 4 was stretched: 53
configurations per chain. 0 predicate differences.

**K0 and the reduction to finitely many k.**
- Every critical value is an integer affine form a k + b. For each same-axis pair with a ≠ 0, |difference| >= 6 for
  k >= ceil((6 + |b|)/|a|).
- K0 is the maximum of these: **K0 = 7 in both chains**. The script prints it and the attaining pair: U-forms
  (-8k-1, -6k+6) in chain x, (-2k-1, 6) in chain y.
- For k >= K0:
  - the order of the critical values is fixed;
  - every gap is either constant in k or >= 6;
  - every parity (gaps, and U-W alignment) depends only on k mod 2.
- So the configuration at k comes from the one at k' ∈ {K0, K0+1} with k' ≡ k (mod 2) by stretches in gaps >= 4
  (Lemma S, repeatedly) and a parity-preserving translation. Hence every predicate at k equals its value at k'.

**TABLE [proved, given MODEL].** All predicates at k = 2..8 pass in both chains, which by the above covers every
k >= 2:
- T1: T0 is a disc, and T0 \ T_i^± is a disc EDGE-touching T_i^± (i = 1, 2, 3, including unit pieces);
- T3, T4, T5: rotation pairs;
- T74: the 6 neighbours touch T0, and the other translates are vertex-disjoint.

**By hand.**
- |T0| = 2k(k+1) (the L1-ball count).
- T2: an L1-ball about a vertex is 90-degree symmetric.
- T74 tiling: |T0| = det Λ, plus disjointness from the vertex-disjointness above for coefficients in [-3,3]²,
  and a distance bound beyond.

**Status.** The Diamond base T1-T5 and Thm 7.4 is **[proved] for all k, given 9.7 (refereed PASS WITH FIX by R18,
referee_19; fixes applied M50) + R18's union lemma (3.3) and data transport (sec. 6) for chain y**
and 10.12 AFF/SHAPE (R14 PASS). R16: PASS WITH FIX (referee_17 sec. 11.2); the FIX (Lemma S (c)/(d)) is applied in
M47.
With 11.14 (Ford), the Ford/Diamond base of T6 is complete except for the frame-equivariance item of 11.13 (LAYOUT
(i)). The c0 = 4 roots are finite and already [cert].

### 11.16 M44: LAYOUT (i), frame equivariance of the Ford base [proved; refereed R19 PASS WITH FIX, fixes applied M57; VAL cert to 1500] (`annals_fordframe.py 1500`, log `annals_fordframe_1500.log`)
**Statement (FE).** Let C be a Ford circle with 4 < c = q², line parent L and Ford parents of sizes q1 > q2 >= 1.
Use Annals' labels: 1 = the q1-circle, 2 = the q2-circle, 3 = the line. Let p54 = (q + q1 i, -q + q2 i, -q i) be
Prop. 5.4's vectors, i.e. REPORT 9.6's frame. Then C lies in exactly one of four classes, fixed by L and by whether
the Annals labels are in C's stored clockwise order. Its vectors, in Annals labels, are v_k0 = g_C(p54_k):

| class | g_C |
|---|---|
| L = (1,0), clockwise | z -> i z |
| L = (-1,0), clockwise | z -> -z |
| L = (1,0), mirror | z -> -i conj(z) |
| L = (-1,0), mirror | z -> conj(z) |

**Proof.**
- **CL [proved, sympy in (q1, q2)]: the class law is inherited.**
  - Every Ford circle with q >= 4 is a child of the quadruple of its larger Ford parent C1, replacing a Ford parent
    and keeping L.
  - **Proof of this premise [proved; R19, referee_20 sec. 2.2; added M57].**
    - In `enumerate_quads`, a generated circle N gets stored parents (C0, A[1], A[2]), where (C0; A[0], A[1], A[2])
      is the quadruple being expanded. So C0 is a parent of N, and N's other two parents are parents of C0.
    - C0 is never a line: the circles ever expanded are the root unit circle and generated circles (curvature > 1).
    - C's parents are C1 (size q1), C2 (size q2) and L, with q = q1 + q2, q1 > q2 >= 1.
    - If C0 = C2, then C1 is a parent of C2. But a Ford circle's Ford parents are strictly smaller than it (their sizes
      add to its size), and a unit circle's parents are the other unit circle and the lines. So no parent of C2 has
      size q1 > q2. Contradiction. Hence C0 = C1, which sits in C's stored slot 1.
    - q1 > q/2, so for q >= 4, q1 >= 3 and c(C1) > 4: C1 is in FE's scope. C2 and L are parents of C1, so C
      replaced C1's third parent, a Ford or unit circle of size q1 - q2. These are exactly CL's two "child replacing a
      Ford parent" cases.
    - q = 3: the same argument gives C0 = C1 = the c = 4 circle (not the root unit circle, whose parents are a unit
      circle and the two lines). So the premise holds at q = 3 as well; FE's law at q = 3 is the finite base.
      q <= 2 is outside FE (c > 4).
    - Before M57 the premise was only asserted here (and [cert] 896/896 by VAL); L21 JC.md 2.42 cites it. The successor rule (enumerate_quads) is applied to all 6 placements of the roles in the stored
    slots and to both Ford children.
  - In each case, the child's vectors, read in the child's Annals labels, satisfy the law of the child's class with
    (q1', q2') = (q, q_kept). That is 24 cases, all PASS.
  - The class can change between parent and child: the label orientation flips. The law of each class is still
    reproduced.
  - Base [cert]: the four q = 3 circles (c = 9), one per class, satisfy the law. Ford circles with q1 = 2 have
    q = 3.
- **EQ [proved, sympy]: the decomposition follows the class map.** (M57, R19 referee_20 sec. 2.3, FIX 2: EQ as
  scripted compares *unsigned* multisets of piece centres, so it cannot see T^+ vs T^-: a mutant swapping every T^+
  with T^- passes it. **The statement used downstream is R19's signed SEQ** [proved for all q, 12 cases, all four
  classes, reflection classes included, `r20_fe_signed.py`], together with R19's RT: the R tiles and the T4/T5
  placements equal `annals_fordbase.objects()` of the frame type, 12 cases. 11.14 needs the labels, for R tiles,
  T6 (b)/(c) and Q/S. EQ below is kept as what the script checks.) In each class and role placement (12 cases), the
  Def. 7.1 centroid offsets ±(v_kj - i v_kj)/2 of the q1- and q2-pieces, computed in C's STORED clockwise labels,
  equal g_C applied to 9.6's E-block centres (relative to the centre of [0,q]²). This holds as multisets with sizes.
  - The parent tiles are q_i-squares, which every isometry g_C preserves. So T_C is g_C of 9.6's decomposition piece
    for piece, and LAYOUT holds in every class.
  - The line points come from Def. 7.1 directly. No identification is needed: 11.14 uses the formula and VALs it.
- **VAL [cert to 1500]:** all 896 Ford circles are in exactly one class (224 each) and satisfy its law.

**Consequences.**
- LATTICE (Λ = span v_i0) and the v_i0 identification used in 11.14 are now [proved] from CL. They no longer rest on
  L27's Fact 2 or Prop. 5.4 as citations: p54 enters only as a formula, checked against the base.
- The double decomposition of 11.14 (M41) is 9.6 applied to C1 (q1 >= 3) together with FE for C1. For q1 = 2, Q1
  has a unit parent and the pieces are unit squares. **[proved] for all q, with labels, in all four classes, by R19's
  DD** (referee_20 sec. 3.2, 24 cases, both q1 > 2q2 and q1 < 2q2) (M57).

### 11.17 M44: inputs of the Ford/Diamond base tables and their referee status
This list decides what still needs a referee before "proved" can go in the README.

| L23 statement | used by | status here | refereed? |
|---|---|---|---|
| REPORT 9.6 (Ford sec. 4 = Def. 9.3: E_i = T_i^± symbolically, induction on q) | 11.14 LAYOUT (sec. 4 frame); 11.16 EQ target | [proved] (`annals_fordid_sym.py`) | **Refereed: R18 PASS WITH FIX** (referee_19 sec. 2); fixes applied M50. |
| REPORT 9.7 (Diamond sec. 4 = Def. 9.3, symbolic in k) | 11.15 SHAPE | [proved] (`annals_diamondid_sym.py`) | **Refereed: R18 PASS WITH FIX** (referee_19 sec. 3); fixes applied M50. |
| REPORT 10.12 AFF (D_k vectors affine in k, forest-step invariant) | 11.15 MODEL for all k | [proved] | **Refereed: R14 PASS** (referee_14 sec. 10). |
| REPORT 10.12 SHAPE (pieces are odd L1-balls / unit squares) | 11.15 MODEL | [proved], given 9.7 | **R14 PASS with NIT** (referee_14 sec. 10). It rests on 9.7, which is not refereed. |
| LATTICE + v_i0 identification (Ford) | 11.14 | [proved] by 11.16 CL (M44), premise proved (R19 sec. 2.2, M57) | **Refereed: R19 PASS WITH FIX** (referee_20 sec. 2); fixes applied M57. |
| Frame equivariance FE (11.16), signed: SEQ + RT | 11.14 in all four classes (labels, R tiles, T4/T5) | [proved] for all q (CL; R19's SEQ, RT) + VAL | **Refereed: R19 PASS WITH FIX** (referee_20 sec. 2); fixes applied M57. |
| Double decomposition (11.14, M41) | Ford T6 | [proved] for all q, with labels (R19's DD, 24 cases); VAL 9,024/9,024 | **Refereed: R19 PASS WITH FIX** (referee_20 sec. 3); fixes applied M57. |
| Ford table 11.14 (ratio cells; T1-T6) | Ford base | [proved] given the above; T6 (b), (c) by hand (M57) | **Refereed: R16 PASS WITH FIX** (referee_17) and R19 (referee_20 sec. 3). |
| Diamond table 11.15 (Lemma S, K0, table) | Diamond base | [proved] given 9.7 | **Refereed: R16 PASS WITH FIX** (referee_17); fixes applied M47. |
| Claim 7.9 / (R) chain (11.12) | T6 at generic C0 | [proved] | **Refereed: R16 PASS** (referee_17 secs. 3, 7, 8), FIXes applied in M42. |
| Mirror relabelling / conjugation (11.11) | both orientations | [proved] (P1m/P2m) + R16's κ proof | **Refereed: R16** (referee_17 sec. 2). |

**Still needing a referee before README "proved" (updated M57):** none of the rows above. 11.16 and the double
decomposition are refereed by R19 (PASS WITH FIX, applied M57); 11.14/11.15 by R16 (PASS WITH FIX, applied); 9.6 and
9.7 by R18 (PASS WITH FIX, applied M50). 11.20 (P1-P4 at mirror/one-unit Q) is with R20.

### 11.18 M46: (R2), successor existence. Structure, a partial proof, and the open family (`annals_r2.py 600`, log `annals_r2_600.log`)
**(R2), as L21 JC.md 2.33 reads it with L23's canonical successor.**
- Let F be a face of G(q), and x = ρ(F) its triple point.
- The source triple (X, Y, Z) is an exact T4/T5 instance for the quadruple Q of its centre circle (P1/P2, proved;
  X = a translate of T_Q).
- If Q is generic, then x, read in Q's frame (translation by -t_X; 11.7 M32), is ρ(f) + λ for a face f of G(Q) with
  λ ∈ L_Q. The three members of f + λ nest one to one in X, Y, Z ("=" or Def. 9.3 "sub").
- If Q is Ford/Diamond, the step is terminal (EF-4).
- [cert to 600], `annals_succ.py`: 2,496 rows without unit parents (5,976 with --unit) match uniquely, 0 ambiguous.

**Junction families.** Each family is non-vacuous and the list is exhaustive: every row has a T4 or T5 instance
(P1/P2). Counts are for generic Q at c <= 600, both orientations, at most one unit parent.

| family | rows | Y | Z |
|---|---|---|---|
| T5 (s = 0, 2) | 1,408 | a parent tile, exactly an L_Q-cell | a parent tile, exactly an L_Q-cell |
| T4, s odd | 1,168 | T_Q + w with w ∈ L_Q: a union of L-cells | a parent tile, exactly an L-cell |
| T4, s even | 3,400 | T_Q + w with w ∈ Λ_Q \ L_Q: **not** a union of L-cells | a parent tile, exactly an L-cell |

**Proposition A, LOCAL form (M55, FIX L23-A by R15) [proved, given the induction hypothesis at level Q].** Let X, Y, Z
touch pairwise with the unique common vertex x. Suppose that *at x*, each tilde cell of Q's L-cell complex (the tilde
tiling of Claim 7.7 at Q) that holds one of the squares at x lies inside the member owning that square. Then
x = ρ(f) + λ for exactly one face f, and its three cells lie one each in X, Y, Z.
- The global form ("X, Y, Z are unions of tilde cells") implies the local one.
- A T1+-placed Z is NEVER globally a union of tilde cells, because Q4^- + μ belongs to the T1^- + μ cell. So the
  348 rows of the 2,576 with a T1+-placed member (80 odd-s T4, 268 T5) use the local form; Lemma B supplies its
  hypothesis at x. The proof below is the same: it uses only the cells at x.

*Proof.*
- By 6.1-EDGE at level Q (induction hypothesis) the complex is a tiling dual to G(Q). No lattice vertex lies in 4
  cells: (F2) no lattice vertex lies in the EDGE footprints of 4 distinct cells (EDGE footprints, not the IND
  footprint sense, because of IND's phantom vertices). (M57, R15 referee_15 sec. 13 nit: the earlier sentence here,
  "no vertex lies in I(A) ∩ I(C) of two non-adjacent cells", is step (4), an input of (F2), not (F2) itself.) (F2) uses 6.1-EDGE step (2) (E-pair intersections are
  paths) and step (4): proved in docs/referee_17.md sec. 1.1 (first version, commit 7084017; also cited in REPORT 5.3, M38).
  **Status of (F2): [proved by referee R16; independently checked by R15, PASS]** (docs/referee_15.md sec. 10; M57).
- X, Y, Z have disjoint interiors and each owns a square at x. So x meets at least 3 cells, one inside each of X, Y
  and Z; by (F2) it meets exactly 3. Three cells at a vertex form a face of the dual triangulation.
- Uniqueness: x determines the face, since the ρ's are distinct (P4). ∎

**Input (a) [proved, M48] (`annals_r2_sym.py`, log `annals_r2_sym.log`).** Every parent-tile placement used by a
T4/T5 instance, at centroid offset i^s (v_i0 ± v_0i)/2 for s = 0..3 and i = 1, 2, 3 (24 cases), equals a Def. 7.1
piece position ±w_i plus A v_01 + B v_02 with constant integers A, B. This is an exact linear identity in generic
(v21, v32), POLY degree 1; Annals' "T_i = R_i^1" (l.1594) with the rotation i^s. So every parent tile is a full
piece T_i^σ translated by an L_Q vector.

**The tilde subtlety (M48).**
- If the placement is the FULL T1+ (i = 1, σ = +), the tile is T~1+ + μ together with Q4^- + μ. The latter lies in
  the T1^- + μ cell, so the tile is not a union of tilde cells there.
- Proposition A applies verbatim unless x lies on that Q4^- part.
  - ~~"x is on the Q4^- part in 348 rows (80 T4, s = 1; 268 T5, s = 2); these need an L+ argument."~~ **RETRACTED
    (M51): a bug in my classifier.** T1+ and T1- have the same shape (both are C1 tiles). The test matched the T1+
    shape and offset without requiring the offset to lie in L_Q.
  - In those rows Z is actually T1^- + (L vector), an ordinary tilde cell. Example: q = (88, (127, 80)), where Z =
    T1- + (5, 3) with (5, 3) ∈ L, while T1+ + (4, 0) has (4, 0) ∉ L.
  - With the L-condition imposed, rerun at 600: a T1+-placed Z (as an L-cell) occurs in 656 rows. In **none** of them
    is x on the Q4^- part: Z's tilde cell at x is always T~1+ + μ, which is inside Z. So Proposition A applies to
    every T5 and odd-s T4 row.

**Coverage (M51).**
- Proposition A, with input (a) proved, covers ALL T5 and odd-s T4 rows: 2,576 of 6,560 at c <= 600.
- **Lemma B (M53) [proved]: x is never on the Q4^- part of a T1+-placed Z.** Proposition A needs this.
  - By input (a) (`annals_r2_sym.log`), a T1+-placed parent tile is Z = T1+ + μ with μ ∈ {(0,-1), (-1,-1)} in G's
    lattice coordinates (v01, v02). These are exactly the placements of R11 and R10 (`annals_77graph.place`).
  - Suppose some square of Z at x lies in Q4^- + μ ⊆ T1^- + μ. Then the tilde cell T1^- + μ contains x as a vertex.
    x is also a vertex of X = T_Q, a union of cluster cells (offset 0).
  - By 6.1-EDGE (4) at level Q (induction hypothesis: non-E pairs do not meet), T1^- + μ is then an E-neighbour of
    the cluster.
  - By RING (`annals_t12.py`), the cluster's neighbours at nonzero offset are exactly the 12 R placements. The T1^-
    ones are R12 at (1,1) and R13 at (0,1). But μ ∈ {(0,-1), (-1,-1)} is neither. Contradiction. ∎
  - The two offset sets are disjoint as integer vectors, so no genericity is needed. For mirror Q, φ's R-index map
    (1,0,3,2) preserves the sets {R10, R11} and {R12, R13}, so the argument transfers.
  - Consistent with the data: 0 rows at c <= 600 (M51 rerun, confirmed by the orchestrator's clean rerun).
- Open: the 3,400 even-s T4 rows (canonical form; below).

**Open: the even-s T4 family (3,400 rows).**
- Here Y = T_Q + w with w ∈ Λ \ L. The data show that Y is not a union of L-cells.
- Yet at x, the L-cell c holding Y's squares is always inside Y (0 exceptions). It comes in three patterns, which the
  central symmetry swaps between s = 0 and s = 2:
  - c is the C1-cell T1- (resp. T~1+), inside Y but not inside any single piece of Y: 644 + 644;
  - c is the C2-cell T2- (resp. T2+), inside Y's T1- (resp. T1+) piece: 644 + 644;
  - c is the C3-cell T3- (resp. T3+), inside Y's T1+ (resp. T1-) piece: 412 + 412.
- What is needed is a nesting lemma: c ⊆ Y. Route:
  - in the C2/C3 patterns, identify c with a piece of Y's double decomposition (the Q/S pieces of Y's T1±), a
    linear identity as in P2;
  - in the C1 pattern, show c ⊆ Y from the overlap structure T1+ ∩ T1- = Q4^- at level Q.
- Not done.

**Ford/Diamond terminal (EF-4)** is not started here. Per the brief, the Diamond entry is L27's and (R1-base) is L24's.

**Inputs and referee status (11.17 style).**
- P1/P2 (11.5): R14 PASS (referee_16).
- P3/P4 (11.7): R14 PASS with FIX (referee_16), FIX applied in M35.
- 6.1-EDGE (11.8-11.9): R14 PASS / R16 FIX applied.
- (F2) "no vertex in 4 tiles": [proved by referee R16 (referee_17 sec. 1.1, 7084017); independently checked by R15,
  PASS (referee_15 sec. 10)].
- The matcher (11.7 M29-M32): [cert], not refereed as such.
- σ / mirror (11.11): R16.

**The even-s T4 family (M49).**
- *One-level identities fail* (`annals_r2_nest.py`, log `annals_r2_nest.log`, a recorded negative).
  - The data give six patterns, three per parity of s and swapped by σ. For i = 1, 2, 3: Y = T_Q ± v_i0, and the
    cell at x is T3∓ ∓ v02, T1∓ ± (v01 + v02), T2∓ ∓ v01 respectively.
  - The C2/C3 cells are not double-decomposition pieces of Y. The C1 cell's own pieces match Y's pieces only in part
    (2 of 6).
  - So the nesting c ⊆ Y does not close at one level by identities. It holds on the data, but it straddles deeper.
- *Rotated complex K' (`annals_r2_rot.py 600`, log `annals_r2_rot_600.log`).* Let K' be Q's L-cell complex rotated by
  90 degrees about cent(T_Q). Then:
  - X is a union of K'-cells (T2);
  - Y = T_Q + i^s v with s even is a union of K'-cells, since i^s v ∈ Λ = iL;
  - Z is a K'-cell, because the placement at s, rotated back, is the placement at s-1, an L-cell by input (a);
  - K' satisfies (F2), being a rotated copy of a dual complex.
  So Proposition A in K' gives x = ρ'(f') for a face f' of the rotated figure. Its triple is a T4/T5 triple (by T2),
  nested one to one in X, Y, Z.
- Data, c <= 600: 3,092 of the 3,400 even-s rows satisfy the hypotheses (all three are unions of tilde K'-cells, 3
  cells at x). The other 308 (s = 0) hit the tilde subtlety in K', the rotated Q4^- part.
- **Caveat: this is a weak form.** K'-cells inside Y are *rotated* Q-pieces, not Y's own Def. 9.3 subtiles, because
  Def. 7.1 is not rotation-invariant. So for even s this proves that a T4/T5-shaped successor triple exists at x,
  nested in X, Y, Z. It does not prove that the CANONICAL successor (Def. 9.3 subtiles; L21 JC.md 2.33's U, V', W')
  nests. The canonical form for even-s rows remains [cert to 600] (`annals_succ.py`). Whether the weak form suffices
  for the Laplacian argument (subodometers are Def. 9.3 pieces) is for L21 to judge.

**L21's ruling on the weak form (M51):** the weak form is **not enough anywhere**. JC 2.31/2.34 (the trace recursion),
2.35 (the Ω-closure) and (EF-4) all need U, and for iteration V' and W', to be CANONICAL Def. 9.3 pieces, because the
A and J sets and the subodometers live in the canonical frame. So the even-s rows are **canonical [cert], weak
[proved]**, and the weak proof does not discharge them. L21 is running a bridge cert: does each K'-cell own the same
squares at x as the canonical piece, with footprint agreement near x? If it holds, a local identification would
upgrade them.

**Status of (R2) (M51; supersedes M49's table):** [cert to 600]. Rows at c <= 600, generic Q, --unit:

| rows | status |
|---|---|
| 2,576 (all T5 and odd-s T4) | **canonical (R2) [proved] at every generic Q** (Proposition A (local form) + input (a) + Lemma B, R15 PASS, referee_15 secs. 10-11.5; P1-P4 at mirror and one-unit-parent Q per 11.20, M56) |
| 3,400 (even-s T4) | canonical [cert]; weak [proved] for 3,092 (K'), which is not sufficient (L21) |
| Ford/Diamond terminal (EF-4) | open |

M49's table, superseded (it counted 348 spurious overlap rows):

| rows | status |
|---|---|
| 2,228 (T5 and odd-s T4, away from the overlap) | **canonical (R2) [proved]**: Proposition A in the L-complex, plus input (a) |
| 3,092 (even-s T4) | **weak (R2) [proved]**: Proposition A in K'. Canonical form [cert] |
| 656 (348 overlap-adjacent in L, 308 in K') | open: the tilde/Q4^- part, L+ argument at level Q |
| Ford/Diamond terminal (EF-4) | open |

Previous status line, superseded:
- [Proved] for the T5 and odd-s T4 families away from the overlap: Proposition A + input (a), 2,228/6,560 rows.
- Open:
  - the overlap-adjacent rows (348; L+ at level Q);
  - the even-s T4 family (3,400; nesting lemma);
  - the Ford/Diamond terminal case.

### 11.20 M56: P1-P4 at mirror and at one-unit-parent Q [proved]; the (R2) scope upgrade
This turns 11.18's "[proved mod P4]" for the 2,576 canonical (R2) rows into [proved] at every generic Q, i.e. both
orientations and at most one unit parent.

**Mirror Q** (stored clockwise labels in transposed curvature order).
- P1, P2: [proved], exact. They hold under the mirror genealogy by P1m (18/18) and P2m (6/6) (11.11(a),
  `annals_mirror_sym.py`). Independently, R16's conjugation κ maps every mirror circle's labelled configuration
  piece for piece onto its conjugate Annals-order circle's (referee_17 sec. 2.1, proved symbolically plus a finite
  base).
- P3: G_m = (φ, M)(G) with M(a, b) = (b - a, b) on the offsets (11.11(a) as corrected M63, R20 referee_21 sec. 1.3),
  an isomorphism of periodic graphs, so the torus-triangulation checks and the lift checks transfer. ("G_m = φ(G)"
  with offsets kept, here and in referee_17 sec. 1.2, was false for 8 of 12 faces; no result used it.)
- P4: each face's ρ is the unique common vertex of its source triple. That triple is a T4/T5 instance (P1m/P2m), so
  T4/T5 of the induction hypothesis makes it a touching triple with exactly one common vertex. So P4 holds as
  proved.
  - (M63, R20 referee_21 sec. 3.) Distinct ρ's are a **conclusion**, not a hypothesis: the order at level Q is P1-P4,
    Claim 7.7, 6.1-EDGE, (F2), then distinct ρ's (a repeated ρ would put a vertex in >= 4 cells). Only Proposition
    A at the parent level uses distinctness. Not circular: P.threes asks only for some ρ(F) (R15, R20).
  - P4's path hypotheses: P.ints / P.threes for T-faces by R14's label argument (referee_16: the two faces at an
    edge use the same touching pair, or its P2 sub-pieces), a label-level fact that holds verbatim at unit Q and via
    φ / κ at mirror Q; for the overlap faces, the L+ path is Claim 7.9 at Q, i.e. 11.12's (R), proved in all six
    tangency orders, both orientations, at most one unit parent.
- The L+/overlap faces and Claim 7.9 in φ labels: 11.12 "R14's item 6" (M36), and κ.
- The data ([cert to 600], 2,520/2,520, 11.11) are now corroboration only.

**One unit parent** (normalised c3 = 1, c1 > c2 >= 4, c0 > 4; 11.11(b)).
- P1, P2: the Claim 7.5/7.6 instance identities are linear forms in (v21, v32). They do not involve curvatures, so
  they hold verbatim with C3 a unit circle (T3±, R3t unit squares). (NIT, R20: `annals_75sym.match` accepts any T5
  pair Dj != Di, not only rotation pairs; all 12 T5 hits are rotation pairs, so nothing changes. "The only unit tiles
  are the C3 pieces" below holds among the 18 figure tiles.)
- **Claim 7.5's exception** ("not all three tiles unit squares") is vacuous.
  - The only unit tiles are the C3 pieces (T3±, R3t), since c1, c2 >= 4.
  - No face of G and no Claim 7.5 triangle has all three members of circle 3 (checked by inspection of the finite
    table: `annals_rho.FACES` and the 18 P1 triangles, 0 such; `annals_unit_vac.py`, log `annals_unit_vac.log`).
- P3: G is defined from the figure, independently of curvatures; the same graph and the same checks.
- **The induction hypothesis** is used for the smaller quadruples Q1 = (C1; C4, C2, C3) and Q2 = (C2; C3, C5, C6).
  With C3 a unit, these have a unit parent. Each is either:
  - generic with one unit parent (covered by this same induction, lower c0);
  - Diamond (two unit parents, k >= 2): the Diamond base, tabled in 11.15 [proved, given 9.7 (R18 PASS WITH FIX)];
  - Ford (a line parent, c > 4): the Ford base, tabled in 11.14/11.16;
  - **(iv) ROOT4 (M63, R20 referee_21 sec. 2.4): Q2 the c0 = 4 root (C2; U, U', L), exactly when c2 = 4** (72/420
    circles at c <= 600, e.g. Q = (28; 9, 4, 1)). T1-T5 there by direct finite check at the two root quadruples
    (R20 `r21_root4.py`, EDGE sense; `annals_tiles73.py` at c = 4). The earlier reading "Ford if C5/C6 is a line"
    for c2 = 4 is withdrawn: 11.14/11.16 assume c > 4.
  - Exhaustive for all q (R20's argument): Q1 is FORD, DIAM (k >= 2) or GEN1; Q2 is ROOT4, FORD, DIAM or GEN1 (two
    lines would force c2 = 1; parents (x, x, 1) are impossible since x² + 2x is never a square).
  T6 is not needed at the Diamond base: its hypothesis c2 > 1 fails there, and P1/P2 use only T1-T5.
- P4: as for mirror Q. The touching triple from T4/T5 (IH) has a unique common vertex.
- The data (2,520/2,520 to 600, 11.11(b)) are corroboration.

**Consequence.** Canonical (R2) for the 2,576 rows (all T5 and odd-s T4) is [proved] at every generic Q. Inputs:
Proposition A (local form), input (a), Lemma B, P1-P4 as above, 6.1-EDGE and (F2). R15 PASS on the (R2) chain
(referee_15 secs. 10-11.5); this paragraph is to be checked with M55.

### 11.19 M54: (EF-4), the Ford-terminal partner clause. Trace-free tile part [cert]; proof route (`annals_ef4.py 600`, log `annals_ef4_600.log`)
**Statement (L21 JC 2.27).** At the terminal state of every (P) trace, U is a Ford piece and x is a same-sign seam end,
with split children S_1, S_2 owning s_1, s_2. Let s_i' be the outside square at x edge-adjacent to s_i, e_i = s_i' - s_i,
and r_i the side of S_i. Then the partner S_i + r_i e_i is an actual piece, owns s_i', and is lattice-related to S_i
(translation in Λ, slope difference A v). This holds for both i at a junction, and for at least one i at the c4 = 0
centre.

**Geometry.** The seam ends E2/E4 (10.14) are exactly the four 4-cell corners of the Ford T6 erratum (11.14:
T1-/R20, T2-/R11, T1+/R22, T2+/R13). The partners R11/R20 (E2) and R13/R22 (E4) are the outside cells there. So
Proposition A, which needs (F2), stops at Ford levels, and (EF-4) needs its own argument.

**Trace-free form, tile part [cert to 600].** At EVERY face of G(q) (q generic, both orientations, --unit) whose
centre quadruple is Ford or Diamond, and whose two-square member U is a Ford tile with a same-sign split, both
partners exist:
- either the member owning s_i' IS the partner;
- or its Def. 9.3 subtile owning s_i' is.

Results: 1,984 faces, 0 failures.
- Ford Q: 1,912, of which T4 1,696 and T5 216.
- Diamond Q: 72.

This is stronger than (EF-4), which needs it only at terminal states of (P) traces, so it covers every trace.

**Proof route (M54; superseded by 11.21, M58: the tile part is proved for all q without the corner-block lemma).**
- In Q's Ford frame (11.14/11.16) the source triple (F, Y, Z) is a T4/T5 instance. The placements of Y and Z are
  input (a)'s identities with the Ford vectors of 11.16's class law. The triple point x and the split are rectangle
  statements in (q1, q2), so the 11.14 ratio-cell method applies.
- **Obstacle.** The partner identity needs the owners' refinements at x. When the owner is a q2-tile (C2), its
  Def. 9.3 subtiles depend on C2's own Farey parents: new parameters, not expressible in (q1, q2).
- **Planned way around: a corner-block lemma.** By LAYOUT, each corner square of a Ford tile lies in a block anchored
  at that corner (T2- at (0,0), T1+ at (q-1,0), T1- at (0,q-1), T2+ at (q-1,q-1); "corner towers are squares
  anchored at the corner", referee_12 Fact 1). So the owner's subtile at a corner of the owner depends only on that
  corner's block size, which is one of the owner's two Farey parts. The partner identity then reduces to equalities
  of block sizes at the corner, i.e. relations among the Farey parts of neighbouring Ford circles. Those are
  affine/Farey identities, provable by the Ford forest recursion (as in 11.16 CL).
- Slopes: an affine identity in (p, q), as in 9.6. Not started.

**Scope and hand-offs.**
- **Diamond-to-Ford passage:** this is L27's Diamond-entry work (W2.md 10.11, `dgg_chain`); not duplicated here. The
  Diamond-Q rows above (72) are the faces where a Ford member already splits at a Diamond Q. They are covered by the
  same check.
- **The c4 = 0 centre case** (exactly one partner; JC 2.27) belongs to (EF-4) (orchestrator, pending L21's
  confirmation). It is NOT a face of G(q): the centre is a Def. 7.1 position of a c4 = 0 tile. It needs a separate
  check. To do.
- **Sense of "meet"** (orchestrator's request): the partner check above is square-level, i.e. ownership of the
  squares s_i, s_i' and equality of square sets. It uses no "meet". At the E2/E4 corners, the 4-cell contact is a
  single vertex. Any later step that invokes T6 or 6.1-EDGE at a Ford level must use the EDGE sense (11.14 erratum).
  Lemma B's use of 6.1-EDGE (4) is at a GENERIC Q, where non-E pairs share no vertex, i.e. the vertex sense, which
  holds at generic levels (11.9).

### 11.21 M58: (EF-4) tile part [proved for all q] at every terminal kind; slopes open (`annals_ef4_sym.py`, `annals_ef4_diam.py 1500`, `annals_ef4_c4z.py 600`, `annals_ef4_scope.py 600`)
**What changed since 11.19.** The obstacle in 11.19 (the owner's refinement depends on C2's own Farey parents) does
not occur. A role diagnostic on the 1,912 Ford-Q faces at 600 showed U is always a copy of Q's own tile, and every
partner is either a parent tile itself or a PIECE of the other Q copy. The symbolic table below proves this for all q,
so the corner-block lemma is not needed for the Ford-Q faces. At the c4 = 0 centre one level-3 piece is needed; it is
a piece of the LARGER parent, given by R19's DD, so again no new parameter.

**Scope: which faces (EF-4) needs.** Terminal states of (P) traces are the faces whose centre quadruple Q is Ford or
Diamond (L21 JC 2.27, 2.37: "1776 Ford/Diamond terminal"), plus the c4 = 0 centres (JC 2.27, base word F).
- Recorded negative [cert, `annals_ef4_scope.py 600`]: at GENERIC-centre faces the M54-form identity (partner = the
  owner or the owner's Def. 9.3 subtile) fails at 528 of 840 same-sign Ford splits. Those faces are not terminal (the
  trace continues by (R2)), so (EF-4) does not claim them. The same run re-confirms 0 failures at the 1,984 terminal
  faces.

**(a) Ford Q with c > 4 [proved for all q1 > q2 >= 1, i.e. r = q1/q2 > 1; the c = 4 Ford centre (r = 1) is (d) below; `annals_ef4_sym.py`, log `annals_ef4_sym.log`].**
- Inputs: the face's source triple is a T4/T5 instance with centre Q by P1/P2 (11.5; mirror and one unit parent:
  11.20), with 11.12 for the overlap-face sources (M65, R21 referee_22 sec. 2.8: not "the matcher", which is [cert]); at Ford Q
  the real tiles are a D4 image of 11.14's model with signed labels (R19 SEQ) and R/T4/T5 placements (R19 RT); parent
  tiles are q_i-squares (11.14). WLOG map sign eta = -1 (sigma is in D4). The instance rotation i^s pulls back to a
  rotation, so all s' in 0..3 are enumerated, in both frame types.
- Table: 2 frame types x 4 rotations x (T4 i = 1, 2; T5 (1,2), (2,1)) = 32 combinations, in all 11 ratio cells of
  11.14 (28 x-forms, 28 y-forms including every partner rectangle; breakpoints {3/2, 2, 3, 4, 5}). Each combination's
  outcome is the same in every cell. The line is excluded as a member (a point).
  - 8 combinations are not touching triples (the non-rotation T5 pairs; 11.14's control). The 88 skips in the log (8
    per cell) are these. They are out of scope: a face's source triple is a touching T4/T5 instance with a unique
    triple point (P3/P4, 11.7), so a combination without one is never a face's source.
  - Non-vacuity gate (M60, orchestrator): every cell has an integer witness (q1, q2), q1 > q2 >= 1, with q1/q2 in the
    cell, and the 11 cells cover r in (1, oo) in order with no gap. PASS, witnesses printed in the log.
  - CLAIM P: in all 24 others the two-square member U is a Q copy, never a parent tile. So no parent's own Farey
    parameters enter.
  - 12 have no split at x; 12 have a same-sign split (at E2 or E4 of U). In all 12 BOTH partners exist: each is the
    owning parent tile itself (P1 or P2) or a PIECE of the other Q copy (T1-/T1+/T2-/T2+). 6 patterns, 22 cell-checks each.
- Sense of "meet": the triple point x is the closed-rectangle triple intersection (a single point); everything else is
  square ownership and equality of square sets. No footprint/"intersects" sense of T6 is used, so the 11.14 vertex-sense
  erratum (4-cell corners at E2/E4) does not interfere.

**(b) Diamond Q [proved; finite; `annals_ef4_diam.py 1500`, log `annals_ef4_diam_1500.log`].**
- By hand: a Diamond Q (two unit parents) is not Ford, so U must be Q's third parent C3 (U owns two squares, so it is
  not a unit tile), and C3 must be Ford. The units touch L (M65, R21 referee_22 sec. 2.6): c3 > 1, and every circle
  tangent to C3 is a parent of C3 or was born later in a gap bounded by C3, with curvature > c3; the units have
  curvature 1, so they are parents of C3; C3 is Ford, so its third parent is L; C3's parents are mutually tangent.
  So C3, the units and L are mutually tangent, sqrt(c3) = 1 + 1, c3 = 4, and Q = the other child of (1, 1, 4): c = 12. Two
  such Q (one per c = 4 circle); [cert] the script finds exactly these two up to 1500.
- The configuration around Q depends on Q only. All instance combinations are enumerated from the real tiles (s in
  0..3, T4 and T5, line excluded): 24 combinations have no common vertex (not touching triples; out of scope for the
  same reason as in (a)); 12 have U = the c = 4 tile with a same-sign split, and in all 12 the partners exist
  (both are pieces of the other Q copy: 4; one Q-copy piece and one unit tile itself: 8). The 24 combinations with U a
  Q copy are not Ford and are outside (EF-4).
- Sense of "meet": x is the unique common vertex of the three tiles (vertex sets); the rest is square-level.

**(c) The c4 = 0 centre [proved for all q; `annals_ef4_c4z.py 600`, log `annals_ef4_c4z_600.log`].**
- X is the child of C1's quadruple replacing the line (C1 Ford of size n = q1 + q2; X's other parents are C1's Ford or
  unit parents). X is generated from C1's quadruple by the argument of R19 referee_20 sec. 2.2.
- sympy, all 12 (FE class of C1, stored placement) cases: X's vectors by the successor rule; w = v32_X - i v32_X (Def.
  7.1: X's two C1-pieces at +-w/2 about X's centre x); pulled back to 11.14's canonical frame of C1 (checked: the pullback
  of C1's v_i0 is V0, eta = -1). **In all 12 cases w' = (-(q1 + q2), q2 - q1).** This is L21's L1 offset (n, a - b),
  now derived (L21 JC 2.41 L1).
- Model: copy+ = F with PIECES and the Q/S level-3 pieces of its T1± (R19 DD); copy- = F - w'; x = (n/2, n/2) - w'/2.
  Ratio cells (10 breakpoints, 21 cells; non-vacuity gate PASS: integer witnesses, no gaps); every case and cell gives
  the same outcome:
  - each copy owns two squares at x, with a same-sign split T1±/T2± at x (E4 of copy+, E2 of copy-);
  - the T2± child's partner is a level-3 piece of the other copy (S2- for copy+, Q2+ for copy-): **one partner per
    split, as (EF-4) asks at the centre** ("at least one i");
  - the T1± child's partner is none of the modelled pieces. VAL shows it is no piece of the other copy at any depth.
- VAL [cert to 600]: 108 real c4 = 0 centres. Each of the 216 split states has exactly one partner in the other copy's
  full hierarchy, matching L21's 216/216 "exactly one partner". (Partners in this model: the other copy's hierarchy.
  A partner elsewhere in C0's hierarchy is not looked for; not needed for "at least one".)

**(d) ROOT4 centres, c0 = 4 [proved; finite; `annals_ef4_root4.py 300`, log `annals_ef4_root4_300.log`] (M63).**
- Scope answer (orchestrator / L32 question): `annals_succ` files the two c0 = 4 roots (two units and a line) as
  "Ford" terminals, and they occur: 288 same-sign Ford splits at 600 with U = the c = 4 tile (a Q copy). (a)'s table
  is over r = q1/q2 in (1, oo), i.e. c > 4, so it does **not** cover them; c = 4 is a separate case (R20's ROOT4).
- Check: at both root quadruples, every instance combination from the real tiles (as (b)): 12 same-sign splits
  (U = a Q copy, 24 U-cases in all), all partners exist (a piece of the other Q copy and/or a unit tile itself), and
  LAT/SLOPE given (S-inst) 24/24. 8 combinations have no common vertex (not touching triples, out of scope). Other
  translates by J-invariance (10.15(1)).
- Mirror offsets (R20 question): 11.21's tables never read "@(a,b)" face strings as offsets. (a)-(d) take positions
  from the instance placements (and `annals_ef4.py` / `annals_ef4_scope.py` from the relabelled source triples via
  `annals_succ.config`), so M (11.11(a)) is not needed anywhere here.

**Status of (EF-4).**
- Scope of "for all q" (M65): Ford Q with c > 4 by (a); the c = 4 Ford centre (ROOT4) by (d), with R21's
  `analysis/referee_22/r22_ef4_c4ford.py` as a second, independent check (288 of the 1,912 Ford-centre same-sign
  faces at 600 have c = 4); Diamond Q by (b); the c4 = 0 centre by (c).
- Cell gate (M65, R21 referee_22 sec. 2.3 FIX): the gate now also recomputes every pairwise root r > 1 of each axis's
  forms, independently of `cells()`, and fails if one is not a breakpoint. Mutant S5 (all breakpoints dropped) now
  FAILS (`annals_ef4_gate_mut.sh`, log `annals_ef4_gate_mut.log`); before M65 it printed PASS.
- Tile part (the partner is an actual piece owning s_i', translation S_i + r_i e_i): **[proved for all q]** at every
  terminal kind (Ford Q c > 4, Diamond Q, ROOT4, c4 = 0 centre). Ford Q and Diamond Q: both partners. c4 = 0 centre: one partner per split. It rests on (R2)'s
  instance identification (11.12, R16), 11.14/11.16 with R19's SEQ/RT/DD, and Def. 7.1/Lemma 5.1 [cited].
- Lattice part, translation r_i e_i in Λ_{C(S_i)}: at Ford/Diamond Q and at the c4 = 0 centre, e_i is parallel to Q's
  (resp. C1's) line axis (E2/E4 are on the line-facing sides; L21 JC 2.41: all line axes are horizontal in the
  frame). C(S_i) is a Ford circle on the same line or a unit, and r_i (line direction) = its v_30 up to sign (FE:
  v_30 = g_C(-q i)), so r_i e_i ∈ Λ. **Not claimed yet:** this is a hand sketch with no committed check (rule:
  every statement needs a script and log). It will be machine-checked together with the slope part.
- **Slope part (slope difference A_C(r_i e_i)): OPEN; see 11.22.** It needs a slope-carrying (R2), (S-inst), and then
  an identity in Q's (v, a) vectors. L21's f1_ef4 certifies the whole clause to 600.
- **Hand-off:** the Diamond-to-Ford passage of the trace (g* D* F words) is L27's (W2.md 10.11, `dgg_chain`); not
  duplicated.

### 11.22 M59: the (EF-4) slope clause: what it needs (`annals_ef4_slope.py 600`, log `annals_ef4_slope_600.log`)
**Fact [cert to 600].** G(q)'s configuration (Claim 7.7's figure, `annals_succ.config`) is slope-free, and its R tiles
are not pieces of q's hierarchy. All 10,080 R tiles (generic and mirror q, --unit) are right-lattice translates
T_i^± + w, w ∈ L = iΛ_q, of a same-circle T piece. None is a Λ_q-translate, and at level 1 only T_i^± + Λ_q could
carry circle C_i. So a slope cannot be read off the level-q configuration for a face member. The (R2) matcher (11.7,
11.18) and 11.21's tile part are slope-blind by design.

**Consequence for 11.21.** The tile part is unaffected. Along a (P) trace the members are ACTUAL pieces: the base
triple is three level-1 subtiles of T0, and (R2) matches each successor member to a source member ("=") or to its
Def. 9.3 subtile ("sub"). At the terminal face the partner is the owner or the owner's Def. 9.3 subtile, so it is an
actual piece. At the c4 = 0 centre it is a level-3 piece of T0 itself.

**(S-inst) and (S-trace), stated precisely for L27 (M63; routing: orchestrator, L27 owns both).**
Setting: C0 generic; a (P) trace from a base state of T0 (a k = 3 junction, or the c4 = 0 centre) runs through the
(R2) successor faces to a terminal face F of G(q) (q the last generic circle) whose centre quadruple Q is Ford
(c > 4), Diamond, or ROOT4. F's source triple is three NAMED pieces N_1, N_2, N_3 of G(q)'s configuration (names
T_i^±, R_i^t, Q/S). Along the trace, (R2) identifies each N_m with an ACTUAL piece M_m of C0's hierarchy (T0 and its
six Λ_{C0}-neighbours, down to units): same circle, same square set after the trace's translation frame. Each actual
piece has its hierarchy slope slope(M) (average gradient of C0's odometer over the piece = accumulated Def. 9.3 slope,
annals_odo's P.S + Σ al). annals_succ.instance(N_1, N_2, N_3) returns the roles (X, Y, Z), kind T4 or T5, rotation s
and Q's parent(s) i (and j), with Q's real vectors v_i0, a_i0 (annals_odo.vi0) and v_0i = i v_i0, a_0i = -i a_i0.
- **(S-inst)** For the actual pieces M_X, M_Y, M_Z:
  - T4: slope(M_Y) - slope(M_X) = (-i)^s a_i0 and slope(M_Z) - slope(M_X) = (-i)^s (a_i0 + a_0i)/2;
  - T5: slope(M_Y) - slope(M_X) = (-i)^s (a_i0 + a_0i)/2 and slope(M_Z) - slope(M_X) = (-i)^s (a_j0 - a_0j)/2.
  (The centroid differences i^s v_i0, i^s (v_i0 + v_0i)/2, i^s (v_j0 - v_0j)/2 are the tile part, already given by
  (R2).) This is the twin of the instance's centroid statement.
- **(S-trace)** slope(M_m) - slope(M_m') = fslope(N_m) - fslope(N_m') for the members of F, where fslope is Annals'
  figure slope of the named piece relative to h_q (T: Def. 9.3; R_i^t: the T piece's slope ± a_0k / a_0j; Q/S: Def.
  9.3 inside T_1^±), 11.23. Since 11.23 certifies (S-inst) for figure slopes to 1500, (S-trace) implies (S-inst).
- What uses it: 11.24's SLOPE at Ford Q, Diamond Q and ROOT4 (the c4 = 0 centre needs neither: all its pieces are
  T0's own Def. 9.3 pieces). Nothing else in L23 depends on it.

**What the slope clause needs (not done).**
- (S-inst) A slope-carrying (R2): along the trace, the actual members' slope differences are the Lemma 7.3 instance
  offsets (T4: Y - X slope = (-i)^s a_i0 with Y = X + i^s v_i0; the T4/T5 parent placements with (-i)^s (a_i0 ± a_0i)/2).
  (M64 correction, L27 SINST.md: the slope offsets rotate by (-i)^s, not i^s, since a(C,P) = -i a(P,C); the two agree
  at even s. The precise statement below and the M61 scripts already use (-i)^s.)
  This is an induction along the trace, like L21's Lemma 0 steps (JC: "Q = P shifted by ±v_i, slope ±a_i").
- (S-id) Given (S-inst), the clause at 11.21 (a)-(c) is an identity in Q's (v, a) vectors per combination:
  slope(partner) - slope(S_i) = (instance slope offset of the owner) + (Def. 9.3 offset inside the owner) - (Def. 9.3
  offset inside U) = A_{C(S_i)}(r_i e_i). Since a_i0 = A_C v_i0 (Lemma 5.2; [cert] L101 to 1500), this needs Q's
  a-vectors in each FE class (an a-vector class law; the successor rule acts on a by na = (c21 + i c32, c32,
  c13 - i c32)) and the parents' A_C.
- L21's `f1_ef4` certifies the whole clause on actual pieces to 600 (JC 2.27). The proof needs (S-inst), which
  belongs with whoever owns the trace's slope bookkeeping (L21 JC / L27). It is not in L23's (R2) matcher.

### 11.23 M61: (EF-4) lattice and slope clauses with Annals' figure slopes [cert to 1500] (`annals_ef4_slope2.py 1500`, log `annals_ef4_slope2_1500.log`; mutant `annals_ef4_slope2_mut_600.log`)
**Slope assignment.** 11.22 showed G(q)'s pieces have no slopes from q's hierarchy. Annals assigns them figure slopes
(annals_96sym's header; e.leftdecomp, Lemma 9.6), relative to h0:
- T_i^±: Def. 9.3, ±(a_kj + i a_kj)/2;
- R_i^t: the T piece's slope ± a_0k / a_0j, with a_0k = -i a_k0 (Lemma 5.1(c));
- Q/S and the Def. 9.3 subtiles of members: Def. 9.3 inside the piece.

**Checks at every terminal face (Ford/Diamond Q, Ford U with a same-sign split), all q <= 1500, both orientations,
--unit:**
- (S-inst) [cert]: the members' slope differences are Lemma 7.3's instance offsets under the TWIN rule (v -> a,
  i^s -> (-i)^s, v_0i = i v_i0 -> a_0i = -i a_i0), with Q's real a-vectors. In T4: slope(Y) - slope(X) = (-i)^s a_i0
  and slope(Z) - slope(X) = (-i)^s (a_i0 + a_0i)/2. In T5: the two parent offsets. Faces: Ford T4 8,176, Ford T5 536,
  Diamond T4 200, Diamond T5 8; 0 failures.
- LAT [cert]: C(P_i) = C(S_i) =: C and r_i e_i ∈ Λ_C. SLOPE [cert]: slope(P_i) - slope(S_i) = A_C(r_i e_i). Split
  children: Ford T4 9,472, Ford T5 1,072, Diamond T4 256, Diamond T5 16; 0 failures.
- Second mutant (M63): A_C perturbed (off-diagonal + 1) in SLOPE fails everywhere at 600, T4 included (Ford T4
  3,392, Ford T5 432, Diamond 144 split children; log `annals_ef4_slope2_mutA_600.log`). So the T4 SLOPE check has
  teeth.
- Non-vacuity (mutant a_0k = +i a_k0, must fail): FAIL at 600 as expected. (S-inst) fails in 1,544 faces, and SLOPE
  fails at all 448 T5 split children. The T4 SLOPE clause is insensitive to this mutant: its partners are the owning
  parent tile or a piece of the other Q copy, and neither slope involves a_0k at the faces where they occur. So the
  mutant gives teeth only for T5 and (S-inst).
- Not covered here: the c4 = 0 centre's slopes. Those pieces are pieces of T0 itself, so they have real hierarchy
  slopes; that is L21's (CEN) domain and f1_ef4 certifies it to 600.

**Status of the (EF-4) slope and lattice clauses.**
- [cert to 1500] with figure slopes, at Ford/Diamond terminal faces.
- (S-trace), not checked here: the trace's actual members carry the figure slopes. For a T piece this is Def. 9.3. For
  an R tile it is Lemma 9.6's first statement (R_s^t is subtile-lattice adjacent to h0; REPORT 9.3 [proved] for the 12
  placements), applied through the trace. This is the trace bookkeeping of 11.22 and stays with L21/L27.
- (S-id), the proof of LAT/SLOPE for all q given (S-inst): not done. Plan: per 11.21 (a) combination, an identity in
  Q's (v, a) and the parents' A_C, using a_i0 = A_C v_i0 (Lemma 5.2) and UPRIME's (E') for pair vectors. A_C is not
  i-equivariant (A(iv) ≠ -i A v when tr A = 1/c ≠ 0), so the cancellation must go through the curvatures.

### 11.24 M62: (S-id), the (EF-4) lattice and slope clauses from the tile tables (`annals_ef4_sid.py 1500`, log `annals_ef4_sid_1500.log`; with `annals_ef4_sym.log`, `annals_ef4_c4z_600.log`, `annals_ef4_diam_1500.log`)
**Observation [cert, 11.23 data].** Every terminal partner relation with a non-unit circle C is an L-step with
P = the line: (Δcent, Δslope) = ±(v_{L0}(C), a_{L0}(C)). (At 600: 1,824 Ford T4 + 352 Ford T5 split children; the
rest have unit C.) So LAT and SLOPE follow from Lemma 5.2 once that step is proved.

**The argument.**
- TWIN [Annals' definitions; read in annals_odo]. Every slope offset used is the coefficient conjugate of the
  matching centroid offset, written as a Q(i)-combination of the quadruple's pair vectors (Q(i), not Z[i]: Def. 9.3
  has halves; M66, R20 NIT). This holds for Lemma 5.1
  (b) (v10 = v13 - i v21, a10 = a13 + i a21) and (c) (v_0i = i v_i0, a_0i = -i a_i0); for the successor rule (nv with
  -i, na with +i); for Def. 9.3 (±(v - iv)/2, ±(a + ia)/2); and for (S-inst)'s instance offsets (11.23).
- LINE [proved for c > 4, sympy on FE's four classes: v30 = g_C(-q i) = q u_L, u_L = 1 or i by the line; c <= 4:
  exact check on the base circles; [cert] 896 + 2 Ford circles to 1500]. A Ford circle's line vector is q_C u_L.
- PAIR [Annals' definition v_i0 = v(C_i, C_0), oriented by Lemma 5.1(c); [cert] 1,648 (C, Q) pairs to 1500, v and
  a]. v_{L0}(C) is the pair vector v(L, C) of any quadruple having L and C as parents: it is stored as v_LC if (L, C)
  is cyclic-consecutive, else -i v_CL. Its twin a(L, C) is a_LC or +i a_CL.
- EDIR [the tables, M62]. In 11.21 (a)'s table and the c4 = 0 table, every partner direction e is parallel to the
  canonical line axis (v30 = (q, 0); for c4 = 0, C1's). Also r = q_C. 0 exceptions. The frame map sends the canonical
  line axis to u_L (LINE for Q, resp. C1). So Δcent = ±q_C u_L = ±v_{L0}(C).
- INDEP [proved, sympy, 12 (class, placement) cases]. The stored pair vectors (v21, v32) of Q, and of X at the c4 = 0
  centre, are C-linearly independent as functions of (q1, q2): the coefficient determinant is ±i. So an equality of
  two fixed Q(i)-combinations of them that holds on an OPEN 2-dimensional subset of the cone q1 > q2 > 0 holds
  coefficientwise. Δcent and ±v(L, C) are such combinations (v(L, C) via PAIR and, at c4 = 0, the invertible
  successor rule).
  - **Cell step (M66, R20 referee_21 sec. 15, FIX 1).** On a ray r = q1/q2 = const the numeric equality alone does
    not determine the combination: there v21 = -(ir + 1) v32, and the formal combinations differ (R20
    `r21_indep_ray.py`, rays r = 3/2, 2, 3, 4, 5, and 10 at c4 = 0). What is used: in each table, every
    combination's outcome (which pieces are S_i, the owner and the partner) is the same on ALL cells, the rays
    included (`annals_ef4_sym.log`: the per-combination union over the 11 cells is a single outcome;
    `annals_ef4_c4z_600.log`: "cells agree: True" over the 21 cells). So the formal combination E for Δcent is one
    and the same on every cell. On an open cell (2-dimensional) the numeric identity E = ±v(L, C) holds on an open
    set, so INDEP makes it formal. Being formal, it then holds on the rays as well.
- **Conclusion.** Δcent and ±v(L, C) are the same formal combination, so by TWIN, Δslope = ±a(L, C) = ±a_{L0}(C) =
  A_C(±v_{L0}(C)) = A_C Δcent (a = A v: display e.ai0vi0 in Lemma 5.2's proof, c0 > 1, corrected a-base; units via 10.15(1); [cert] L101 to 1500). LAT: Δcent = ±v_{L0}(C) ∈ Λ_C. For a unit C
  (q2 = 1, Diamond), use a(P, C) = A_C v(P, C) for P in {lines, U}, REPORT 10.15(1) after R18-1, instead of Lemma 5.2.

**Status of (EF-4) after M62.**

| terminal kind | tile part | LAT | SLOPE |
|---|---|---|---|
| Ford Q (11.21 (a)) | [proved] | [proved] (EDIR + LINE + PAIR) | **[proved given (S-inst)]**; [cert to 1500] with figure slopes (11.23) |
| Diamond Q (11.21 (b)) | [proved] | [proved] (finite; unit C, Λ = Z²) | **[proved given (S-inst)]**: finite exact check in Q's a-vectors, 24/24 (`annals_ef4_diam.py`); other translates by J-invariance (10.15(1)) |
| ROOT4 (11.21 (d), M63) | [proved] (finite) | [proved] (finite; unit C) | **[proved given (S-inst)]**: finite exact check 24/24 (`annals_ef4_root4.py`); J-invariance |
| c4 = 0 centre (11.21 (c)) | [proved] | [proved] | **[proved]**: all pieces are T0's own Def. 9.3 pieces (twin by construction), no (S-inst) needed. VAL 216/216 to 600 with hierarchy slopes |

- (S-inst) and (S-trace): **L27 `lines/L27/SINST.md`** (a809d25) proves (S-inst) along every trace for all q via
  the twin map τ (v_xy -> a_xy, c -> conj c; its Lemma T: τ respects Lemma 5.1, the forest step and Def. 9.3), on
  ACTUAL members, [proved given its cited identity tables; referee R22 pending]; `sinst_check.py` checks actual
  member = configuration member at every level, 24,816/24,816 to 1500. So 11.24's "given (S-inst)" rows are proved
  given SINST. 11.23's figure-slope cert is corroboration only.
- This matches 11.24's own route: TWIN above is τ, so the slope identities follow from the position identities by
  applying τ, which is what INDEP + TWIN do; no separate a-vector class law is needed.
- Status tags: PAIR is Annals' definition plus Lemma 5.1(c), [cert]-corroborated. Lemma 5.2 is [cited] (Annals),
  [cert] L101.

### 11.25 M66: (EF-4) clause 1 (U Ford, x a same-sign seam end at terminal states): census and own traces (`annals_ef4_trace.py 1500`, log `annals_ef4_trace_1500.log`)
Independent cross-check of L27 PCHAIN's (F'), written without reading `pchain_check.py`.

**Census (trace-free) [cert to 1500].** Clause 1 is NOT a property of all faces. At faces of G(q) with a non-generic
centre, the combinations that EXIST include:
- Ford, even-s T4, U the centre copy: one-owner (3,200 faces);
- ROOT4, even-s T4: opposite-sign (240);
- Diamond, even-s T4: opposite-sign (568 + 176 + 72);
- Diamond, odd-s T4 or T5: one-owner Diamond U (944 + 176 + 88).
So clause 1 is a statement about which faces the traces reach.

**Traces [cert to 1500].**
- Base states: every face of G(C0), C0 generic <= 1500, both orientations, --unit, whose ρ has its four squares in T0
  owned by three distinct level-1 pieces. That gives 12,304 base states (1,152 at 300, matching JC's junction count).
- Steps: annals_succ's canonical successor, unique at every step (0 errors), until the first non-generic centre.
  Trace lengths 0-6 generic steps.
- Terminal combinations reached, aggregated over face orbits:

| centre | kind, s | U | split | count |
|---|---|---|---|---|
| Ford | T4, s odd | centre copy (Ford) | same-sign | 4,256 |
| Ford | T5, s even | centre copy (Ford) | same-sign | 4,096 |
| ROOT4 | T4, s odd | centre copy (c = 4) | same-sign | 480 |
| Diamond | T4, s odd | centre copy (Diamond) | one-owner | 944 |
| Diamond | T4, s odd | parent (Diamond) | one-owner | 176 |
| Diamond | T5, s even | parent (Diamond) | one-owner | 640 |
| Diamond | T4, s odd | parent (c = 4 Ford) | same-sign | 128 |
| Diamond | T5, s even | parent (c = 4 Ford) | same-sign | 1,584 |

- Only odd-s T4 and even-s T5 are reached; no even-s T4 face is ever a terminal. So no one-owner Ford terminal and no
  ROOT4 opposite-sign terminal is reached. That is PCHAIN's mechanism.
- Ford + ROOT4 terminals: 8,352 + 480 = **8,832**, all same-sign, equal to pchain_check's 8,832.
- Diamond-centred terminals: **3,472, equal to pchain_check's 3,472** (PCHAIN sec. 3; read after this run). That is
  1,712 with U the c = 4 Ford parent (same-sign; clause 1 holds there directly) and 1,760 with a one-owner Diamond U,
  which continue by L24 10.4. PCHAIN's "(E1) 96 / (E2) 1,672" classifies the Y_D exits, a different count; it is not
  a total.
- The c4 = 0 centre is not a face; clause 1 there is 11.21 (c) ([proved]; L21 c4z3 CEN).

**Coverage of PCHAIN sec. 1 step 6 (read after the run), by terminal kind.**
- Ford centre, c > 4: covered. Step 6 = CLAIM P + the parity rows of 11.21 (a) + DT2's parity; my traces agree
  (8,352, only odd-s T4 / even-s T5).
- **ROOT4 centre (c = 4; 480 of the 8,832): a citation gap.** Step 6 cites 11.21 (a) "[proved for all q]", but (a)'s
  cells are r > 1 (c > 4). The c = 4 case is 11.21 (d) (`annals_ef4_root4.py`) and R21's `r22_ef4_c4ford.py`. There
  CLAIM P holds (U is the Q copy in all 24 U-cases) and the parity dichotomy holds in the form "odd-s T4 / even-s T5
  -> same-sign (12/12); the other parity -> **opposite-sign** (12/12)", not one-owner as PCHAIN's Remark says for c > 4
  (M66 PARITY gate). The conclusion of step 6 is unchanged, since the chain only uses the first parity class.
- **Diamond centre with U the c = 4 Ford parent (1,712 of the 3,472 Diamond-centred terminals): not named in PCHAIN.**
  Step 5 treats a Diamond terminal as "A_n a Diamond at a pole (DT1) -> L24 10.4". In these terminals U = A_n is the
  c = 4 Ford parent of the c = 12 Diamond Q (11.21 (b)), and U itself splits at x, same-sign. 11.21 (b)'s finite
  table covers it: same-sign exactly for odd-s T4 / even-s T5 (12/12), opposite-sign otherwise (12/12), with both
  partners. Either step 5 or step 6 should name this case and cite 11.21 (b).
- c4 > 0 base: covered as PCHAIN says. The base states here are all junction faces (12,304), Ford A included, and
  the chains end same-sign with no exception. The c4 = 0 centre is 11.21 (c).
- Left open for clause 1: nothing beyond PCHAIN's own cited inputs (DT2(b), DT1, canonical (R2), P1/P2/P4, L24 10.4)
  and the two citation fixes above (ROOT4 -> 11.21 (d); Ford-U Diamond terminals -> 11.21 (b)).

### 11.26 M69: FD-ID, the sec. 9-10 odometer of a Ford/Diamond circle is the sec. 4 one [proved] (`annals_fdid.py 1500`, log `annals_fdid_1500.log`; mutant `annals_fdid_mut_300.log`)
**Statement, as N0 / N17 of PROOFMAP consume it** (LAP 2 proof of W, LAP 6.1 FD base, LAP 8.5 FD-SG; R12 F4).
Let C be a Ford or Diamond circle of B, h_C its sec. 9-10 canonical tile odometer (Lemma 9.10, `annals_odo.build`)
and g_C its Lemma 10.1 extension. Define the base circle C*:
- C* = C if C is a left-line Ford circle (q², 1 + 2pq i) or on the Annals Diamond chain (2k(k+1), (2k²-1) + 2k(k+1) i);
- C* = ρC otherwise in the period, with ρ: z -> 2 + 2i - z, i.e. w -> c(2 + 2i) - w;
- in other periods, compose with the vertical period w -> w + 2ci.

Then there are:
- a rotation R of Z² (the identity for C* = C; the 90-degree rotation, i.e. tile vectors times εi, for ρ);
- t ∈ Z²;
- an integer-valued polynomial Q of degree <= 2 with **traceless** Hessian H: H = 0 in the base frame, H_ρ =
  [[1, 1], [1, -1]] for ρ, plus k·J for k vertical periods, J = [[0, 1], [1, 0]];

such that
- g_C(R x + t) = g*(x) + Q(R x + t) on Z², where g* = g_pq (Lemma 4.1) or g_k (Lemma 4.5) of C*;
- the Def. 9.3 subodometers of h_C are the images of the sec. 4 pieces (E_i; the two C_{k-1} copies and the unit
  squares) under x -> R x + t.

**Uniformity over the hierarchy (M77, R27 referee_28 FIX 1).** For each frame class, (R, H) is common to C and to
every circle of C's Def. 9.3 hierarchy, its pieces at all depths and unit circles included. That is,
A_{C'} = R A_{C'*} Rᵀ + H for every such C'. The proof gives this:
- part A holds for every (c, w), units included;
- step 5 transports whole hierarchies.

LAP 8.5 step 3 and L27 CH 7.2 need this uniformity. The representation is not unique:
- a left-line Ford circle in period n can be read with C* = C, H = 0, or as a period translate with H = nJ;
- a unit circle is both left-line and right-line.

A consumer must use ONE representation for a whole hierarchy.

In the base frame, Q is integer affine. In general Q is a harmonic quadratic plus an affine function. That is all the
consumers use:
- Lap Q = tr H = 0, so Lap g_C = Lap g* transported (W, the FD base of LAP 6.1);
- ε and dev are differences G_S - g, in which Q cancels (LAP 8.5 step 3, [proved]).

R12's "up to affine terms" is exact only in the base frames. In the other frames the correct form is "up to a harmonic
quadratic plus affine".

**Proof.**
1. *Base frames, tile level.* g*|tile is a Def. 9.3 tile odometer of C* with the forest's data, in C*'s own
   coordinates: REPORT 9.6 (Ford, all p, q; Prop. 5.4 = minus the forest data, a30 erratum) and 9.7 (Diamond, all k)
   [proved; R18 referee_19 PASS WITH FIX, applied M50]. Tile odometers of one circle are unique up to odometer
   translation (Annals, sentence after Lemma 9.5 [cited]). So h_{C*}(x) = g*(x - t) + α·x + β with α ∈ Z², β ∈ Z.
2. *Base frames, global.* g_{C*} is the Lemma 9.2 gluing of the family {h(k, l)} of Lemma 10.1 (translates by
   Λ = span v_i0 with slopes a_i0) [cited]. g* obeys the same translation rules: Lemma 4.1 / 4.5's rules [cited], with
   Prop. 5.4 / 5.5's vectors, which are the forest's by step 1. So g*(· - t) + α·x + β is compatible with every member
   of the family, and Lemma 9.2's uniqueness up to an additive constant gives g_{C*} = g*(· - t) + α·x + β'.
3. *Transport lemma E* [proved, sympy, part E]. Let R be a 90-degree rotation and H symmetric. Transport a
   quadruple's data by v' = R v, a' = R a + H R v. Then Def. 9.3's centroid offsets ±(v - iv)/2 and slope offsets
   ±(a + ia)/2 transport exactly (centroid R c, slope R s + H R c) **iff tr H = 0**: the residual is proportional to
   tr H.
   - Pair vectors: H traceless means H(iw) = -i H(w), so H is conjugate-linear. The pair vectors are the twin
     (conjugate-coefficient) combinations of the v_i0, a_i0 (L27 SINST Lemma T). So the transport rule for the v_i0,
     a_i0 implies it for every pair vector.
4. *A-transport* [proved, sympy, part A]:
   - A_{ρC} - R A_C Rᵀ = H_ρ = [[1, 1], [1, -1]], for every (c, w);
   - the vertical period gives A' - A = J;
   - both H are constant, integer and traceless.
   With v' = R v (**R18, docs/referee_19.md sec. 6**, `analysis/referee_19/r19_rho_step.py`, by induction on the
   forest from the two c = 4 roots; REPORT 11.16 FE; M77 FIX 5, earlier miscited as "R19 referee_20 sec. 6") and
   a = A v, this gives a' = R a + H R v. That is R18's formula a' = εi(a - (1 + i) conj v) (part D: H_ρ(w) = (1 + i)
   conj w).
   - Where a = A v comes from (M77, R27 NIT 2): it is display e.ai0vi0 in the PROOF of Lemma 5.2, for proper
     quadruples with c0 > 1, and only with the corrected a-base below.
   - For unit children (pair vectors (P, U), P a line or the other unit) it is REPORT 10.15(1) after R18-1, or L27
     UPRIME sec. 5, not Lemma 5.2.
   - For the period it is REPORT 10.15(1) [proved; refereed R17]: (R, H) = (id, J).
5. *Transported tile odometers, by induction on curvature.* x -> h_C(R^{-1}(x - s)) + Q_H(x) is a Def. 9.3 tile
   odometer of ρC (resp. of the translate). Here Q_H(x) = (xᵀ H x + diag(H)·x)/2 is integer-valued.
   - Units: on one square the only invariant is the mixed difference. The transported one is (R A Rᵀ)_12 + H_12 =
     A'_12, by 4.
   - Step: by the induction hypothesis the transported subodometers are tile odometers of the transported parents.
     Their offsets are Def. 9.3's for the transported data, by 3 + 4. Q_H(x) - Q_H(x - t) is affine with integer
     gradient H t (+ diagonal terms), so the odometer-translation form is kept.
   - Then uniqueness (as in 1) and gluing (as in 2) give the global statement with Q = Q_H + affine.
6. Every Ford / Diamond circle of B is reached:
   - left-line Ford circles are in the base frame directly (9.6 covers every p coprime to q);
   - right-line Ford circles are ρ-images;
   - the Diamond circles of the period are the D_k chain and its ρ-image (both chains between the two unit circles);
   - other periods by J: this is step 5 with (R, H) = (id, J) and the data transport 10.15(1) (M78, R27 FIX 6). It is
     **proved**, not only symbolic. Numeric gate: one period in `annals_fdid.py`; three periods (-1, 0, +1, 4,191
     circle-instances) in R27's independent `r28_fdid_indep.py`.
   - **The sign of R (M78, R27 FIX 6).** On values and pieces, R and -R both work: Lemma 9.5's central symmetry makes
     the 180-degree flip invisible, and it maps E1 <-> E2, E3 <-> E4 (same circles). Only the ± labels fix it. With
     labels, ε = -1 (R = multiplication by -i, i.e. the -90 rotation, for ρ; R = id in the base frames), as in R18's
     e = -i. LAP 8.5 step 3 uses the labels, so consumers need this labelled R.
   ∎

**Gate [cert to 1500].** `annals_fdid.py` prescribes C*, the rotation class and H, and does not search over them.
For every Ford and Diamond circle with c <= 1500 (948 circles, R12's count), a candidate frame must pass three clauses
(the last two added in M78, R27 FIX 7):
- (V) values:
  - h_C - g* ∘ S^-1 is EXACTLY a polynomial of degree <= 2 with Hessian H on the tile's vertices;
  - in the base frame its gradient is an integer;
  - H = A_C - S A* Sᵀ (ties the numbers to part A).
- (P) subodometer clause: C's Def. 9.3 pieces (circle, squares) are the images of the sec. 4 pieces of C*
  (Ford: E1-E4 of Lemma 4.1; Diamond: the two T_{k-1} copies and four units of Lemma 4.5, union lemma asserted).
  - Keyed by circle, not size (M80, R27 NIT 5). Ford blocks carry their Farey parents (q_i^2, 1 + 2 p_i q_i i);
    Diamond copies carry D_{k-1}; the units (k-1,k), (-k,k-1) carry (1, 1+2i) and (k-1,k-1), (-k,k) carry (1, 1)
    (Lemma 4.5, REPORT 9.6: a - b odd gives the 1+2i unit). Circles of C* map by ρ in the ρ frame.
  - Before M80 the key was the size, so in the base frame, where (L) is a self-comparison, the gate could not tell the
    two Diamond unit circles apart. It now can: see `--mutunits` below.
- (L) label clause: C's labelled pieces (circle, sign, squares) are the transported labelled pieces of C*'s own build,
  with circles mapped by ρ.
  - In the base frame this compares C with itself: vacuous at R = id (base labels are 9.6 / 9.7, R18), but live
    against a wrong R.
  - The stored slot index is not compared: the two c = 4 roots store the line in different slots.

R is printed as the one the labels fix; exactly one rotation must pass all three clauses.

Results (`annals_fdid_1500.log`), all PASS:
- Ford base 449 and Diamond base 25: R = id, H = 0;
- Ford ρ 449 and Diamond ρ 25: R = **-90** (label-fixed), H_ρ.
- In every ρ case the +90 candidate passes values and pieces and is rejected by the labels alone (474/474).

Non-vacuity: all four classes present. Mutants, each RESULT FAIL (logs `annals_fdid_{mut,mutH0,mutrefl,mutsign,mutunits}_300.log`):
- `--mutant`, one value of every g* + 1: all 210 fail;
- `--mutH0`, ρ frames with H = 0: all 105 ρ circles fail, on values;
- `--mutrefl`, a reflection in place of the rotation: all 210 fail;
- `--mutsign`, R forced to the other sign: base 180 and ρ +90. All 210 fail, on the label clause alone.
  R27's base-frame 180° mutant, which passed the pre-M78 gate, now fails.
- `--mutunits` (M80, R27 NIT 5), the two unit circles swapped in the sec. 4 piece list: fails on clause (P) in the
  base frame and the ρ frame. All 20 Diamond circles fail (10 base, 10 ρ), and the 62 Ford circles with a unit Farey
  parent (31 base, 31 ρ).

Periods: one period here; other periods are proved by step 5 with (id, J) and checked numerically in R27's
`r28_fdid_indep.py` (periods ±1).

**Inputs and status.**
- FD-ID is **[proved]** for every Ford and Diamond circle, given:
  - REPORT 9.6 / 9.7 (R18);
  - the cited Annals statements: Lemma 9.2, the uniqueness sentence after Lemma 9.5, Lemma 10.1, the translation rules
    of Lemmas 4.1 / 4.5, Lemma 5.2;
  - R18's v-transport for ρ (docs/referee_19.md sec. 6; 11.16 FE);
  - **two base errata (M77, R27 FIX 4):**
    - (E1) Def. 9.3's unit base value is Im z = (A_C)_12, not the printed Im(z)/2 (REPORT sec. 2). Step 5's unit case
      is false with the printed value: the transported mixed difference is 1 - Im(z)/2, and the required one is
      (1 - Im z)/2 (R27 `r28_paper_checks.py` P5).
    - (E2) The base a-vectors are those forced by Lemma 5.1(d), not the printed a32 = 1, a21 = z, a13 = -1-z
      (REPORT sec. 2; annals_odo docstring).
  - Lemma 10.1's gluing family is in its PROOF (R27 NIT 1). Lemma 5.2's a = A v is in its proof, for c0 > 1 (NIT 2,
    as above);
  - 10.15(1) for the period.
- **Status: [proved, 11.26; R27 PASS, FIX 1-7 applied]** (docs/referee_28.md: PASS WITH FIX 7518eda; closed in sec. 10,
  fee6ab7, merged 587b17b, all gate runs IDENTICAL, R27's base-frame 180° mutant fails on labels for all 105 base
  circles. FIX 1, 4, 5 in M77; FIX 6, 7 in M78; FIX 2, 3 are other lines' files; NIT 5 (P keyed by circle) in M80).
- It replaces "[cited, implicit] + [cert]" in R12 F4, LAP 2 / 6.1 / 8.5 and PROOFMAP N8. 

### 11.27 M73: (EF-4) SLOPE at post-Diamond Ford splits, by the FD-ID closed-form route [proved given FD-ID (under referee)] (`annals_ef4_pdslope.py 1500`, log `annals_ef4_pdslope_1500.log`; mutant `annals_ef4_pdslope_mut_600.log`)
Independent of L27's τ + AFF route, which was not read (orchestrator's instruction).

**Statement.** Take every post-Diamond split (PROOFMAP N23b, L24 LAP 14.9):
- Q = D_k is a Diamond centre, k >= 2, either chain;
- U is a Q copy owning two squares at x, on an in-scope row (T4 with s odd, or T5 with s even);
- S_i is the split child at x, a unit (r_i = 1), e_i = s_i' - s_i, and P_i is its partner (L24: the unit member itself,
  or a level-1 unit piece of the other Q copy).

Then slope(P_i) - slope(S_i) = A_C e_i, with C = C(S_i) = C(P_i).

**Consumes.**
- FD-ID (11.26; under referee R27);
- (S-inst) (L27 SINST, R22);
- N23b's tile part (L24 14.9; under R25): the patterns, case constancy in k, and positions affine in k;
- AFF (10.12): a Diamond chain's vectors are affine in k;
- A_C of the unit circles (annals_odo.AC).

**Proof.**
- *Member slopes.* (S-inst) gives the instance offsets in Q's a-vectors, with (-i)^s rotation.
- *Piece slopes inside a member M* (a Q copy). A piece's Def. 9.3 slope is the average gradient of M's odometer over
  the piece (annals_odo.slope). By FD-ID that odometer is the transported closed form g_k (Lemma 4.5) plus a harmonic
  quadratic plus an affine function. The affine part cancels in slope(piece) - slope(M). So
  slope(piece) - slope(M) = avg grad F_M(piece) - avg grad F_M(M), with F_M the FD-ID function, computed exactly.
  - This is how both the S_i (inside U, at the end of the pole-to-pole descent) and the level-1 partners get their
    slopes. No Def. 9.3 offsets are telescoped down the k-level tower.
- *(L1) [proved, sympy].* On a unit square with lower-left corner (a, b), the closed form
  |x0|(|x0|-1)/2 - floor((x0-x1)²/4) has average gradient ((a+b)/2, (a-b)/2), plus (1, 0) when a <= -1. It does not
  depend on the parity of a - b. Its average over T_k is (k/2)(1 - i) (9.7). Since M79 the script asserts these exact
  formulas in all four cases, not only degree <= 1 (R27).
- *Other periods (M79, R27 NIT 4).* The enumeration covers one period. Under the period shift, A_C -> A_C + J and
  a -> a + Jv for every circle (REPORT 10.15(1) [proved; R17]), and Def. 9.3's slope offsets transform as J applied
  to the centroid offsets. So slope(P) - slope(S) - A_C(cent P - cent S) is unchanged, and the SLOPE clause holds in
  every period.
- *Lift to all k.* On each (pattern, child, parity of k) class:
  - positions are affine in k (N23b, AFF);
  - each L1 sign variable a(k) is affine and keeps its sign for all k >= 3 (SIGNGATE: fitted, verified at every k,
    and a(3) and the slope agree in sign);
  - the quadratic parts contribute H·Δcent (affine);
  - the (S-inst) offsets are affine (AFF), and A_C e is constant.
  So the SLOPE residual is affine in k on each class. It is 0 at every k checked, and each class has >= 2 values
  with k >= 3 (LIFTGATE). Hence it is 0 for all k >= 3. k = 2 is checked directly.

**Results [cert to 1500 for the instances; the lift as above]:**
- 300 post-Diamond splits (L24's in-scope count at 1500), 600 SLOPE checks, all PASS:
  - T4 s odd, partner a level-1 unit piece of a Q copy: 200;
  - T4 s odd, partner the unit member: 200;
  - T5 s even, partner the unit member: 200.
- 48 (pattern, child, parity) classes; LIFTGATE and SIGNGATE PASS.

Mutant (r off by one, A_C (2e)): FAIL, 270 of 360 checks at 600. The 90 survivors are T5 checks with A_C e = 0. There
the unit circle's A_C = [[1, 0], [0, 0]] annihilates the vertical e, so no r can be detected; the check is
correspondingly weaker on those rows.

**Scope (M74, R25 referee_26), extended in M75.**
- As first committed, 11.27 covered only the Q-copy case, U = A_n a Q copy (L24 14.9 / ef4diam's case).
- In 816 of the 1,760 post-Diamond terminals at 1500 (all 640 T5 included), A_n is the big Diamond parent D_{k-1}.
- **M75 extends the script to that case.** U may be the big-parent member (the c = 4 Ford tile at k = 2). Its slope
  pieces come from its own FD-ID function, by the same route.
- Results at 1500:
  - big-parent case: 300 splits, 600 SLOPE checks, all PASS (T4 s odd 200; T5 s even 400). All partners are at depth
    <= 1: the unit member, or a level-1 unit piece of a Q copy;
  - Q-copy case: unchanged, 300 / 600;
  - LIFTGATE: 96 classes; SIGNGATE PASS;
  - mutant: 540 of 720 checks FAIL at 600 (the survivors have A_C e = 0).
- The big-parent lift consumes the big-parent tile part's case constancy and affine positions. That is ⚠CERT to 1500
  (R25), with a proof in progress (L24).

**Count reconciliation and coverage gate (M76).**
- The 300 + 300 are DISTINCT cases: one per (Diamond centre Q with c <= 1500, instance kind, s, member circles, U's
  circle), enumerated at pattern level.
- The chain counts 944 (Q copy) + 816 (big parent) = 1,760 are post-Diamond chain TERMINALS with multiplicity. Many
  junction bases end at the same terminal face: annals_ef4_trace's 12,304 chains to 1500, and L27 / R25's counts.
- COVERAGE gate (`annals_ef4_pdslope.py`, log): every one of the 1,760 chain terminals is mapped to its enumerated
  case, and all are covered: 944 + 816 -> 600 distinct cases, PASS. A missing case fails the run.
- **Geometric key (M79, R27 FIX 8).** The M76 key (Q, kind, s, sorted member circles, U's circle) was not injective
  by construction: it dropped the T5 parent order and all positions. The key is now geometric: (Q, kind, s, the set of
  members as (circle, translation relative to the centre copy X), x relative to X, U's circle and translation).
  Injectivity holds **by construction**: the key carries the full relative geometry, so it is injective for all c,
  not only at the data. All 1,760 terminals are covered, PASS.
- **Injectivity gate (M81, R27 NIT 6; rebuilt M82, R27 NIT 7).** Injectivity holds by construction (above). The
  gate checks it as follows, and claims no more.
  - History: the M79 gate was vacuous (NIT 6: the `weak` mutant passed). The M81 checks were circular (NIT 7): the
    reference geometry was the key expression itself, so R27's `zeroT` mutant passed.
  - **Key-independent geometry (M82).** On both sides each instance's geometry is computed from its square sets:
    - translations: (min square of the piece) − (min square of its circle's tile at translation 0), relative to the
      centre copy X;
    - x: the unique common vertex of the three square sets; U: the piece with exactly 2 of the 4 squares at x.
    - Circles: squares do not name the circle. Every one of the 1,600 tile shapes (c > 1, c ≤ 1500) is shared by two
      or more circles of the same c (printed in the log). So the circle is the piece's own record (the enumerated
      tile; the chain configuration's META), never read from the key, and is checked against the squares: they must
      be that circle's tile shape, and a one-square piece must be recorded as a unit. Which unit is not checked from
      the square. REPORT 9.6's rule (a − b odd iff the upper unit) holds in each Diamond's own sec. 4 frame (T_k
      centred at (0, k)) and in any placement with t1 + t2 even, and reverses when t1 + t2 is odd. pdslope places
      pieces at offsets such as (k+1, k), and many of its one-square pieces are Ford units, where 9.6 / 9.7 say
      nothing (R27 sec. 13, 9a8c8c9). Imposed naively in pdslope's absolute coordinates, it gives 300 failures, as
      it should. A parity check here would first have to pull each Diamond unit back to its own sec. 4 frame, and
      coverage does not need it: labels come from the forest records. annals_fdid applies the rule in the C* frame,
      where it is correct.
  - Checks, each failing the run:
    - len(ENUM) = the number of splits checked (600 = 600), and no key seen twice, whatever its label;
    - geometry(enumerated case) = geometry(chain terminal) for every chain terminal its key matches;
    - decode(key) = the square geometry, on all 600 enumerated splits and all 1,760 chain terminals (decode reads
      members with translations, x, and U with translation back off the key);
    - the square geometry is recovered on every case.
  - Results (`annals_ef4_pdslope_1500.log`): all PASS, exit 0; coverage 1,760 → 600 unchanged.
  - Mutants (logs `annals_ef4_pdslope_{mutzeroT,mutweakkey}_1500.log`), each exit 1, RESULT FAIL:
    - `--mutzeroT`, translations zeroed in the key on both sides: decode ≠ square geometry on all 600 enumerated keys
      and 132 distinct chain keys. The count and duplicate checks still pass, so they alone could not catch it.
    - `--mutweakkey`, the pre-M79 key on both sides: decode fails on the same 600 + 132.
  - What remains outside the gate: the circle labels of c > 1 pieces of equal shape, and which unit a one-square piece
    is, rest on the pieces' own records (shape-checked), not on squares.

**What the lift consumes (M76, R25 referee_26 sec. 8).** It needs, per (pattern, child, parity) class: the same
pieces (S_i, the partner and its depth) for all k, and positions affine in k.
- Q-copy classes: L24 14.9 items 4-5's case constancy (ef4lift, z3 over k), proved for all k.
- Big-parent classes: L24 5f646bf (24 patterns, z3 over k).
- Both: the tile-part input is L24 5f646bf + 9f4d1da, **R25 PASS** (docs/referee_26.md sec. 10) (M79 update).
- SIGNGATE (sign stability of the L1 variables) is this script's own check. It is proved from the affinity, given the
  above.

**Status.** (EF-4) SLOPE at post-Diamond splits, both cases: **[proved; R27 PASS WITH FIX (docs/referee_28.md secs.
8-9, dced18a), fixes applied M79]**. It rests on FD-ID (11.26, R27 PASS, FIX 1-7 applied), (S-inst) (SINST,
R22), the tile part (L24 5f646bf + 9f4d1da, R25 PASS), AFF (10.12), and 10.15(1) for the other periods., plus the other inputs
above. LAT is trivial (units, Λ = Z²). Together with N23b's tile part (under R25), post-Diamond (EF-4) is complete
modulo those referees. This is a second route to L27's; the two have not been compared.

## 8. Impact on the project

- **c <= 1500.** Everything the general-circle proof cites from Annals secs. 5-10 is now [cert] for all 4024
  circles, by running the paper's own construction:
  - tiling;
  - Lap pattern = Lap of an integer odometer (extending L20's crosscheck from 600 to 1500);
  - Lap <= 1, web = 1, Lemma 10.3, the k <= 1 rule, Lemma 10.1.

  Together with L20's G1-G5 certificate to 1500 and Lemma 4.4, this gives (a2) for every circle with c <= 1500
  (previously c <= 600).
- **General c.**
  - Lemma 7.3 / Thm 7.4 / sec. 6: proof correct with fixable gaps (secs. 5-6). Risk low.
  - Secs. 8-9 (existence of the integer tile odometers and their gluing): proof read, gaps fixable, typo-level
    errata in the base data. Risk low-moderate.
  - **Lemma 10.3 and the web remark's companion (Lap <= 1 in the interior):** published proof invalid, and Lemma
    10.2 false as stated. Risk **high** until a new proof exists. This affects (a1) (superharmonicity of g_C) for
    general c as well as (a2).
  - The web remark itself has a valid proof after the 3.3 fix.

## 9. Files

| file | what | runtime |
|---|---|---|
| `annals_odo.py K [--compare-gtiles] [--paper-base]` | secs. 5, 9, 10 run literally: tile odometers, global odometer, L72, BASE, E96, SLOPE, L101, WEB, L103, K01, SUP, DEG | 1500: 2 min |
| `annals_odo_1500.log`, `annals_odo_600.log`, `annals_odo_paperbase.log` | logs (PASS; PASS; FAIL as expected with the printed base) | |
| `annals_web.py K` | Lemma 10.2 test, proof-of-10.3 audit, WELLDEF | 1500: 6 min |
| `annals_web_1500.log`, `annals_web_300.log` | logs | |
| `annals_moreover.py K` | Lemma 9.8 Moreover clause and the recursion to the base case | 1500: 2.5 min |
| `annals_moreover_1500.log` | log | |
| `annals_96.py K` | Lemma 9.10 adjacency claims | 1500: 20 s |
| `annals_96_1500.log` | log | |
| `annals_tiles73.py K [--fig tile4.tikz] [--shard i n]` | Lemma 5.1, T1-T6, Claims 7.5-7.7, 7.9, L^+ path, Thm 7.4, Lemma 6.1 side conditions, figure signature | 1500: 4 shards x 11 min |
| `annals_tiles73_1500.log` | log | |
| `annals_fd.py QMAX KMAX [K]`, `annals_fd_1500.log` | sec. 4 Ford/Diamond odometers run literally; vs sec. 9-10; symmetry reduction at pattern level | 38 26 1500: 1 min |
| `annals_fordid_sym.py`, `annals_fordid_sym.log` | Ford sec. 4 odometer is a Def. 9.3 tile odometer: symbolic proof (needs sympy); Prop. 5.4 erratum | seconds |
| `annals_diamond_sym.py K`, `annals_diamond_sym_60.log` | Lemma 4.5 consistency, Lemma 4.6 boundary clause per signature (sympy) | 60: seconds |
| `annals_diamondid_sym.py`, log | diamond sec. 4 = Def. 9.3, symbolic | seconds |
| `annals_diamond_krule.py K`, `annals_diamond_krule_100.log` | diamond: Lemma 4.6 formula = Lemma 10.3 k-rule | 100: seconds |
| `annals_s81.py K`, `annals_s81_1500.log` | S81's hypothesis: string endpoints never adjacent | 1500: 10 s |
| `annals_diamond_stab.py K`, log | completeness of the diamond signatures (arrangement bound K* = 4) | seconds |
| `annals_diamond_krule2.py`, log | diamond k-rule for all k (K* = 5) | seconds |
| `annals_cross_sym.py K`, `annals_cross_sym_1500.log` | (CROSS) for all i: ALPHA, MOVE, BASE, CONE symbolic (sympy), UNI and MOVEN on all instances | 1500: 5 s |
| `annals_crit3.py K`, `annals_crit3_1500.log` | L27's exact criterion 3 on all instances | 1500: 5 s |
| `annals_s81_c1.py K`, `annals_s81_c1_1500.log` | Lemma 8.1 for c_i = 1: no 4-grid string (literal statement false); G1 fix: uniqueness, concatenation, UNI | 1500: 5 s |
| `annals_stringpair_c1.py K`, `annals_stringpair_c1_1500.log` | l.stringpair step of 9.8 for c_i = 1 with G1 strings: RS, IN, SP, ENDP, SUB, NB | 1500: 20 s |
| `annals_96fd.py K`, `annals_96fd_1500.log` | Lemma 9.6 pairs by kind, conclusion, contact type, compatibility (L25's counterexample, independent code) | 1500: 1 min |
| `annals_unitL.py`, `annals_unitL.log` | R14-5: unit-odometer left-lattice adjacency, BASEA, compatibility (sympy) | seconds |
| `annals_96diamond.py K`, `annals_96diamond_1500.log` | Lemma 9.6 at Diamond circles for all k: AFF (sympy), PAT, REL, NOREL, SEP, SHAPE | 1500: 16 s |
| `annals_96ford.py K`, `annals_96ford_1500.log` | Lemma 9.6 at Ford c > 4: edge pairs mapped to the 96sym identities (RMAP, SMAP), layout = figure minus line pairs (COMP) | 1500: 24 s |
| `annals_fordseam.py K`, `annals_fordseam_1500.log` | Ford seam lemma: LAYOUT, LATTICE, seam ends, LEFT and RIGHT outside owners, relations (for (DF)) | 1500: 50 s |
| `annals_96fordunit.py K`, `annals_96fordunit_1500.log` | P7: Lemma 9.6 at Ford circles with a unit parent, all q (AFF, PAT, REL, corner-only, SEP; exact block criterion) | 1500: 19 s |
| `annals_75sym.py`, `annals_75sym.log` | P1: Claim 7.5 triples = T4/T5 instances for Q1/Q2, symbolic, linear in (v21, v32) | seconds |
| `annals_76sym.py K [fig] [--mirror] [--unit]`, `annals_76sym_600.log`, `annals_76sym_mirror_600.log`, `annals_76sym_mirror_unit_600.log`, `fig_tile5_adjacency.txt` | P2: Claim 7.6 restricted: VAL of Q/S offsets vs real placements; C2/C3 triples = T4 instances for Q2 | 600: 30 s |
| `lemma61_harness.py NMAX`, `lemma61_harness_8.log` | P5 harness: Lemma 6.1 on all one-tile periodic configurations n <= 8, IND vs EDGE footprint conventions; certificate of falsity under IND | 8: 26 s |
| `lemma61k_harness.py NMAX K` (env CONV=EDGE/IND), `lemma61k_harness_7.log`, `lemma61k_harness_IND_6.log` | P5 harness with k <= 2 tiles per period, geometric E, combinatorial P.graph; 6.1-EDGE and 6.1* | 7: ~10 min |
| `annals_pa1_c1.py K`, `annals_pa1_c1_600.log` | (PA_1) at c_i = 1: interior string tiles are unit pieces of C_i, for G1 / G1' / per circle | 1500: slow |
| `annals_unitstep.py K`, `annals_unitstep_1500.log` | unit string slope relation (L*) incl. the 1-i step: BASE exact at c0 = 4, CERT along all unit strings | 1500: ~2 min |
| `annals_77graph.py`, `annals_77graph.log` | P3: Claim 7.7 quotient graph is a triangulated torus (M35: lift simplicial, connected, orientable); P4: rho source for every face orbit (machine-readable) | seconds |
| `annals_rho.py K [--down] [--mirror] [--unit]`, `annals_rho_600.log`, `annals_rho_down_600.log`, `annals_rho_mirror_600.log`, `annals_rho_mirror_unit_600.log` | P4 vertex positions: rho(F) per circle and face orbit (machine-readable), uniqueness checked | 600: 1 min |
| `annals_t12.py`, `annals_t12.log` | M33: SYM (R-offsets rotate under x i, exact) and RING (cluster neighbours in G = the 12 R's), closing the T1 (i=1) and T2 gaps of sec. 5.3 | seconds |
| `annals_mirror_sym.py`, `annals_mirror_sym.log` | M34: P1/P2 symbolic under the mirror genealogy (v23 = -i v32), relabelled figure; control | seconds |
| `annals_ef4.py K`, `annals_ef4_600.log` | M54: (EF-4) trace-free tile part at every same-sign Ford split face (1,984 at 600, 0 failures) | 600: 10 min |
| `annals_ef4_sym.py`, `annals_ef4_sym.log` | M58: (EF-4) tile part at Ford Q for all q: 32 instance combinations x 11 ratio cells; CLAIM P (U is a Q copy); both partners | 1 s |
| `annals_ef4_diam.py K`, `annals_ef4_diam_1500.log` | M58: (EF-4) tile part at the two c = 12 Diamond Q (finite; all instance combinations from the real tiles) | 1500: 1 min |
| `annals_ef4_c4z.py K`, `annals_ef4_c4z_600.log` | M58: (EF-4) at the c4 = 0 centre: w' derived (sympy, 12 cases), ratio cells (21), one partner per split; VAL 108 real centres | 600: 3 min |
| `annals_ef4_scope.py K`, `annals_ef4_scope_600.log` | M58: scope record: the M54-form partner identity fails at 528/840 generic-centre splits (not terminal; recorded negative); 0 failures at terminal faces | 600: 10 min |
| `annals_ef4_slope.py K`, `annals_ef4_slope_600.log` | M59: recorded fact: all 10,080 R tiles of G(q) at 600 are L = iΛ translates of T pieces, none a Λ translate; G(q) cannot supply slopes | 600: 2 min |
| `annals_ef4_slope2.py K [--mut]`, `annals_ef4_slope2_1500.log`, `annals_ef4_slope2_mut_600.log` | M61: (EF-4) (S-inst), LAT, SLOPE at terminal faces with Annals' figure slopes, 0 failures to 1500; mutant (a_0k = +i a_k0) fails as expected | 1500: 30 s |
| `annals_ef4_sid.py K`, `annals_ef4_sid_1500.log` | M62: (S-id) inputs: LINE (sympy, 4 classes; cert 898 Ford), INDEP (sympy, 12 cases, Q and c4 = 0 X bases), PAIR (cert 1,648, v and a) | 1500: 1 min |
| `annals_ef4_root4.py K`, `annals_ef4_root4_300.log` | M63: (EF-4) at the two c0 = 4 ROOT centres (finite, real tiles): partners, LAT/SLOPE given (S-inst) | 300: 5 s |
| `annals_ef4_gate_mut.sh`, `annals_ef4_gate_mut.log` | M65: cell-gate non-vacuity: dropping all breakpoints makes `annals_ef4_sym.py` FAIL | 5 s |
| `annals_ef4_trace.py K`, `annals_ef4_trace_1500.log` | M66: (EF-4) clause 1: trace-free census of non-generic-centre faces; own traces from 12,304 junction bases to 1500; 8,832 Ford/ROOT4 terminals, all same-sign | 1500: 1 min |
| `annals_fdid.py K [--mutant \| --mutH0 \| --mutrefl \| --mutsign \| --mutunits]`, `annals_fdid_1500.log`, `annals_fdid_{mut,mutH0,mutrefl,mutsign,mutunits}_300.log` | M69: FD-ID: transport lemma E, A-transport (rho, period), R19 data transport (sympy); prescriptive gate on all 948 FD circles to 1500; mutant fails | 1500: 20 s |
| `annals_ef4_pdslope.py K [--mutant \| --mutweakkey \| --mutzeroT]`, `annals_ef4_pdslope_1500.log`, `annals_ef4_pdslope_mut_600.log`, `annals_ef4_pdslope_{mutweakkey,mutzeroT}_1500.log` | M73: (EF-4) SLOPE at post-Diamond splits via FD-ID closed forms; L1 (sympy), LIFTGATE, SIGNGATE; 600/600 to 1500; mutant fails | 1500: 20 s |
| `annals_ef4_slope2_mutA_600.log` | M63: second mutant of `annals_ef4_slope2.py` (--mutA, A_C perturbed): fails in T4 and T5 | 600: 10 s |
| `annals_r2_rot.py K`, `annals_r2_rot_600.log` | M49: (R2) even-s T4 via the rotated complex K' (weak form) | 600: 10 min |
| `annals_r2_nest.py`, `annals_r2_nest.log` | M49: one-level nesting identities for even-s T4: recorded NEGATIVE (straddles deeper) | seconds |
| `annals_r2_sym.py`, `annals_r2_sym.log` | M48: (R2) input (a): every T4/T5 parent-tile placement = Def. 7.1 piece + integer L-combination (24 exact identities) | seconds |
| `annals_r2.py K`, `annals_r2_600.log` | M46: (R2) source-triple structure in Q's L-cell complex: families, parent tile = L-cell, even-s T4 nesting patterns | 600: 10 min |
| `annals_fordframe.py K`, `annals_fordframe_1500.log` | M44: Ford frame equivariance (FE): class law CL by successor rule (24 cases, sympy), EQ (12 cases), VAL 896 circles in 4 classes | 1500: 1 min |
| `annals_diamondbase.py K`, `annals_diamondbase_1500.log` | M43: Diamond base T1-T5, Thm 7.4 for all k (discrete rectangles in rotated coords, affine bounds, K0 = 7, stretching-lemma check 0 diffs) + VAL both chains | 1500: 3 min |
| `annals_fordbase.py K`, `annals_fordbase_1500.log` | M40-M41, M45, M57: Ford base T1-T6, Thm 7.4 by ratio cells (11 cells, exact breakpoints) + VAL vs real Ford tiles (pieces, v, double decomposition, R/T4/T5 by frame type); T6 vertex sense fails by 4 corners (recorded); M57: eta = +1 double flip fixed (448/448), DD counter 9,024 under accepted maps | 1500: 5 min |
| `annals_79.py K`, `annals_79_600.log` | M35-M37: Claim 7.9 repair: SYM (both triples exact T5 in all six tangency orders), touching + (R) cert | 600: 1 min |
| `annals_succ.py K [--unit]`, `annals_succ_600.log`, `annals_succ_unit_600.log` | M29-M32 successor-face matcher: canonical T4/T5 successor of every face, as a face of G(Q), checked piece by piece; junction self-test; mirror-circle relabelling | 600: 3 s |
| `lemma61_cutvertex.py NMAX`, `lemma61_cutvertex_7.log` | P5 risk step: cut-vertex/contiguous-cell lemma on Claim 7.7's G, all disk sets <= 7, plus annulus mutant | 7: 2 min |
| `s81_check.py N T`, `s81_check.log` | S81 on the standard triangular lattice: Annals' form false, corrected form cert | seconds |
| `annals_s81_inst.py K`, `annals_s81_inst_1500.log` | Lemma 8.1 instances: T_i^- on the string, concatenation, all circles to 1500 | 1 s |
| `s81_fringe.py N`, `s81_fringe.log` | (F) left-fringe characterisation of strings, standard lattice | seconds |
| `annals_96sym.py tile4.tikz`, `annals_96sym.log` | Lemma 9.6's hand check, symbolic (all c) | seconds |
| `annals_strings_sym.py`, `annals_strings_sym.log` | Lemma 8.1 offsets (sign typo), Lemma 9.7 decomposition for i = 1, 2, 3, symbolic | seconds |
| `annals_t1x.py K`, `annals_t1x_1500.log` | T0 \ (T_1^+- \ Q) is a disc (overlapping-index T1, used by L21 R2_upper) | 1500: 1 min |
| `USES.md` | M5: every use of Annals secs. 5-10 in L20, L21, L24, with status | |
| `annals_fig.py K tile4.tikz` | 18-tile layout vs Annals Fig. f.righttile | |
| `annals_fig_1500.log` | log | |

The figure source `tile4.tikz` is read from the arXiv tarball at run time. It is not committed (paper content).
All scripts use exact integer and rational arithmetic.
