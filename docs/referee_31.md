# Referee R30 (report file referee_31): L33's Lean statements of the tiling topology against the hand proofs

Brief: docs/lines.md "## R30". Object: lines/L33 at **499bfb69d78e0c3495c880b60fce37ab674d86e4** (branch
`claude/line-L33-topology`), read with `git show 499bfb6:<path>` and a detached worktree. Hand side: lines/L10/NOTES.md
secs. 4.2, 7.4, 9.1-9.2, 11.1-11.4; docs/referee_3a.md secs. 1.3 (B1), 2.2 (B2), 2.3 (B3); lines/L9/PROOF.md row T
(l. 346) and the patch paragraph (l. 394-398). I did not read L33's strategy notes beyond STATUS.md and PHASE_A.md (the
latter only for the build table). Line numbers "File.lean:n" are at 499bfb6 under lines/L33/L33Topology/; "N l. n" is
lines/L10/NOTES.md on this branch.

## Verdict

| theorem(s) | verdict | one line |
|---|---|---|
| `theta_curve_inside_cases`, `crosscut_split`, `crosscut_split_set`, `PlaneGraph.crosscut(Chain)` (B) | **FAITHFUL** | HOL Light / Isabelle shape; `inside` is the right notion |
| `concat_arc` (C1, Lemma T (i)) | **FAITHFUL** | hypotheses are N 7.4 (i)'s, `hp` is what (G3) gives |
| `LemmaT.jordan_J`, `LemmaT.lemmaT` (C2, T (ii)-(iii)) | **FAITHFUL WITH FIX** (ledger only) | statement is right; the hand source cited for `hfillD` (C3) does not cover Y-side parent-cusp nodes (F1) |
| `three_sectors`, `theta_faces`, `theta_sectors_A/B` (C3) | **FAITHFUL WITH FIX** (scope claim) | correct for distinct rays; N 11.4's Y-side parent-cusp case has two equal rays and is not covered (F1) |
| `LemmaGInit.init`, `LemmaGStep.step`, `LemmaG.side`, `LemmaG.lemmaG`, `lemmaG_Q` (C4) | **FAITHFUL** | piece family is exactly N 11.3's; `strip` is (B1) as used by the B1 fix |
| `LemmaTIter.cover_depth`, `cover_limit`, `cover_limit_closed`, `cells_disjoint`, `depth_disjoint` (T (iv)) | **FAITHFUL WITH FIX** (ledger only) | conclusion is N 7.4 (iv); `hball` is stronger than written by hand (uniform in depth) but derivable in three lines (F2); the PROOF.md l. 394 use is only half served (F3) |
| `eq_inside_of_frontier_eq`, `filledHull_frontier_of_convex`, `filledHull_frontier_Q`, `meets_inside_of_local_sides` | **FAITHFUL** | |

**No MISMATCH.** No Lean hypothesis is vacuous: one polygonal toy instance per plane graph satisfies every hypothesis of
`lemmaT`, `init` and `step` exactly, and 4/4 mutants are caught (sec. 5). The three fixes are to STATUS.md's claims and
ledger, not to the Lean.

Build: reproduced from a clean copy from source here (52 min, 39/39 standard axioms) and confirmed by CI run 49320276688 for 499bfb6; sec. 6.

## 1. Definitions (brief item 3)

