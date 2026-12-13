import SandpileL8.YPoints
import SandpileL8.YGeom

/-!
# L8 M4: generic test lemma for `ystrict_proof.py`'s polynomial tests

A test is `sg · cross(b - a, d - c) > 0` (or `≥ 0`) for four roles `a, b, c, d` (an orientation test `orient(a, b, x)` is
`c = a`, `d = x`), on a piece of the real parameter set parametrised by `q = Qn(s, w)/Qd(s, w)`, on a dyadic sub-box
of `(s, w) ∈ [0,1]^2`. `testPos`/`testNN` are one `Bool` each: the cross polynomial of the roles' homogeneous forms,
times `sg · ε`, substituted (`subst2`), passes the strict (resp. nonnegative) Bernstein check on the sub-box with its
certificate tree, and `ε · W_a W_b W_c W_d > 0` on the open square. `testPos_sound`, `testNN_sound` give the statement
for the actual Lean objects.
-/

namespace SandpileL8.YTest

open SandpileL8.Checker SandpileL8.YSide SandpileL8.YReify SandpileL8.YPoints P2

/-- `cross(b - a, d - c)`. -/
def cross4 (a b c d : Pt) : ℝ := (b.1 - a.1) * (d.2 - c.2) - (b.2 - a.2) * (d.1 - c.1)

theorem orient_eq_cross4 (a b x : Pt) : SandpileL8.CertPilot.orient a b x = cross4 a b a x := rfl

def crossP4 (Xa Ya Wa Xb Yb Wb Xc Yc Wc Xd Yd Wd : P2) : P2 :=
  sub (mul (sub (mul Xb Wa) (mul Xa Wb)) (sub (mul Yd Wc) (mul Yc Wd)))
      (mul (sub (mul Yb Wa) (mul Ya Wb)) (sub (mul Xd Wc) (mul Xc Wd)))

theorem cross4_frac {Xa Ya Wa Xb Yb Wb Xc Yc Wc Xd Yd Wd : P2} {s w : ℝ} (ha : ev Wa s w ≠ 0)
    (hb : ev Wb s w ≠ 0) (hc : ev Wc s w ≠ 0) (hd : ev Wd s w ≠ 0) :
    cross4 (ev Xa s w / ev Wa s w, ev Ya s w / ev Wa s w) (ev Xb s w / ev Wb s w, ev Yb s w / ev Wb s w)
      (ev Xc s w / ev Wc s w, ev Yc s w / ev Wc s w) (ev Xd s w / ev Wd s w, ev Yd s w / ev Wd s w)
      = ev (crossP4 Xa Ya Wa Xb Yb Wb Xc Yc Wc Xd Yd Wd) s w
        / (ev Wa s w * ev Wb s w * (ev Wc s w * ev Wd s w)) := by
  simp only [cross4, crossP4, ev_sub, ev_mul]
  field_simp
  ring

def crossR (a b c d : PR) : P2 :=
  crossP4 (hX a) (hY a) (hW a) (hX b) (hY b) (hW b) (hX c) (hY c) (hW c) (hX d) (hY d) (hW d)

/-- The test polynomial `C = sg · e · crossR` in `(s, q)`, with `e = Π wsg` the sign of the weight product. -/
def testC (sg : Int) (a b c d : PR) : P2 :=
  mul (const (QS.ofInt (sg * (wsg a * wsg b * wsg c * wsg d)))) (crossR a b c d)

def testPos (A B D : P2) (sg : Int) (a b c d : PR) (os0 os1 ow0 ow1 : Bool) (ka kk kb kl : Nat) (t : Cert) : Bool :=
  let C := testC sg a b c d
  let P := subst2q A B D C
  rowsLe 2 C && shapeOK (degS P) (degW P) (toQT P) &&
  checkTree (degS P) (degW P) (toQT P) os0 os1 ow0 ow1 ka kk kb kl t

