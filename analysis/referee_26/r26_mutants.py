r"""R25 (referee_26): mutants of lines/L24/dcz3.py (and of the T_k / piece model in diamondz3.py it imports).
Each mutant breaks a hypothesis or flips a sign. Killed = RESULT FAIL with the failing z3 query returning `sat`
(a counterexample), not `unknown` and not a timeout; for the finite DC3 block, killed = a DC3 line flips.
Works on a scratch copy made with `git archive HEAD lines`; never writes in the repo's lines/.
Usage (repo root): python3 analysis/referee_26/r26_mutants.py SCRATCHDIR"""
import os, subprocess, sys, shutil
SCR = sys.argv[1]
MUT = [
 ("M1 DC1: poles dropped from the allowed ends", "dcz3.py",
  "z3.And(x1 == 0, x2 == 0), z3.And(x1 == 0, x2 == 2 * k))", "z3.And(x1 == 0, x2 == -99))"),
 ("M2 DC1: tip sign flipped (k,k) -> (k,-k)", "dcz3.py", "z3.And(x1 == k, x2 == k)", "z3.And(x1 == k, x2 == -k)"),
 ("M3 DC1: hypothesis nT == 2 replaced by nT == 3", "dcz3.py", "nT == 2, z3.Not(ends)", "nT == 3, z3.Not(ends)"),
 ("M4 DC2: D_lo shifted by (1,0) in the piece model", "diamondz3.py",
  'if name == "Dlo": return sqT(k - 1, s)', 'if name == "Dlo": return sqT(k - 1, (s[0] - 1, s[1]))'),
 ("M5 DC2: D_hi placed on top of D_lo (not +(0,2))", "diamondz3.py",
  'if name == "Dhi": return sqT(k - 1, (s[0], s[1] - 2))', 'if name == "Dhi": return sqT(k - 1, (s[0], s[1]))'),
 ("M6 DC3: c = 4 world lattice rotated 90 degrees", "dcz3.py",
  "L1 = [(0, -2), (0, 2), (2, 1), (-2, -1), (-2, 1), (2, -1)]",
  "L1 = [(2, 0), (-2, 0), (-1, 2), (1, -2), (-1, -2), (1, 2)]"),
 ("M7 tile shape: |x1|+|x2-k|-1 <= k tightened to |x1|+|x2-k| <= k", "diamondz3.py",
  "z3.And(a <= k, b <= k, a + b - 1 <= k)", "z3.And(a <= k, b <= k, a + b <= k)"),
 ("M8 DC1 range k >= 2 widened to k >= 1 (expected to SURVIVE: at k = 1 the side midpoints are the 'tips')", "dcz3.py",
  "ok &= check([k >= 2, nT == 2, z3.Not(ends)]", "ok &= check([k >= 1, nT == 2, z3.Not(ends)]"),
]
src = os.path.join(SCR, "lines", "L24")
for name, f, old, new in MUT:
    d = os.path.join(SCR, "mut"); shutil.rmtree(d, ignore_errors=True); shutil.copytree(src, d)
    p = os.path.join(d, f); s = open(p).read()
    assert s.count(old) == 1, (name, s.count(old)); open(p, "w").write(s.replace(old, new))
    try:
        r = subprocess.run([sys.executable, "dcz3.py"], cwd=d, capture_output=True, text=True, timeout=300)
        out = r.stdout + r.stderr
    except subprocess.TimeoutExpired:
        out = "TIMEOUT"
    lines = out.splitlines()
    res = [l for l in lines if l.startswith("RESULT")]
    flipped = [l.strip() for l in lines if l.rstrip().endswith("FAIL") and not l.startswith("RESULT")]
    unk = any("unknown" in l for l in lines) or out == "TIMEOUT"
    dc3 = [l.strip() for l in lines if "DC3" in l]
    print("== %s\n   %s; unknown/timeout: %s" % (name, res[0] if res else "no RESULT (crash)", unk))
    for l in flipped: print("   failing check:", l)
    if "M6" in name:
        for l in dc3: print("   ", l)
