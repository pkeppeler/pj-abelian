# Referee 2: lines/L9/PROOF.md (switch ratio), 2026-12-12

Independent referee (a fresh agent, given the files and the primary sources, not the orchestrator's conclusions).
The scope was everything labelled proved except L11's certificates. The scripts are in `analysis/referee2/`, rerun by the
orchestrator: `crossfam.py` (depth 5 log in `crossfam_d5.log`), `edges.py` (log `edges.log`; the orchestrator
replaced a 10-digit literal for h with the closed form), and `edges2.py`.

## Verdict

Steps A to C and the analytic core of Step D hold up: Theorem I and V, Lemma R, Lemma S, and the sec. 4.4 fill
matching. The main problem is that **(G2c-side), as stated, is not enough**. Lemma T tiles only the inside of one gap.
Building the whole quadrant Q from gaps, integer patches, P0/Y0, the band and the corner needs cross-family inputs. These are
neither stated nor certified. The numerics say they are probably true, but they make a second open input.

## Ranked issues

1. **The global tiling is not covered by (G2c-side).** Missing hypothesis plus missing argument.
   PROOF 154, 232, 247, 264-276; L10 NOTES 302, 649-686.
   * Lemma T proves only that the inside of one seam gap J_ab is tiled.
   * Never proved: Q cap Omega is the union of the gaps G^Y, G^P, G_W, G_W^L (n <= -1), the integer patches Y_n and P_n
     (each bounded by four chains, two from a seam family and two from a wall family), P0 and Y0 (also bounded by the axis
     and by eta = h), and the band, with nothing left uncovered near the corner.
   * L10 302 defers this "region statement" to (G4). 9.2 then redefines (G4) as the statement inside one gap.
   * Missing:
     * (alpha) **cross-family disjointness**: seam-Y hexagons vs top-wall hexagons, and seam-P hexagons vs left-wall
       hexagons. The triple (n, n+1/2, n+1) exists in both families, and both copies share z_{n,n+1}. The four chains of an integer
       patch form a Jordan curve only if these fills are disjoint. (1a) and (1b) are per family.
     * (beta) **clause (2) is too weak**:
       * top-wall hexagons need xi < 1/2;
       * left-wall hexagons need eta < h, and they must lie on the P side;
       * seam-P hexagons need eta < h.
     * (gamma) **same family, different unit intervals**: (1a) + (2) suffice, but the short Jordan-curve argument is not
       written.
   * Numerics (float, depth 7, intervals [-1,0] and [-2,-1]):
     * 0 cross-family overlaps; the only contact is z_{n,n+1};
     * no wall hexagon meets the seam;
     * left-wall chain hexagons approach eta = h from below, with worst excess -5.7e-12 at chain depth 22.
2. **Corner: two-sided localisation of piece labels.** Missing argument, fixable.
   * (C1)/(C2) need level-n pieces both within C lam^n of the corner and no closer than c lam^n.
   * Only the outer bound is stated (L10 320).
   * Fix: use L9 NOTES 4.12 instead. The outer bound gives |D^2 u*| <= C(1 + ln 1/r); integrate along rays to bound
     Du*; Lemma B1 finishes.
3. **LPS Thm 7.2 (C^{1,1} fill).** The statement matches the source, but the source's proof is one sentence, and it is
   exactly the "no Cantor part" property that L9 NOTES 4.2 shows is essential. Say plainly that it is taken from
   LPS as stated, or prove it.
4. **Lemma T: which face the fill lies in.** L10 681. Why is the fill not inside J_am or J_mb?
   * Fix: three C^1 arcs leave z_am: alpha_1(a) along rho_a, alpha_2(a) along -rho_a, and A1 along rho_m. The sector next to
     alpha_2(a) belongs to the inside of J_am, so the fill's sector (rho_a, rho_m) is in D.
   * The wall and Y-side versions are not written out.
5. **Status tags.**
   * PROOF 144 tags P1 (walls) [proved], but it needs P2/P5 at the walls, which depend on the tiling.
   * PROOF 153 tags P4 [proved], but its localisation rests on Lemma T.
   * L10 534 quotes the old (G3) constant 2.17; it should be 6.51 (Thm 5, 8.2). Harmless.
6. **h equals the closed form.** `centre_closure` (Seam.lean:615) assumes I_X(0) = tau X0 and tau I_Y(0) = Y0.
   For the construction these follow from the exact moments (L10 2.0): I_X = tau X0 iff lam K = tau^2, and
   tau I_Y = Y0 iff mu K = 1. Write these two lines.
7. **Stale references.**
   * L10 6.5 cites LPS Thm 6.3/Cor 1.4 for fill uniqueness; PROOF 4.3 supersedes this.
   * PROOF 44 and 248 still say "merge pending CI".

## Answers

* **(i) Lemma T:** inside one seam gap, yes. Checked:
  * hexagon to fill;
  * J_ab is a Jordan curve;
  * the theta-curve cuts, including A2 outside J_am;
  * the vertical-segment argument;
  * accumulation at seam points;
  * coverage.

  Globally, no: issue 1.
* **(ii) Theorem I:** the criterion is correct. Verified outright: P3, P6, P2 on the axis, P2 at Farey contacts, and P2
  across acute gaps (sec. 4.4: Lemma 7.5 + Obs 2.6 force B^- = G^-; the (7.6)-(7.7) uniqueness is elementary). These hold
  only if the global tiling does: P2 at the seam and the walls, P5, |N'| = 0, P1, and the P4 localisation.
* **(iii) Circularity:** none. The true limit u is used only to certify that diag(2,0) is on dGamma_3, via T1 + T4, which
  LPS Thm 1.2 also gives.
* **(iv) Citations:**
  * C2 (CIL) and C3 (Federer) are standard and used correctly.
  * C1 matches LPS v2: Thm 1.2 (same Gamma), Thm 5.5, Defs 5.6-5.8, Thm 7.1, Thm 7.2, Prop 2.8, Lemma 7.5, Obs 2.6 and Sec. 7.2.
  * Pegden-Smart's Gamma is consistent with (G3).
  * "Modulo C1-C3" is accurate for the analytic steps, with the issue 3 caveat.

## Not checked

* L11's certificates.
* The Lean builds: only the statements were read.
* Theorem 2's symbolic identities, the L10 2.0 moments, C^1 matching (L7 Lemma 4), the homogeneity claim in Prop K, and T1 in full.
* The LPS Annals proof of Thm 1.2.
* The cross-family numerics are floating point, depth 7, on two unit intervals only.
