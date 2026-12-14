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

## 7. Follow-up: the cusp case (L33 9cd76e5, CuspSectors.lean) and the STATUS fixes for F1-F3

Asked by the orchestrator after L33 commit 9cd76e5 (claude/line-L33-topology; CI run 49335943867, success, 43 listed
theorems). Read: `git show 9cd76e5:lines/L33/L33Topology/CuspSectors.lean` (500 lines, sha256 e625baa1...) and the
STATUS.md diff 499bfb6..9cd76e5. Below, "C.lean:n" is CuspSectors.lean at 9cd76e5.

### Verdicts

| item | verdict |
|---|---|
| 1. `theta_cusp` hypotheses against N l. 947-958 | **stronger**, and unsatisfiable: `s₁`, `s₂` are global and contradict each other at the shared endpoint `b`. **MISMATCH**: `theta_cusp` is vacuously true (Lean proof below). |
| 1'. `theta_cusp` conclusion against what 11.4 uses | **faithful**: right face assignment, enough for 11.4, once the hypotheses are fixed |
| 1''. `cusp_sectors` (general form) | cannot be applied to 11.4's theta-curve for the same reason. Not shown vacuous in general. |
| 2. F1 resolved in STATUS.md | **not resolved** (it rests on the vacuous theorem) |
| 2. F2 resolved | **partly resolved**: new ledger row and derivation are correct; STATUS.md:279 still says "No Lean hypothesis is stronger than its hand counterpart" |
| 2. F3 resolved | **resolved** |
| 3. Non-vacuity of `theta_cusp` | **vacuous**: its hypotheses imply `False`, proved in Lean |

### 7.1 `theta_cusp` is vacuous

`theta_cusp` (C.lean:463-480) takes `c₁ c₂ c : Path a b` (one common endpoint `b`), `e₁ : v₁ = ‖v₁‖ * exp (β * I)`,
`e₂ : v₂ = ‖v₂‖ * exp (β * I)` (same angle), and
```
(s₁ : ∀ z ∈ range c₁, z ≠ a → 0 < ((z - a) / v₁).im)
(s₂ : ∀ z ∈ range c₂, z ≠ a → ((z - a) / v₂).im < 0)
```
Take z = b. It is in both ranges, and b ≠ a by injectivity. Since v₂ = (‖v₂‖/‖v₁‖) v₁ with a positive real factor,
Im((b - a)/v₂) and Im((b - a)/v₁) have the same sign, so s₁ and s₂ contradict each other. The theorem's hypotheses
can never all hold. It is true for that reason alone, and it says nothing about cusps.

Machine check: analysis/referee_31/ThetaCuspVacuous.lean. It was compiled against CuspSectors.lean at 9cd76e5, built
on the 499bfb6 base from sec. 6 (CuspSectors imports only ThreeSectors, which is unchanged; `lake build
L33Topology.CuspSectors` succeeded). It proves:
* `R31.theta_cusp_hyps_false`: `Injective c₁`, `v₁ ≠ 0`, `v₂ ≠ 0`, `e₁`, `e₂`, `s₁`, `s₂` ⊢ `False`;
* `R31.theta_cusp_absurd`: under `theta_cusp`'s full binder list (copied from the `#check` output, which is in the
  log), the common tangent ray lies in the *inside* of c₁ ∪ c₂. That is the opposite of `theta_cusp`'s first
  conclusion, so both hold vacuously.

Result (analysis/referee_31/ThetaCuspVacuous.out): exit 0, 0 errors; both
`[propext, Classical.choice, Quot.sound]`. The 13 warnings are all "variable not referenced": the contradiction uses
none of the theta, C1, `hin` or angle-order hypotheses.

Why CI cannot catch this: a theorem with contradictory hypotheses compiles, and its axiom check is clean.

### 7.2 What the hand proof gives, and the fix

N l. 949-951: "each arc lies in its outer triangle, which has a side on l_a, and by strict convexity it meets l_a only
at z; so alpha_1(a) and alpha_2(a) lie in opposite open half-planes of l_a". That claim is about the two *fill arcs*
alpha_1(a), alpha_2(a). In the theta-curve of 11.4 at z = z_am (J_ab cut by A1, vertices z_am and S(m)), the cusp arcs
are the whole paths:
* c₁ or c₂ = Gamma_a^(m) ∪ S([a, m]), which starts with alpha_2(a);
* the other = alpha_1(a) ∪ alpha_1(b) ∪ Gamma_b^(m) ∪ S([m, b]).

Both end at S(m). Nothing in NOTES puts these whole paths in half-planes, and at S(m) they cannot both be. So `s₁`,
`s₂` are **stronger** than the hand fact.

The proof uses `s0`/`s1` only at points within the radius R of the vertex (C.lean:345-369: every use carries `hzr` or
`hxr : ‖z - a‖ < R`). **Fix:** state them locally, for example
`s₁ : ∃ ρ > 0, ∀ z ∈ range c₁, z ≠ a → ‖z - a‖ < ρ → 0 < ((z - a) / v₁).im`, and shrink R to below ρ. The hand
proof implies this local form: the rest of each path (after its first fill arc) is compact and misses z_am, so a
small ball around z_am meets the path only in alpha_2(a) (resp. alpha_1(a)), and N l. 949-951 applies. With that
change I expect the row to be "=". The ledger row (STATUS.md at 9cd76e5, C3 table, "`s₁`, `s₂` ... | = ") should then
cite N l. 949-951 together with that compactness step.

The same applies to `cusp_sectors` (C.lean:388-400). There the arcs may have different endpoints `b i`, so the
contradiction is not automatic. But to apply it to 11.4 one needs either:
* the theta-curve with c₀, c₁ sharing their far endpoint, where s0/s1 contradict exactly as above; or
* truncated arcs, where `Fcover` fails: points of the cut-off parts are in no face.

So `cusp_sectors` cannot be applied to 11.4 either until s0/s1 are local.

### 7.3 Conclusion of `theta_cusp` against 11.4 (faithful)

Read with local half-plane hypotheses, the conclusion is right and is what 11.4 uses. In 11.4's Y parent-cusp picture,
let c₁ be the cusp arc on the left of ρ_a, c₂ the one on the right, and c = A1, which lies inside J_ab = c₁ ∪ c₂
(that is `hin`), with angle β₃ = β ± π/2 normalised into (β, β + 2π). Then the conclusions read:
* the ray ρ_a lies in outside J_ab. This is the thin cusp region, consistent with N 9.2 l. 692-694 ("the complement of
  the thin cusp region is the inside");
* one sector between ρ_a and A1 lies in int J_am (bounded by Gamma_a^(m) and A1, containing the chain fill);
* the other lies in the face J' (bounded by alpha_1(a)'s path and A1). That face contains the fill(a, m, b) corner
  sector (between ρ_a and ρ_m, on alpha_1(a)'s side of l_a) and the half-plane of m's patch.

This is the cyclic order of N l. 953-956. It gives "the sector of fill(a, m, b) is not in int J_am and not outside
J_ab". With the same argument at z_mb, and (A)/(H-L') for a direction inside the fill corner, it gives `hfillD`. The
labelling (which cusp arc is c₁) is fixed by the half-planes, so either orientation is covered. So the conclusion is
faithful. Only the hypotheses fail.

### 7.4 STATUS.md fixes for F1-F3 (at 9cd76e5)

* **F1: not resolved.** STATUS.md now states the cusp case is covered by `theta_cusp` ("**proved** (both cases)" in
  the summary table; new "C3, cusp case" section). That rests on a vacuous theorem (7.1). The `hfillD` ledger row
  (STATUS.md:221) still cites only "N 11.4 (uses C3 plus (H-L'))". It should name `theta_cusp` once that is fixed,
  and until then it should say that the parent-cusp nodes are hand-only.
* **F2: partly resolved.** The `hball` row is now "**stronger** ... derived by hand below". The derivation section is
  correct: denominator sum ≥ q + q' + d, width ≤ 1/(q + q' + d - 1), uniform continuity, (G3), and the seam modulus.
  But STATUS.md:279 still reads "No Lean hypothesis is stronger than its hand counterpart", which now contradicts the
  ledger. The 7.1 finding makes it false a second time (`s₁`, `s₂`).
* **F3: resolved.** The new section states that Lean has the open part (Jordan insides, `cells_disjoint`) and that
  "closures meet only at contacts" stays hand-proved (N 9.2, 7.4). That is accurate.
* The added note on the Y side's implicit 0 < ξ < 1/2 (init ledger row) matches sec. 3 of this report.

### 7.5 Scope of this check

* I did not re-run CI 49335943867's build; I compiled only CuspSectors.lean and my test on the 499bfb6 base.
  The diff 499bfb6..9cd76e5 in lines/L33 touches only CuspSectors.lean, L33Topology.lean, AxiomCheck.lean, STATUS.md
  and axioms.txt, so the base is the same.
* I did not try to repair the Lean.

No toy instance is needed for 7.1: the Lean proof shows no instance exists.

## 8. Vacuity audit of all L33 top theorems (L33 at 1c3cb51)

Asked by the orchestrator after sec. 7. Object: the 49 theorems listed in lines/L33/AxiomCheck.lean at
1c3cb51c3e65708858c2495cc986f431064b8775. Since 9cd76e5 the only Lean change is the new PatchClosures.lean
(`closure_inside_inter`, `patch_jordan`, `fill_jordan`, `patch_closures_inter`, `patch_closures_inter_subset`,
`fill_closures_inter`). CuspSectors.lean is byte-identical to 9cd76e5 (`git diff --quiet`).

Method. Each theorem gets one of three verdicts:
* **SATISFIABLE**: an explicit instance exists, either built and checked in exact rational arithmetic
  (analysis/referee_31/toy_configs.py, vacuity_toys.py, logs alongside) or obvious (named below);
* **VACUOUS**: `False` is derivable from the hypotheses (Lean proof);
* **UNCLEAR**: neither settled.

The infinite families need infinite instances, and those are built by self-similarity:
* the Lemma T tree is the **Sierpinski triangle**: G(b::σ) = F_σ(f_b(G_root)), f_L, f_R the half-scale homotheties
  about S(a) = 0 and S(b) = 1;
* Lemma G uses step graphs GY k = λ^k HY, GP k = μ^k HP, scaled about the corner.

Similarities of ℂ preserve injectivity, Jordan curves, `inside`/`outside`, `closure` and the plane-graph incidence. So
checking the root (resp. k = 0) and the self-similarity identities (hL, hR, hmatch as exact set equalities) covers
every node (every k). The scripts also sample the conclusions on random points (cover and disjointness) as a sanity
check of the instances, and run 4 negative controls on the set-equality and placement checkers (all fail as they
must). `python3 -I analysis/referee_31/vacuity_toys.py`: exit 0, "ALL VACUITY TOYS PASS".

C1Start for the theta toy is argued, not checked by script: each path is piecewise affine with an affine first piece,
so `extend` has a constant derivative on [0, δ).

### Result

| # | theorem | verdict | instance / reason |
|---|---|---|---|
| 1 | `theta_curve_inside_cases` | SATISFIABLE | theta toy A (c₁ via i, c₂ via -i, c = [-1, 1]) |
| 2 | `crosscut_split` | SATISFIABLE | toy A: α = c₁, β = c₂, τ = c |
| 3 | `isCrosscut_inside` | SATISFIABLE | toy A |
| 4 | `local_sides` | SATISFIABLE | J unit circle, x₀ = 1, N a small disc, N₁/N₂ its outer/inner part |
| 5 | `subset_inside_or_subset_outside` | SATISFIABLE | J unit circle, S = ∅ or a small disc at 0 |
| 6 | `notMem_filledHull_of_unbounded` | SATISFIABLE | J unit circle, S = {‖z‖ ≥ 2} |
| 7 | `meets_inside_of_local_sides` | SATISFIABLE | #4 plus R = [q, ∞) radially outward, A a segment into the disc |
| 8 | `eq_inside_of_frontier_eq` | SATISFIABLE | U open unit disc, F unit circle |
| 9 | `injective_trans` | SATISFIABLE | two segments meeting at an endpoint |
| 10 | `injective_symm` | SATISFIABLE | a segment |
| 11 | `concat_arc` | SATISFIABLE | γ n = [2^-n, 2^-(n+1)] ⊂ ℝ, q = 0 |
| 12 | `LemmaT.jordan_J` | SATISFIABLE | toy_configs.py LemmaT graph; Sierpinski root |
| 13 | `LemmaT.lemmaT` | SATISFIABLE | same, all four placements checked |
| 14 | `PlaneGraph.crosscut` | SATISFIABLE | steps of #13 (LemmaT graph, A1 cut) |
| 15 | `crosscut_split_set` | SATISFIABLE | toy A |
| 16 | `radial_control` | SATISFIABLE | a straight segment, γ' constant ≠ 0 |
| 17-19 | `SectorData.sector_zero/one/two` | SATISFIABLE | `exists_sectorData` applied to toy A (all fields are local, within r) |
| 20 | `three_sectors` | SATISFIABLE | toy A with F = the three faces (`theta_faces`) |
| 21 | `theta_faces` | SATISFIABLE | toy A |
| 22 | `theta_sectors_A` | SATISFIABLE | toy A, (c₁, c₂, c) at angles π/4, 7π/4, 2π; the script checks all three face assignments by ray casting |
| 23 | `theta_sectors_B` | SATISFIABLE | toy A with c₁, c₂ swapped |
| 24 | `PlaneGraph.crosscutChain` | SATISFIABLE | steps of #26 |
| 25 | `LemmaGStep.step` | SATISFIABLE | toy_configs.py Step graph; HY, HP in vacuity_toys.py |
| 26 | `LemmaGInit.init` | SATISFIABLE | toy_configs.py Init graph; G0 in vacuity_toys.py |
| 27 | `nested_cover` | SATISFIABLE | self-similar Lemma G toy C (R k = λ^k R 0 → corner) |
| 28 | `nested_disjoint` | SATISFIABLE | toy C |
| 29 | `LemmaG.side` | SATISFIABLE | toy C, Y and P sides |
| 30 | `LemmaG.lemmaG` | SATISFIABLE | toy C: G0, GY k = (1/2)^k HY, GP k = (1/2)^k HP; hY0match, hP0match, hmatch exact |
| 31 | `filledHull_frontier_of_convex` | SATISFIABLE | K = Q |
| 32 | `filledHull_frontier_Q` | no hypotheses | |
| 33 | `LemmaG.lemmaG_Q` | SATISFIABLE | toy C, with hQ checked exactly |
| 34-39 | `LemmaTIter.node`, `depth_disjoint`, `cover_depth`, `cover_limit`, `cover_limit_closed`, `cells_disjoint` | SATISFIABLE | Sierpinski tree B: NodeHyps at the root, hL/hR exact, hball radius 2·2^-d, hseam; cover_depth at d = 3 sampled |
| 40 | `WinData.sectors` | SATISFIABLE | a `WinData` from toy A with the strict windows (β_i - α, β_i + α); all fields are local |
| 41 | `exists_cuspData` | UNCLEAR (I believe vacuous) | see 8.2 |
| 42 | `cusp_sectors` | UNCLEAR (I believe vacuous) | see 8.2 |
| 43 | `theta_cusp` | **VACUOUS** | sec. 7.1, Lean proof (analysis/referee_31/ThetaCuspVacuous.lean); file unchanged at 1c3cb51 |
| 44 | `closure_inside_inter` | SATISFIABLE | two disjoint circles; or two cells of the Sierpinski tree |
| 45-46 | `LemmaTIter.patch_jordan`, `fill_jordan` | SATISFIABLE | Sierpinski tree |
| 47-49 | `patch_closures_inter`, `patch_closures_inter_subset`, `fill_closures_inter` | SATISFIABLE | Sierpinski tree (for `_subset`, K := the curve intersection) |

