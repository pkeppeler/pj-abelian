import L37LPS

/-! Every top theorem of L37. Expected output for each: `[propext, Classical.choice, Quot.sound]`
(or a subset). Run: `lake env lean AxiomCheck.lean`. -/

-- C1(a), from the named input `AnnalsThm12`
#print axioms L37.C1a1
#print axioms L37.C1a2
#print axioms L37.mC_add_not_mem_Gamma3
#print axioms L37.no_strictly_larger
-- basics
#print axioms L37.lap4_eShift
#print axioms L37.qf_add_smul_one
#print axioms L37.mC_circle
#print axioms L37.mC_isSymm
-- C1(c): LPS GAFA Prop. 2.8 (proved; no named inputs)
#print axioms L37.gafa_prop_2_8
#print axioms L37.prop28_super
#print axioms L37.prop28_sub
#print axioms L37.prop28_key
#print axioms L37.second_order_of_isLocalMin
#print axioms L37.volume_image_null
#print axioms L37.gamma3_downClosed
#print axioms L37.closure_gamma3_downClosed
#print axioms L37.gammaSubTarget_upClosed
#print axioms L37.hessMat_isSymm_of_diff
-- band packing membership: Ford circles
#print axioms L37.ford_mem
#print axioms L37.ford_mem_bandPacking
#print axioms L37.ford_C1a
#print axioms L37.ford_soddy
#print axioms L37.unit_soddy
#print axioms L37.unit_mem
#print axioms L37.farey_split
#print axioms L37.sphere_inter_sphere
-- Apollonian curves (LPS GAFA sec. 6 recursion): standard curve, arcs
#print axioms L37.stdCurve_fixed
#print axioms L37.stdCurve_mem_Tri
#print axioms L37.stdCurve_injective
#print axioms L37.apCurve_isArc
#print axioms L37.apCurve_mem_convexHull
#print axioms L37.apCurve_zero
#print axioms L37.apCurve_one
