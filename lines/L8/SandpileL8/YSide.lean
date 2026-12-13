import SandpileL8.Lambda
import SandpileL8.CertPilot

/-!
# L8: the Y-side objects and the strict point statements S1-S4 (L11 `ystrict_proof.py`, L10 NOTES 12.5)

All objects are Lean definitions in L11's normalisation: Farey neighbours `a < b`, `r = k_b/k_a`, increments
`dX = 1 - q`, `dY = q` (`q = dY/(dX + dY)`), `S(a)` at the origin `o`. The parameter `t` is tau, kept general in the
definitions.

* `Spt X Y = ((X+Y)/2, (X-Y)/2)` (seam point from X, Y).
* `zY t r dX dY o`: the Y_a/Y_b contact. It is **literally** L10 sec. 2.1's formula as formalised in `ContactY.lean`
  (`zY_eq`: `zYx`, `zYy` with `Xa = Ya = 0`, shifted by `o`).
* `hexY`: the LPS hexagon `Z = z_ab + c Λ_Y swap(H(r))` (L10 Thm 5, Y side), order `[z_ab, c_a, z_am, c_m, z_mb, c_b]`.
* `contY`: the octagon container `[S(a), A, c_a, z_ab, c_b, B, S(b), Ap]`. `A` is on the side line of `Z` through `c_a`
  (direction `(r+1, 1)`) at height `S_η(a)`; `B` is on the side line through `c_b` (direction `(r+1, -r)`) at height
  `S_η(b)`; `Ap` is the apex of the slope ±1 box over the seam (`contY_A`, `contY_B`, `contY_Ap`).
* Children (Calkin-Wilf / mediant rule `sX`, `sY`): `contL` with `(1+r, sX dX, sY dY, o)` and `contR` with
  `(r/(1+r), (1-sX) dX, (1-sY) dY, S(m))`. Grandchild contacts `gLam`, `gLmb`, `gRam`, `gRmb`.
* Faithfulness at tau: `hexY` vertex 2 (`z_am`) is the left child's `z_ab`, and vertex 4 (`z_mb`) is the right child's
  `z_ab` (`hexY_child_contacts`, from `contact_triangle_Y_tau`). Child endpoints match (`child_endpoints`).
* `bandQ`: L11's band reparametrisation `q = g_k(s) + w (g_{k+1}(s) - g_k(s))` with `r = s/(1-s)`.
* Real parameter set: `RealParam r q :⇔ ∃ j : ℤ, Qf tau r (q/(1-q)) = ρ0 · tau^(2j)` (L10 Thm 4).
* Fans: `FanTri` (convex hull), `InU` (the union of the fan triangles from centre `v` over a vertex list), `polyOf`
  (octagon, or heptagon with one coincident vertex dropped), `fanOf`, and **`ValidFan3`** (L11 NOTES 3.7 final
  definition): every fan-triangle orientation and the exterior-wedge orientation STRICTLY positive, plus referee 3b's
  three-arc test (`analysis/referee3b/arc_fan_test.py`). The geometric consequence (a simple star polygon) is a paper
  lemma, not proved here.
* **S1-S4** (`YStrict`): as in `ystrict_proof.py`, with "strictly outside" = `¬ InU` (`InU` is closed) and
  "strictly inside" = in the interior of `InU`.
-/

namespace SandpileL8.YSide

open SandpileL8.CertPilot (orient)

abbrev Pt := ℝ × ℝ

noncomputable def Spt (X Y : ℝ) : Pt := ((X + Y) / 2, (X - Y) / 2)

/-- The Y_a/Y_b contact point, origin `o`. -/
noncomputable def zY (t r dX dY : ℝ) (o : Pt) : Pt :=
  (o.1 + (t / (t + r) * dX + 1 / (1 + r * t) * dY) / 2
      + r * ((t / (t + r) * dX - 1 / (1 + r * t) * dY) / 2)
      + ((dX - dY) / 2 - (t / (t + r) * dX - 1 / (1 + r * t) * dY) / 2) / r,
   o.2 + (t / (t + r) * dX - 1 / (1 + r * t) * dY) / 2)

