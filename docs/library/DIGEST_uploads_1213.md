# Digest: six uploaded papers read for L14, L15, L16 (2026-12-13)

Written by a reading agent of the orchestrator from the full texts the user uploaded (not committed). Quotes are
short; page numbers are the arXiv versions named. Spot-checked by the orchestrator (FL p.10 and 1.9 rule; Melchionna
Lemma 4.4); everything else as reported. The orchestrator's own reading of the Annals, 1105.0111 and CPS 2008 is in
FINDINGS.md (2026-12-13).

Sources: text conversions of the uploaded PDFs. Page numbers are the printed page numbers of the arXiv versions named
in each heading. Quotes are verbatim, apart from math symbols the conversion garbled. "(Ours)" marks reasoning or
arithmetic that is not in the paper. Conventions differ: Melchionna and our notes use Lap v <= 3 (sandpile heights),
Bou-Rabee uses Lap g <= 0 on the F-lattice, LP use Gamma(Z^d) = closure of the stabilising Hessians.

## 1. Friedrich, Levine, "Fast simulation of large-scale growth models" (arXiv:1006.1003v2)
Setting: abelian stack model (rotor-router, IDLA, low-discrepancy stacks). Not the BTW sandpile.
- [L14] Thm 1 (p.7) characterises the odometer: sigma* <= 1, finite support, sigma* = 1 on the support, top rotors acyclic
  on the support. "A useful mnemonic for Theorem 1 is "no hills, no holes, no cycles."" Lemma 2 (p.8) is the least action
  principle (upper bound); Lemma 3 (p.8) is the matching lower bound. Same certify-any-guess logic as L14's burning test.
- [L14] Algorithm, sec. 4 (pp.10-13): apply the approximate odometer u1 in one pass, then "annihilation" (fire hills,
  unfire holes), then reverse cycle-popping. "The running time depends on the accuracy of the approximation, but the
  correctness of the output does not." (p.10). The seed may be above or below the truth. On p.12: "it is much faster to
  fire hills and unfire holes in tandem".
- [L14] Multiscale annihilation, sec. 6.1 (pp.16-17): in substep i each hill/hole moves until it cancels or reaches
  G_i = (L_i Z x Z) u (Z x L_i Z); "We used L1 = 1 and Li+1 = ⌈1.9 Li⌉"; a final pass with G = empty. Observed runtime
  about N log N for rotor-router (Table 1, p.18) and N^1.5 for IDLA (Table 2, p.21), against N^2 step by step.
- [L14] Seed, sec. 5 (pp.13-15): the divisible-sandpile odometer is approximated by |z|^2 + N a(z) with exact
  potential-kernel values for |z| < 100 (precomputed exactly as rationals in 1 and 1/pi) and the asymptotic expansion
  (11) elsewhere, rounded to the nearest integer (eq. (12), p.15). Closed form per cell, so the seed is O(#cells).
- [L14] Table 1 (p.18): ||u1 - u||_1 / N stays 1.3-1.7 for N = 2^10..2^36, while max|u1 - u| grows from 6 to 353. On
  ||u1 - u||_1: "This quantity is certainly a lower bound for the running time of our algorithm." Fig. 5 (p.16): the sign
  pattern of u1 - u changes completely between N = 100000, 100100, 100200.
- [L14] Sec. 7 (p.26): "Using Lemma 2.3 of [17], it should be possible to characterize the sandpile odometer function in a
  manner similar to Theorem 1." Recurrent configurations replace acyclic rotors; "The remaining challenge would then be
  to find a good approximation to the sandpile odometer function." This is L14's programme. FL give no sandpile code.
- [L14, weak] p.24: a refined seed from a linear program with a "warped" Laplacian gave "some modest speedup with this
  kind of approach, but not enough to justify the additional complexity."
- [L16, weak] Rotor diff(N) (pp.18-20) is noisy in N. A systematic O(1) part disappears after re-centring at the
  putative centre of mass, which depends on the rotor convention. Rotor model only, and no theory for the residual noise.

## 2. Dhar, Sadhu, Chandra, "Pattern formation in growing sandpiles" (arXiv:0808.1732v1)
Setting: directed F-lattice and Manhattan lattice, single source, checkerboard background. Not the identity and not the
undirected square lattice. A physics paper: heuristics and numerics, no proofs.
- [L15] Interface rule (p.2, eq. (3)): with φ quadratic in each periodic patch, Q' = Q + (1/2)(ρ' - ρ) l_perp^2, i.e. the
  Hessian jump across an interface is rank one along the normal, of size = density jump. "As the derivatives of φ are
  also continuous across the boundary, the boundary between two periodic patches must be a straight line".
