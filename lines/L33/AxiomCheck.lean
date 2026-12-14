import L33Topology

/-! Every top theorem of L33. Expected output for each: `[propext, Classical.choice, Quot.sound]`
(or a subset). Run: `lake env lean AxiomCheck.lean`. -/

-- phase B
#print axioms L33.theta_curve_inside_cases
#print axioms L33.crosscut_split
#print axioms L33.isCrosscut_inside
-- local sides (NOTES 9.2, 11.3 Step 2)
#print axioms L33.local_sides
#print axioms L33.subset_inside_or_subset_outside
#print axioms L33.notMem_filledHull_of_unbounded
#print axioms L33.meets_inside_of_local_sides
#print axioms L33.eq_inside_of_frontier_eq
-- arcs
#print axioms L33.injective_trans
#print axioms L33.injective_symm
-- C1 (Lemma T (i))
#print axioms L33.concat_arc
-- C2 (Lemma T (ii)-(iii))
#print axioms L33.LemmaT.jordan_J
#print axioms L33.LemmaT.lemmaT
#print axioms L33.PlaneGraph.crosscut
#print axioms L33.crosscut_split_set
-- C3 (sec. 11.4: three C^1 arcs at a theta vertex)
#print axioms L33.radial_control
#print axioms L33.SectorData.sector_zero
#print axioms L33.SectorData.sector_one
#print axioms L33.SectorData.sector_two
#print axioms L33.three_sectors
#print axioms L33.theta_faces
#print axioms L33.theta_sectors_A
#print axioms L33.theta_sectors_B
-- C4 (Lemma G)
#print axioms L33.PlaneGraph.crosscutChain
#print axioms L33.LemmaGStep.step
#print axioms L33.LemmaGInit.init
#print axioms L33.nested_cover
#print axioms L33.nested_disjoint
#print axioms L33.LemmaG.side
#print axioms L33.LemmaG.lemmaG
-- the quadrant Q
#print axioms L33.filledHull_frontier_of_convex
#print axioms L33.filledHull_frontier_Q
#print axioms L33.LemmaG.lemmaG_Q
-- Lemma T (iv)
#print axioms L33.LemmaTIter.node
#print axioms L33.LemmaTIter.depth_disjoint
#print axioms L33.LemmaTIter.cover_depth
#print axioms L33.LemmaTIter.cover_limit
#print axioms L33.LemmaTIter.cover_limit_closed
#print axioms L33.LemmaTIter.cells_disjoint
-- C3, cusp case (N 11.4, Y side parent-cusp)
#print axioms L33.WinData.sectors
#print axioms L33.exists_cuspData
#print axioms L33.cusp_sectors
#print axioms L33.theta_cusp
-- closures of patches (PROOF.md l. 394)
#print axioms L33.closure_inside_inter
#print axioms L33.LemmaTIter.patch_jordan
#print axioms L33.LemmaTIter.fill_jordan
#print axioms L33.LemmaTIter.patch_closures_inter
#print axioms L33.LemmaTIter.patch_closures_inter_subset
#print axioms L33.LemmaTIter.fill_closures_inter
-- satisfiability witness for theta_cusp
#print axioms L33.CuspWitness.theta_cusp_hyps
#print axioms L33.CuspWitness.theta_cusp_applies
-- graph sides (N 9.2 local picture) and the C1 interface
#print axioms L33.isPreconnected_above
#print axioms L33.isPreconnected_below
#print axioms L33.meets_inside_of_graph
#print axioms L33.meets_inside_of_graph_mirror
#print axioms L33.concat_isArc
-- L10 Theorem 1 (a), (b) finite depth, re-proved from L8 SeamCurve.lean; Lemma T (iv) from per-node (G3)
#print axioms L33.Seam.seam_bounds
#print axioms L33.Seam.node_bounds
#print axioms L33.Seam.kap_nonneg
#print axioms L33.Seam.kap_lt_one
#print axioms L33.LemmaTIter.cover_limit_G3
-- 11.4 corner sector: two-arc corner lemma (topology) and which sector is the inside
#print axioms L33.Win2.sides
#print axioms L33.two_arc_sectors
#print axioms L33.corner_sectors
#print axioms L33.corner_inside
#print axioms L33.corner_inside_cone
#print axioms L33.fill_corner_am
#print axioms L33.fill_corner_mb
#print axioms L33.fillY_corner_am
#print axioms L33.fillY_corner_mb
-- hexagon corner cones (new) and apex facts re-proved from L8 Hexagon.lean / Hexagon2.lean
#print axioms L33.hex_cone_am
#print axioms L33.hex_cone_mb
#print axioms L33.hexY_cone_am
#print axioms L33.hexY_cone_mb
#print axioms L33.hex_corners_open
#print axioms L33.Hex.halfDir_ford
#print axioms L33.Hex.apex_a
#print axioms L33.Hex.apex_m
#print axioms L33.Hex.apex_b
#print axioms L33.Hex.right_angles
#print axioms L33.Hex.apexY_a
#print axioms L33.Hex.apexY_m
#print axioms L33.Hex.apexY_b
-- hfillD composed (N 11.4, child-cusp pattern)
#print axioms L33.filledHull_filledHull_subset
#print axioms L33.two_arc_third
#print axioms L33.corner_third
#print axioms L33.LemmaT.jordan_D
#print axioms L33.LemmaT.D_subset_filledHull
#print axioms L33.LemmaT.relint_E1_outside_D
#print axioms L33.LemmaT.hfillD_of_corner
#print axioms L33.LemmaT.hfillD_cone_P
#print axioms L33.LemmaT.hfillD_cone_Y
-- group D placements composed (N 9.2, N 11.3)
#print axioms L33.subset_inside_above
#print axioms L33.subset_inside_below
#print axioms L33.arc_inside_above
#print axioms L33.arc_inside_below
#print axioms L33.arc_inside_right
#print axioms L33.arc_inside_left
#print axioms L33.swapH_image_inside
#print axioms L33.isPreconnected_between
#print axioms L33.LemmaT.hA12_P
#print axioms L33.LemmaT.hA12_Y
#print axioms L33.LemmaGStep.stepHyps_Y
#print axioms L33.LemmaGStep.stepHyps_P
#print axioms L33.LemmaGInit.jordan_C
#print axioms L33.LemmaGInit.jordan_CY
#print axioms L33.LemmaGInit.jordan_CP
#print axioms L33.LemmaGInit.hband_of_wall
#print axioms L33.LemmaGInit.hseam_of_axis
#print axioms L33.LemmaGInit.hY0_of_region
#print axioms L33.LemmaGInit.hP0_of_region
-- C1 start of chain arcs
#print axioms L33.extend_trans_of_le
#print axioms L33.C1Start.trans
#print axioms L33.exists_C1_chain
-- hfillD, Y-side parent-cusp pattern
#print axioms L33.exists_win2_gen
#print axioms L33.Win2.ray_of_point
#print axioms L33.corner_cusp
#print axioms L33.LemmaT.hfillD_cusp_of_corner
#print axioms L33.LemmaT.hfillD_cusp_cone
-- tau and L10 Theorem 2, re-proved from L8 Algebra.lean / Contact.lean
#print axioms L33.Contact.tau_mem
#print axioms L33.Contact.tau_unique
#print axioms L33.Contact.contact_defects
#print axioms L33.Contact.contact_triangle_tau
-- (G3), P side
#print axioms L33.G3.node_valid_sub
#print axioms L33.G3.seamRect_close
#print axioms L33.G3.contact_close
#print axioms L33.G3.children_contacts
#print axioms L33.G3.hex_close
#print axioms L33.G3.side_close
#print axioms L33.G3.g3_ball
#print axioms L33.G3.cover_limit_tau
-- L10 Theorem 2 Y side (re-proved from L8 ContactY.lean); (G3) generic frame and Y side
#print axioms L33.Contact.contact_defects_Y
#print axioms L33.Contact.contact_triangle_Y_tau
#print axioms L33.G3.Frame.hex_close
#print axioms L33.G3.Frame.side_close
#print axioms L33.G3.Frame.g3_ball
#print axioms L33.G3.Frame.cover_limit
#print axioms L33.G3.frameP_good
#print axioms L33.G3.contact_close_Y
#print axioms L33.G3.children_contacts_Y
#print axioms L33.G3.frameY_good
#print axioms L33.G3.g3_ball_Y
#print axioms L33.G3.cover_limit_tau_Y
-- (G3) into concat_arc: chain diameters and contact convergence
#print axioms L33.G3.node_sum_le
#print axioms L33.G3.Frame.chain_diam
#print axioms L33.G3.Frame.chain_contacts
#print axioms L33.G3.Frame.concat_arc_chain
-- walls: L10 Theorem 3 re-proved from L8 Wall.lean; (G3) for the walls
#print axioms L33.Wall.wall_contact
#print axioms L33.Wall.wall_child
#print axioms L33.Wall.wall_triangle
#print axioms L33.Wall.wall_branch
#print axioms L33.Wall.wNode_valid
#print axioms L33.Wall.wNode_Dw_le
#print axioms L33.Wall.children_wz
#print axioms L33.Wall.whex_close
#print axioms L33.Wall.g3_ball_wall
-- Lemma G Step 3 (corner balls) from the scaling inputs
#print axioms L33.Corner.ball_of_scaling
#print axioms L33.Corner.hYball_of_scaling
#print axioms L33.Corner.swap_ball
#print axioms L33.Corner.hPball_of_scaling
-- wall consumers: wall gaps (Lemma T (iv)) and wall chains (concat_arc)
#print axioms L33.Wall.cover_limit_wall
#print axioms L33.Wall.wall_chain_diam
#print axioms L33.Wall.wall_chain_contacts
#print axioms L33.Wall.wall_concat_arc_chain
-- (B1) strip form and StepHyps.strip; the positive-distance fact behind the box pictures
#print axioms L33.Wall.xiStar_strict
#print axioms L33.Wall.whex_strip
#print axioms L33.Wall.subtree_strip
#print axioms L33.Wall.strip_of_B1
#print axioms L33.local_piece
#print axioms L33.box_sub_ball
#print axioms L33.hgraph_of_local
-- the graph of a continuous function is an arc (lemmaT G.arc 2, 3)
#print axioms L33.isArc_graph
-- A.2 ray orientation from the corner cone
#print axioms L33.cross_tangent_nonneg
#print axioms L33.tangent_toward_apex
-- left wall (swapH transport of the wall consumers)
#print axioms L33.Wall.cover_limit_wall_left
#print axioms L33.Wall.wall_concat_arc_chain_left
-- A.2 child-cusp / parent-cusp pattern (N 9.1)
#print axioms L33.child_rays_left
#print axioms L33.child_rays_right
#print axioms L33.pattern_left
#print axioms L33.pattern_right
#print axioms L33.pattern_sign
#print axioms L33.Contact.mu_mul
#print axioms L33.Contact.mu_eq_inv
#print axioms L33.Contact.lam_eq
#print axioms L33.Contact.lam_mem
#print axioms L33.Contact.Q_left
#print axioms L33.Contact.Q_right
#print axioms L33.Contact.Q_node
#print axioms L33.Contact.lam_ratio
#print axioms L33.Contact.rho0_eq
#print axioms L33.Contact.rho0_mem
#print axioms L33.Contact.unit_rho
#print axioms L33.Contact.pow_two_mul_ge
#print axioms L33.Contact.lamY_ne_zero
#print axioms L33.Pkg.chain_isArc
#print axioms L33.Pkg.arc_meet
#print axioms L33.Pkg.chainSet_cons
#print axioms L33.Pkg.qpt_rep
#print axioms L33.Pkg.S_mem_seam
#print axioms L33.Pkg.Sb_mem_seam
#print axioms L33.Pkg.AA_disjoint
#print axioms L33.Pkg.Labs_inter
#print axioms L33.Pkg.decomp_meet
#print axioms L33.Pkg.EE_decomp
#print axioms L33.Pkg.PP_inter
#print axioms L33.Pkg.vv_inj
#print axioms L33.Pkg.EE_arc
#print axioms L33.Pkg.EE_meet
#print axioms L33.Pkg.graphOn_union
#print axioms L33.Pkg.gap_hL
#print axioms L33.Pkg.gap_hR
#print axioms L33.Pkg.gap_hstruct
#print axioms L33.Pkg.gap_hseam
#print axioms L33.Pkg.cover_limit_pkg
#print axioms L33.pattern_left_Y
#print axioms L33.scaleY_ne_zero
#print axioms L33.LemmaT.hfillD_Y_split
#print axioms L33.LemmaT.hfillD_Y_node
#print axioms L33.Pkg.warc_meet
#print axioms L33.Pkg.wqpt_rep
#print axioms L33.Pkg.wqpt_mem_wseg
#print axioms L33.Pkg.wchainSet_cons
#print axioms L33.Pkg.wchain_isArc
#print axioms L33.Pkg.Sb_U_le
#print axioms L33.Pkg.wb_W_le
#print axioms L33.Pkg.stepE_arc
#print axioms L33.Pkg.stepE_decomp
#print axioms L33.Pkg.same_tree
#print axioms L33.Pkg.Mat_inter
#print axioms L33.Pkg.Mat_off
#print axioms L33.Pkg.base_meet
#print axioms L33.Pkg.stepE_meet
#print axioms L33.Pkg.stepV_inj
#print axioms L33.Pkg.stepGraph_match
#print axioms L33.Pkg.seam_norm
#print axioms L33.Pkg.S_norm
#print axioms L33.Pkg.stepGraph_ball
#print axioms L33.Pkg.epsY_tendsto
#print axioms L33.Pkg.warc_im_pos
#print axioms L33.Pkg.warc_off_wseg
#print axioms L33.Pkg.W_order
#print axioms L33.Pkg.warc_re
#print axioms L33.Pkg.wallB1
#print axioms L33.Pkg.wallOffWall