46 SATISFIABLE (one of them, #32, has no hypotheses), 1 VACUOUS, 2 UNCLEAR. Every theorem the README relies on is
SATISFIABLE: theta_curve_inside_cases, crosscut_split, lemmaT / jordan_J, three_sectors / theta_sectors_A/B /
theta_faces, lemmaG / lemmaG_Q, the LemmaTIter cover_* and cells_disjoint, and the three new closure theorems. The
vacuous one and the two unclear ones are all in the cusp file.

### 8.1 Hypotheses over a whole path range when the hand argument is local

Grep of all L33Topology files at 1c3cb51 for `∀ z ∈ range`, `∀ x ∈ range`, `∀ z ∈ C`. Every structure field and
helper over `C i` or `range` (`SectorData`, `WinData`, `radial_control`, `exists_sectorData`) carries `‖z - a‖ < r`,
i.e. it is local. The global ones:
* `adj` in `three_sectors` / `cusp_sectors`: a face property, discharged globally by `theta_faces` for a theta-curve.
  Correctly global.
* `s0`/`s1` (`exists_cuspData`, `cusp_sectors`) and `s₁`/`s₂` (`theta_cusp`): global where NOTES is local. This is the
  sec. 7 defect, and the only instance.

Other global hypotheses are global in the hand proof as well:
* `PlaneGraph.meet` ((G2c-side), closed fills);
* `concat_arc`'s `hq` ("S(x) is on no fill");
* `StepHyps.strip` ((B1) on whole fills);
* `meets_inside_of_local_sides`' `hRJ` (the vertical ray misses J_ab).

### 8.2 `cusp_sectors`, `exists_cuspData`: why UNCLEAR rather than SATISFIABLE

Unlike `theta_cusp`, these allow different far endpoints `b i`, so sec. 7.1's one-line contradiction does not apply.
A hand sketch that they are vacuous all the same, with s0/s1 global:
* c₀ \ {a} and c₁ \ {a} lie in disjoint open half-planes, so c₀ ∩ c₁ = {a}.
* `adj` requires every non-vertex point of c_i to lie in the closure of exactly the two faces F i, F (i-1), along the
  whole arc. Then no arc can end freely: near a free end the two sides are one complementary component. Nor can an
  arc be crossed, or have another arc attached to its relative interior, because the faces along it would change.
* So each b_i lies on another arc's end. b₀ ∉ c₁ and b₁ ∉ c₀ (half-planes), hence b₀, b₁ ∈ c₂, and b₀ ≠ b₁ (else
  sec. 7.1's contradiction). c₂ has one far end, so one of b₀, b₁ is in c₂'s relative interior. That contradicts the
  previous point.

The sketch uses local-component facts about general arcs that I have not written out rigorously, and I did not
formalise it. Either way the practical point stands:
* in 11.4's use the two cusp arcs share their far endpoint, which is sec. 7.1's contradiction;
* truncating the arcs breaks `Fcover`.

So these two theorems cannot be applied to N 11.4 with s0/s1 global. The fix in sec. 7.2 (localise s0/s1, the proof
only uses them inside radius R) removes the problem for all three cusp theorems.

### 8.3 STATUS.md at 1c3cb51 (observation, outside the audit)

STATUS.md at 1c3cb51 still presents `theta_cusp` / `cusp_sectors` as covering the parent-cusp case (l. 17, 127-132,
230) with no mention that the current statement is vacuous. l. 279 still reads "No Lean hypothesis is stronger than
its hand counterpart". The orchestrator reports the README is corrected; STATUS.md is not yet.

### 8.4 Limits of this audit

* SATISFIABLE is established by toy instances checked in exact arithmetic plus the similarity argument, not by Lean
  instances. The C1Start part of toy A is argued, not machine-checked.
* I did not rebuild 1c3cb51: its CI was still running when I started. The new PatchClosures theorems were read, not
  compiled here.

## 9. Re-audit at L33 37067bb: the localised cusp theorems, F1/F2, and STATUS.md's satisfiability witnesses

Asked by the orchestrator: audit 37067bb9620ee6a7beca4d90b4c5d779542e42de instead of 1c3cb51. Since 1c3cb51 the
lines/L33 changes are CuspSectors.lean (the localisation) and STATUS.md. All other Lean files are unchanged, so the
sec. 8 verdicts carry over for every theorem outside CuspSectors.lean.

**Build.** CuspSectors.lean at 37067bb (sha256 b33ed540...) compiled here on the 499bfb6 base: "Build completed
successfully". `#print axioms` gives `[propext, Classical.choice, Quot.sound]` for `WinData.sectors`,
`exists_cuspData`, `cusp_sectors` and `theta_cusp`. CI run 49341673359 for 37067bb was still in progress when I
checked; I did not wait for it.

### 9.1 The fixed `theta_cusp`: faithful and non-vacuous

* **The change.** `s₁ : ∃ ρ₁ > 0, ∀ z ∈ range c₁, z ≠ a → ‖z - a‖ < ρ₁ → 0 < ((z - a) / v₁).im`, `s₂` likewise. The
  same change is made in `cusp_sectors` and `exists_cuspData`, whose proof sets `R := min (min (r 0) (min (r 1) (r 2)))
  (min ρ₀ ρ₁)` and uses s0/s1 only below R. This is exactly the fix proposed in sec. 7.2.
* **Faithful (weaker, implied by the hand proof).** NOTES l. 949-951 put the two *fill arcs* alpha_1(a), alpha_2(a) in
  opposite open half-planes of l_a. In 11.4's theta-curve at z_am, each cusp arc is a fill arc followed by a compact
  remainder that misses z_am. So a small ball about z_am meets each path only in its fill arc, which is the local
  form. The ledger row (STATUS.md, C3 table: "weaker (local; ...)") is right. The conclusion is unchanged and was
  already faithful (sec. 7.3).
* **Non-vacuous.** L33's hand witness is checked in analysis/referee_31/witness_check.py, item 1, exact arithmetic.
  - Setup: a = 0, b = -4; c₁ = t + i t² on [0, 1], then 1+i → 1+2i → -4+2i → -4; c₂ = conj c₁; c = [0, -4];
    β = 0, β₃ = π, ρ = 1/2. The parabola is replaced by an inscribed polyline with vertices on it; every property
    checked is stable under that replacement.
  - Hypotheses: all three paths simple; pairwise intersections exactly {0, -4}; s₁, s₂ within ρ = 1/2; `hin` (-2 is
    inside c₁ ∪ c₂).
  - Conclusions, checked as a sanity test of the instance: the tangent ray β = 0 is outside c₁ ∪ c₂ (the cusp face);
    direction π/2 is inside c₁ ∪ c; direction 3π/2 is inside c₂ ∪ c.
  - Not checked by script, argued: C1Start. Parametrise c₁ with the parabola on [0, 1/4] as 4t + 16it², so `extend`
    has derivative 4 + 32it on [0, 1/4), continuous at 0⁺, equal to v₁ = 4 (angle 0) at 0. Likewise c₂, and c with
    v₃ = -4 (angle π). Injectivity of the concatenated paths follows from simplicity of the polylines' curves.
  - The same instance with F = the three theta faces (`theta_faces`) and all b i = -4 satisfies `cusp_sectors` and
    `exists_cuspData` (any 0 < α < 1 with 3α < π).
* **The old Lean file.** `R31.theta_cusp_hyps_false` (analysis/referee_31/ThetaCuspVacuous.lean) is a standalone
  statement and remains true. It no longer applies to `L33.theta_cusp`, whose binders changed. `R31.theta_cusp_absurd`
  copied the 9cd76e5 binders and documents that version only.

### 9.2 F1, F2

* **F1: resolved.**
  - The C3 summary row and the "C3, cusp case" section now state the cusp case is covered by `theta_cusp`, which is
    non-vacuous.
  - The `hfillD` ledger row cites `theta_sectors_A/_B` for distinct rays and `theta_cusp` for the parent-cusp case
    (N l. 947-958).
  - The 9cd76e5 error is recorded in a correction paragraph.
  - What remains hand-side is what sec. 4 already recorded as notes: choosing C¹-at-start parametrisations of the
    theta arcs (N2), and the corner-sector input (A)/(H-L'). Neither is part of F1.
* **F2: resolved.** STATUS.md l. 281 now reads "One Lean hypothesis is stronger than its hand counterpart: `hball` in
  `LemmaTIter.cover_limit` ... derived by hand". That matches sec. 3: I found no other "stronger" row. The localised
  cusp rows are "weaker".
* **F3:** resolved since 1c3cb51; unchanged.

### 9.3 The "Satisfiability witnesses" section (STATUS.md l. 323-): each witness

| witness | for | verdict | check |
|---|---|---|---|
| parabola / segments, a = 0, b = -4 | `theta_cusp`, `cusp_sectors` | **valid** | witness_check.py item 1; C1Start argued (9.1) |
| semicircles of \|z - 1\| = 1 and [0, 2] | `theta_sectors_A/_B`, `three_sectors`, `theta_curve_inside_cases`, `crosscut_split` | **valid** | item 2: simplicity, intersections {0, 2}, `hin`; the three face assignments of `theta_sectors_A` by ray casting. Order A as stated; `_B` by swapping c₁, c₂ (not written out in STATUS, trivial) |
| γ n = [2^-n, 2^-(n+1)], q = 0 | `concat_arc` | **valid** | item 3 (n < 12) plus the obvious hdiam, hp, hq |
| unit circle, N = B(1, 1/2) | `local_sides`, `meets_inside_of_local_sides` | **valid, with a wrong reason** | STATUS says N₁ = N ∩ {\|z\| > 1}, N₂ = N ∩ {\|z\| < 1} are "both convex, hence connected". N₂ is convex. N₁ is **not**: 9/10 ± 9i/20 are in N₁ and their midpoint 9/10 is not (item 4). N₁ is still preconnected: in polar coordinates about 0 it is {r e^{iθ} : θ in an interval, r in an interval depending continuously on θ}. Fix the wording. |
| triangle (2i, -2, 2) subdivided at midpoints | `LemmaT.lemmaT` | **valid** | item 5: all `PlaneGraph` conditions, `hA1`, `hA2`, `hfillA`, `hfillD` |
| its self-similar tree (ratio 1/2 about S(a), S(b)) | `LemmaTIter.cover_limit`, `patch_closures_inter_subset` | **valid** | item 5: hL, hR exact; the quoted shared point -1/2 + i/2 is a vertex of the left child's patch and lies on the root patch's edge A1. STATUS calls it "a shared vertex z"; it is a vertex of one patch only. With K = all contact points the hypothesis `hmeet` holds as claimed. Same construction as my Sierpinski toy (sec. 8). |
| Y and P templates, Init graph, scaling (x, y) ↦ (x/4, 3y/16) | `LemmaGStep.step`, `LemmaG.lemmaG`, `lemmaG_Q` | **valid** | item 6: both templates' `PlaneGraph` conditions, ha/hb/hc, strip, hmatch under ×1/2, ball radius 3 at k = 0; Init graph, hband/hseam/hY0/hP0, hY0match/hP0match, hQ after the stated affine map (affine maps preserve every hypothesis) |
| "covered by the instances above" | `init`, `crosscutChain`, `PlaneGraph` lemmas | **valid** | the Init graph of item 6 and the steps of item 5/6 |

`python3 -I analysis/referee_31/witness_check.py`: exit 0, "ALL WITNESSES CHECK".

### 9.4 Updated vacuity count at 37067bb

The 49 theorems: **49 SATISFIABLE** (one, `filledHull_frontier_Q`, has no hypotheses), 0 VACUOUS, 0 UNCLEAR.
`theta_cusp`, `cusp_sectors` and `exists_cuspData` move from VACUOUS / UNCLEAR (sec. 8) to SATISFIABLE by 9.1. The
sec. 8.1 scan applies again: no remaining hypothesis quantifies over a whole path where the hand argument is local.

Nit: the "Correction" paragraph in STATUS.md (l. 132) is inserted between rows of the cusp table. In rendered markdown
it splits the table, so the last two rows ("the third arc", "fixes the cyclic order") render as stray text.

## 10. L33 98b83f6: GraphSides (meets_inside_of_graph), Interface (concat_isArc), CuspWitness

Object: L33 98b83f6589c7d1b372cfb0bc8ded236c7e676c0a (which includes 33bd209), files GraphSides.lean, Interface.lean,
CuspWitness.lean. The later commits 0ab1d96 and e3a35aa change only STATUS.md. CuspSectors.lean is byte-identical to
37067bb.

**Build.** The three files compiled here on the 499bfb6 base with the 37067bb CuspSectors.lean: "Build completed
successfully". `#print axioms` gives `[propext, Classical.choice, Quot.sound]` for `CuspWitness.theta_cusp_hyps`,
`theta_cusp_applies`, `isPreconnected_above`, `isPreconnected_below`, `meets_inside_of_graph` and `concat_isArc`
(analysis/referee_31/l33_98b83f6_newfiles.log). CI run 49343895972 for 98b83f6 reports conclusion "cancelled"; I did
not look for a later run.

### 10.1 (a) `meets_inside_of_graph` (GraphSides.lean:96-103): satisfiable; faithful for one orientation only, FIX for the other

**Statement.**
* `J` is a Jordan curve.
* f is continuous on (x₁, x₂) with values in (y₁, y₂).
* `hgraph : J ∩ box = {z ∈ box | z.im = f z.re}`.
* q in the box with `f q.re < q.im`.
* `hray : ∀ z ∈ J, z.re = q.re → z.im < q.im` (the upward vertical ray from q misses J).
* `hA`: A meets the part of the box with `z.im < f z.re`.

Conclusion: A meets `inside J`.

The proof builds the upward ray and applies `meets_inside_of_local_sides`. Its two preconnectedness hypotheses are
now proved (`isPreconnected_above/below`, the image of a product of intervals under a continuous map). So the abstract
"local sides" hypothesis is replaced by the concrete "J is the graph of f in a box". That is a real improvement: it
is the form in which N 9.2 states the fact ("near x0, J_ab is the graph alone", N l. 683-684).

**Hypotheses vs N 9.2.**
* `hgraph`: near any seam point of S([a, b]) other than S(a), S(b) (in particular at S(m), see N3 in sec. 4), the
  Gammas are at positive distance and the seam is a 1-Lipschitz graph (Theorem 1). A box of half-width w and
  half-height > w + ε about that point meets J_ab exactly in the graph. Implied.
* `hray`: "above the graph there are no P-side points" plus J_ab ⊆ closed P side (N l. 681-683). Implied.
* `hA`: "A1 and A2 leave S(m) into the P side" (N l. 686). Implied.

**Orientation (FIX).** N 9.2 says: "Take p just below a seam point S(c) ... and q far above it ... above the graph
there are no P-side points", with the P side {η > f(ξ)} (N l. 668). So in NOTES' picture "above" is *smaller* η: η
increases downward, as in "Below it is B = [0, 1/2] × [h, 3/4]", N l. 878. In the coordinates of `lemmaG_Q`
(`Q = Icc 0 (1/2) ×ℂ Icc 0 (3/4)`, so `re = ξ`, `im = η`):
* **P side:** A1, A2 are on the side `im > f` and q on the side `im < f`, with the ray going toward decreasing `im`.
  That is the mirror image of the Lean statement, which needs `q.im > f q.re`, an increasing-`im` ray, and A with
  `im < f`. `meets_inside_of_graph` does not apply as stated.
* **Y side** ("the same with the vertical segment going downward", N l. 695): the cuts lie in {η < f} and the ray goes
  toward increasing η. That matches the Lean statement.

Lemma T is abstract, so one could run the P side in coordinates z = ξ - iη. But combining its output with Lemma G's
(which fixes `re = ξ, im = η` in `lemmaG_Q`) then needs `inside (conj '' K) = conj '' inside K`, and L33 has no such
lemma. **Fix:** add the mirrored statement (q below the graph, downward ray, A above), or a conjugation-transport
lemma for `inside`. Both are short: conj is an isometry, so it maps the complementary components of K to those of
conj '' K and preserves boundedness. STATUS.md l. 397's gloss "above the graph there are no P-side points" ↦ "every
point of J with the same real part as q lies below q" silently reverses NOTES' orientation for the P side and should
say which side it covers.

**Satisfiable: machine-checked.** analysis/referee_31/GraphWitness.lean proves `R31.graph_witness` by applying
`L33.meets_inside_of_graph` to the STATUS witness, with every hypothesis discharged in Lean:
* J = `Metric.sphere 0 1` (Jordan by TauCeti `isJordanCurve_sphere`);
* box (-1/2, 1/2) × (1/2, 3/2), f x = √(1 - x²) (`hgraph` proved as a set equality);
* q = 6/5 i; A = {4/5 i}.

Result: exit 0, `[propext, Classical.choice, Quot.sound]` (GraphWitness.out). STATUS's witness uses A = [0, 0.9i];
that is also fine.

### 10.2 (b) `concat_isArc` (Interface.lean): the interface is real

`concat_isArc {p : ℕ → ℂ} {γ : ∀ n, Path (p n) (p (n + 1))} {q : ℂ} (hinj) (hcons) (hfar) (hdiam) (hp) (hq) :
IsArc (insert q (⋃ n, range (γ n))) (p 0) q`.
* The six hypotheses are textually those of `concat_arc` (Concat.lean:249-254), specialised from a metric space X to
  ℂ. That is the only space the plane graphs use, so nothing is added or dropped.
* The conclusion is `IsArc E x y` with E the chain set, x = p 0 (the first contact z_xy) and y = q (S(x) or the wall
  touch). That is the form of `PlaneGraph.arc i : IsArc (E i) (v (src i)) (v (tgt i))`.
* Chains oriented the other way in the graphs (A1 = E6: S(m) → z_am in LemmaT; E8, E9 in LemmaGStep) need
  `IsArc.symm`, which exists (IsArc.lean:33).
* If an edge is defined as NOTES' closure of the union (N l. 544), `concat_arc`'s third conjunct
  (closure = insert q ⋃) rewrites it. `concat_isArc` drops that conjunct, so a user with that definition calls
  `concat_arc` once.

Verdict: the C1 hypotheses are exactly the interface's hypotheses, and the output is the `G.arc` form.

### 10.3 (c) `CuspWitness.theta_cusp_hyps` against `theta_cusp` at 37067bb: complete

* **`theta_cusp_applies` settles it.** It is proved by `exact theta_cusp (β := 0) (β₃ := Real.pi) h₁ h₂ hc h₁₂ h₁c
  h₂c hin d₁ d₂ d n₁ n₁ n e₁ e₁ e s₁ s₂ o1 o2`, using the components of `theta_cusp_hyps`. Because it applies
  `L33.theta_cusp` itself, Lean checks that every binder of `theta_cusp` is supplied at the right type, so no hypothesis
  can have been dropped or weakened. It compiles here (10, Build), and its `#check` (in the log) shows the instantiated
  conclusion.
* **Conjunct-by-conjunct reading against CuspSectors.lean:471-482 at 37067bb.** Instance: a = 0, b = -1, c₁ = arc 1,
  c₂ = arc (-1), c = seg 0 (-1), v₁ = v₂ = 4, v₃ = -1, β = 0, β₃ = π.
  - Injectivity: 3 conjuncts.
  - Pairwise intersections = {0, -1} = {a, b}: 3.
  - `hin`, witnessed by -1/2 ∈ inside via an explicit bounded open S with frontier ⊆ c₁ ∪ c₂.
  - `C1Start` with 4, 4, -1. The parabola is traversed on [0, 1/4] at speed 4, so `extend` has derivative 4 at 0.
  - `v ≠ 0` for 4 and -1. `n₁` is used twice, legitimately, since v₁ = v₂.
  - `e₁` at angle 0, also used twice; `e` at angle π.
  - s₁, s₂ with ρ = 1/2 and `Im((z - 0)/4)` of the right sign.
  - `0 < π < 0 + 2π`.

  Nothing is missing.
* Note: the Lean instance has b = -1 and the parabola ending at 1 ± i. That differs from STATUS's hand witness
  (b = -4, sec. 9.1), and it does not need to match.

### 10.4 Summary

| item | verdict |
|---|---|
| (a) `meets_inside_of_graph`: hypotheses implied by N 9.2 | yes |
| (a) satisfiable | yes, Lean instance `R31.graph_witness` |
| (a) faithful to N 9.2's use | **FAITHFUL WITH FIX**: Y side as stated; P side (in `lemmaG_Q`'s coordinates) needs the mirrored statement or a conj-transport lemma for `inside` |
| (b) `concat_isArc` | **FAITHFUL**: exactly the C1 hypotheses, output is the `G.arc` form |
| (c) `theta_cusp_hyps` / `theta_cusp_applies` | **complete**: `theta_cusp` applied to it in Lean, no hypothesis dropped or weakened |

## 11. L33 1912ce9: per-node (G3) (F2), the 11.4 corner sector, and the mirror placement

Object: L33 1912ce93140cce8804323afa6ab088a988402255, commits a549b75 (Seam.lean, UniformRadius.lean), c818a6a
(CornerSectors.lean, CornerCone.lean, HexCone.lean) and 2d270d8 (GraphSides.lean, mirror). lakefile, manifest and
toolchain are identical to 499bfb6.

**Build.**
* I replaced the L33Topology sources in my 499bfb6 build with those of 1912ce9 and ran `lake build`: "Build completed
  successfully (10951 jobs)". `lake env lean AxiomCheck.lean` gives 80 reports, all `[propext, Classical.choice,
  Quot.sound]`. Files: analysis/referee_31/l33_1912ce9_build.log, l33_1912ce9_axioms.txt.
* CI run 49347926126 for 1912ce9 was still in progress when I checked.
* My own Lean checks (analysis/referee_31/Sec11Checks.lean, output Sec11Checks.out) compile against that build with
  standard axioms.

### 11.1 F2: Seam.lean and `cover_limit_G3`

**(a) Statements vs L8.** I compared the declarations of `Kt`, `sX`, `sY`, `kap`, `seam_bounds`, `sbStep`, `sbNode`,
`node_bounds` in lines/L33/L33Topology/Seam.lean (1912ce9) with lines/L8/SandpileL8/SeamCurve.lean on this branch,
text up to `:=` with whitespace normalised. All eight are **identical**. The only difference in the surrounding text
is `omit hr in` before the helper `Kt_pos`: variable hygiene, which does not change any of the eight statements. The
new `kap_nonneg`, `kap_lt_one` (0 ≤ κ < 1 for t > 1) are elementary and correct.

**(b) `hG3` is per-node (G3).** `cover_limit_G3` (UniformRadius.lean) takes
`hG3 : ∀ σ, J G σ ⊆ closedBall (c σ) (C * (dX_σ + dY_σ))`, with `(dX_σ, dY_σ) = (sbNode t σ.reverse (r₀, x₀, y₀)).2`,
and `1 < t`, `0 < r₀, x₀, y₀`, `0 ≤ C`.
* The increments are L10's. N 1.1 (l. 16-26): X(m) - X(a) = sX(r)(X(b) - X(a)); [a, m] has r_L = 1 + r and [m, b]
  has r_R = r/(1 + r). `sbStep`: `false` (= L33's `false :: σ` = [a, m]) gives (1 + r, sX·dX, sY·dY); `true` gives
  (r/(1 + r), (1 - sX)·dX, (1 - sY)·dY). These match, including which child is which. `σ.reverse` is right: L33
  prepends children (`b :: σ`) while `sbNode` folds from the root.
* The radius is N 8.2's (G3): "G(a, b) lies in the disc of radius 6.51 (dX + dY) about S(a)" (N l. 636-637). Since
  J_σ ⊆ cl G(a_σ, b_σ), C = 6.51 and c σ = S(a_σ) give `hG3` directly. STATUS adds 1 for the seam piece, which is
  harmless and not needed.
* The derived radius ε d = C κ^d (x₀ + y₀) uses `node_bounds` (L10 Thm 1 (b)).

So the hball row is now **"="**. The only hand inputs are (G3) itself and the identification of the tree increments
with N 1.1's rule, which is the definition of the seam.

**(c) Satisfiable.** I checked L33's similar-triangle witness (STATUS l. 467-476) in exact arithmetic
(analysis/referee_31/witness_check_sec11.py, item 1). Setup: t = 12/7, root (0, 1, 1/2 - i), r₀ = 1, x₀ = 1,
y₀ = 1/2, the actual `sX`, `sY`. On 60 random nodes up to depth 9:
* NodeHyps (all `PlaneGraph` conditions, hA1, hA2, hfillA, hfillD);
* J_σ = the node triangle;
* the base lies on the root seam with length exactly dX_σ;
* `hG3` with C = diam(root)/x₀;
* hL, hR as exact set identities.

Why it works: each child is the image of the parent under the homothety about S(a) with ratio s = sX(r), or about
S(b) with ratio 1 - s. (z_ab, z_am, S(m), z_mb) is a parallelogram, cut by A3 into fill and patch. **Valid.**

### 11.2 The 11.4 corner sector

**(a) Faithfulness to the `hfillD` use.**
* `fill_corner_am` (HexCone.lean:308-321) concludes: for p, q > 0, z_am + t (p (c_m - z_am) + q (c_a - z_am)) ∈
  `inside (range c₀ ∪ range c₁)` for small t > 0.
* N 11.4 (l. 937-939): "The fill(a, m, b) corner is the sector (rho_a, rho_m)", with rho_a, rho_m the rays from z_am
  toward c_a, c_m (N 9.1). With int fill = `inside` of its boundary curve (sec. 1), the Lean conclusion is exactly
  "every direction strictly inside the corner sector points into int fill near z_am". That is the geometric input
  that C3 (`theta_sectors_A/B`, `theta_cusp`) consumes to put int fill in face D.
* Vertex data: `hexP r` = {(0,0), c_a = (-1,-r), z_am = (-2,-(2r+1)), c_m = (r-1,-2(r+1)), z_mb = (2r,-(r+2)),
  c_b = (r,-1)}. Its edges give c_a - z_am = (1, r+1) and c_m - z_am = (r+1, -1), which is N 9.1 l. 645-646; r = 1
  gives H(1) of N 11.1 (B4).
* `hex_cone_*` hold for every real scale s (the cross products scale by s²). So the point reflection Λ_Y < 0 is
  covered, as N 9.1 needs on the Y side.
* The chain C3 + corner → `hfillD` is still assembled by hand (note N1, sec. 4). Every link is now a Lean theorem.

**(b) The named LPS inputs.**
* **`hF : filledHull (range c₀ ∪ range c₁) ⊆ convexHull ℝ (hexagon)`.** LPS Thm 7.1 / Def. 5.7, as checked by referee
  C1 (docs/referee_C1.md, item (d)): "Z = cl S is the hexagon ... The newly filled set R = Z minus [the outer
  triangles], bounded by three arcs." So the closed fill, which is `filledHull` of its boundary curve, lies in Z.
  Z ⊆ convexHull of its six vertices always, and here Z is convex: I checked H(r) for r ∈ {1/2, 1, 2, 5}, all six
  turns positive; H(0) has one straight angle, and r = k_b/k_a > 0 in every use. So `hF` is implied by LPS, **never
  stronger**. docs/citations_hardening.md C1(d) records that LPS assert this topology without argument, and that L13
  hardens it (Prop. K). That is where the input really comes from.
* **`C1Start c₀ v₀`, `C1Start c₁ v₁` with `v₀ = k₀ (c_m - z)`, `v₁ = k₁ (c_a - z)`, `k₀, k₁ > 0`.** LPS Thm 5.5 gives
  C¹ Apollonian arcs; citations_hardening C1(b) cross-links C¹ and strict convexity to L12 Thm 4(a). C1Start is
  one-sided C¹ at the corner for some parametrisation; an arc-length parametrisation of a C¹ regular arc gives it. The
  tangent *lines* at the contacts are the common tangent lines of the circles. That the arcs leave *toward* the apexes
  (rays, not lines) is NOTES' N 9.1 reading: each arc lies in its outer triangle, whose vertex at z is the apex
  direction. STATUS lists that orientation as part of the input. **Not stronger** than what NOTES attributes to LPS.
  As before (sec. 9), I cannot check against LPS's own text beyond what the repo's referee reports quote.
* `hr`, `hs`, `z₀`: Theorem 5's frame (fill hexagon = z_ab + s H(r), s = c Λ). Hand bridge, "=".

**(c) Satisfiable.** witness_check_sec11.py, items 2-3:
* unit square for `corner_inside`: cross(1, i) = 1 > 0; the closed square is in {Im w ≥ 0}; d = 1+i satisfies both
  cross conditions, and t d is inside;
* H(1) for `fill_corner_am` / `corner_inside_cone`: c₀ = z_am → c_m → z_mb → c_b → 0 and c₁ = z_am → c_a → 0 are
  simple and meet only at z_am and 0; v₀ = (2, -1) = c_m - z_am, v₁ = (1, 2) = c_a - z_am; `hF` with equality
  (convex); the direction (3, 1) points inside.

C1Start for the piecewise-linear paths is argued: the first piece is affine. **Valid.** `two_arc_sectors` /
`corner_sectors` on the square (β₀ = 0, β₁ = π/2) were not checked separately. They are the same configuration, and
`corner_inside` is proved from them.

**(d) The uncomposed z_mb and Y-side corners: safe, and now composed.** analysis/referee_31/Sec11Checks.lean proves
three corollaries, each `corner_inside_cone` with the matching cone lemma and component of `hex_corners_open`:
* `R31.fill_corner_mb`: `hex_cone_mb`, `.2.1`;
* `R31.fillY_corner_am`: `hexY_cone_am`, `.2.2.1`;
* `R31.fillY_corner_mb`: `hexY_cone_mb`, `.2.2.2`.

All three compile on the first try with standard axioms (Sec11Checks.out), so the edge orders of the cones match the
cross-product components and the claim "the same one-line composition" is correct. L33 may copy these if it wants
them in its tree.

### 11.3 `meets_inside_of_graph_mirror` (2d270d8)

**Statement.** As `meets_inside_of_graph` but with `hqb : q.im < f q.re`, `hray : ∀ z ∈ J, z.re = q.re → q.im <
z.im` (the downward ray from q misses J), `hA` meeting `{f z.re < z.im}`, and the ray `q - t i`.

**Faithful to the P-side use.** In `lemmaG_Q`'s coordinates the P side is {η > f}, so A1, A2 meet the box at
im > f. N 9.2's q "far above" is at smaller η, i.e. im < f, with J_ab ⊆ closed P side lying strictly above q on q's
vertical line. That is exactly this statement, so it resolves the sec. 10 FIX. STATUS's orientation paragraph (l. 431-
441) now states the convention correctly.

**Witness valid, machine-checked.** `R31.graph_witness_mirror` (Sec11Checks.lean) applies the theorem to L33's mirror
witness with every hypothesis discharged:
* unit circle; box (-1/2, 1/2) × (-3/2, -1/2); f x = -√(1 - x²);
* q = -6/5 i; A = {-3/5 i}.

STATUS uses A = [-0.9i, 0], which meets the box at -0.6i above f(0) = -1, as it says.

### 11.4 Summary

| item | verdict |
|---|---|
| 1(a) Seam.lean statements vs L8 | identical (8/8) |
| 1(b) `hG3` = per-node (G3) | yes: N 1.1 increments, N 8.2 radius, child convention and `σ.reverse` correct; hball row is "=" |
| 1(c) similar-triangle witness | valid (60 nodes to depth 9, exact) |
| 2(a) corner sector vs 11.4 / `hfillD` | faithful |
| 2(b) LPS inputs `hF`, `C1Start` + `hv₀/hv₁` | not stronger than LPS (Thm 7.1 as checked by referee C1; Thm 5.5 C¹ plus N 9.1's ray orientation) |
| 2(c) square, hexagon witnesses | valid; H(r) convex (strictly for r > 0) |
| 2(d) uncomposed corners | safe: I composed all three in Lean |
| 3 `meets_inside_of_graph_mirror` | faithful to the P-side use; witness valid (Lean) |

## 12. L33 01727ae: corner compositions, "Hypothesis-only items" (A-E), and `hfillD` in Lean (FillD.lean)

Object: L33 01727ae (commits f45dc5f, 6892150, 01727ae on top of 1912ce9).

**Build.** All L33Topology sources at 01727ae, on my 499bfb6 base (pins unchanged): "Build completed successfully
(10953 jobs)". `lake env lean AxiomCheck.lean`: 92 reports, all `[propext, Classical.choice, Quot.sound]`
(analysis/referee_31/l33_01727ae_build.log, l33_01727ae_axioms.txt). CI run 49351718418 not consulted.

### 12.1 Corner compositions (f45dc5f): identical to R31's, and the Y-side swap is right

`fill_corner_mb`, `fillY_corner_am`, `fillY_corner_mb` (HexCone.lean) have the same statements and proof terms as
`R31.fill_corner_mb`, `R31.fillY_corner_am`, `R31.fillY_corner_mb` (sec. 11.2 (d)).

**The Y-side label swap** (c₀ = a's arc at z_am, c₀ = m's arc at z_mb; the P side has c₀ = m's arc at z_am, c₀ = b's
arc at z_mb):
* `Cone z u w` is the cone from `u` counterclockwise to `w`, and `corner_inside_cone` needs `cross u w > 0` with c₀
  tangent to u.
* The Y frame is `swapC` (ξ ↔ η), a reflection, so `cross (swapC x) (swapC y) = -cross x y`. The counterclockwise
  order of the two corner rays therefore reverses: from ρ_m to ρ_a on the P side, from ρ_a to ρ_m on the Y side
  (`hex_corners_open` .2.2.1 is `cross (swap c_a - swap z_am) (swap c_m - swap z_am) > 0`).
* The arc tangent to the ρ_a ray is a's arc (N 9.1: "a's two arcs leave z_am ... along l_a"), and the arc tangent to
  ρ_m is m's. So c₀ = a's arc at z_am on the Y side, and likewise c₀ = m's arc at z_mb.

The sector (ρ_a, ρ_m) of N 11.4 is the same set in both frames; only the labelling of which arc comes first changes.
**Correct.**

### 12.2 `hfillD` composed (FillD.lean)

`hfillD_cone_P` / `_Y` conclude exactly `lemmaT`'s hypothesis `(inside F ∩ inside D).Nonempty`, from `hA1`, `hA2`,
injective paths γA, γa, γc, c₈ with ranges E6, E0, E1, E8 ∪ E5, and C1Start data:
* A1 and A3 along the cone edge u (P side; w on the Y side), i.e. m has a cusp;
* a's fill arc along w (u on the Y side);
* a's chain arc along -(its tangent), i.e. a is smooth;
* `huw`, and `hF`/`hK`: the fill lies in a set inside the corner cone.

**(a) Faithfulness; the reading "sector next to α₂(a) belongs to int J_am" as "E1 outside D".**
* **N 11.4 l. 938-944 argues:** the chain fill lies in int J_am, so the sector next to α₂(a) on the ρ_m side is in
  int J_am. The sector (ρ_a, ρ_m) is on the other side of A1, hence in D or int J_mb, and int J_mb is excluded at
  z_mb.
* **The Lean argument:**
  - D's boundary has a corner at z_am with arcs A1 (ρ_m) and E0 (ρ_a).
  - E1's relative interior lies on J_ab, while D ⊆ `filledHull J_ab` (`D_subset_filledHull`, from hA1, hA2). The
    inside of D is open and inside `filledHull (filledHull J_ab) = filledHull J_ab`, so it cannot contain a point of
    J_ab (every point of J_ab is in the closure of the outside). Hence E1 \ {ends} ⊆ outside D
    (`relint_E1_outside_D`).
  - E1 leaves along -ρ_a, strictly outside the closed corner cone. In `corner_third` that is the strict condition
    `cross vA (-k va) = -k cross vA va < 0`.
  - So the reflex side of D's corner is outside D and the convex sector (ρ_a, ρ_m) is inside D (`two_arc_third`).
  - The fill's corner is the same sector (`corner_inside_cone`); a common point gives `hfillD`.
* **Is the reading right?** As a reading of N's words, not literally: N places the ρ_m-side sector next to α₂(a) in
  int J_am, and Lean places it (together with the half-plane across ρ_a) outside D. As an argument it is **correct
  and implies N's conclusion with fewer inputs**. Near z_am on the P side the three sectors are: (ρ_a, ρ_m), the fill
  corner, in D; (ρ_m, -ρ_a), the chain fill, in int J_am; and (-ρ_a, ρ_a), outside J_ab. The last two make up D's
  reflex side, and both are outside D. So "E1 outside D" is exactly the statement that D's reflex side is outside D.
  The Lean route needs neither "the chain fill lies in int J_am" (9.2's step at node [a, m], the source of referee
  3a's B3) nor the separate exclusion of int J_mb at z_mb, because it locates D directly. **Faithful**; the ledger
  sentence "This is N 11.4's ... in the form 'outside D'" should say it is an alternative route to N's conclusion,
  not a restatement.
* **Hidden hand step.** γc (range E1 = Γ_a^(m)) and c₈ (range E8 ∪ E5) must be paths that are C¹ at z_am.
  `concat_isArc` / `concat_arc` return an arc with no derivative information. So C1Start for the chain path needs a
  hand reparametrisation: a C¹ parametrisation of the first fill arc, then the rest (note N2, sec. 4). Correct, but
  not Lean-closed; see 12.3.

**(b) Satisfiability.** L33's witness (STATUS l. 455-470), checked in exact arithmetic
(analysis/referee_31/witness_check_sec12.py; parabola as an inscribed polyline):
* setup: z_ab = 2i, z_am = 0, z_mb = 3+i, S(a) = -2i, S(m) = 2-2i, S(b) = 4-2i; A1 = 0 → 1 → 2-2i; A3 = parabola
  t + t²i, then 1+i → 3+i;
* all `PlaneGraph` conditions, hA1, hA2, hfillA;
* tangent data at 0 (A1, A3 along 1; E0 along i; E1 along -i);
* the closed fill lies in Cone 0 1 i (the first quadrant);
* consistency of the conclusions: (0.2, 0.5) ∈ inside F ∩ inside D; E1's relint outside D; the convex sector inside
  both F and D near 0.

C1Start for the parabola and segments is argued: derivative 1 + 2ti, continuous at 0. **Valid.**

**(c) The excluded case.** In the Y-side parent-cusp pattern (N l. 947-958), a's two arcs leave z_am along the same
ray ρ_a, m is smooth, and A1 leaves along -ρ_m. `hfillD_cone_*` cannot be instantiated there. Their hypotheses force
the child-cusp pattern: `dA` and `d₈` put A1 and A3 on the same ray, and `dc` puts E1 on the ray opposite E0's. That
is false in the parent-cusp pattern, and in `corner_third` the third ray would lie on the boundary of the closed cone
rather than strictly outside. So the scope is enforced by the hypotheses, not just by the docstring.

The statement "stays hand, via `theta_cusp` and `s₁`, `s₂`" is right with one precision. The local topology
(`theta_cusp`) is a Lean theorem. What stays hand is:
* composing it into `hfillD` (the analogue of `hfillD_of_corner` with `theta_cusp`'s faces);
* the input `s₁`, `s₂` (see 12.3, item A.4).

### 12.3 "Hypothesis-only items" (A-E): mislabels

1. **A.4 "Parent-cusp separation" is not an external LPS fact.** It is NOTES' own argument (N 11.4 l. 949-951: each
   of α₁(a), α₂(a) lies in its outer triangle, which has a side on l_a, and by strict convexity meets l_a only at z).
   Only strict convexity is LPS (Thm 5.5, hardened by L12 Thm 4(a), docs/citations_hardening.md C1(b)). The rest is
   our geometry, with the same status as 9.2's hexagon-to-fill step. "Numerical evidence only (referee 3a test E)" is
   also inaccurate: NOTES gives the argument above, and test E checks it numerically. Move it to "own hand-proved
   claims", citing N l. 949-951 and referee 3a sec. 2.3.
2. **A.2 "C¹ tangent rays [LPS Thm 5.5 + L10 Thm 5]" mixes the two kinds.** C¹ (and C1Start) is LPS (hardened by L12).
   The *rays* are our claims: the orientation toward the apex (N 9.1, from each arc lying in its outer triangle), and
   the child-/parent-cusp patterns (smooth vs cusp: which arcs share a ray and which are opposite, N 9.1 from Theorem
   5). These are exactly the tangent data `dA`, `d₈`, `da`, `dc` of `hfillD_cone_*` and `e₁`, `e₂` of `theta_cusp`.
   Split the item: "C¹ arcs: LPS Thm 5.5 / L12" and "tangent rays and their pattern: N 9.1, (H-L'), own".
3. **A.1 and A.3: LPS statements whose published proofs are incomplete, so our own proofs carry them.**
   docs/citations_hardening.md:
   * C1(b): Thm 5.5 "depends on Thm 5.4, which uses unproved Prop. 4.5"; cross-linked to L12.
   * C1(d): Thm 7.1 "topology asserted, not argued"; "new proof" in L13, Prop. K.

   The labels "[LPS Thm 5.5 / Def 5.6]" and "F ⊆ Z [LPS Thm 7.1, L8 (E3)]" should add "proof: L12 / L13 (LPS's is
   incomplete)". The reader of A otherwise believes these are published, refereed facts.
4. **D.2 "`hfillD`: composed in Lean ... from groups A and B, plus hA1, hA2"** omits one hand step: the C1Start
   parametrisations of the chain paths γc (E1 = Γ_a^(m)) and c₈ (A3 then α₁(b)). Lean's C1 output (`concat_isArc`)
   has no derivative information (12.2 (a), note N2). The same applies to every use of `theta_*` / `theta_cusp` /
   corner theorems with a chain arc as one of the arcs. Add it to D or E as "parametrisation: hand".
5. **B.4 "`step` `strip` [(B1)]" under "certified in L11 / (G2c-side)":** (B1) is L10's own exact algebra (N 11.1,
   "[proved]", l. 813-817), not an L11 certificate. Minor; relabel as "L10 11.1, proved".
6. **E.3 "`lemmaT` `G.arc 2, 3` (Theorem 1: the seam is simple)" under "bookkeeping, definitional":** this is a
   theorem (L10 Thm 1 (c)-(d), the seam is a 1-Lipschitz graph), hand-proved and partly in L8. It is not bookkeeping.
   Minor; relabel as "hand-proved, L10 Thm 1".

I found no item listed as an own claim that is really external.

"Fully closed in Lean, given the inputs above" is accurate for the five listed items, once item 4 is added to the
inputs.

### 12.4 Summary

| item | verdict |
|---|---|
| f45dc5f corner compositions | identical to R31's; Y-side label swap correct (swap reverses orientation; a's arc is the ρ_a arc) |
| (a) FillD faithfulness | faithful; "E1 outside D" is a valid alternative route to N 11.4's conclusion (needs fewer inputs); hidden hand step: C1Start of chain paths |
| (b) FillD witness | valid (exact check) |
| (c) excluded parent-cusp case | correctly excluded, enforced by the hypotheses; `theta_cusp` is Lean, the composition and `s₁`/`s₂` are hand |
| A-E labels | 2 substantive mislabels (A.4 own claim filed as LPS; A.2 mixes LPS C¹ with own ray data), 1 missing hand step (D.2 parametrisation), 3 minor (A.1/A.3 provenance, B.4, E.3) |

## 13. L33 8091859: group D placements (Placement.lean, PlacementT.lean), ChainC1.lean, A-E relabels

Object: L33 8091859 (commits 776ae30, d295dd9, 8091859 on top of 01727ae).

**Build.** All L33Topology sources at 8091859, on my 499bfb6 base: "Build completed successfully (10959 jobs)".
`AxiomCheck.lean`: 114 reports, all `[propext, Classical.choice, Quot.sound]` (analysis/referee_31/l33_8091859_build.log,
l33_8091859_axioms.txt). CI run 49355017011 not consulted.

**The common core** (Placement.lean:25-102), `subset_inside_above/below` and `arc_inside_above/below`.
* Hypotheses:
  - `hgraph`: J ∩ box = graph of a continuous f, with values inside the box;
  - `hside`: every point of J whose ξ is in the box's strip lies on one closed side of the graph, globally in η;
  - for an arc A: its relative interior misses J, its start point s is in the box, and its points over the strip are
    on the same closed side.
* Proof: the far point q is built on the other side inside the box. `hside` makes the ray from q away from the graph
  miss J (the mirror or original form of `meets_inside_of_graph`, sec. 10-11). A's relative interior has points near
  s in the box (`relint_meets_open`). They are not on the graph (it is J there), so they are strictly on J's side,
  hence inside.
* "Above" = J ⊆ {f ≤ im} uses `meets_inside_of_graph_mirror` (q below, downward ray); "below" uses the original.
  The orientations match the sec. 10/11 convention.
* Vertical graphs (walls, axis) go through `swapH` (ξ ↔ η, an isometric homeomorphism), with
  `swapH_image_inside : swapH '' inside J = inside (swapH '' J)`. That is the conj-transport lemma requested in
  sec. 10, in its swap form.

`hside` replaces `meets_inside_of_graph`'s ray hypothesis by a cleaner, still global, condition. In every use below it
is a global fact in the hand proof as well (a whole side of the seam or wall).

### 13.1 The box at S(m) for `hA12_P` / `hA12_Y` (priority 1): sound; `hgraph` holds at S(m) in the real configuration

* **The J of `hA1`/`hA2` is J_ab = E0 ∪ ... ∪ E5**, as in `lemmaT`: α₁(a), Γ_a^(m), S([a, m]), S([m, b]), Γ_b^(m),
  α₁(b). It is not the theta-curve J_ab ∪ A1 of the later C3 step. A1, A2 are the arcs being placed (`(e6 G)`,
  `(e7 G)`, which start at v 4 = S(m)), not parts of J. So the arcs ending at S(m) that the orchestrator asked about
  (A1, and the theta arcs, which reach S(m) only through the seam pieces) do not enter `hgraph`.
* **Positive distance.** Γ_a^(m) is the closure of a union of fill arcs, each in a P-side hexagon, so each lies in
  the open P side at positive distance from the seam ((G2c-side)(2)). Its only accumulation point is S(a) (C1,
  `concat_arc`). So Γ_a^(m) is compact, meets the seam only at S(a), and misses S(m) (S(m) ≠ S(a) by `v_inj`). The
  same holds for Γ_b^(m), and α₁(a), α₁(b) lie in the hexagon of fill(a, m, b). So d := dist(S(m), E0 ∪ E1 ∪ E4 ∪
  E5) > 0. N 7.4 (iii) says this itself: "near S(m) the curve J_ab is the seam alone (the Gammas stay at positive
  distance from S(m))" (N l. 563-564).
* **Graph.** By Theorem 1 (d) the seam is the graph of a 1-Lipschitz f over [0, 1/2], with ξ(S(a)) < ξ(S(m)) <
  ξ(S(b)). Take a box of half-width w and half-height 2w with 2√5 w < d and [ξ(S(m)) ± w] ⊂ (ξ(S(a)), ξ(S(b))).
  Then J_ab ∩ box = seam ∩ box = graph of f over the strip, and f stays within the box height (Lipschitz). So
  **`hgraph` is true at S(m)**. STATUS's argument (l. 303-318) is this one; the only implicit point is height > width
  for the Lipschitz bound, which its step 3 covers by choosing the η-range.
* **Side conditions.** `hside` (J_ab over the strip in {f ≤ η}): true, since J_ab ⊆ closed P side ((G2c-side)(2), seam
  on the graph). `h6`, `h7` (A1, A2 over the strip in {f ≤ η}): true for the same reason (A1, A2 are chains of P-side
  fills plus S(m)). The Y-side forms have the opposite inequality, since the Y side is {η ≤ f}.
* **Why NOTES used S(c), c ≠ m.** NOTES needed a point where it could draw the vertical segment and then argued along
  the seam to reach A1. With J = J_ab, S(m) is such a point, because nothing of J_ab but the seam is near it. The
  Lean route is a legitimate shortcut, not an inapplicable one.
* **Control.** At S(a) a Gamma reaches the seam, and `hgraph` fails for every box. witness_check_sec13.py checks
  exactly this as a negative control on the triangle toy: `hgraph` holds at S(m) and fails at S(a).

### 13.2 The other group D wrappers (priority 2): faithful and satisfiable

Satisfiability: every wrapper below is instantiated on the sec. 9 toys and all its hypotheses and its conclusion are
checked exactly (analysis/referee_31/witness_check_sec13.py; `hgraph` by clipping every segment of J to the box). All
pass.

* **`stepHyps_Y` / `stepHyps_P`** (PlacementT.lean:68-128; N 11.3 Step 2 / Step 4). They give `ha`, `hb`, `hc`.
  - Box 1 at S(n): R_{n+1}'s only piece through S(n) is the seam (E4 ∪ E5). Y_{n+1}'s chains end at z_{n,n+1},
    S(n+1), (w_{n+1}, 0) and stay away, and the wall is at η = 0 < f(ξ(S(n))) by (E3). Cuts (a) = E6 and the seam half
    of (c) = E8 leave S(n) on the Y side (resp. P side): (G2c-side)(2).
  - Box 2 at (w_n, 0) (P: at (0, v_n)): R_{n+1} there is the wall alone, and cut (b) = E7 lies in {η ≥ 0} (P:
    {ξ ≥ 0}), (B1).
  - `hc` is obtained from E8 at S(n), not from the wall half at (w_n, 0) as in N 11.3's B1 fix. That is a valid
    alternative: `hc` is only "meets inside R_{n+1}", and the "enters R'', not G^Y or G_W" part is proved in `step`
    from `strip`, unchanged. **Faithful.**
* **`hband_of_wall`** (Step 0). Box at (0, h): ∂Q there is the left wall alone; ∂Q and the line η = h lie in {ξ ≥ 0}.
  **Faithful** ("weaker", meets).
* **`hseam_of_axis`** ("the topological half of (E3)"). Box at S(0): the cap C there is the axis ξ = 1/2 alone (E1 ∪
  E2 meet at S(0)); C and the seam lie in {ξ ≤ 1/2}. The conclusion "the seam meets the inside of C" is `init`'s
  `hseam`. The rest of (E3) (0 < η < h on the seam, walls met only at the corner) is in `G₀.meet` (group B), and
  ξ ≤ 1/2 on the seam is Theorem 1. So "weaker" is the right label: the hypothesis is the local picture at S(0), and
  the analytic content of (E3) stays in group B. **Faithful.**
* **`hY0_of_region` / `hP0_of_region`** (Step 2 start / Step 4 start). These avoid any local analysis at the cap
  corners (1/2, 0) and (0, h), where the chains end, and where the wall chain is tangent to the axis. U is the open
  region between two graphs: {0 < ξ < 1/2, 0 < η < f} for Y; {0 < ξ < 1/2, f < η < h} for P.
  - U is preconnected (`isPreconnected_between`) and misses C_Y (resp. C_P): its boundary is wall, axis, seam (resp.
    seam, axis, η = h, left wall).
  - U meets a box at an interior seam point on the correct side.
  - The chain meets U by (G2c-side)(2), (B1), (B2), (beta3).

  So U ⊆ inside, and the chain meets the inside. The hypotheses are global properties of explicit regions, all true.
  **Faithful**, and more robust than a corner argument would be.

### 13.3 `exists_C1_chain` (priority 3): yes, same ray

`C1Start.trans : C1Start γ v → C1Start (γ.trans δ) (2 • v)` (on [0, 1/2], `γ.trans δ` is γ(2t)), and
`exists_C1_chain`: injective γ with `C1Start γ v`, and an arc R from γ's end meeting `range γ` only at the junction,
give an injective path with range `range γ ∪ R` and `C1Start (2 • v)`.
* 2v is a positive multiple of v: the same ray, and the same angle in the `v = ‖v‖ e^{iβ}` form of `theta_*`,
  `cusp`. In the `k • u` form (`hfillD_cone_*`, `corner_inside_cone`) take k' = 2k > 0.
* Use for E1 = Γ_a^(m): γ = α₂(a) (`C1Start` from A.2), R = the rest of the chain (an `IsArc` from `concat_isArc` on
  the shifted sequence). hm holds by `hcons`/`hfar`/`hq` (consecutive arcs share only the junction, later ones are
  disjoint from α₂(a), and S(a) is on no fill).
* Use for c₈ = A3 then α₁(b): R = α₁(b) reversed, meeting A3 only at z_mb (A).
* Theta arcs (chain then seam): apply it twice.

**Answer: yes.** The instantiation (choosing γ, R and proving hm from the C1 hypotheses) is a short composition that is
not written in Lean, but contains no geometric content. "No longer a hand step" in STATUS D is accurate in substance.
"Derived in Lean; instantiation routine" would be precise.

### 13.4 A-E relabels (priority 4): match sec. 12

| sec. 12 item | STATUS at 8091859 |
|---|---|
| 1: A.4 is ours | A.4 "(ours)", with N l. 949-951, LPS only for strict convexity, test E as a numerical check: **fixed** |
| 2: A.2 mixes LPS C¹ with our ray data | split into "(external) C¹ at the ends" and "(ours) the ray data, orientation, cusp patterns": **fixed** |
| 3: provenance of A.1, A.3 | "LPS's own proofs of A.1 and A.3 are incomplete; L12/L13 carry them": **fixed** |
| 4: chain-arc parametrisation | now `exists_C1_chain` (13.3): **resolved** |
| 5: B.4 (B1) | "L10 sec. 11.1's own exact algebra (not L11)": **fixed** |
| 6: E.3 seam pieces | moved out of bookkeeping as "L10 Theorem 1": **fixed** |

New text in D ("All composed in Lean ... down to local geometric inputs"; inputs listed as Theorem 1, (G2c-side)(2),
(B1), (beta3), (E3)) matches 13.1-13.2. One precision: the "graph picture at one boundary point" also needs the
positive-distance fact of 13.1. That fact comes from C1 plus (G2c-side)(2) and is not separately listed among D's
inputs. It belongs there.

### 13.5 Summary

| item | verdict |
|---|---|
| 1. box at S(m) (`hA12_P/_Y`) | sound; `hgraph` true at S(m) (J = J_ab; only the seam passes S(m); the rest is at positive distance); negative control at S(a) fails as it should |
| 2. `stepHyps_Y/_P`, `hband_of_wall`, `hseam_of_axis`, `hY0/hP0_of_region` | faithful; all satisfiable (exact instances); `hc` via S(n) and the region forms are valid alternative routes |
| 3. `exists_C1_chain` | gives `C1Start` along the same ray (2v); instantiation routine |
| 4. A-E relabels | all six sec. 12 points fixed; add the positive-distance fact to D's listed inputs |

## 14. L33 c83abe7: (G3) P side (G3.lean, Contact.lean), `hstruct` (A.5), parent-cusp `hfillD` (FillDCusp.lean)

Object: L33 c83abe7 (commits e391140, 4ac5ac4, c83abe7 on top of 8091859).

**Build.** All L33Topology sources at c83abe7, on my 499bfb6 base: "Build completed successfully (10965 jobs)".
`AxiomCheck.lean`: 131 reports, all `[propext, Classical.choice, Quot.sound]` (analysis/referee_31/l33_c83abe7_build.log,
l33_c83abe7_axioms.txt). CI run 49358636665 not consulted.

### 14.1 Priority 1: is the real τ configuration a witness for `cover_limit_tau`? Yes (P side), given L11; STATUS's "numerical (G2)" is out of date

`cover_limit_tau` (G3.lean:286-306) takes the hypotheses of `cover_limit` (`hG : ∀ σ, NodeHyps (G σ)`, `hL`, `hR`,
`hseam`), plus `Valid root` and `hstruct`. Item by item for the real P-side gap G(a, b) at t = τ:
* **`G σ` as a plane graph (arc, v_inj, meet).**
  - Arcs: A.1 (LPS Thm 5.5, carried by L12/L13) and C1 (`concat_isArc`) for the chains.
  - `meet`: closed fills of different nodes meet only at shared contacts. This is L11 NOTES sec. 2.5 **[proved]**,
    exact modulo the cubic for τ (Bernstein + arb, 704 cells, all s ∈ (0, 1), every depth): (1a) hexagons without a
    shared contact are disjoint; (1b) parent and child hexagons meet only on their common tangent line; (2) every
    hexagon lies in the open P side.
  - L10 9.2's strict-convexity step turns hexagons into closed fills (LPS strict convexity, our argument, proved by
    hand). Chains add only their accumulation points S(x), which by (2) are on no fill.
  - `v_inj`: contacts are not seam points, by (2). Distinct Farey pairs give distinct contacts by (1a): a contact lies
    in the hexagons of its two fills.
* **`hA1`, `hA2`**: `hA12_P` at S(m) (sec. 13.1). Inputs: Theorem 1, (2), and the positive distance.
* **`hfillA`**: (G2c) as above, with int fill = `inside F` (A.1).
* **`hfillD`**: `hfillD_cone_P`. The P side is always child-cusp (N 9.1: positive scale factors). Inputs: A.2 (C¹ and
  the rays), A.3 (F ⊆ Z), `hex_cone_am`, `exists_C1_chain`.
* **`hL`, `hR`, `hseam`**: definitions of J_σ (E group). **`Valid root`**: r = 1, dX₀, dY₀ > 0 for a unit interval
  (L10 Thm 1 (b)).
* **`hstruct`**: A.5 (14.3).

So the real configuration satisfies every hypothesis, given these named inputs:
* A.1-A.3;
* L11 sec. 2.5 (computer-assisted, in the trust base, not Lean);
* L10 Theorem 1 and Theorem 2 (the latter now re-proved in Lean as `contact_triangle_tau`, 14.4);
* the hand steps 9.2 (hexagon → fill) and the NodeHyps assembly from the Lean wrappers.

**Answer: no residual gap beyond those named inputs and hand compositions.** STATUS's witness paragraph (l. 800-806)
says the NodeHyps "rest on (G2), which is numerical only: L10 sec. 6.2, delta_check.py, depth 12". That is wrong for
the P side. (G2c-side)(1a)(1b)(2) for the P-side hexagons is L11 Theorem P / sec. 2.5, proved at every depth; L10 6.2
is the older numerical check. It should cite L11 NOTES 2.5 and say "computer-assisted, exact".

What is true: there is no checked *toy* instance. The similar-triangle tree fails `hstruct` for τ-hexagons, and I did
not try to build a τ-contact polygon instance. Its closed-meet condition would need the triangle version of L11
(Theorem P, interior-disjointness only) plus an argument for triangles sharing a contact. The real configuration is
the witness, at the trust level of L11.

Y side and walls: `cover_limit_tau` is P side only. The Y side would use L11 3.7 (interior-disjointness certified)
with the fill-level (1a)/(1b) via (II) (3.8) and (2) via 4.2, which is a slightly different certificate chain.
STATUS lists it as not done.

### 14.2 Priority 2: `g3_ball` constants: correct, and nothing is dropped

All bounds are Lean theorems with exact rationals; I checked how they compose against NOTES:
* `contact_close`: |z_ab - S(a)| ≤ (29/20)(dX + dY) for 1 < t ≤ 43/25. τ ∈ (1.7148059167, 1.7148059168) by `tau_mem`
  (the cubic, `norm_num`), so τ < 43/25 = 1.72. This is NOTES 7.4 (G3)'s per-node contact bound. NOTES' "contacts
  within 2.17 (dX + dY) of S(a)" is for subtree contacts; Lean splits it as 29/20 (own S) + 17/24 (own S within the
  root's seam rectangle) = 2.158 ≤ 2.17.
* `seamRect_close`: seam points of the node are within (17/24)(dX + dY) of S(a), since 17/24 ≥ 1/√2 and S = ((X+Y)/2,
  (X-Y)/2) with X, Y in their increment boxes.
* `hex_close` + `hexP_norm_le`: the hexagon z + s H(r) lies within |z_mb - z_am| of z. All six vertices of H(r) have
  norm ≤ |hexP 4 - hexP 2| (proved). That is N 8.1's "hexagons within diam(T) of their z_ab", with a triangle side in
  place of diam(T).
* `side_close`: |z_mb - z_am| ≤ (259/120)(dX + dY). Proof: z_am is the left child's contact, within (29/20)(dX_L + dY_L)
  of S(a); z_mb is the right child's contact, within (29/20)(dX_R + dY_R) of S(m); |S(m) - S(a)| ≤ (17/24)(dX + dY);
  and dX_L + dX_R = dX, dY_L + dY_R = dY (`sX`, `1 - sX`). So (29/20 + 17/24)(dX + dY) = (174 + 85)/120 = 259/120.
  NOTES 8.2's 4.34 = 2 × 2.17 bounds each contact by the parent's full increments, which counts dX + dY twice. Lean's
  use of the children's split increments is legitimate.
* `g3_ball`: a descendant's hexagon point w satisfies |w - S(σ)| ≤ |w - z_d| + |z_d - S_d| + |S_d - S(σ)|
  ≤ (259/120 + 29/20)(dX_d + dY_d) + (17/24)(dX_σ + dY_σ) ≤ (259 + 174 + 85)/120 (dX_σ + dY_σ) = 259/60. This uses
  dX_d + dY_d ≤ dX_σ + dY_σ (`node_valid_sub`).

NOTES' 6.51 = 2.17 + 4.34; the exact route gives 4.32. **Right; nothing dropped**: both the fills (via hexagons) and the
seam piece (17/24 < 259/60) are covered, which is what N 8.2's "G(a, b) lies in the disc" needs.

### 14.3 Priority 3: `hstruct` (A.5): faithful, and correctly an input

`hstruct : ∀ σ, J G σ ⊆ (⋃ q, hex (gNode τ (σ.reverse ++ q) root)) ∪ seamRect (gNode τ σ.reverse root)`.
* Faithful to N 7.4 (i)-(iii). J_σ = Γ_a^(b) ∪ Γ_b^(a) ∪ S([a_σ, b_σ]).
  - Γ_a^(b)'s fills fill(a, d_{j+1}, d_j) with d₁ = b, d₂ = m, ... are σ's own fill (q = []), then the left child's
    ([a, m]), then the left-left child's, and so on: all in σ's subtree. Likewise Γ_b^(a).
  - The fills lie in their hexagons (A.3), and each hexagon is z + cΛ_P H(r) at the node's positional data (L10 Thms
    2 and 5, now Lean: `contact_triangle_tau`, `children_contacts`).
  - The closure points S(a_σ), S(b_σ) and the seam piece lie in the seam rectangle by monotonicity of X and Y
    (Theorem 1).
  - The positional data of the real node is `gNode τ` of the root's (N 1.1 mediant rule; `tri_gNode` links it to
    `sbNode`).
* Correctly labelled an input. `G σ` is an abstract plane graph, so the link between its edges and the real fills
  cannot be a Lean theorem without formalising the fills. It is weaker than "J_σ ⊆ subtree fills ∪ seam piece"
  (hexagons and the rectangle are larger), so not stronger than the hand facts. The "=" in the ledger row (it splits
  (G3) into its two ingredients) is fair.

### 14.4 Priority 5: re-proved L8 pieces: identical by name

`L33.Contact` (Contact.lean) has 45 declarations. Each is present in lines/L8/SandpileL8/Algebra.lean or Contact.lean
under the same name, with an identical statement (text up to `:=`, whitespace-normalised; my comparison script found
45 same, 0 different, 0 missing). That includes `tau`, `tau_mem`, `zPx`, `zPy`, `cT`, `lamP`, the `E_*` identities and
`contact_triangle_tau`. Seam.lean was checked in sec. 11.1 (8/8).

### 14.5 Priority 4: `hfillD_cusp_cone` (parent-cusp): faithful; witness valid

* Statement (FillDCusp.lean:466-), N 11.4 l. 947-958:
  - tangents at z_am: A1 = E6 along -(kA vm) (m smooth, A1 on -ρ_m); α₁(a) = E0 along va (ρ_a); α₂(a) = E1 along
    kc va (same ray, a has a cusp); A3 = c₈ along k₈ vm (ρ_m);
  - `sE`, `s₂`: near z_am, E0 is on ρ_m's side of l_a and E1 on the other (the local A.4, N l. 949-951);
  - `hF`, `hK`: the fill lies in its corner cone (`hexY_cone_am`, either orientation via `hor`).
* The route (as in sec. 12, valid in every pattern): E1 lies outside D (`relint_E1_outside_D`). D's corner at z_am has
  the rays ρ_a (E0) and -ρ_m (A1). E1 hugs ρ_a from the side opposite ρ_m, i.e. inside the convex sector (-ρ_m, ρ_a),
  so that sector is outside D and the reflex sector is inside D (`corner_cusp`, cusp windows). The fill corner
  (ρ_a, ρ_m) lies in the reflex sector, so `hfillD`.
* N's cyclic order: ρ_a; fill sector; ρ_m; m's patch half-plane; -ρ_m (A1); chain-fill sector = int J_am; back to ρ_a.
  The Lean picture is the same: the small sector is int J_am plus nothing else, and it is outside D. **Faithful.**
  This closes the last pattern of `hfillD`, given A.4 (ours) and A.2/A.3.
* Witness (STATUS l. 541-559), checked exactly (analysis/referee_31/witness_check_sec14.py; parabolas x ± x²i as
  inscribed polylines):
  - all `PlaneGraph` conditions, hA1, hA2, hfillA;
  - tangent data (E0 and E1 along 1; A1 along -i; A3 along i);
  - sE/s₂ within 1/2 of 0;
  - the fill lies in the closed first quadrant;
  - the conclusions: (1/2, 1) is in inside F ∩ inside D; E1 is outside D; the reflex direction and the fill corner
    near 0 are inside D.

  **Valid.**

### 14.6 Summary

| item | verdict |
|---|---|
| 1. `cover_limit_tau` joint satisfiability | the real P-side τ configuration is a witness given A.1-A.3, A.5, L11 sec. 2.5 [proved, computer-assisted], L10 Thms 1-2 and the 9.2 hand step; STATUS's "(G2) numerical only (L10 6.2)" is wrong for the P side and should cite L11 2.5 |
| 2. `g3_ball` constants | correct: 259/60 = 259/120 + 29/20 + 17/24; the improvement over 6.51 comes from using the children's split increments, nothing dropped; τ ≤ 43/25 holds |
| 3. `hstruct` (A.5) | faithful to N 7.4 (i)-(iii) with A.3; correctly an input; not stronger than the hand facts |
| 4. `hfillD_cusp_cone` | faithful to N 11.4 l. 947-958; witness valid (exact) |
| 5. re-proved L8 pieces | identical by name (Contact 45/45, Seam 8/8) |

## 15. L33 279f6e4: Lemma G Step 3 (A.7, A.8, CornerBall), walls, Y side and chains, STATUS edits

Head 279f6e4 (claude/line-L33-topology), five commits on c83abe7: 5e3f75a, bb30be6, b153580, 0e83be7, 279f6e4.

**Build.** Local from-source build at 279f6e4 (same toolchain and Mathlib/TauCeti pins as before): `lake build` passed
(10971 jobs), and `AxiomCheck.lean` prints 160 lines, all `[propext, Classical.choice, Quot.sound]`. This includes
`Corner.*`, `Wall.g3_ball_wall`, `G3.g3_ball_Y` and `G3.Frame.concat_arc_chain`
(analysis/referee_31/l33_279f6e4_build.log, l33_279f6e4_axioms.txt). When I checked, CI run 49361802121 was still
`in_progress`, so CI is **unconfirmed**. The verdicts below rest on the local build only.

Scripts (each has a fixed expected last line):
* analysis/referee_31/witness_check_sec15.py: 30 PASS (corrected in sec. 16; the log has 30 PASS lines plus the summary line), then `ALL SEC15 CHECKS PASS`.
* analysis/referee_31/compare_l8.py: `ALL SAME-NAME STATEMENTS IDENTICAL`.
* analysis/referee_31/Sec15Checks.lean: compiles with no errors, and its three `#print axioms` lines show only the
  standard axioms (Sec15Checks.out).

