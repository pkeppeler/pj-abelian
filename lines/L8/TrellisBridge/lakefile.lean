import Lake
open Lake DSL

-- L8 bridge to the Trellis formalization of LPS Annals (arXiv:1309.3267v4).
-- Requires Trellis (package `tablet`) at the audited pin; Mathlib comes transitively from Trellis's manifest.
-- Not part of lines/L8's default build. Built in CI by .github/workflows/lean-trellis.yml (weekly, on pushes to
-- lines/L8/TrellisBridge/**, and on demand), with Trellis at the pin; first green run 49285120764. See ../TRELLIS_CHECK.md.
package «trellisBridge» where
  leanOptions := #[⟨`autoImplicit, false⟩]

require tablet from git
  "https://github.com/wpegden/superharmonic" @ "45094b210503f117502dec51caf737e96da221f8"

@[default_target]
lean_lib «TrellisBridge» where
