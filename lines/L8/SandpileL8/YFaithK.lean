import SandpileL8.YReify

/-!
# L8 M3: faithfulness through the checker, `orient(S(b), S(a), gLmb) > 0` on band 0

Chain (every identity and sign is one kernel computation, `decide +kernel`):
1. point lemmas `pt_Sa`, `pt_Sb`, `pt_gLmb`: the actual Lean objects at `r = s/(1-s)`, `dX = 1 - q`, `dY = q` equal the
   homogeneous forms `(X/W, Y/W)` of `ystrict_proof.py` (`HOM`), checked against the reified mirrors (`stepOK`);
2. `orient_frac`: the orientation is `crossP / (W_a^2 W_b W_x)` (`crossdiff` of the script);
3. band 0 (`q = Qn/Qd = w g1(s)`): `1 · Qd^2 (-crossP)(s, q) = 8 · L` (`t_id`), `L` the certified leaf polynomial, and
   `L > 0` on `0 < s < 1, 0 < w ≤ 1` (`t_leaf`); `-W_b W_x > 0` (`t_w`).
-/

namespace SandpileL8.YFaithK

open SandpileL8.Checker SandpileL8.YSide SandpileL8.YReify P2

def SaX : P2 := []
def SaY : P2 := []
def SaW : P2 := [[⟨1, 0, 0⟩]]
def SbX : P2 := [[⟨1, 0, 0⟩]]
def SbY : P2 := [[⟨1, 0, 0⟩, ⟨-2, 0, 0⟩]]
def SbW : P2 := [[⟨2, 0, 0⟩]]
def gLmbX : P2 := [[⟨-10480, -10884, -4458⟩, ⟨11376, 11812, 4858⟩], [⟨9352, 9598, 3883⟩, ⟨-10472, -10662, -4367⟩], [⟨2992, 3284, 1458⟩, ⟨-2480, -3028, -1330⟩], [⟨-4440, -4746, -2089⟩, ⟨4088, 4770, 2149⟩], [⟨880, 996, 474⟩, ⟨-688, -916, -530⟩]]
def gLmbY : P2 := [[⟨-8240, -8628, -3554⟩, ⟨11696, 12244, 5042⟩], [⟨7848, 8310, 3415⟩, ⟨-14568, -15398, -6351⟩], [⟨2576, 2492, 1014⟩, ⟨2160, 2596, 1146⟩], [⟨-4312, -4266, -1721⟩, ⟨2968, 2746, 993⟩], [⟨1008, 964, 394⟩, ⟨-880, -868, -282⟩]]
def gLmbW : P2 := [[⟨-21472, -22408, -9236⟩], [⟨14864, 15676, 6518⟩], [⟨8288, 8296, 3268⟩], [⟨-8368, -8468, -3282⟩], [⟨1760, 1736, 564⟩]]
def gLa1_n : P2 := [[⟨-1, 0, 0⟩]]
def gLa1_d : P2 := [[⟨-1, 0, 0⟩], [⟨1, 0, 0⟩]]
def gLa2_n : P2 := [[⟨-8, -6, -3⟩, ⟨8, 6, 3⟩], [⟨8, 6, 1⟩, ⟨-8, -6, -1⟩]]
def gLa2_d : P2 := [[⟨-8, -10, -3⟩], [⟨0, 6, 1⟩]]
def gLa3_n : P2 := [[⟨0, 0, 0⟩, ⟨8, 4, 0⟩], [⟨0, 0, 0⟩, ⟨-8, 0, 0⟩]]
def gLa3_d : P2 := [[⟨8, 4, 2⟩], [⟨0, 6, 1⟩]]

def rR : RE := RE.s / (1 - RE.s)

theorem node_args (s q : ℝ) : evalP s q ((0, 0) : RP) = (0, 0) ∧ RE.eval s q rR = s / (1 - s) ∧
    RE.eval s q (1 - RE.w) = 1 - q ∧ RE.eval s q RE.w = q ∧ RE.eval s q RE.tau = tau := by
  simp [evalP, rR]

/-! ## Point lemmas -/

def SbE : RP := contYR RE.tau rR (1 - RE.w) RE.w (0, 0) 6
def SaE : RP := contYR RE.tau rR (1 - RE.w) RE.w (0, 0) 0
theorem Sb_ok : (stepOK SbE.1 SbX SbW && stepOK SbE.2 SbY SbW) = true := by decide +kernel
theorem Sa_ok : (stepOK SaE.1 SaX SaW && stepOK SaE.2 SaY SaW) = true := by decide +kernel

