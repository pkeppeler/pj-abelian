# Referee 28 (written by R27): FD-ID, L23 REPORT 11.26 (66ad5e4), PROOFMAP N8 (e2b7122)

Brief: docs/lines.md, "## R27". Object: L23 REPORT 11.26 (M69), "the sec. 9-10 odometer of a Ford/Diamond circle is
the sec. 4 one", with `annals_fdid.py` and its logs. Paper: Levine-Pegden-Smart, arXiv 1309.3267v4, LaTeX source
(`gamma.tex`) fetched from arxiv.org/e-print into a scratch directory outside the repo. Nothing from it is committed.
The quotes below are single sentences. Numbering: I recomputed it from the source (`\newtheorem{lemma}[theorem]`,
numbered within sections). Lemma 4.1 = `l.fordodo`, 4.5 = `l.diamondodo`, 5.1 = `l.lattice`, 5.2 = `l.lattice1`,
Prop. 5.4 = `p.fordlattice`, 5.5 = `p.diamondlattice`, 7.1 = `d.T0`, 9.2 = `l.gluing`, 9.3 = `d.O0`, 9.5 = `l.osym`,
10.1 = `l.periodic`. All of 11.26's citations point at the right objects.

Status of this file: secs. 1-2 written first (items 1-2 of the brief). Secs. 3-6 follow.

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