### 15.1 Priority 1: inputs A.7 (scaling) and A.8 (structural)

STATUS l. 694-703. Lean consumers: CornerBall.lean:66 `hYball_of_scaling` (`hwpt`, `hDw`, `hspt`, `hdXY`,
`hstruct`) and :89 `hPball_of_scaling`.

**Indexing first.** lemmaG's step `k` is the region `R_{-k}`. Check: `(GY 0).EU {0..5} = G₀.EU {0, 8, 9, 10}`
(LemmaG.lean:131), which is `C_Y` after `Y_0` is cut off. Its boundary is the top wall `[0, w_{-k}]`, the two chains of
`Y_{-k}` toward `-k-1`, and the seam from `S(-k)` to the corner (N 11.3 Step 2, "Given R_{n+1}, bounded by ...").
Those chains lie in the hexagons of the unit interval **[-k-1, -k]**. So the real roots are:
* seam: `sr k = (Xa, Ya, r, dX, dY) = (X(-k-1), Y(-k-1), 1, X(-k) - X(-k-1), Y(-k) - Y(-k-1))`;
* top wall: `wr k = (1, 1, w_{-k-1}, w_{-k})`;
* left wall: `(1, 1, v_{-k-1}, v_{-k})`.

**(a) True with the cited sources, with `C₀ = 1` and `ℓ = λ`.** Closed forms (l10core.py:3, N 11.1 (E1), N 3.1, N 6.6):
`X(-k) = X0 λ^k`, `Y(-k) = Y0 μ^k`, `w_n = (τX(n) - Y(n)/τ)/2`, `v_n = (τX(n) + Y(n)/τ)/2`. Each quantity in A.7 is
`aλ^k + bμ^k` with `a, b ≥ 0` (or the square root of a sum of squares of such terms). Since `0 < μ < λ < 1`, each is
`≤ (a + b) λ^k`. witness_check_sec15.py A0-A9 certifies `a + b ≤ 1` for all nine items. It uses exact rational
arithmetic on a `2^-60`-refined subinterval of Lean's `tau_mem` enclosure.

