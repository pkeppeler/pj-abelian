# Referee 3b: the computer-assisted rows of the Step D ledger (L9 PROOF.md sec. 7, item 2)

Scope: every **cert** row of the ledger in `lines/L9/PROOF.md` sec. 4.2. That is FI-W, FI-P, FI-Y, FII-Y, FII-U, FII-X,
S-Y (iii, iv), G-aY, G-aP, G-b3T, G-b3L. For each row I checked (a) object match, (b) covering of the real nodes,
(c) statement match, (d) soundness of the certifiers and (e) the "every node is an instance" induction.
Out of scope, as briefed: the hand-written topology, the citations, Steps A to C and Lean. I have no stake in the scripts.
All my code and logs are under `analysis/referee3b/`. I edited no other file.

Versions: python-flint 0.9.0, sympy 1.14.0, mpmath 1.3.0. Repo state: branch claude/sleepy-newton-ik980m at 27c3514.

## Verdict per row

| row | script | verdict |
|---|---|---|
| FI-W | `wall_hex_proof.py` | **sound.** Own exact sign test (no bisection), objects match L10 exactly. |
| FI-P | `pside_hex_proof.py` + written Minkowski step | **sound**, given B1 (closed: patched rerun gives an identical log). |
| FI-Y | `yside_hex_proof.py` | **sound.** The committed fan test does not certify winding 1 for octagons (B2). The conclusions consumed do not need it, and the script also passes with a sufficient fan test (B2, closed). |
| FII-Y | `ystrict_proof.py`, `bern2.py` | **sound with the B2 fix.** The committed script's "strictly outside" certificates (S1/S2/S4) need winding 1 of U_L and U_R, which its fan test does not certify. With the three-arc fan test, all 96 strict relations certify (`arc_rerun.log`). Covering and objects are correct. |
| FII-U | `yunit_contacts.py` | **sound**, given B1 (closed). |
| FII-X | `crosscontacts.py` | **sound**, given B1 (closed). The m = -1 fan test is weaker than claimed but true at that exact instance (C2). |
| S-Y (iii), (iv) | `yside2_parts.py` | **sound**, given B1 (closed). |
| G-aY | `alpha_proof.py` | **sound.** The (D) fan test is weaker than claimed but true at that instance (C2). There is a vacuous log line (C3). |
| G-aP | `alphaP_proof.py` | **sound.** |
| G-b3T | `topwall_beta3.py` | **sound**, given B1 (closed). |
| G-b3L | `lines/L10/leftwall_beta3.py` | **sound.** It does not exit nonzero on failure (C1). Its float-evaluated tau bracket is correct in exact arithmetic. |

No A-level issue. Both B issues are closed by reruns made here. I found no row that certifies the wrong statement, wrong objects or the wrong parameter set.

## Ranked issues

### B1. `certify.py`, `Cert.nonneg`: the "> 0" (strict) claim loses the numerator's interior-zero flag  [fixed and verified]

`poly_sign` sets `self.interior_zero` when a Bernstein endpoint coefficient is exactly 0 at an interior subdivision
point. `nonneg` calls `poly_sign(num)`, then `poly_sign(den)`, and the second call resets the flag. So a numerator with
an exact zero at an interior dyadic point is reported as `"> 0"`. Demonstrated (`certifier_tests.log`):
`Cert.nonneg((s-1/2)^2) -> (True, "> 0")`.

