import SandpileL8.YReify

/-!
# L8 M4: point lemmas for all 26 named points of `ystrict_proof.py` (34 roles)

A role is a container vertex (`P i`, `L i`, `R i`: `contY`, `contL`, `contR`), a hexagon vertex (`H i`: `hexY`), or a
grandchild contact (`HL i`, `HR i`: `hexL`, `hexR`). `ptObj` is the actual Lean object at `r = s/(1-s)`, `dX = 1 - q`,
`dY = q`. `pt_eq`: on `0 < s < 1`, `0 < q < 1`, `ptObj ρ s q = (X/W, Y/W)` with `ystrict_proof.py`'s homogeneous form
of the role's name (`hX`, `hY`, `hW`), once `roleOK ρ` is checked (one `decide +kernel` per role).
-/

namespace SandpileL8.YPoints

open SandpileL8.Checker SandpileL8.YSide SandpileL8.YReify P2

inductive PR where
  | P : Fin 8 → PR
  | L : Fin 8 → PR
  | R : Fin 8 → PR
  | H : Fin 6 → PR
  | HL : Fin 6 → PR
  | HR : Fin 6 → PR

noncomputable def ptObj : PR → ℝ → ℝ → Pt
  | .P i, s, q => contY tau (s / (1 - s)) (1 - q) q (0, 0) i
  | .L i, s, q => contL tau (s / (1 - s)) (1 - q) q (0, 0) i
  | .R i, s, q => contR tau (s / (1 - s)) (1 - q) q (0, 0) i
  | .H i, s, q => hexY tau (s / (1 - s)) (1 - q) q (0, 0) i
  | .HL i, s, q => hexL tau (s / (1 - s)) (1 - q) q (0, 0) i
  | .HR i, s, q => hexR tau (s / (1 - s)) (1 - q) q (0, 0) i

