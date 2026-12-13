# L25: chain existence for K2 and (M) (the combinatorial inputs of the Lemma 10.3 repair)

Brief: `docs/lines.md` sec. L25; referee 12 sec. 2.4, open inputs 1 (K2) and 3 ((M) in chain form).
Source: Levine-Pegden-Smart, arXiv 1309.3267 (latest version, `gamma.tex`), read in a scratch directory outside the
repo ("Annals"). Numbering as in LAP.md / referee 12: Def. 7.1 `d.T0`, Lemma 7.3 `l.tiling` (T1-T6), Thm 7.4
`t.Lambdatiling`, Claims 7.5 `c.outtouch`, 7.6 `c.doubledecomp`, 7.7 `c.applytop`, 7.9 `c.isolatetwin`; Lemmas 8.1
`l.boundarystring`, 8.2 `l.stringpair`; Def. 9.3 `d.O0`, Lemmas 9.6 `l.induct-adjacency`, 9.7
`l.odomboundarystring`, 9.8 `l.otile`, 9.10 `l.hasodom`; Lemma 10.2 `l.web`; Lemma 6.1 `l.topological`.

Labels: **[proved]** proof written here; **[cert]** finite computation (script, range, log); **[cited]** Annals
statement (number + label), checked against the LaTeX; **[conjecture]** open. "Generic" = neither Ford nor Diamond.

## 0. Dependency ledger (revised; supersedes the earlier summary)

Labels: **[proved]** = proof written here, every step; **[proved mod X]** = proof written here, using the cited
statements X; **[cited]** = Annals (number + label) or another line's refereed result; **[cert]** = finite computation
(script, range, log); **[open]**.

### 0.1 Final status