Where the strictness is consumed:
* FI-P: `strict()` in (iii') and (v);
* FII-U: `strict_pos`;
* G-b3T: `pos_eps_interval`;
* S-Y: `pos_case`;
* FII-X: `strict_case`;
* FI-Y / FII-Y: the constant-sign claims for the homogeneous weights W and for the band-curve slopes c1. A zero there
  would break the band parametrisation.

The engine is sound for ">= 0". Only the strict reading was unproved.

Fix: `certify_flag_fix.patch` (save the flag before the denominator call). I reran all ten certify-based scripts with
the patched engine plus a trace of every numerator interior zero (`rerun_patched.sh`, `patched_rerun.log`). All exit 0
with logs identical to the committed ones, and the flag is never raised. **No row changes.** Recommend committing the
patch upstream.

### B2. The fan-validity test does not certify a simple star polygon for the OCTAGON containers (FI-Y, FII-Y)

`tests_valid` (yside_hex, ystrict) checks three things:
* 6 fan triangles with orientation >= 0;
* the exterior wedge with orientation >= 0;
* ONE consecutive pair of fan angles <= 180 deg.

L11 NOTES 3.5 (i) says this "forces the total fan angle into [180, 360]". That is true for the hexagon of
`yside_proof.py`, which has 4 fan triangles: winding 2 would need all five angles exactly 180 deg. It is false for the
octagon, which has 6 fan triangles. The bound is then only total <= 6 x 180 deg, and winding 2 fits every certified
inequality. `fan_criterion_counterexample.py` gives an explicit 8-vertex rational witness: every `tests_valid`
condition is >= 0 and the winding about v is 2.

What depends on winding 1:
* **Not affected.**
  * Containment (ii) and separation (iii) of FI-Y. With U defined as the union of fan triangles, the sectors cover the
    plane minus W for any winding >= 1. So "avoids every complement region" still implies "inside U".
  * Part 4 (b). The boundary of the union of fan triangles lies in the octagon's edges for any winding >= 1, because
    the internal spokes are covered from both sides.
* **Affected.**
  * The S1/S2/S4 "strictly outside" certificates of FII-Y that put the point strictly inside a complement region
    (`outside_cands`, first family). With winding 2, a complement region can overlap another fan triangle.
  * The written uses "U is a simple polygon / closure of its interior" (L10 12.5, 12.6).

Evidence that nothing is actually wrong:
* Every real octagon I built is simple: 765 at depth 7, with no proper edge crossings among child, parent and Z (381
  nodes, `check_conclusions.log` T3, T3b).
* The fans used at eps = 1 have total angles 341.6, 326.3 and 326.3 deg.

Fix (implemented and run): replace the pair test by "the 6 fan angles split into three consecutive arcs, each
<= 180 deg". It is certified by `orient(v, V_p, V_j) >= 0` for every j in each arc [p, q]. Then
total + exterior <= 4 x 180 deg, so winding 2 needs every arc and the exterior to be exactly 180 deg. That is a
degenerate collinear configuration, and continuity of the total angle excludes it. Any star polygon with total angle
<= 360 deg admits such a split (greedy argument).

**Result: closed.** I reran yside_hex and ystrict with this test (`arc_fan_test.py`, `arc_rerun.log`). Both pass:
* yside_hex: ALL CHECKS PASSED, same 2272 relations, all 16 bands get certified fans;
* ystrict: all 96 strict relations, 850 polynomials, smallest coefficient 245.7.

The committed scripts should adopt the test, and NOTES 3.5 (i) needs correcting.

### C1. `lines/L10/leftwall_beta3.py` always exits 0 and writes its log relative to the cwd

A failing condition shows only as "certified > 0: False" in the log. Mutation 13 (`mutation.log`) confirms this: exit 0
on a false statement. The L11 convention is "exits nonzero on failure". Fix: `sys.exit(1)` if any check is False; take
the log path from `__file__`.

Its tau bracket is evaluated in 53-bit floats. I checked it exactly with rationals: the binary endpoints bracket the
root.

### C2. alpha_proof (D) and crosscontacts (m = -1) use the fan test without any pair or arc condition

At these concrete exact instances (eps = 1) the octagons are simple and star-shaped from the chosen centres. I checked
the total fan angles numerically: 341.6 deg (root), 326.3 deg (each child). So the statements hold, but the script
alone does not certify winding 1. Fix: add the arc test of B2, or an exact winding count.

### C3. `alpha_proof.py` line 93 prints a vacuous check in case 2

`C.nonneg(... * 0)` always succeeds, and the log line says "z_wall(m) = z^Y(m) at eps = 1". The real identity check
follows on the next line. Cosmetic.

### C4. Stale documentation (the code is right; the text describes an older state)

* `ystrict_proof.py` docstring: describes the old covering (Q <= rho_0/tau^2, Q >= rho_0 tau^4, two curves). The code
  implements j <= -3, j = -2..3, j >= 4.
* `yside2_parts.py` docstring: says "two corner relations ... are open".
* L11 NOTES 3.7 header: says "(1a), (2) not yet".
* L11 NOTES 4.4 header and last sentence: say "modulo S3".

A reader of the ledger could be misled about what was certified.

### C5. Cert2 never subdivides in w

Some true positive polynomials cannot be certified. For example (s-1/3)^2 + (w-1/2)^2 + 1e-4 is rejected (test in
`certifier_tests.log`). This is completeness, not soundness.

### Observation (out of scope; for the referee of the written Y-side steps)

At a shared contact the parent and child hexagons are adjacent right-angle wedges that share one ray. On the P side,
the walls, and the Y side when Lam_Y of parent and child have the same sign, the shared ray is z_am -> c_m. Then the
separating line is z_am c_m, as L11 1.5/2.5 use. When the two Lam_Y have opposite signs, the shared ray is z_am -> c_a
and the separating line is z_am c_a. At depth 9 over 4 unit intervals this happens at 393 of 2044 Y-side z_am/z_mb
pairs (`check_objects.log`). The Y certificates do not assume either line: they pick separators per band. But a
written Y-side argument that copies the P-side phrase "meet on the common tangent line z_am c_m" would be wrong there.
L10 11.5 says the tangent-ray clause is no longer used, so I see no current consumer.

## What I checked and found sound

**(a) Object match.** `model.py` is an independent mpmath model written from the NOTES only:
* the seam (L10 1.1), with lam = tau^2/K checked as the root of 7l^3 - 10l^2 + 11l - 4;
* contacts (L10 2.1), Thm 2, the hexagons of Thm 5;
* wall touches w_n, v_n and the wall recursion (L10 3.1);
* the octagon containers from L11 3.7's verbal definition.

`check_objects.py` executes each script's own object definitions (prefixes run in a sandbox copy), maps them to real
coordinates, and compares with the model at real nodes:

| script(s) | objects compared | where | max relative deviation |
|---|---|---|---|
| wall_hex | hexagons and containers | top and left wall | 9e-49 |
| pside_hex | mode hexagons, Minkowski recombination | | 2e-47 |
| yside_hex, ystrict | octagons, the (s, q) normalised HP/HL/HR, grandchild contacts | | 4e-49 |
| topwall, alpha, alphaP, yside2_parts, crosscontacts | eps-family objects at eps = tau^(-2k), k = 0..8 | | 1e-50 |
| topwall | seam points used = real seam points | [n, n+1] and [n+1, n+2] | |
| yunit | contacts at q = q_n | | |

`check_l10core.py` compares the closed forms with L10's other code path (pieces from the exact integrals, contacts as
critical points): contacts agree to 2.4e-11 (float64 solve) and wall touches to 1e-16 (v_0 = h, w_0 = 1/2).