def La1_n : P2 := [[⟨-1, 0, 0⟩]]
def La1_d : P2 := [[⟨-1, 0, 0⟩], [⟨1, 0, 0⟩]]
def La2_n : P2 := [[⟨-8, -6, -3⟩, ⟨8, 6, 3⟩], [⟨8, 6, 1⟩, ⟨-8, -6, -1⟩]]
def La2_d : P2 := [[⟨-8, -10, -3⟩], [⟨0, 6, 1⟩]]
def La3_n : P2 := [[⟨0, 0, 0⟩, ⟨8, 4, 0⟩], [⟨0, 0, 0⟩, ⟨-8, 0, 0⟩]]
def La3_d : P2 := [[⟨8, 4, 2⟩], [⟨0, 6, 1⟩]]
def Ra1_n : P2 := [[], [⟨1, 0, 0⟩]]
def Ra1_d : P2 := [[⟨1, 0, 0⟩]]
def Ra2_n : P2 := [[⟨0, -4, 0⟩, ⟨0, 4, 0⟩], [⟨-8, 0, 0⟩, ⟨8, 0, 0⟩]]
def Ra2_d : P2 := [[⟨-8, -10, -3⟩], [⟨0, 6, 1⟩]]
def Ra3_n : P2 := [[⟨0, 0, 0⟩, ⟨0, 0, 2⟩], [⟨0, 0, 0⟩, ⟨8, 6, 1⟩]]
def Ra3_d : P2 := [[⟨8, 4, 2⟩], [⟨0, 6, 1⟩]]
def Smx_n : P2 := [[⟨-304, -308, -130⟩, ⟨144, 124, 54⟩], [⟨-8, -30, -11⟩, ⟨104, 182, 71⟩], [⟨104, 134, 63⟩, ⟨-104, -182, -71⟩]]
def Smx_d : P2 := [[⟨-736, -776, -308⟩], [⟨-208, -172, -110⟩], [⟨208, 172, 110⟩]]
def Smy_n : P2 := [[⟨-304, -308, -130⟩, ⟨464, 492, 206⟩], [⟨-8, -30, -11⟩, ⟨-88, -122, -49⟩], [⟨104, 134, 63⟩, ⟨-104, -86, -55⟩]]
def Smy_d : P2 := [[⟨-736, -776, -308⟩], [⟨-208, -172, -110⟩], [⟨208, 172, 110⟩]]
def hAX : P2 := [[⟨96, 104, 36⟩, ⟨-160, -152, -28⟩], [⟨-32, -56, 20⟩, ⟨320, 304, -104⟩], [⟨-8, 34, -91⟩, ⟨-536, -618, 311⟩], [⟨-128, -160, 48⟩, ⟨608, 808, -284⟩], [⟨72, 78, -13⟩, ⟨-232, -342, 105⟩]]
def hAY : P2 := []
def hAW : P2 := [[⟨192, 208, 104⟩], [⟨320, 304, -8⟩], [⟨-592, -588, 130⟩], [⟨544, 568, -244⟩], [⟨-272, -284, 122⟩]]
def hALX : P2 := [[⟨-4624, -4796, -1974⟩, ⟨5008, 5084, 2054⟩], [⟨5976, 6154, 2537⟩, ⟨-7128, -6954, -2681⟩], [⟨800, 952, 396⟩, ⟨608, -24, -380⟩], [⟨-2840, -3098, -1297⟩, ⟨1944, 2362, 1441⟩], [⟨688, 788, 338⟩, ⟨-432, -468, -434⟩]]
def hALY : P2 := []
def hALW : P2 := [[⟨-21472, -22408, -9236⟩], [⟨14864, 15676, 6518⟩], [⟨8288, 8296, 3268⟩], [⟨-8368, -8468, -3282⟩], [⟨1760, 1736, 564⟩]]
def hARX : P2 := [[⟨-2464, -2584, -1020⟩, ⟨1568, 1528, 556⟩], [⟨-5920, -6072, -2636⟩, ⟨3808, 4296, 2100⟩], [⟨-2488, -2802, -1005⟩, ⟨4024, 4018, 1165⟩], [⟨1624, 1866, 713⟩, ⟨-1560, -1690, -401⟩], [⟨1008, 964, 394⟩, ⟨-1136, -1060, -506⟩]]
def hARY : P2 := [[⟨-2080, -2168, -876⟩, ⟨3296, 3400, 1396⟩], [⟨-4896, -5048, -2124⟩, ⟨6656, 7040, 2880⟩], [⟨-1432, -1658, -641⟩, ⟨696, 626, 365⟩], [⟨1816, 2074, 849⟩, ⟨-2328, -2394, -1137⟩], [⟨1008, 964, 394⟩, ⟨-880, -868, -282⟩]]
def hARW : P2 := [[⟨-4928, -5168, -2168⟩], [⟨-13376, -13808, -5464⟩], [⟨-6256, -6692, -3194⟩], [⟨1328, 1524, 1026⟩], [⟨1760, 1736, 564⟩]]
def hApX : P2 := [[⟨1, 0, 0⟩, ⟨-1, 0, 0⟩]]
def hApY : P2 := [[⟨1, 0, 0⟩, ⟨-1, 0, 0⟩]]
def hApW : P2 := [[⟨2, 0, 0⟩]]
def hApLX : P2 := [[⟨-8, -6, -3⟩, ⟨8, 6, 3⟩], [⟨8, 6, 1⟩, ⟨-8, -6, -1⟩]]
def hApLY : P2 := [[⟨-8, -6, -3⟩, ⟨8, 6, 3⟩], [⟨8, 6, 1⟩, ⟨-8, -6, -1⟩]]
def hApLW : P2 := [[⟨-16, -20, -6⟩], [⟨0, 12, 2⟩]]
def hApRX : P2 := [[⟨8, 4, 2⟩, ⟨0, 0, -2⟩], [⟨0, 6, 1⟩, ⟨-8, -6, -1⟩]]
def hApRY : P2 := [[⟨8, 4, 2⟩, ⟨-16, -8, -2⟩], [⟨0, 6, 1⟩, ⟨8, -6, -1⟩]]
def hApRW : P2 := [[⟨16, 8, 4⟩], [⟨0, 12, 2⟩]]
def hBX : P2 := [[⟨96, 104, 52⟩], [⟨160, 120, 12⟩, ⟨-144, -124, -86⟩], [⟨-232, -70, 1⟩, ⟨-104, -246, 89⟩], [⟨112, -124, 10⟩, ⟨320, 560, -136⟩], [⟨24, 122, -31⟩, ⟨-232, -342, 105⟩]]
def hBY : P2 := [[⟨96, 104, 52⟩, ⟨-192, -208, -104⟩], [⟨160, 152, -4⟩, ⟨-320, -304, 8⟩], [⟨-296, -294, 65⟩, ⟨592, 588, -130⟩], [⟨272, 284, -122⟩, ⟨-544, -568, 244⟩], [⟨-136, -142, 61⟩, ⟨272, 284, -122⟩]]
def hBW : P2 := [[⟨192, 208, 104⟩], [⟨320, 304, -8⟩], [⟨-592, -588, 130⟩], [⟨544, 568, -244⟩], [⟨-272, -284, 122⟩]]
def hBLX : P2 := [[⟨-9200, -9668, -3978⟩, ⟨6704, 7092, 2914⟩], [⟨8072, 8638, 3531⟩, ⟨-2632, -3022, -1203⟩], [⟨3184, 2980, 1210⟩, ⟨-7472, -7412, -3074⟩], [⟨-4632, -4442, -1777⟩, ⟨6104, 5930, 2425⟩], [⟨1008, 964, 394⟩, ⟨-1136, -1060, -506⟩]]
def hBLY : P2 := [[⟨-8880, -9236, -3794⟩, ⟨14032, 14604, 6014⟩], [⟨8168, 8486, 3471⟩, ⟨-17320, -18038, -7447⟩], [⟨2640, 2732, 1166⟩, ⟨3280, 3468, 1470⟩], [⟨-4184, -4298, -1801⟩, ⟨2520, 2602, 1017⟩], [⟨1008, 964, 394⟩, ⟨-880, -868, -282⟩]]
def hBLW : P2 := [[⟨-21472, -22408, -9236⟩], [⟨14864, 15676, 6518⟩], [⟨8288, 8296, 3268⟩], [⟨-8368, -8468, -3282⟩], [⟨1760, 1736, 564⟩]]
def hBRX : P2 := [[⟨-2464, -2584, -1084⟩], [⟨-6688, -6776, -2796⟩, ⟨1808, 1788, 854⟩], [⟨-3384, -3986, -1469⟩, ⟨3848, 4254, 1339⟩], [⟨792, 1306, 273⟩, ⟨-216, -490, 295⟩], [⟨624, 548, 378⟩, ⟨-432, -468, -434⟩]]
def hBRY : P2 := [[⟨-2464, -2584, -1084⟩, ⟨4928, 5168, 2168⟩], [⟨-6688, -6904, -2732⟩, ⟨13376, 13808, 5464⟩], [⟨-3128, -3346, -1597⟩, ⟨6256, 6692, 3194⟩], [⟨664, 762, 513⟩, ⟨-1328, -1524, -1026⟩], [⟨880, 868, 282⟩, ⟨-1760, -1736, -564⟩]]
def hBRW : P2 := [[⟨-4928, -5168, -2168⟩], [⟨-13376, -13808, -5464⟩], [⟨-6256, -6692, -3194⟩], [⟨1328, 1524, 1026⟩], [⟨1760, 1736, 564⟩]]
def hSaX : P2 := []
def hSaY : P2 := []
def hSaW : P2 := [[⟨1, 0, 0⟩]]
def hSbX : P2 := [[⟨1, 0, 0⟩]]
def hSbY : P2 := [[⟨1, 0, 0⟩, ⟨-2, 0, 0⟩]]
def hSbW : P2 := [[⟨2, 0, 0⟩]]
def hSmX : P2 := [[⟨-16, -12, -6⟩, ⟨16, 4, 2⟩], [⟨8, -2, -1⟩, ⟨-24, 10, 5⟩], [⟨-8, 2, 5⟩, ⟨24, -10, -5⟩]]
def hSmY : P2 := [[⟨-16, -12, -6⟩, ⟨16, 20, 10⟩], [⟨8, -2, -1⟩, ⟨8, -6, -3⟩], [⟨-8, 2, 5⟩, ⟨-8, 6, -5⟩]]
def hSmW : P2 := [[⟨-32, -40, -12⟩], [⟨-16, 12, -10⟩], [⟨16, -12, 10⟩]]
def hZX : P2 := [[⟨-4, -2, 0⟩, ⟨4, 0, 1⟩], [⟨8, 0, -1⟩, ⟨-12, 8, -1⟩], [⟨-4, 2, 0⟩, ⟨12, -8, 1⟩]]
def hZY : P2 := [[⟨0, -2, 0⟩, ⟨0, 4, 0⟩], [⟨0, 4, -1⟩, ⟨4, -8, 1⟩], [⟨0, -2, 1⟩, ⟨-4, 4, -1⟩]]
def hZW : P2 := [[⟨0, -4, 0⟩], [⟨-8, 8, -2⟩], [⟨8, -8, 2⟩]]
def hZLX : P2 := [[⟨-32, -24, -8⟩, ⟨32, 24, 12⟩], [⟨16, -4, -2⟩, ⟨-16, 20, -6⟩], [⟨8, 14, 3⟩, ⟨8, -30, 1⟩]]
def hZLY : P2 := [[⟨-16, -12, -2⟩, ⟨16, 20, 2⟩], [⟨24, 10, -3⟩, ⟨-8, -26, 3⟩], [⟨-8, 2, 5⟩, ⟨-8, 6, -5⟩]]
def hZLW : P2 := [[⟨-32, -40, -12⟩], [⟨-16, 12, -10⟩], [⟨16, -12, 10⟩]]
def hZRX : P2 := [[⟨-32, -20, -6⟩, ⟨24, 14, 7⟩], [⟨24, -10, -5⟩, ⟨0, 40, 4⟩], [⟨-8, 10, 1⟩, ⟨8, -30, 1⟩]]
def hZRY : P2 := [[⟨-16, -20, -6⟩, ⟨32, 40, 12⟩], [⟨8, 6, -5⟩, ⟨-8, -26, 3⟩], [⟨-8, 2, 5⟩, ⟨-8, 6, -5⟩]]
def hZRW : P2 := [[⟨-32, -40, -12⟩], [⟨-16, 12, -10⟩], [⟨16, -12, 10⟩]]
def hcaX : P2 := [[⟨160, 184, 76⟩, ⟨-272, -284, -102⟩], [⟨160, 72, 36⟩, ⟨72, 94, -85⟩], [⟨-216, -42, -57⟩, ⟨-232, -342, 233⟩], [⟨-16, -140, 18⟩, ⟨472, 666, -223⟩], [⟨72, 78, -13⟩, ⟨-232, -342, 105⟩]]
def hcaY : P2 := [[⟨64, 80, 40⟩, ⟨-112, -132, -74⟩], [⟨128, 48, -24⟩, ⟨-136, -78, 93⟩], [⟨-400, -204, 18⟩, ⟨552, 486, -97⟩], [⟨320, 96, -64⟩, ⟨-440, -418, 139⟩], [⟨-112, -20, 30⟩, ⟨136, 142, -61⟩]]
def hcaW : P2 := [[⟨192, 208, 104⟩], [⟨320, 304, -8⟩], [⟨-592, -588, 130⟩], [⟨544, 568, -244⟩], [⟨-272, -284, 122⟩]]
def hcaLX : P2 := [[⟨-13136, -13676, -5614⟩, ⟨15632, 16252, 6678⟩], [⟨12696, 13178, 5377⟩, ⟨-17720, -18258, -7453⟩], [⟨3696, 3876, 1658⟩, ⟨208, -116, -194⟩], [⟨-6376, -6630, -2799⟩, ⟨4808, 5294, 2403⟩], [⟨1424, 1500, 646⟩, ⟨-1104, -1196, -654⟩]]
def hcaLY : P2 := [[⟨-4256, -4440, -1820⟩, ⟨5312, 5584, 2312⟩], [⟨5488, 5732, 2330⟩, ⟨-7952, -8444, -3542⟩], [⟨832, 816, 376⟩, ⟨1120, 1384, 708⟩], [⟨-2800, -2820, -1194⟩, ⟨2192, 2204, 742⟩], [⟨736, 712, 308⟩, ⟨-672, -728, -220⟩]]
def hcaLW : P2 := [[⟨-21472, -22408, -9236⟩], [⟨14864, 15676, 6518⟩], [⟨8288, 8296, 3268⟩], [⟨-8368, -8468, -3282⟩], [⟨1760, 1736, 564⟩]]
def hcaRX : P2 := [[⟨-2720, -2904, -1180⟩, ⟨2512, 2636, 1054⟩], [⟨-7456, -7544, -3180⟩, ⟨7784, 8134, 3551⟩], [⟨-4344, -4770, -1829⟩, ⟨7304, 7486, 2635⟩], [⟨664, 762, 193⟩, ⟨-1072, -948, 30⟩], [⟨624, 676, 314⟩, ⟨-896, -1056, -592⟩]]
def hcaRY : P2 := [[⟨-2336, -2488, -1036⟩, ⟨4240, 4508, 1894⟩], [⟨-6176, -6200, -2508⟩, ⟨9688, 9770, 3833⟩], [⟨-2008, -2474, -1081⟩, ⟨944, 1364, 882⟩], [⟨1432, 1786, 769⟩, ⟨-2088, -2390, -1223⟩], [⟨1008, 964, 394⟩, ⟨-880, -868, -282⟩]]
def hcaRW : P2 := [[⟨-4928, -5168, -2168⟩], [⟨-13376, -13808, -5464⟩], [⟨-6256, -6692, -3194⟩], [⟨1328, 1524, 1026⟩], [⟨1760, 1736, 564⟩]]
def hcbX : P2 := [[⟨128, 160, 64⟩, ⟨-192, -208, -72⟩], [⟨224, 72, 52⟩, ⟨-96, -40, -132⟩], [⟨-256, 96, -48⟩, ⟨-208, -396, 194⟩], [⟨88, -246, 41⟩, ⟨456, 702, -197⟩], [⟨24, 122, -31⟩, ⟨-232, -342, 105⟩]]
def hcbY : P2 := [[⟨96, 104, 52⟩, ⟨-192, -208, -104⟩], [⟨128, 96, -16⟩, ⟨-128, -96, 80⟩], [⟨-360, -246, 25⟩, ⟨544, 504, -84⟩], [⟨296, 118, -73⟩, ⟨-440, -418, 139⟩], [⟨-112, -20, 30⟩, ⟨136, 142, -61⟩]]
def hcbW : P2 := [[⟨192, 208, 104⟩], [⟨320, 304, -8⟩], [⟨-592, -588, 130⟩], [⟨544, 568, -244⟩], [⟨-272, -284, 122⟩]]
def hcbLX : P2 := [[⟨-13136, -13676, -5614⟩, ⟨15632, 16252, 6678⟩], [⟨11368, 11782, 4799⟩, ⟨-15592, -16038, -6543⟩], [⟨4040, 4270, 1827⟩, ⟨-1288, -1694, -827⟩], [⟨-5680, -5940, -2530⟩, ⟨4656, 5172, 2338⟩], [⟨1152, 1248, 560⟩, ⟨-896, -1056, -592⟩]]
def hcbLY : P2 := [[⟨-6912, -7232, -2976⟩, ⟨9568, 10024, 4132⟩], [⟨7504, 7916, 3246⟩, ⟨-13072, -13820, -5718⟩], [⟨1880, 1802, 745⟩, ⟨2312, 2718, 1211⟩], [⟨-4040, -4014, -1635⟩, ⟨2760, 2606, 931⟩], [⟨1008, 964, 394⟩, ⟨-880, -868, -282⟩]]
def hcbLW : P2 := [[⟨-21472, -22408, -9236⟩], [⟨14864, 15676, 6518⟩], [⟨8288, 8296, 3268⟩], [⟨-8368, -8468, -3282⟩], [⟨1760, 1736, 564⟩]]
def hcbRX : P2 := [[⟨-2592, -2808, -1132⟩, ⟨1824, 1976, 780⟩], [⟨-7328, -7256, -3100⟩, ⟨7296, 7392, 3248⟩], [⟨-4248, -4922, -1825⟩, ⟨8008, 8590, 3091⟩], [⟨376, 642, 85⟩, ⟨-392, -510, 213⟩], [⟨560, 564, 290⟩, ⟨-1104, -1196, -654⟩]]
def hcbRY : P2 := [[⟨-2464, -2584, -1084⟩, ⟨4928, 5168, 2168⟩], [⟨-6560, -6680, -2684⟩, ⟨11552, 11832, 4684⟩], [⟨-2616, -3090, -1341⟩, ⟨2592, 3064, 1580⟩], [⟨1016, 1442, 613⟩, ⟨-1824, -2232, -1164⟩], [⟨944, 852, 370⟩, ⟨-1088, -1008, -344⟩]]
def hcbRW : P2 := [[⟨-4928, -5168, -2168⟩], [⟨-13376, -13808, -5464⟩], [⟨-6256, -6692, -3194⟩], [⟨1328, 1524, 1026⟩], [⟨1760, 1736, 564⟩]]
def hcmX : P2 := [[⟨96, 136, 52⟩, ⟨-112, -132, -42⟩], [⟨192, 0, 32⟩, ⟨-24, 54, -89⟩], [⟨-296, 90, -63⟩, ⟨-208, -396, 194⟩], [⟨72, -226, 43⟩, ⟨464, 684, -210⟩], [⟨48, 100, -22⟩, ⟨-232, -342, 105⟩]]
def hcmY : P2 := [[⟨64, 80, 40⟩, ⟨-112, -132, -74⟩], [⟨160, 72, -12⟩, ⟨-216, -154, 63⟩], [⟨-400, -156, 26⟩, ⟨560, 468, -110⟩], [⟨360, 54, -57⟩, ⟨-448, -400, 152⟩], [⟨-136, 2, 21⟩, ⟨136, 142, -61⟩]]
def hcmW : P2 := [[⟨192, 208, 104⟩], [⟨320, 304, -8⟩], [⟨-592, -588, 130⟩], [⟨544, 568, -244⟩], [⟨-272, -284, 122⟩]]
def hgLamX : P2 := [[⟨-10480, -10884, -4458⟩, ⟨11376, 11812, 4858⟩], [⟨10680, 10994, 4461⟩, ⟨-12600, -12882, -5277⟩], [⟨2648, 2890, 1289⟩, ⟨-984, -1450, -697⟩], [⟨-5136, -5436, -2358⟩, ⟨4240, 4892, 2214⟩], [⟨1152, 1248, 560⟩, ⟨-896, -1056, -592⟩]]
def hgLamY : P2 := [[⟨-2928, -3044, -1242⟩, ⟨3184, 3364, 1402⟩], [⟨3816, 3942, 1583⟩, ⟨-4328, -4646, -1999⟩], [⟨480, 520, 276⟩, ⟨-224, -72, 140⟩], [⟨-1832, -1878, -839⟩, ⟨1832, 1942, 615⟩], [⟨464, 460, 222⟩, ⟨-464, -588, -158⟩]]
def hgLamW : P2 := [[⟨-21472, -22408, -9236⟩], [⟨14864, 15676, 6518⟩], [⟨8288, 8296, 3268⟩], [⟨-8368, -8468, -3282⟩], [⟨1760, 1736, 564⟩]]
def hgLmbX : P2 := [[⟨-10480, -10884, -4458⟩, ⟨11376, 11812, 4858⟩], [⟨9352, 9598, 3883⟩, ⟨-10472, -10662, -4367⟩], [⟨2992, 3284, 1458⟩, ⟨-2480, -3028, -1330⟩], [⟨-4440, -4746, -2089⟩, ⟨4088, 4770, 2149⟩], [⟨880, 996, 474⟩, ⟨-688, -916, -530⟩]]
def hgLmbY : P2 := [[⟨-8240, -8628, -3554⟩, ⟨11696, 12244, 5042⟩], [⟨7848, 8310, 3415⟩, ⟨-14568, -15398, -6351⟩], [⟨2576, 2492, 1014⟩, ⟨2160, 2596, 1146⟩], [⟨-4312, -4266, -1721⟩, ⟨2968, 2746, 993⟩], [⟨1008, 964, 394⟩, ⟨-880, -868, -282⟩]]
def hgLmbW : P2 := [[⟨-21472, -22408, -9236⟩], [⟨14864, 15676, 6518⟩], [⟨8288, 8296, 3268⟩], [⟨-8368, -8468, -3282⟩], [⟨1760, 1736, 564⟩]]
def hgRamX : P2 := [[⟨-2592, -2808, -1132⟩, ⟨1824, 1976, 780⟩], [⟨-7072, -7064, -3004⟩, ⟨5920, 6072, 2700⟩], [⟨-3736, -4154, -1569⟩, ⟨5656, 5786, 1937⟩], [⟨1080, 1106, 349⟩, ⟨-1336, -1106, -29⟩], [⟨688, 788, 338⟩, ⟨-688, -916, -530⟩]]
def hgRamY : P2 := [[⟨-2208, -2392, -988⟩, ⟨3552, 3848, 1620⟩], [⟨-5920, -5816, -2380⟩, ⟨8512, 8368, 3256⟩], [⟨-1656, -2242, -949⟩, ⟨472, 1066, 761⟩], [⟨1496, 1898, 793⟩, ⟨-1880, -2250, -1161⟩], [⟨1008, 964, 394⟩, ⟨-880, -868, -282⟩]]
def hgRamW : P2 := [[⟨-4928, -5168, -2168⟩], [⟨-13376, -13808, -5464⟩], [⟨-6256, -6692, -3194⟩], [⟨1328, 1524, 1026⟩], [⟨1760, 1736, 564⟩]]
def hgRmbX : P2 := [[⟨-2464, -2712, -1084⟩, ⟨1136, 1316, 506⟩], [⟨-6944, -6776, -2924⟩, ⟨5432, 5330, 2397⟩], [⟨-3640, -4306, -1565⟩, ⟨6360, 6890, 2393⟩], [⟨792, 986, 241⟩, ⟨-656, -668, 154⟩], [⟨624, 676, 314⟩, ⟨-896, -1056, -592⟩]]
def hgRmbY : P2 := [[⟨-2464, -2584, -1084⟩, ⟨4928, 5168, 2168⟩], [⟨-6688, -6776, -2732⟩, ⟨12240, 12492, 4958⟩], [⟨-2872, -3474, -1469⟩, ⟨3768, 4466, 2157⟩], [⟨664, 1210, 481⟩, ⟨-1352, -1934, -1043⟩], [⟨880, 740, 346⟩, ⟨-1296, -1148, -406⟩]]
def hgRmbW : P2 := [[⟨-4928, -5168, -2168⟩], [⟨-13376, -13808, -5464⟩], [⟨-6256, -6692, -3194⟩], [⟨1328, 1524, 1026⟩], [⟨1760, 1736, 564⟩]]

