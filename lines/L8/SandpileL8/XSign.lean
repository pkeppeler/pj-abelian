import SandpileL8.Checker.Glue

/-!
# L8: sign of a reified expression on the unit box, with certificate search in the kernel

`posRE e` certifies `0 < RE.eval s w e` on `[0,1]^2` minus the flagged open edges:
* every divisor numerator of `e` has a strict constant sign there (`dsgn`), so `RE.norm_sound` applies;
* `N · D > 0` there, for `(N, D) = RE.norm e`.

Both box checks use `autoBox`: a bisection tree is searched by `findCert` (up to `fuel` levels, bisecting `w` when
`P` has positive `w`-degree, else `s`) and then re-checked by the existing `checkTree`; soundness only uses
`checkTree_sound`, so the search needs no correctness proof.
-/

namespace SandpileL8.Checker

open P2

def findCert (ds dw : Nat) (P : List (List QT)) (os0 os1 ow0 ow1 : Bool) :
    Nat → Nat → Nat → Nat → Nat → Option Cert
  | fuel, a, k, b, l =>
    if checkTree ds dw P os0 os1 ow0 ow1 a k b l .leaf then some .leaf else
    match fuel with
    | 0 => none
    | f + 1 =>
      if 0 < dw then
        match findCert ds dw P os0 os1 ow0 ow1 f a k (2 * b) (l + 1),
              findCert ds dw P os0 os1 ow0 ow1 f a k (2 * b + 1) (l + 1) with
        | some L, some R => some (.sw L R)
        | _, _ => none
      else
        match findCert ds dw P os0 os1 ow0 ow1 f (2 * a) (k + 1) b l,
              findCert ds dw P os0 os1 ow0 ow1 f (2 * a + 1) (k + 1) b l with
        | some L, some R => some (.ss L R)
        | _, _ => none

def autoBox (fuel : Nat) (os0 os1 ow0 ow1 : Bool) (d : P2) : Bool :=
  match findCert (degS d) (degW d) (toQT d) os0 os1 ow0 ow1 fuel 0 0 0 0 with
  | some c => checkBox (degS d) (degW d) (toQT d) os0 os1 ow0 ow1 c
  | none => false

theorem autoBox_sound {fuel : Nat} {os0 os1 ow0 ow1 : Bool} {d : P2} (h : autoBox fuel os0 os1 ow0 ow1 d = true)
    {s w : ℝ} (hs0 : 0 ≤ s) (hs1 : s ≤ 1) (hw0 : 0 ≤ w) (hw1 : w ≤ 1) (e0 : os0 = true → s ≠ 0)
    (e1 : os1 = true → s ≠ 1) (f0 : ow0 = true → w ≠ 0) (f1 : ow1 = true → w ≠ 1) : 0 < ev d s w := by
  unfold autoBox at h
  split at h
  · have := checkBox_sound h hs0 hs1 hw0 hw1 e0 e1 f0 f1
    rwa [eval2_toQT] at this
  · exact absurd h (by simp)

/-- `d` has a strict constant sign on the box. -/
def dsgn (fuel : Nat) (os0 os1 ow0 ow1 : Bool) (d : P2) : Bool :=
  autoBox fuel os0 os1 ow0 ow1 d || autoBox fuel os0 os1 ow0 ow1 (neg d)

theorem dsgn_sound {fuel : Nat} {os0 os1 ow0 ow1 : Bool} {d : P2} (h : dsgn fuel os0 os1 ow0 ow1 d = true)
    {s w : ℝ} (hs0 : 0 ≤ s) (hs1 : s ≤ 1) (hw0 : 0 ≤ w) (hw1 : w ≤ 1) (e0 : os0 = true → s ≠ 0)
    (e1 : os1 = true → s ≠ 1) (f0 : ow0 = true → w ≠ 0) (f1 : ow1 = true → w ≠ 1) : ev d s w ≠ 0 := by
  unfold dsgn at h
  rcases Bool.or_eq_true_iff.mp h with h | h
  · exact (autoBox_sound h hs0 hs1 hw0 hw1 e0 e1 f0 f1).ne'
  · have := autoBox_sound h hs0 hs1 hw0 hw1 e0 e1 f0 f1
    rw [ev_neg] at this; linarith

/-- `0 < e` on the box (minus the open edges). -/
def posRE (fuel : Nat) (os0 os1 ow0 ow1 : Bool) (e : RE) : Bool :=
  (RE.divs e).all (dsgn fuel os0 os1 ow0 ow1) &&
    autoBox fuel os0 os1 ow0 ow1 (mul (RE.norm e).1 (RE.norm e).2)

theorem posRE_sound {fuel : Nat} {os0 os1 ow0 ow1 : Bool} {e : RE} (h : posRE fuel os0 os1 ow0 ow1 e = true)
    {s w : ℝ} (hs0 : 0 ≤ s) (hs1 : s ≤ 1) (hw0 : 0 ≤ w) (hw1 : w ≤ 1) (e0 : os0 = true → s ≠ 0)
    (e1 : os1 = true → s ≠ 1) (f0 : ow0 = true → w ≠ 0) (f1 : ow1 = true → w ≠ 1) : 0 < RE.eval s w e := by
  unfold posRE at h
  rw [Bool.and_eq_true, List.all_eq_true] at h
  obtain ⟨hd, hp⟩ := h
  obtain ⟨hD, he⟩ := RE.norm_sound s w e (fun d hd' => dsgn_sound (hd d hd') hs0 hs1 hw0 hw1 e0 e1 f0 f1)
  have hND := autoBox_sound hp hs0 hs1 hw0 hw1 e0 e1 f0 f1
  rw [ev_mul] at hND
  rw [he]
  have : ev (RE.norm e).1 s w / ev (RE.norm e).2 s w
      = ev (RE.norm e).1 s w * ev (RE.norm e).2 s w / (ev (RE.norm e).2 s w) ^ 2 := by
    field_simp; ring
  rw [this]
  exact div_pos hND (by positivity)

end SandpileL8.Checker