- [L15] Junction rule (p.2, eqs. (4)-(5)): where n patches meet along straight interfaces at angles θ_j,
  Σ_j (ρ_{j+1} - ρ_j) e^{2iθ_j} = 0. "For n = 3, with ρ1 ≠ ρ2 ≠ ρ3, this equation has only trivial solutions [...]
  Hence, only n ≥ 4 are allowed." (Ours: an equivalent form is Σ_j t_j n_j n_j^T = 0, t_j = trace jump, n_j = normal.)
- [L15/L16] p.2: "Typically inside a patch the heights are periodic in space, and there are few defect-lines, which move
  with N, but do not change the macroscopic density". Heuristic (p.2): a cubic term in φ would force defect lines at
  spacing ~N^{1/6}, so φ is at most quadratic in a patch.
- [L14] p.3: the pattern is selected by "a version of the principle of minimum dissipation: It is a stable state reached
  by minimum number of toppling." (least action). Also p.3: φ = 0 outside forces all multipole moments of Δρ to vanish.
- [L15] pp.3-4: patches are labelled by integers (m, n) that change by ±1 across horizontal/vertical/diagonal interfaces
  (eqs. (9)-(11)). The linear parts D = d + ie satisfy discrete Cauchy-Riemann equations (19) and a discrete Laplace
  equation (20) on the patch adjacency graph (a 4π wedge of the square lattice), with asymptotics (22). Solved only
  numerically: "We have not been able to find a closed-form formula for Dm,n." (p.4); d_{1,0} = 0.5000 and
  d_{2,1} = 0.6464 against exact 1/2 and 1 - 1/(2√2). A continuum analogue of L15's propagation of linear parts through
  the contact graph. There are no integer (finite-N) data.
- [L16, weak] p.3: the threshold N_b for a toppling at distance b gives √N_b = 10.770, 49.436, 98.894, 297.798 for
  b = 10, 50, 100, 300 (the √ is displaced in the conversion). They only say "Clearly the boundary distance b tends to √N".
  (Ours: b - √N_b = -0.77, 0.56, 1.11, 2.20, which drifts.) No finite-size theory.

## 3. Melchionna, "The sandpile identity element on an ellipse" (arXiv:2007.05792v2)
Setting: identity on E_{A,k} = {x in Z^2 : x^T A x / 2 < k}, where A is a peak of Gamma (Gamma+, Def 2.5, p.7) with
det A > 0. Undirected square lattice: the paper closest to our problem.
- [L14/L16] Sec. 3 (p.11): the identity is Lap v, where v is the pointwise-minimal v: Z^2 -> Z with Lap v <= 3 on E and v >= 0
  off E (eq. (1)). Prop 7: the min of two Lap<=3 functions is Lap<=3. Prop 8: v is recurrent. This is our U* formulation.
- [L14/L15/L16] Def 2.6 (p.8) and Prop 5 (p.9): v is a "recurrent function" on X (a maximum principle against every w with
  Lap w <= 3 on Y ⊂ X) iff Lap v restricted to X is a recurrent sandpile (no forbidden subconfiguration). In the proof of
  Lemma 4.4 (p.14): "since o and v are both recurrent on EA,k , we have sup |o − v| ≤ sup |o − v|" (over E, then ∂E).
- [L16/L14] Lemma 4.4 (p.14): some recurrent witness o for A has sup_E |v - o| <= h(A)^2 √k + o(√k), with h explicit in the
  eigenvalues. The semi-axes are sqrt(2k/λ_i), so this is an O(R) error on an odometer of size R^2, i.e. first order.
  It is the only proved pointwise bound for an abelian identity in these six papers. It works because one pattern fills
  the ellipse and the boundary mismatch q_A + b.x - k is O(R).
- [L15] Thm 4.3 (p.13): for r(k) = o(k^{1/4}) and r >= 3|V|^3, lim sup f(k,A) k^{1/4}/r(k) <= C g(A), where f is the
  fraction of non-r-good points. Def 4.2 (p.13): r-good means v = o(x+y) + z.x + w on B_r(x0), y, z in Z^2, w in Z.
  "The rate of k1/4 [...] is a result of the O(√k) difference between the identity element's odometer function (v) and the
  integer superharmonic witness (o)" (p.13).
