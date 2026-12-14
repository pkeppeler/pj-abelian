import Lake
open Lake DSL

-- L8 bridge to the Trellis formalization of LPS Annals (arXiv:1309.3267v4).
-- Requires Trellis (package `tablet`) at the audited pin; Mathlib comes transitively from Trellis's manifest.
-- NOT part of lines/L8's default build or CI (see ../TRELLIS_CHECK.md): checked locally only.
package «trellisBridge» where
  leanOptions := #[⟨`autoImplicit, false⟩]

require tablet from git
  "https://github.com/wpegden/superharmonic" @ "45094b210503f117502dec51caf737e96da221f8"

@[default_target]
lean_lib «TrellisBridge» where
