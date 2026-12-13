# Hardening the cited inputs C1-C3 of lines/L9/PROOF.md (line L13)

Branch `claude/line-L13-citations`. Details, proofs and scripts in `lines/L13/`:
`C11_extension.md` (C1(e), with C1(d), C1(f) as by-products), `C1f_full_measure.md`, `C1a_hessians.md`,
`C1bd_C2_C3.md`. All scripts exit nonzero on failure, and all logs are committed.

Risk scale: very low (textbook, hypotheses checked) / low (complete proof here or classical, checked) /
low-moderate (part rests on a long published proof not checked here) / moderate / high.

| item | statement used | where in PROOF.md | published proof | hardening (L13) | residual risk |
|---|---|---|---|---|---|
| **C1(e)** LPS GAFA Thm 7.2 | the fill of an acute gap is C^{1,1} on its closure, Hessian m(C) on each piece, matching our outer pieces to first order on the arcs, no singular part of D(Du) | 4.4 (iii), 4.6, ledger P2g, P3 | **gap**: the C^{1,1} extension is one unargued sentence (and not automatic: a Cantor part is possible a priori) | **new complete proof**, Theorem F: fillers f_g = Q_g + (1/2) sum a_s (d_s^+)^2 make U_k C^{1,1} on the whole convex region with L = 1 + rho/2 uniformly in k; then extend from the dense set of pieces. The 4.4 (ii)/(iii) transport is no longer needed (applied directly to our pieces). Checks: exact anchor, 1681-triple scan, depth-6 recursion on 10 of our gaps (10930 gaps) | **low** |
| **C1(d)** Def. 5.6-5.8, Thm 7.1, sec. 7.2 | hexagon Z, convex; R = Z minus outer triangles, bounded by three arcs; finite-level tiling | Lemma T (A), L10 8-11, ledger Fa, R, FI-* | topology asserted, not argued; selection "successor, not B_k" uses unproved Prop. 4.4 | **new proof**: every gap at every level is a standard configuration (Prop. K: connectedness over circle triples + one exact anchor in Q(sqrt13) + median lemma), convex with right angles (Prop. T, T1), tiled at each level (T2) | **low** |
| **C1(f)** sec. 7.2 | unfilled area shrinks geometrically, full measure | ledger N0, L10 2.4 | structure right; constants rest on unproved Prop. 4.4 / Obs. 6.4-6.5, Obs. 6.4 misapplied, no kappa | **line-by-line check** + **new proof with exact constants**: area(Delta_s)/area(T) = k_s/k_0, area(V)/area(T) = 4/21 (LPS's unproved remark), **kappa = 4k_0/(3(7k_0 + 3 sum k)) > 2/15**; contact-triangle angles in (45, 90) deg | **low** |
| **C1(a)** Thm 1.2 (proved in Annals Thm 1.1/1.2) | every piece Hessian is on dGamma_3 (in cl, not in int) | ledger P3, Thm V (4.1 step 5) | Annals: Ford circles explicit (sec. 4.2, short); general circles ~40 pp. (secs. 5-10) | normalisation pinned: **Gamma_3 = Gamma_Annals + I**, same circle; (a2) from maximality written out with the one-sided witness convention. Ford families (P, Y, walls, integer pieces): **exact certificate for all 490 Ford circles with q <= 40** (Lemma 4.1 consistency, Lap <= 1, boundary = 1, finite rigidity by burning, our witnesses Lap <= 3; mutation-tested). Two Annals defects found: a false pointwise inequality in Prop. 4.3's reduction (claim true, fixed); a presentation gap in the Claim's Cases 2-3 (not fixed in general). Band: LPS-free (L9). Gasket circles: **pinned** to Annals Thm 1.2; no reduction to the Ford case exists | **low-moderate** (gasket circles; Ford q > 40) |
| **C1(b)** Thm 5.5 | Apollonian arcs strictly convex, C^1, rectifiable | Fa, R, P5, L10 9.2, Lemma T | depends on Thm 5.3, which uses unproved Prop. 4.4 | **cross-linked**: arcs are de Rham curves (L12 Thm 1; de Rham 1947); C^1, strict convexity, length: L12 Thm 4(a), Lemma 3. Theorem F defines arcs this way and proves consistency (Prop. K), so LPS's Def. 5.1/Thm 5.3/5.5 are no longer used | **low** |
| **C1(c)** Prop. 2.8 | C^{1,1} + Hessian in dGamma a.e. => viscosity | 4.1 step 5 | LPS write half | already replaced by L9 NOTES 4.1 (Jensen, CIL A.3) | low (unchanged) |
| **C2** CIL 1992 | Lemma 3.1 (penalisation), Thm 3.2 (theorem of sums, X <= Y), [Lemma A.3] | Step B (L9 NOTES 2.6), Thm V | textbook | **pinned** (Bull. AMS 27 (1992) 1-67, arXiv math/9207212; statements checked against the source); hypotheses verified for our comparison; the "semijet = test-function equivalence" input is **removed** (3-line argument with quadratic test functions suffices) | **very low** |
| **C3** Federer 2.10.25 | a.e. line meets N' n K countably | 4.1 step 1 | textbook (side hypothesis: Y boundedly compact or sigma-finite; both hold) | **pinned**, hypotheses checked (k = 0, m = 1, Y = R); **elementary replacement**: Banach indicatrix theorem for each rectifiable curve | **very low** |

**Still resting only on a published proof not checked here:** C1(a) for gasket circles (Annals Thm 1.2, general
construction), and for Ford circles with q > 40 (Annals sec. 4.2, with the presentation gap in Prop. 4.3's Claim);
the median lemma (LPS 4.3, a complete published computation, used once and checked); CIL Thm 3.2 (textbook).

**Corrections to PROOF.md that a maintainer may want** (not made: L13 edits only its own files):
* 0.1 (a) / 4.6 / 6 (e): the C^{1,1} flag can point to `lines/L13/C11_extension.md` Theorem F.
* 4.4 (ii)-(iii) can be shortened: Theorem F applies directly to our outer pieces, given 4.4 (i).
* 6 (f): kappa = 2/15 explicit; 4/21 is now proved (as area(V)/area(contact triangle)).
* 6, C2: "test-function/semijet equivalence" is not needed.
* LPS Lemma 7.4 misprint (tr B for tr B - 2) joins the list of LPS text defects.

**Mathlib** (details in `C1bd_C2_C3.md` sec. 5): Rademacher, Hausdorff measure and BV are available; viscosity theory,
Alexandrov's theorem, the coarea inequality and the Jordan curve theorem are not. Theorem F is formalisable in a few
months if the topology is done by convex geometry (every set is an explicit union of triangles and convex caps), avoiding
Jordan. C2 is the dominant cost.

**Scripts** (`lines/L13/`): `anchor_exact.py` (exact), `omega_scan.py`, `fill_c11_check.py` (depth 6),
`ford_odometer_cert.py` (Q = 40, exact), helper `lpsgap.py`.