def rR : RE := RE.s / (1 - RE.s)
def La1 : RE := RE.lit La1_n La1_d
def La2 : RE := RE.lit La2_n La2_d
def La3 : RE := RE.lit La3_n La3_d
def Ra1 : RE := RE.lit Ra1_n Ra1_d
def Ra2 : RE := RE.lit Ra2_n Ra2_d
def Ra3 : RE := RE.lit Ra3_n Ra3_d
def SmL : RP := (RE.lit Smx_n Smx_d, RE.lit Smy_n Smy_d)

def mirror : PR → RP
  | .P i => contYR RE.tau rR (1 - RE.w) RE.w (0, 0) i
  | .L i => contYR RE.tau La1 La2 La3 (0, 0) i
  | .R i => contYR RE.tau Ra1 Ra2 Ra3 SmL i
  | .H i => hexYR RE.tau rR (1 - RE.w) RE.w (0, 0) i
  | .HL i => hexYR RE.tau La1 La2 La3 (0, 0) i
  | .HR i => hexYR RE.tau Ra1 Ra2 Ra3 SmL i

def hX : PR → P2
  | .P 0 => hSaX
  | .P 1 => hAX
  | .P 2 => hcaX
  | .P 3 => hZX
  | .P 4 => hcbX
  | .P 5 => hBX
  | .P 6 => hSbX
  | .P 7 => hApX
  | .L 0 => hSaX
  | .L 1 => hALX
  | .L 2 => hcaLX
  | .L 3 => hZLX
  | .L 4 => hcbLX
  | .L 5 => hBLX
  | .L 6 => hSmX
  | .L 7 => hApLX
  | .R 0 => hSmX
  | .R 1 => hARX
  | .R 2 => hcaRX
  | .R 3 => hZRX
  | .R 4 => hcbRX
  | .R 5 => hBRX
  | .R 6 => hSbX
  | .R 7 => hApRX
  | .H 0 => hZX
  | .H 1 => hcaX
  | .H 2 => hZLX
  | .H 3 => hcmX
  | .H 4 => hZRX
  | .H 5 => hcbX
  | .HL 2 => hgLamX
  | .HL 4 => hgLmbX
  | .HR 2 => hgRamX
  | .HR 4 => hgRmbX
  | _ => []