- [L15] Lemma 4.5 (p.18) = Pegden-Smart [PS20] Lemma 14. If v is recurrent in B_R, R >= C|V|^3, and
  ψ = o - (|V|^2/(2R^2))|x - y|^2 + k touches v from below at 0 in B_R, then 0 is C^{-1}R-good. This is the proved
  mechanism that forces exact patches.
- [L15] Prop 6 (p.9, from LPS Annals): o_A = q_A + b.x + ρ_A + c, with ρ_A periodic under V Z^3. The tiles T + Vz each have 6
  neighbours and Lap o_A = 3 on tile boundaries. "The size of a tile is given by (Tr(A) − 2)^{-1}" (p.10), which matches
  L15's det(lattice) = curvature. On p.15 the linear part is reduced by integer vectors ("we take |b1| ≤ 1/2 and
  |b2| ≤ 1/2"), consistent with L15's coset law.
- [L15/L16] Observations, unproved: "some 1-dimensional noise on the interior" (p.12). Non-peak A gives stripes (Fig. 6,
  p.10). For the circle (A = I, a limit of peaks; Fig. 10, B_1152): "a constant background of ∆v = 2, with some
  line-shaped defects"; horizontal and vertical lines carry heights 1 or 3, diagonal lines carry 0 (p.23).
  Off-centre ellipses (p.22, Fig. 3): Thm 4.3 still holds "with different, weaker constants". Open (p.23): "explorations
  of the rates at which stripes appear".
- [none] Nothing on rectangles, on exact finite-size features, or on where the defect lines sit.

## 4. Levine, Peres, "Laplacian growth, sandpiles and scaling limits" (arXiv:1611.00411v1, survey)
- [L14] p.3, eq. (4): least action principle, u(x) = inf{w(x) | w: V -> N, s + Lap w <= deg - 1}. pp.4-5: divisible
  version (6) and Lemma 2.2: odometer = (least superharmonic majorant of the obstacle γ) - γ.
- [L14, contrast] Thm 2.3 (pp.8-9, from [48]): for the divisible sandpile from a point source,
  u_∞(x) = m g(x) + |x|^2 - m g(r e1) - r^2 + O(1). An O(1) pointwise error, obtained by the obstacle method. It is for
  the divisible model; the survey states no analogue for the abelian sandpile.
- [L14/L15] Sec. 6 (pp.21-22): Pegden-Smart weak-* convergence (Thm 6.1) and the limit least action principle (28):
  u = inf{w | w >= -G, D^2(w + G) in Γ(Z^d)}, in the viscosity sense. Γ(Z^2) = slope-1 cones over the Apollonian band
  packing (Fig. 7, p.22). No rate.
- [L16] Fig. 8 (p.23): identity of the n x n grid with wired boundary, n = 198 and 521. Pictures only. Open problem (3)
  (p.27): "Understanding the scaling limit of the sandpile identity elements (Figure 8) is another appealing problem,
  solved in a special case by Caracciolo, Paoletti and Sportiello [13]."
- [L15] Open problem (4) (p.27): the maximal elements of Γ(Z^2) are the circles of the Apollonian band packing, so "each
  maximal element of Γ(Z2) is a matrix with rational entries".
- [none] Thm 4.1 (p.11, new in the survey): the rotor aggregate is within C log r of a ball. The technique (odometer
  gradient bounds, Lemmas 4.3-4.12) is for rotors and is not applied to sandpiles.

## 5. Bou-Rabee, "Integer superharmonic matrices on the F-lattice" (arXiv:2110.07556v2)
Setting: the directed F-lattice, not Z^2. Skimmed: abstract, secs. 1-2, 3.1, 6.1, 6.4, 9.
- [L15, (i)] Thm 1.1 (p.3): A is integer superharmonic iff (1/2)[[s-t, s+t],[s+t, t-s]] - A is PSD for some s, t in Z;
  ∂Γ_F is cones over an overlapping circle packing (a "Kleinian bug"), not Apollonian. Thm 1.2 (p.4): the hyperbola where
  two cones meet lies on ∂Γ_F. Thm 1.3 (p.5): "there exists two distinct odometers" for each rational point M(n,d),
  periodic on L'(n,d), where L(n,d) = {v : M v in Z^2} is doubled along the kernel when n + d is odd.
