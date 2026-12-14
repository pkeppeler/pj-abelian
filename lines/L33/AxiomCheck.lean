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