Thm 5 bookkeeping: at every shared contact, the parent's and child's sides are collinear (deviation 3e-47) and form
adjacent wedges.

**(b) Covering.**
* Thm 4 holds: Q / (rho_0 tau^(2j)) - 1 <= 8e-46 at 4092 real nodes (j from -14 to 9), with j = #R - #L - k.
* rho_0 = 0.77424658... lies in (tau^-2, 1) and is not tau^-1. So Q never equals 1, tau^-5 or tau^5.
* ystrict's eight pieces are j <= -3 (band 0, whose top curve R4 coincides exactly with Q = rho_0 tau^-6), the curves
  j = -2..3 (P4 = Qm2 and L4 = Qlo exactly), and j >= 4 (the last band, from Q4). The curve ordering is certified, so
  these cover every real (s, Q). Open edges are exactly s = 0, 1, plus q = 0 for band 0 and q = 1 for the last band;
  none of these is real.
* FI-Y certifies the whole closed square.
* The eps-families cover the real nodes: eps = tau^(-2k) gives exactly eps = 1 for k = 0 and eps in (0, tau^-2] for
  k >= 1. Every point is affine in eps (checked by object match at k = 0..8). leftwall uses eps = (mu/lam)^(k-1) in
  (0, 1].
* Unit intervals: q_n lies in (0, q_0] and decreases.