| item | constant `a + b` (float) |
|---|---|
| wall point `w_{-k-1}` | 0.3071 |
| `Dw_k` | 0.2836 |
| `\|S(sr k)\|` (squared) | 0.0657 |
| `dX + dY` | 0.5868 |
| top-wall segment `[0, w_{-k}]` | 0.5907 |
| seam to `S(-k)` (squared) | 0.2857 |
| left-wall point `v_{-k-1}` | 0.3232 |
| `Dv_k` | 0.3582 |
| left-wall segment `[0, v_{-k}]` | 0.6814 |

Cross-checks: `w_0` encloses 1/2 (E1), and `v_0 = 0.681397`, `v_{-1} = 0.323177` match N 3.1's printed L6 touches.
`Valid (wr k)` (`w_{-k-1} < w_{-k}`) holds by A6 of the script (N 6.6).

Two wording nits in A.7 (STATUS l. 694-699). Neither changes the truth of the statement.
* "the depth-`k` unit interval (`n = -k`)" with "`|S(n) - O|`" and "`|(w_n, 0) - O|`" points at the interval's
  right end. Lean's `hspt` / `hwpt` are at the root's left end, `S(sr k) = S(-k-1)` and `(w_{-k-1}, 0)`. Both
  versions hold. STATUS should name the interval `[-k-1, -k]` and the left endpoint.