theorem zY_eq (t r dX dY : ℝ) (o : Pt) :
    zY t r dX dY o = (o.1 + zYx t r 0 0 dX dY, o.2 + zYy t r 0 0 dX dY) := by
  unfold zY zYx zYy
  ext <;> simp <;> ring

/-- The scale `c Λ_Y` of the hexagon. -/
noncomputable def scY (t r dX dY : ℝ) : ℝ := cT t r * lamY t r dX dY

/-- `Z = z_ab + c Λ_Y swap(H(r))`, vertices `[z_ab, c_a, z_am, c_m, z_mb, c_b]`. -/
noncomputable def hexY (t r dX dY : ℝ) (o : Pt) : Fin 6 → Pt := fun i =>
  let Z := zY t r dX dY o
  let c := scY t r dX dY
  let H : Fin 6 → Pt := ![(0, 0), (-1, -r), (-2, -(2 * r + 1)), (r - 1, -2 * (r + 1)), (2 * r, -(r + 2)), (r, -1)]
  (Z.1 + c * (H i).2, Z.2 + c * (H i).1)

/-- The octagon container `[S(a), A, c_a, z_ab, c_b, B, S(b), Ap]`. -/
noncomputable def contY (t r dX dY : ℝ) (o : Pt) : Fin 8 → Pt :=
  let Sa := o
  let Sb : Pt := (o.1 + (dX + dY) / 2, o.2 + (dX - dY) / 2)
  let h := hexY t r dX dY o
  let A : Pt := ((h 1).1 + (Sa.2 - (h 1).2) * (r + 1), (h 1).2 + (Sa.2 - (h 1).2))
  let B : Pt := ((h 5).1 + (Sb.2 - (h 5).2) / (-r) * (r + 1), (h 5).2 + (Sb.2 - (h 5).2) / (-r) * (-r))
  let ax := (Sb.2 + Sb.1 - Sa.2 + Sa.1) / 2
  let Ap : Pt := (ax, Sa.2 + ax - Sa.1)
  ![Sa, A, h 1, h 0, h 5, B, Sb, Ap]

/-- `A` lies on the side line of `Z` through `z_am`, `c_a` (direction `(r+1, 1)`), at height `S_η(a)`. -/
theorem contY_A (t r dX dY : ℝ) (o : Pt) :
    (contY t r dX dY o 1).2 = o.2 ∧
    orient (hexY t r dX dY o 2) (hexY t r dX dY o 1) (contY t r dX dY o 1) = 0 := by
  simp only [contY, hexY, orient, Matrix.cons_val, Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.head_cons, Fin.isValue]
  constructor <;> ring

/-- `B` lies on the side line of `Z` through `c_b`, `z_mb` (direction `(r+1, -r)`), at height `S_η(b)`. -/
theorem contY_B (t r dX dY : ℝ) (o : Pt) (hr : r ≠ 0) :
    (contY t r dX dY o 5).2 = o.2 + (dX - dY) / 2 ∧
    orient (hexY t r dX dY o 4) (hexY t r dX dY o 5) (contY t r dX dY o 5) = 0 := by
  simp only [contY, hexY, orient, Matrix.cons_val, Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.head_cons, Fin.isValue]
  constructor <;> field_simp <;> ring

/-- `Ap` is the apex of the 1-Lipschitz box: on the slope `+1` line through `S(a)` and the slope `-1` line through `S(b)`. -/
theorem contY_Ap (t r dX dY : ℝ) (o : Pt) :
    let Ap := contY t r dX dY o 7
    let Sb := contY t r dX dY o 6
    Ap.2 - o.2 = Ap.1 - o.1 ∧ Ap.2 - Sb.2 = -(Ap.1 - Sb.1) := by
  simp only [contY, Matrix.cons_val, Matrix.cons_val_zero, Matrix.head_cons, Fin.isValue]
  constructor <;> ring