- [L15, (i)] p.4: on Z^2 "the square lattice odometers were also later shown to have a strong uniqueness property
  [PS20]". p.9: LPS proved maximality "using the fact that their Laplacians have a 'web of 0s', an infinite connected
  subgraph of 0s"; on the F-lattice there is no web and "no hyperbola odometer is maximal", yet these odometers are recurrent.
- [L15, (i)] p.5, a lattice-independent argument: "if g were recurrent but not on the boundary of ΓF there would exist an
  integer superharmonic f ≥ g + δ|x|2", which contradicts sup_{B_n}(g - f) >= g(0) - f(0). So recurrent => A in ∂Γ.
- [L15] Prop 6.2 (p.37, from HLM+08): g is recurrent iff every nonempty induced subgraph is "allowed" for s = Lap g + 1 (a
  burning-type criterion). The recurrence proofs (Lemmas 6.13-6.16, 9.3, pp.46-77) sweep vertical lines left to right.
- [L15] Secs. 5, 7-8: tile odometers are glued along "zero-one boundary strings" (adapted from LPS17). These are
  tile-gluing devices, not the CPS defect strings.
- [L16, weak] Remark 1 (p.6): q_k(n) = ⌊(k-1)n^2/(2k)⌋ holds "only for k ≤ 7, but this is false for k ≥ 8": an exact
  lattice count whose floor formula fails beyond a small range. A curiosity only.
- [none] p.2: "the weak-* limit of the sandpile identity on ellipsoidal domains is constant [Mel20]" (on the F-lattice).
  Nothing on rectangles, finite size or rates. A Julia implementation of the recursion is in the arXiv upload (p.7).

## 6. Kalinin, Shkolnikov, "Tropical curves in sandpile models" (arXiv:1502.06284v10)
Setting: the all-3 state <3> on a convex domain plus a few grains. The limit is a tropical (piecewise linear) series.
Not the identity. Skimmed: secs. 1-4, 6, 8, 11.
- [L15] Thm 1 (p.6): deviation sets converge (Hausdorff) to the tropical curve C(f_{Ω,P}), and h H -> f_{Ω,P} (Remark 6.3,
  p.24). Balancing (p.6): "for every vertex, the sum of outgoing primitive vectors along the adjacent edges is zero when
  counted with the corresponding multiplicities."
- [L15] p.7: "each rational direction (p, q) ∈ Z2 is represented by a pattern, so-called soliton or (p, q)-string, and a
  soliton moves changeless when applying sandpile waves". Thm 2 (p.27, proved in [22], CMP 2020): the n-smoothings (Def
  8.1, p.27: least superharmonic G with F - n <= G <= F, G = F off a finite neighbourhood) stabilise for
  min(0, p1x + q1y), for the unimodular triad min(0, p1x + q1y, p2x + q2y + c1) with p1q2 - p2q1 = 1, and for the node.
  Remark 8.10 (p.28): the smoothing changes F only within N h of the corner locus, "N is an absolute constant, depending
  on the slopes". So existence of CPS-type strings is proved, but only on the trivial (all-3) background.
- [L15] Junctions: at a unimodular corner the trailing edge follows "the sum of primitive vectors in the directions of
  the sides of the corner" (p.10). Vertices are smooth (SL(2,Z) image of min(x, y, 0)) or nodes (min(x, y, 0, x+y))
  (Def 8.7, p.28). A doubled edge is "a superposition of two, i.e. a multi-soliton" (p.18). Multi-solitons "are not yet
  developed" (p.11).
- [L14] Proof architecture (pp.3, 20-21). Upper bound: the floored rescaled continuum series, by least action (Prop 4.8,
  p.21, with "proper roundings", Def 4.1, p.20). Lower bound: an explicit state of solitons and triads, relaxed by
  slightly fewer waves: "by sending a slightly smaller number of waves each time, we ensure that we stay within this
  framework" (p.3). No rate.
- [L15] Rigidity (pp.23-24): Duffin's estimate gives |second differences| < 1 on harmonicity regions of size γ/h, and
  "Since the toppling function is integer-valued, we have the vanishing of all second derivatives on globally observable
  harmonicity regions." Lemma 6.2 (p.23): if H_ψ <= c, the deviation set moves by at most c h.
