# Referee 28 (written by R27): FD-ID, L23 REPORT 11.26 (66ad5e4), PROOFMAP N8 (e2b7122)

Brief: docs/lines.md, "## R27". Object: L23 REPORT 11.26 (M69), "the sec. 9-10 odometer of a Ford/Diamond circle is
the sec. 4 one", with `annals_fdid.py` and its logs. Paper: Levine-Pegden-Smart, arXiv 1309.3267v4, LaTeX source
(`gamma.tex`) fetched from arxiv.org/e-print into a scratch directory outside the repo. Nothing from it is committed.
The quotes below are single sentences. Numbering: I recomputed it from the source (`\newtheorem{lemma}[theorem]`,
numbered within sections). Lemma 4.1 = `l.fordodo`, 4.5 = `l.diamondodo`, 5.1 = `l.lattice`, 5.2 = `l.lattice1`,
Prop. 5.4 = `p.fordlattice`, 5.5 = `p.diamondlattice`, 7.1 = `d.T0`, 9.2 = `l.gluing`, 9.3 = `d.O0`, 9.5 = `l.osym`,
10.1 = `l.periodic`. All of 11.26's citations point at the right objects.

Secs. 1-2 (items 1-2) were pushed first, at 51c973e. Secs. 3-6 complete the report.

## 0. Bottom line

| Claim | Verdict |
|---|---|
| Item 1: the statement is enough for every consumer | **PASS WITH FIX** (FIX 1-3). One requirement is unstated: (R, H) is common to a circle and its whole hierarchy. |
| Item 2: base frames, the Annals citations | **PASS WITH FIX** (FIX 4-5, NIT 1-3). Every citation says what is used, given the two known base errata, which must be listed as inputs. |
| Item 3: transport lemma E, A-transport | **PASS.** Re-derived independently, plus the residual's exact form and the pair-vector (flip) case. |
| Item 4: induction and coverage | **PASS WITH FIX** (FIX 6). It covers every Ford and Diamond circle in every period. The J part is **proved**, not only symbolic: steps 3-5 are uniform in (R, H), and 10.15(1) proves the J data transport. 11.26's "covered symbolically only" undersells it. |
| Item 5: scripts | **PASS WITH FIX** (FIX 7). Clean rerun IDENTICAL (both logs). Independent check PASS: 4,191 circle-instances, periods −1, 0, +1, to c = 1500. But L23's gate cannot see the sign of R, does not check the subodometer clause, and its mutant is weak. A base-frame 180° mutant **passes** it. |
| 11.27 (EF-4) SLOPE, post-Diamond (sec. 8) | **PASS WITH FIX** (FIX 8, NIT 4). L1 verified independently. The lift is sound given the tile part's case constancy (under R25). The coverage key is not injective by construction, but it is at c ≤ 1500 (checked with a geometric key). |

Sec. 9 checks L23's application of FIX 1-5 (30046e6), and sec. 10 checks FIX 6-7 (93635a7). All are applied. Residues: the LAP l. 604 heading, and NIT 5 (gate keying). **Closing: FD-ID [proved], R27 PASS, fixes applied.**

**Overall: FD-ID [proved], PASS WITH FIX.** No mathematical error. The fixes are: the unstated uniformity of H,
inputs and errata to list, one citation error, consumer wording, and gate coverage (sign of R, pieces, labels).

## 1. Consumers (item 1)

I grepped for FD-ID, "FD identification", "up to affine", "R12 F4", "sec. 4 normalisation" and "lattice symmetry"
over every `*.md` in the repo. These are all the places that use FD-ID, and what each one takes from it.

Notation. FD-ID gives g_C(R x + t) = g*(x) + Q(R x + t), with R a grid rotation, Q integer-valued of degree 2 with
traceless Hessian H, plus the clause that the Def. 9.3 subodometers of h_C are the images of the sec. 4 pieces.

| # | Consumer | What it uses | Enough? |
|---|---|---|---|
| C1 | LAP 2, proof of W, FD case (PROOFMAP N1 via N8) | Lap g_C = 1 on ∂T_C, from Lemma 4.2 / 4.6 for g*. Uses: the tile of C is R(tile of C*) + t, and Lap(g* ∘ R^-1) = (Lap g*) ∘ R^-1 for a grid rotation, plus Lap Q = H11 + H22 = 0 **exactly on Z²** (the discrete Laplacian of x^T H x/2 + linear is tr H). | Yes. |
| C2 | LAP 6.1, FD base of N0 (Lap g_C = P_C at FD circles) | As C1, plus the interior clause of 4.2 / 4.6, which counts how many subtile boundaries contain x. So it also uses the subodometer clause (pieces are images of the E_i / D_{k-1}, units). | Yes, with the subodometer clause. Lap only. |
| C3 | LAP 8.5 transfer, steps 2-3: FD-SG, SE-cross at FD pieces, Diamond-corner one-owner clause (PROOFMAP N17) | ε = G_T(y) − G_S(y) and dev = G_S − g. Step 3 needs four things. (a) Tile and pieces map by x ↦ R x + t, **with their ± labels**. (b) R maps squares to squares (true for rotations). (c) Φ(G_S) is again a transport of g_{σ C_S}. That needs the identity at the **piece circles** C_S (Ford, Diamond, unit), **with the same H as at C**. (d) The quadratic and affine terms cancel in G_S − g. | Yes, given (c). (c) holds: H depends only on the frame class, and the pieces of a circle are in its class (sec. 4 below). But 11.26 does not state (c) as part of FD-ID. **FIX 1.** |
| C4 | LAP 8.6, "N_{A→U} ≤ 1 at every seam end"; COMPARE 3.x "N ≤ 1"; L27 CORNER.md (EF) "A's FD-ID frame" | Tile layout only: E_i squares, overlaps interior, "Ford pieces have only Ford or unit subtiles". | Yes (subodometer clause). No values used. |
| C5 | L27 CH.md 7.2, N0-Ford ("the sec. 9 placement differs by a lattice symmetry that preserves L\*") | Layout, labels, and invariance of the L\* relation slope(Y) − slope(X) = A_{C_i}(cent Y − cent X) for pieces of one unit circle. Under the transport, slopes go to R s + H R c and A to R A Rᵀ + H. So L\* is preserved **iff the same H is used for A_{C_i}** (part A applied to the unit circle). | Yes, given FIX 1 (same H for units). "Lattice symmetry" is the wrong word; it is a grid rotation plus a harmonic quadratic. Wording only. |
| C6 | COMPARE 3.4 (`cmp_sg`: "W holds for FD circles (Lemmas 4.2, 4.6 + FD-ID)") | Lap only, as C1. | Yes. |
| C7 | LAP 13 (L29/L31 record conventions): "by FD-ID the record is g_pq transported by a grid symmetry plus an integer affine function" (l. 1393); 13.6(a) "V is ... g_C transported by a grid symmetry plus an integer linear part" (l. 1491) | 13.6(a) uses Lap V = Lap g_C ≤ 1: fine. Theorem 13.1 / Cor. B use the periodic part ψ and its minimisers. ψ transports exactly. With A_C = R A* Rᵀ + H and Q of Hessian H, ψ_C(R x + t) = ψ*(x) + (affine). Both sides are Λ-periodic, so the affine term is a constant. | Yes for what is used. **But the sentence is false as written for right-line Ford circles.** There H ∈ H_ρ + Z J, so H_11 = 1 ≠ 0, and no grid symmetry, including reflections, makes the difference affine. (`r28_paper_checks.py` P4: for q ≥ 2, none of the 8 grid symmetries, reflections included, gives H = 0 against any left-line Ford circle of the same q. For units it can.) **FIX 2** (wording). |
| C8 | Status lines: LAP 2 (l. 103-108, "up to translation and affine terms", "[cited, implicit] + [cert]"); LAP 8.5 step 2 (l. 603-618); REPAIR_SUMMARY l. 32-38, 75, 81-82, 100; COMPARE l. 671, 750 ("[cert to 1500]") | Status and wording only. | Stale: they predate M69. **FIX 3.** |

