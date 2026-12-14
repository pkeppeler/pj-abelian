import L35Convergence

/-! Every top theorem of L35. Expected output for each: `[propext, Classical.choice, Quot.sound]`
(or a subset). Run: `lake env lean AxiomCheck.lean`. -/

-- Step A, re-proved at this pin (L8 names and statements)
#print axioms SandpileL8.Grid.exists_least
#print axioms SandpileL8.Grid.phi_le
#print axioms SandpileL8.Grid.Ustar_ge_B
#print axioms SandpileL8.Grid.sum_formula
#print axioms SandpileL8.Grid.switch_iff
#print axioms SandpileL8.Grid.cap_lt_sqrt2
#print axioms SandpileL8.Grid.band_of_twos_iff
#print axioms SandpileL8.Grid.sandpile_identity
#print axioms SandpileL8.Grid.least_action
#print axioms SandpileL8.Grid.burns_iff_odometer_one
-- Gamma_3
#print axioms L35.Gamma3_downward
#print axioms L35.zero_mem_Gamma3
#print axioms L35.diag21_mem_Gamma3
#print axioms L35.trace_le_of_mem_Gamma3
#print axioms L35.trace_lt_of_mem_interior
#print axioms L35.Gamma3_ne_univ
-- second-order touching
#print axioms L35.qf_hess_nonneg_of_isLocalMin
#print axioms L35.qle_hess_of_isLocalMax
#print axioms L35.hess_quadraticModel
-- non-vacuity instances
#print axioms L35.isViscSuper_qf_diag21
#print axioms L35.isViscSub_qf_threeHalves
#print axioms L35.isViscSub_qf_diag21
#print axioms L35.isViscSol_qf_diag21
#print axioms L35.isViscSuper_zero
#print axioms L35.isViscSub_barrier
#print axioms L35.barrier_le_zero
#print axioms L35.barrier_eq_zero_of_boundary
#print axioms L35.closure_rect
-- (G2), bridge to the viscosity library
#print axioms L35.closure_Gamma3_downward
#print axioms L35.sub_smul_one_mem_interior
#print axioms L35.G0_nonneg_iff
#print axioms L35.G0_nonpos_iff
#print axioms L35.IsViscSub.toViscositySubsolution
#print axioms L35.IsViscSuper.toViscositySupersolution_sub
-- penalisation (CIL Lemma 3.1 use) and comparison 2.6
#print axioms L35.exists_interior_doubled_max
#print axioms L35.comparison
#print axioms L35.viscSol_unique
-- negative non-vacuity
#print axioms L35.one_mem_Gamma3
#print axioms L35.zero_mem_interior_Gamma3
#print axioms L35.trace_le_of_mem_closure
#print axioms L35.not_isViscSub_zero
#print axioms L35.not_isViscSuper_qf_three
-- barriers 2.2, half-relaxed limits
#print axioms L35.Ustar_transpose
#print axioms L35.phiy_le
#print axioms L35.un_bounds
#print axioms L35.un_ge_lowB
#print axioms L35.uUp_usc
#print axioms L35.uLo_lsc
#print axioms L35.uLo_le_uUp
#print axioms L35.barrier_le_uLo
#print axioms L35.uLo_boundary
#print axioms L35.uUp_boundary
-- Lemma L 2.3
#print axioms L35.lemmaL
-- Taylor along segments
#print axioms L35.taylor_lower
#print axioms L35.taylor_upper
