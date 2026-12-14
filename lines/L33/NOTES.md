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