**Does any consumer use more than Lap and ε/dev?**
- Yes, but nothing that "harmonic quadratic plus affine" cannot supply.
- C2 and C4 use the **subodometer clause**, which is purely geometric.
- C3 and C5 use **uniformity of H across the hierarchy**. Pieces must transport with the same (R, H) as the circle, so that global extensions and the L\* relation transport.
- C7 uses the **periodic part**, which transports exactly (up to a constant).
- No consumer uses second differences of g_C along an edge in the sec. 9 frame. FD-SG's tip computation uses (A_U)_11 = 1, but in the sec. 4 frame, and it is then transferred through ε. In a ρ frame Q_H would change edge second differences by H_11 = ±1, so a consumer that did use them would need the sec. 4 frame. None does.

**Consistency with LAP 8.5 step 2.**
- LAP decomposes 11.26's ρ (z ↦ 2+2i−z) as the shift z ↦ z + 2 + 2i after z ↦ −z.
- For z ↦ −z it takes h = 0 with R the 90-degree rotation. That is right: with A = I/(2c) + ½M(z0), M(z) = [[x, y], [y, −x]], we get R A Rᵀ = A(−z0).
- The shifts get h_w, with Hessian ½M(2 + 2i) = [[1, 1], [1, −1]] = H_ρ.
- So LAP's (R, h) and 11.26's (R, H_ρ) agree. No consumer took "h_σ = 0 for ρ" to mean 11.26's ρ.

**FIX 1 (11.26 statement).** Add: "For each frame class, (R, H) is common to C and to every circle of C's Def. 9.3
hierarchy (its pieces at all depths, unit circles included). That is, A_{C'} = R A_{C'*} Rᵀ + H for every such C'." The
proof already gives this: part A holds for every (c, w), units included, and step 5 transports whole hierarchies. LAP
8.5 step 3 and CH 7.2 need it. Also say the representation is not unique. A left-line Ford circle in period n can be
read with C* = C and H = 0, or as a period translate with H = nJ. A unit circle is both left-line and right-line. A
consumer must use one representation for a whole hierarchy.

**FIX 2 (LAP 13, l. 1393 and l. 1491).** Replace "plus an integer affine function / integer linear part" with "plus a
harmonic integer quadratic (zero for left-line Ford circles) plus an integer affine function". Add one line: the
periodic part transports up to a constant, so Cor. B and Thm 13.1 are unaffected.

**FIX 3 (status lines).**
- LAP 2 l. 103-108: "up to translation and affine terms" becomes "up to a grid rotation, a harmonic quadratic and affine terms", and "[cited, implicit] + [cert]" becomes "[proved, L23 11.26; referee R27]".
- LAP 8.5 step 2 l. 614-617: the same.
- REPAIR_SUMMARY l. 32-38, 75, 81-82, 100: the same.
- COMPARE l. 671, 750: the same.
- CH.md l. 232, 270: "lattice symmetry" becomes "grid rotation plus harmonic quadratic (FD-ID)".

**Verdict, item 1: PASS WITH FIX (FIX 1-3).** "Up to a harmonic quadratic plus affine" is enough for every consumer.
FIX 1 makes explicit a uniformity that two consumers need and that the proof provides. FIX 2 and FIX 3 are wording and
status.

## 2. Base frames against the paper (item 2)

### 2.1 The Annals statements, against `gamma.tex`

| 11.26 cites | Paper's own text (v4) | Matches the use? |
|---|---|---|
| Uniqueness after Lemma 9.5 | After `l.osym` (= 9.5): "(Note that, inductively, the definition immediately gives that tile odometers for a given circle are unique up to odometer translation.)" Odometer translation is (e.translate): T(h1) = T(h2) + v, h1(x) = h2(x + v) + a·x + b, v, a ∈ Z², b ∈ Z. | **Yes**, as used in step 1. It is a parenthetical, not a lemma. I supply its proof in 2.3 so that step 1 does not rest on an unproved aside. The paper's sign (x + v with T(h1) = T(h2) + v) is a typo for x − v. It is harmless, since v ranges over Z². |
| Lemma 9.2 (`l.gluing`) | "If H is a collection of pairwise compatible partial odometers such that T = {T(h)} is a hexagonal tiling, then there is a function g : Z² → Z, unique up to adding a constant, which is compatible with every h ∈ H." | **Yes.** Step 2 uses both existence and "unique up to a constant". |
| Lemma 10.1 (`l.periodic`) | Statement: g_C exists, restricts to a tile odometer, satisfies (e.periodic) on Λ_C, and g_C − ½xᵀA_C x − b·x is Λ_C-periodic. The **proof** defines the family h(k, l)(x) = h(x − k v10 − l v20) + (k a10 + l a20)·x, claims overlapping members are left-lattice adjacent and hence compatible, and glues by 9.2. | **Yes, but the step uses the proof, not the statement.** 11.26 step 2 needs g_C to be *the 9.2 gluing of that family*, and the statement only asserts existence. Cite "Lemma 10.1's proof (family h(k, l), glued by 9.2)". NIT 1. |
| Lemma 4.1 rules (`l.fordodo`) | g(x + (0,−q)) = g(x) + (−p, 0)·x; g(x + (q, q1)) = g(x) + (p1, p)·x + q1 p; g(x + (−q, q2)) = g(x) + (p2, −p)·x − q p2; then E_1..E_4 copying rules, E_2 with "+ (p2,p2)·x − p2 q2 + 1". | **Yes.** Step 2 needs only that the linear parts are a = A_pq v for the three generators. I checked (sympy, `analysis/referee_28/r28_paper_checks.py` P1) that (−p, 0), (p1, p), (p2, −p) equal A_pq v for v = (0, −q), (q, q1), (−q, q2) when p1 q − q1 p = 1 and p2 q − q2 p = −1. The constants are irrelevant to 9.2's compatibility test. |
| Lemma 4.5 rules (`l.diamondodo`) | v = (0, −2k), (k+1, k), (−k−1, k) with a = (−k, k−1), (k, 1), (0, −k), plus the closed form on T_k. | **Yes**, the same way: a = A_k v (P2). |
| Prop. 5.4 / 5.5 vectors | 5.4: v = q + q1 i, −q + q2 i, −q i; a = p1 + p i, p2 − p i, **−p i**. 5.5: v = k+1+ki, −k−1+ki, −2ki; a = k+i, −ki, −k+(k−1)i. | 5.5: yes, and they equal Lemma 4.5's. 5.4: **a(C3, C0) = −p i is a misprint for −p**. Lemma 4.1's own rule has (−p, 0), and A_pq (0, −q) = (−p, 0). This is already recorded (REPORT 9.6, R18). Step 2 uses the Lemma 4.1 rule, so it is unaffected. R18 also found that the printed (v, a) are the **negatives** of the forest's. That is harmless here, because Λ = −Λ. |
| Lemma 5.2 (`l.lattice1`), "a_i0 = A v_i0" | The statement is Λ_C ⊆ L_C. The identity a_i0 = A_{C0} v_i0 is display (e.ai0vi0) **in its proof**, for a proper quadruple. The proof opens: "If C_0 ∈ B has radius 1, then Λ_{C_0} = L_{C_0} = Z² and there is nothing to prove." It is derived from Lemma 5.1(d). | **Yes, with two caveats** (NIT 2, FIX 4). (i) It is in the proof, for c0 > 1 only. Step 4 needs a = A v for **every** ordered parent/child pair, including unit children (pair vectors (P, U), P ∈ {lines, other unit}). That case is REPORT 10.15(1) / L27 UPRIME, not 5.2. (ii) 5.1(d) is false for the paper's printed base data (a32 = 1, a21 = z, a13 = −1−z). 5.2's identity holds only with the corrected base (REPORT sec. 2; `annals_odo` docstring). My own builder (sec. 5) derives the base a-data from 5.1(d) rather than copying them. |
| Def. 9.3 (`d.O0`) offsets | cent(T(h_i^±)) − cent(T(h_0)) = ±½(v_kj − i v_kj), and "c_i = 0 or slope(h_i^±) − slope(h_0) = ±½(a_kj + i a_kj)"; unit base "h(1+i) = Im(z)/2". | Offsets: **yes**, as in transport lemma E. Unit base: the paper prints Im(z)/2. FD-ID step 5's unit case needs the corrected m = Im z = (A_C)_12 (REPORT sec. 2). With Im(z)/2 the unit case fails: the transported mixed difference is 1 − Im(z)/2, and the required one is Im z'/2 = (1 − Im z)/2 (`r28_paper_checks.py` P5; P3 records the Prop. 5.4 misprint). **FIX 4:** list this erratum and the base-data erratum among 11.26's inputs. |
| Def. 7.1 / prototile uniqueness (used implicitly in step 1) | After `d.T0`: "Note that by induction, any circle in B has at most one prototile up to translation". | Needed, so that g*'s domain ([0,q]² or T_k) and T(h_{C*}) are translates. 9.6 / 9.7 show they are prototiles for C*. **Yes.** |

