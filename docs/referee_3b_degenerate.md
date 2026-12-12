# Referee 3b: degenerate fan triangles in the Y-side certificates

**Question** (orchestrator, after L8 7b0c992). `tests_valid` only checks orientations >= 0. So it allows degenerate fan
triangles: the centre v, V_i and V_(i+1) collinear, or two of them equal. Does that happen on the real parameter set?
Does every inference survive when a fan triangle is read as the convex hull conv{v, V_i, V_(i+1)}?

**State audited:** claude/sleepy-newton-ik980m at b1cd802. ystrict_proof.py there has the same code as at c247310;
only the docstring changed.

## Summary

| finding | rows | severity |
|---|---|---|
| yside_hex's chosen fans have a vertex AT the centre at every real node of the curves j = -3 (container R), j = -2 (P) and j = -1 (L). The inferences then rest on the continuity paragraph of NOTES 3.7, which is not certified. Fixed by re-certifying Lemma Y on the real pieces with strictly non-degenerate fans. | FI-Y | **B, closed by the run below** |
| The containment certificates (`cands_region`, `cands_region_lines`) describe a complement region by its vertices and two recession directions. That is valid only if the sector angle is < 180 deg. Never certified; numerically the max is 135 deg at real nodes. Now certified (strict test below). | FI-Y | C (closed) |
| ystrict's fans at real nodes are all non-degenerate. That is now certified strictly (every fan-triangle orientation > 0, exterior > 0) with exactly the fans ystrict uses for S1-S4. The NOTES caveat about the fully collinear case is therefore unnecessary on the real pieces. | FII-Y | no issue |

Nothing reaches level A.

## (a) Where degeneracy actually occurs (`degenerate_fans.py`, `degenerate_fans.log`)

Setup:
* 5339 real nodes: depth 9 in the unit intervals n = -1, -2, -3, -5, -8, plus deep corner paths L^p R^q and R^p L^q
  with j from -38 to 37. Model at 80 digits.
* For each node, every fan actually chosen by the committed logs:
  * ystrict: by real piece, with the heptagon on j = -3, -2, -1;
  * yside_hex: by band. The band is located with the script's own curves; nodes on a band boundary are tested in both
    adjacent bands.
* Measured: the distance from the centre to the other vertices, the minimum |orient| over fan triangles, the
  exterior-wedge orientation, and the angles. Everything is normalised by dX + dY.

### ystrict_proof.py

No degenerate fan triangle, and no vertex at the centre, at any of the 5339 nodes, on any of the 9 pieces.
* The smallest values (|orient| about 1e-19 normalised) occur only on the deep corner paths j = -38 and j = 37. There
  q tends to 0 or 1, which are open edges that are not real.
* On the finite curves j = -3..3 the minimum |orient| ranges from 1.3e-8 to 1.5e-3.
* Largest single fan angle: 134.4 deg. Smallest exterior angle: 0.09 deg (j = 0, P from c_b).

### yside_hex_proof.py

Degenerate at every real node of three curves. Each curve is a band boundary, and on each the vertex that collides is
the fan centre itself:

| curve | container | coincidence | bands and centres | real nodes affected |
|---|---|---|---|---|
| j = -3 (R4) | R | B_R = S(b) | 0: centre S(b); 1: centre B_R | 578 / 578 |
| j = -2 (P4) | P | B = S(b) | 1: centre S(b); 2: centre B | 475 / 475 |
| j = -1 (L4) | L | B_L = S(m) | 3: centre S(m); 4: centre B_L | 574 / 574 |

Each such fan has:
* a fan triangle (v, V, V) with V equal to the centre, i.e. a segment;
* an exterior wedge with one ray undefined;
* three-arc tests that start at that vertex vacuous.

The set is lower-dimensional: the three curves only. Off them, every yside_hex fan at real nodes is non-degenerate,
and in bands 5 to 15 it coincides with ystrict's. But each of the three curves is the only place in its two bands
where real nodes occur, so yside_hex gives no non-degenerate fan for that container at any of those nodes.

## (b) Which inferences need non-degeneracy

Notation: fan (v; V_0..V_m), T_i = conv{v, V_i, V_(i+1)}, U = union of the T_i.

The complement regions are
* E_i = {orient(v,V_i,x) >= 0, orient(v,V_(i+1),x) <= 0, orient(V_i,V_(i+1),x) <= 0}, and
* W = {orient(v,V_m,x) >= 0, orient(v,V_0,x) <= 0}.

The two hypotheses that matter:
* **(N1)** no V_i equals v;
* **(N2)** every fan angle and the exterior angle is < 180 deg.

Steps that need no non-degeneracy:

| step | why it is fine |
|---|---|
| Disjointness (iii), `cands_tri` / `cands_lines` | All vertices of each piece lie on closed opposite sides of a line, so do their convex hulls. "Interiors of U_L and U_R disjoint" then follows by a Baire argument on finite unions of closed convex sets. Degenerate pieces are harmless. |
| `region_list` | Bookkeeping only. |
| `inside_cands`: one triangle, or two adjacent across a diagonal | The strict tests put p in an open triangle, or in the open angle (V_i, V_(i+2)) of at most 180 deg strictly inside both outer edges. If T_i or T_(i+1) degenerates, p is interior to the other one. |
| `outside_cands`, line type | All vertices of U lie on one closed side, so U does. |

Steps that need non-degeneracy:

| step | needs | why |
|---|---|---|
| Winding 1 from the three-arc test | (N1) | With V_p = v every test orient(v, V_p, .) is 0, so the arc bound is vacuous. Given (N1), angles lie in [0, 180] deg and winding 2 needs every arc and the exterior to be exactly 180 deg (fully collinear). Strict positivity of one fan orientation excludes that. |
| "complement of U = closure of W united with the E_i" | (N1) | Given (N1) it survives the remaining degeneracies. Angle 0: E_i lies on a ray, with empty interior. Angle 180: E_i is the closed half-plane and T_i a segment, so E_i contains the true complement in that sector. V_i = V_(i+1): E_i is a line. |
| `inside_cands`, near-centre candidate | (N1) | It uses "W and the sectors cover the plane". |
| `outside_cands`, region type | (N1) | p strictly in open E_i, or in open W, implies p not in U only with winding 1. With a 180 deg sector it stays valid, since the open cone is then the open half-plane beyond the segment. |
| Containment (ii), `cands_region` type 2 and `cands_region_lines` | (N1), (N2) | These certify "tau avoids int R" from R's vertices plus the recession directions P1 - v, P2 - v (the "d" tests). That describes R only if its angle is < 180 deg; for a half-plane region the normal direction is never tested. Also, "avoids every int R, so tau is in U" is immediate only for a piece with interior; a degenerate child triangle is covered because, given winding 1, it lies in its neighbours' closure. |

Consequences:
* **ystrict (FII-Y).** It uses the winding claim and the inside/outside candidates. (N1) is certified strictly on every
  real piece by its own check. The only open point was the fully collinear case, and the fix run excludes it.
* **yside_hex (FI-Y).** It uses the winding claim, the complement description and containment. (N1) fails on j = -3,
  -2, -1. (N2) is true numerically but not certified. As written, its certificates at those real nodes need a further
  argument: the NOTES 3.7 continuity step (band interior to boundary). That step is correct, but it needs a
  non-degenerate fan at band-interior points near the curve, which nothing certifies. That holds locally (only one
  pair collides at the curve, and the collision is linear in q - g(s)), but it is an extra written analytic step.

## (c) Fix: strict non-degeneracy on the real pieces, and Lemma Y re-certified there (`degenerate_fix.py`, `degenerate_fix.log`)

The smallest fix is a script change, so I ran it. On each of ystrict's 9 real pieces, with the heptagons on
j = -3, -2, -1 and the same open edges:

1. For each container, take ystrict's fan (three-arc valid) and certify **strictly** with Cert2.positive that every
   fan-triangle orientation is > 0 and the exterior-wedge orientation is > 0. That gives (N1), (N2) and "not fully
   collinear" at every real node.
   * Result: all 27 fans pass.
   * All 27 are exactly the centres ystrict used for S1-S4, so ystrict's certificates are certificates with strictly
     non-degenerate fans.
2. Re-certify yside_hex's Lemma Y (ii) containment and (iii) disjointness with these fans on the real pieces, using
   the same candidate families and the same engine.
   * Result: 1210 relations, all certified. RESULT: ALL CHECKS PASSED (76 s).

So FI-Y and FII-Y at real nodes now rest on fans that are strictly non-degenerate on the real covering. No continuity
argument is needed.

**Recommendation to L11.**
* Add the strict test (step 1) to `ystrict_proof.py`'s fan selection. It is one extra `certify_strict` call.
* Either move yside_hex's Part 3 onto ystrict's real pieces, or add `degenerate_fix.py` as its real-piece
  companion. Then FI-Y no longer relies on the NOTES 3.7 continuity paragraph.
* The wording of NOTES 3.6 (i) / 3.7 and of the ledger rows FI-Y / FII-Y should say "valid fan: orientations of all
  fan triangles and of the exterior wedge strictly positive on the real pieces (three-arc test)".

**Not checked:** L8's Lean formalisation itself, and the parts of yside_hex not tied to fans (Part 4, unit-interval
cones), which use octagon edges and are unaffected.