- [L16] Sensitivity (p.7): for special point configurations, "For different roundings of p1 , . . . , pn with respect to
  hZ2 we can obtain drastically different pictures"; "the susceptibility of a sandpile is very dramatic". The only exact
  finite-size formula is a toy case (p.10): one grain on the square, H(q) = min(ρ_h(q), ρ_h(p)).
- [L16] Open (p.3): "The next big step would be to explain how exactly the movement of tropical curves is responsible for
  the mass exchange and translation of quadratic patterns" (e.g. "in the scaling process of the identity element").
  Pointer (p.32): Lang-Shkolnikov [23, 24] show tropical curves are "linear" flows on the sandpile group, while quadratic
  patches appear in "quadratic" flows (not read here).

## Cross-cutting questions
(i) Maximality / integer superharmonic matrices / Apollonian band. Melchionna Def 2.5, Prop 4, Prop 6 (pp.7-10) restate
LPS (peaks, Γ = Θ, tiles); LP p.22 and p.27 (rational peaks). Bou-Rabee: maximality via the web of 0s (p.9);
recurrent but non-maximal odometers at non-peak boundary points (F-lattice, pp.5, 9); recurrent => boundary (p.5);
uniqueness on Z^2 [PS20] (p.4). DSC and FL: nothing (DSC predates LPS).
(ii) Identity on rectangles. Only LP Fig. 8 (pictures, p.23) and LP open problem (3) (p.27); KS p.3 calls the scaling of the
identity open. Melchionna treats ellipses only. None of the six papers treats rectangles.
(iii) Convergence rates. Melchionna: O(√k) = O(R) pointwise (Lemma 4.4) and k^{-1/4} for the bad fraction (Thm 4.3), both
for peak ellipses. LP: O(1) for the divisible sandpile (Thm 2.3), O(log r) for rotors (Thm 4.1). KS: convergence without a
rate. FL, DSC, Bou-Rabee: none.

## Actionable for L14
1. Make the correction two-sided instead of proving the margin safe. Following FL sec. 4 (pp.10-13): seed by nearest
   rounding, topple cells with Lap > 3, then run the burning test and peel the survivors (subtract 1_A) until none
   survive. L16's hs.c already does this on the half-strip, and L16 Lemma P proves it exact for any guess. FL p.12: doing
   both directions in tandem is "much faster". With this, no margin needs to be provably safe.