* "`Y ≤ Y0 μ^{k-1}`" quotes E3's bound on `[n, n+1]`. The exact value is `Y(-k) = Y0 μ^k`, and only `μ < λ` is used.

The seam part of A.8's small ball ("its seam from the corner") needs `|S(c)| ≤ |S(-k)|` for `c ≤ -k`. That is
`|S|² = (X² + Y²)/2` together with the monotonicity of X and Y (L10 Theorem 1). A.8 should cite Theorem 1 for it.

**(b) No stronger than the hand proof.** N 11.3 Step 3 (l. 917-920) says: "R_n lies in the disc of radius C lam^{-n}
about the corner: its boundary is the wall segment [0, w_n] plus chains of Y_n of size O(lam^{-n}) (G3 and B1 scale
with the unit interval's increments, lam^{-n} X0 and mu^{-n} Y0)." A.7 is the scaling clause, made explicit. A.8 is
the boundary description: chains in their family's hexagons (A.3 + A.6), with closure points `S(-k)`, `(w_{-k}, 0)`
and the root contact `z_{-k-1,-k}`, which is hexagon vertex 0. Both are equal to the hand facts, not stronger.

One gap in A.8's citation. "A.6 for the chains" covers only seam chains: A.6 is stated through
`Frame.concat_arc_chain`, and `Frame` is built on the seam tree `St`. A.8 also needs the wall chains `Γ^W` to lie in
the hexagons `whex` of the wall tree. That is the same fact (LPS 7.1 for the wall family, with N 3.1 (c)), but it
should be named, either as A.6 for the wall family or inside A.8.

**(c) The real configuration is a witness.** Take:
* `O = G₀.v 0` (the corner), `ℓ = λ`, `C₀ = 1`;
* `wr`, `sr` as above;
* `R k = (GY k).EU {0..5}` (resp. `GP`).

Then A.7 gives `hwpt`, `hDw`, `hspt`, `hdXY`, and A.8 gives `hstruct`. `hYball_of_scaling` returns
`R k ⊆ closedBall O ((1 + 259/60) λ^k)` and the limit `→ 0`. These are exactly lemmaG's `hYball` and `hεY`
(LemmaG.lean:137, 139), with `εY k = (1 + 259/60) λ^k`. The P side is the same. **No mismatch.**

L33's correction (hYball bounds the curve) checks out. lemmaG's `hYball` bounds `(GY k).EU {0..5}`, which is the
curve. `side` passes it straight to `nested_cover`, and the step from the region to the curve happens inside that
call: Nested.lean:17-20 `filledHull_subset_closedBall` proves
`filledHull K ⊆ closedConvexHull K ⊆ closedBall O ε`, and nested_cover uses it at Nested.lean:47. No extra
`filledHull` hypothesis is needed, and none is hidden.

**Verdict: A.7, A.8 FAITHFUL, correctly labelled as inputs, true on the real configuration (`C₀ = 1`).** Fix the
wording of the indexing and cite Theorem 1 and A.6 for the wall family.

### 15.2 Priority 2: CornerBall.lean

* `ball_of_scaling` (CornerBall.lean:32):
  - wall points satisfy `‖p - O‖ ≤ (99/35) D + ‖a - O‖ ≤ (1 + 99/35) C₀ℓ^k`;
  - seam points satisfy `≤ (1 + 259/60) C₀ℓ^k`;
  - `1 + 99/35 = 134/35 ≤ 319/60` (script B4), so the single radius `(1 + 259/60) C₀ ℓ^k` covers both.
  - The limit is `tendsto_pow_atTop_nhds_zero_of_lt_one` scaled by a constant, with hypotheses `0 ≤ ℓ < 1`, which hold
    for `ℓ = λ`. Correct.
* `hYball_of_scaling` (:66) uses the top wall `whex (wNode q (wr k))` with `g3_ball_wall (hw k) []`, and the seam
  `hexY (gNode tau q (sr k))` with `g3_ball_Y`. These are the right families: the Y side borders the top wall, N 11.3
  Step 1.
* `hPball_of_scaling` (:89), the left wall as `swapH '' whex`:
  - `swapH` is `x + iy ↦ y + ix` (Placement.lean:112; `swapH_re = im`, `swapH_im = re`): a reflection in the diagonal,
    with no sign change.
  - The image of the top-wall box `(w_c, w_c') × [Dw/3, Dw]` in (ξ, η) is `[Dv/3, Dv] × (v_c, v_c')`, which is N 11.1
    (B1)'s mirror "(0, Dv] x (v_c, v_c') in (xi, eta)".
  - The centre `swapH (w_a, 0) = (0, v_a)` is the left-wall touch.
  - The rays match N 11.1 (B4): "left-wall hexagon ... z + (Dv/6) swap(H(1))", and `swap(z + sH) = swap z + s swap H`.
  - The isometry step `swap_ball` (:81) uses `isometry_swapH`.
  - **No orientation or sign slip.**
* Satisfiable: Sec15Checks.lean `R31.toyY`, `R31.toyP` instantiate both wrappers with STATUS's toy witness
  (`O = 0`, `ℓ = 1/2`, `C₀ = 2`, `R k = {0}`, wall node `(1, 1, 0, ℓ^k)`, seam node `(0, 0, 1, ℓ^k/2, ℓ^k/2)`). Both
  compile with standard axioms. The real instance is 15.1 (c).

**Verdict: FAITHFUL; radius correct and → 0; left wall correct.**

### 15.3 Priority 3: walls (0e83be7)

* **Re-proof of L8 Wall.lean:** `Wp`, `wall_form`, `xiStar`, `wall_contact`, `wall_child`, `wall_triangle`,
  `wall_branch`. All 7 L8 declarations are present with identical statements (compare_l8.py: same 7, different 0,
  L8-only none).
* **Wall tree:**
  - `wStep` (WallG3.lean:150) gives `false ↦ (k_a, k_a + k_b, w_a, w_m)` and `true ↦ (k_a + k_b, k_b, w_m, w_b)`.
  - `WSt.wm = w_a + (2 + r)/(3(1 + r)) Dw` with `r = k_b/k_a`, which is N 3.1 (b) `sW(r)`. `wall_child` proves this
    from the contact equations.
  - Contraction: `frac_bounds` gives `sW ∈ [1/3, 2/3]`, so `wNode_Dw_le` gives `Dw ≤ (2/3)^d Dw₀`. That is N 3.1 (d),
    "contract by max(sW, 1 - sW) < 2/3".
  - `children_wz` (:253) proves that the children's contacts are vertices 2 and 4 of `wz + Dw/(3(1+r)) hexP r`. So the
    wall frame is the seam frame's `T(r)`, not mirrored.
  - `whex` is N 11.1 (B1)'s `Z = z_ab + Dw/(3(1+r)) H(r)`. Script D1 checks exactly in `r` that its six vertices lie
    in `(w_a, w_b) × [Dw/3, Dw]`, which is (B1).