def testNN (A B D : P2) (sg : Int) (a b c d : PR) (ka kk kb kl : Nat) (t : Cert) : Bool :=
  let C := testC sg a b c d
  let P := subst2q A B D C
  rowsLe 2 C && shapeOK (degS P) (degW P) (toQT P) && checkTreeNN (degS P) (degW P) (toQT P) ka kk kb kl t

/-- The four objects as fractions, and the sign bookkeeping. -/
theorem test_core {A B D Qn Qd : P2} {sg : Int} {a b c d : PR} (ha : roleOK a = true) (hb : roleOK b = true)
    (hc : roleOK c = true) (hd : roleOK d = true) (wa : wOK a = true) (wb : wOK b = true) (wc : wOK c = true)
    (wd : wOK d = true) {s w : ℝ} (hs0 : 0 < s) (hs1 : s < 1)
    (hq0 : 0 < ev Qn s w / ev Qd s w) (hq1 : ev Qn s w / ev Qd s w < 1) (hQd : ev Qd s w ≠ 0)
    (hA : ev A s w = ev Qd s w ^ 2) (hB : ev B s w = ev Qn s w * ev Qd s w) (hD : ev D s w = ev Qn s w ^ 2)
    (hC : rowsLe 2 (testC sg a b c d) = true) :
    ∃ M : ℝ, 0 < M ∧ (sg : ℝ) * cross4 (ptObj a s (ev Qn s w / ev Qd s w)) (ptObj b s (ev Qn s w / ev Qd s w))
        (ptObj c s (ev Qn s w / ev Qd s w)) (ptObj d s (ev Qn s w / ev Qd s w))
      = ev (subst2q A B D (testC sg a b c d)) s w / M := by
  set q := ev Qn s w / ev Qd s w
  obtain ⟨pa, na⟩ := pt_eq ha hs0 hs1 hq0 hq1
  obtain ⟨pb, nb⟩ := pt_eq hb hs0 hs1 hq0 hq1
  obtain ⟨pc, nc⟩ := pt_eq hc hs0 hs1 hq0 hq1
  obtain ⟨pd, nd⟩ := pt_eq hd hs0 hs1 hq0 hq1
  obtain ⟨sa, ea⟩ := wsg_pos wa hs0 hs1 hq0 hq1
  obtain ⟨sb, eb⟩ := wsg_pos wb hs0 hs1 hq0 hq1
  obtain ⟨sc, ec⟩ := wsg_pos wc hs0 hs1 hq0 hq1
  obtain ⟨sd, ed⟩ := wsg_pos wd hs0 hs1 hq0 hq1
  refine ⟨ev Qd s w ^ 2 * (((wsg a : ℝ) * ev (hW a) s q) * ((wsg b : ℝ) * ev (hW b) s q) *
    (((wsg c : ℝ) * ev (hW c) s q) * ((wsg d : ℝ) * ev (hW d) s q))), by positivity, ?_⟩
  rw [pa, pb, pc, pd, cross4_frac na nb nc nd, ev_subst2q hA hB hD hQd (by simpa [rowsLe] using hC)]
  simp only [testC, ev_mul, ev_const, QS.val_ofInt, crossR]
  push_cast
  have hq2 : ev Qd s w ^ 2 ≠ 0 := pow_ne_zero _ hQd
  have h1 : (wsg a : ℝ) ≠ 0 := by intro h; rw [h, zero_mul] at ea; norm_num at ea
  have h2 : (wsg b : ℝ) ≠ 0 := by intro h; rw [h, zero_mul] at eb; norm_num at eb
  have h3 : (wsg c : ℝ) ≠ 0 := by intro h; rw [h, zero_mul] at ec; norm_num at ec
  have h4 : (wsg d : ℝ) ≠ 0 := by intro h; rw [h, zero_mul] at ed; norm_num at ed
  field_simp
  ring

/-! ## Pieces of the real parameter set and the test statements -/