2. Use Σ|U - V| as the cost model (FL p.18: a lower bound on run time) and map U - V on solved widths (FL Fig. 5, p.16).
   (Ours, from results/seed_runs.jsonl, W = 4800 margin 0: seed_minus_U mean -604, min -836645, so a few regions may
   dominate. Seed construction took 304 s against 52 s of toppling; FL's seed is a closed form per cell, eq. (12).)
3. If toppling time dominates, try FL's multiscale sweep (sec. 6.1, pp.16-17): push excess onto a sparse line grid G_i,
   L_{i+1} = ceil(1.9 L_i), before the global sweeps.
4. (Ours, untested.) In patch interiors, seed with exact LPS witnesses plus the coset-law linear part (L15), as FL use
   exact kernel values where the asymptotics fail (p.15). Only beta, known to about one lattice unit, is uncertain there.
5. Error bounds: the only proved first-order bound here is Melchionna Lemma 4.4 (p.14), via sup|U - o| <= sup_∂|U - o| for
   two recurrent functions. (Ours: recurrence passes to subsets, since a forbidden set inside Y is forbidden in X, so this
   holds on any subregion Y of the rectangle, for any LPS witness o plus an integer affine function.) It makes a margin
   safe on Y only if |U - o| is known on ∂Y, and no paper says how to get that for the rectangle.

## Actionable for L15
1. Straight interfaces vs point contacts. For each adjacent pair, test whether A_i - A_j has rank one. DSC eq. (3) (p.2)
   implies that a C^1 straight interface has a rank-one jump t n n^T, with n normal to the interface. L15's isolated
   contact points z need A_i - A_j nonsingular. At junctions of straight interfaces, test Σ_j t_j n_j n_j^T = 0 (DSC
   eqs. (4)-(5), p.2; three patches cannot meet if all jumps are nonzero).
2. Creases as smoothings. L15's "crease = local least fill" is the periodic-background analogue of KS's n-smoothing (Def
   8.1, p.27). KS Thm 2 and Remark 8.10 (pp.27-28) prove bounded width for primitive edges, unimodular triads and nodes
   on the all-3 background; doubled edges are multi-solitons (p.18). Test: is beta_j - beta_i primitive in M_A (single
   string) or a multiple (multi-string), and does crease width depend on it? Check triple junctions of creases against
   momentum conservation (KS balancing, p.6; CPS rule in docs/library/KINKS.md).
3. "Other" Hessians (radius < 0, or circles not in the packing). By Bou-Rabee's p.5 argument, a recurrent function with
   periodic quadratic growth A has A in ∂Γ. So test (a) recurrence of each such pattern's periodic extension on large
   boxes (burning test; Melchionna Prop 5, Bou-Rabee Prop 6.2), and (b) whether A lies on a cone side of ∂Γ. A
   non-recurrent extension means the patch exists only because of its surroundings. Precedents: Bou-Rabee's recurrent,
   non-maximal hyperbola odometers, with two odometers per Hessian (pp.5, 9). Compare L15's 6 tangency-point patches
   that carry two patterns.
4. Minimum patch sizes: the Pegden-Smart touching lemma (Melchionna Lemma 4.5, p.18) is the proved reason U is an exact
   witness on a ball of radius ~R/C wherever a lowered witness touches it. It could certify such sizes if needed.
5. For continuum linear parts, DSC (eqs. (12)-(22), p.4) solve a discrete harmonic system on the adjacency graph. This
   is a model for predicting all pieces' g from the Hessians. They found no closed form, even with two densities.

## Actionable for L16
1. No paper gives a finite-size correction, a rate, or an exact formula for any identity feature (see Nothing found).
2. The (N1) gap (L16 NOTES sec. 4.3: an O(L) error at one axis point) has the same shape as Melchionna Lemma 4.4: an
   O(R) error from recurrence comparison plus an O(R) boundary mismatch. (Ours: by L14 item 5, (N1) reduces to a region
   Y holding the axis point, a witness o (e.g. P0 or Y0 plus an integer affine part) and an O(L) bound on |U - o| on ∂Y.
   For the whole cap this fails, because P0's witness is off by order L^2 on the sink row. No paper addresses this.)
3. Erratic offsets. KS (p.7) treats extreme sensitivity to rounding as intrinsic, and DSC (p.2) describes defect lines
   that "move with N". FL (pp.19-20) traced a systematic O(1) rotor offset to a centring convention. (Ours, by analogy:
   check that L16's even/odd W split in X(W) is not a centring artifact.)
4. Read next (cited, not in this batch): Caracciolo-Paoletti-Sportiello 2008, J. Phys. A 41 495003 (identity, special
   case, per LP p.27); Pegden-Smart 2020, Ann. Henri Poincaré 21 (touching lemma, uniqueness); Lang-Shkolnikov 2019,
   PNAS 116 "Harmonic dynamics of the abelian sandpile" (how patterns move with scale; KS pp.3, 32).

## Nothing found
- No convergence rate for the abelian identity on rectangles or squares, and none for the BTW odometer against its
  continuum limit in general. Only Melchionna's peak-ellipse bounds, LP's divisible O(1) and the rotor O(log r).
- No finite-size correction or exact formula for the band, cap or switch row, or any other feature of the identity on
  rectangles. LP only shows pictures (p.23).
- No result at all on the identity on rectangles (Melchionna: ellipses; Bou-Rabee: F-lattice ellipsoids via [Mel20]).
- No proof that CPS strings exist on a nontrivial periodic background (KS/[22]: all-3 background only), and no rule for
  which primitive direction appears.
- No rule for the integer linear parts (beta, gamma) of patches at finite size, and nothing on half-integer contact
  points. Melchionna only normalises b mod Z^2 (p.15).
- No vertex rule for Apollonian patches that touch at points: DSC's rule needs straight C^1 interfaces.
- No BTW-sandpile version of FL's algorithm and no bound on its run time. FL's speedups are measured on rotors/IDLA only.
- DSC and FL: nothing on Γ, maximality or the Apollonian structure. KS: nothing on Γ. Bou-Rabee: nothing for Z^2 beyond
  citing LPS and PS20.
- Nothing that would make a fixed margin provably safe for L14.
