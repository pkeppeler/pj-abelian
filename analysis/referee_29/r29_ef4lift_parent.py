"""R28 (docs/referee_29.md): does L24's case-constancy lift (LAP 14.10, ef4lift.py) extend to the parent role?

ef4lift.py keeps only instances whose two-square member U is a Q copy (line `if len(two) != 1 or M[two[0]][0] != Q.C:
continue`). PCHAIN sec. 9's all-k step needs case constancy for BOTH roles (816 of the 1,760 chain splits at 1500 have
U = Q's Diamond parent D_{k-1}). This driver copies ef4lift.py into a clean extract, applies one of two filters, runs
it (no --log; L24's script is never run in the repo tree), and prints the result:
  qcopy  : unchanged filter (reproduces L24's 12 patterns);
  parent : U must be Q's Diamond parent (the 12 parent-role patterns);
  both   : U a Q copy or Q's Diamond parent.
Usage: python3 r29_ef4lift_parent.py <clean extract root> K {qcopy|parent|both}
Needs z3 (pip z3-solver).
"""
import sys, os, subprocess
root, K, mode = os.path.abspath(sys.argv[1]), sys.argv[2], sys.argv[3]
src = open(os.path.join(root, "lines", "L24", "ef4lift.py")).read()
old = "            if len(two) != 1 or M[two[0]][0] != Q.C: continue\n"
assert src.count(old) == 1
isD = "(M[two[0]][0] in quads and M[two[0]][0][0] > 4 and M[two[0]][0] != Q.C and M[two[0]][0] in Q.P)"
new = {"qcopy": old,
       "parent": "            if len(two) != 1 or not %s: continue\n" % isD,
       "both": "            if len(two) != 1 or not (M[two[0]][0] == Q.C or %s): continue\n" % isD}[mode]
fn = os.path.join(root, "lines", "L24", "r29_ef4lift_%s.py" % mode)
open(fn, "w").write(src.replace(old, new))
env = dict(os.environ, L23_DIR=os.path.join(root, "lines", "L23"))
r = subprocess.run([sys.executable, fn, K], capture_output=True, text=True, env=env)
print("mode", mode, "K", K, "exit", r.returncode)
print(r.stdout)
if r.stderr.strip(): print("stderr:", r.stderr.strip()[-2000:])
os.remove(fn)