/-! ## Children, grandchildren -/

/-- `S(m)` for the node `(r, dX, dY)` at origin `o`. -/
noncomputable def Sm (t r dX dY : ℝ) (o : Pt) : Pt :=
  (o.1 + (sX r t * dX + sY r t * dY) / 2, o.2 + (sX r t * dX - sY r t * dY) / 2)

noncomputable def contL (t r dX dY : ℝ) (o : Pt) : Fin 8 → Pt := contY t (1 + r) (sX r t * dX) (sY r t * dY) o
noncomputable def contR (t r dX dY : ℝ) (o : Pt) : Fin 8 → Pt :=
  contY t (r / (1 + r)) ((1 - sX r t) * dX) ((1 - sY r t) * dY) (Sm t r dX dY o)

noncomputable def hexL (t r dX dY : ℝ) (o : Pt) : Fin 6 → Pt := hexY t (1 + r) (sX r t * dX) (sY r t * dY) o
noncomputable def hexR (t r dX dY : ℝ) (o : Pt) : Fin 6 → Pt :=
  hexY t (r / (1 + r)) ((1 - sX r t) * dX) ((1 - sY r t) * dY) (Sm t r dX dY o)

/-- Grandchild contacts: `z_am`, `z_mb` of the two children. -/
noncomputable def gLam (t r dX dY : ℝ) (o : Pt) : Pt := hexL t r dX dY o 2
noncomputable def gLmb (t r dX dY : ℝ) (o : Pt) : Pt := hexL t r dX dY o 4
noncomputable def gRam (t r dX dY : ℝ) (o : Pt) : Pt := hexR t r dX dY o 2
noncomputable def gRmb (t r dX dY : ℝ) (o : Pt) : Pt := hexR t r dX dY o 4

/-- Child endpoints: `S_a(L) = S(a)`, `S_b(L) = S(m) = S_a(R)`, `S_b(R) = S(b)`. -/
theorem child_endpoints (t r dX dY : ℝ) (o : Pt) :
    contL t r dX dY o 0 = contY t r dX dY o 0 ∧ contL t r dX dY o 6 = Sm t r dX dY o ∧
    contR t r dX dY o 0 = Sm t r dX dY o ∧ contR t r dX dY o 6 = contY t r dX dY o 6 := by
  simp only [contL, contR, contY, Sm, Matrix.cons_val, Matrix.cons_val_zero, Matrix.head_cons, Fin.isValue]
  refine ⟨trivial, trivial, trivial, ?_⟩
  ext <;> dsimp only <;> ring

/-- **Faithfulness at tau** (L10 Thm 2, Y side): the hexagon's `z_am` is the left child's `z_ab`, and its `z_mb` is the
right child's `z_ab`. So the hexagons of the tree share their contacts as they must. -/
theorem zYx_shift (t r Xa Ya dX dY : ℝ) : zYx t r Xa Ya dX dY = (Xa + Ya) / 2 + zYx t r 0 0 dX dY := by
  unfold zYx; ring

theorem zYy_shift (t r Xa Ya dX dY : ℝ) : zYy t r Xa Ya dX dY = (Xa - Ya) / 2 + zYy t r 0 0 dX dY := by
  unfold zYy; ring

theorem hexY_child_contacts {r : ℝ} (hr : 0 < r) (dX dY : ℝ) (o : Pt) :
    hexY tau r dX dY o 2 = hexL tau r dX dY o 0 ∧ hexY tau r dX dY o 4 = hexR tau r dX dY o 0 := by
  obtain ⟨h1, h2, h3, h4⟩ := contact_triangle_Y_tau hr 0 0 dX dY
  simp only [zero_add] at h1 h2 h3 h4
  rw [zYx_shift] at h3
  rw [zYy_shift] at h4
  simp only [hexL, hexR, hexY, scY, Sm, Matrix.cons_val, Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.head_cons, Fin.isValue, zY_eq]
  constructor <;> ext <;> simp only <;> linarith

