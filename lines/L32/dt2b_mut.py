"""L32 mutation test for dt2b_sym.py: each mutant perturbs one placement or one sign (or the claim itself) and must make
dt2b_sym.py FAIL (exit 1, '# RESULT FAIL'). Prints, per mutant, how many checks fail and the first failing check.
Usage: python3 dt2b_mut.py"""
import sys, os, subprocess
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h)
SYM = os.path.join(_h, "dt2b_sym.py")
src = open(SYM).read()
ns = {}; exec(src[src.index("MUTANTS = {"):src.index("}\n", src.index("MUTANTS = {")) + 2], ns)
ok_all = True
base = subprocess.run([sys.executable, SYM], capture_output=True, text=True)
print("unmutated: exit %d, %s" % (base.returncode, base.stdout.strip().splitlines()[-1]))
ok_all &= base.returncode == 0
for m, d in ns["MUTANTS"].items():
    r = subprocess.run([sys.executable, SYM, "--mutate=" + m], capture_output=True, text=True)
    fails = [l for l in r.stdout.splitlines() if l.startswith("FAIL")]
    caught = r.returncode == 1 and r.stdout.strip().endswith("# RESULT FAIL")
    ok_all &= caught
    print("%-16s %-8s %3d failing checks  (%s)" % (m, "CAUGHT" if caught else "MISSED", len(fails), d))
    if fails: print("    first: %s" % fails[0][:150])
print("# RESULT", "PASS" if ok_all else "FAIL"); sys.exit(0 if ok_all else 1)
