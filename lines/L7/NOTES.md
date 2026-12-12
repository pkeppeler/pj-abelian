# L7 running log: derivation of the seam chain

Labels as in derivation.md: [D] derived, [D|H] derived from hypotheses, [M] measured, [N] numerical, [A] assumed.

## 2026-12-12, session 1

Read: brief, FINDINGS, L3 NOTES (97279e6, solver commit 5a84502 has no notes yet), L3c NOTES (2c4c800).

1. `algebra.py` (38 asserts, log `algebra.log`): every algebraic step re-derived.
   * Ford formula <=> gap(P_c, Y_c) = 0 (q_c defined by it). [D]
   * Exact neighbour gap: gap(P_a,P_b) = -1/(2ka^2kb^2) [kb^2(m-S_a)^2 - ka^2(m-S_b)^2 - 2ka^2kb^2 D C],
     m := J(w_a - w_b)/D, C := (rho_b - rho_a)/D - m_xi m_eta. Brief's form needs D ka kb = 1 (Farey). [D]
   * X/Y cross + sum form; th families; constant t => 2t^3 - t^2 - 3t - 2 for every r (X and Y); sigma_X, sigma_Y. [D]
   * Walls: symmetric numerator (T+l)(l-1)[(2T-1)l^2 - (7T+3)l + (3T+2)]; lambda cubic via resultant; I_X/X = tau;
     **mu = 1/(tau^2 + tau + 1)** (new closed form); both coordinate walls hold for all amplitude pairs. [D]
   * Centre: beta, h; h^2 + beta^2 = 1/2 identically in tau (not a constraint); ratio minimal polynomial
     13x^3 + 23x^2 - 21x - 47; beta: 104x^3 + 60x^2 + 22x - 7. [D]
   * Envelope (gradient form <=> w' = -JS => rho' = S_xi S_eta); wall law <=> rank-one contact with a sheared band;
     tangency <=> det(A1 - A2) = -r1 r2 for all pairs used; crease identity t.A.t = s/2 + p.e(2phi)/2. [D]
2. Theory (in derivation.md):
   * Lemma 1: minimal (Perron) solution has no oblique concave creases (sup of t.A.t over Gamma-bar is infinite
     for oblique t by c -> c+1 invariance); axis creases only between pieces with u_xixi = 2 (u_etaeta = 2). [D|H0]
   * Envelope = exact telescoping (D m and D(m m + C) are differences of w, rho) + localisation of contact points
     (H3b) + Hoelder seam; C-term bounded by omega^2 log N. [D|H2,H3]
   * Centre conditions = reflection invariance of the single P_0, Y_0 patches + Lemma 6 (w, rho -> 0 at corner). [D|H0,H4]
   * Corner self-similarity is not an input (walls + interval laws force the geometric modes; L3c climb). Separation
     not used; constant tau satisfies the unseparated laws; selection (uniqueness) = H5, open globally.
3. Data (`contacts.py`, `contacts.log`, `contacts.json`):
   * Integer levels, 19 widths, n <= 4: tangent pairs gap x L <= 0.40 (P/Y), 0.18 (P_n/P_n+1), 0.13 (Y_n/Y_n+1),
     0.18 / 0.15 (walls). Lattice-exact fractions 13% / 49% / 45% / 72% / 59%. [M]
   * Walls are one-sided: residual is -1/8 cell^2 (lattice-exact) or positive, never negative (0 of 170). [M]
   * Controls (non-tangent) converge to O(1) gaps: P0/P2 0.0256, Y0/Y2 0.0064, P1/P3 0.0049, W = 1200..7200. [M]
   * Ford fits: W = 7200 neighbours median 6e-8 (gap x L <= 0.13), non-neighbours median 2.3e-4. The legacy
     [-1/q, 0] P-side "scaled gap" anomaly is a normalisation artefact (absolute gaps ~1e-5, gap x L <= 0.14). [M]
   * Centre: p_P0 = -L, p_Y0 = -L/2 to 1.4e-10 cells at all widths (exact reflection invariance). [M]
   * Localisation: theta in (0,1) on 84/94 neighbour intervals (W = 7200); [-1,0] theta_X 0.6325 vs model 0.6316. [M]
   * `envelope_check.py`: J(w_a - w_b) inside the Riemann brackets of the measured seam on 4 intervals. [M]

Tracking L3 separation question: as of 5a84502 L3 has an unseparated solver but no notes on its outcome. In this
derivation separation is not an assumption; what is needed is H5 (uniqueness of the admissible solution of the
unseparated system), linearly proved (kappa = 0.0919), globally numerical.

Not derived (the honest gap): H1 + H2 (which pieces exist and which touch: "tangent circles <=> C^1 contact"),
H3 (localisation), H0 for the identity, H5 globally.

## 2026-12-12, session 1 (continued, after orchestrator relays)

* Restructured derivation.md as requested: scaling limit (cited Pegden-Smart arXiv:1708.09432 / 1105.0111) ->
  structural hypotheses S0-S5 -> seam laws derived (Lemmas 3-8) -> proved algebra (L3c) -> both regimes -> pulls.
* Corrected: "separation not needed" was too strong. L3c (final) showed the unseparated laws have extra exact branches
  (145/8191 nodes); they move the ratio by < 1e-8. Now hypothesis S5 (selection), numerically irrelevant.
* `algebra.py` Lemma 12 (44 asserts total): pillar regime from L5's centre condition; square side 1 - 1/tau,
  slopes -1.1489811 / +1.5658248, death at rho* = (tau^2+2tau-1)/(tau^2+1) = band ratio identically.
* `envelope_check.py`: betweenness. Per coordinate (xi, eta) it is false even in the model (S_eta not monotone;
  theta_eta = 1.53 on [-1,0]). In X/Y: 145/188 inside [0,1] at W = 7200; 35 of the 43 outside have spans < 20 cells;
  8 with spans 20-85 cells are off by up to 0.36 (theta_Y ~ 0 where the model says 0.14-0.21). Open: fit noise vs real.
* Remaining gap (sec. 10): S2 = tangency <=> contact. Closest theorem: LPS GAFA Cor. 1.4 (Apollonian triangulation in an
  acute triangle); ours is the degenerate case with one side on a packing line (seam x = 0, walls x = +-2).