theorem pt_Sb {s q : ℝ} (hs0 : 0 < s) (hs1 : s < 1) (hq0 : 0 < q) (hq1 : q < 1) :
    contY tau (s / (1 - s)) (1 - q) q (0, 0) 6 = (ev SbX s q / ev SbW s q, ev SbY s q / ev SbW s q) := by
  have hP := evalP_contYR s q RE.tau rR (1 - RE.w) RE.w (0, 0) 6
  obtain ⟨h1, h2, h3, h4, h5⟩ := node_args s q
  rw [h1, h2, h3, h4, h5] at hP
  have Sb_ok := Sb_ok
  simp only [Bool.and_eq_true] at Sb_ok
  rw [← hP]; simp only [evalP]
  rw [show contYR RE.tau rR (1 - RE.w) RE.w (0, 0) 6 = SbE from rfl,
    (stepOK_sound Sb_ok.1 hs0 hs1 hq0 hq1).1, (stepOK_sound Sb_ok.2 hs0 hs1 hq0 hq1).1]

theorem pt_Sa {s q : ℝ} (hs0 : 0 < s) (hs1 : s < 1) (hq0 : 0 < q) (hq1 : q < 1) :
    contY tau (s / (1 - s)) (1 - q) q (0, 0) 0 = (ev SaX s q / ev SaW s q, ev SaY s q / ev SaW s q) := by
  have hP := evalP_contYR s q RE.tau rR (1 - RE.w) RE.w (0, 0) 0
  obtain ⟨h1, h2, h3, h4, h5⟩ := node_args s q
  rw [h1, h2, h3, h4, h5] at hP
  have Sa_ok := Sa_ok
  simp only [Bool.and_eq_true] at Sa_ok
  rw [← hP]; simp only [evalP]
  rw [show contYR RE.tau rR (1 - RE.w) RE.w (0, 0) 0 = SaE from rfl,
    (stepOK_sound Sa_ok.1 hs0 hs1 hq0 hq1).1, (stepOK_sound Sa_ok.2 hs0 hs1 hq0 hq1).1]

theorem gLa_ok : (stepOK (1 + rR) gLa1_n gLa1_d && stepOK (sXR rR RE.tau * (1 - RE.w)) gLa2_n gLa2_d &&
    stepOK (sYR rR RE.tau * RE.w) gLa3_n gLa3_d) = true := by decide +kernel
def gLmbE : RP := hexYR RE.tau (RE.lit gLa1_n gLa1_d) (RE.lit gLa2_n gLa2_d) (RE.lit gLa3_n gLa3_d) (0, 0) 4
theorem gLmb_ok : (stepOK gLmbE.1 gLmbX gLmbW && stepOK gLmbE.2 gLmbY gLmbW) = true := by decide +kernel

theorem pt_gLmb {s q : ℝ} (hs0 : 0 < s) (hs1 : s < 1) (hq0 : 0 < q) (hq1 : q < 1) :
    gLmb tau (s / (1 - s)) (1 - q) q (0, 0)
      = (ev gLmbX s q / ev gLmbW s q, ev gLmbY s q / ev gLmbW s q) := by
  have gLa_ok := gLa_ok
  have gLmb_ok := gLmb_ok
  simp only [Bool.and_eq_true] at gLa_ok gLmb_ok
  have a1 := (stepOK_sound gLa_ok.1.1 hs0 hs1 hq0 hq1).1
  have a2 := (stepOK_sound gLa_ok.1.2 hs0 hs1 hq0 hq1).1
  have a3 := (stepOK_sound gLa_ok.2 hs0 hs1 hq0 hq1).1
  simp only [rR, RE.eval_add', RE.eval_sub', RE.eval_mul', RE.eval_div', RE.eval_one', RE.eval_s, RE.eval_w,
    RE.eval_tau, eval_sXR, eval_sYR] at a1 a2 a3
  have hP := evalP_hexYR s q RE.tau (RE.lit gLa1_n gLa1_d) (RE.lit gLa2_n gLa2_d) (RE.lit gLa3_n gLa3_d) (0, 0) 4
  have h0 : evalP s q ((0, 0) : RP) = (0, 0) := by simp [evalP]
  rw [h0, RE.eval_tau] at hP
  show hexY tau (1 + s / (1 - s)) (sX (s / (1 - s)) tau * (1 - q)) (sY (s / (1 - s)) tau * q) (0, 0) 4 = _
  rw [a1, a2, a3]
  rw [show ev gLa1_n s q / ev gLa1_d s q = RE.eval s q (RE.lit gLa1_n gLa1_d) from rfl,
    show ev gLa2_n s q / ev gLa2_d s q = RE.eval s q (RE.lit gLa2_n gLa2_d) from rfl,
    show ev gLa3_n s q / ev gLa3_d s q = RE.eval s q (RE.lit gLa3_n gLa3_d) from rfl, ← hP]
  simp only [evalP]
  rw [show (hexYR RE.tau (RE.lit gLa1_n gLa1_d) (RE.lit gLa2_n gLa2_d) (RE.lit gLa3_n gLa3_d) (0, 0) 4) = gLmbE from rfl,
    (stepOK_sound gLmb_ok.1 hs0 hs1 hq0 hq1).1, (stepOK_sound gLmb_ok.2 hs0 hs1 hq0 hq1).1]