### 2.2 Steps 1-2 of the proof

**Step 1** (h_{C*} = g*(· − t) + α·x + β on the tile). It uses three things.
- (a) g*|tile is a Def. 9.3 tile odometer of C*. That is REPORT 9.6 / 9.7, refereed by R18 (PASS WITH FIX, fixes applied in M50; I did not re-referee them).
- (b) Prototile uniqueness up to translation.
- (c) Uniqueness of tile odometers up to odometer translation.

The conclusion follows. α ∈ Z² and β ∈ Z, because odometer translations have integer data. **PASS.**

**Step 2** (global). Let G(x) = g*(x − t) + α·x + β and w = k v10 + l v20 ∈ Λ. Lemma 4.1 / 4.5's rules, composed,
give g*(y + w) = g*(y) + (A* w)·y + c_w, because their linear parts are a = A* v, as checked above. With a_i0 = A_{C*} v_i0
(Lemma 5.2's proof, corrected base) and A* = A_{C*}, this gives:

G(x) − h(k, l)(x) = [g*(x − t) − g*(x − t − w)] − (A* w)·x + α·w = −(A* w)·t + c_w + α·w, a constant on T + w.

So G is compatible with every member of the family, and 9.2's uniqueness gives g_{C*} = G + const. I redid this
algebra by hand. It needs nothing beyond the cited statements and the two errata. **PASS** (NIT 1: cite 10.1's proof,
not its statement).

### 2.3 Proof of the uniqueness sentence after Lemma 9.5

This is my own proof, not in 11.26 or the paper. It is short, and it removes the only [cited] aside that step 1 rests
on.

Claim: if h, h' are Def. 9.3 tile odometers of the same C ∈ B, then h' is an odometer translation of h.

Induction on c.
- Lines: singletons, trivial.
- Units: the paper allows "any translation of h'" only.
- c > 1. Let T(h') = T(h) + v (prototile uniqueness). The pieces are placed by centroid offsets from cent(T0), so
  each piece of h' is the piece of h at the same label, translated by v. By the induction hypothesis,
  h'_i^± = h_i^±(· − v) + a_{i,±}·x + b_{i,±}.
- A grid translation does not change the slope, and adding a·x adds a. So slope(h'_i^±) − slope(h_i^±) = a_{i,±}.
- Def. 9.3 fixes slope(h_i^±) − slope(h0) for every piece with c_i > 0. So a_{i,±} = slope(h'0) − slope(h0) =: a for
  all non-degenerate pieces. In particular a ∈ Z².
- Def. 9.3 glues with offset constant 0 (the "∪"). So b_{i,±} is the same for any two pieces that share a vertex.
  The pieces' vertex sets cover T0 and the overlap graph is connected, so all b agree.
- Hence h' = h(· − v) + a·x + b.

**Two conditions are implicit.**
1. At least one non-degenerate piece. This holds for c > 1.
2. Connectivity of the pieces' overlap graph. T0 is a disc and the pieces tile it. Annals Lemma 7.3 (T3) gives
   touching pieces. This is [cited].

Neither is an issue at Ford / Diamond circles, where the pieces are explicit: the E_i, or D_{k−1} ×2 plus four units.

**Definitional NIT 3.**
- Annals defines the slope as an average "over squares {x, x+1, x+i, x+1+i} ⊂ T", with T a vertex set (sec. 9 opening).
- For a tile with a one-square notch, that set would include the notch square.
- Transport lemma E needs "squares of the tile", because slope(Q_H) = H·(mean square centre) + diag(H)/2 must use the
  same squares as the centroid.
- `annals_odo.slope` and my code both use the tile's squares. Ford and Diamond tiles have no such notches (squares and
  L1-balls), so FD-ID is unaffected.

### 2.4 Verdict, item 2

**PASS WITH FIX.** Every Annals statement 11.26 cites says what 11.26 uses, with the following fixes.
- NIT 1: Lemma 10.1's family is in its proof.
- NIT 2: a = A v is in Lemma 5.2's proof, for c0 > 1. Unit children come from 10.15(1) / UPRIME.
- FIX 4: list the two base errata (Def. 9.3 unit value Im z, not Im(z)/2; the corrected a-base) as inputs. Step 5's
  unit case is false with the printed value.
- Citation error, **FIX 5**: step 4 and the input list credit the ρ v-transport to "R19 referee_20 sec. 6". It is
  **R18, docs/referee_19.md sec. 6** (`analysis/referee_19/r19_rho_step.py`). referee_20 sec. 6 is about T6 at Ford.
  R18's transport is proved by induction on the forest from the two c = 4 roots, which were checked on real data, an
  exact finite base.

## 3. Transport lemma E and A-transport (item 3)

Own code: `analysis/referee_28/r28_transport.py` (sympy; log `r28_transport.log`, all PASS). I used my own
conventions throughout: R is multiplication by u ∈ {1, i, −1, −i}, and A_C = I/(2c) + ½M(w/c) with
M(x + iy) = [[x, y], [y, −x]]. I derived that form of A_C from Annals (e.ai0vi0), a_i0 = v/(2c) + (z0/2) conj v. I did
not take it from `annals_odo.AC`.

| Check | Result |
|---|---|
| E1: centroid offsets ±(v − iv)/2 go to R c exactly, any H | PASS (4 rotations × 2 signs) |
| E2: slope residual (R s + H R c) − (offset from v' = Rv, a' = Ra + HRv) | equals **−s·(tr H/2)·i R v** exactly. So it vanishes iff tr H = 0 (v ≠ 0). This sharpens 11.26's "proportional to tr H". |
| E3: the Annals square-slope of Q_H over a square with centre m is H m + diag(H)/2 | PASS. So slope differences of Q_H are H·(centroid differences), the step 5 claim. This needs "slope over the tile's squares" (NIT 3). |
| E4: Q_H = H11 x1(x1+1)/2 + H12 x1x2 + H22 x2(x2+1)/2 | PASS. Integer-valued for integer H, as step 5 says. |
| E5: H(iw) = −i H(w) for all w ⟺ tr H = 0 | PASS |
| E6: pair vectors via the flip (Lemma 5.1(c): v_kj = i v_jk, a_kj = −i a_jk). From a = A v on the child pair and A' = R A Rᵀ + H, the flipped pair transports by the same rule **iff tr H = 0** | PASS. This is the "pair vectors" bullet of step 3, done directly rather than through SINST Lemma T. |
| A1: ρ (w ↦ c(2+2i) − w), R = ±90: A' − R A Rᵀ = [[1, 1], [1, −1]], both signs; z ↦ −z: H = 0; period w ↦ w + 2ci: H = J | PASS, symbolic in (c, w), c ≠ 0 |
| A2: a = A v ⇒ a' = A' v' = R a + H R v | PASS for (±90, H_ρ) and (id, J) |
| A3: mutants (a reflection instead of R; w ↦ c(2+2i) + w) | the difference depends on (c, w), so no constant H. Gate live. |
| U1: unit base. A rotated unit odometer has mixed difference −m; Q_H adds H12; the result equals (R A Rᵀ + H)_12 | PASS, for ρ both signs and for J. With the printed m = Im(z)/2 it fails (`r28_paper_checks.py` P5). |

**What A-transport does not cover.**
- Step 4's derivation of a' = R a + H R v needs **both** inputs below for every pair vector that Def. 9.3 uses at an
  FD circle or at a circle in its hierarchy (c = 4 roots included):
  - v' = R v, which is R18 for ρ and the identity for J;
  - a = A v, which is Lemma 5.2's proof for c > 1 and 10.15(1) / UPRIME for unit children.
- Those are cited. I re-checked them numerically only: `r28_fdid_indep.py` asserts Lemma 5.1(d) (v² and 2va) on
  every generated pair and a_i0 = A_C v_i0 on every quadruple, in 5 periods to c = 1500.

**Verdict, item 3: PASS.**

## 4. Induction and coverage (item 4)

**Coverage.** These cases are geometrically exhaustive, and I checked them on the build.

| Circles | Representation | Status |
|---|---|---|
| Ford circles tangent to Re z = 0 | C_pq for **every** reduced p/q (Annals sec. 4.1, classical). C* = C, H = 0, in every period. | 9.6 covers all p directly. |
| Ford circles tangent to Re z = 2 | ρ is a bijection between the two lines' Ford circles, so these are exactly the ρC_pq. C* = ρC, H = H_ρ. | Step 5 with R18's data transport. |
| Diamond circles, i.e. circles with two unit parents (non-Ford) | In the gap between units 1 + 2ni and 1 + 2(n+1)i they form two Pappus chains: x < 1 (T_n D_k) and x > 1 (T_n ρ D_k, since ρ swaps the two units and maps x to 2 − x). C* = D_k, H = nJ or H_ρ + nJ. | Step 5 with 10.15(1) for J. |
| Units | They are Ford with q = 1, on **both** lines. Every (R, H) of A-transport works. | Base of the induction. |

`r28_fdid_indep.py` checks, on the build to c = 1500 in periods −1, 0, +1:
- the parent-based classification (a line parent means Ford; two unit parents means Diamond) equals the geometric one
  (w1 ∈ {1, 2c−1}; Im of the centre odd);
- every Diamond circle is exactly T_n D_k or T_n ρ D_k for one k;
- the FD hierarchy is closed under parents (Ford parents are Ford, unit or line; Diamond parents are Diamond or unit).

Per period: Ford left 449, Ford right 449, Diamond x < 1: 25, Diamond x > 1: 25. That is **948**, which matches L23 and R12.

**The induction.**
- The induction on curvature runs over the hierarchy of the circle. That hierarchy is closed and bottoms out at
  units, where U1 applies, and lines, where the footprint transports by E1.
- The data at every quadruple of the image hierarchy are the transported data.
  - For ρ: R18 (referee_19 sec. 6), by induction on the forest from the two c = 4 roots, which are checked exactly.
    One correction to R18's wording: "the forest maps to itself slot for slot" is false at the right-line c = 4
    roots. There, my build finds the slot index rotated by a parent rotation: (4, 7+4i) and its translates; circle
    and sign match. It is harmless. Def. 9.3 and the pair vectors are invariant under parent rotation: the T_i^±
    sign is attached to the pair (j, k), not to the slot number. Descendants inherit one fixed rotation. This is
    exactly REPORT 10.4's "not written" item. The c = 4 base is exact, so it is now discharged.
  - For J: REPORT 10.15(1), "All translates" (base a-data change by Jv, J intertwines the successor rule).
- Step 5's "uniqueness and gluing give the global statement" is fine. The transported global function satisfies the
  quasi-periodicity with v'_i0 = R v_i0 and a'_i0 = R a_i0 + H R v_i0, because Q_H(x + w) − Q_H(x) = (H w)·x +
  const. So it is compatible with the image circle's Lemma 10.1 family.

**Is the period-J part proved, or only symbolic?** Proved.
- Steps 3-5 are written for a general traceless H (11.26 says "resp. of the translate").
- The J data transport is 10.15(1) [proved; refereed R17].
- The unit base holds for J (U1).

What is missing is only (i) the words "with (R, H) = (id, J) and data transport 10.15(1)" in step 5, and (ii) any
numeric coverage of other periods. My independent check supplies (ii): Diamond x < 1 in periods ±1 with H = ±J
(25 + 25), Diamond x > 1 with H_ρ ± J, and left-line Ford read as period translates of period-0 circles with
H = nJ (449 + 449). All PASS. Mutant noJ (H = 0 at n ≠ 0) fails on all of them.

**The sign of R.**
- On values and pieces, R and −R **both** work. Lemma 9.5's central symmetry (h(−x) is a translation of h) makes the
  180° flip invisible, and the 180° rotation maps E1 ↔ E2 and E3 ↔ E4 (same circles).
- Only the sec. 9 **labels** (T^+ vs T^−) fix the sign. With labels, ε is −1 throughout (R = multiplication by −i,
  sec. 4 frame to sec. 9 frame), which matches R18's e = −i. In the base frames R = id, and 180° is excluded.
- LAP 8.5 step 3 uses the labels ("same-sign seam ends"), so consumers need the labelled R.
- 11.26 states "tile vectors times εi" and leaves ε free. That is correct as a statement, and the sign is fixed by
  the data transport.

**FIX 6 (11.26 step 5 / step 6).**
- Say explicitly that the J case is step 5 with (id, J) and 10.15(1). Replace "The period shift J is covered
  symbolically only" with "proved (steps 3-5 with H = J, data transport 10.15(1)); numeric gate: one period in
  `annals_fdid.py`, three periods in R27's `r28_fdid_indep.py`".
- Add a sentence that ε (the sign of R) is fixed by the ± labels: ε = −1, as in R18. It is not visible in values.

**Verdict, item 4: PASS WITH FIX (FIX 6).**

## 5. Scripts (item 5)

**Clean rerun.**
- `git archive HEAD | tar -x` into a scratch dir.
- `annals_fdid.py 1500`: **IDENTICAL** to `annals_fdid_1500.log` (14 s, exit 0).
- `annals_fdid.py 300 --mutant`: **IDENTICAL** to `annals_fdid_mut_300.log` (RESULT FAIL, exit 1).

**What L23's gate does and does not test.** I read the script line by line and mutated it in the scratch copy
(`r28_l23gate_mutants_300.log`).
- It is prescriptive in C* and H. Wrong-H mutants FAIL: H = 0 for ρ, H with trace 2, and R = 180° for ρ.
- **The sign of R is invisible to it.** Forcing R = 180° in the base frames gives **RESULT PASS**. Its printed
  "S = rotation +90" for ρ is just the first candidate tried. The label-correct one is −90 (sec. 4 above).
- **It does not check the subodometer clause** (the second bullet of FD-ID's statement, which C2-C5 use), nor the
  ± labels.
- Its own mutant (one value + 1) is weak. It catches only a corrupted g*, never a wrong prediction.
- The "integer gradient" check applies only in base frames. In ρ frames it relies on the A_C tie. That is fine,
  because Q_H is integer-valued (E4) and the gradient there is a free affine term.
- It covers one period.

**Independent check** (`r28_fdid_indep.py`). My own code, importing nothing from the project.
- Forest:
  - base quadruples for each period;
  - base a-data **derived** from Lemma 5.1(d), not copied;
  - successor rule from the paper;
  - Lemma 5.1(d) and a_i0 = A v_i0 asserted on every pair.
- Def. 9.3 builder:
  - corrected unit value;
  - pieces placed by centroid and slope offsets;
  - gluing constants checked on every shared vertex;
  - slope(h0) recomputed;
  - area and line footprints checked.
- Sec. 4 functions: Lemma 4.1 by its own recursion, with every prescription required consistent; Lemma 4.5's closed
  form; the pieces E_i, D_lo/D_hi and the four units, with the union lemma asserted.
- The test is prescriptive: (C*, R, H) is predicted from C's position. It requires all of:
  - h_C(R x + t) − g*(x) − Q_H(R x + t) affine with **integer** gradient on every vertex of T_C;
  - the **pieces** (circle, squares; line footprints) equal the images of the sec. 4 pieces;
  - the **sec. 9 labels** (circle, sign) of h_C's pieces equal the transported labels of C*'s own build (ρ and J
    cases).

`r28_fdid_indep_1500.log` (1 min 52 s): **RESULT PASS**, 4,191 circle-instances.
- Periods −1, 0, +1: Ford left 449 each; Ford left read as J-translates, 449 each; Ford right 449 each;
  Diamond x < 1 25 each; Diamond x > 1 25 each.
- R fixed by labels: id in the base and J frames, −90 in the ρ frames, in every instance.
- In each frame both ±R pass on values and pieces, as predicted. This is recorded, not hidden.

**Mutants** (`r28_fdid_mutants_300.log`, K = 300). Each must give RESULT FAIL, and does.

| Mutant | What it breaks | Caught by |
|---|---|---|
| H0 | ρ frames with H = 0 (an "affine-only" FD-ID) | values: all 315 ρ-class circles |
| Htr | H_ρ + I (trace 2) | values: all 315 |
| refl | a reflection in place of the rotation | values: all 315 |
| wrongp | left Ford with g*_{−p,q} in place of g*_{p,q} | values: all 285 |
| noJ | H = 0 in periods ±1 | values: all 210 (20 Diamond x < 1, 190 J-read Ford) |
| wrongsign | R forced to the other sign | values pass, **labels** fail: all 915 instances |
| unit_half | the printed unit value Im(z)/2 | builder: slope shift not integral (14 circles) |
| paperbase | the printed base a-data | forest: Lemma 5.1(d) fails at the first c = 4 pair |
| swaplab | swap every ± in the label clause | **PASS: vacuous by construction.** Swapping every sign is the same as choosing −R, which the search then picks. Kept in the log as a recorded non-mutant. `wrongsign` is the meaningful version. |

**Non-vacuity.**
- All four classes are present in all three periods, and every class count is positive.
- Every real mutant fails on every circle of the class it targets.
- The label clause has teeth (wrongsign).
- The base-frame label clause compares C with itself (C* = C). There it is vacuous. Base-frame labels are 9.6/9.7's
  content (E_1 = T_1^± etc.), refereed by R18. I did not re-check them.

**FIX 7 (annals_fdid.py).**
- (a) Add the subodometer clause and the label clause, as in `r28_fdid_indep.py`, or cite it.
- (b) Print the label-fixed R, not the first passing one.
- (c) Add prediction mutants (H0, refl, wrongsign).
- (d) Optionally add periods ±1.
- Until (a) is done, the gate certifies only the first bullet of FD-ID's statement.

**Verdict, item 5: PASS WITH FIX (FIX 7).**

## 6. Fixes, collected; what I could not check

| # | Where | Fix |
|---|---|---|
| FIX 1 | 11.26 statement | (R, H) is common to C and to every circle of its Def. 9.3 hierarchy (units included). Note that the representation is not unique, so one representation must be used per hierarchy. |
| FIX 2 | LAP 13, l. 1393 and l. 1491 | "integer affine / integer linear part" becomes "harmonic integer quadratic (0 for left-line Ford) plus integer affine". The periodic part transports up to a constant. |
| FIX 3 | LAP 2 l. 103-108; LAP 8.5 step 2; REPAIR_SUMMARY; COMPARE l. 671, 750; CH.md l. 232, 270 | Status [proved, 11.26, refereed R27], and wording "grid rotation plus harmonic quadratic". |
| FIX 4 | 11.26 inputs | List the corrected unit base value (Im z, not Im(z)/2) and the corrected base a-data (Lemma 5.1(d)). Step 5's unit case and Lemma 5.2's identity depend on them. |
| FIX 5 | 11.26 step 4 and inputs | "R19 referee_20 sec. 6" becomes "R18 referee_19 sec. 6 (`r19_rho_step.py`)". The data transport holds up to a parent rotation at the right-line c = 4 roots (sec. 4). |
| FIX 6 | 11.26 steps 5-6, gate paragraph | The J part is proved (steps 3-5 with (id, J), 10.15(1)). ε is fixed by the labels (ε = −1). |
| FIX 7 | `annals_fdid.py` | Pieces and labels clause, label-fixed R, prediction mutants. |
| NIT 1 | 11.26 step 2 | Cite Lemma 10.1's **proof** (family h(k, l)). |
| NIT 2 | 11.26 step 4 | a = A v is display (e.ai0vi0) in Lemma 5.2's proof, for c0 > 1. Unit children come from 10.15(1) / UPRIME. Prop. 5.4's a30 is misprinted (−p i for −p); already recorded. |
| NIT 3 | Def. 9.3 "slope" | Must average over the tile's squares (not every square with 4 vertices in T). Immaterial at FD tiles. |

**Not checked.**
- REPORT 9.6 / 9.7 themselves (R18's PASS WITH FIX, fixes applied in M50). I used them as inputs, and my
  independent check re-derives their conclusions numerically to c = 1500 only.
- R18's ρ data transport and 10.15(1)'s J transport, as proofs. I read them and used them, and my build asserts
  their consequences numerically (5 periods built, 3 evaluated, to c = 1500).
- Annals Lemma 7.3 (T3) / Thm 7.4 (the tiling and touching structure behind Lemma 9.2's hypothesis and the
  connectivity in 2.3). [cited]
- Annals Lemma 4.1 / 4.5 as proofs. My code runs Lemma 4.1's recursion and requires every prescription to agree for
  q ≤ 38. That is consistency, not a proof.
- Base-frame sec. 9 labels (vacuous in my check; R18's content).
- The L29 record conventions behind LAP 13 (FIX 2 is about the sentence, not about L29's records).

## 7. Files (`analysis/referee_28/`)

| File | What |
|---|---|
| `r28_paper_checks.py`, `.log` | sec. 2: Lemma 4.1/4.5 rules a = A v; Prop. 5.4 a30; no grid symmetry gives H = 0 at right-line Ford; unit base value |
| `r28_transport.py`, `.log` | sec. 3: E1-E6, A1-A3, U1 (sympy) |
| `r28_fdid_indep.py`, `r28_fdid_indep_1500.log` | sec. 5: independent forest + Def. 9.3 + sec. 4, prescriptive FD-ID with pieces and labels, periods −1..1 |
| `r28_fdid_mutants_300.log` | 9 mutants (8 fail, swaplab recorded vacuous) |
| `r28_l23gate_mutants_300.log` | prediction mutants of L23's gate (base-frame 180° passes it) |
| `r28_reruns.sh` | how each log was produced |

## 8. L23 REPORT 11.27: (EF-4) SLOPE at post-Diamond Ford splits (second item, at merged head 03ec227 / be0cc22)

Requested by the orchestrator after FD-ID. I read 11.27 (M73, extended M75-M77) and `annals_ef4_pdslope.py`. I did
**not** read lines/L27/PCHAIN.md sec. 9, L27's independent route.

**Reruns.**
- I extracted a clean copy of the merged head with `git archive` and ran it there.
- `annals_ef4_pdslope.py 1500`: **IDENTICAL** to its log (30 s).
- `--mutant 600`: **IDENTICAL**.

### 8.1 (a) Lemma L1, the average gradient of g_k on a unit square

Claim: for the closed form g = |x0|(|x0|−1)/2 − ⌊(x0−x1)²/4⌋, the Annals square-average gradient on the unit square
with lower-left corner (a, b) is ((a+b)/2, (a−b)/2), plus (1, 0) when a ≤ −1. It does not depend on the parity of a −
b. Its average over T_k is (k/2)(1 − i).

**The script's own check.**
- Its sympy part asserts only "degree ≤ 1" per case.
- It prints the four formulas, and they are the claimed ones. The two parity cases agree, which is the parity
  independence.
- The a ≤ −1 case uses −x0 for both columns. That is right because |0| = −0 at x0 = 0 when a = −1.

**My own check** (`r28_pd_L1.py`, exact enumeration, no sympy, no project imports).
- L1a: the formula holds on all 14,641 squares with |a|, |b| ≤ 60.
- L1b: on each case (sign of a, parity of a − b) the vertex values are quadratic polynomials (⌊u²/4⌋ = (u² − [u odd])/4).
  So the identity holds for all (a, b) once it holds on a 3 × 3 grid.
- L1c: the T_k average is (k/2, −k/2) for k ≤ 60.

L1 is used correctly. Slopes of pieces are Def. 9.3 slopes, i.e. average gradients of the member's odometer, because
pieces at every depth are restrictions (Lemma 9.4). By FD-ID that odometer is F_M plus an affine function, so slope
differences equal F_M's average-gradient differences exactly.

Two side points.
- The script builds F_M with ½xᵀHx rather than Q_H. They differ by a linear term, which cancels.
- It uses the +90 rotation in ρ frames, which is the label-wrong sign (sec. 4). Slopes of actual squares do not see
  the sign (Lemma 9.5), so this is harmless here.

**(a): PASS.**

### 8.2 (b) LIFTGATE + SIGNGATE: what the all-k lift takes from case constancy

The residual slope(P_i) − slope(S_i) − A_C e_i on a class (pattern, child, parity of k, U-case) is a sum of five
terms. Each must be affine in k for k ≥ 3 on that class:
1. member slopes from (S-inst): Q's a-vectors are affine (AFF, 10.12);
2. avg grad F_M over the whole member: R·(k/2)(1 − i), or ((k−1)/2)(1 − i) for the big parent D_{k−1}, plus
   H·cent(M) + const;
3. avg grad F_M over S_i or over the partner: L1 in the closed-form frame, ((a+b)/2, (a−b)/2) + [a ≤ −1](1, 0) rotated,
   plus H·cent(square);
4. A_C e: the unit circle C and the direction e must be **constant on the class**;
5. the quadratic parts, which enter only as H·(centroid differences).

**What it takes from case constancy (L24's tile part).** Exactly two things:
- (i) the same pieces for all k on the class: which member is U, the S_i, the partner and its depth, the unit circle C,
  and e;
- (ii) piece positions affine in k in each member's frame.

Given (i) and (ii), terms 1, 2, 4 and 5 are affine. Term 3 is affine as long as the L1 sign case is fixed.
- SIGNGATE closes that. The sign variable a(k) is a frame coordinate, hence affine by (ii).
- Two values fix it, the other values are checked, and "a(3) ≥ 0 and slope ≥ 0, or a(3) ≤ −1 and slope ≤ 0" gives
  a constant sign for all k ≥ 3. That is correct.
- SIGNGATE's fit is not itself a proof of affinity. Affinity comes from (ii), and the gate only verifies consistency
  with it.
- Parity of a − b does not matter (L1).

LIFTGATE then needs ≥ 2 zeros at k ≥ 3 per class: an affine function with two zeros vanishes. k = 2 is direct. So the
lift is sound **given (i)-(ii) for all k and given that every class occurring at some k appears at k ≤ 26**. Both are
the tile part's case constancy:
- Q-copy classes: L24 14.9, z3 over k, under R25;
- big-parent classes: L24 5f646bf, under R25.

I did not referee those. 11.27's status line names them correctly.

**Mutants of the SLOPE check** (`r28_pd_mutants_600.log`, scratch copies of the script).
- L23's own mutant (A_C(2e)) cannot see the rows with A_C e = 0. 11.27 discloses this.
- I added three, each one line.

| Mutant | Change | Result |
|---|---|---|
| noH | H = 0 in ρ frames (FD-ID without its harmonic quadratic) | FAIL: 360 of 720 checks, half of every row. These are the ρ-chain classes, so FD-ID's quadratic is load-bearing here. |
| sq | S_i's slope taken from the neighbouring square | FAIL: 360 |
| nogU | member-average term dropped | FAIL: 712 |

**NIT 4.**
- 11.27 enumerates one vertical period.
- Other periods follow by J-invariance. Slope differences change by J·Δcent, and A_C by J, with Δcent = e because the
  partner is S_i translated by e. The residual is therefore unchanged, as in 10.15(1).
- Say this in one line.

**(b): PASS**, given the tile part (under R25) and NIT 4.

### 8.3 (c) Is the coverage key injective enough?

The coverage key is (Q, instance kind, s, sorted member circles, U's circle).

**In principle, no.**
- It drops the parent order of a T5 instance. (Pi at +, Pj at −) and (Pj at +, Pi at −) are different configurations
  with the same sorted circles.
- It drops all positions. `instance()` returns X's index, not the parents.
- So "every terminal maps to an enumerated key" could in principle hold while a terminal's actual configuration was
  never checked.

**At c ≤ 1500, it is.** I patched a scratch copy (`r28_pd_keytest.diff`) to add a translation-invariant geometric key:
the set of (circle, doubled centroid − min) over the three members, which determines the configuration.
- The 600 L23 keys correspond to exactly 600 geometries. No L23 key covers two.
- All 1,760 chain terminals (944 Q copy + 816 big parent) have their **geometric** key enumerated.
- No terminal hits an ambiguous key.

So the coverage claim holds to 1500 as stated, by luck of the data rather than by construction of the key. Beyond 1500
coverage is not the gate's business. It is the tile part's case constancy (which patterns occur, for all k), as in (b).

**FIX 8 (`annals_ef4_pdslope.py`).** Replace the key with the geometric one (or add the T5 parent order and s-rotated
offsets), so that injectivity holds by construction.

**(c): PASS WITH FIX (FIX 8).**

**Verdict on 11.27:**
- **PASS WITH FIX** (FIX 8, NIT 4).
- Status: [proved given FD-ID (this report) and the tile part's case constancy (L24 14.9 and 5f646bf, under R25)].
- 11.27 states this status correctly.

## 9. L23's application of FIX 1-5 (30046e6, merged), checked at be0cc22

| Fix | Applied? |
|---|---|
| FIX 1 (uniformity of (R, H) over the hierarchy; non-uniqueness note) | Yes, REPORT 11.26 "Uniformity over the hierarchy", as worded here. |
| FIX 2 (LAP 13) | Yes: LAP l. 1436-1437 ("harmonic integer quadratic (zero for left-line Ford circles) ... periodic part transports up to a constant") and l. 1534. |
| FIX 3 (status lines) | Yes for LAP 2 (l. 104-108), LAP 8.5 step 2 body (l. 616-618), REPAIR_SUMMARY, COMPARE (l. 180, 355, 671, 750, 765), CH.md (l. 208, 232-234, 274-275). **Residue:** the step heading at LAP l. 604 still reads "Equivariance [cited] and FD-ID [cited, implicit; cert]". |
| FIX 4 (errata E1, E2 as inputs) | Yes, with the P5 numbers. |
| FIX 5 (R18 re-citation) | Yes, in REPORT, PROOFMAP N8 and `annals_fdid.py` (docstring, print; log regenerated, only those lines changed). |
| NIT 1, NIT 2 | Yes. |
| FIX 6, FIX 7 (items 4-5) | Not yet. They were sent after 30046e6. The "J covered symbolically only" sentence and the gate's missing pieces/labels clause remain. |

### Files added for secs. 8-9 (`analysis/referee_28/`)

| File | What |
|---|---|
| `r28_pd_L1.py`, `.log` | Lemma L1, independent (exact enumeration) |
| `r28_pd_keytest.diff` | patch to a scratch copy of `annals_ef4_pdslope.py`: geometric coverage key (result quoted in 8.3) |
| `r28_pd_mutants_600.log` | noH, sq, nogU mutants of the SLOPE check |

## 10. Closing check on FIX 1-7 (L23 93635a7, merged; checked at 3bee2af)

**FIX 6 (REPORT 11.26).**
- The J part is now stated as step 5 with (R, H) = (id, J) and 10.15(1), "**proved**, not only symbolic", with the
  numeric coverage attributed correctly (one period in the gate, three in `r28_fdid_indep.py`).
- The sign of R is explained: Lemma 9.5's central symmetry; labels fix ε = −1, R = −90 for ρ, id in the base frames;
  consumers need the labelled R.

All as asked. **Resolved.**

**FIX 7 (`annals_fdid.py`).**
- I read the new code.
- The clauses:
  - (V) values, as before;
  - (P) subodometer clause: C's pieces (size, squares) against the images of the sec. 4 pieces, with Diamond's
    union lemma asserted;
  - (L) label clause: (circle, sign, squares) against C*'s own build transported, circles mapped by ρ; the slot
    index is not compared, which is right (sec. 4: parent rotation at the c = 4 roots).
- R is printed as the label-fixed one, and "exactly one rotation passes" is enforced.
- The mutants are the ones I asked for: H0, refl, sign.
- Clean rerun of the merged head (`git archive`):
  - `annals_fdid.py 1500`: exit 0, IDENTICAL to its log;
  - `--mutant`, `--mutH0`, `--mutrefl`, `--mutsign` at 300: each exit 1, each IDENTICAL to its committed log.

**My base-frame 180° mutant against the new gate** (`r28_closing_base180_300.log`, one sed line: base `allowed = (2,)`):
- **RESULT FAIL.**
- All 105 base circles are rejected **by the labels alone** ("candidate R = rotation 180 rejected by: labels 105").
- In the ρ frames +90 is rejected by labels alone (105) and −90 passes.

This is the catch the pre-M78 gate missed. **Resolved.**

**NIT 5 (new, minor).**
- (P) keys pieces by size, not by circle, so in the base frame it cannot tell the two Diamond unit circles (1, 1) and
  (1, 1+2i) apart.
- (L) is a self-comparison there, so it cannot either.
- Which unit circle owns which unit square of T_k is therefore not gate-checked in base frames. It is 9.7 / R18's
  mixed-difference argument, and `r28_fdid_indep.py` checks it (pieces compared with circles; PASS to 1500, periods −1..1).
- Keying (P) by circle would close it. No consequence.

**FIX 1-5:** applied (sec. 9). The one residue remains:
- LAP l. 604's step heading still reads "FD-ID [cited, implicit; cert]".
- The body below it is updated. This is L24's file.

**Closing verdict on FD-ID (L23 REPORT 11.26): [proved]. R27 PASS; all fixes FIX 1-7 applied.**
- Residues: the LAP l. 604 heading (L24 wording) and NIT 5 (gate keying).
- Neither affects the proof.

## 11. FIX 8 (L23 M79, 0e837fd; checked at merged head 1eb96d1): does the geometric coverage key close (c)?

**Rerun.**
- Clean `git archive` of the merged head.
- `annals_ef4_pdslope.py 1500`: exit 0, IDENTICAL to its log.
- `--mutant 600`: exit 1, IDENTICAL.
- L1 now asserts the exact formula in all four cases (True ×4). NIT 4 (J-invariance) is in the text.

**New key.**
- Enumerated side: (Q, kind, s, {(member circle, translation)}, x, (U circle, U translation)), with X, the centre
  copy, at translation 0.
- Chain side: the same, with every translation and x taken relative to the centre piece's translation tX
  (`instance()`'s X).

**(2) Same frame?** Yes.
- On both sides a "translation" is the shift of the circle's canonical `annals_odo` tile. The enumerated side uses
  get(C).sq + t; the chain side uses META's (C, P, t), with piece centroid P.D + 2t.
- On both sides it is taken relative to the centre Q copy.
- So equal keys mean equal member sets with equal relative positions, equal x and equal U: the same configuration up
  to translation.
- Mutants confirm that the frames really are compared (`r28_fix8_mutants_1500.log`):

| Mutant | Change | Result |
|---|---|---|
| frame | chain side measures from a different member | **FAIL**: 0 of 1,760 covered |
| xshift | chain-side x shifted by (1, 0) | **FAIL**: 0 of 1,760 covered |
| enumnoT | enumerated side drops translations (and U's) | **FAIL**: 0 of 1,760 covered (the orchestrator's mutant) |

A frame or choice-of-X mismatch therefore shows up loudly as "not covered", never silently as a false match. If the
chain side ever picked the other Q copy of a T4 as X, the terminal would fail to match; it would not match the wrong
case.

**(1) Is the injectivity gate non-vacuous?** No.
- The "key seen twice with a different instance label" test can only fire if two enumerated instances share a key.
- With the new key, the key **is** the geometry, so a collision would mean one configuration enumerated under two
  labels. That is harmless, and it is not the failure that mattered.
- `inj` also tests len(ENUM) == len(set(ENUM)), which is always true for dict keys.
- The printed "distinct (Q, member-geometry) pairs" is derived from the key itself and is not enforced.
- Decisive test, mutant `weak`: put the **old** non-injective key back on both sides. The run gives **RESULT PASS**,
  "key injective: True" with "600 keys, 300 distinct pairs". The gate cannot tell the old key from the new one at
  this data, because (sec. 8.3) the old key happens to be injective at c ≤ 1500.

**What actually closes (c) is the construction of the key, not the gate.**
- The new key contains the full relative geometry, so injectivity holds by construction, for all c.
- Frame consistency is real (point (2) and its mutants).

To make the gate meaningful, **NIT 6**:
- replace `inj` by `len(ENUM) == st["post-Diamond splits checked"]`, so no two enumerated splits share a key whatever
  their labels (it holds: 600 = 600);
- or drop the "injective" line and state that injectivity is by construction.

**(3) NIT 5** (gate (P) keyed by size, not circle, in `annals_fdid.py`): not in M79, as the orchestrator says. It
stays open and is minor.

**Verdict on FIX 8: (c) is CLOSED.**
- The coverage key is geometric, so injective by construction.
- The enumerated and chain sides use the same frame (mutants: any frame or x shift loses all 1,760).
- All 1,760 terminals (944 + 816) are covered at c ≤ 1500.
- The injectivity gate itself is vacuous (NIT 6; the `weak` mutant passes it). This does not affect the conclusion.
- Beyond 1500, coverage rests on the tile part's case constancy (sec. 8.2, under R25), as before.

### 11.1 NIT 5 (L23 M80, 079ec82; checked at merged head 43f6098)

**Change.** Clause (P) of `annals_fdid.py` is now keyed by circle:
- Ford blocks carry their Farey parents (q_i², 1 + 2p_i q_i i);
- Diamond copies carry D_{k−1};
- units (k−1, k), (−k, k−1) carry (1, 1+2i); units (k−1, k−1), (−k, k) carry (1, 1);
- in ρ frames C*'s circles are mapped by ρ.

**Unit labels against the sources.**
- Annals Lemma 4.5 gives only the closed form and the rules. It names no pieces.
- The piece-to-circle assignment is REPORT 9.7 / 9.6's mixed-difference argument: a − b odd gives mixed difference 1,
  hence (1, 1+2i); a − b even gives 0, hence (1, 1).
- (k−1, k) and (−k, k−1) have a − b odd. (k−1, k−1) and (−k, k) have a − b even.
- So the labels match:
  - 9.7;
  - LAP's unit-parent lemma ("(1, 1+2i) owns (k−1, k) and (−k, k−1)");
  - my own `r28_fdid_indep.py`, which compares pieces by circle against the actual Def. 9.3 build and passes to 1500.

**Correct.**

**Reruns** (clean `git archive` of 43f6098).

| Run | Exit | Compared with its committed log |
|---|---|---|
| `annals_fdid.py 1500` | 0 | IDENTICAL |
| `--mutant` (300) | 1 | IDENTICAL |
| `--mutH0` (300) | 1 | IDENTICAL |
| `--mutrefl` (300) | 1 | IDENTICAL |
| `--mutsign` (300) | 1 | IDENTICAL |
| `--mutunits` (300) | 1 | IDENTICAL |

`--mutunits` fails on (P) in both frames:
- 10 + 10 Diamond circles;
- 31 + 31 Ford circles with a unit parent. 31 is exactly the count of p/q with q ≤ 17 and p ∈ {1, q−1}: 1 + 2·15.

That matches L23's "20 Diamond and 62 Ford".

**base180.** My sed line still applies (the pattern occurs once) and still gives RESULT FAIL
(`r28_closing_base180_300_m80.log`):
- base circles are rejected by labels alone (105);
- ρ frames pass at −90 only.

**NIT 5: CLOSED.** All of FIX 1-8 and NIT 5 are now applied. NIT 6 (vacuous injectivity line in
`annals_ef4_pdslope.py`) is the only open item, and it is cosmetic.

## 12. NIT 6 (L23 M81, e7621e4)

At my check, e7621e4 is on `claude/line-L23-annals`. It is not yet in the merged head I fetched
(`claude/sleepy-newton-ik980m` at 94c25f8). I checked it from a `git archive e7621e4` copy.

**Reruns.**
- `annals_ef4_pdslope.py 1500`: exit 0, IDENTICAL.
- `--mutant 600`: exit 1, IDENTICAL.
- `--mutweakkey 1500`: exit 1, IDENTICAL.

**My "weak" mutant** (sec. 11: the pre-M79 key on both sides, applied by string replacement independently of L23's
flag): **now FAILS**. The decoder rejects all 600 enumerated keys and 132 chain keys (732), and injectivity is reported
False. This is the same result as `--mutweakkey`. (`r28_nit6_mutants_1500.log`, `r28_nit6_mutants.diff`.)

**Is the decoder a genuine left inverse, or a tautology?**
- It reads only from the key: `decode(key) = key[3:6]` if well formed. So it does not read the geometry from
  elsewhere. Good.
- But the "g" it is compared with is not computed independently.
  - On the enumerated side, `geo = gkey` is the key expression itself, captured before `--mutweakkey` overwrites it.
  - On the chain side, `geo_c = key`, likewise.
- So decode(key(g)) = g holds by definition for whatever expression builds the key. The check catches a key whose
  *shape* differs from the geometry tuple (the old key: wrong length and types), or a key mutated after `geo` was
  taken. It does not catch a lossy key of the *same* shape.
- Mutant `zeroT` shows this: every translation is replaced by (0, 0), consistently on both sides, in the one
  expression that builds key and geo. Result: **RESULT PASS**.
  - "left inverse: True (0 failures)";
  - "injective: True";
  - "600 keys = 600 splits, 0 seen twice";
  - but only "300 distinct (Q, member-geometry) pairs".
- zeroT stays injective on the data, through s, x and U's circle. So no data-level count can see it, as with the old key
  at c ≤ 1500.

**Does (a) compare independently recomputed geometry?**
- No. (a) tests `GEO[key] != geo_c`.
- With the real key, GEO[key] = key and geo_c = key. So (a) fires only if two different keys are equal, which is
  impossible.
- (a) is live only under `--mutweakkey`, where the key is overwritten after geo is taken.
- The chain-side geometry *is* computed independently of the enumerated side (from META, Tm and `instance()`), but
  only through the key itself. The real independent comparison is the key match, and the frame mutants of sec. 11
  show that it is a genuine geometric match.

**Assessment.**
- (c) stays **CLOSED**, for the reasons of sec. 11: the key carries the full relative geometry by construction (code
  read), and the two sides use one frame (frame/xshift/enumnoT mutants lose all 1,760).
- M81's gate now rejects the specific pre-M79 key. It cannot certify "injective by construction". No data gate can,
  and the decoder's reference is the key itself.
- **NIT 7 (optional, cosmetic).** To make (a) meaningful, compute the geometry on each side from the *square sets*,
  independently of the key:
  - enumerated side: frozenset((circle, squares relative to X)) from the placed tiles;
  - chain side: the same from Tm[n].
  - Then assert equality for every matched terminal.

  That certifies "every terminal is geometrically one of the enumerated cases" directly, whatever the key. It would
  make the injectivity and decoder lines unnecessary. Otherwise, reword the decoder line as "the key has the
  geometric shape", not "left inverse".

**NIT 6: resolved as to the reported vacuity of the old gate (the weak key now fails). NIT 7 records the remaining
cosmetic point. Nothing changes for 11.27's verdict (sec. 8: PASS WITH FIX, FIX 8 closed).**

## 13. NIT 7 (L23 M82, 64f9ab7; checked at merged head 81d6053+)

**Reruns** (clean `git archive` of the merged head).
- `annals_ef4_pdslope.py 1500`: exit 0.
- `--mutant 600`: exit 1.
- `--mutweakkey 1500`: exit 1.
- `--mutzeroT 1500`: exit 1.
- All four are IDENTICAL to their committed logs.

**(1) Is the gate now non-circular for translations, x and U?** Yes.
- `sq_geometry` takes the three pieces' **square sets** (enumerated: the placed tiles' `sq`; chain: `Tm[n]`) and their
  recorded circles. It computes, without reading the key:
  - each translation as min(piece squares) − min(canonical tile squares), relative to X;
  - x as the unique common vertex;
  - U as the piece owning 2 of the 4 squares at x.
- decode(key) is compared with that. So the reference no longer *is* the key.
- My own zeroT mutant (sec. 12) zeroes the translations in the one expression that builds the key on both sides. It
  was the case that passed M81. Against M82 it **FAILS for the right reason**:
  - decode ≠ square geometry on all 600 enumerated keys and 132 chain keys (732);
  - "injective: False".

  This is the same as L23's `--mutzeroT`. Square-geometry recovery succeeds everywhere (0 failures), so the mutant is
  not caught by some other accident.

**The stated limit is right, and it is harmless.**
- Squares do not name the circle: 1,600 of 1,600 tile shapes are shared by ≥ 2 circles, e.g. ρ/conjugate partners.
- So the circle comes from each piece's own record, shape-checked, and which unit a one-square piece is cannot be read
  off.
- That is not a gap for (c). Coverage needs "same configuration". The circles on both sides come from the same forest
  records, and translations, x and U are now independently recomputed.

**(1): PASS. NIT 7: CLOSED.**

**(2) The a − b parity rule for unit labels: a frame (origin) convention, not an inconsistency.**

Algebra.
- Translating a square by t changes a − b by t1 − t2, which has the parity of t1 + t2.
- A 90° rotation, (a, b) ↦ (−b−1, a), changes a − b by a + b + 1 ≡ (a − b) + 1 (mod 2). So it flips the parity.
- ρ swaps the two unit circles of the gap (it maps 1 ↔ 1 + 2i in period 0).

So the rule "a − b odd ⟺ the UPPER unit of the gap, (1, 1 + 2(n+1)i) in period n (so (1, 1+2i) in period 0)":
- holds in Annals' sec. 4 frame (T_k centred at (0, k)), which is 9.6/9.7's statement;
- holds in any placement whose translation t from that frame (after R) has **t1 + t2 even**. On the ρ chain the
  rotation's parity flip and ρ's unit swap cancel;
- fails, with the labels exactly reversed, when t1 + t2 is odd.

Check with my independent builder (`r28_unit_parity.py`, log `r28_unit_parity_1500.log`).
- All 600 Diamond unit pieces (both chains, periods −1..1, c ≤ 1500), pulled back to C*'s sec. 4 frame by the
  label-fixed (R, t): rule holds **600/600**.
- In my builder's absolute frame every Diamond tile happens to sit at t1 + t2 even. The rule then holds with the actual
  circles on both chains (the table's right-chain "fails" line is the pulled-back label, i.e. the swap).

**Which origin makes it hold.** Each Diamond's own sec. 4 frame, i.e. FD-ID's x with y = R x + t, or any frame
translated from it by an even-parity vector.
- In `annals_ef4_pdslope.py`'s frame, pieces sit inside instance members placed at Q-vector offsets. For D_k,
  v_10 = (k+1, k) and v_20 = (−k−1, k) have **odd** coordinate sum. Pieces inside such a member, or reached through
  descendants at odd offsets, have the labels reversed.
- Also, many one-square pieces there are Ford units (E-blocks of the c = 4 tile, unit members). 9.6/9.7's Diamond
  rule says nothing about those.
- Both effects explain why a blanket absolute-frame parity test fails (L23's 300).

**No inconsistency between the two scripts.**
- `annals_fdid.py` (M80) applies the rule in C*'s frame, where it is right. Its clause (P) compares against the actual
  Def. 9.3 build and passes 948/948, and my independent check agrees.
- `annals_ef4_pdslope.py` never derives unit labels from parity. It uses the forest records.

If L23 wants a unit-label check in pdslope, it should apply the rule after pulling each Diamond's unit back to that
Diamond's own sec. 4 frame, i.e. after subtracting the Diamond tile's placement and applying R⁻¹. It should not be
applied in absolute coordinates.

**(2): convention, resolved. No defect.**
