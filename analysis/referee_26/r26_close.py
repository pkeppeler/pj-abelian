r"""R25 (referee_26 sec. 10): closing check of L24 5f646bf. Mutants of the extended ef4lift.py (24 patterns).
Usage (repo root): L23_DIR=<lines/L23 at 8870f90> python3 analysis/referee_26/r26_close.py <clean lines/L24> <scratch> K"""
import os, sys, shutil, subprocess
L24, SCR, K = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(SCR, exist_ok=True); shutil.copy(os.path.join(L24, "ef4lift.py"), SCR)
base = open(os.path.join(SCR, "ef4lift.py")).read()
BIT = "C1 = z3.And([inmem(j, s[0], s[1]) == bits[j][i] for j in range(3) for i, s in enumerate(sq4(X))])"
RAD = "return z3.If(d0 >= 0, d0, -d0) + z3.If(d1 >= 0, d1, -d1) <= 2 * r"
C2 = "C2 = z3.Not(z3.And(z3.Or(px != X[0], py != X[1]), isv(0), isv(1), isv(2)))"
C3 = "C3l.append(z3.And(Pf[i][0] == sp_[0], Pf[i][1] == sp_[1],"
for nm, o, n in (("M1 ownership bit flipped", BIT, BIT.replace("== bits[j][i]", "== (bits[j][i] if (j, i) != (0, 0) else not bits[0][0])")),
                 ("M2 radius + 1", RAD, RAD.replace("<= 2 * r", "<= 2 * (r + 1)")),
                 ("M3 L-infinity ball", RAD, "return z3.And(z3.If(d0 >= 0, d0, -d0) <= 2 * r, z3.If(d1 >= 0, d1, -d1) <= 2 * r)"),
                 ("M4 C2 without p != x", C2, "C2 = z3.Not(z3.And(isv(0), isv(1), isv(2)))"),
                 ("M5 C3 partner square claimed one step further along e (s_i' + (s_i' - s_i))", C3,
                  "C3l.append(z3.And(Pf[i][0] == 2 * sp_[0] - si_[0], Pf[i][1] == 2 * sp_[1] - si_[1],")):
    assert base.count(o) == 1, nm
    p = os.path.join(SCR, "mut.py"); open(p, "w").write(base.replace(o, n))
    r = subprocess.run([sys.executable, p, K], cwd=SCR, capture_output=True, text=True)
    out = (r.stdout + r.stderr).splitlines()
    pat = [l.strip() for l in out if l.strip().startswith("('pattern'")]
    print("== %s: %s | unknown: %s" % (nm, [l for l in out if l.startswith("RESULT")], any("unknown" in l for l in out)))
    for l in pat: print("     ", l)
