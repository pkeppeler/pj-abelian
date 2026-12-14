# Hardening the cited inputs C1-C3 of lines/L9/PROOF.md (line L13)

> **Note (2026-12-14).** This is L13's working document, kept as written. Where it says an Annals statement is
> "false" or a proof "invalid" or "broken", read it as: an intermediate statement or proof step that we could not
> follow as written. No theorem of the paper is in question. The authors have since confirmed real issues with the
> base cases and one aspect of the adjacency rule, and their Lean formalization, Trellis, contains the corrected
> proof. We now cite Trellis for the Annals results (README, Proof status). The README's wording is the current one.

Branch `claude/line-L13-citations`. Details, proofs and scripts in `lines/L13/`:
`C11_extension.md` (C1(e), with C1(d), C1(f) as by-products), `C1f_full_measure.md`, `C1a_hessians.md`,
`C1a_followup.md` (supersedes parts of `C1a_hessians.md`), `C1bd_C2_C3.md`. All scripts exit nonzero on failure, and all logs are committed.

Risk scale: very low (textbook, hypotheses checked) / low (complete proof here or classical, checked) /
low-moderate (part rests on a long published proof not checked here) / moderate / high.

| item | statement used | where in PROOF.md | published proof | hardening (L13) | residual risk |
|---|---|---|---|---|---|
| **C1(e)** LPS GAFA Thm 7.2 | the fill of an acute gap is C^{1,1} on its closure, Hessian m(C) on each piece, matching our outer pieces to first order on the arcs, no singular part of D(Du) | 4.4 (iii), 4.6, ledger P2g, P3 | **gap**: the C^{1,1} extension is one unargued sentence (and not automatic: a Cantor part is possible a priori) | **new complete proof**, Theorem F: fillers f_g = Q_g + (1/2) sum a_s (d_s^+)^2 make U_k C^{1,1} on the whole convex region with L = 1 + rho/2 uniformly in k; then extend from the dense set of pieces. The 4.4 (ii)/(iii) transport is no longer needed (applied directly to our pieces). Checks: exact anchor, 1681-triple scan, depth-6 recursion on 10 of our gaps (10930 gaps) | **low** |
| **C1(d)** Def. 5.6-5.8, Thm 7.1, sec. 7.2 | hexagon Z, convex; R = Z minus outer triangles, bounded by three arcs; finite-level tiling | Lemma T (A), L10 8-11, ledger Fa, R, FI-* | topology asserted, not argued; selection "successor, not B_k" uses unproved Prop. 4.5 | **new proof**: every gap at every level is a standard configuration (Prop. K: connectedness over circle triples + one exact anchor in Q(sqrt13) + median lemma), convex with right angles (Prop. T, T1), tiled at each level (T2) | **low** |
| **C1(f)** sec. 7.2 | unfilled area shrinks geometrically, full measure | ledger N0, L10 2.4 | structure right; constants rest on unproved Prop. 4.5 / Obs. 6.5-6.6, Obs. 6.5 misapplied, no kappa | **line-by-line check** + **new proof with exact constants**: area(Delta_s)/area(T) = k_s/k_0, area(V)/area(T) = 4/21 (LPS's unproved remark), **kappa = 4k_0/(3(7k_0 + 3 sum k)) > 2/15**; contact-triangle angles in (45, 90) deg | **low** |
| **C1(a)** Thm 1.2 (proved in Annals Thm 1.1/1.2) | every piece Hessian is on dGamma_3: (a1) in Gamma_3 (supersolution, **upper bound**), (a2) not in int Gamma_3 (subsolution, **lower bound**) | ledger P3, Thm V (4.1 step 5) | (a1): Annals secs. 5-10.4, not line-checked. **(a2): the published maximality proof is invalid**: the inductive Claim of Prop. 4.3 (Ford) is **false as stated** (explicit counterexample at q = 3), and Lemma 10.5 (all circles) uses the same scheme with the Ford/Diamond Claims as base cases (`lines/L13/C1a_followup.md` sec. 2) | normalisation pinned (Gamma_3 = Gamma_Annals + I). **Exact certificates** independent of the Annals induction: Ford circles q <= 64 (1260, tile-based); **all Ford circles, all q: proved and refereed** (referee 5's chain induction, written out in `lines/L13/C1a_ford_repair.md` with every case, Lemma 4.2's used values and Lap <= 1 proved for all q, checked for q <= 64; referee 7, ac3e9ee: correct, fixes F1-F5 applied); **diamond circles, all k:** direct proof in `analysis/diamond_orch/DIAMOND.md` (orchestrator, 5b4cb5b, unrefereed; as Annals Prop. 4.7 says); and a **tile-free certificate** (torus least action for (a1); periodic web + finite cells + burning + Annals Lemma 4.4 for (a2)) for all 51 gasket circles of curvature <= 150, Diamond circles included; mutation-tested. Band: LPS-free (L9) | (a1): low-moderate. (a2) Ford, all q: low (proved, refereed). (a2) diamond, all k: low (direct proof, refereed by referee 7 part D, 29b20dd; Annals Lemma 4.5/4.6 inputs proved for all k there). **(a2) for the infinitely many uncertified non-Ford, non-diamond circles (Annals Lemma 10.5; line L20): moderate-high; the lower bound h_inf >= h is conditional on it** |
| **C1(b)** Thm 5.5 | Apollonian arcs strictly convex, C^1, rectifiable | Fa, R, P5, L10 9.2, Lemma T | depends on Thm 5.4, which uses unproved Prop. 4.5 | **cross-linked**: arcs are de Rham curves (L12 Thm 1; de Rham 1947); C^1, strict convexity, length: L12 Thm 4(a), Lemma 3. Theorem F defines arcs this way and proves consistency (Prop. K), so LPS's Def. 5.1/Thm 5.3/5.5 are no longer used | **low** |
| **C1(c)** Prop. 2.8 | C^{1,1} + Hessian in dGamma a.e. => viscosity | 4.1 step 5 | LPS write half | already replaced by L9 NOTES 4.1 (Jensen, CIL A.3) | low (unchanged) |
| **C2** CIL 1992 | Lemma 3.1 (penalisation), Thm 3.2 (theorem of sums, X <= Y), [Lemma A.3] | Step B (L9 NOTES 2.6), Thm V | textbook | **pinned** (Bull. AMS 27 (1992) 1-67, arXiv math/9207212; statements checked against the source); hypotheses verified for our comparison; the "semijet = test-function equivalence" input is **removed** (3-line argument with quadratic test functions suffices) | **very low** |
| **C3** Federer 2.10.25 | a.e. line meets N' n K countably | 4.1 step 1 | textbook (side hypothesis: Y boundedly compact or sigma-finite; both hold) | **pinned**, hypotheses checked (k = 0, m = 1, Y = R); **elementary replacement**: Banach indicatrix theorem for each rectifiable curve | **very low** |

**Confirmed risk (2026-12-13, referee 10, `docs/referee_10.md`):** Annals Lemma 10.2 is false as stated, and the
proof of Lemma 10.3 is invalid in three of four cases (L23, `lines/L23/`; confirmed by hand and by independent code). The statement of Lemma 10.3 holds for
c <= 1500 (three implementations). So both (a1) (Lap g_C <= 1) and the Laplacian pattern used for (a2) rest on a
broken proof for general circles with c > 1500; repair line L24. Referee 11 (`docs/referee_11.md` sec. 3) shows that
(a2) uses only the LOWER bound Lap >= 3 - k - 1[cent] (L24's R3) and Lap >= 1 on the web; Lap <= 1 matters only
for (a1).

**Largest remaining risk (revised after referee 11): Annals Lemma 10.3 (above), not (a2)'s structure.** C1(a)(a2),
maximality of the Annals odometers, now has a refereed proof for every circle given cited Annals inputs:
- L20's Lemma A and Theorem R (referee 8);
- L21's P1 (referee 9), P2 and P3 (referee 11, PASS WITH FIXES, no fatal error);
- Lemma BR' (referee 8b), which needs only finite stable sets.

The cited inputs are listed in `docs/referee_11.md` sec. 3: Lemma 7.3 and its proof claims, Thm 7.4, the sec. 9
restriction, the lower bound of Lemma 10.3, Lap >= 1 on the web, Lemma 10.1 and the growth of g_C. L23 is
line-checking them. Lemma 10.1 is correct; the web remark is correct after a small fix; Lemma 7.3 and Thm 7.4 are true to c <= 1500
[cert, L23 f16e823] with proofs correct up to fixable gaps (c.isolatetwin edge part repaired; c.doubledecomp's triple
part ill-posed in 816 cases but every use in Lemma 7.3 holds). (a2) itself is certified to c <= 600 by two independent odometer checks. Earlier history:
The published proof has a genuine gap
(`lines/L13/C1a_followup.md`). For Ford circles the gap is closed for all q (`lines/L13/C1a_ford_repair.md`, chain
induction of referee 5; refereed by referee 7, ac3e9ee). Diamond circles: direct proof in `analysis/diamond_orch/DIAMOND.md`
(orchestrator, 5b4cb5b; refereed by referee 7 part D, 29b20dd, which also proves its Lemma 4.5/4.6 inputs for all k). The lower bound of the Main Theorem
depends on it; the upper bound does not. Also resting on published proofs: C1(a)(a1) existence (Annals secs. 5-10.4);
the median lemma (LPS 4.3, a complete published computation, used once and checked); CIL Thm 3.2 (textbook).

**Referee 4** (`docs/referee_4.md` on the main branch) audited Theorem F: no A, one B (corner orientation in T1, fixed),
seven C (fixed: numbering, chord rule as hypothesis, arcs defined as de Rham curves, D1 citations, script caveats, one
more LPS misprint).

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
`ford_odometer_cert.py` (exact), `odometer_cert_general.py` (exact, tile-free), `gasket_circles.py`, helper `lpsgap.py`.