/-- The piece parametrisation `q = Qn/Qd` is in `(0, 1)` on `0 < s < 1`, `w ∈ [0,1]` minus the open `w`-edges, and
`A, B, D` are `Qd^2, Qn Qd, Qn^2`. -/
def pieceOK (Qn Qd A B D : P2) (ow0 ow1 : Bool) : Bool :=
  powsOK Qn Qd A B D &&
  ((posBox true true ow0 ow1 Qd && posBox true true ow0 ow1 Qn && posBox true true ow0 ow1 (sub Qd Qn)) ||
   (posBox true true ow0 ow1 (neg Qd) && posBox true true ow0 ow1 (neg Qn) && posBox true true ow0 ow1 (sub Qn Qd)))

theorem piece_facts {Qn Qd A B D : P2} {ow0 ow1 : Bool} (h : pieceOK Qn Qd A B D ow0 ow1 = true) {s w : ℝ}
    (hs0 : 0 < s) (hs1 : s < 1) (hw0 : 0 ≤ w) (hw1 : w ≤ 1) (f0 : ow0 = true → w ≠ 0) (f1 : ow1 = true → w ≠ 1) :
    0 < ev Qn s w / ev Qd s w ∧ ev Qn s w / ev Qd s w < 1 ∧ ev Qd s w ≠ 0 ∧
    ev A s w = ev Qd s w ^ 2 ∧ ev B s w = ev Qn s w * ev Qd s w ∧ ev D s w = ev Qn s w ^ 2 := by
  have bx := fun {d} (h : posBox true true ow0 ow1 d = true) =>
    posBox_sound h hs0.le hs1.le hw0 hw1 (fun _ => hs0.ne') (fun _ => hs1.ne) f0 f1
  simp only [pieceOK, Bool.and_eq_true, Bool.or_eq_true] at h
  obtain ⟨hp, h⟩ := h
  obtain ⟨pA, pB, pD⟩ := powsOK_sound hp s w
  rcases h with ⟨⟨h1, h2⟩, h3⟩ | ⟨⟨h1, h2⟩, h3⟩
  · have a := bx h1; have b := bx h2; have c := bx h3
    rw [ev_sub] at c
    exact ⟨div_pos b a, (div_lt_one a).2 (by linarith), a.ne', pA, pB, pD⟩
  · have a := bx h1; have b := bx h2; have c := bx h3
    rw [ev_neg] at a b
    rw [ev_sub] at c
    exact ⟨div_pos_of_neg_of_neg (by linarith) (by linarith), (div_lt_one_of_neg (by linarith)).2 (by linarith),
      by linarith, pA, pB, pD⟩

/-- A strict test on a sub-box of a piece. -/
def TestP (Qn Qd : P2) (ow0 ow1 : Bool) (sg : Int) (a b c d : PR) (ka kk kb kl : Nat) : Prop :=
  ∀ s w : ℝ, 0 < s → s < 1 → 0 ≤ w → w ≤ 1 → (ow0 = true → w ≠ 0) → (ow1 = true → w ≠ 1) →
    (ka : ℝ) / 2 ^ kk ≤ s → s ≤ (ka + 1) / 2 ^ kk → (kb : ℝ) / 2 ^ kl ≤ w → w ≤ (kb + 1) / 2 ^ kl →
    0 < (sg : ℝ) * cross4 (ptObj a s (ev Qn s w / ev Qd s w)) (ptObj b s (ev Qn s w / ev Qd s w))
      (ptObj c s (ev Qn s w / ev Qd s w)) (ptObj d s (ev Qn s w / ev Qd s w))

/-- A nonnegative test on a sub-box of a piece. -/
def TestN (Qn Qd : P2) (ow0 ow1 : Bool) (sg : Int) (a b c d : PR) (ka kk kb kl : Nat) : Prop :=
  ∀ s w : ℝ, 0 < s → s < 1 → 0 ≤ w → w ≤ 1 → (ow0 = true → w ≠ 0) → (ow1 = true → w ≠ 1) →
    (ka : ℝ) / 2 ^ kk ≤ s → s ≤ (ka + 1) / 2 ^ kk → (kb : ℝ) / 2 ^ kl ≤ w → w ≤ (kb + 1) / 2 ^ kl →
    0 ≤ (sg : ℝ) * cross4 (ptObj a s (ev Qn s w / ev Qd s w)) (ptObj b s (ev Qn s w / ev Qd s w))
      (ptObj c s (ev Qn s w / ev Qd s w)) (ptObj d s (ev Qn s w / ev Qd s w))

theorem testP_of {Qn Qd A B D : P2} {ow0 ow1 : Bool} {sg : Int} {a b c d : PR} {ka kk kb kl : Nat} (t : Cert)
    (hp : pieceOK Qn Qd A B D ow0 ow1 = true) (h : testPos A B D sg a b c d true true ow0 ow1 ka kk kb kl t = true)
    (ha : roleOK a = true) (hb : roleOK b = true) (hc : roleOK c = true) (hd : roleOK d = true)
    (wa : wOK a = true) (wb : wOK b = true) (wc : wOK c = true) (wd : wOK d = true) :
    TestP Qn Qd ow0 ow1 sg a b c d ka kk kb kl := by
  intro s w hs0 hs1 hw0 hw1 f0 f1 b1 b2 b3 b4
  obtain ⟨hq0, hq1, hQd, hA, hB, hD⟩ := piece_facts hp hs0 hs1 hw0 hw1 f0 f1
  simp only [testPos, Bool.and_eq_true] at h
  obtain ⟨⟨hC, hsh⟩, htr⟩ := h
  obtain ⟨M, hM, heq⟩ := test_core ha hb hc hd wa wb wc wd hs0 hs1 hq0 hq1 hQd hA hB hD hC
  rw [heq]
  simp only [shapeOK, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true] at hsh
  have hP := checkTree_sound _ _ _ hsh.1 hsh.2 true true ow0 ow1 t ka kk kb kl htr s w b1 b2 b3 b4
    (fun _ => hs0.ne') (fun _ => hs1.ne) f0 f1
  rw [eval2_toQT] at hP
  exact div_pos hP hM

theorem testN_of {Qn Qd A B D : P2} {ow0 ow1 : Bool} {sg : Int} {a b c d : PR} {ka kk kb kl : Nat} (t : Cert)
    (hp : pieceOK Qn Qd A B D ow0 ow1 = true) (h : testNN A B D sg a b c d ka kk kb kl t = true)
    (ha : roleOK a = true) (hb : roleOK b = true) (hc : roleOK c = true) (hd : roleOK d = true)
    (wa : wOK a = true) (wb : wOK b = true) (wc : wOK c = true) (wd : wOK d = true) :
    TestN Qn Qd ow0 ow1 sg a b c d ka kk kb kl := by
  intro s w hs0 hs1 hw0 hw1 f0 f1 b1 b2 b3 b4
  obtain ⟨hq0, hq1, hQd, hA, hB, hD⟩ := piece_facts hp hs0 hs1 hw0 hw1 f0 f1
  simp only [testNN, Bool.and_eq_true] at h
  obtain ⟨⟨hC, hsh⟩, htr⟩ := h
  obtain ⟨M, hM, heq⟩ := test_core ha hb hc hd wa wb wc wd hs0 hs1 hq0 hq1 hQd hA hB hD hC
  rw [heq]
  simp only [shapeOK, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true] at hsh
  have hP := checkTreeNN_sound _ _ _ hsh.1 hsh.2 t ka kk kb kl htr s w b1 b2 b3 b4
  rw [eval2_toQT] at hP
  exact div_nonneg hP hM.le

end SandpileL8.YTest

namespace SandpileL8.YTest

open SandpileL8.Checker SandpileL8.YSide SandpileL8.YPoints P2

/-- A test certified on the whole box, applied at a point of the piece. -/
theorem TestP.at {Qn Qd : P2} {ow0 ow1 : Bool} {sg : Int} {a b c d : PR}
    (h : TestP Qn Qd ow0 ow1 sg a b c d 0 0 0 0) {s w : ℝ} (hs0 : 0 < s) (hs1 : s < 1) (hw0 : 0 ≤ w) (hw1 : w ≤ 1)
    (f0 : ow0 = true → w ≠ 0) (f1 : ow1 = true → w ≠ 1) :
    0 < (sg : ℝ) * cross4 (ptObj a s (ev Qn s w / ev Qd s w)) (ptObj b s (ev Qn s w / ev Qd s w))
      (ptObj c s (ev Qn s w / ev Qd s w)) (ptObj d s (ev Qn s w / ev Qd s w)) :=
  h s w hs0 hs1 hw0 hw1 f0 f1 (by simpa using hs0.le) (by simpa using hs1.le) (by simpa using hw0)
    (by simpa using hw1)

theorem TestN.at {Qn Qd : P2} {ow0 ow1 : Bool} {sg : Int} {a b c d : PR}
    (h : TestN Qn Qd ow0 ow1 sg a b c d 0 0 0 0) {s w : ℝ} (hs0 : 0 < s) (hs1 : s < 1) (hw0 : 0 ≤ w) (hw1 : w ≤ 1)
    (f0 : ow0 = true → w ≠ 0) (f1 : ow1 = true → w ≠ 1) :
    0 ≤ (sg : ℝ) * cross4 (ptObj a s (ev Qn s w / ev Qd s w)) (ptObj b s (ev Qn s w / ev Qd s w))
      (ptObj c s (ev Qn s w / ev Qd s w)) (ptObj d s (ev Qn s w / ev Qd s w)) :=
  h s w hs0 hs1 hw0 hw1 f0 f1 (by simpa using hs0.le) (by simpa using hs1.le) (by simpa using hw0)
    (by simpa using hw1)

/-- Outside by a separating line `(a, b)`, with the script's sign `sg = ±1`. -/
theorem out_line {v p a b : Pt} {Vs : List Pt} {sg : Int} (hsg : sg = 1 ∨ sg = -1)
    (hp : 0 < (sg : ℝ) * cross4 a b a p) (hV : ∀ y ∈ v :: Vs, 0 ≤ ((-sg : Int) : ℝ) * cross4 a b a y) :
    ¬ InU v Vs p := by
  have sw : ∀ y, SandpileL8.CertPilot.orient b a y = -SandpileL8.CertPilot.orient a b y := by
    intro y; simp only [SandpileL8.CertPilot.orient]; ring
  rcases hsg with rfl | rfl
  · refine not_InU_of_line (a := a) (b := b) (by simpa [orient_eq_cross4] using hp) ?_ ?_
    · have := hV v (List.mem_cons_self ..); simp [orient_eq_cross4] at this ⊢; linarith
    · intro y hy; have := hV y (List.mem_cons_of_mem _ hy); simp [orient_eq_cross4] at this ⊢; linarith
  · refine not_InU_of_line (a := b) (b := a) ?_ ?_ ?_
    · rw [sw]; simp [orient_eq_cross4] at hp ⊢; linarith
    · rw [sw]; have := hV v (List.mem_cons_self ..); simp [orient_eq_cross4] at this ⊢; linarith
    · intro y hy; rw [sw]; have := hV y (List.mem_cons_of_mem _ hy); simp [orient_eq_cross4] at this ⊢; linarith

theorem cross4_self_left (a b : Pt) : cross4 a b a a = 0 := by unfold cross4; ring
theorem cross4_self_right (a b : Pt) : cross4 a b a b = 0 := by unfold cross4; ring

end SandpileL8.YTest
