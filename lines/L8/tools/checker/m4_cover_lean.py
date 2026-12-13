import pickle
CV = pickle.load(open("m4_cover.pkl", "rb"))
def L(P): return "[" + ", ".join("[" + ", ".join("⟨%d, %d, %d⟩" % x for x in r) + "]" for r in P) + "]"
ks = sorted(CV)
flags = {0: ("true", "true"), 21: ("false", "true")}
parts = []
for k in ks:
    c = CV[k]; j = c["j"]
    rhs = f"(2 + RE.tau - RE.tau ^ 2) * RE.tau ^ {2*j}" if j >= 0 else f"(2 + RE.tau - RE.tau ^ 2) / RE.tau ^ {-2*j}"
    if c["kind"] == "band0": X = f"mul varW gN{k}"
    elif c["kind"] == "last": X = f"add (mul (sub (const QS.one) varW) gN{k}) (mul varW gD{k})"
    else: X = f"gN{k}"
    parts.append(f'''def gN{k} : P2 := {L(c["gN"])}
def gD{k} : P2 := {L(c["gD"])}
/-- `Q(s, g{k}(s)) = rho0 tau^({2*j})`. -/
def eQ{k} : RE := RE.lit gN{k} gD{k} / (1 - RE.lit gN{k} gD{k}) * (rR + RE.tau) / (rR * RE.tau + 1) - {rhs}
theorem cover{k}_ok : (stepOK eQ{k} [] (const QS.one) && gOK gN{k} gD{k} &&
    isZeroP (sub (mul Qn{k} gD{k}) (mul ({X}) Qd{k}))) = true := by decide +kernel
''')
open("m4_cover_parts.lean", "w").write("\n".join(parts))
print("ok")
