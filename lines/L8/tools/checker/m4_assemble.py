import pickle, sys
D = pickle.load(open("m4_rec.pkl", "rb")); REC = D["REC"]; FANS = D["FANS"]; NAMES = D["NAMES"]
pieces = pickle.load(open("m4_pieces2.pkl", "rb"))
canon = pickle.load(open("m4_pieces.pkl", "rb"))["canon"]
I = pickle.load(open("m4_inst.pkl", "rb"))["out"]
from fractions import Fraction as F
def key(o): return (o["k"], tuple(o["names"]), o["sg"], o["box"], o["kind"])
idx = {key(o): i for i, o in enumerate(I)}
def T(k, t, kind):
    _, a, b, x, sg = t
    return f"t{idx[(k, (a, b, a, x), sg, (0, 0, 0, 0), kind)]}"
def bb(x): return "true" if x else "false"
only = [int(a) for a in sys.argv[1:]] or None
def splits(nang): return [(a, b) for a in range(1, nang) for b in range(a + 1, nang)]
out = []
pieceList = sorted(FANS)
for k in pieceList:
    if only and k not in only: continue
    fans, CUR, kind = FANS[k]
    o0, o1 = bb(pieces[k]["ow0"]), bb(pieces[k]["ow1"])
    P = lambda nm: f"(pt{k} (.{canon[nm]}) s w)"
    dom = f"∀ s w : ℝ, 0 < s → s < 1 → 0 ≤ w → w ≤ 1 → ({o0} = true → w ≠ 0) → ({o1} = true → w ≠ 1) →"
    args = "hs0 hs1 hw0 hw1 f0 f1"
    spec = {}
    for key_ in "PLR":
        v, Vs = fans[key_]
        r3 = [r for r in REC if r["k"] == k and r["rel"][1] == "fan3" and r["rel"][2] == key_][0]
        c, pair = r3["rel"][3], r3["rel"][4]
        nang = len(Vs) - 1
        a, b = splits(nang)[pair]
        verts = CUR.get(key_, NAMES[key_])
        drop = None
        if key_ in CUR:
            dv = [x for x in NAMES[key_] if x not in CUR[key_]][0]; drop = NAMES[key_].index(dv)
        spec[key_] = (drop, c)
        lst = "[" + ", ".join(P(x) for x in Vs) + "]"
        L = [f"theorem vf{k}{key_} : {dom}\n    ValidFan3 {P(v)} {lst} := by",
             f"  intro s w {args}",
             f"  refine ⟨?_, ?_, {a}, {b}, by norm_num, by norm_num, by simp, ?_⟩",
             f"  · intro i hi",
             f"    have hi' : i < {nang} := by simp at hi; omega",
             f"    interval_cases i"]
        for i in range(nang):
            L.append(f"    · have h := {T(k, ('o', v, Vs[i], Vs[i+1], 1), 'P')}.at {args}")
            L.append(f"      simpa [pt{k}, orient_eq_cross4] using h")
        L.append(f"  · have h := {T(k, ('o', v, Vs[-1], Vs[0], 1), 'P')}.at {args}")
        L.append(f"    simpa [pt{k}, orient_eq_cross4] using h")
        L.append(f"  · intro p q hpq j h1 h2")
        L.append(f"    simp only [List.mem_cons, Prod.mk.injEq, List.mem_nil_iff, or_false, List.length_cons, List.length_nil] at hpq")
        L.append(f"    rcases hpq with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩")
        for (p, q) in ((0, a), (a, b), (b, nang)):
            js = list(range(p + 2, q + 1))
            if not js:
                L.append(f"    · omega")
                continue
            L.append(f"    · interval_cases j")
            for j in js:
                L.append(f"      · have h := {T(k, ('o', v, Vs[p], Vs[j], 1), 'N')}.at {args}")
                L.append(f"        simpa [pt{k}, orient_eq_cross4] using h")
        out.append("\n".join(L))
    out.append(f"def spec{k} : FanSpec × FanSpec × FanSpec := ({spec['P']!r}, {spec['L']!r}, {spec['R']!r})".replace("None", "none").replace("(0,", "(some 0,") if False else
               f"def fP{k} : FanSpec := ({'none' if spec['P'][0] is None else 'some ' + str(spec['P'][0])}, {spec['P'][1]})\n"
               f"def fL{k} : FanSpec := ({'none' if spec['L'][0] is None else 'some ' + str(spec['L'][0])}, {spec['L'][1]})\n"
               f"def fR{k} : FanSpec := ({'none' if spec['R'][0] is None else 'some ' + str(spec['R'][0])}, {spec['R'][1]})")
open("m4_assemble_out.lean", "w").write("\n\n".join(out))
print("ok")

