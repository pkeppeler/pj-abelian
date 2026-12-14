# L33 NOTES: feasibility read on the four non-topology inputs (orchestrator request, 2026-12-14)

No code has been written for these yet. N = lines/L10/NOTES.md. L8 = lines/L8 (Lean v4.21, Mathlib v4.21). L8 code cannot be
imported into L33 (TauCeti pin, Lean v4.37). Reuse means either re-proving L8's algebra at L33's pin (usually short,
since L8's proofs are explicit algebra and `nlinarith`), or citing L8 by statement matching, as TrellisBridge does.

## Ranking by value per cost

| rank | item | value | cost (Lean lines, L33) | verdict |
|---|---|---|---|---|
| 1 | F2: uniform depth radius for T (iv) | removes the only "stronger" ledger row | 100-200 | **do first** |
| 2 | 11.4 corner sector | turns the 11.4 corner step into topology plus two explicit inputs | 300-450 | worth doing |
| 3 | arc-level `hmeet` ((G2c-side) for patch boundaries) | closes PROOF.md l. 394 down to the fill level | 600-1200 (bookkeeping) | defer; most value already in L8 |
| 4 | 9.2 hexagon-to-fill strict convexity | would replace an LPS input by a proof | needs LPS Def 5.6 / Thm 5.5 formalized; thousands | out of reach; keep as LPS input |

## 1. F2: uniform depth radius (hypothesis `hball` of `LemmaTIter.cover_limit`)

- **Statement.** Every gap curve `J_σ` at depth `d` lies in `closedBall (S(a_σ)) (ε d)` with `ε d → 0`. Hand derivation:
  STATUS.md "Derivation of the uniform depth radius". It uses (G3), N l. 538 and N 8.2 l. 633-640: G(a, b) lies within
  `6.51 (dX + dY)` of S(a).
- **Reduces to.** Farey / Stern-Brocot arithmetic plus the per-node (G3). The Farey-width route in STATUS (width
  `≤ 1/(q+q'+d-1)` plus uniform continuity of X, Y, S) is not needed: L10 Theorem 1(b) bounds the increments directly.
  Every depth-d increment satisfies `dX_σ ≤ κ^d dX_root` and `dY_σ ≤ κ^d dY_root`, with `κ = 1 - μ < 1`. With (G3)
  per node, and the seam piece `S([a_σ, b_σ])` within `dX_σ + dY_σ` of `S(a_σ)` (since `S = (X+Y)/2, (X-Y)/2` with X, Y
  monotone), this gives `ε d = 7.51 κ^d (dX_root + dY_root)`. No uniform continuity is needed.
- **Mathlib / TauCeti.** Only real arithmetic (`pow_lt_one`, `tendsto_pow_atTop_nhds_zero_of_lt_one`).
- **L8 reuse.** `SandpileL8/SeamCurve.lean`:
  - `seam_bounds`: `sX, 1 - sX, sY, 1 - sY ∈ (0, κ)` for `r > 0`, `t > 1`;
  - `sbStep`, `sbNode`, `node_bounds`: depth-d increments `≤ κ^d` times the root's, on the Stern-Brocot tree.

  These are short algebra (`SeamCurve.lean` is about 150 lines) and can be re-proved at L33's pin nearly verbatim.
- **What stays a hypothesis.** (G3) per node, i.e. `J_σ ⊆ closedBall (S(a_σ)) (C (dX_σ + dY_σ))` with `C = 6.51`. This is
  exactly NOTES' (G3), so the ledger row would become "=". Proving (G3) itself needs the contact-point and triangle-diameter
  bounds of N 7.4 / 8.1-8.2. L8 has the contact triangles exactly (`Contact.lean`, `contact_triangle_tau`; `ContactY.lean`),
  so (G3) is a further 300-500 lines of explicit geometry, separable and optional.
- **Cost.** 100-200 lines: re-prove `node_bounds`, define the tree nodes' X, Y data, and glue to `cover_limit` (tree
  index `List Bool` = L8's `p : List Bool`).

## 2. 11.4 corner sector

- **Statement.** N 11.4 l. 937-944: "The fill(a, m, b) corner is the sector (ρ_a, ρ_m)". Near the contact `z`, the
  interior of fill(a, m, b) contains points along every direction strictly between the tangent rays ρ_a and ρ_m. It is
  the input that `hfillD` (C2) and the C3 application need. Rays: (H-L'), N 9.1 l. 643-658 (Theorem 5).
- **Reduces to.**
  - (i) Topology: a **two-arc corner lemma**. A Jordan curve `F` with two C¹ arcs leaving `z` along distinct rays has
    two faces near `z` (inside, outside), and they are the two sectors. This is the two-arc analogue of C3, with the same
    circle-walk proof on `WinData`-style windows; most of `CuspSectors.lean` carries over.
  - (ii) Which sector is the inside. `F ⊆ Z` (LPS Thm 7.1: an acute gap's fill lies in its hexagon), and `Z` is convex
    with its corner at `z` spanned by the rays to the apexes `c_a`, `c_m` (Theorem 5). So `inside F ⊆ Z` lies, near `z`,
    in the convex sector; the reflex one cannot be the inside.
- **Mathlib / TauCeti.** Convex hull of finitely many points (`convexHull`) for Z; cones are elementary. The topology
  reuses L33.
- **L8 reuse.**
  - `SandpileL8/Hexagon.lean`: `apex_a/m/b` (the apexes in Theorem 2's frame), `right_angles`.
  - `Hexagon2.lean`: `apexY_*`, `wall_tangentDir`.
  - `YFaithL10.lean`: `hexagon_faithful` (F4).

  These give Z's vertices and corner rays exactly; re-proving the corner-cone statement for the explicit H(r) is about
  100 lines.
- **What stays an input.** `F ⊆ Z` (LPS Thm 7.1; L8's (E3)). The C¹ tangents of the fill arcs at `z` (LPS Thm 5.5 /
  Def 5.6; L8 takes the tangent rule as a definition).
- **Cost.** 300-450 lines: about 250 for the two-arc corner lemma, plus about 100 for Z's corner cone and the glue.

## 3. Arc-level `hmeet` (patch boundaries meet only at contacts)

- **Statement.** For patches of two different nodes, `P_σ ∩ P_τ ⊆ contacts`. Hand proof: N 9.2 l. 665-680, (G2c-side)
  (1a)/(1b)/(2), plus the step "closed fills meet only at shared contacts". Patch boundaries consist of fill arcs (chains,
  C1) and seam pieces.
- **Reduces to.**
  - (a) Closed fills of distinct nodes meet only at shared contacts. This is plane geometry of LPS's fills: hexagon
    disjointness, certified in L11, and the fill reduction.
  - (b) Fills avoid the seam except at contacts ((G2c-side)(2)).
  - (c) Farey-tree bookkeeping: which arcs make up which patch boundary, across nodes.
- **L8 reuse.** Large, Y side.
  - `YFill.lean`: `fill_level`. Fills of distinct nodes meet only at contacts of both, for all unit intervals `n ≥ 0`,
    assuming `FillRed` (fill ⊆ hexagon and meets ∂Z only at contacts).
  - `YCrossTree.lean` / `YTree.lean`: `l10_II`, `l10_fills` (distinct contacts, interior-disjoint hexagons).
  - `YSide.lean` / `yStrictTheorem`: the side placement.
  - P side and walls: L11 certificates (`CertPilot.lean` for wall hexagons); the cross-family contacts are `XFam*`.

  The geometric core exists in L8 for the Y side, under `FillRed`.
- **Cost.** (a) and (b) would be cited from L8/L11 by statement matching, not re-proved. (c) is the new work:
  600-1200 lines of tree bookkeeping, matching L33's `List Bool` nodes to the chains. Value is modest: it converts a
  per-pair hypothesis into the fill-level statements L8 already proves.

## 4. 9.2 hexagon-to-fill strict convexity

- **Statement.** N 9.2 l. 671-680: a fill F lies in its hexagon Z and meets the tangent line `l` at a contact `z` only at
  `z`. The arc tangent to `l` is an Apollonian curve, strictly convex because its tangent angle `α/2` is strictly
  monotone. The other two arcs lie in their outer triangles.
- **Reduces to.** LPS's fill boundary: Apollonian curves (LPS Def 5.6, Thm 5.5) and Thm 7.1. That is the continuum
  object of LPS, which neither L8 nor Trellis formalizes as a curve: L8 takes the tangent rule as a definition and
  `FillRed` as a hypothesis.
- **Cost.** Formalizing Apollonian curves and their strict convexity is LPS sec. 5 work: thousands of lines and well
  outside L33. **Recommendation:** keep it as a cited LPS input, matching L8's (E2), (E3) and `FillRed`.

## Proposed order on your go

1. F2 (ranked first above): re-prove `node_bounds` at L33's pin; add `cover_limit_G3`, which takes per-node (G3) and
   derives `hball`. The ledger row becomes "=".
2. 11.4: the two-arc corner lemma (topology); then the Z-corner cone from the explicit apexes; inputs `F ⊆ Z` and C¹
   tangents.

## 5. Design sketch: the (d) modelling package (A.5, A.6, A.8, E bookkeeping, hQ)

Goal: build the gap curves `G σ` concretely from a family of fills and the seam, instead of taking them as abstract
plane graphs. The containment inputs (A.5, A.6, A.8) and the bookkeeping equalities (E) then become theorems, and the
remaining inputs are statements about single fills or pairs of fills, which are smaller and closer to LPS and L11.

### 5.1 Concrete objects

Notation: nodes `σ : List Bool` in L33's cons convention. The positional tree is `G3.gNode τ σ.reverse root`, with
contact `z σ`, seam point `S σ` and hexagon `hex σ`, all already in Lean.

- **Fill family** `Fl`. For each node `σ`, three injective paths:
  - `Fl.a σ : Path (z σ) (z (false :: σ))`: a's arc of `fill(a, m, b)`, from `z_ab` to `z_am`;
  - `Fl.m σ : Path (z (false :: σ)) (z (true :: σ))`: m's arc, from `z_am` to `z_mb`;
  - `Fl.b σ : Path (z σ) (z (true :: σ))`: b's arc, from `z_ab` to `z_mb`.

  Using `z (false :: σ)` and `z (true :: σ)` as the other contacts is L10 Theorem 2 together with L10 sec. 2.1 / L7
  Lemma 4 (the LPS contact of `P_a, P_b` is the formula `zP`). It is a definition here: the fill of node `σ` is
  indexed by the node and has the node's three contacts as its corners.
- **Seam** `sm`: a continuous `f` on `[ξ(S root_a), ξ(S root_b)]`, with `S σ = (ξ, f ξ)` for every node `σ`
  (L10 Theorem 1).
- **Chains** (N 7.4 (i)). For node `σ` and its left child `[a, m]`, `Γ_a^{(m)}` is the chain of a's arcs of the nodes
  `false^j :: false :: σ`, `j ≥ 0`. These are the nodes `[a, d_j]` with `d_1 = m`, `d_{j+1} = a ⊕ d_j`.
  - Arc `j` is `Fl.a (false^j :: false :: σ)`. Junctions are `z (false^j :: false :: σ)`. The left seam point is
    constant, `S σ`.
  - The other chains in the same way: `Γ_b^{(m)}` uses `true^j :: true :: σ` with `Fl.b`; `A1 = Γ_m^{(a)}` uses
    `true^j :: false :: σ` with `Fl.b` (m plays b); `A2 = Γ_m^{(b)}` uses `false^j :: true :: σ` with `Fl.a`.
  - Each chain is an arc by `Frame.concat_arc_chain` (`hdiam`, `hp` already proved). Its set is
    `insert (seam endpoint) (⋃ j, arc j)`.
- **`G σ`** (LemmaT's graph). Vertices: `z σ`, `z_am`, `z_mb`, `S(a)`, `S(m)`, `S(b)`. Edges:
  - `E0 = Fl.a σ`, `E5 = Fl.b σ`, `E8 = Fl.m σ`;
  - `E1 = Γ_a^{(m)}`, `E4 = Γ_b^{(m)}`, `E6 = A1`, `E7 = A2`;
  - `E2`, `E3` = the seam graph over `[ξ S(a), ξ S(m)]` and `[ξ S(m), ξ S(b)]` (`isArc_graph`).
- **Wall version** (for A.8 and the wall `hstruct`): the same construction on the wall tree `WSt`, with `wz`, `whex`
  and the wall segment in place of the seam. Then `init`/`step` graphs of Lemma G are assembled from one unit
  interval's seam chains and wall chains.
- **`hQ`**: `G₀`'s seven boundary edges as explicit segments of `∂[0, 1/2] × [0, 3/4]`, so that `EU = frontier Q`
  (`filledHull_frontier_Q` exists).

### 5.2 What becomes a theorem, and what stays an input

Become theorems:
- **A.6** (seam and wall chains): each chain arc is a fill arc of a deeper node, hence `⊆ hex` by A.3. Junctions are
  node contacts by construction.
- **A.5** `hstruct`: every edge of `G σ` is a fill arc of a subtree node, a chain of such arcs plus a seam point, or
  a seam piece. Fill arcs lie in `hex` (A.3). Seam pieces and seam points lie in `seamRect`, by the seam input below.
- **E bookkeeping** `hL`, `hR` (`J (false :: σ) = (G σ).EU {6, 2, 1}`). The child's edges are the parent chain's first
  arc and remainder, the halves of the parent's seam piece, and the first arc and remainder of `A1`. So the equality is
  "chain = first arc ∪ shifted chain" plus "graph over `[x₁, x₃]` = graph over `[x₁, x₂]` ∪ over `[x₂, x₃]`".
  `cover_limit`'s `hseam` holds since `S(a_σ)` lies on the root seam. Lemma G's `*match`, `hYO`, `hPO` are the same
  kind of union identities for the unit-interval assembly.
- **A.8** (Step 3 curve in the small ball plus hexagons): by construction of the step-`k` curve from wall segment,
  seam and chains.
- **hQ**: explicit segments.

Remaining inputs, smaller than before:
- (c) LPS, per fill:
  - `Fl.a σ`, `Fl.m σ`, `Fl.b σ` injective, pairwise meeting only at the three contacts (A.1);
  - the fill's filled hull `⊆ hex σ` (A.3);
  - C¹ at the corners (A.2 external).
- (b) pairs of fills (L11 2.5, 3.7-3.8, 4.1-4.2, with the N 9.2 strict-convexity step): arcs of distinct fills meet
  only at shared contacts, and no fill meets the seam except at seam contacts. These give `G.meet`, `hcons`, `hfar`,
  `hq`, `v_inj`.
- Seam (L10 Theorem 1; (a) once matched with L8's `SeamCurve` / closed form): `f` continuous, `S σ = (ξ, f ξ)`, and
  the seam over the node's `ξ`-range lies in `seamRect σ` (X and Y monotone).
- The placements (`hA1`, `hA2`, ...) stay as they are: group D wrappers with their local inputs.

Net: A.5, A.6, A.8, E and hQ leave the input list. The per-fill LPS statements, the pairwise (G2) statements and the
seam statement stay. Each of these is local to one or two fills, or to the seam.

### 5.3 Non-vacuity plan

- **Real configuration** (primary): LPS fills (L12/L13 carry LPS 5.5 / 7.1), L11's certificates for the pair
  statements, Theorem 1 for the seam. This is the same witness R30 accepted for `cover_limit_tau` (sec. 14).
- **Cheap explicit instance** for the new per-fill and pair hypotheses (they do not involve tangents): each fill is
  its contact triangle, i.e. three straight segments between the node's contacts.
  - Per-fill: the segments are injective and meet only at the corners, since the triangle is nondegenerate (`T(r)`
    is acute, `T_angles`). Its filled hull is the closed triangle, which lies in `hex σ`, since its vertices are
    vertices of `Z` (`children_contacts`).
  - Pairs **(b)**: closed triangles of distinct nodes meet only at shared contacts. L11 2.4 proves this for
    triangles (certificate, Theorem P / Y), and the `T ∩ l = {z}` step is elementary. These are inputs of type
    (b), not a Lean instance.
  - Seam: Theorem 1.

  So this instance is Lean-checkable for the per-fill and seam parts only. The pair statements rest on L11's
  certificates: they stay labelled (b) and are not a Lean instance. A fully Lean-checked
  infinite instance needs (G2) at all depths, i.e. the (b) replay.
- C¹ tangent hypotheses are not part of this package. They enter only `hfillD_*`, whose witness stays the real
  configuration (R30 sec. 14).

### 5.4 The cusp-pattern sign input (sign of `Λ_Y`)

L8 already has it in Lean: `lines/L8/SandpileL8/Lambda.lean`. **Now re-proved here** as
`L33Topology/Lambda.lean` (L8 names kept, `namespace L33.Contact`; see STATUS).
- `Q_left`, `Q_right`, `Q_node` give `Q(node) = Q(root) τ^{2(#right − #left)}`.
- `lam_ratio`: `Λ_Y = dX (rτ+1)(1 − Q)`.
- `rho0_eq`, `rho0_mem`, `unit_rho`, `lamY_ne_zero`.

So the sign of `Λ_Y` at every node, and hence `pattern_sign`'s case (`s s' > 0` or `< 0`), is exact algebra on τ
already proved in L8. Re-proved at this pin ((a), done): about 200 lines including the corner constants
`lam`, `mu` it needs. Not part of the modelling package.

### 5.5 Size and order

1. Fill family and chain definitions, chain arcs (reusing `Frame.concat_arc_chain`): ~100.
2. `G σ` assembly and its `PlaneGraph` proof from the pair inputs: ~120.
3. `hstruct` (A.5), `hL`/`hR`/`hseam`: ~100 (union identities for chains and graphs).
4. Wall version, and the Lemma G `init`/`step` assembly with `*match`, `hYO`, `hPO`, A.8, `hQ`: ~150.

Total ~450, a bit above the earlier ~300-400 estimate, because the Lemma G assembly is included.

### 5.6 Status of the package and the plan for the rest of step 4 (written after step 4 (iv) part 1)

Built (see STATUS): steps 1-3 (`gapGraph`, `cover_limit_pkg`), step 4 (i) (wall chains), step 4 (iii) (`stepGraph`, Y
side, with `stepGraph_match` = `hYmatch` and `stepGraph_v0` = `hYO`), step 4 (iv) part 1 (`stepGraph_ball` = `hYball`,
`epsY_tendsto`).

Still to do, in order:
1. **P side step graphs.** `stepGraph` hard-codes the top wall as `graphOn (fun _ => 0)` (η = 0) and uses (E3) "`f > 0`
   for `ξ > 0`" to separate seam and wall. The P side has the left wall `ξ = 0`, so the seam is not a graph over the
   wall's coordinate, and the P picture is not the `swapH` image of a Y picture (the seam is not symmetric). Plan:
   generalize `QData` / `basePart` by a wall parametrization `wl : ℝ → ℂ` (`t ↦ (t, 0)` or `(0, t)`), with
   "seam ∩ wall = corner" and the wall-point order as fields of `QUnits` instead of derived from (E3). The P side then
   reuses `stepE_meet` and the rest unchanged, with `frameP` units and the left-wall units given by `swapH` of wall units
   (`LeftWall.lean` already transports the wall chains). About 150 lines of refactor.
2. **`G₀`** (`LemmaGInit`, 9 vertices, 13 edges): `∂Q` segments (top wall `[0, 1/2]`, axis pieces, `η = 3/4`, left
   wall pieces), the line `η = h`, the seam from the corner to `S(0)`, and the `Y_0`, `P_0` chains (`Γ^S_{Y_0}(-1)` =
   seam chain `true` of `U 0` reversed, `Γ^W_{Y_0}(-1)` = wall chain `true` of `W 0`; P side the same with `frameP` and
   the left wall). Its `meet` needs one more (b) field: seam-Y material and seam-P material are on opposite sides of the
   seam (N 11.3 Step 1: "all seam-Y and top-wall material lies in C_Y and all seam-P and left-wall material in C_P",
   (G2c-side)(2) + (beta3)), and (a) facts for the segments (`w_0 = 1/2` (E1), `v_0 = h` (E2), `S(0) = (1/2, β)` on the
   axis, the seam below `η = h` (E3)). About 300 lines (78 edge pairs, same bookkeeping style as `stepE_meet`).
3. **`hY0match`, `hP0match`**: `(GY 0).EU {0,…,5} = G₀.EU {0, 8, 9, 10}` from `graphOn_union` on the wall and the seam
   (`w_0 = 1/2`, the seam from the corner to `S(0)` = over `[0, S_ξ(-1)]` ∪ over `[S_ξ(-1), S_ξ(0)]`). About 40 lines.
4. **`hQ`**: the seven `∂Q` edges of `G₀` as explicit segments, `EU {0,…,6} = frontier Q` (`filledHull_frontier_Q`).
   About 40 lines.
5. Assemble `lemmaG_Q` for the built graphs: inputs = the Props (per-unit (c)/(b), `QPairs` (b), `QUnits` (A.7, (a),
   contact identification), `QSeamBound` (a)), the A.7 decay, and the placements (`StepHyps.ha/hb/hc`, `strip` via
   `strip_of_B1`, `init`'s `hband`/`hseam`/`hY0`/`hP0`).