* **`inside`** (Theta.lean:32): `inside K := filledHull K \ K`, with TauCeti's `filledHull K = {x | IsBounded
  (connectedComponentIn Kᶜ x)}` (TauCeti/Topology/FilledHull.lean:110). For a Jordan curve this is the bounded
  complementary component, i.e. NOTES' "interior of J" / "G(a, b) := int J_ab". `outside K := (filledHull K)ᶜ`
  (LocalSides.lean:22). NOTES uses "int fill(a, m, b)" for the topological interior of a compact convex set; the bridge is
  `eq_inside_of_frontier_eq` (LocalSides.lean:134: a bounded open `U` with `frontier U = F`, `F` Jordan, is `inside F`).
  For a convex body with boundary the three arcs ((A), N l. 536-537) the interior is bounded, open, with that frontier, so
  int fill = `inside F`. The P_m patch is *defined* in N l. 559 as the Jordan domain bounded by A1 u A2 u A3, so it is
  `inside P` by definition. Correct.
* **`IsArc`** (IsArc.lean:15): range of an injective `Path x y` in ℂ. **`IsJordanCurve`**: `Nonempty (C ≃ₜ Circle)`
  (TauCeti/Topology/JordanCurve/Basic.lean:110). Standard; nothing degenerate (`IsArc.ne`, IsArc.lean:27, gives x ≠ y).
* **`PlaneGraph`** (PlaneGraph.lean:210-215): `v_inj`, `arc i : IsArc (E i) (v (src i)) (v (tgt i))`, and
  `meet : i ≠ j → E i ∩ E j ⊆ v '' ({src i, tgt i} ∩ {src j, tgt j})`. This is the right abstraction of (A) + (G2c) /
  (G2c-side): it constrains all pairs of edges, so it is formally stronger than the sentences N 7.4 (ii)-(iii) list, but I
  checked every one of the 36 pairs of the LemmaT graph against (A), (G2c-side)(1a)(1b)(2), Theorem 1 and (II). Each holds.
  The two pairs not spelled out in NOTES: E1 = Gamma_a^(m) vs E7 = A2 (fills of the [a, m] and [m, b] subtrees, no shared
  Farey pair, disjoint by (1a); accumulation points S(a) ≠ S(m) are on no fill), and E6 = A1 vs E5 = alpha_1(b) (the chain
  fill (a, a(+)m, m) meets fill(a, m, b) only at z_am, which is not on alpha_1(b)). The second is exactly the input of
  referee 3a's B2 fix (F, (II)). I went through the 78 pairs of LemmaGInit and the 45 of LemmaGStep the same way, by
  reading, against (E3), (B1), (B2), (beta3), (alpha_Y), (gamma_Y), (G2c-side)(1)(2). All hold. One is not spelled out
  in N 11.3: the Y_0 cut must miss the axis segment [(1/2, 0), S(0)] except at its endpoints (Init E9, E10 vs E1). For
  the wall chain this is (B1) with w_0 = 1/2 (E1). For the seam chain it is (G2c-side)(2) (N l. 668-669), reading
  "resp. {eta < f(xi)}" with the same 0 < xi < 1/2 as the P side. The text leaves that range implicit for the Y side; the
  ledger should cite it. Same for P_0 against [S(0), (1/2, h)], where the P side's 0 < xi < 1/2 is explicit.
* **`C1Start`** (ThreeSectors.lean:24-26): `∃ γ' δ > 0, γ' 0 = v ∧ HasDerivWithinAt γ.extend v (Ici 0) 0 ∧ (∀ t ∈ Ioo 0 δ,
  HasDerivAt γ.extend (γ' t) t) ∧ ContinuousWithinAt γ' (Ioi 0) 0`: one-sided C^1 at the start. Satisfiable (a straight
  segment). It is a property of a parametrisation, not of a set; see note N2.
* **`Piece`** (LemmaG.lean:107-112) and `curve` (LemmaG.lean:115-121): band, y0, p0, `ystep k j`, `pstep k j`, `j : Fin 3`
  indexing `![G^Y, G_W, Y_n]` = `![EU {3,4,6}, EU {1,2,7}, EU {6,7,8,9}]` (LemmaG.lean:29-30), `k = 0, 1, ...` for
  n = -1, -2, ... Against N l. 865-874: G^Y(n,n+1) = J of 7.4 = Gamma^S_{Y_n}(n+1) u Gamma^S_{Y_{n+1}}(n) u S([n,n+1]) =
  E6 u E3 u E4; G_W(n,n+1) = E7 u E2 u E1; Y_n = E6 u E7 u E9 u E8 (N l. 868-869); B = E3 u E4 u E5 u E7 of the initial
  graph; Y_0 = E1 u E9 u E10 (N l. 870); P_0 = E2 u E7 u E11 u E12 (N l. 871-872). P side: the same graph with the left
  wall gives G^P, G^L, P_n. This is exactly N 11.3's family: B, Y_0, P_0, and per step G^Y, G_W, Y_n, G^P, G^L, P_n.
* **The `List Bool` tree** (LemmaTIter.lean:7-9, 37-50): root `[]`, children `false :: σ` = [a, m], `true :: σ` = [m, b].
  The Stern-Brocot subtree of [a, b] is a full binary tree, so every node has both children; depth = length. `cells σ` =
  inside F_σ ∪ inside P_σ ∪ relint A1, A2, A3 (LemmaTIter.lean:46-50). The other arcs of node σ (alpha_1(a), alpha_1(b), the
  Gammas, the seam) are on J_σ, hence on J_root or inside a relint A1/A2 of an ancestor; the theorem is proved, so the
  bookkeeping is consistent. Captures NOTES.

No definition makes a theorem trivially true: each top theorem's proof goes through TauCeti's crosscut decomposition with
nonempty, satisfiable hypotheses (sec. 5).

## 2. Conclusions against what NOTES consumes (brief item 1)

**B.** `theta_curve_inside_cases` (Theta.lean:105-): disjoint insides of c1 u c and c2 u c, and their union with
range c minus {a, b} equals inside (c1 u c2). That is HOL Light's SPLIT_INSIDE_SIMPLE_CLOSED_CURVE. `crosscut_split`
(Theta.lean:157-) adds Jordan-ness of the two pieces, the closed form, and "exactly two" via connected components. N 7.4
(iii) l. 567-568 uses exactly "a Jordan domain cut by an interior cross-cut is the union of two Jordan domains bounded by
the cut and the two complementary boundary arcs". FAITHFUL.

**C1.** `concat_arc` (Concat.lean:249-254) concludes `∃ Γ : Path (p 0) q, Injective Γ ∧ range Γ = insert q (⋃ n, range
(γ n)) ∧ closure (⋃ n, range (γ n)) = insert q (⋃ n, range (γ n))`. N l. 547: "Gamma_x^{(y)} [:= closure of union_j
alpha_j] is a simple arc from z_xy to S(x)". Both halves (arc, and equality with the closure) are there. FAITHFUL.

**C2.** `lemmaT` (LemmaT.lean:75-91): J_ab, J_am, J_mb, F, P Jordan; `inside J_ab = inside J_am ∪ inside J_mb ∪ inside F
∪ inside P ∪ relint E6 ∪ relint E7 ∪ relint E8`; the seven sets `Pairwise` disjoint over `Fin 7`. N l. 556-559: "The
interior of J_ab is the disjoint union of int fill(a, m, b), int P_m-patch, int G(a, m), int G(m, b), and the three cut
arcs ... minus their endpoints on J_ab". With sec. 1 (int fill = inside F, patch = inside P, G(a,m) = inside J_am), exact.
The edge numbering (LemmaT.lean:12-22, src/tgt at :33, :35) matches N l. 542-544: E0 = alpha_1(a) is a's arc of
fill(a, d_2, d_1) = fill(a, m, b) from z_ab to z_am, E1 = Gamma_a^(m), so E0 u E1 = Gamma_a^(b) by (i)'s recursion.
The B2 placement of A2 (N l. 568-572) is proved inside `lemmaT` (LemmaT.lean:115-142), from `G.meet` and `v_inj`
alone, matching referee 3a 2.2.

**C3.** `theta_sectors_A` (ThreeSectors.lean:226-236): for each direction φ strictly inside a gap between consecutive
tangent rays, `∃ r > 0, ∀ t ∈ Ioo 0 r, polar a t φ ∈` the face bounded by the two arcs of that gap. N l. 942-943: "if
three arcs leave a vertex of a theta-curve with distinct tangent rays, the three faces near the vertex are the three
sectors". Lean gives the inclusion ray-by-ray (r depends on φ), not a uniform neighbourhood statement. That is enough
for the use in N 11.4: one direction φ in the fill's corner sector, `polar z t φ ∈ int fill` for small t ((A)/(H-L')),
and connectedness of int fill. FAITHFUL for distinct rays; see F1 for the case with equal rays.

**C4.** `lemmaG` (LemmaG.lean:124-143): `∀ π, IsJordanCurve (curve π)`; `filledHull ∂Q = insert corner (⋃ π, filledHull
(curve π))`; `Pairwise (Disjoint on fun π => inside (curve π))`. `lemmaG_Q` (Rectangle.lean:44-63) replaces `filledHull
∂Q` by `Q = Icc 0 (1/2) ×ℂ Icc 0 (3/4)` given `hQ : G₀.EU {0..6} = frontier Q`. N l. 865-867: "Q is the union of the
closures of [the pieces] ...; and the corner point. Their interiors are pairwise disjoint. Each closed region is bounded
by a Jordan curve". For a Jordan curve, closure of the domain = `filledHull` (TauCeti `closure_filledHull_sdiff`), so
"union of closures" = `⋃ filledHull`. Pairwise is over distinct `Piece`s, so the statement cannot hold by two pieces
sharing a curve. FAITHFUL.

**T (iv).** `cover_depth` (LemmaTIter.lean:131-133): `inside J_[] = (⋃ |σ| < d, cells σ) ∪ (⋃ |σ| = d, inside J_σ)`,
plus `depth_disjoint`. This is what N 4.2 row 3'' (l. 322) consumes: after depth d, the unfilled part lies in the
depth-d gaps, whose areas are then summed. `cover_limit_closed` (LemmaTIter.lean:212-216): `filledHull J_[] = J_[] ∪ ⋃
σ, cells σ`. N l. 579-581: "every point of cl G(a, b) is in an open fill, an open patch, on an arc, or on the seam". cl
G(a, b) = `filledHull J_[]`; "on an arc or on the seam" = `J_[]` (Gammas and seam) or a relint A1/A2/A3 in `cells`; open
fill / open patch = `inside F_σ`, `inside P_σ`. `cells_disjoint` (LemmaTIter.lean:229) adds that cells of different nodes
are disjoint. This is the statement row T and row 2c (l. 317, the oscillation argument needs every point near the seam to
be in a piece of the subtree) use. FAITHFUL, with F3 for the PROOF.md l. 394 use.

## 3. Hypotheses: the ledger row by row against the Lean source (brief item 2)

Strength column: "=" equivalent, "weaker" Lean assumes less, "stronger" Lean assumes more than the hand text states.

### concat_arc (Concat.lean:249-254)

| Lean | hand | verdict |
|---|---|---|
| `hinj : ∀ n, Injective (γ n)` | alpha_j simple, (A) N l. 536-537 | = |
| `hcons : range (γ n) ∩ range (γ (n+1)) = {p (n+1)}` | "consecutive alpha_j share exactly z_{x d_{j+1}}" N l. 548; closed-fill form N 9.2 l. 670-676 | = |
| `hfar : m + 2 ≤ n → Disjoint ...` | "non-consecutive ones lie in fills with no common contact, hence are disjoint" N l. 548-549 | = |
| `hdiam` | "diameter <= 8.68 (dX_j + dY_j) -> 0" N l. 549-551 | weaker |
| `hp : Tendsto p atTop (𝓝 q)` | not stated; (G3) N l. 538-539 "contacts within 2.17 (dX + dY)" of S(x) gives it | added, implied. Ledger is right. |
| `hq : ∀ n, q ∉ range (γ n)` | "S(x) is on no fill (G2c)" N l. 552 | = |

### lemmaT (LemmaT.lean:75-79), `NodeHyps` (LemmaTIter.lean:31-35)

| Lean | hand | verdict |
|---|---|---|
| `G.arc`, `G.meet`, `G.v_inj` | (A), (G2c-side), Theorem 1, (II): N l. 553-562, 670-676; referee 3a 2.2 | = (sec. 1: all 36 pairs checked) |
| `hA1`, `hA2 : (E6/E7 ∩ inside J_ab).Nonempty` | 9.2 "A1, A2 inside J_ab" N l. 681-687 | weaker. Dischargeable by `meets_inside_of_local_sides` (LocalSides.lean:120-124) with x₀ = S(m) itself (near S(m), J_ab is the seam alone, N l. 563-564), N₁ above / N₂ below a 1-Lipschitz graph in a small disc (both preconnected because the graph stays in the cone |Δη| <= |Δξ|), R the vertical ray from a point above S(m). Satisfiable. |
| `hfillA : Disjoint (inside F) (E6 ∪ E7)` | "int fill(a, m, b) misses J_ab, A1, A2 (G2c)" N l. 574-575 | = (with int fill = inside F, sec. 1) |
| `hfillD : (inside F ∩ inside D).Nonempty`, D = EU {7,6,0,5} | "Hence int fill(a, m, b) is in D" N 11.4 l. 937-946 (P side, walls, Y same sign) and l. 947-958 (Y parent-cusp) | weaker, implied. **But the ledger (STATUS.md:200) cites "N 11.4 (uses C3 plus (H-L'))": false for Y-side parent-cusp nodes, F1.** |

### three_sectors / theta_sectors_A/B (ThreeSectors.lean:70-77, 226-236, 262-272)

| Lean | hand | verdict |
|---|---|---|
| theta hypotheses `h₁₂ h₁c h₂c`, `hin` | "a vertex of a theta-curve" | = |
| `C1Start cᵢ vᵢ`, `vᵢ ≠ 0` | C^1 arcs, (A), N 9.1 rays | weaker than "C^1 arcs". See N2 for the parametrisation step. |
| `β₁ < β₂ < β < β₁ + 2π` (A) or `β₁ < β < β₂ < β₁ + 2π` (B) | "distinct tangent rays" N l. 943 | = for distinct rays. **The ledger (STATUS.md:208) says this covers 11.4. It does not cover N l. 947-958, F1.** |
| `three_sectors` only: `Fopen Fdisj Fmiss Fcover adj` | none; discharged by `theta_faces` (ThreeSectors.lean:138-) | fine |

### init (LemmaGInit.lean:69-74)

| Lean | hand | verdict |
|---|---|---|
| `G₀.arc/meet/v_inj` | (E3), (B1), (B2), (beta3), (G2c-side)(2); N l. 797-848, 877-884 | = (78 pairs checked against these; v_inj added, implicit) |
| `hband : (E7 ∩ inside ∂Q).Nonempty` | "eta = h is a cross-cut of Q" N l. 878 | weaker, elementary |
| `hseam : (E8 ∩ inside C).Nonempty` | (E3) "interior in int C" N l. 881-882 | weaker |
| `hY0`, `hP0` | Step 2 start N l. 893-894, Step 4 N l. 920-921 | weaker |

### step (LemmaGStep.lean:76-81), `StepHyps` (LemmaG.lean:21-26)

| Lean | hand | verdict |
|---|---|---|
| `G.arc/meet/v_inj` | N l. 895-902 ("Simplicity", "Not meeting the current boundary") | = (45 pairs checked; v_inj added) |
| `ha`, `hb` | "(Precise version, referee 3a 1.2 ...)" N l. 907-909 | weaker; local sides at a relative-interior boundary point |
| `hc : (EU {8,9} ∩ inside R_{n+1}).Nonempty` | B1 fix N l. 910-916: "the wall chain of (c) enters R''" | weaker (R'' ⊆ inside R_{n+1}); Lean proves the "R'', not G^Y or G_W" part |
| `strip : ∃ Sg, Convex ℝ Sg ∧ IsClosed Sg ∧ EU {1,2,7} ⊆ Sg ∧ Disjoint (E9 \ {v 1}) Sg` | N l. 911-913: "the wall part of (c) lies in fills of [n-1, n], hence in the open strip w_{n-1} < xi < w_n (B1). G_W(n, n+1) is the Jordan domain of a curve in the closed strip w_n <= xi <= w_{n+1}" | =. Sg = closed strip. E9 = Gamma^W_{Y_n}(n-1) = its arcs plus (w_n, 0); the arcs lie in hexagons of subintervals of [n-1, n], so xi < w_n by (B1) N l. 813-817; z_{n-1,n} is a contact of two wall circles touching at w_{n-1}, w_n, so strictly between. E1, E2, E7 are in [w_n, w_{n+1}] by (B1). Convexity is what puts `filledHull` of the G_W curve in Sg. |

### lemmaG / lemmaG_Q (LemmaG.lean:124-140, Rectangle.lean:44-60)

| Lean | hand | verdict |
|---|---|---|
| `hY0match`, `hP0match`, `hYmatch`, `hPmatch` (set equalities of curves) | N l. 885-887 ("Put R_0 = C_Y. Given R_{n+1}, bounded by ..."), l. 892 ("What is left is R_n") | added bookkeeping, true: e.g. `(GY 0).EU {0..5}` = wall [0, w_0] u chain u chain u seam S(0) -> corner = `G₀.EU {0,8,9,10}` because w_0 = 1/2 (E1) and E0 u E1 of the step graph is G₀.E0 |
| `hYO`, `hPO` | vertex 0 is the corner | bookkeeping |
| `hYball`, `hPball`, `hεY`, `hεP` | Step 3 N l. 917-919 "R_n lies in the disc of radius C lam^{-n} about the corner" | = in substance (any radii -> 0) |
| `hQ : G₀.EU {0..6} = frontier Q` | Q's four sides | added, elementary |

### cover_limit / cover_limit_closed (LemmaTIter.lean:167-170, 212-215)

| Lean | hand | verdict |
|---|---|---|
| `hG : ∀ σ, NodeHyps (G σ)` | (iii) at every node | as for `lemmaT` (inherits F1) |
| `hL`, `hR` (LemmaTIter.lean:38-39) | G(a, m) := int J_am and J_am of the child = Gamma_a^(m) u Gamma_m^(a) u S([a, m]) (N l. 542-544) | bookkeeping, true |
| `hball : ∀ σ, J G σ ⊆ closedBall (c σ) (ε σ.length)`, `hε : ε → 0` | N l. 580 "intersecting over d with (G3)"; referee 3a l. 148: "Nested subgaps have diameter -> 0 by (G3)" | **stronger than the hand text** (uniform over all 2^d nodes of depth d, not per branch). Ledger STATUS.md:245 says "weaker". True and derivable, F2. |
| `hseam : ∀ σ, (J G σ ∩ (G []).EU {2,3}).Nonempty` | S(a_σ) ∈ J_σ | added; needs a_σ ∈ [a, b] (trivial), not only "definition of J_σ" |

**Brief's named additions.** C1 `p_n → q`: implied by (G3), fine. `v_inj`: implied, fine. Curve matching: true
bookkeeping. `hQ`: elementary. `hseam` in T (iv): true. Face properties of `three_sectors`: discharged by `theta_faces`.
Each is derivable where the ledger says, except the two points in F1 and F2.

## 4. Findings

**F1 (C2 ledger and C3 scope; FIX needed in STATUS.md, no Lean change required).** N 11.4 derives `hfillD` ("int
fill(a, m, b) is in D") in two cases.
* P side, walls, and Y nodes where Lam_Y has the same sign in both gaps (child-cusp): at z_am the three arcs alpha_1(a),
  alpha_2(a), A1 leave along rho_a, -rho_a, rho_m (N l. 937-939). Distinct rays, so C3 (`theta_sectors_A/B`) applies.
* Y nodes where the signs differ (parent-cusp): N l. 948-949, "a's arcs of both fills leave z along the same ray rho_a
  (a has a cusp). Tangent rays alone do not fix their order." The three arcs of the theta-curve J_ab u A1 at z_am are then
  alpha_1(a) (ray rho_a), Gamma_a^(m) (ray rho_a) and A1 (ray -rho_m). Two rays are equal. C3 requires
  `β₁ < β₂ < β < β₁ + 2π` (ThreeSectors.lean:234), so it does not apply. The hand argument (N l. 949-958) uses a different
  local fact: two arcs tangent to the same ray but in opposite open half-planes of l_a, plus a third arc on a distinct ray.
  The same holds for the 9.2 parent-cusp sentence (N l. 692-694). I found no relabelling that avoids it: the only theta-curve
  at z_am with three distinct rays uses A3, whose placement in D is what is being proved.
  Referee 3a test E found this case at 34 of 254 Y-side nodes, so it is not empty.
STATUS.md says "How 11.4 uses it" (STATUS.md:118-122) and lists `hfillD` as "N 11.4 (uses C3 plus (H-L'))"
(STATUS.md:200). The word "cusp" does not occur in STATUS.md at 499bfb6. **Fix:** either add a cusp variant of C3 (two
arcs C^1 at a with the same ray, contained near a in the two opposite open half-planes of a line through a, and a third
arc with a different ray; conclusion: the sector of the third arc's two sides as now), or state in the ledger that
`hfillD` at Y-side parent-cusp nodes rests on the hand argument N l. 947-958, not on C3. `lemmaT` itself is unaffected:
`hfillD` is an explicit hypothesis, implied by the hand proof in both cases.

**F2 (T (iv) ledger; FIX: re-label and add the derivation).** `hball` asks for one radius ε d for all 2^d nodes of depth
d. NOTES and referee 3a argue per branch (nested gaps shrink). The uniform version is true. For [a, b] = [p/q, p'/q'],
each step replaces one endpoint by the mediant, so the denominator sum y + y' of a depth-d interval [x/y, x'/y'] is at
least q + q' + d, hence its width 1/(y y') <= 1/(y + y' - 1) <= 1/(q + q' + d - 1). The seam functions X, Y are uniformly
continuous on [a, b], so sup over depth d of (dX + dY) -> 0. By (G3) (N l. 538-539) and the Lipschitz seam (Theorem 1),
J_σ lies in the ball of radius C (dX + dY)_σ about S(a_σ). So ε d := C sup_{|σ| = d} (dX + dY)_σ works. The ledger
entry "weaker (any radii -> 0)" (STATUS.md:245) and the summary "No Lean hypothesis is stronger than its hand
counterpart" (STATUS.md:257) should say "stronger than the hand text, derived as above".

**F3 (T (iv), consumer coverage; FIX: wording).** STATUS.md:157-158 lists PROOF.md l. 395 as a consumer. That
paragraph (l. 394-396) needs "U_i connected open sets whose closures meet pairwise in single points (the contacts)".
Lean gives connectedness of each inside (TauCeti, via `IsJordanCurve`) and disjointness of all cells
(`cells_disjoint`, `lemmaT`). It does not state that two closed patches meet only at contacts. That needs the
intersections of arcs of different nodes, which the per-node plane graphs, linked only by `hL`/`hR`, do not model. It
follows by hand from disjoint insides (then filledHull ∩ filledHull = curve ∩ curve) and (G2c). Either state that this
half stays hand-proved, or add a cross-node meet hypothesis and the corollary.

**Notes (no change required).**
* N1. No Lean theorem composes C2 with C3 (`hfillD` from `theta_sectors`), C1 with C2 (`G.arc 1, 4, 6, 7` from
  `concat_arc`), or Lemma G's G^Y piece with `LemmaTIter`'s root (the curve EU {3,4,6} of the step graph with J_[] of the
  node graph). These compositions are by hand, as STATUS.md says ("supplied by", "separate: C2"). The claim is that the
  inferences are machine-checked given the inputs, not that the inputs are wired; the report reads it that way.
* N2. `C1Start` is a property of a parametrisation. To use C3 at z_am, one needs paths with ranges E0, E1 ∪ E2 ∪ ...,
  E6 that are C^1 at the start. `concat_arc` returns an opaque `Γ` with no derivative information, so one builds the path
  as `Path.trans` of a C^1 parametrisation of the first fill arc (Apollonian, (A)) and an arc for the rest (derivative 2v,
  still nonzero). Routine, but it is another hand step.
* N3. `meets_inside_of_local_sides` with x₀ = S(m) discharges `hA1`, `hA2` more directly than N 9.2's detour through
  S(c), c ≠ m (N l. 681-687): near S(m), J_ab is the seam alone.
* N4. N 7.4 (iii)'s superseded sentence "A1, A2 leave S(m) along the vertical tangent" (N l. 563-565) is still in NOTES
  (referee 3a follow-up already noted this). Not an L33 issue.

## 5. Non-vacuity: toy instances (analysis/referee_31/toy_configs.py, log toy_configs.log)

One polygonal configuration per plane graph, with `src`/`tgt` copied from LemmaT.lean:33-35, LemmaGInit.lean:37-39,
LemmaGStep.lean:34-36. All in exact rational arithmetic. Checked: each edge is a simple polyline with the right
endpoints; `v_inj`; `meet` for every pair (segment-segment intersections must be shared endpoint vertices, collinear
overlap fails); every placement hypothesis by ray-casting parity on sampled edge points or a grid (`hA1 hA2 hfillA hfillD`;
`hband hseam hY0 hP0`; `ha hb hc` and both halves of `strip`). As a check that the toy is the intended picture, the Lean
conclusion's area additivity holds exactly: area J_ab = 25 = J_am + J_mb + F + P; area Q = 3/8 = B + Y_0 + P_0 + R^Y_0 +
R^P_0; area R_{n+1} = 7/100 = G^Y + G_W + Y_n + R_n.

Negative controls, 4/4 caught: A2 routed outside J_ab (`hA2` fails), A1 routed outside (`hA1` fails), Y_0's seam
chain crossing the seam (`meet` fails), the wall chain of (c) entering G_W's strip (`strip` and `meet` fail).

Run: `python3 -I analysis/referee_31/toy_configs.py` (exit 0). A first version had a bug in my own area helper (dropped
the joint vertex when chaining polylines) and one uninformative mutant; both fixed before the logged run.

The toys say the hypothesis sets of `lemmaT`, `init`, `step` are jointly satisfiable. The infinite families (`lemmaG`,
`cover_limit`) were not instantiated. For them I rely on the per-hypothesis arguments in sec. 3 (`hball`: F2;
matching: true set equalities).

## 6. Build and axiom check (brief item 4)

**Cited CI run (primary evidence).** GitHub Actions run 49320276688
(https://github.com/pkeppeler/pj-abelian/actions/runs/49320276688), workflow "Lean L33 topology", head_sha
499bfb69d78e0c3495c880b60fce37ab674d86e4, conclusion **success** (15:20:08-15:33:54 UTC). From the job log (job
151761506729; excerpt in analysis/referee_31/ci_499bfb6_excerpt.log):
* pins checked: TauCeti 36c3a6a1a733119b5df3dc6028e26d69ecca6a8c, mathlib a7bad5ae42e320dcf36ebf887120108d5239c727;
* Mathlib from the cache, then `lake build`: "Build completed successfully (10931 jobs)", all 17 L33Topology modules
  built, no Lean warnings in the log;
* `.github/scripts/lean_axiom_check.sh AxiomCheck.lean`: "theorems listed: 39, axiom reports: 39", every one
  `[propext, Classical.choice, Quot.sound]`, "OK: all 39 listed theorems use only propext, Classical.choice, Quot.sound."
  The script fails on any `sorryAx`, on a missing report and on any other axiom, so this check has teeth.
* The 2 s runtime of the axiom step is normal with prebuilt oleans.

**Local reproduction.** `lake exe cache get` cannot work here: cache.mathlib.org is refused by the proxy (403), and with
`MATHLIB_CACHE_BASE_URL=https://lakecache.blob.core.windows.net` the Azure mirror serves 0 of the files for Mathlib
a7bad5ae. The Lean v4.37.0-rc2 toolchain came from the GitHub release tarball (release.lean-lang.org is refused). A
clean copy (`git archive 499bfb6 lines/L33`, manifest byte-identical to 499bfb6, pins resolved to the two SHAs above) is
building Mathlib + TauCeti from source on 4 cores, capped at 75 min. Result: **success**, 15:25:08-16:17:25 UTC (52 min, under the
cap): "Build completed successfully (10937 jobs)", BUILD_EXIT=0, all 17 L33Topology modules built; then
`lake env lean AxiomCheck.lean`: 39/39 `[propext, Classical.choice, Quot.sound]`, AXIOM_EXIT=0, identical to CI and to the
committed lines/L33/axioms.txt. Log (progress lines dropped): analysis/referee_31/local_build_499bfb6.log. So the build
check was done both ways: reproduced from source here, and the CI run for the exact SHA is cited above. (The 6 extra
jobs versus CI are the cache-tool executable that lake builds here.)

Escape-hatch scan over lines/L33/L33Topology at 499bfb6 (`sorry`, `axiom`, `native_decide`, `implemented_by`, `unsafe`,
`ofReduceBool`, `opaque`, `@[extern`): 0 hits. AxiomCheck.lean lists every top theorem named in the brief (B, C1-C4,
T (iv), wrappers), 39 entries.