HEADER = '''theorem cL0 (t r dX dY : ℝ) : contL t r dX dY (0, 0) 0 = contY t r dX dY (0, 0) 0 := (child_endpoints t r dX dY _).1
theorem cR0 (t r dX dY : ℝ) : contR t r dX dY (0, 0) 0 = contL t r dX dY (0, 0) 6 := by
  rw [(child_endpoints t r dX dY _).2.2.1, (child_endpoints t r dX dY _).2.1]
theorem cR6 (t r dX dY : ℝ) : contR t r dX dY (0, 0) 6 = contY t r dX dY (0, 0) 6 :=
  (child_endpoints t r dX dY _).2.2.2
theorem cH0 (t r dX dY : ℝ) : hexY t r dX dY (0, 0) 0 = contY t r dX dY (0, 0) 3 := by
  simp [contY]
theorem cH2 {r : ℝ} (hr : 0 < r) (dX dY : ℝ) : hexY tau r dX dY (0, 0) 2 = contL tau r dX dY (0, 0) 3 := by
  rw [(hexY_child_contacts hr dX dY (0, 0)).1]; simp [contL, contY, hexL]
theorem cH4 {r : ℝ} (hr : 0 < r) (dX dY : ℝ) : hexY tau r dX dY (0, 0) 4 = contR tau r dX dY (0, 0) 3 := by
  rw [(hexY_child_contacts hr dX dY (0, 0)).2]; simp [contR, contY, hexR]
'''
def term(role):
    c, i = role.split()
    f = {"P": "contY", "L": "contL", "R": "contR", "H": "hexY", "HL": "hexL", "HR": "hexR"}[c]
    return f"{f} tau (s / (1 - s)) (1 - q) q (0, 0) {i}"
ys = []
for k in pieceList:
    if only and k not in only: continue
    fans, CUR, kind = FANS[k]
    o0, o1 = bb(pieces[k]["ow0"]), bb(pieces[k]["ow1"])
    args = "hs0 hs1 hw0 hw1 f0 f1"
    L = [f"theorem ys{k} : ∀ s w : ℝ, 0 < s → s < 1 → 0 ≤ w → w ≤ 1 → ({o0} = true → w ≠ 0) → ({o1} = true → w ≠ 1) →",
         f"    YStrict tau (s / (1 - s)) (P2.ev Qn{k} s w / P2.ev Qd{k} s w) fP{k} fL{k} fR{k} := by",
         f"  intro s w {args}",
         f"  have hr : 0 < s / (1 - s) := div_pos hs0 (by linarith)"]
    rels = [("S1", "Z", "L"), ("S1", "Z", "R"), ("S2", "ZL", "R"), ("S2", "ZR", "L"), ("S3", "gLam", "P"), ("S3", "gLmb", "P"),
            ("S3", "gRam", "P"), ("S3", "gRmb", "P"), ("S4", "gLam", "R"), ("S4", "gLmb", "R"), ("S4", "gRam", "L"), ("S4", "gRmb", "L")]
    hs = ["VP", "VL", "VR"] + [f"R{i}" for i in range(12)]
    for key_ in "PLR": L.append(f"  have V{key_} := vf{k}{key_} s w {args}")
    for i, (lab, pnt, cont) in enumerate(rels): L.append(f"  have R{i} := rel{k}_{lab}_{pnt}_{cont} s w {args}")
    L.append(f"  simp only [pt{k}, ptObj] at {' '.join(hs)}")
    L.append(f"  generalize P2.ev Qn{k} s w / P2.ev Qd{k} s w = q at *")
    for key_, fn in (("P", "contY"), ("L", "contL"), ("R", "contR")):
        v, Vs = fans[key_]
        verts = CUR.get(key_, NAMES[key_]); drop = None
        if key_ in CUR:
            dv = [x for x in NAMES[key_] if x not in CUR[key_]][0]; drop = NAMES[key_].index(dv)
        c = [r for r in REC if r["k"] == k and r["rel"][1] == "fan3" and r["rel"][2] == key_][0]["rel"][3]
        dstr = "none" if drop is None else f"(some {drop})"
        lst = ", ".join(term(canon[x]) for x in Vs)
        L.append(f"  have e{key_} : fanOf (polyOf ({fn} tau (s / (1 - s)) (1 - q) q (0, 0)) {dstr}) {c} =")
        L.append(f"      ({term(canon[v])}, [{lst}]) := by")
        L.append(f"    simp only [fanOf, polyOf, List.ofFn_succ, List.ofFn_zero, List.rotate, List.dropLast, List.eraseIdx,")
        L.append(f"      List.getD, List.length_cons, List.length_nil, Fin.succ, Fin.val_zero, List.getElem?_cons_succ,")
        L.append(f"      List.getElem?_cons_zero, Option.getD_some]")
        L.append(f"    simp [cL0, cR0, cR6]")
    L.append(f"  simp only [YStrict, fP{k}, fL{k}, fR{k}, eP, eL, eR, gLam, gLmb, gRam, gRmb, cH0, cH2 hr, cH4 hr]")
    L.append(f"  exact ⟨{', '.join(hs)}⟩")
    ys.append("\n".join(L))
open("m4_assemble_out.lean", "w").write(HEADER + "\n" + "\n\n".join(out) + "\n\n" + "\n\n".join(ys))
