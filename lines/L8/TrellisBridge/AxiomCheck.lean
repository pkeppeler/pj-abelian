-- Every theorem and lemma in the L8 bridge, in file order. Regenerate when adding theorems.
import TrellisBridge.Bridge
import TrellisBridge.Unique
import TrellisBridge.InteriorCount
import TrellisBridge.Canonical
import TrellisBridge.Own
import TrellisBridge.A2

-- Bridge.lean
#print axioms L8Bridge.ford_maximality_fform
#print axioms L8Bridge.diamond_maximality_fform
#print axioms L8Bridge.web_lap_eq_one
#print axioms L8Bridge.web_lap_ge_one
#print axioms L8Bridge.canonical_web
#print axioms L8Bridge.interior_lower_bound
#print axioms L8Bridge.maximality_fform
#print axioms L8Bridge.canonical_maximality

-- Unique.lean
#print axioms L8Bridge.weakCocycle_of_cocycle
#print axioms L8Bridge.cocycle_vec_eq
#print axioms L8Bridge.covers_of_tiling
#print axioms L8Bridge.extension_unique
#print axioms L8Bridge.odometer_unique_affine
#print axioms L8Bridge.lap_translate_affine
#print axioms L8Bridge.lap_eq_canonical
#print axioms L8Bridge.lower_bound_transfer

-- InteriorCount.lean
#print axioms L8Bridge.footprint_incident_cell
#print axioms L8Bridge.boundary_incident_cell
#print axioms L8Bridge.interior_all_incident
#print axioms L8Bridge.diamond_cell_re
#print axioms L8Bridge.general_descent_count_le_one
#print axioms L8Bridge.general_count_le_four
#print axioms L8Bridge.diamond_count_le_four
#print axioms L8Bridge.interior_count_le_four
#print axioms L8Bridge.interior_lower_bound_all
#print axioms L8Bridge.lower_bound_transfer_all

-- Canonical.lean
#print axioms L8Bridge.tileOdometer_domain
#print axioms L8Bridge.no_interior_of_card_le_one
#print axioms L8Bridge.canonical_interior_lower_bound
#print axioms L8Bridge.canonical_decomposes
#print axioms L8Bridge.canonical_maximality_instance
#print axioms L8Bridge.canonical_transfer_instance

-- Own.lean
#print axioms L8Bridge.own_interior_lower_bound
#print axioms L8Bridge.strong_cocycle_of_weak
#print axioms L8Bridge.own_web_lap_eq_one

-- A2.lean
#print axioms L8Bridge.quadForm_add_smul_one
#print axioms L8Bridge.band_no_strictly_larger
#print axioms L8Bridge.mC_circle
#print axioms L8Bridge.two_eShift
#print axioms L8Bridge.lap_eShift
#print axioms L8Bridge.mC_add_not_mem_Gamma3
#print axioms L8Bridge.A2