/-! ## Normalisation, bands, real parameter set -/

/-- L11's band reparametrisation: `q = g_k(s) + w (g_{k+1}(s) - g_k(s))`, with `r = s/(1-s)`. -/
noncomputable def bandQ (gk gk1 : ℝ → ℝ) (s w : ℝ) : ℝ := gk s + w * (gk1 s - gk s)

/-- The real parameter set of L10 Thm 4: `Q = ρ0 tau^(2j)` for some integer `j`. -/
def RealParam (r q : ℝ) : Prop := ∃ j : ℤ, Qf tau r (q / (1 - q)) = rho0 * tau ^ (2 * j)

/-! ## Fans (three-arc test) and S1-S4 -/

/-- Closed fan triangle `(v, a, b)`: the convex hull of the three points. (Defined by convex weights, not by the
three half-planes, so that a degenerate triangle is a segment or a point and not the whole plane.) -/
def FanTri (v a b x : Pt) : Prop :=
  ∃ α β γ : ℝ, 0 ≤ α ∧ 0 ≤ β ∧ 0 ≤ γ ∧ α + β + γ = 1 ∧
    x = (α * v.1 + β * a.1 + γ * b.1, α * v.2 + β * a.2 + γ * b.2)

/-- The container `U` as the union of the fan triangles `(v, V_i, V_(i+1))` over the outer vertex list `Vs`. -/
def InU (v : Pt) (Vs : List Pt) (x : Pt) : Prop :=
  ∃ i : ℕ, ∃ h : i + 1 < Vs.length, FanTri v (Vs[i]'(by omega)) (Vs[i + 1]'h) x

/-- The vertex list of a container: the octagon, or the heptagon obtained by dropping vertex `d` where two vertices
coincide (on the curves `j = -3, -2, -1`: `B_R = S(b)`, `B = S(b)`, `B_L = S(m)`). -/
def polyOf (C : Fin 8 → Pt) : Option ℕ → List Pt
  | none => List.ofFn C
  | some d => (List.ofFn C).eraseIdx d

/-- Fan of the polygon `Cs` from vertex `k`: centre `Cs[k]`, outer vertices the others in cyclic order after `k`. -/
def fanOf (Cs : List Pt) (k : ℕ) : Pt × List Pt :=
  (Cs.getD k (0, 0), ((Cs.rotate (k + 1)).dropLast))