theorem W_ne {s q : ℝ} (hs0 : 0 < s) (hs1 : s < 1) (hq0 : 0 < q) (hq1 : q < 1) :
    ev SaW s q ≠ 0 ∧ ev SbW s q ≠ 0 ∧ ev gLmbW s q ≠ 0 := by
  have Sa_ok := Sa_ok
  have Sb_ok := Sb_ok
  have gLmb_ok := gLmb_ok
  simp only [Bool.and_eq_true] at Sa_ok Sb_ok gLmb_ok
  exact ⟨(stepOK_sound Sa_ok.1 hs0 hs1 hq0 hq1).2, (stepOK_sound Sb_ok.1 hs0 hs1 hq0 hq1).2,
    (stepOK_sound gLmb_ok.1 hs0 hs1 hq0 hq1).2⟩

/-! ## The band-0 test -/

def b0Qn : P2 := [[], [⟨0, 0, 0⟩, ⟨0, -128, 64⟩], [⟨0, 0, 0⟩, ⟨256, 640, -128⟩], [⟨0, 0, 0⟩, ⟨-128, -544, 240⟩], [⟨0, 0, 0⟩, ⟨256, 320, -96⟩]]
def b0Qd : P2 := [[], [⟨1808, 1788, 854⟩], [⟨3848, 4254, 1339⟩], [⟨-216, -490, 295⟩], [⟨-432, -468, -434⟩]]
/-- Band 0 of `ystrict_proof.py`: `q = Qn/Qd = w g1(s)`, `g1 = -c0/c1` the top curve `R4 = Qm3`. -/
noncomputable def qb0 (s w : ℝ) : ℝ := ev b0Qn s w / ev b0Qd s w

def leafL : P2 := [[], [], [⟨173344907968, 180552226384, 74314036808⟩, ⟨-28836572160, -30035158272, -12363908224⟩, ⟨556761088, 580526080, 239751168⟩], [⟨562925043680, 586328533384, 241317384724⟩, ⟨-122325972992, -127411081728, -52420746496⟩, ⟨2880880640, 2991673344, 1220659200⟩], [⟨220997127408, 230200837508, 94788036842⟩, ⟨-131416227840, -136896372736, -56446234624⟩, ⟨4721328128, 4966092800, 2103568384⟩], [⟨-659706513112, -687183615530, -282950125113⟩, ⟨69106264320, 72023235008, 29950197344⟩, ⟨2160680960, 2116364288, 675030016⟩], [⟨-295166737864, -307355740462, -126283504867⟩, ⟨164340776896, 171159503632, 69818743848⟩, ⟨-3880208384, -3838103040, -1148646144⟩], [⟨330135870264, 343772628114, 141180121981⟩, ⟨7418224192, 7568407920, 4040763672⟩, ⟨-2127361024, -2348045056, -1636607872⟩], [⟨85999017528, 89643175890, 37226084765⟩, ⟨-67597347648, -70019038768, -29819830520⟩, ⟨-797403136, -908805632, 378740992⟩], [⟨-83425629472, -86947673400, -36042326220⟩, ⟨-10737028160, -11628829168, -3996234840⟩, ⟨1485818880, 1779137792, 123560064⟩], [⟨-3198193280, -3284504160, -1214398192⟩, ⟨13032289664, 13850435744, 5262773904⟩, ⟨-23357440, -219678208, 252526848⟩], [⟨8712349440, 9046356544, 3678347168⟩, ⟨1282519296, 1251149760, 668524896⟩, ⟨9981952, 86125568, -87306752⟩], [⟨-1237796736, -1282208800, -521239376⟩, ⟨-918149632, -948228480, -416036800⟩, ⟨-43933696, -55830528, -1508352⟩]]
def crossT : P2 := mul (const (QS.ofInt (-1))) (crossP SbX SbY SbW SaX SaY SaW gLmbX gLmbY gLmbW)