def hY : PR → P2
  | .P 0 => hSaY
  | .P 1 => hAY
  | .P 2 => hcaY
  | .P 3 => hZY
  | .P 4 => hcbY
  | .P 5 => hBY
  | .P 6 => hSbY
  | .P 7 => hApY
  | .L 0 => hSaY
  | .L 1 => hALY
  | .L 2 => hcaLY
  | .L 3 => hZLY
  | .L 4 => hcbLY
  | .L 5 => hBLY
  | .L 6 => hSmY
  | .L 7 => hApLY
  | .R 0 => hSmY
  | .R 1 => hARY
  | .R 2 => hcaRY
  | .R 3 => hZRY
  | .R 4 => hcbRY
  | .R 5 => hBRY
  | .R 6 => hSbY
  | .R 7 => hApRY
  | .H 0 => hZY
  | .H 1 => hcaY
  | .H 2 => hZLY
  | .H 3 => hcmY
  | .H 4 => hZRY
  | .H 5 => hcbY
  | .HL 2 => hgLamY
  | .HL 4 => hgLmbY
  | .HR 2 => hgRamY
  | .HR 4 => hgRmbY
  | _ => []
def hW : PR → P2
  | .P 0 => hSaW
  | .P 1 => hAW
  | .P 2 => hcaW
  | .P 3 => hZW
  | .P 4 => hcbW
  | .P 5 => hBW
  | .P 6 => hSbW
  | .P 7 => hApW
  | .L 0 => hSaW
  | .L 1 => hALW
  | .L 2 => hcaLW
  | .L 3 => hZLW
  | .L 4 => hcbLW
  | .L 5 => hBLW
  | .L 6 => hSmW
  | .L 7 => hApLW
  | .R 0 => hSmW
  | .R 1 => hARW
  | .R 2 => hcaRW
  | .R 3 => hZRW
  | .R 4 => hcbRW
  | .R 5 => hBRW
  | .R 6 => hSbW
  | .R 7 => hApRW
  | .H 0 => hZW
  | .H 1 => hcaW
  | .H 2 => hZLW
  | .H 3 => hcmW
  | .H 4 => hZRW
  | .H 5 => hcbW
  | .HL 2 => hgLamW
  | .HL 4 => hgLmbW
  | .HR 2 => hgRamW
  | .HR 4 => hgRmbW
  | _ => []