* **99/35:** `(99/35)² = 9801/1225 > 8 = (2√2)²`, with slack exactly `1/1225` (script B1, B3). In the box lemma,
  `wbox_close` (:231) proves `‖p - q‖ ≤ (99/70) Dw` through `norm_le_of_sq`, from
  `‖p - q‖² ≤ 2 Dw² ≤ (9801/4900) Dw²`. That is the right direction (an upper bound on a norm by a constant
  `≥ √2`), and Lean checks it, so a wrong direction could not compile. `g3_ball_wall` (:286) adds two such bounds:
  `(99/70)(Dw' + Dw) ≤ (99/35) Dw`. It is used only as an upper radius (CornerBall). **Valid, used in the right
  direction.**
* `g3_ball_wall` is faithful to N 8.2 l. 638-640, "the subtree hexagons lie within 2 sqrt2 Dw = 2.83 Dw of (w_a, 0)".
* **Finding W1 (bookkeeping, not a mathematical gap).** STATUS says "the walls: **done**". But the wall (G3) bound is
  composed into only one consumer, the corner balls. Two other consumers have no Lean lemma:
  - the wall-gap tiling: Lemma T (iv) for `G_W(n, n+1)`, i.e. a `cover_limit` with `ε d = (99/35)(2/3)^d Dw₀`;
  - the wall chains `Γ^W`: `concat_arc`'s `hdiam`, `hp`, the analogue of `Frame.chain_diam` / `chain_contacts`.

  `Frame` is built on the seam `St`, and `WSt` is not a `Frame`, so the seam lemmas do not cover the walls (`git grep`
  finds no `cover_limit` or `chain_*` use of `WSt`). Both are short from `wNode_Dw_le`, `whex_close` and `wz_mem`:
  `wz = (ξ*, Dw)` with `ξ* ∈ [w_a, w_b]`, and `Dw → 0` along a chain toward a touch. Until then, the ledger rows for
  wall chains and wall gaps should read "input (G3, wall)" or "not composed", not "done".

**Verdict: FAITHFUL (re-proof identical, tree and constant correct); STATUS overstates the walls (W1).**

### 15.4 Priority 4: Y side and chains (bb30be6)

* **ContactY versus L8:** 27 declarations in L33, 27 in L8, all same name and identical statement (compare_l8.py),
  as in 14.4.
* **Frame refactor, P side:**
  - Every declaration name of the c83abe7 G3.lean is still present at 279f6e4, with an identical statement (34 same,
    0 different, none missing). That includes `hex`, `scale`, `children_contacts`, `hexP_norm_le`, `hex_close`,
    `side_close`, `g3_ball`, `cover_limit_tau`.
  - `hex`'s body changed text (`frameP.hexF s`), but Sec15Checks `R31.hex_unchanged` proves by `rfl` that it equals
    the c83abe7 definition `convexHull ℝ (range fun i => z tau s + (scale s : ℂ) * hexP s.r i)`.
  - **No P-side statement changed meaning.**
* **Y frame:** `frameY = ⟨zY tau, c Λ_Y, swapC ∘ hexP⟩`, i.e. N 11.1 (B4)'s "Seam-Y hexagon: z + c Lam_Y swap(H(1))"
  for general `r`, with `Λ_Y` of either sign. `frameY_good` is proved:
  - `contact_close_Y` with `29/20`;
  - the children identities from `contact_triangle_Y_tau`;
  - the vertex bound for `swapC ∘ hexP`.

  So `g3_ball_Y` has no hypothesis beyond `Valid root`. It is faithful.
* **Chain lemmas** `Frame.chain_diam` (G3.lean:492), `chain_contacts` (:521), `concat_arc_chain` (:555):
  - The bounds `2 · (259/120) κ^n (dX₀ + dY₀)` and `(29/20 + 17/24) κ^n (dX₀ + dY₀)` follow from `hex_subset_ball`,
    `node_sum_le` and `kap_pow_le`, using `n ≤ depth`.
  - The constant seam endpoint is right: `gStep … false` keeps `(Xa, Ya)`, and `true` keeps `(Xa + dX, Ya + dY)`.
  - `concat_arc_chain` passes `hinj`, `hcons`, `hfar`, `hqγ` through unchanged to `concat_arc` (C1, audited in
    sec. 1-6).
  - **Faithful.**
* **A.6** (STATUS l. 686-692) matches N 7.4 (i): "`d_1 = y`, `d_{j+1} = x ⊕ d_j`; `α_j` is the arc of fill`(x, d_j, ·)`
  between `z_{x d_j}` and `z_{x d_{j+1}}`".
  - The node `[x, d_j]` has `z_{x d_j}` as vertex 0 and its child contact `z_{x d_{j+1}}` as vertex 2 or 4.
  - So the `n`-th arc lies in the `n`-th node's hexagon (LPS 7.1), at depth `≥ n`, with junctions at those contacts.
  - Correctly an input: the Lean arcs are abstract.
  - Caveat: as stated, A.6 is only for seam chains. See 15.1 and W1 for the wall chains.
* **Satisfiable:**
  - The real configuration is the witness. `hinj`, `hcons` and `hfar` are Lemma T (i) (group B), and `hhex` is A.6.
  - Supporting evidence (script C1-C6): the polyline through the P-side chain contacts toward the left end of a unit
    interval. It is exact, but at the rational proxy `t = 12/7`, since Lean's `Frame` fixes `t = τ`.
  - The segments are triangle sides, so `hhex` holds by `children_contacts`.
  - Checked to depth 40: consecutive segments are not collinear, segments two or more apart are disjoint, `q` is on
    no segment, and `|z_n - q|` is strictly decreasing.
  - This is not an instance at `τ` and not a proof for all `n`. I report it as evidence only.

**Verdict: FAITHFUL; Frame refactor meaning-preserving; ContactY identical; A.6 faithful for seam chains.**

### 15.5 Priority 5: STATUS edits (5e3f75a, b153580)

* **(B1) wording** (STATUS l. 883-886):
  - "(B1) is exact algebra (L10 11.1, [proved])": correct. Script D1 re-derives it from `hexP` exactly.
  - "Lean has the equivalent containment (`wall_triangle` plus the box `[w_a, w_b] × [0, Dw]`)": **not accurate.**
    Lean has the contacts in the box (`wz_mem`, `child_wz_mem`) and the hexagon within `(99/70) Dw` of its contact
    (`whex_close`). That suffices for the ball bound, but it does not imply the hexagon lies in the open strip
    `w_a < ξ < w_b`.
  - (B1)'s strip form is what `StepHyps.strip` needs (STATUS l. 368, 713), and there it is still an input.
  - Suggested wording: "Lean proves the weaker ball form; (B1)'s strip form stays an input for `strip`."
  - "The lemmaG_checks.py line ... is a numerical confirmation, not a proof step": correct.
* **"(G2) rests on L11's certified result":** correct, and consistent with 14.1.
  - P side: L11 NOTES 2.5 is marked "[proved]".
  - Y side: L11 NOTES 3.7 is "[certified: interior-disjointness ...]", with fill-level (1a)/(1b) via 3.8 and (2) via
    4.2.
  - STATUS cites 3.7 for the Y side. It should also cite 3.8 and 4.2, which carry the fill-level and placement items.
    Minor.
* **The open "hfillD angle check in the triangle instance":** a **bookkeeping note, not a gap.**
  - It concerned a toy joint witness for `cover_limit_tau`: fills replaced by contact triangles. The triangle sides do
    not leave `z_am` along the apex rays, so `hfillD_cone_*`'s tangent hypotheses fail for that instance only.
  - The real configuration is the witness (14.1, where `hfillD` comes from `hfillD_cone_P`), so the theorem's
    satisfiability does not depend on the toy.
  - b153580 replaced the paragraph accordingly. At 279f6e4 only the one-sentence remark at l. 832 remains, and it is
    accurate.
  - The angle check would matter only if someone wanted a checked toy instance. Nothing in the proof chain needs it.

### 15.6 Summary

| item | verdict |
|---|---|
| 1. A.7, A.8 | faithful to N 11.3 Step 3 and 11.1 (E1)/(E3), 3.1, 6.6; correctly inputs; true on the real configuration with `C₀ = 1`, `ℓ = λ` (exact); the real configuration is a witness for `hYball`/`hPball`/`hε*` with `ε k = (1 + 259/60) λ^k`; the region containment is inside `nested_cover` (Nested.lean:17-20), no extra step. Nits: index the interval as `[-k-1, -k]` with left-end centres; cite Theorem 1 for the seam part; A.6 must also cover wall chains |
| 2. CornerBall | faithful; radius `(1 + 259/60) C₀ ℓ^k` dominates the wall part (`1 + 99/35`) and → 0; left wall = `swapH` image, no sign slip; toy instances compile (Sec15Checks) |
| 3. walls | L8 Wall.lean re-proof identical (7/7); tree, `sW`, `T(r)` frame correct; `99/35 > 2√2` (9801 > 9800) and used as an upper radius, enforced by Lean; W1: the wall-gap `cover_limit` and the wall-chain `hdiam`/`hp` are not composed, so "walls: done" overstates |
| 4. Y side, chains | ContactY identical (27/27); Frame refactor meaning-preserving (34/34 same statements, `hex` equal by `rfl`); `g3_ball_Y` faithful; chain lemmas faithful; A.6 faithful (seam chains); satisfiable via the real configuration, proxy polyline evidence only |
| 5. STATUS | "(B1) ... equivalent containment" inaccurate (Lean has the weaker ball form; the strip stays an input); "(G2) rests on L11's certified result" correct (add L11 3.8, 4.2 for the Y side); the open angle check is a bookkeeping note about a toy instance, already superseded |
| build | local 279f6e4 build green, 160/160 standard axioms; CI 49361802121 in progress at writing, unconfirmed |

## 16. L33 7e9a7c1: wall consumers, wall inputs, STATUS fixes

Head 7e9a7c1 is one commit on 279f6e4 (merged at 3e0e5da; its CI run 49361802121 passed, per the orchestrator). It
changes WallG3.lean (+101 lines), STATUS.md, AxiomCheck.lean and axioms.txt.

**Build.** I rebuilt 7e9a7c1 locally from source: `lake build` passed (10971 jobs). `AxiomCheck.lean` prints 164
lines, all `[propext, Classical.choice, Quot.sound]`, including the four new wall theorems at lines 161-164
(analysis/referee_31/l33_7e9a7c1_build.log, l33_7e9a7c1_axioms.txt). CI is **unconfirmed** until the orchestrator
reports it.

Script: analysis/referee_31/witness_check_sec16.py. Expected output: 16 PASS lines, then `ALL SEC16 CHECKS PASS`.

Count correction for sec. 15: witness_check_sec15.log has 30 PASS lines, not 31, plus the summary line. Nothing
depends on the count.

### 16.1 Wall consumers (WallG3.lean:311-409)

**Contraction (2/3)^d: proved, and the right constant.**
* `wNode_Dw_le` (WallG3.lean:199) is a theorem with no hypothesis beyond `Valid`.
  - It rests on `frac_bounds`, `sW(r) = (2+r)/(3(1+r)) ∈ [1/3, 2/3]` for `r ≥ 0`, and on `wStep_valid`: each child's
    `Dw` is `sW·Dw` or `(1 - sW)·Dw`.
  - This is N 3.1 (b), (d): "sW(r) = (2 + r)/(3(1 + r)) in (1/3, 2/3)"; "Touch increments contract by max(sW, 1 - sW)
    < 2/3 per level".
* Script A1-A4: the two bounds are linear identities in `r`, and the exact wall tree satisfies `Dw ≤ (2/3)^d Dw₀` at
  every node to depth 10.
* `2/3` is the best uniform constant: `sW(1/1000) > 0.666`, and `sW → 2/3` as `r → 0` along a chain (N 3.1 (e)). No
  smaller ratio is available, and none is claimed.

**`cover_limit_wall` (:320).** It is `LemmaTIter.cover_limit` with:
* centres `c σ = wA (wNode σ.reverse root)` and `ε d = (99/35)(2/3)^d Dw₀`;
* `hball` from `g3_ball_wall` plus `wNode_Dw_le`, with `σ.reverse.length = σ.length`.

