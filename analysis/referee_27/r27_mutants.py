"""R26 (docs/referee_27.md sec. 5): mutants of the L21 scripts cited by JC 2.52. Each mutant is one exact string
replacement (it must occur exactly the stated number of times) applied to a fresh copy of the script inside a clean
`git archive` tree; the script is then run WITHOUT --log, and exit code + RESULT line recorded. The clean tree's file
is restored after each mutant.  Usage: python3 r27_mutants.py CLEAN_TREE [name ...]"""
import sys, os, subprocess, shutil, time
CLEAN = os.path.abspath(sys.argv[1]); ONLY = sys.argv[2:]
L21 = os.path.join(CLEAN, "lines", "L21")
MUT = [
 # (name, script, args, old, new, count, what a wrong statement would mean)
 ("MJ1", "jc_check.py", ["300"], 'xm in p["V"] and y not in p["V"]', 'xm in p["V"] and y in p["V"]', 1,
  "JC with P required to contain y (wrong side)"),
 ("MJ2", "jc_check.py", ["300"], 'P1["ext"](z) == P2["ext"](z) for z', 'P1["ext"](z) == P2["ext"](z) + (z == (1, 0)) for z', 1,
  "'same chain' tested against a wrong global extension"),
 ("MJ3", "jc_check.py", ["300"], "for x in sorted(junctions):", "for x in sorted(junctions)[:0]:", 1,
  "vacuity: no junction is checked"),
 ("ME1", "f1_ef4.py", ["300"], "tQ = ga(tP, gk(r, e))", "tQ = ga(tP, gk(-r, e))", 1,
  "(EF-4) partner placed across the wrong side (S_i - r e)"),
 ("ME2", "f1_ef4.py", ["300"], "return Av[0] == da[0] and Av[1] == da[1]", "return Av[0] == -da[0] and Av[1] == -da[1]", 1,
  "(EF-4) slope clause with the wrong sign (slope difference -A v)"),
 ("ME3", "f1_ef4.py", ["300"], "r = math.isqrt(Si[\"C\"][0]) if Si[\"C\"][0] > 1 else 1", "r = 1", 1,
  "(EF-4) partner at S_i + e (unit step) instead of S_i + r e"),
 ("ME4", "f1_ef4.py", ["300"], "    for kind, C, x, sq2, C0, tA in base:\n        word", "    for kind, C, x, sq2, C0, tA in base[:0]:\n        word", 1,
  "vacuity: no base state is checked"),
 ("MT1", "trace_rows.py", ["600"], '"T4 odd s" if s_ % 2 else "T4 even s"', '"T4 odd s" if not s_ % 2 else "T4 even s"', 2,
  "row parity flipped (chains would use even-s T4 rows)"),
 ("MC1", "c4z3.py", [], 'SAME = [("E1", "E3"), ("E4", "E2")]', 'SAME = [("E1", "E4"), ("E3", "E2")]', 1,
  "CEN with the opposite-sign pairs called same-sign"),
 ("MD1", "c4z_derive.py", [], "good3 = (r == 2) == bool(", "good3 = (r == 1) == bool(", 1,
  "L3 flipped: C's line in slot 2 iff a > b"),
 ("ML1", "c4z_layout.py", ["300"], '"ok" if (pd[2] == 0) == (a > b) else "VIOLATION"', '"ok" if (pd[2] == 0) == (a < b) else "VIOLATION"', 1,
  "L3 T1 rule flipped on data"),
 ("MS1", "ef_sym.py", [], "S.relations(R, T)", "S.relations(R, R)", 1,
  "engine queried on the wrong pair (no verdict exists to trip)"),
]
out = []
for name, scr, args, old, new, cnt, what in MUT:
    if ONLY and name not in ONLY: continue
    p = os.path.join(L21, scr); src = open(p).read()
    if src.count(old) != cnt:
        out.append("%s %s: PATCH ERROR (found %d, want %d)" % (name, scr, src.count(old), cnt)); continue
    shutil.copy(p, p + ".orig")
    try:
        open(p, "w").write(src.replace(old, new))
        t0 = time.time()
        r = subprocess.run(["nice", sys.executable, "-B", scr] + args, cwd=L21, capture_output=True, text=True, timeout=7200)
        res = [l for l in r.stdout.splitlines() if l.startswith("RESULT")]
        fl = [l.strip() for l in r.stdout.splitlines() if "FAIL" in l and not l.startswith("RESULT")][:3]
        out.append("%s %s %s: exit %d, %s, %.0f s  [%s]" % (name, scr, " ".join(args), r.returncode, res[-1] if res else "no RESULT line", time.time() - t0, what))
        for l in fl: out.append("    %s" % l[:160])
        if r.returncode not in (0, 1): out.append("    stderr: %s" % r.stderr.strip().splitlines()[-1:])
    finally:
        shutil.move(p + ".orig", p)
    print(out[-1] if len(fl) == 0 else "\n".join(out[-1 - len(fl):]), flush=True)
