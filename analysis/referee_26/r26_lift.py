r"""R25 (referee_26 sec. 8): checks on L24 ef4lift.py (LAP 14.9 item 5, 76452fd).
Usage (repo root): L23_DIR=<clean lines/L23 at 8870f90> python3 analysis/referee_26/r26_lift.py <clean lines/L24> <scratch> K
Derived scripts are built in <scratch> by exact string replacement (each asserted to match once); nothing in lines/ is
written.
 EXT   two-square member allowed to be Q's big Diamond parent (the class ef4diam/ef4lift skip; 816/1760 chain cases).
 M1    one ownership bit flipped in C1 (the claimed bits are wrong)            -> C1 must fail
 M2    Diamond member radius r -> r + 1 (shape broken)                          -> C1 or C2 must fail
 M3    L1 ball replaced by L-infinity ball (shape broken)                       -> must fail
 M4    C2 without "p != x" (uniqueness claim made false by x itself)            -> C2 must fail
 C3U   report whether ef4lift's C3 clause is ever added to a solver (it is built, then unused)
"""
import os, sys, shutil, subprocess, re
L24, SCR, K = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(SCR, exist_ok=True); shutil.copy(os.path.join(L24, "ef4lift.py"), SCR)
base = open(os.path.join(SCR, "ef4lift.py")).read()
def run(name, pairs):
    s = base
    for o, n in pairs:
        assert s.count(o) == 1, (name, o); s = s.replace(o, n)
    p = os.path.join(SCR, name + ".py"); open(p, "w").write(s)
    r = subprocess.run([sys.executable, p, K], cwd=SCR, capture_output=True, text=True)
    return (r.stdout + r.stderr).splitlines()
SKIP = "if len(two) != 1 or M[two[0]][0] != Q.C: continue"
print("== EXT (big Diamond parent admitted), K =", K)
for l in run("ext", [(SKIP, "if len(two) != 1 or not (M[two[0]][0] == Q.C or (M[two[0]][0] in Q.P and isdiam(M[two[0]][0]))): continue")]):
    print(l)
BIT = "C1 = z3.And([inmem(j, s[0], s[1]) == bits[j][i] for j in range(3) for i, s in enumerate(sq4(X))])"
RAD = "return z3.If(d0 >= 0, d0, -d0) + z3.If(d1 >= 0, d1, -d1) <= 2 * r"
C2 = "C2 = z3.Not(z3.And(z3.Or(px != X[0], py != X[1]), isv(0), isv(1), isv(2)))"
for nm, pairs in (("M1 ownership bit flipped", [(BIT, "C1 = z3.And([inmem(j, s[0], s[1]) == (bits[j][i] if (j, i) != (0, 0) else not bits[0][0]) for j in range(3) for i, s in enumerate(sq4(X))])")]),
                  ("M2 radius + 1", [(RAD, "return z3.If(d0 >= 0, d0, -d0) + z3.If(d1 >= 0, d1, -d1) <= 2 * (r + 1)")]),
                  ("M3 L-infinity ball", [(RAD, "return z3.And(z3.If(d0 >= 0, d0, -d0) <= 2 * r, z3.If(d1 >= 0, d1, -d1) <= 2 * r)")]),
                  ("M4 C2 without p != x", [(C2, "C2 = z3.Not(z3.And(isv(0), isv(1), isv(2)))")])):
    out = run("mut", pairs)
    pat = [l.strip() for l in out if l.strip().startswith("('pattern'")]
    print("== %s: %s | %s" % (nm, [l for l in out if l.startswith("RESULT")], " ; ".join(pat)))
uses = [m.start() for m in re.finditer(r"\bC3\b", base)]
print("== C3U: occurrences of the name C3 in ef4lift.py:", len(uses), "; added to a solver:", "add(C3" in base or "add(z3.Not(C3" in base or '("C3", C3)' in base)
