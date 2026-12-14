import L36StepD

/-! Every top theorem of L36. Expected output for each: `[propext, Classical.choice, Quot.sound]`
(or a subset). Run: `lake env lean AxiomCheck.lean`. -/

-- A1 one-dimensional fact (L9 NOTES 4.3)
#print axioms L36.le_of_frequently_dini
#print axioms L36.antitoneOn_of_frequently_dini
#print axioms L36.antitoneOn_of_dini
#print axioms L36.sub_le_of_dini
-- A2 Lemma R (L9 NOTES 4.3)
#print axioms L36.segment_bound
#print axioms L36.forall_of_ae_of_closed
#print axioms L36.lemmaR_pg
#print axioms L36.hloc_of_pieces
-- A3 C3 / Eilenberg corollary (PROOF.md 4.1 step 1)
#print axioms L36.ae_countable_line
#print axioms L36.ae_countable_line_restrict
-- A5 Lemma B1 (L9 NOTES 4.12)
#print axioms L36.lemmaB1
#print axioms L36.lemmaB1_continuousOn
#print axioms L36.lipschitzOnWith_union_of_tendsto
-- A6 corner rays (PROOF.md 4.5 step 2)
#print axioms L36.ray_bound
#print axioms L36.integral_one_sub_log_le
#print axioms L36.ray_bound_log
-- A7 C1 gluing (P2)
#print axioms L36.segment_ftc_e
#print axioms L36.segment_ftc_f
#print axioms L36.hasFDerivAt_of_off_thin
-- A8 regularity part of Theorem I (P2 + P4 + P5 => C^{1,1}_loc)
#print axioms L36.coord_decomp
#print axioms L36.pgram_eq_closedBall
#print axioms L36.lines_of_curves
#print axioms L36.volume_curve_eq_zero
#print axioms L36.ae_mem_pieces
#print axioms L36.regularity
-- B0 second-order condition (L9 NOTES 4.1)
#print axioms L36.hess_nonpos_of_isLocalMax
-- C2 seam graph, L10 Thm 1 (b)-(d); L33 SeamInput
#print axioms L36.SeamGraph.comonoX
#print axioms L36.SeamGraph.comonoY
#print axioms L36.SeamGraph.Xh_pt
#print axioms L36.SeamGraph.Xh_bracket
#print axioms L36.SeamGraph.descendR
#print axioms L36.SeamGraph.descendL
#print axioms L36.SeamGraph.shrink
#print axioms L36.SeamGraph.Xh_continuousOn
#print axioms L36.SeamGraph.seamF_continuousOn
#print axioms L36.SeamGraph.seamF_pt
#print axioms L36.SeamGraph.seam_XY_bracket
#print axioms L36.SeamGraph.Yh_le_pt
#print axioms L36.SeamGraph.Yh_mono
#print axioms L36.SeamGraph.seamF_lipschitz
#print axioms L36.SeamGraph.seamInput_fields
-- C3 exact seam moments (L10 NOTES 2.0)
#print axioms L36.Moments.box
#print axioms L36.Moments.minimal
#print axioms L36.Moments.maximal
#print axioms L36.Moments.mono_le
#print axioms L36.Moments.prof_pt
#print axioms L36.Moments.prof_mono
#print axioms L36.Moments.prof_bracket
#print axioms L36.Moments.F1_add
#print axioms L36.Moments.integral_prof
#print axioms L36.Moments.F2_add
#print axioms L36.Moments.integral_prof_sq
#print axioms L36.SeamMoments.splitOK_X
#print axioms L36.SeamMoments.splitOK_Y
#print axioms L36.SeamMoments.hadd_X
#print axioms L36.SeamMoments.hadd_Y
#print axioms L36.SeamMoments.hadd2_X_gen
#print axioms L36.SeamMoments.hadd2_Y_gen
#print axioms L36.SeamMoments.moment1_X
#print axioms L36.SeamMoments.moment1_Y
#print axioms L36.SeamMoments.moment2_X
#print axioms L36.SeamMoments.moment2_Y
-- L8 port (lines/L8/SandpileL8 at v4.21, re-checked at this pin; names and statements unchanged)
-- Algebra
#print axioms SandpileL8.tau_existsUnique
#print axioms SandpileL8.tau_root
#print axioms SandpileL8.tau_root'
#print axioms SandpileL8.tau_unique
#print axioms SandpileL8.one_lt_tau
#print axioms SandpileL8.tau_mem
#print axioms SandpileL8.ratio_poly
#print axioms SandpileL8.ratio_cubic
#print axioms SandpileL8.one_lt_ratio
#print axioms SandpileL8.ratio_mem
#print axioms SandpileL8.beta_poly
#print axioms SandpileL8.beta_cubic
#print axioms SandpileL8.sum_sq_identity
#print axioms SandpileL8.h_sq_add_beta_sq_general
#print axioms SandpileL8.h_sq_add_beta_sq
#print axioms SandpileL8.ratio_eq_two_h
#print axioms SandpileL8.ratio_eq_two_sqrt
#print axioms SandpileL8.lam_cubic
#print axioms SandpileL8.mu_cubic
#print axioms SandpileL8.lam_wall
#print axioms SandpileL8.mu_mul
#print axioms SandpileL8.mu_eq_inv
#print axioms SandpileL8.F_diag_fixed_iff
#print axioms SandpileL8.F_tau
#print axioms SandpileL8.pillar_wall
#print axioms SandpileL8.pillar_square
#print axioms SandpileL8.pillar_width_linear
#print axioms SandpileL8.pillar_height_linear
#print axioms SandpileL8.pillar_death
#print axioms SandpileL8.pillar_death_tau
-- Seam
#print axioms SandpileL8.X_family_law
#print axioms SandpileL8.Y_family_law
#print axioms SandpileL8.cross_law
#print axioms SandpileL8.thY_mirror
#print axioms SandpileL8.F_symm
#print axioms SandpileL8.F_lip
#print axioms SandpileL8.F_lt
#print axioms SandpileL8.tree_unique
#print axioms SandpileL8.law_param
#print axioms SandpileL8.a1L_eq
#print axioms SandpileL8.a1R_eq
#print axioms SandpileL8.node_law_factor
#print axioms SandpileL8.node_equation
#print axioms SandpileL8.psi_lip
#print axioms SandpileL8.lam_mem
#print axioms SandpileL8.psi_lam
#print axioms SandpileL8.wall_recursion
#print axioms SandpileL8.wall_unique
#print axioms SandpileL8.levels_eq_lam
#print axioms SandpileL8.IX_eq_tau
#print axioms SandpileL8.sigma_closed
#print axioms SandpileL8.cross_wall_IY
#print axioms SandpileL8.mu_of_cross
#print axioms SandpileL8.centre_closure
#print axioms SandpileL8.centre_wall
#print axioms SandpileL8.switch_ratio_of_seam
#print axioms SandpileL8.switch_ratio_of_walls
-- Tree
#print axioms SandpileL8.tree_of_intervals
-- SeamCurve
#print axioms SandpileL8.seam_bounds
#print axioms SandpileL8.kap_tau
#print axioms SandpileL8.lam_eq
#print axioms SandpileL8.sX_tau
#print axioms SandpileL8.node_bounds
#print axioms SandpileL8.children_add
#print axioms SandpileL8.dS_eta_lt
#print axioms SandpileL8.seam_tau
-- Contact
#print axioms SandpileL8.contact_defects
#print axioms SandpileL8.contact_triangle_tau
#print axioms SandpileL8.rigidity
#print axioms SandpileL8.T_angles
-- ContactY
#print axioms SandpileL8.contact_defects_Y
#print axioms SandpileL8.contact_triangle_Y_tau
-- Lambda
#print axioms SandpileL8.Q_left
#print axioms SandpileL8.Q_right
#print axioms SandpileL8.Q_node
#print axioms SandpileL8.lam_ratio
#print axioms SandpileL8.rho0_eq
#print axioms SandpileL8.rho0_mem
#print axioms SandpileL8.unit_rho
#print axioms SandpileL8.lamY_ne_zero
-- Construction
#print axioms SandpileL8.lam_mul_K
#print axioms SandpileL8.lam_ratio_eq
#print axioms SandpileL8.mu_ratio_eq
#print axioms SandpileL8.IX0_eq
#print axioms SandpileL8.IY0_eq
#print axioms SandpileL8.centre_conditions
#print axioms SandpileL8.switch_ratio_of_construction
-- Hexagon
#print axioms SandpileL8.halfDir_ford
#print axioms SandpileL8.apex_a
#print axioms SandpileL8.apex_m
#print axioms SandpileL8.apex_b
#print axioms SandpileL8.right_angles
#print axioms SandpileL8.hexagon_area
-- Hexagon2
#print axioms SandpileL8.wall_tangentDir
#print axioms SandpileL8.halfDir_fordY
#print axioms SandpileL8.apexY_a
#print axioms SandpileL8.apexY_m
#print axioms SandpileL8.apexY_b
#print axioms SandpileL8.chord_rule_P
#print axioms SandpileL8.chord_rule_Y
-- Wall
#print axioms SandpileL8.wall_form
#print axioms SandpileL8.wall_contact
#print axioms SandpileL8.wall_child
#print axioms SandpileL8.wall_triangle
#print axioms SandpileL8.wall_branch
-- Pieces
#print axioms SandpileL8.Pieces.ford_formula
#print axioms SandpileL8.Pieces.ford_crit
#print axioms SandpileL8.Pieces.qP_hessian
#print axioms SandpileL8.Pieces.q_diff
#print axioms SandpileL8.Pieces.farey_gap
#print axioms SandpileL8.Pieces.cross_sum