`cover_limit` (LemmaTIter.lean:167) asks for exactly a per-depth radius `ε σ.length → 0`, which this supplies.
Faithful to N 11.3 ("Inside each gap, Lemma T (sec. 7.4/9.2) gives the tiling") and N 3.2 ("the same structure as
sec. 2.4; the wall is a straight 'seam'"). The wall segment `wseg` takes the role of the seam rectangle. `hseam` (the
gap curve meets the root's edges 2, 3) is unchanged from the seam version: in the wall picture, edges 2, 3 are the
root's wall segment.

**`wall_chain_diam` (:345), `wall_chain_contacts` (:369), `wall_concat_arc_chain` (:397).**
* `hdiam`: `whex ⊆ closedBall (wz) ((99/70) Dw)` (`whex_close`), so `diam ≤ 2·(99/70)(2/3)^n Dw₀` once
  `n ≤ depth`.
* `hp`: `q = wA` or `wB` of the node lies in `wbox` (`wA_mem`, or the explicit corner `(w_b, 0)`). So does `wz`
  (`wz_mem`). Then `wbox_close` gives `|wz - q| ≤ (99/70)(2/3)^n Dw₀`.
* The constant endpoint is right: `wStep … true` keeps `w_b`, and `false` keeps `w_a`.
* `concat_arc` receives `hinj`, `hcons`, `hfar`, `hqγ` unchanged.
* Faithful to N 11.3 Step 2, "Simplicity: ... the same proof for wall chains, using (G2c-side) of the wall family and
  the box bound (B1) for diameters, which go to 0 at the touch". Lean uses the box for the contacts and the ball
  form for the hexagons, which is enough here. The (B1) strip form is not needed.

**Verdict: FAITHFUL; (2/3)^d is proved (not assumed) and sharp as a uniform constant.**

### 16.2 The wall `hstruct` (A.5's wall analogue)

Statement (`cover_limit_wall`):
`J G σ ⊆ (⋃ q, whex (wNode (σ.reverse ++ q) root)) ∪ wseg (wNode σ.reverse root)`.

* **Faithful.** The edges of a wall-gap graph are fill arcs of subtree wall nodes, chains of such arcs, and wall
  pieces `[w_a, w_b] × {0}`. A chain's closure adds only touches `(w_x, 0)` with `x` in the node's interval, which are
  in `wseg`. Fills lie in their `whex` by A.3 (LPS 7.1 for the wall family, with L10 Theorem 5 in the wall frame).
  This is A.5's argument with the seam rectangle replaced by the wall segment, and the wall segment is exactly the
  wall gap's "seam" (N 3.2).
* **Labelled as an input:** yes ("Input `hstruct` (wall analogue of A.5)", STATUS wall-consumers section). It cites
  N 11.3 / L10 3.1 and A.3. Correct: the graphs are abstract in Lean.
* **Satisfiable on the real configuration:**
  - The real wall gaps (`G_W(n, n+1)` and their subgaps) satisfy it given A.3.
  - The other hypotheses (`NodeHyps`, `hL`, `hR`, `hseam`) are those of `cover_limit_tau` with the wall family's
    (G2c-side) in group B. For the walls, that is L11's (alpha)/(beta3) wall items together with L10 Theorem 3's
    branch selection.
  - I did not re-audit the wall side's `NodeHyps` sources beyond the ledger rows already reviewed in secs. 8-13. So
    the joint satisfiability is "on the same terms as the seam version", as STATUS says, not separately checked.

**Verdict: FAITHFUL, correctly an input, satisfiable on the real configuration given A.3 and the wall (G2c-side).**

### 16.3 A.6 extended to wall chains

STATUS A.6 adds: "the `n`-th arc of a wall chain lies in the wall hexagon `whex` of the `n`-th wall node, and the
junctions are those nodes' wall contacts `wz`, with constant wall endpoint `(w, 0)`".

* **Faithful.** `Γ^W_{Y_n}(n ± 1)` is the chain of `Y_n` in the wall family on the wall Farey tree (N 11 notation,
  N 3.1). As in N 7.4 (i), its `j`-th arc is a fill arc of the node `[d_j, n]` (or `[n, d_j]`) between that node's
  contact (vertex 0) and its child's contact. By `children_wz`, the child's contact is vertex 2 or 4 of
  `wz + wsc·H(r)`. The depth is `≥ j`, and the touch `(w_n, 0)` is the constant endpoint.
* **Correctly an input:** yes. A.8 now inherits it ("A.3 and A.6 for the chains"), which closes my sec. 15.1 citation
  point.
* **Satisfiable.** The wall tree is τ-free and rational, so I checked the real wall tree exactly (script B1-B6). For
  both chains of the unit wall node `(1, 1, 0, 1)` (toward `w_b` with nodes `true^n`, and toward `w_a` with nodes
  `false^n`), with arcs taken as segments between consecutive contacts:
  - each segment lies in its node's `whex`: the child contact is vertex 4 (resp. 2), exactly;
  - `hq` holds;
  - `hcons` and `hfar` hold to depth 40;
  - `q` lies on no segment;
  - the `hp` bound `|wz_n - q| ≤ (99/70)(2/3)^n Dw₀` holds.

  The polyline is not the real fill arc, and depth 40 is not all `n`. This is evidence of joint satisfiability, not a
  Lean instance.

**One remaining point (minor, bookkeeping).** The new consumers are stated in the top-wall frame. The left wall
(`G^L` gaps, `P_n`'s wall chains) needs the `swapH` transport:
* For the gaps, `LemmaTIter.cover_limit` with centres `swapH (wA …)` and `swap_ball` (CornerBall.lean:81) gives it
  directly. It is a one-line corollary, but it is not in Lean.
* For the chains, apply `wall_concat_arc_chain` to `swapH ∘ γ` and map back (`swapH` is a homeomorphism, so
  injectivity, range and closure transfer).

STATUS l. 880-881 says the left wall's bound is "the same statement in swapped coordinates (not written separately)".
That is accurate for the bound. It should also say it for the two new consumers. This is not a mathematical gap.

### 16.4 STATUS spot-check (7e9a7c1)

| sec. 15 item | 7e9a7c1 text | status |
|---|---|---|
| A.7 indexing | "Lemma G step `k` uses the unit interval `[-k-1, -k]`, and Lean's centres are its left ends (`S (sr k)`, `wA (wr k)`)"; `\|S(-k-1) - O\|`, `Dw_k = w_{-k} - w_{-k-1}`, `\|(w_{-k-1}, 0) - O\|`; "uses L10 Theorem 1" | fixed |
| A.6 for wall chains / A.8 citation | new wall-chain bullet under A.6; A.8 cites "A.3 and A.6 for the chains" | fixed |
| (B1) wording | "Lean has only the weaker ball form ... (B1)'s strip form ... is not proved in Lean. It remains an input, used through `LemmaG.StepHyps.strip`" | fixed |
| (G2) Y sources | "Y side: L11 3.7 interior-disjointness, 3.8 contact injectivity, 4.2 (2)" | fixed |
| removed item | the "earlier concern ... toy instance" sentence is gone; no "angle check" text remains (grep) | fixed |
| "walls: done" (W1) | now "the bound `g3_ball_wall` ... and its consumers: `cover_limit_wall`; `wall_chain_*`, `wall_concat_arc_chain`; `CornerBall`. Inputs: the wall `hstruct` ... and A.6 (wall chains)" | fixed |

### 16.5 Summary

| item | verdict |
|---|---|
| 1. wall consumers | faithful to N 11.3 / L10 3.1-3.2; `(2/3)^d` proved by `wNode_Dw_le` from `sW ∈ [1/3, 2/3]`, sharp as a uniform constant; radii and bounds correct |
| 2. wall `hstruct` | faithful (A.5 with `wseg` for the seam rectangle), correctly an input, satisfiable on the real configuration given A.3 and the wall (G2c-side) |
| 3. A.6 for wall chains | faithful to N 7.4 (i) on the wall tree, correctly an input; exact real-wall-tree polyline evidence to depth 40 |
| 4. STATUS | all sec. 15 items read as requested; remaining nit: say that the left-wall consumers are also the `swapH` transport |
| build | local 7e9a7c1 green, 164/164 standard axioms; CI unconfirmed |

## 17. L33 979ca23: Lambda, WallStrip, BoxPicture, CuspPattern, RayOrient, GraphArc, LeftWall

Head 979ca23 is seven commits on 7e9a7c1 (merged at 4967927; its CI run 49364649742 passed, per the orchestrator):
eff9ba2, 2b92fd8, ab4a6c3, e1fb35f, 188b877, c84a837, 979ca23.

**Build.** I rebuilt 979ca23 locally from source: `lake build` passed (10985 jobs). `AxiomCheck.lean` prints 194 lines,
all `[propext, Classical.choice, Quot.sound]` (analysis/referee_31/l33_979ca23_build.log, l33_979ca23_axioms.txt). CI
run 49368366081 is still in progress, so CI is **unconfirmed**.

New checks:
* witness_check_sec17.py: 7 PASS, then `ALL SEC17 CHECKS PASS`.
* Sec17Checks.lean: compiles, with standard axioms only (Sec17Checks.out).
* compare_l8.py, now with REF = 979ca23 and the Lambda pairs added: `ALL SAME-NAME STATEMENTS IDENTICAL`
  (compare_l8_sec17.log).
* Provenance: compare_l8.log (secs. 15-16) was made by the 2ccd128 version of analysis/referee_31/compare_l8.py.
  compare_l8_sec17.log is from the e2a5564 version, frozen as compare_l8_sec17.py. From now on each section gets its own script file
  (compare_l8_secNN.py).

### 17.1 Priority 1: NOTES.md sec. 5 design sketch: NOT REVIEWED (blocked)

My brief says: "Do not read L33's strategy notes beyond STATUS.md." When I tried to read lines/L33/NOTES.md, the
session's permission system refused it on that ground. I have not read NOTES.md sec. 5, and I have not worked around
the refusal. Lifting this needs the user (the brief's author), not a peer session.

What I can say without NOTES.md:
* **The cheap non-vacuity instance is sound at the level asked.** The closed contact triangle lies in the hexagon, and
  this follows from the children identities alone. Sec17Checks.lean proves it in Lean for all three frames:
  - P frame: `R31.tri_subset_hex`, `conv {z, z_am, z_mb} ⊆ hex s`;
  - Y frame: `tri_subset_hexY`;
  - walls: `tri_subset_whex`.

  The three contacts are vertices 0, 2, 4 of the hexagon: `hexP r 0 = 0`, plus `Frame.Good.left/right`
  (`children_contacts(_Y)`) or `children_wz`. Then `convexHull_min` applies. `R31.tri_closed` shows `T` is closed (a
  finite convex hull is compact), so "closed `T`" is `T`. So yes: closed `T ⊆ hex` comes from `children_contacts`, with
  no LPS input.
* **STATUS's discharge-plan tags** (STATUS.md, "Discharge plan") match the classes the orchestrator listed:
  - (c) per-fill LPS (A.1, A.2 external, A.3);
  - (b) pair and planarity facts on L11's certificates;
  - (a) seam facts (Theorem 1, (E3), A.7) after L8's closed form;
  - (d) the A.5/A.6/A.8 package and A.4.

  Whether the package's theorems follow from those smaller inputs, and whether any input there is stronger than the
  hand proof or circular, is exactly the content of NOTES sec. 5. **I give no verdict on it.**

### 17.2 Priority 2: Lambda.lean against L8

compare_l8.py:
* L33 Lambda.lean against L8 Lambda.lean: 13 same-name declarations, all identical (`Qf`, `Q_left`, `Q_right`, `Qs`,
  `Q_node`, `lam_ratio`, `X0c`, `rho0`, `rho0_eq`, `rho0_mem`, `unit_rho`, `pow_two_mul_ge`, `lamY_ne_zero`). None of
  L8's declarations is missing.
* The six extra declarations are identical to L8's:
  - `lam`, `mu`, `mu_mul`, `mu_eq_inv` against L8 Algebra.lean (4/4);
  - `lam_eq` against L8 SeamCurve.lean (1/1);
  - `lam_mem` against L8 Seam.lean (1/1).
* A full `diff` of the two Lambda files shows only:
  - the import and namespace;
  - the module docstring;
  - the six added constants;
  - `Kt_pos hr ht` → `Kt_pos ht` (twice);
  - `if_false` → `ite_false` and `if_true` → `ite_true` in two `simp only` calls.

  These are exactly the two changes L33 reported. Both are proof-internal. `Kt_pos` has the same text in L8
  SeamCurve.lean:27 and L33 Seam.lean:24 (`lemma Kt_pos : 0 < Kt t`), and the arity differs only through section
  variables. No statement changes. **Identical.**

### 17.3 Priority 3: WallStrip (eff9ba2) and BoxPicture

* **`whex_strip`** (WallStrip.lean:43): `whex s ⊆ {p | p.re ∈ Ioo w_a w_b ∧ p.im ∈ Icc (Dw/3) Dw}`. That is N 11.1
  (B1) exactly: "Top-wall hexagons of [c, c'] lie in (w_c, w_c') x [Dw/3, Dw]". The ξ-interval is open and the
  η-interval closed, as in N. Sec. 15's script D1 checks the same vertex inequalities exactly in `r`. **Faithful.**
* **`subtree_strip`:** nested intervals (`wNode_valid`) applied to `whex_strip`. Correct.
* **`strip_of_B1`** (:83):
  - `Sg` is the closed strip `cur.wa ≤ ξ ≤ cur.wb` (convex and closed, both proved).
  - `hGW`: `G.EU {1, 2, 7}` (the `G_W` curve) lies in the subtree hexagons of `cur = [w_n, w_{n+1}]` plus `wseg cur`.
  - `hc9`: `G.E 9 \ {G.v 1}` (the wall part of cut (c) without `(w_n, 0)`) lies in the subtree hexagons of
    `prev = [w_{n-1}, w_n]`.
  - With `hadj : prev.wb ≤ cur.wa`, the wall part has `ξ < w_n ≤ cur.wa`, so it misses `Sg`.

  This is N 11.3's referee 3a B1 fix verbatim: "the wall part of (c) lies in fills of [n-1, n], hence in the open strip
  w_{n-1} < xi < w_n. G_W(n, n+1) is the Jordan domain of a curve in the closed strip w_n <= xi <= w_{n+1}".
  - `hGW` and `hc9` are A.6 (wall chains) plus A.3, with the chain closures `(w_n, 0)`, `(w_{n+1}, 0) ∈ wseg cur`, and
    `z_{n,n+1}` and `z_{n-1,n}` (root contacts, vertex 0 of the root hexagon).
  - Satisfiable on the real configuration given A.3 and A.6.
  - STATUS's relabel of `strip` to "(a) done, remaining input A.6" is right. **Faithful.**
* **`hgraph_of_local`** (BoxPicture.lean:45), from `local_piece` and `box_sub_ball`: if `J = Γ ∪ K` with `K` closed and
  the centre not in `K`, then `J ∩ box = Γ ∩ box` for all small boxes. Elementary and correct. It is the argument I used
  for `S(m)` in sec. 13. The input (the other pieces form a closed set missing the centre) is compactness of the other
  arcs plus the meet conditions. **Faithful.**

### 17.4 Priority 4: CuspPattern (188b877)

* **`child_rays_left/right`** (CuspPattern.lean:25, 30) against N 9.1 l. 645-655, by exact algebra in Lean. I also
  checked the printed vectors in witness_check_sec17.py, items 1-3, at six values of `r`:
  - Parent rays from `hexP`: `c_a - z_am = (1, r+1)`, `c_m - z_am = (r+1, -1)`, `c_m - z_mb = (-(r+1), -r)`,
    `c_b - z_mb = (-r, r+1)`. All equal N's.
  - Left child `H(1+r)`: rays `(-1, -(r+1))` (l_a, opposite) and `(r+1, -1)` (l_m, same). These are N's.
  - Right child `(1+r) H(r/(1+r))`: rays `(-(r+1), -r)` (l_m, same) and `(r, -(r+1))` (l_b, opposite). These are N's.

  **Faithful.**
* **`pattern_left/right`, `pattern_sign`:**
  - The child's shared-line ray is `(s'/s)` times the parent's, and the other is `-(s'/s)` times.
  - `s s' > 0` gives `s'/s > 0`, so m's two arcs share a ray (child-cusp). `s s' < 0` makes a's (or b's) arcs share a
    ray (parent-cusp).
  - This is N 9.1: "If the two gaps' Lam_Y have the same sign, the pattern is child-cusp; if opposite ... parent-cusp."
    Script item 4 checks the four sign cases. **Faithful.**
* **Is the remaining sign input exactly what Lambda.lean gives?** Yes, with one bookkeeping note.
  - The Y scale is `scaleY = cT · Λ_Y`, with `cT = t(t+1)/D2 > 0`.
  - `lam_ratio` gives `Λ_Y = dX (rt+1)(1 - Q)`, and `Q_left` / `Q_right` give the child's `Q = Q/t²` or `t²Q`. So
    `sign(s s') = sign((1 - Q)(1 - Q'))`.
  - `lamY_ne_zero` gives `Q ≠ 1` at every node of a unit-interval tree. Its hypothesis `Q·τ^{2n} = ρ0` holds there by
    `unit_rho`. So `s ≠ 0` and `s' ≠ 0`, and exactly one of the two patterns holds.
  - Since `hfillD` is composed in both patterns (secs. 12, 14), non-vanishing is all that is needed. The finer sign
    only selects which composed lemma applies.
  - On the P side and the walls the scales are positive (`lamP > 0`, `wsc ≥ 0` and `> 0` for valid nodes), so the
    pattern is always child-cusp, as STATUS says.
  - Note: `pattern_sign` and `lamY_ne_zero` have no consumer in Lean yet (`git grep` finds no use). They are proved
    algebra, but the per-node case split is still to be wired, inside the modelling package.

### 17.5 Smaller items

* **`isArc_graph`** (GraphArc.lean:19): the graph of `f`, continuous on `[x₁, x₂]` with `x₁ < x₂`, is an `IsArc`,
  through an explicit injective path (the `re` coordinate is affine in `t`). Correct.
  - Its use for `lemmaT` `G.arc 2, 3` needs each seam piece to be such a graph over `ξ`. That is L10 Theorem 1:
    `S_ξ = (X + Y)/2` is strictly increasing and the seam is continuous. STATUS labels Theorem 1 as the remaining (a)
    input. **Faithful.**
* **`tangent_toward_apex`** (RayOrient.lean:47): a `C1Start` arc inside the closed cone `Cone a u w` (with
  `cross u w > 0`) whose tangent is `k w` or `k u` has `k > 0`. The proof is `cross_tangent_nonneg`: the slope limit
  keeps the closed half-plane sign. It is applied to both edge half-planes, and `v ≠ 0` excludes `k = 0`. Correct.
  - It is N 9.1 / Theorem 5's "rays toward c_a, c_m" once the arc is in the corner cone (A.3 + `hex_cone_*`) and the
    tangent line is LPS's (A.2 external).
  - STATUS keeps both as inputs. **Faithful, correctly labelled.**
* **Left wall by `swapH`** (LeftWall.lean, e1fb35f):
  - `cover_limit_wall_left` is `cover_limit` with centres `swapH (w_a, 0)` and `swap_ball ∘ g3_ball_wall`.
  - `wall_concat_arc_chain_left` maps the arcs back by `swapH`. `isometry_swapH.diam_image` gives `hdiam`, and
    continuity of `swapH` gives `hp`.
  - Both are correct, and they close my sec. 16.3 nit.
* **STATUS discharge plan:** the "done" rows match the Lean content, and each names its remaining input:
  - `strip`: A.6;
  - `G.arc 2, 3`: Theorem 1;
  - ray orientation: A.3 and the LPS tangent line;
  - sign input: none, but see the wiring note in 17.4.

### 17.6 Summary

| item | verdict |
|---|---|
| 1. NOTES sec. 5 design sketch | **not reviewed**: reading L33's NOTES.md is outside my brief ("Do not read L33's strategy notes beyond STATUS.md") and was refused; needs the user's go-ahead. Independently: closed `T ⊆ hex` from the children identities is proved in Lean for P, Y and walls (Sec17Checks.lean) |
| 2. Lambda.lean | identical to L8 (13/13, plus 6/6 constants against Algebra/SeamCurve/Seam); diff = the two reported proof-internal changes only |
| 3. WallStrip, BoxPicture | `whex_strip` is (B1) exactly; `strip_of_B1` is N 11.3's B1 fix, given A.6 (wall) + A.3; `hgraph_of_local` correct |
| 4. CuspPattern | rays equal N 9.1's printed vectors (exact); sign rule faithful; remaining input is `Λ_Y ≠ 0` per node, which `lamY_ne_zero` gives exactly; not yet wired to a consumer |
| 5. isArc_graph, tangent_toward_apex, left wall | correct and faithful; inputs (Theorem 1; A.3 + LPS tangent line) correctly labelled |
| build | local 979ca23 green, 194/194 standard axioms; CI 49368366081 unconfirmed |

## 18. L33 de72397: the modelling package (A.5, A.6, E as theorems), the Y-side `hfillD` wiring

Head de72397 is four commits on 979ca23 (merged at 118f74f): 803cdbe (package steps 1-3), 4bb9bbb (CuspSplit), 0053447
(wall fills), de72397 (step graphs). New files: Package.lean, PackageGraph.lean, PackageCover.lean,
PackageWall.lean, PackageStep.lean, CuspSplit.lean (+1,856 lines). As agreed, I read only STATUS.md and the Lean.

**Build.** I rebuilt de72397 locally from source: `lake build` passed (10997 jobs). `AxiomCheck.lean` prints 234 lines,
all `[propext, Classical.choice, Quot.sound]` (analysis/referee_31/l33_de72397_build.log, l33_de72397_axioms.txt). CI
run 49375207445 was `in_progress` when I checked, so CI is **unconfirmed**.

New checks (per-section names):
* witness_check_sec18.py, which uses the helper qtau.py: exact arithmetic in `Q(τ)`, with signs certified by a
  `2^-200` enclosure of `τ`. Expected output: 10 PASS lines, then `ALL SEC18 CHECKS PASS`.
* Sec18Checks.lean: compiles with standard axioms. One linter warning: `def` for a Prop.

### 18.1 Priority 1: the inputs, one by one

The table gives, for each input: faithful? no stronger than the source? labelled right? satisfiable?

| input (file:line) | content | verdict |
|---|---|---|
| `FillLPS` (c) (Package.lean:99) | `arc`: each fill arc is an arc between its two node contacts; `meet`: the three arcs of one fill meet only at shared corners; `hex`: each arc is in its node's hexagon | faithful to LPS 5.5 / Def 5.6 (A.1) and 7.1 (A.3), **given the contact identification** (the fill of node σ has corners `zc σ`, `zc (false::σ)`, `zc (true::σ)`). No stronger. Label right. Satisfiable: real configuration; cheap instance = contact triangles (`hex` is R31.tri_subset_hex / `tri_subset_hexY`, sec. 17; `arc`/`meet` = nondegenerate triangles, script B1) |
| `FillPairs` (b) (:106) | `meet`: arcs of distinct nodes meet only at shared contact labels; `zc_inj`; `seam`: no arc meets the seam over the root range | faithful to L11 2.5 / 3.7-3.8 (hexagons of non-adjacent nodes disjoint; parent and child meet only on the common tangent line) **plus** the N 9.2 strict-convexity step (closed fills meet that line only at `z`), and (G2c-side)(2) for `seam`. No stronger. Label: "(b) with the N 9.2 step" is accurate, but note that the 9.2 step is LPS strict convexity ((c)) plus hand, not certificate. Satisfiable: real configuration. Contact triangles on the real τ-tree `[-1, 0]`, exactly at τ, depth 4, P and Y frames: `meet` and `zc_inj` hold (script B2, B3; 93 segments, 0 violations; the Y tree crosses `Q = 1` at depth 1, so parent-cusp pairs are included). The negative control (moved contact) is caught (B4). `seam` is not checked |
| `SeamInput` (a) (:112) | `f` continuous on the root range; all `S`, `Sb` on its graph; graph over a node's range ⊆ the node's seam rectangle | faithful to L10 Theorem 1 (the seam is a monotone continuous graph over ξ; monotone X, Y give `rect`). No stronger. Label right ((a) after L8 SeamCurve) |
| `WFillLPS` (c) (PackageWall.lean:51) | the wall copy of `FillLPS`, with `whex` | faithful (LPS 5.5 / 7.1 for the wall family, wall contact identification `wall_contact` / `wall_child`, Thm 3). Satisfiable: contact triangles (`R31.tri_subset_whex`, sec. 17) |
| `WFillPairs` (b) (:58) | distinct-node `meet`; `zc_inj`; `wall`: no wall arc meets `wseg root` | `meet`, `zc_inj`: faithful (L11 (G2c-side) for the walls; the wall family is always child-cusp, `wsc > 0`). **`wall` is provable in Lean now**: `WFillLPS.hex` with `whex_strip` puts arcs in `im ≥ Dw/3 > 0`, and `wseg ⊆ {im = 0}`. It is labelled (b) but is (a)-dischargeable. Over-assumed, not stronger than true |
| `QUnits` (PackageStep.lean:53) | `hU`, `hW`, `sf`, `adjS`, `adjW`, `zid`, `wpos`, `Spos`, `cont`, `f0`, `E3` | `adjS`, `adjW`: A.7 (`Sb(U(k+1)) = S(U k)`, `w_{b,k+1} = w_{a,k}`), true by the closed forms (sec. 15.1). `wpos`, `Spos`: 6.6, Thm 1. `cont`, `f0`, `E3`: Thm 1 and N 11.1 (E3). **`zid`** (`wz (W k) = F.zf (U k)`): **verified exactly** on the real configuration (script A1). In `Q(τ)` the seam-Y contact `zY` of `[n, n+1]` equals `((w_n + w_{n+1})/2, w_{n+1} - w_n)` with `w = (τX - Y/τ)/2`, separately for the λ^k and μ^k parts, hence for every `k`. STATUS cites N 11.1 (B4)'s prose ("same circles"); the identity is exact algebra from L10 Thm 2 (`zY`) and Thm 3 / 6.6 (the touches), and could be cited so, or proved in Lean once A.7 lands. No field is stronger than its source |
| `QPairs` (b) (:67), `gammaY` | seam fills of different units disjoint | faithful to (gamma_Y), N 11.2 / L11. No stronger |
| `QPairs.wallB1` | wall fills of different units disjoint | true, and **provable in Lean now**: `WFillLPS.hex` + `subtree_strip` put unit `k`'s arcs in the open strip `(w_{a,k}, w_{b,k})`, and `adjW` plus monotonicity makes these strips disjoint. Labelled (b) but (a)-dischargeable |
| `QPairs.alphaSame` | seam and wall fills of one unit meet only at `z_{n,n+1}` | faithful to (alpha_Y) + N 11.2 ("closed hexagons of seam-Y vs top wall disjoint except the pair at z^Y_{n,n+1}"; "By the 9.2 strict-convexity step, closed FILLS of the pair ... meet only at z"). Quantified over all arcs of the unit, which is what (alpha_Y) gives. No stronger |
| `QPairs.alphaDiff` | seam and wall fills of different units disjoint | faithful (alpha_Y), N 11.2 |
| `QPairs.seamOffWall`, `wallOffSeam`, `seamOffSeam` | material off the other family's base curve / own base curve | faithful to (E3), (beta3), (G2c-side)(2), as N 11.3 Step 2 "Not meeting the current boundary" cites. No stronger |
| `QPairs.wallOffWall` | wall fills miss the whole top wall | true, and **provable in Lean now** (`whex_strip`: `im ≥ Dw/3 > 0`). Labelled (b) but (a)-dischargeable |

**Circularity.** None found. The package claims as theorems A.5, A.6 (by construction), `hL`, `hR`, `hseam` and the
step-graph structure. None of the inputs restates one of these:
* `FillLPS.hex` is A.3, not A.5. A.5 (`gap_hstruct`) is derived from it plus `SeamInput.rect`.
* The pair Props are arc-level pair facts. Chain simplicity (`hcons`, `hfar`) is derived from them by label lengths,
  which is the same route as the hand proof of Lemma T (i).

One honest shift should be stated as such. "A.6 as a theorem" holds because the chain is now **defined** as the union
of the node arcs (`chainSet`). The substantive identification, that the real chain `Γ` of N 7.4 (i) is that union, now
lives in the witness, through the fill indexing and the contact identification. STATUS says the contact identification
is used by the witness, not the theorems, which is correct. Nothing is hidden.

**A.4 and the pair Props.** In the parent-cusp pattern (Y side, `Q` crossing 1), `FillPairs.meet` for the parent-child
pair at `z_am` rests on the same ingredients as A.4: the line `l_a`, the two hexagons on opposite sides (L11 (1b)) and
strict convexity. It is a meeting statement ("only at `z`"), not A.4's half-plane statement, so A.4 is not
re-assumed. Note, though, that A.4 (d) and this part of `FillPairs` stand or fall together.

### 18.2 Priority 2: do the claimed theorems replace the old hypotheses exactly?

| theorem | replaces | exact? |
|---|---|---|
| `chain_isArc` (Package.lean) | A.6 / `concat_arc` for seam chains | yes: conclusion `IsArc (chainSet …) (zc β) (qpt d β)`, via `Frame.concat_arc_chain`, whose `hhex` is `FillLPS.hex`, and `hq` by `qpt_rep` |
| `gapGraph` (PackageGraph.lean:424) | the abstract `G σ : PlaneGraph LemmaT.src LemmaT.tgt` with `arc`, `v_inj`, `meet` (group B) | yes: same type. I checked the edge table against N 7.4 / LemmaT's `src`/`tgt`: `E0` a-arm `z_ab → z_am`; `E1` = a's chain `false (false::σ)` to `S(a)`; `E2`, `E3` the seam; `E4` = b's chain to `S(b)`; `E5` b-arm; `E6` = m's chain `true (false::σ)` to `S(m)`; `E7` = m's chain `false (true::σ)` to `S(m)`; `E8` m-arc. All endpoints agree (`qpt`, `Sb_gStep_false`). `meet` by `decide` over finite tables (`CC_sub`, `seam_pairs`), compiled |
| `gap_hL`, `gap_hR`, `gap_hstruct`, `gap_hseam` (PackageCover.lean:63-126) | `cover_limit_tau`'s `hL`, `hR`, `hstruct` (A.5), `hseam` | yes: `cover_limit_pkg` (:141) passes them unchanged to `Frame.cover_limit`, whose statement is the one audited in secs. 14-15; it compiles. Remaining input: `NodeHyps` (group D) at every node, as STATUS says |
| `wchain_isArc` (PackageWall.lean:128) | A.6 (wall) / `wall_concat_arc_chain` | yes, the wall copy |
| `stepGraph` (PackageStep.lean:609), `stepE_meet` (:521), `stepV_inj` (:557) | the abstract `GY k : PlaneGraph LemmaGStep.src LemmaGStep.tgt` and its `meet`, `v_inj` | yes: same type. The edges match N 11.3 Step 2 for `R_{n+1}`, `n = -(k+1)`. Wall `[0, w_n] ∪ [w_n, w_{n+1}]`; `Γ^W_{Y_{n+1}}(n)`, `Γ^S_{Y_{n+1}}(n)` (the `true` chains of unit `k`); seam pieces; cuts (a), (b) (the `false` chains of unit `k`); cut (c) (the `true` chains of unit `k+1`, joined at `z_{n-1,n}` by `zid` and at `S(n)`, `(w_n, 0)` by `adjS`, `adjW`) |
| `stepGraph_match` (:627) | lemmaG's `hYmatch` | yes, literally the same statement. Sec18Checks.lean `R31.side_pkg` plugs `stepGraph_match` and `stepGraph_v0` into `LemmaG.side` with no adapter (`hO` with `O = 0`); it compiles |
| `stepGraph_v0` (:616) | lemmaG's `hYO` | **not yet exactly.** `hYO` is `(GY k).v 0 = G₀.v 0`, and `stepGraph_v0` gives `= 0`. It closes once the built `G₀` has `v 0 = 0` (step 4 (iv), not done). STATUS lists `hYO` with the step-4 items; fine as bookkeeping, but it is not discharged yet |

Scope (STATUS says this too): the step graphs are the Y side only. The P side (left wall by `swapH`, `frameP`), `G₀`
with `hY0match` / `hP0match`, A.8 (`hYball` / `hPball`) and `hQ` are not built. `StepHyps` (`ha`, `hb`, `hc`, `strip`)
are still inputs. `strip` could come from `strip_of_B1`, given the built wall chains.

### 18.3 Priority 3: the wiring (CuspSplit.lean, 4bb9bbb)

* `hfillD_Y_split` (:56): A.4 enters only as `hA4 : s * s' < 0 → (sE ∧ s₂)`, and it is used only in the
  `hneg : s * s' < 0` branch (`obtain ⟨sE, s₂⟩ := hA4 hneg`, then `hfillD_cusp_cone`). The `s * s' > 0` branch calls
  `hfillD_cone_Y` without it. `s * s' ≠ 0` comes from `hs`, `hs'`, so the split is exhaustive. **Confirmed.**
* The ray algebra `pattern_left_Y` (:27) is `pattern_left` after `swapC`. It is proved by `field_simp; ring`, and
  sec. 17 checked it against N 9.1.
* `scaleY_ne_zero` (:37): `scaleY (nd σ) = cT · Λ_Y ≠ 0`, with `cT ≠ 0` (`D2 > 0`) and `Λ_Y ≠ 0` from
  `lamY_ne_zero` at `σ.reverse`. Its hypotheses are `Valid root`, `root.r = 1` and `Qs(1, dX, dY) · τ^{2n} = ρ0`. On
  the unit interval `[-n-1, -n]` these hold: `r = 1`, positive increments, and the `Q` relation is `unit_rho` (sec. 17;
  `n ≥ 0` covers every unit). **Confirmed.**
* `hfillD_Y_node` (:106) applies the split with `s = scaleY (nd σ)`, `s' = scaleY (nd (false :: σ))`, and
  `(nd (false::σ)).r = 1 + r` (`gStep`). So the only sign-dependent input left is A.4 in the parent-cusp case, as
  STATUS says.
* Both branches occur on real trees. The root has `Q = ρ0 τ^{-2n} < 1`, and a right step multiplies by `τ²`, with
  `ρ0 τ² > 1` (`rho0_mem`).

### 18.4 Priority 4: STATUS on the contact identification

Yes. The "Modelling package" section says: "**Definition, not input: the fill corners are the node contacts.** ... That
the LPS fill of the triple ... has exactly these three points as corners is the **contact identification** (L10 Theorem
2 with L10 sec. 2.1 / L7 Lemma 4 ...). It no longer appears among the theorems' inputs; it is used by the
**real-configuration witness**". The wall section says the same for `wall_contact` / `wall_child`, and `zid` is listed
as "contact identification". Accurate.

### 18.5 Summary

| item | verdict |
|---|---|
| 1. inputs | all faithful and no stronger than their sources. Three fields are labelled (b) but are now provable in Lean from `WFillLPS.hex` + `whex_strip` / `subtree_strip`: `WFillPairs.wall`, `QPairs.wallOffWall`, `QPairs.wallB1` (over-assumed; recommend discharging). `zid` verified exactly in `Q(τ)` for all `k`. `FillPairs.meet` includes the N 9.2 strict-convexity step (LPS + hand), not certificates alone. Contact-triangle instance of `FillLPS`/`FillPairs` (`meet`, `zc_inj`) holds exactly at τ to depth 4 on P and Y trees; `seam` not checked. No circularity; "A.6 as a theorem" is by construction, with the identification moved into the witness, as stated |
| 2. theorems | `chain_isArc`, `gapGraph`, `gap_hL/hR/hstruct/hseam`, `cover_limit_pkg`, `wchain_isArc`, `stepGraph`, `stepE_meet`, `stepV_inj`, `stepGraph_match` replace their hypotheses exactly (`side_pkg` compiles); `hYO` is not yet discharged (`stepGraph_v0` gives `v 0 = 0`; needs `G₀.v 0 = 0`) |
| 3. wiring | A.4 enters only under `s s' < 0`; `s, s' ≠ 0` from `lamY_ne_zero` under hypotheses that hold on every unit-interval tree (`unit_rho`) |
| 4. STATUS | states the contact identification and its use by the witness |
| build | local de72397 green, 234/234 standard axioms; CI 49375207445 unconfirmed |

## 19. L33 dd57731: sec. 18 fixes; A.8 for the built step graphs

Head dd57731 is three commits on de72397 (merged at a83007c): 72077c5 (PackageBall.lean), b01856b (NOTES only; not
read), and dd57731 (the fixes).

**Build.** I rebuilt dd57731 locally from source: `lake build` passed (10999 jobs). `AxiomCheck.lean` prints 244
lines, all `[propext, Classical.choice, Quot.sound]` (analysis/referee_31/l33_dd57731_build.log,
l33_dd57731_axioms.txt). CI run 49378155042 was `in_progress` when I checked, so CI is **unconfirmed**.

Script: analysis/referee_31/witness_check_sec19.py, using the helper qtau.py. Expected output: 5 PASS lines, then
`ALL SEC19 CHECKS PASS`.

### 19.1 The sec. 18 fixes (dd57731)

**The dropped fields are proved, with exactly the old statements.**

| dropped field | old statement | new theorem | same statement? |
|---|---|---|---|
| `WFillPairs.wall` | `∀ a, Disjoint (Fl.arc a) (wseg root)` | `warc_off_wseg (hroot) (hc : WFillLPS root Fl) (a) : Disjoint (Fl.arc a) (wseg root)` (PackageWall.lean:78) | yes; the new premises are `Valid root` and `WFillLPS`, which every use already has |
| `QPairs.wallB1` | `∀ k k' a a', k ≠ k' → Disjoint ((Q.WF k).arc a) ((Q.WF k').arc a')` | `wallB1 hq wc k k' a a' h` (PackageStep.lean:138) | yes; premises `QUnits`, `WFillLPS` |
| `QPairs.wallOffWall` | `∀ k a, Disjoint ((Q.WF k).arc a) (wallAll Q)` | `wallOffWall wc hW k a` (:152) | yes; premises `WFillLPS`, `Valid (W k)` |

The proofs are the ones I suggested:
* `warc_im_pos` (:69): `whex_strip` gives `im ≥ Dw/3 > 0`, and `wseg`, `wallAll` are subsets of `{im = 0}`.
* `warc_re` (:132): `subtree_strip` puts unit `k`'s arcs in the open strip `(w_{a,k}, w_{b,k})`.
* `W_order` (:123): `w_{b,k+m+1} ≤ w_{a,k}` by `adjW` and `Valid`. Different units therefore have disjoint open
  strips.

None of these assumes anything beyond `WFillLPS.hex` and `QUnits`.

**Every former use goes through the theorems.** The three fields no longer exist, so any leftover use would fail to
compile. The build passes, and `git grep` finds no `hb.wall`, `hp.wallB1` or `hp.wallOffWall`. The call sites are
`wchain_isArc` (`hqγ` via `warc_off_wseg`), `Mat_inter` (two `wallB1` uses), `Mat_off` (two `wallOffWall` uses),
`stepE_meet` and `stepV_inj` (which now take `hq`, `wc`). The trust base shrinks by three fields, as STATUS says.

**Relabels.**
* `QUnits.zid` now reads "(a), exact algebra ... exact in `Q(τ)` (R30 sec. 18) ... (L10 Thm 2 + Thm 3 / 6.6). To
  discharge from L8's closed form, with A.7". Correct.
* `FillPairs` / `WFillPairs` `meet` now read "(b) + LPS + hand ... **not pure (b)** ... the N 9.2 strict-convexity
  step, which is LPS (strict convexity of the arcs) plus our hand argument, not a certificate". Correct.
* `hYO` now reads: "`stepGraph_v0`: vertex 0 of every step graph is `0`. **`hYO` is not yet discharged**: it needs
  `G₀.v 0 = 0`". Correct.

### 19.2 A.8 for the built step graphs (72077c5, PackageBall.lean)

**`stepGraph_ball`** (:62) proves `(stepGraph k).EU {0,…,5} ⊆ closedBall 0 (epsY k)`, with
`epsY k = 2 S_ξ(n+1) + (259/60)(dX + dY)(U k) + 3 w_{n+1}` (:27). I checked each piece of `R_{n+1}`'s boundary:

| edge | bound used | ≤ `epsY`? |
|---|---|---|
| wall `[0, w_n]`, `[w_n, w_{n+1}]` | `‖p‖ ≤ ξ ≤ w_{n+1}` | yes |
| `Γ^W_{Y_{n+1}}(n)` (wall chain `true` of `W k`, closure point `(w_{n+1}, 0)` included) | `g3_ball_wall` about `(w_n, 0)`: `‖p‖ ≤ w_n + (99/35)(w_{n+1} - w_n) ≤ (99/35) w_{n+1} ≤ 3 w_{n+1}` (`w_n ≥ 0`, `99/35 > 1`) | yes |
| `Γ^S_{Y_{n+1}}(n)` (seam chain `true` of `U k`, closure point `S(n+1)` in `seamRect`) | `Frame.g3_ball` about `S(n)`, radius `(259/60)(dX + dY)`; `‖S(n)‖ ≤ 2 S_ξ(n) ≤ 2 S_ξ(n+1)` (`S_norm`, :55) | yes |
| seam over `[S(n), S(n+1)]` and `[0, S(n)]` | `‖p‖ ≤ ξ + f ξ ≤ 2ξ ≤ 2 S_ξ(n+1)` (`seam_norm`, :41, using `0 ≤ f` from (E3)/`f0`, and `f ξ ≤ ξ`) | yes |

The bound is correct, and it is the step-graph form of N 11.3 Step 3: the wall segment plus the chains, sized by the
unit's increments.

**Shape.** It is exactly lemmaG's `hYball` shape, `(GY k).EU {0,1,2,3,4,5} ⊆ closedBall (G₀.v 0) (εY k)`, with
centre `0`. As with `hYO`, it matches once `G₀.v 0 = 0`. On the real configuration, `epsY k = λ^k A + μ^k B` with
`A, B > 0` (exact in `Q(τ)`, script 3-4). So `0 < epsY k ≤ (A + B) λ^k`, with `A + B ≈ 5.03`, consistent with the
sec. 15 radius `(1 + 259/60) λ^k ≈ 5.32 λ^k`.

**`QSeamBound.fle`** (:23): `∀ ξ, 0 ≤ ξ → ξ ≤ S_ξ(0) → f ξ ≤ ξ`.
* Faithful. On the seam, `ξ = S_ξ = (X + Y)/2` and `f(ξ) = S_η = (X - Y)/2` (N 11.1 (E3): "S_eta = (X - Y)/2"), so
  `f ξ ≤ ξ` iff `Y ≥ 0`.
* Satisfiable on the real configuration: `Y > 0` on the seam (`Y0 > 0`, script 2), and `f(0) = 0` at the corner.
* Labelled (a) with source (E3). Correct, and no stronger than (E3). In fact it is weaker: (E3) gives `S_η ≤ X/2`.

**`epsY_tendsto`** (:132) has hypotheses `hS : S_ξ(n+1) → 0`, `hD : dX + dY → 0`, `hw : w_{n+1} → 0`, nothing else.
The proof is limit arithmetic only (`const_mul`, `add`). So it uses only the A.7 decay facts, stated as hypotheses.
They hold on the real configuration (`λ^k`, `μ^k` with `0 < μ < λ < 1`, script 1). STATUS labels them A.7 (L8 closed
form, pending). Correct.

### 19.3 Summary

| item | verdict |
|---|---|
| 1. sec. 18 fixes | `warc_off_wseg`, `wallB1`, `wallOffWall` prove exactly the dropped field statements from `WFillLPS.hex` + `whex_strip` / `subtree_strip` + `adjW`; all former uses go through them (fields gone, build green); `zid` (a), `FillPairs.meet` "(b) + LPS + hand" and the `hYO` status read correctly |
| 2. A.8 for step graphs | `stepGraph_ball` correct (each edge bounded as tabulated); shape is `hYball` with centre `0` (matches once `G₀.v 0 = 0`); `QSeamBound.fle` faithful to (E3), satisfiable, (a); `epsY_tendsto` uses only the A.7 decay hypotheses; on the real configuration `epsY k ≤ 5.04 λ^k` (exact positivity of the two modes) |
| build | local dd57731 green, 244/244 standard axioms; CI 49378155042 unconfirmed |