/-! ## Arguments -/

def argsOK : Bool :=
  stepOK (1 + rR) La1_n La1_d && stepOK (sXR rR RE.tau * (1 - RE.w)) La2_n La2_d &&
  stepOK (sYR rR RE.tau * RE.w) La3_n La3_d && stepOK (rR / (1 + rR)) Ra1_n Ra1_d &&
  stepOK ((1 - sXR rR RE.tau) * (1 - RE.w)) Ra2_n Ra2_d && stepOK ((1 - sYR rR RE.tau) * RE.w) Ra3_n Ra3_d &&
  stepOK (SmR RE.tau rR (1 - RE.w) RE.w (0, 0)).1 Smx_n Smx_d &&
  stepOK (SmR RE.tau rR (1 - RE.w) RE.w (0, 0)).2 Smy_n Smy_d

theorem argsOK_true : argsOK = true := by decide +kernel

theorem args_eval {s q : ℝ} (hs0 : 0 < s) (hs1 : s < 1) (hq0 : 0 < q) (hq1 : q < 1) :
    RE.eval s q La1 = 1 + s / (1 - s) ∧ RE.eval s q La2 = sX (s / (1 - s)) tau * (1 - q) ∧
    RE.eval s q La3 = sY (s / (1 - s)) tau * q ∧ RE.eval s q Ra1 = s / (1 - s) / (1 + s / (1 - s)) ∧
    RE.eval s q Ra2 = (1 - sX (s / (1 - s)) tau) * (1 - q) ∧ RE.eval s q Ra3 = (1 - sY (s / (1 - s)) tau) * q ∧
    evalP s q SmL = Sm tau (s / (1 - s)) (1 - q) q (0, 0) := by
  have h := argsOK_true
  simp only [argsOK, Bool.and_eq_true] at h
  obtain ⟨⟨⟨⟨⟨⟨⟨h1, h2⟩, h3⟩, h4⟩, h5⟩, h6⟩, h7⟩, h8⟩ := h
  have e1 := (stepOK_sound h1 hs0 hs1 hq0 hq1).1
  have e2 := (stepOK_sound h2 hs0 hs1 hq0 hq1).1
  have e3 := (stepOK_sound h3 hs0 hs1 hq0 hq1).1
  have e4 := (stepOK_sound h4 hs0 hs1 hq0 hq1).1
  have e5 := (stepOK_sound h5 hs0 hs1 hq0 hq1).1
  have e6 := (stepOK_sound h6 hs0 hs1 hq0 hq1).1
  have e7 := (stepOK_sound h7 hs0 hs1 hq0 hq1).1
  have e8 := (stepOK_sound h8 hs0 hs1 hq0 hq1).1
  have hSm := evalP_SmR s q RE.tau rR (1 - RE.w) RE.w (0, 0)
  have hSm1 := congrArg Prod.fst hSm
  have hSm2 := congrArg Prod.snd hSm
  simp only [evalP] at hSm1 hSm2
  rw [e7] at hSm1
  rw [e8] at hSm2
  simp only [rR, RE.eval_add', RE.eval_sub', RE.eval_mul', RE.eval_div', RE.eval_one', RE.eval_s, RE.eval_w,
    RE.eval_tau, RE.eval_zero', eval_sXR, eval_sYR] at e1 e2 e3 e4 e5 e6 hSm1 hSm2
  refine ⟨e1.symm, e2.symm, e3.symm, e4.symm, e5.symm, e6.symm, ?_⟩
  simp only [evalP, SmL, RE.eval]
  rw [hSm1, hSm2]

theorem node_args (s q : ℝ) : evalP s q ((0, 0) : RP) = (0, 0) ∧ RE.eval s q rR = s / (1 - s) ∧
    RE.eval s q (1 - RE.w) = 1 - q ∧ RE.eval s q RE.w = q ∧ RE.eval s q RE.tau = tau := by
  simp [evalP, rR]

/-- The mirror of a role evaluates to the actual object. -/
theorem mirror_eval {s q : ℝ} (hs0 : 0 < s) (hs1 : s < 1) (hq0 : 0 < q) (hq1 : q < 1) (ρ : PR) :
    evalP s q (mirror ρ) = ptObj ρ s q := by
  obtain ⟨a1, a2, a3, a4, a5, a6, a7⟩ := args_eval hs0 hs1 hq0 hq1
  obtain ⟨n1, n2, n3, n4, n5⟩ := node_args s q
  cases ρ with
  | P i => simp only [mirror, ptObj]; rw [evalP_contYR, n1, n2, n3, n4, n5]
  | L i => simp only [mirror, ptObj, contL]; rw [evalP_contYR, n1, n5, a1, a2, a3]
  | R i => simp only [mirror, ptObj, contR]; rw [evalP_contYR, n5, a4, a5, a6, a7]
  | H i => simp only [mirror, ptObj]; rw [evalP_hexYR, n1, n2, n3, n4, n5]
  | HL i => simp only [mirror, ptObj, hexL]; rw [evalP_hexYR, n1, n5, a1, a2, a3]
  | HR i => simp only [mirror, ptObj, hexR]; rw [evalP_hexYR, n5, a4, a5, a6, a7]

def roleOK (ρ : PR) : Bool := stepOK (mirror ρ).1 (hX ρ) (hW ρ) && stepOK (mirror ρ).2 (hY ρ) (hW ρ)

/-- **Point lemma.** -/
theorem pt_eq {ρ : PR} (h : roleOK ρ = true) {s q : ℝ} (hs0 : 0 < s) (hs1 : s < 1) (hq0 : 0 < q) (hq1 : q < 1) :
    ptObj ρ s q = (ev (hX ρ) s q / ev (hW ρ) s q, ev (hY ρ) s q / ev (hW ρ) s q) ∧ ev (hW ρ) s q ≠ 0 := by
  simp only [roleOK, Bool.and_eq_true] at h
  have e1 := stepOK_sound h.1 hs0 hs1 hq0 hq1
  have e2 := stepOK_sound h.2 hs0 hs1 hq0 hq1
  refine ⟨?_, e1.2⟩
  rw [← mirror_eval hs0 hs1 hq0 hq1 ρ]
  simp only [evalP]
  rw [e1.1, e2.1]

theorem ok_P0 : roleOK (.P 0) = true := by decide +kernel
theorem ok_P1 : roleOK (.P 1) = true := by decide +kernel
theorem ok_P2 : roleOK (.P 2) = true := by decide +kernel
theorem ok_P3 : roleOK (.P 3) = true := by decide +kernel
theorem ok_P4 : roleOK (.P 4) = true := by decide +kernel
theorem ok_P5 : roleOK (.P 5) = true := by decide +kernel
theorem ok_P6 : roleOK (.P 6) = true := by decide +kernel
theorem ok_P7 : roleOK (.P 7) = true := by decide +kernel
theorem ok_L0 : roleOK (.L 0) = true := by decide +kernel
theorem ok_L1 : roleOK (.L 1) = true := by decide +kernel
theorem ok_L2 : roleOK (.L 2) = true := by decide +kernel
theorem ok_L3 : roleOK (.L 3) = true := by decide +kernel
theorem ok_L4 : roleOK (.L 4) = true := by decide +kernel
theorem ok_L5 : roleOK (.L 5) = true := by decide +kernel
theorem ok_L6 : roleOK (.L 6) = true := by decide +kernel
theorem ok_L7 : roleOK (.L 7) = true := by decide +kernel
theorem ok_R0 : roleOK (.R 0) = true := by decide +kernel
theorem ok_R1 : roleOK (.R 1) = true := by decide +kernel
theorem ok_R2 : roleOK (.R 2) = true := by decide +kernel
theorem ok_R3 : roleOK (.R 3) = true := by decide +kernel
theorem ok_R4 : roleOK (.R 4) = true := by decide +kernel
theorem ok_R5 : roleOK (.R 5) = true := by decide +kernel
theorem ok_R6 : roleOK (.R 6) = true := by decide +kernel
theorem ok_R7 : roleOK (.R 7) = true := by decide +kernel
theorem ok_H0 : roleOK (.H 0) = true := by decide +kernel
theorem ok_H1 : roleOK (.H 1) = true := by decide +kernel
theorem ok_H2 : roleOK (.H 2) = true := by decide +kernel
theorem ok_H3 : roleOK (.H 3) = true := by decide +kernel
theorem ok_H4 : roleOK (.H 4) = true := by decide +kernel
theorem ok_H5 : roleOK (.H 5) = true := by decide +kernel
theorem ok_HL2 : roleOK (.HL 2) = true := by decide +kernel
theorem ok_HL4 : roleOK (.HL 4) = true := by decide +kernel
theorem ok_HR2 : roleOK (.HR 2) = true := by decide +kernel
theorem ok_HR4 : roleOK (.HR 4) = true := by decide +kernel

/-! ## Signs of the weights -/

def wsg : PR → Int
  | .P 0 => 1
  | .P 1 => 1
  | .P 2 => 1
  | .P 3 => -1
  | .P 4 => 1
  | .P 5 => 1
  | .P 6 => 1
  | .P 7 => 1
  | .L 0 => 1
  | .L 1 => -1
  | .L 2 => -1
  | .L 3 => -1
  | .L 4 => -1
  | .L 5 => -1
  | .L 6 => -1
  | .L 7 => -1
  | .R 0 => -1
  | .R 1 => -1
  | .R 2 => -1
  | .R 3 => -1
  | .R 4 => -1
  | .R 5 => -1
  | .R 6 => 1
  | .R 7 => 1
  | .H 0 => -1
  | .H 1 => 1
  | .H 2 => -1
  | .H 3 => 1
  | .H 4 => -1
  | .H 5 => 1
  | .HL 2 => -1
  | .HL 4 => -1
  | .HR 2 => -1
  | .HR 4 => -1
  | _ => 1

def wOK (ρ : PR) : Bool := posOpen (mul (const (QS.ofInt (wsg ρ))) (hW ρ)) && decide (wsg ρ * wsg ρ = 1)

theorem wsg_pos {ρ : PR} (h : wOK ρ = true) {s q : ℝ} (hs0 : 0 < s) (hs1 : s < 1) (hq0 : 0 < q) (hq1 : q < 1) :
    0 < (wsg ρ : ℝ) * ev (hW ρ) s q ∧ (wsg ρ : ℝ) * wsg ρ = 1 := by
  simp only [wOK, Bool.and_eq_true, decide_eq_true_eq] at h
  have := posOpen_sound h.1 hs0 hs1 hq0 hq1
  simp only [ev_mul, ev_const, QS.val_ofInt] at this
  exact ⟨this, by exact_mod_cast h.2⟩

theorem wok_P0 : wOK (.P 0) = true := by decide +kernel
theorem wok_P1 : wOK (.P 1) = true := by decide +kernel
theorem wok_P2 : wOK (.P 2) = true := by decide +kernel
theorem wok_P3 : wOK (.P 3) = true := by decide +kernel
theorem wok_P4 : wOK (.P 4) = true := by decide +kernel
theorem wok_P5 : wOK (.P 5) = true := by decide +kernel
theorem wok_P6 : wOK (.P 6) = true := by decide +kernel
theorem wok_P7 : wOK (.P 7) = true := by decide +kernel
theorem wok_L0 : wOK (.L 0) = true := by decide +kernel
theorem wok_L1 : wOK (.L 1) = true := by decide +kernel
theorem wok_L2 : wOK (.L 2) = true := by decide +kernel
theorem wok_L3 : wOK (.L 3) = true := by decide +kernel
theorem wok_L4 : wOK (.L 4) = true := by decide +kernel
theorem wok_L5 : wOK (.L 5) = true := by decide +kernel
theorem wok_L6 : wOK (.L 6) = true := by decide +kernel
theorem wok_L7 : wOK (.L 7) = true := by decide +kernel
theorem wok_R0 : wOK (.R 0) = true := by decide +kernel
theorem wok_R1 : wOK (.R 1) = true := by decide +kernel
theorem wok_R2 : wOK (.R 2) = true := by decide +kernel
theorem wok_R3 : wOK (.R 3) = true := by decide +kernel
theorem wok_R4 : wOK (.R 4) = true := by decide +kernel
theorem wok_R5 : wOK (.R 5) = true := by decide +kernel
theorem wok_R6 : wOK (.R 6) = true := by decide +kernel
theorem wok_R7 : wOK (.R 7) = true := by decide +kernel
theorem wok_H0 : wOK (.H 0) = true := by decide +kernel
theorem wok_H1 : wOK (.H 1) = true := by decide +kernel
theorem wok_H2 : wOK (.H 2) = true := by decide +kernel
theorem wok_H3 : wOK (.H 3) = true := by decide +kernel
theorem wok_H4 : wOK (.H 4) = true := by decide +kernel
theorem wok_H5 : wOK (.H 5) = true := by decide +kernel
theorem wok_HL2 : wOK (.HL 2) = true := by decide +kernel
theorem wok_HL4 : wOK (.HL 4) = true := by decide +kernel
theorem wok_HR2 : wOK (.HR 2) = true := by decide +kernel
theorem wok_HR4 : wOK (.HR 4) = true := by decide +kernel

end SandpileL8.YPoints