theorem band0_q : (posBox true true true false b0Qd && posBox true true true false b0Qn &&
    posBox true true true false (sub b0Qd b0Qn)) = true := by decide +kernel
theorem t_id : isZeroP (sub (mul (const (QS.ofInt 1)) (subst2 b0Qn b0Qd 2 crossT))
    (mul (const (QS.ofInt 8)) leafL)) = true := by decide +kernel
theorem t_rows : rowsLe 2 crossT = true := by decide +kernel
theorem t_leaf : posBox true true true false leafL = true := by decide +kernel
theorem t_w : posOpen (mul (const (QS.ofInt (-1))) (mul SaW gLmbW)) = true := by decide +kernel

/-- **`orient(S(b), S(a), gLmb) > 0` on band 0, through the checker.** -/
theorem gLmb0_geom {s w : ℝ} (hs0 : 0 < s) (hs1 : s < 1) (hw0 : 0 < w) (hw1 : w ≤ 1) :
    0 < SandpileL8.CertPilot.orient (contY tau (s / (1 - s)) (1 - qb0 s w) (qb0 s w) (0, 0) 6)
      (contY tau (s / (1 - s)) (1 - qb0 s w) (qb0 s w) (0, 0) 0)
      (gLmb tau (s / (1 - s)) (1 - qb0 s w) (qb0 s w) (0, 0)) := by
  have bx := fun {d} (h : posBox true true true false d = true) =>
    posBox_sound h hs0.le hs1.le hw0.le hw1 (fun _ => hs0.ne') (fun _ => hs1.ne) (fun _ => hw0.ne')
      (fun h => by simp at h)
  have band0_q := band0_q
  simp only [Bool.and_eq_true] at band0_q
  have hQd := bx band0_q.1.1
  have hQn := bx band0_q.1.2
  have hQ1 := bx band0_q.2
  rw [ev_sub] at hQ1
  have hq0 : 0 < qb0 s w := div_pos hQn hQd
  have hq1 : qb0 s w < 1 := by rw [qb0, div_lt_one hQd]; linarith
  obtain ⟨ha, hb, hx⟩ := W_ne hs0 hs1 hq0 hq1
  rw [pt_Sb hs0 hs1 hq0 hq1, pt_Sa hs0 hs1 hq0 hq1, pt_gLmb hs0 hs1 hq0 hq1, orient_frac hb ha hx]
  have hC := band_cross_pos t_id (by norm_num) t_rows hQd.ne' (bx t_leaf)
  have hW := posOpen_sound t_w hs0 hs1 hq0 hq1
  rw [show ev b0Qn s w / ev b0Qd s w = qb0 s w from rfl] at hC
  simp only [crossT, ev_mul, ev_const, QS.val_ofInt] at hC hW
  push_cast at hC hW
  have hpos : 0 < ev SbW s (qb0 s w) ^ 2 := by positivity
  have : ev (crossP SbX SbY SbW SaX SaY SaW gLmbX gLmbY gLmbW) s (qb0 s w)
      / (ev SbW s (qb0 s w) ^ 2 * ev SaW s (qb0 s w) * ev gLmbW s (qb0 s w))
      = ((-1 : ℝ) * ev (crossP SbX SbY SbW SaX SaY SaW gLmbX gLmbY gLmbW) s (qb0 s w))
        / (ev SbW s (qb0 s w) ^ 2 * ((-1 : ℝ) * (ev SaW s (qb0 s w) * ev gLmbW s (qb0 s w)))) := by
    rw [neg_one_mul, neg_one_mul, mul_neg, neg_div_neg_eq, mul_assoc]
  rw [this]
  exact div_pos hC (mul_pos hpos hW)

end SandpileL8.YFaithK