/-- **Valid fan** (L11 NOTES 3.7, final definition after referee 3b's degenerate-fan audit): every fan-triangle
orientation and the exterior-wedge orientation are STRICTLY positive, and referee 3b's three-arc test holds: for some
split `1 ≤ a < b < m` of the `m` fan angles, each arc `[0,a], [a,b], [b,m]` spans at most 180°
(`orient(v, V_p, V_j) ≥ 0` for `p + 2 ≤ j ≤ q` in the arc `[p, q]`). -/
def ValidFan3 (v : Pt) (Vs : List Pt) : Prop :=
  (∀ i (h : i + 1 < Vs.length), 0 < orient v (Vs[i]'(by omega)) (Vs[i + 1]'h)) ∧
  0 < orient v (Vs.getLastD (0, 0)) (Vs.headD (0, 0)) ∧
  ∃ a b : ℕ, 1 ≤ a ∧ a < b ∧ b + 1 < Vs.length ∧
    ∀ p q : ℕ, (p, q) ∈ [(0, a), (a, b), (b, Vs.length - 1)] →
      ∀ j : ℕ, p + 2 ≤ j → j ≤ q → 0 ≤ orient v (Vs.getD p (0, 0)) (Vs.getD j (0, 0))

/-- Strictly inside `U`: in the topological interior of `InU`. -/
def StrictIn (v : Pt) (Vs : List Pt) (x : Pt) : Prop := x ∈ interior {y | InU v Vs y}

/-- A fan choice for one container: the dropped vertex (if the container is a heptagon there) and the centre. -/
abbrev FanSpec := Option ℕ × ℕ

/-- **S1-S4** of `ystrict_proof.py` for the node `(t, r, q)` with fan choices `fP`, `fL`, `fR`:
(validity) the three fans are valid (`ValidFan3`, strict);
S1: `z_ab` is outside `U_L` and `U_R`; S2: `z_am` is outside `U_R` and `z_mb` is outside `U_L`;
S3: the four grandchild contacts are strictly inside `U_P`; S4: `gLam`, `gLmb` are outside `U_R`, and
`gRam`, `gRmb` are outside `U_L`. -/
def YStrict (t r q : ℝ) (fP fL fR : FanSpec) : Prop :=
  let o : Pt := (0, 0)
  let dX := 1 - q
  let dY := q
  let P := fanOf (polyOf (contY t r dX dY o) fP.1) fP.2
  let L := fanOf (polyOf (contL t r dX dY o) fL.1) fL.2
  let R := fanOf (polyOf (contR t r dX dY o) fR.1) fR.2
  ValidFan3 P.1 P.2 ∧ ValidFan3 L.1 L.2 ∧ ValidFan3 R.1 R.2 ∧
  ¬ InU L.1 L.2 (hexY t r dX dY o 0) ∧ ¬ InU R.1 R.2 (hexY t r dX dY o 0) ∧
  ¬ InU R.1 R.2 (hexY t r dX dY o 2) ∧ ¬ InU L.1 L.2 (hexY t r dX dY o 4) ∧
  StrictIn P.1 P.2 (gLam t r dX dY o) ∧ StrictIn P.1 P.2 (gLmb t r dX dY o) ∧
  StrictIn P.1 P.2 (gRam t r dX dY o) ∧ StrictIn P.1 P.2 (gRmb t r dX dY o) ∧
  ¬ InU R.1 R.2 (gLam t r dX dY o) ∧ ¬ InU R.1 R.2 (gLmb t r dX dY o) ∧
  ¬ InU L.1 L.2 (gRam t r dX dY o) ∧ ¬ InU L.1 L.2 (gRmb t r dX dY o)

/-- The target statement (L11 `ystrict_proof.py`, Part 3), **stated, not proved here**: on the real parameter set,
for every `r > 0` and `q ∈ (0, 1)`, there are fan choices for which S1-S4 hold. -/
def YStrictTheorem : Prop :=
  ∀ r q : ℝ, 0 < r → 0 < q → q < 1 → RealParam r q → ∃ fP fL fR, YStrict tau r q fP fL fR

/-- Sufficient condition used by every "outside" certificate: a line through `a, b` with `x` strictly on one side
and all of `U`'s vertices on the other closed side puts `x` outside `U`. -/
theorem not_InU_of_line {v : Pt} {Vs : List Pt} {x a b : Pt} (hx : 0 < orient a b x)
    (hv : orient a b v ≤ 0) (hV : ∀ y ∈ Vs, orient a b y ≤ 0) : ¬ InU v Vs x := by
  rintro ⟨i, hi, α, β, γ, hα, hβ, hγ, hs, rfl⟩
  have hA := hV _ (List.getElem_mem (by omega : i < Vs.length))
  have hB := hV _ (List.getElem_mem hi)
  set A := Vs[i]'(by omega)
  set B := Vs[i + 1]'hi
  -- `orient a b` is affine, and the weights sum to 1
  have key : orient a b (α * v.1 + β * A.1 + γ * B.1, α * v.2 + β * A.2 + γ * B.2)
      = α * orient a b v + β * orient a b A + γ * orient a b B := by
    have hα' : α = 1 - β - γ := by linarith
    subst hα'
    simp only [orient]; ring
  rw [key] at hx
  nlinarith [mul_nonpos_of_nonneg_of_nonpos hα hv, mul_nonpos_of_nonneg_of_nonpos hβ hA,
    mul_nonpos_of_nonneg_of_nonpos hγ hB]

end SandpileL8.YSide