| statement | status | open inputs |
|---|---|---|
| **(M) in chain form**, every web point of every generic circle | **[proved mod cited]** (sec. 4) at all seam points of directions with c_i > 1 and at all triple points (Lemma S, Lemma T). At unit-parent directions (Lemma U): [proved mod cited, including L23 REPORT 10.15 (refereed by R17, docs/referee_18.md: PASS after fix R18-1; δ invariant PASS, 840/840 in classes -1 and 2)]. No DIAG, no Lemma 9.6, no BS | none (10.15 closed after R18-1) |
| **K2**, every k = 2, x != cent point of every generic tile | **[proved mod cited]** (sec. 3; R15 sec. 5.3: PASS WITH NITS), except the S-steps of DIAG at Ford pieces in a SPLIT configuration | **(DF) = (DF-b)** only (sec. 0.3) |
| (U') | L27 `UPRIME.md` (b3b4bc8) and this file's Lemma U (sec. 4, invariant δ; R15 sec. 5.4: PASS WITH FIXES). Both rest on the same input: Lemma 9.7's induction at c_i = 1 under δ ((a) slope relation for every step, (b) 8.1's concatenation at c_i = 1, (c) the C_i-odometer property of interior tiles), [proved] in L23 REPORT 10.15 (refereed by R17, docs/referee_18.md: PASS after fix R18-1) | none |
| (DF) | = (DF-a) [proved, L24 sssym; R15 secs. 5.1, 9] + (DF-b) [open; cert 1500]; (DF-b) ⟸ (CC') ⟺ (N1) (L26, R14 sec. 12, R15 secs. 1-2) | (DF-b) |

So the only open input on paper is (DF-b), for K2 (sec. 0.3). (M) at unit-parent directions rests on L23 REPORT 10.15,
now refereed by R17, docs/referee_18.md: PASS after fix R18-1. Lemma U's telescoping avoids the STATEMENT (PA_1), but not its
proof: the c_i = 1 input is the whole 9.7 induction under δ (R15 sec. 5.6, question 3).

### 0.2 Step-by-step ledger

| # | step | status | exact inputs |
|---|---|---|---|
| A | Fact A: the squares of a tile at a vertex form an arc, never exactly two opposite squares | [proved] | Annals sec. 6 ("enclosed by a simple cycle"); L21 P1 Facts 1-2 |
| C0 | L\*-related pieces meeting at x have one global extension (a chain) | [proved mod] | Lemma 10.1 [cited]; LAP Lemma 0 + R12 F1; unit L per R14-5 / L23 10.11 is a special case of L\* (sec. 2.4) |
| C1 | single piece owning 3 squares at x is a covering chain | [proved] | none |
| C2 | at an interior vertex of a touching path only the two tiles own squares | [proved] | Fact A |
| D | DIAG' terminates, each step keeps the pair admissible, except SPLIT S-steps at Ford pieces | [proved mod] | sec. 2.5: Lemma 9.6 edge-contact form: generic L23 9.3 (symbolic) + Lemma 7.3 T6 and Claim 7.5 [cited]; Diamond L23 10.12 (all k, refereed R14 sec. 10; reconciliation sec. 2.6); Ford c > 4 L23 10.13 + R14 sec. 10 (both slots, sympy); Ford c = 4 finite [cert = proof, 2 circles]; partners touch: Lemma 7.3 T3/T4 and sec. 4 tiles [cited, L23 10.10 proviso] |
| D-F | SPLIT S-steps at Ford pieces are admissible | (DF-a) [proved] (L24 sssym, R15); **(DF-b) [open]**; [cert] 1500 | see 0.3 |
| K2-S | S-seams | [proved mod] | proof of Lemma 9.10 (S-adjacency of (T_i^s, T_j^-s)) [cited; L23 9.3 symbolic, A96 cert]; D |
| K2-P | P-seams | [proved mod] | Lemma 7.3 T6 [cited]; proof of 9.10 ((Q_2^+, T_2^+) right-lattice) [cited; L23 9.3]; D |
| K2-O | O-seam | [proved mod] | T6; Claim 7.6 triple (Q_2^+, T_2^+, S_3^-) [cited, well-posed L23]; the endpoint of Q_2^+ ∩ S_3^- in foot(Q) as used in the proof of Claim 7.7 [cited, implicit; cert O4 1500]; proof of 9.10 ((Q_2^+, S_3^-) S) [cited; L23 9.3]; D |
| S | Lemma S (c_i > 1) | [proved mod] | Thm 7.4 and T3 for C_i; T4 for C0; Lemma 8.1 offsets only (primitivity of R^+ - R^-); proof of Lemma 8.2 (crossed faces); Lemma 9.7 "respects" (L23 symbolic, all i; R14 sec. 0, 9: 8.1/9.7/9.8 string steps PROVED for every c_i > 1); Lemma 9.5; Lemma 9.8 body (T0 ∩ T0' = int ℛ ∩ int 𝒮, the touching triples; R14-7 replacement for the walk) |
| U | Lemma U (c_i = 1) = (U') | [proved mod cited, incl. L23 10.15 (refereed by R17, docs/referee_18.md: PASS after fix R18-1)]; [cert] 1500 (`u_check.py`, `unit_cross.py`; R15 two translation classes). L27 UPRIME.md is an independent proof on the same input | the same as S, with R14-1 **as corrected in R14 sec. 14** (invariant diagonal δ = v(U, C_i)), the 9.7 induction at c_i = 1 under δ (L23 10.15 (1)-(4), with R18-1; the T0' side by R18-4: σ, the point reflection in cent T0 + v_i0/2, with Lemma 9.5), the endpoint identity (E) [proved, sec. 4], R14-7 replacement |
| T | triple points | [proved mod] | inputs of S; generic: at most one unit parent |
| M | (M) | [proved mod] | S, U, T, C0, C1; no DIAG |

Lemma 8.1's concatenation (whose published proof was invalid, L23 REPORT 10.3) enters only through Lemma 9.7, and
R14 (sec. 0 item 1, sec. 9 row 15) has it [proved] for every c_i >= 1 after R14-1..R14-8. The remaining BLOCKING item of
USES row 15 (L23 10.10: 208 unit-unit edge pairs at circles with two unit parents) concerns tile-odometer EXISTENCE,
not chain existence; it is not used here (those pairs never own opposite squares at a vertex, sec. 2.5).

### 0.3 Where L26's DF-N enters

- L26 DF.md sec. 1 [refereed R14 sec. 12: PASS]: (CC') ⟹ (DF), where (CC') says that at web and K2 points of a
  generic T0 no actual Ford piece has an actual S-partner in a corner placement (static). (CJ) ⟹ (CC').
- L26 DF.md sec. 5, Theorem DF-N [R14 sec. 12: PASS WITH FIX]: (CC') ⟺ (N1), L24's junction count N_{A→P} = 1 exact,
  given CJ-Lap. CJ-Lap needs (LE) and FD-SG (LAP 8.5, proved; R14 sec. 11) and, per R14's FIX, the hypothesis
  **(SS)**: every corner configuration is same-sign. (SS) is now [proved] (R15 sec. 1: c > 4 in the sec. 4 frame,
  c = 4 by exhaustion, transfer by ρ and shifts), and (LE) is [proved] for every Ford F, c = 4 included (R15 sec. 2).
- So **(DF-b) ⟸ (CC') ⟺ (N1)**, with (N1) [cert] (L24 8.7, c <= 300).
- Caveat from this ledger: (DF) as K2 uses it is slightly more than "no NOREL corner pair is reached". A SPLIT S-step
  at a Ford piece uses the relation of a corner-only pair (k, P), and L23 10.13 / R14 sec. 10 proved the Ford
  identities only for EDGE-contact patterns. So (DF) = (DF-a) + (DF-b):
  - (DF-a): the corner-only Ford patterns that DIAG uses satisfy their L/S identity. **[proved]** by L24's `sssym.py`
    step B (R15 sec. 5.1 and sec. 9, with L26 DFA.md): at every non-corner boundary vertex of a Ford block other than
    the two same-sign ends, every (block owning sA, placement owning sB) pair is in its table of sympy-proved L/S
    relations; c > 4 in the sec. 4 frame with the transfer (SS-2), c = 4 by exhaustion. Also [cert] per circle to 1500
    (`lemma96.py`).
  - (DF-b): DIAG never reaches one of the 4 NOREL corner configurations per Ford circle. This is what (CC') gives.
    **(DF) = (DF-b) is the only open input of K2.**
- Data (`k2proof.py 1500`, case statistics): SPLIT steps occur only at Ford and Diamond pieces, never at generic ones
  (as sec. 2.5 proves). Diamond SPLIT steps are covered by L23 10.12, whose pattern table includes corner pairs.


## 1. Setup

Generic C0 with proper quadruple (C0; C1, C2, C3), Annals' normalisation c1 >= c2 >= c3, c2 > 1 (at most one unit
parent). T0 = T_{C0}; pieces = iterated subtiles (Def. 7.1/9.3) of the tiles of T0 + Lambda_{C0}, each carrying the
restriction of g = g_{C0}, a tile odometer (Lemma 9.4 [cited]). A piece is recorded as a placed tile odometer
(circle, centroid, slope); all relations below are relations between these records, no values of g enter.

At a vertex x the four squares are indexed 0..3 cyclically (NE, NW, SW, SE); i and i+2 are opposite.
own(P, x) = the squares at x lying in P.

**Fact A (arcs) [proved from Annals sec. 6].** A tile is enclosed by a simple cycle (Annals sec. 6, "any tile T is a set
of squares enclosed by a simple cycle"; L21 P1 Facts 1-2), so own(P, x) is a cyclic arc of 0-4 squares; a tile never
owns exactly two opposite squares.

**Relations.** L (left-lattice), R (right-lattice), S (subtile-lattice, either direction) as in Annals sec. 9 (before
9.6). **L\***: same circle C', cent(P') - cent(P) = lam in Lambda_{C'} \ {0} (Lambda = Z^2 for units),
slope(P') - slope(P) = A_{C'} lam. L implies L\*. "Admissible" = L\*, R or S.

**Lemma C0 (L\* chains) [proved].** Pieces P_1..P_n of one circle, pairwise L\*, with a common vertex x, have one global
extension. *Proof.* LAP Lemma 0 (referee 12 F1 for units) uses only g'(y + lam) = g'(y) + (A lam).y + const for the
connecting lattice vector, which Lemma 10.1 gives for every lam in Lambda_{C'}; the constant vanishes on the common
vertex x. ∎ Such a set is a **chain**. If its members own two opposite squares at x, it covers Nbar(x) (the two squares'
vertices include x and its four neighbours), and x lies on the boundary of a member (a member owning all four squares
would overlap the other; L\*-related tiles are tiles of one tiling T + Lambda_{C'}, non-overlapping). So LAP Lemma 2
applies: Lap g(x) = 1 given W(C').

**Lemma C1 (single piece) [proved].** If a piece P owns exactly 3 squares at x, then {P} is a chain covering Nbar(x)
with x on its boundary. *Proof.* Three squares at x carry all four edges at x. ∎

**Lemma C2 (interior vertices of a touching path) [proved].** If tiles A, B of one tiling touch (Annals sec. 7:
∂A ∩ ∂B is a simple path with >= 2 vertices; A, B non-overlapping) and x is an interior vertex of that path, then
own(A, x) ∪ own(B, x) = all four squares, so no third tile owns a square at x. Consequently a common vertex of a
touching triple is an endpoint of each of its three paths. *Proof.* Both path edges at x lie on ∂A and ∂B, so each
separates a square of A from a square of B. If they are opposite edges, the two squares on one side are in A (else A owns two
opposite squares, Fact A) and the two on the other side in B. If they are perpendicular, one square lies between
them and the opposite square must belong to the same tile as the two outer squares by Fact A applied to that tile.
In both cases all four squares are in A ∪ B. ∎

## 2. DIAG, the diagonal descent

**DIAG.** Input: pieces A, B owning opposite squares sA, sB at x, (A, B) admissible. Step:
- L\*: stop; {A, B} is a chain covering Nbar(x).
- R (same circle): decompose the member owning fewer squares at x (either on a tie), keep its square: the subtile k
  owning it is S-adjacent to the other member (Lemma 9.6, first sentence [cited]).
- S: decompose the member of larger curvature (the other is of a parent circle), keep its square: the subtile k owning
  it is L-, S- or reverse-S-adjacent to the other member (Lemma 9.6, second sentence [cited]).

This is exactly the descent in the Annals' proof of Lemma 10.2 (R/S case: "we let h' be the subodometer of h^1 whose
domain covers s_{x-1-i} ... Lemma 9.6 now implies"), which is correct as a covering argument; what is false in Lemma
10.2 (L23) is only its claimed Laplacian value, not this descent.

**Theorem DIAG [proved, given Lemma 9.6 for every decomposed piece].** DIAG terminates at an L\* pair owning opposite
squares at x. *Proof.* Each step keeps sA, sB and replaces one member by a subtile, so c(A) + c(B) drops; a piece
owning a square is non-degenerate, and an S pair has a member of curvature > 1 (a parent of a unit circle is a line,
whose tile owns no square), so the decomposition exists. Lemma 9.6 keeps the pair admissible. Two unit pieces of one
circle that are admissible are L\* (S needs a parent relation, R needs c > 1). ∎

Secs. 2.1-2.4 record the history (what is certified per circle, the Ford counterexample). The proof of D is sec. 2.5.

### 2.1 Lemma 9.6 for generic pieces [cited; cert]
Annals' proof of 9.6 is "can be checked by hand using the lattice rules" (L23 USES sec. 3: not written out). It uses
T4 and T6, i.e. generic circles. **[cert]** `lemma96.py 1500` (log `lemma96_1500.log`): for every generic circle
C0 <= 1500 (3076), all 6 right-lattice neighbours and all 12 subtile-lattice adjacent placements (translation
invariance makes this a finite statement per circle), the full trichotomy holds for every intersecting subtile:
36,912 R-pairs, 55,368 S-pairs, 0 failures.

### 2.2 Diamond pieces [superseded by L23 10.12: proved for all k; see 2.6]
(History.) The full trichotomy fails for Diamond tiles (units of the two different unit parents meet at a vertex), but
the form DIAG uses holds for every Diamond circle <= 1500 (`lemma96.py`, [cert]). Sec. 2.6 shows that L23 REPORT 10.12
proves it for every k.

### 2.3 Ford pieces: Lemma 9.6 is false; the gap (DF)
- **Counterexample to Lemma 9.6 for Ford tiles [cert].** C = (4, 1+4i), tile the 2 x 2 block [-1,1] x [0,2], parents
  (1, 1), the line, (1, 1+2i). Its right-lattice neighbour along i v_10 = (1, 2) has a unit subtile at (1, 2) that meets
  T at the single vertex (1, 2) and is not S-adjacent to T (it is of the unit circle (1,1), and the offsets match none
  of the four rotations). So "any subodometer of h intersecting h0 is subtile-lattice adjacent to h0" fails. Same for
  the S-part. To c = 1500: 3592 R and 3800 S failing pairs, all at Ford or Diamond circles.
- **R-steps [cert, all circles].** Decomposing the member with FEWER squares at x repairs the R-step for every circle
  <= 1500 (`lemma96.py`).
- **S-steps at Ford pieces.** Some subtile owning sA is admissible at every configuration EXCEPT exactly four per Ford
  circle ("Ford corner configurations": the Ford block F owns 2 squares at x, split between two of its corner
  sub-blocks because x is where F's own decomposition seam meets ∂F; the S-adjacent partner P owns the third square;
  the fourth square is outside F ∪ P). Exactly 4 per Ford circle: 760 = 4 x 190 to c = 300, 3592 = 4 x 898 to
  c = 1500 (`lemma96_1500.log`); for each non-line parent, two opposite rotations s, one corner vertex each.
- In every DIAG run of this line (K2 and web, c <= 1500) no Ford corner configuration is ever reached, although DIAG
  decomposes Ford pieces 81,164 times (K2: 7,240 R-steps and 56,132 S-steps; web: 17,792 S-steps), including 26,212
  S-steps where the Ford piece owns 2 squares at x and the partner 1, and at c <= 300 it steps 920 times through
  pairs in a failing placement (at other vertices; `dfprobe.py`, `fordprobe.py`). It also passes 1,102 times (c <= 400)
  through Ford 2-1 configurations in which the Ford piece's two squares ARE split by its decomposition, so "never
  split" is not the invariant either.
- One route: a corner pair (F, P) can only be reached from an earlier pair with the same ownership pattern, or from a
  pair owning all four squares at x whose 2-square member was split badly. With the extra rule "stop as soon as a
  member owns 3 squares" (Lemma C1) and a choice between the two diagonals of a 2-2 pair, it may be possible to show
  the corner pattern never arises. Not done.

**(DF) [conjecture; cert].** DIAG, started from the pairs of secs. 3-4, never reaches a Ford corner configuration.
A proof needs an invariant of DIAG excluding "Ford piece owning two squares at x split by its own decomposition, with
an S-partner owning the third". I did not find one. Possible routes: (i) the explicit Ford block structure (L21 P1 sec.
3.2) to show that the S-partner in a corner configuration is never a piece of the hierarchy at that position; (ii) a
local fallback at a corner configuration (the partner is L\*-related to the sub-block next to it in all cases seen,
so the chain {P, adjacent sub-block} plus one piece outside F ∪ P would close it).

### 2.4 Where Lemma 9.6 and Lemma 8.1 are used (note for the orchestrator and referees)
- **Form of 9.6 used.** At a step of DIAG on a pair (A, B) owning opposite squares sA, sB at x: R-step, the subtile of
  the member owning FEWER squares at x that owns its square of the diagonal is S-adjacent to the other member;
  S-step, some subtile of the larger-curvature member owning its square is L\*, S or reverse-S adjacent to the other.
  This is implied by Annals Lemma 9.6 wherever 9.6 holds. For GENERIC decomposed pieces, in L23's own wording
  (REPORT 10.10 (b) and "Generic 9.6, precisely [M16]"): the symbolic identities for the 12 placements and the 18 figure
  pairs are [proved] (sec. 9.3, `annals_96sym.py`); completeness of the pair list is Lemma 7.3 T6 [cited,
  proof-read; cert `annals_fig.py` 1500]; so generic 9.6 is "proved given the cited T6", and the conclusion itself is
  [cert] to 1500 (`annals_96fd.py`, matching `lemma96.py`: 36,912 R and 55,368 S pairs). L23 10.10 (b) calls the earlier
  USES entry "9.6 proved (symbolic)" overstated; this file follows the corrected wording. Generic DIAG steps are
  therefore [proved mod T6 (cited)]. Diamond pieces: [proved, all k] by L23 10.12, sec. 2.6. Ford pieces: 9.6 is
  false (sec. 2.3); the DIAG form fails at exactly 4 corner configurations per Ford circle; that is (DF).
- **Who depends on it.** DIAG at every step. K2: all three 2-2 cases (S, P, O) run DIAG. (M): only the 3-1 points of
  the unit-parent direction (BS + DIAG); Lemma S and the triple-point argument do not use 9.6.
- **L\* at the unit level.** L\* for unit circles is "same unit circle, centroid difference lam in Z^2 \ {0}, slope
  difference A lam". This includes two diagonal unit squares of one unit circle (lam = ±1 ± i), which L21 found as the
  last DIAG step in 1,044 runs (not L-adjacent under the semi-proper base {-1-i, 1, i} of L23 R14-5, but one global
  extension). Lemma C0 covers them: g' is the unit quadratic plus affine, and g'(y + lam) - g'(y) = (A lam).y + const
  for every lam in Z^2, so equal slope-shifted placements have one global extension.
- **Lemma 8.1 / S81.** Lemma S uses from Lemma 8.1 only the offsets e.rioffset and the determinant computation
  (R^+ - R^- = v_ki - v_ji with (-v_ji, v_ki) a basis of Lambda_{C_i}, so L contains no other centroid), not the
  concatenation, whose published proof is invalid (L23 REPORT 10.3). Lemma 8.2's proof does not use 8.1. Input (L9.7) is
  Lemma 9.7 ("h0 ∪ h_{R^+} ∪ h_{R^-} respects the string"), whose i = 2, 3 cases use 8.1's concatenation. For c_i > 1
  this is [proved]: R14 sec. 0 item 1 and sec. 9 (row 15), after L23 10.6-10.7 and L27 STRINGS.md. (An earlier
  version of this bullet said the S81c hypothesis was still only [cert]; that is out of date.) For c_i = 1 see
  Lemma U: the input is L23 10.15, refereed by R17, docs/referee_18.md: PASS after fix R18-1.

### 2.5 The step lemma for DIAG' (supersedes 2.1-2.3 as the proof of D)

**DIAG'** is DIAG with one extra rule: stop as soon as a member owns exactly 3 squares at x (that member is a chain by
Lemma C1). In the runs to 1500 the rule never fires, so DIAG and DIAG' make the same steps there.

Setting of a step: a pair (A, B), admissible (L\*, R or S), not L\*, each owning at most 2 squares at x, owning opposite
squares sA, sB. D is the member decomposed (S-step: the larger curvature; R-step: the one owning fewer squares at x,
either on a tie), P the other, k a subtile of D owning D's diagonal square.

**(T0) The pair touches, and at x it owns two adjacent squares [proved mod T3/T4].** S- and R-adjacent tiles touch
(Lemma 7.3 T4 and its rotations; T3 rotated by 90°; at FD circles via the sec. 4 tiles, L23 10.10 proviso [cited]).
So D ∩ P is a path with >= 2 vertices through x. If D and P owned only the opposite squares sA, sB at x, no edge at x
would separate a D-square from a P-square, so x would be isolated in D ∩ P. Hence one of them owns a square adjacent to
the other's diagonal square. In particular, in an R-step the decomposed member owns at most as many squares as P, so
P owns 2 squares.

**Step lemma [proved mod the cited 9.6 forms].** In each step, (k, P) is admissible, except possibly in case SPLIT at
a Ford piece D.
- **E1: P owns 2 squares at x.** P's two squares form an arc containing sB, so one of them, t, is adjacent to sB and
  hence to sA. The edge at x between sA and t has both endpoints in k (sA ∈ k) and in P (t ∈ P). So k and P share an
  edge: an edge-contact 9.6 pair. Lemma 9.6's conclusion holds for edge-contact pairs:
  - D generic: L23 9.3 symbolic identities for the figure pairs, complete by T6 (intersecting ⟹ drawn adjacent) and
    Claim 7.5 (drawn-adjacent outside triples touch) [cited];
  - D Diamond: L23 10.12 for all k, except 4 NOREL unit-unit edge patterns per Diamond. These cannot occur here, since
    P owns 2 squares at x and so is not a unit tile;
  - D Ford, c > 4: L23 10.13 + R14 sec. 10 (all 36 edge-pair patterns, both line slots, sympy identities);
  - D Ford, c = 4: two explicit circles, finite [cert = proof] (`lemma96.py`).
- **E2: P owns 1 square at x and k owns 2.** By (T0), D owns sA and a square t adjacent to sB. If k owns t, k and P
  share the edge between t and sB: edge contact, as in E1 (k owns 2 squares, so it is not a unit; the NOREL patterns
  are excluded).
- **SPLIT: P owns 1 square at x and k owns only sA.** D owns exactly sA and t (not 3, by the stop rule), split between
  k and a sibling k'. Then:
  - D generic: k meets P (at x), so by T6 + Claim 7.5 the pair is a drawn-adjacent, touching figure pair, covered by
    L23 9.3. (So SPLIT steps at generic pieces are covered; in fact none occur to 1500.)
  - D Diamond: L23 10.12's pattern table lists all 108 label pairs per chain without a meeting condition, so the
    relation of the corner pair (k, P) is determined for all k. The NOREL ones are edge-contact unit-unit pairs, so
    not corner pairs. Covered.
  - D Ford: (k, P) may be a corner-only contact, which L23 10.13 does not cover. **This is (DF)**; see 0.3 for its
    split into (DF-a) and (DF-b).

The R-step case analysis also shows why decomposing the member with FEWER squares matters: it puts the R-step into E1.
A unit pair that is admissible is L\* (S needs a parent relation, R needs c > 1), so DIAG' ends at an L\* pair or at
the stop rule. Termination: c(A) + c(B) drops at each step.

[cert] `k2proof.py 1500` (clean rerun of ef52455, PASS, 135,032 K2 points) logs every step by case and kind of D:
E1 generic 80,368 / Ford 54,952 / Diamond 152; E2 generic 2,738 / Ford 5,244; SPLIT Diamond 1,054 / Ford 3,176 /
**generic 0**. All SPLIT steps at Ford pieces were admissible (the (DF) certificate).

### 2.6 Reconciliation: Diamond DIAG steps versus L23 REPORT 10.12 [verdict: superseded by L23 10.12, proved for all k >= 2]

**What DIAG needs at a Diamond piece D** (sec. 2.5). At a step decomposing D: a subtile k of D owns a square sA at x,
the partner P (D's S-placement partner in an S-step, its right-lattice neighbour in an R-step) owns the opposite
square sB, and we need (k, P) admissible (L\*, R or S). (k, P) is then a Lemma 9.6 pair at the Diamond circle of D: k
is a subodometer meeting the partner (they share x). It is one of the pairs `lemma96.py` enumerates and certifies per
circle ("9.6D generic + Diamond PASS" to 1500).

**What 10.12 proves** (L23 REPORT 10.12, refereed PASS in R14 sec. 10). At D_k^±, for every k >= 2 (both Diamond
chains; c = 2k(k+1)), every 9.6 pair has a k-independent label pattern (PAT), 108 patterns per chain:
- REL: 28 patterns satisfy 9.6's conclusion at every k (S: 20; L: 4; L\* of one unit circle: 4, which is exactly this
  file's L\* for units);
- NOREL: 4 patterns fail it, all unit-unit pairs of the two DIFFERENT unit circles, with EDGE contact;
- SEP: the other 76 never meet, for any k.

**Does 10.12 prove what DIAG certifies? Yes, for every k >= 2.** Every DIAG pair (k, P) at a Diamond meets (at x), so
it is REL or NOREL. NOREL cannot occur: a NOREL pair is two unit squares sharing an edge, while in a DIAG pair k owns sA
and P owns the opposite square sB at x, and two unit squares owning opposite squares at a vertex share no edge there
(two edge-adjacent unit squares own ADJACENT squares at both common vertices). So every Diamond DIAG step is REL, i.e.
admissible. This covers all three cases of sec. 2.5 (E1, E2, SPLIT) at once, and R-steps need no fewer-squares rule at
Diamonds.

**Inputs of the verdict.** L23 10.12 (AFF, PAT, REL, NOREL, SEP; SHAPE via the L23 9.7 Diamond identification, which
R14 cites and did not referee) and the fact that the Diamond circles of B are the two chains up to the proved shifts
and ρ (R14 sec. 11 (b), 11b). k = 2 (c = 12) is included (Data(2)).

**Verdict.** Diamond DIAG steps: [cert to 1500] in this file (`lemma96.py`, `k2proof.py` case statistics: 152 E1 and
1,054 SPLIT Diamond steps to 1500, all admissible) is **superseded by [proved for all k >= 2, L23 10.12]**. No gap
remains at Diamond pieces. The only uncovered DIAG steps are the Ford SPLIT S-steps, (DF).

## 3. K2

**Theorem K2 [proved, modulo sec. 5 cited inputs and (DF)].** Let x ∈ int T0, k(x) = 2, x != cent(T0), A, B the two
subtiles whose boundary contains x. Then a chain of one circle c' < c0, made of pieces of A and B, covers Nbar(x) with x
on a member's boundary.

*Proof.* The four squares at x lie in A ∪ B (x is interior to T0, every square of T0 is in a subtile, and a third
subtile owning a square would put x on its boundary; a subtile owning all four would not have x on its boundary, and
only T_1^± overlap). Each of A, B owns at least one square and not all four.
- (ONE) If A or B owns exactly 3 squares, Lemma C1.
- Otherwise the split is 2-2 with no square in both (a shared square, necessarily in Q = T_1^+ ∩ T_1^-, would give one of
  them >= 3). By T6 [cited] the pair is of one of three types. T6's list of intersecting subtile pairs,
  (T_i^±, T_j^∓) i != j, (T_1^±, T_2^±) and (T_1^+, T_1^-), EXCLUDES the same-sign pair (T_2^s, T_3^s) and the
  same-index pairs (T_2^+, T_2^-), (T_3^+, T_3^-); this exclusion comes only from T6. `k2proof.py` does not test it (its
  P branch accepts any same-sign pair, its O branch any same-index pair); R15 sec. 5.3 instrumented K <= 600 and found
  only the listed pairs. (In the Annals' normalisation m = 2; the label-free scripts also see (T_1^s, T_3^s) under the
  other ordering of the two smaller parents.)
  - (S) (T_i^s, T_j^-s), i != j: subtile-lattice adjacent (proof of Lemma 9.10 [cited]; A96 [cert] L23). Two
    adjacent squares in each member give an opposite pair. DIAG.
  - (P) (T_1^s, T_m^s), same sign: T6 [cited] gives T_1^s ∩ T_m^s ⊂ X ∩ T_m^s with X = Q_m^s the C_m-subtile of T_1^s, and
    (X, T_m^s) is right-lattice adjacent (proof of Lemma 9.10 [cited]; B96 [cert] L23). So X owns a square of T_1^s at
    x; T_m^s owns two adjacent squares, whose opposites are the other two squares; so X's square is opposite a square
    of T_m^s. DIAG on (X, T_m^s).
  - (O) (T_1^+, T_1^-): no square of Q at x, so x ∉ foot(Q). By T6, x ∈ (Q_2^+ ∩ S_3^-) ∪ (Q_3^+ ∩ S_2^-); say the
    first. Q_2^+ and S_3^- touch (Claim 7.6, touching triple (Q_2^+, T_2^+, S_3^-), well-posed by L23 USES item 1
    [cited]), so τ = Q_2^+ ∩ S_3^- is a simple path; one endpoint is the common vertex of that triple (Lemma C2), where
    T_2^+ owns a square (k = 3, not our x). The other endpoint lies in foot(S_3^-) ∩ foot(S_4^+) ∩ foot(Q_2^+) ⊂ foot(Q):
    **implicit step of the proof of Claim 7.7 [cited, implicit].** That proof (`c.applytop`, paragraph on L^+) asserts
    foot(S_3^-) ∩ foot(S_4^+) ∩ foot(Q_2^+) ⊂ V(L^+) ∩ V(L^-) and concludes that (S_3^- ∩ Q_2^+) ∪ V(L^+) ∪
    (Q_3^+ ∩ S_2^-) contains a path joining the points assigned to the triples (T_1^+, T_1^-, T_2^±). Read as a
    statement about τ, this says: τ runs from the triple point with T_2^+ to a point of foot(S_4^+) = foot(Q). The Annals
    never state this as a claim; it is the weakest cited link of K2 (R15 sec. 5.3). [cert] O4 (8,312/8,312 to 1500). foot(Q) is
    {cent} when c4 = 0 (degenerate tile). So x is an interior vertex of τ, and by Lemma C2 only Q_2^+ and S_3^- own
    squares at x: they own all four, two each, hence an opposite pair. [cert] O4 below checks the conclusion directly. (Q_2^+, S_3^-) is subtile-lattice adjacent (proof of Lemma 9.10 [cited];
    C96 [cert] L23). DIAG.

In all cases the chain's circle is that of a proper piece of T0, so c' < c0. ∎

Remarks.
- The proof shows more: at a non-central 2-2 point of the O-seam exactly two pieces of the double decomposition own
  squares (O4 in `k2proof.py`: 8312 points to 1500, always 2).
- The same-circle pairs (Q_2^+, S_2^-) and (Q_3^+, S_3^-), which are not admissible, meet only at the centre when
  c4 = 0 (144 meetings to c = 400, all of them there). That is exactly the point K2 excludes and where Lap g = 0: no
  chain exists there, consistent with LAP's thick.py.
- **[cert]** `k2proof.py 1500` (log `k2proof_1500.log`) follows this proof literally (asserts each cited fact on the
  actual tiles, runs DIAG with the 9.6 trichotomy asserted at each step, checks the chain covers Nbar(x)): 3076 generic
  circles, 135,032 k = 2 points: ONE 59,464; S 47,400; P 19,856; O 8,312. PASS.

## 4. (M) in chain form [proved mod cited; no open input]

Every web point is Lambda_{C0}-equivalent to a point x ∈ ∂T0. The tiles of T0 + Lambda at x are T0 and some of its six
neighbours T0 ± v_i0, two or three of them (Thm 7.4 and T3 [cited]: no vertex in four tiles for c0 > 1). Ownership
patterns: 3-1 or 2-2 (two tiles, a **seam point**), and 2-1-1 (three tiles, a **triple point** = seam end).

Notation for a seam: i ∈ {1,2,3} (generic, so c_i >= 1), T0' = T0 + v_i0, π = T0 ∩ T0' (a simple path; T3/T4),
R^± the C_i-tiles with cent(R^±) = cent(T0) + (v_i0 ± v_0i)/2, 𝒯 = R^- + Lambda_{C_i}, ℛ the C_i boundary string of T0
(R^- → R^+), 𝒮 the string R^+ → R^- (that of T0', Lemma 9.8's proof). A square **borders π at x** if it is one of the
two squares along an edge of π at x.

Cited inputs (all refereed in R14):
- (T) Thm 7.4 / T3 for C_i: for c_i > 1, 𝒯 is a tiling by discs whose touching graph G is the triangular lattice drawn
  affinely by centroids, with no vertex in four tiles. For c_i = 1, **R14-1 as corrected in R14 sec. 14**: in the string
  definition "touch" means lattice adjacency by the steps ±1, ±i (the two lines bounding C0's region) and
  **±δ, δ = v(U, C_i), where U is the other unit circle bounding C0's gap** (the other big circle tangent to C_i among
  C0's ancestors). This is translation-invariant; no parity rule on Im z is used anywhere in this file or its scripts.
  In the z = 0 class it gives ±(1+i) for (1, 1) and ±(1-i) for (1, 1+2i) (R14 sec. 14 [cert 360/360]; L27 UPRIME.md).
  `unit_cross.py` reads δ from the lattice-vector table as v(U, C_i), with U located by the sign of Im(z0 - z_i), and
  confirms these values at every unit seam. G is again a triangular lattice. δ matters through (L9.7): with the
  wrong diagonal the string tiles are not C_i tile odometers and "respects" fails (R14 sec. 14 Finding 1, R15 sec. 5.4
  finding 2, witnessed in both translation classes).
- (L8.1) R^+ - R^- = v_ki - v_ji with (-v_ji, v_ki) a basis of Lambda_{C_i} (Lemma 8.1's offsets; L23 10.6-10.7,
  R14 sec. 0): the segment L = [cent R^-, cent R^+] contains no other centroid. (Only the offsets, not 8.1's
  concatenation, are used here.)
- (L8.2) The proof of Lemma 8.2: the consecutive faces F^0, ..., F^k of G crossed by L share edges {U, U'} with U ∈ ℛ,
  U' ∈ 𝒮 (by (L8.1), never only a vertex), and the vertices of crossed faces are string tiles.
- (L9.7) Lemma 9.7, in the Annals' wording: h0 ∪ h_{R^+} ∪ h_{R^-} **respects** the string, i.e. the restrictions of
  h0 to consecutive string tiles are C_i tile odometers, consecutively left-lattice adjacent; with Lemma 9.8's proof,
  the interior tiles lie in T0 (resp. T0' for 𝒮). (Earlier versions said "are pieces of T0", which is (PA_1); fix
  L25-3. Lemma C0 and LAP Lemmas 0/2 need only tile odometers.) For c_i > 1: L23 symbolic + R14 row 15. For c_i = 1:
  the 9.7 induction under δ, L23 REPORT 10.15 (1)-(4) (refereed by R17, docs/referee_18.md: PASS after fix R18-1); (PA_1) under δ is 10.15(4), so the stronger "pieces"
  wording is also proved. For 𝒮 (the T0' side) apply σ, the point reflection in cent T0 + v_i0/2, which maps T0's
  hierarchy onto T0''s with the same labels (Lemma 9.5 and the ± symmetry of Def. 9.3; R18-4); L\* is σ-invariant.
- (L9.8) The body of Lemma 9.8: touching cross pairs (U, U') of interior tiles are left-lattice adjacent;
  π = int ℛ ∩ int 𝒮; (R^±, T0, T0') are touching triples (T4).
- (W) R14-7 replacement (R14 sec. 9): the Lemma 8.2 walk ω from ρ(F^0) to ρ(F^k) is a concatenation of steps along
  foot(U) ∩ foot(U') for the crossed edges {U, U'}. Each step runs along edges of π (for c_i = 1: one edge if U, U' are
  edge-adjacent, no step if they are diagonal), and ω covers every edge of π.

**Lemma W0 [proved mod (W), (L8.1)].** Every edge e of π lies in foot(U) ∩ foot(U') for a crossed edge {U, U'} with U, U'
interior string tiles, and the two squares along e are one square of U and one of U'.
*Proof.* ω runs from one endpoint of π to the other along edges of π, so it traverses e within some step, i.e. inside
foot(U) ∩ foot(U') for a crossed edge. Crossed edges are not incident to R^± (L meets them only at its endpoints,
(L8.1)), so U, U' are interior. e separates a T0-square from a T0'-square. U ⊂ T0 and U' ⊂ T0' (L9.7), and both
endpoints of e are in foot(U) ∩ foot(U'). For c_i = 1, foot(U) ∩ foot(U') of two edge-adjacent unit squares is their
common edge, so the two squares along e are U and U'. For c_i > 1, e ⊂ ∂U ∩ ∂U' (a touching path), so e has a U-square
on one side and a U'-square on the other (U, U' do not overlap). ∎

**Lemma S/U [proved mod (T), (L8.1), (L8.2), (L9.7), Lemma 9.5, (W), and from (L9.8) only "π = int ℛ ∩ int 𝒮" and
the touching triples; at c_i = 1, (L9.7) is L23 10.15 (refereed by R17, docs/referee_18.md: PASS after fix R18-1)].** At a seam point x (all four squares at x in
T0 ∪ T0'), the squares bordering π at x lie in interior string tiles, all in one L\*-class, and they include two
opposite squares. So these tiles form a chain covering Nbar(x), with x on a member's boundary, of circle c_i < c0.
*Proof.* By Lemma W0 each bordering square lies in an interior string tile. All interior string tiles are in one
L\*-class:
- consecutive tiles of each string, endpoints included, are L\* with λ = the step (L9.7: "h0 ∪ h_{R^+} ∪ h_{R^-}
  respects the string");
- **both strings contain R^- with the same placement (endpoint identity (E)) [proved]:** from T0, R^- is the
  S-placement of rotation s = 3: centroid offset i^3 (v + iv)/2 = (v - iv)/2, slope offset (-i)^3 (a + a')/2 with
  a' = a_0i = -i a_i0, i.e. (a + ia)/2 (v = v_i0, a = a_i0). From T0' = T0 + v (slope + a) it is the S-placement of
  rotation s = 2: centroid v + i^2 (v + iv)/2 = (v - iv)/2, slope a + (-i)^2 (a - ia)/2 = (a + ia)/2. These are equal.
  T0''s string toward T0 is the one of direction -v_i0, obtained by Lemma 9.5 (central symmetry) [cited];
- L\* is an equivalence relation on placements of one circle (centroid differences add in Lambda_{C_i}, slope
  differences add, and A_{C_i} is linear).
So ℛ ∪ 𝒮 is one L\*-class, telescoping through R^-. Lemma 9.8's cross-pair step (touching cross pairs are
L-adjacent) is NOT needed: it is a consequence. Lemma C0 applies at x.
At c_i = 1 the input "consecutive tiles, endpoints included, are L\*" is the whole Lemma 9.7 induction at c_i = 1
under δ (R15 sec. 5.6 question 3): (a) the slope relation for every step, not only the upper circle's 1-i step;
(b) 8.1's concatenation at c_i = 1 under δ (its base case is false for the upper circle in the old form, R14 sec. 14);
(c) the C_i tile-odometer property of each interior restriction. L23 REPORT 10.15 proves (a)-(c) (refereed by R17, docs/referee_18.md: PASS after fix R18-1; R18-1 corrects
its reduction step, the conclusion stands). So "(PA_1) is not needed" holds for the statement (PA_1) only, not for its proof: Lemma U and L27 UPRIME
rest on the same induction and differ only in how ℛ and 𝒮 are joined. Supporting [cert] (not load-bearing since
R17's PASS of 10.15): `unit_cross.py 1500`: every graph-adjacent pair of bordering squares (same side or across π, edge or δ steps) is L\*
with λ = the step, R^- equals both placements and is L\* to both strings. Opposite squares: at a 2-2 point the two π-edges at x are
opposite edges (they separate T0's two adjacent squares from T0''s), so all four squares border π. At a 3-1 point,
with T0' owning one square s, the π-edges at x are the two sides of s at x, so s and both its neighbours border π, and
the two neighbours are opposite. Finally x lies on the boundary of each member,
since each member lies in T0 or T0' and x ∈ ∂T0 ∩ ∂T0'. ∎

**Superseded for c_i = 1:** the (U') argument here is superseded by L27 `lines/L27/UPRIME.md` (b3b4bc8), which uses
the circle-correct unit diagonal and goes to R14 for refereeing; cite that. The text below is kept as history.
Independent proof of the c_i = 1 case: L27 `lines/L27/UPRIME.md` (b3b4bc8 on claude/line-L27-strings), by the same
crossed-face walk in the unit triangulation with the correct diagonal; it also shows that the interior string tiles are
exactly the π-bordering squares, and certifies with `uprime_check.py 300`. For c_i = 1 this is (U') of the earlier
version: every square with a side on π is a unit piece of C_i, all pairwise
L\*. For c_i > 1 the earlier Lemma S (every C_i-tile at x is an interior string tile) is stronger than needed; the
bordering form suffices for (M) and is what `mproof.py` now certifies.

**Lemma T (triple points) [proved mod the same inputs, for a non-unit direction].** Let x be a common vertex of three
tiles A (two squares), B, C (one each). The pairs (A, B), (A, C) have two different directions i != j (the three pairs
of a touching triple T0, T0 + v_i0, T0 - v_j0 have the three directions, T3), and a generic circle has at most one unit
parent, so one of them, say (A, B) in direction i, has c_i > 1. Translate so that (A, B) = (T0, T0'). x is an endpoint
of π, i.e. x = ρ(F^0) (or ρ(F^k)) with F^0 = (R^-, U, V), and U, V the interior string tiles of the first crossed edge.
Since c_i > 1, exactly R^-, U, V own squares at x (T). R^- owns only squares outside T0 ∪ T0' (touching triple, T4),
i.e. C's single square. So U owns exactly T0's squares at x and V exactly T0''s. One of them owns two adjacent squares,
the other one square adjacent to C's square, hence opposite a square of the first. (U, V) is a touching cross pair,
in the single L\*-class of ℛ ∪ 𝒮 (proof of Lemma S/U; c_i > 1, so no δ-step input): a chain covering Nbar(x). ∎

**Theorem (M) [proved mod cited].** For every generic C0 and every x on the web, a chain of one circle c' < c0, made of
proper pieces of tiles of T0 + Lambda containing x, covers Nbar(x), with x on a member's boundary.
*Proof.* Seam points: Lemma S/U. Triple points: Lemma T. ∎

No DIAG, no Lemma 9.6, no BS, no (DF). The previous route (sec. 4.1 of the earlier version: 3-1 points via BS + DIAG)
is superseded; Lemma BS (proved, sec. 6 of the file history) is kept below only as a fact about tiles.

**Certificate.** Rerun from a clean `git archive` of ef52455. `mproof.py 1500` (log `mproof_1500.log`, PASS) follows
this section literally on all 3076 generic circles <= 1500 and all 459,792 ∂T0 vertices: 2-2 seam points 203,696
(c_i > 1) + 30,856 (c_i = 1); 3-1 seam points 162,288 + 44,496; triple points 18,456. At all of them: at every seam point the bordering squares lie in string pieces of one L\*-class and
include an opposite pair; at every triple point a non-unit direction gives a diagonal string pair. `u_check.py 1500`
checks the c_i = 1 bordering statement along whole seams (1184 seams, 55,472 squares). `strings.py 600` records the
stronger "ALL" form.

**Lemma BS (kept as a fact; no longer used by (M)).** Let T be a generic tile, x ∈ ∂T, and two distinct subtiles own
squares at x. Then they are S-adjacent, unless three subtiles own squares at x, with end pair (T_1^s, T_2^s). Proof from
the Mass Lemma's one-run-per-region (L21 R2_upper 4.2), T6 and central symmetry: the cyclic order of the runs is
T_1^+, T_j^-, T_k^+, T_1^-, T_j^+, T_k^- ({j, k} = {2, 3}). [cert] `bs_check.py 1500`: the three-subtile case never
occurs. BS fails for Ford and Diamond tiles.

## 5. Inputs (summary of the ledger)

Cited Annals: sec. 6 (Fact A); Lemma 7.3 T1 (via the Mass Lemma), T3, T4, T6; Thm 7.4; Claims 7.5, 7.6 (triple
(Q_2^+, T_2^+, S_3^-)), the proof of Claim 7.7 (the endpoint of Q_2^+ ∩ S_3^- in foot(Q)) [cited, implicit; cert O4]; Lemma 8.1 (offsets); the proof
of Lemma 8.2; Lemma 9.7; the body of Lemma 9.8; the adjacency types in the proof of Lemma 9.10; Lemma 10.1.

Project results used: L23 REPORT 9.3 (generic 9.6 identities), 10.6-10.7 and 10.11 (Lemma 8.1 repaired; R14-1..R14-8
written in), 10.12 (Diamond 9.6, all k), 10.13 (Ford 9.6 edge pairs, c > 4); referee 14 secs. 0, 8, 9, 10 (all PASS);
L21 Mass Lemma step 4 and P1 Facts 1-2; LAP Lemmas 0 and 2 with R12 F1.

Not used: odometer values, H(c), SE, F, (LB), FD-SG (only through L26's reduction of (DF)).

Open: **(DF-b)** for K2 ((DF-a) proved by L24 sssym, R15 sec. 5.1/9). For (M): no open input at c_i > 1 directions and
triple points; at unit-parent directions none either: L23 REPORT 10.15 is refereed by R17, docs/referee_18.md: PASS after fix R18-1.

## 6. False statements found

- **Lemma 9.6 is false for Ford tiles** (and its full trichotomy fails for Diamond tiles): smallest C = (4, 1+4i), sec.
  2.3. Annals' proof uses T4/T6, which assume c1 >= c2 > 1, so the statement should be restricted to generic tiles.
  It matters for any argument (the Annals' own proof of Lemma 10.2, LAP's pair lemma F) that recurses through Ford pieces.
- **BS fails for Ford and Diamond tiles** at boundary points where the tile owns two squares (1900 pairs to 1500); it
  holds for generic tiles.
- **The Annals' c_i = 1 sentence** (proof of Lemma 10.2) is false as literally stated at 3-1 seam points (sec. 4.3).
- The full Lemma 9.6 trichotomy for an R-step can fail when the member owning MORE squares at x is decomposed (Ford);
  decomposing the member owning fewer squares works for every circle <= 1500.
- Observation (unit strings). Under Annals' literal "touch" (edge path with >= 2 vertices) no unit string exists
  (R14 sec. 0 item 2: false in all 1,432 instances).
  Note: the circle-dependent diagonal (±(1+i) or ±(1-i)) matters here, see sec. 4. Example: C0 = (28, 49+20i), unit parent (1, 1), v_i0 = (-2, 5),
  seam (-3,3)-(-2,3)-(-1,3)-(-1,4)-(0,4)-(1,4); on one side the bordering squares with lower-left corners (-2,3) and
  (-1,4) meet only at a corner. R14-1 (touch = lattice adjacency, which includes ±(1+i)) repairs this, and Lemma U
  (sec. 4) uses that reading.

## 7. Files

| script | what | range | log |
|---|---|---|---|
| `l25common.py` | placed pieces, relations L/R/S/L\*, DIAG with Lemma 9.6 asserted at each step | | |
| `k2proof.py` | K2, following sec. 3 | c <= 1500 | `k2proof_1500.log` |
| `mproof.py` | (M), following sec. 4 | c <= 1500 | `mproof_1500.log` |
| `bs_check.py` | Lemma BS (generic) and the END form (all circles) | c <= 1500 | `bs_check_1500.log` |
| `lemma96.py` | Lemma 9.6 per circle (generic: full; all circles: DIAG form; Ford corner failures) | c <= 1500 | `lemma96_1500.log` |
| `strings.py` | string geometry at seam points (ALL / DIAG / NONE, by c_i) | c <= 600 | `strings_600.log` |
| `u_check.py` | (U') on unit-parent seams, and (U) | c <= 1500 | `u_check_1500.log` |
| `unit_cross.py` | invariant unit diagonal δ = v(U, C_i); string adjacency, endpoint identity (E), telescoping through R^- | c <= 1500 | `unit_cross_1500.log` |
| `dfprobe.py`, `fordprobe.py` | Ford steps met by DIAG (sec. 2.3) | c <= 300-400 | (numbers quoted in 2.3) |
| `chain.py`, `k2diag.py`, `webdiag.py` | exploratory searches (branch statistics) | | |

Run from a scratch copy: `git archive HEAD lines | tar -x -C <dir>; cd <dir>/lines/L25; python3 k2proof.py 1500`.
