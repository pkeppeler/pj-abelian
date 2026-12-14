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