**(c) Statement match.** I read every script against its ledger row:
* strict vs non-strict;
* open vs closed edges (Cert2's edge and corner rule);
* the side of each line;
* the n, m case splits of alpha, alphaP and crosscontacts, which are complete;
* the cone-nesting argument of yside_hex Part 4 and yunit, which is correct with C = {eta > 0, xi + eta > 0}.

The derivations stated in the docstrings follow from the certified inequalities, apart from B2. Direct numerical
tests of the conclusions on the real tree (`check_conclusions.py`, 120 digits) all pass:
* S1-S4 at 1533 nodes (depth 8, three unit intervals) plus 486 deep corner nodes. The minimum margins are positive:
  S3 for g_RR is 2.8e-5 (dX + dY) at r = 0.04.
* Along L^(q+e) R^q and R^(q+e+1) L^q (j <= -3, j >= 4, q up to 64), margin/r^2 converges to about 0.019, matching
  L10 12.4's exact a2.
* Contacts are pairwise distinct within each family (depth 8). Cross-family coincidences occur only at z_(n,n+1).
* The cone facts hold for k = 0..60.

**(d) Certifier soundness.** Checks in `certifier_tests.log`:
* `mono_to_bern` is exact (compared with symbolic Bernstein expansions).
* Reduction mod the cubic is exact and complete in both engines.
* The cubic is irreducible (no rational roots), so the three-coordinate exact-zero test is valid.
* The tau enclosure has radius 1e-60.
* The arb sign tests only accept definite signs.
* Cert2.positive's edge and corner rule passes 21 targeted cases: open and closed edges, corners, interior zeros on
  subdivision lines, exact Q(tau) zeros, tau-sensitive constants at 1e-11, and the s^2-degenerate S3 pattern.
* 300 random polynomials against dense grids: 0 false positives.

Mutation tests (`mutation.log`): 12 perturbations of certified objects, each rejected. Eleven exit 1; leftwall_beta3
shows the rejection only as "False" in its log (C1). The control (roof raised below the margin) passes. Corner mutation (`s3_corner_mutation.log`): the three strict polynomials
of S3 g_RR in band 0 have an exact s^2 factor; Cert2.positive accepts them, and rejects p - 2 m0 s^2 and p - delta s.

**(e) Induction.** Each certificate is for one normalised node, quantified over the whole parameter set. Every real
node, including each unit-interval root (s = 1/2), is an instance: the child configurations are the same construction
(verified numerically, HL/HR at the node's (s, q) equal the children's own objects). Different unit intervals are
handled by strips (walls, P side) or the 135-degree cone nesting (Y side). The corner n -> -inf is not a node; the
eps-families include eps -> 0 as a closed endpoint.

## What I could not check

* H(r) itself and the L10 2.1 contact formula from first principles. They belong to the Lean row H and the written
  row P2a. I only cross-checked them against l10core's critical-point solves and for internal consistency.
* The written glue (Minkowski step of FI-P; (1a)/(1b) from Lemma WZ; (II) from S1-S4): I read it for consistency with
  the certified statements but did not referee it.
* The fan winding on band boundaries where a vertex coincides with the fan centre. My argument there is continuity, not
  a certificate.

## Files (analysis/referee3b/)

| file | what it is |
|---|---|
| `model.py` | independent model |
| `check_objects.py` / `.log` | (a), (b) |
| `check_conclusions.py` / `.log` | direct tests on real nodes |
| `check_l10core.py` / `.log` | closed forms against L10's numerics |
| `certifier_tests.py` / `.log` | (d) |
| `mutation.py` / `.log` | mutation tests |
| `s3_corner_mutation.py` / `.log` | corner mutation |
| `fan_criterion_counterexample.py` / `.log` | witness for B2 |
| `certify_flag_fix.patch`, `rerun_patched.sh`, `patched_rerun.log` | B1 fix and rerun |
| `arc_fan_test.py`, `arc_rerun.log` | B2 fix and rerun |

The mutation and rerun scripts take a sandbox directory, because the L11 scripts write their logs next to themselves.

## Follow-up (orchestrator request): L11's fixes at claude/sleepy-newton-ik980m c247310 (commits f2197dd, bb31091, ea39733)

Checked against `git diff e560ee2 c247310 -- lines/L10 lines/L11`, plus reruns in a sandbox copy of c247310.

1. **B1 is applied as my patch.** `certify.py` saves `iz_num` before the denominator call and requires `not iz_num`. The
   change is identical to `certify_flag_fix.patch`.
2. **The three-arc test is implemented as specified** in `yside_hex_proof.py` and `ystrict_proof.py`:
   * the split list is `SPLITS = [(a, b), 1 <= a < b <= 5]`;
   * for each arc [p, q] the test checks `orient(v, V_p, V_j) >= 0` for j = p+2..q;
   * the exterior wedge is kept, and up to 12 candidate fans are tried.

   ystrict generalises the test to any vertex count through `splits(len(Vs) - 1)`, which is needed for the heptagons.
   I reran both on c247310: exit 0, and both logs are identical to the committed ones (timings ignored).
3. **The heptagon handling is sound, and the covering is complete.**
   * **The vertex-at-centre certificate.** For every fan, L11 now certifies strictly that no vertex coincides with the
     fan centre: a squared distance > 0 on the piece minus its open edges, using Cert2.positive. This is the right
     extra condition. Without it, a ray from the centre can be undefined, and that is exactly what happened: on j = -2
     the P fan is centred at S(b), and B = S(b) there.
   * **The three coincidences.** On j = -3 B_R = S(b), on j = -2 B = S(b), and on j = -1 B_L = S(m). Each one is
     certified as an exact identity on its curve: `band_poly` of the coordinate differences reduces to 0 mod the cubic.
     In each case the dropped vertex is adjacent in the CCW list to the vertex it equals (B_R before S(b), B before
     S(b), B_L before S(m)). So the heptagon is the same closed point set as the octagon, and every S1-S4 statement
     about U is unchanged.
   * **Independent check** (`followup_coincidence.py` / `.log`, real nodes, 5 unit intervals, depth 9). The three
     coincidences hold to 1e-57 on exactly those curves and fail off them, with relative gaps of at least 7.3e-4, 3.5e-3
     and 1.3e-2.
   * **Covering.**
     * The region j < -3 is band 0 with its edges q = 0 and j = -3 open. Real nodes with j <= -4 have
       0 < Q < rho_0 tau^-6, so they lie strictly inside; Q is increasing in q at fixed s.
     * j = -3 is now the zero-width piece on R4, which is exactly Qm3 (certified).
     * Then come the curves j = -2..3 and the region j >= 4.
     * Every real node has an integer j, so it lies in exactly one of the nine pieces. Real-node counts per piece at
       depth 9: j <= -4: 1872; curves j = -3..3: 572, 560, 569, 470, 407, 267, 200; j >= 4: 198.
     * 108 = 9 x 12 strict relations, all certified.
   * **Minor wording (C).** The new ystrict docstring says winding 1 holds "directly (no continuity argument)". With the
     three-arc test and no vertex at the centre, winding 2 still needs every arc and the exterior to be exactly 180 deg.
     That is a degenerate collinear configuration, and excluding it still takes the one-line continuity argument (the
     total angle is continuous on a connected piece). The certificate is fine; the sentence is slightly overstated.
4. **C2 is fixed.** `exact_fan_ok` in alpha_proof (D) and crosscontacts (m = -1) is exact at eps = 1:
   * zero tests mod the cubic, and arb signs that count an undecided sign as failure;
   * no vertex equal to the centre;
   * fan triangles and the exterior wedge >= 0;
   * a three-arc split.

   Both scripts pass on c247310. C3 (the vacuous line) is replaced by a real identity check in both cases, and C1 is
   fixed: leftwall_beta3 now exits 1 on failure and writes its log next to itself.
5. **Mutation tests rerun on c247310** (`mutation_followup.log`).
   * All 12 earlier mutations are rejected with exit 1, now including leftwall_beta3.
   * A new mutation of the heptagon step (on j = -3, declare B_R = S(m), which is false) is rejected: the
     exact-coincidence check fails, exit 1.
   * The control (roof raised below the margin) passes.

**Follow-up verdict: all fixes verified. No new issue beyond the docstring wording in item 3.**
