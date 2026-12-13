r"""R25 (referee_26 sec. 7): checks on L24 LAP 14.9 ((EF-4) at post-Diamond Ford splits).
Usage (repo root):  L23_DIR=<clean lines/L23 at 8870f90> python3 analysis/referee_26/r26_task2.py <clean lines/L24 dir> <scratch dir>
Never writes in the repo's lines/. Builds three derived scripts in <scratch> by exact string replacement (each
replacement asserted to match once) and runs them:
 PROBE   ef4chain.py + one counter: at each post-Diamond terminal (Diamond Q, Diamond A_n), is A_n a Q copy or a
         parent of Q?  (ef4diam.py's enumeration only admits two-square members that are Q copies.)
 EXT     ef4diam.py with the two-square member allowed to be Q's big Diamond parent as well.
 MUT     four mutants of ef4diam.py at K = 300 (partner offset sign, e rotated, side doubled, scope parity flipped).
"""
import os, sys, shutil, subprocess
L24, SCR = sys.argv[1], sys.argv[2]
os.makedirs(SCR, exist_ok=True)
for f in ("ef4diam.py", "ef4chain.py"): shutil.copy(os.path.join(L24, f), SCR)
def derive(src, dst, pairs):
    s = open(os.path.join(SCR, src)).read()
    for o, n in pairs:
        assert s.count(o) == 1, (dst, o); s = s.replace(o, n)
    open(os.path.join(SCR, dst), "w").write(s)
def run(script, *a):
    r = subprocess.run([sys.executable, script] + list(a), cwd=SCR, capture_output=True, text=True)
    return r.stdout + r.stderr
derive("ef4chain.py", "probe.py", [(
'''                    if term == "Diamond" and kindc(META[n][0]) == "D":
                        # L24: post-Diamond split''',
'''                    if term == "Diamond" and kindc(META[n][0]) == "D":
                        st[("R25 PROBE A_n Diamond: A_n circle == terminal Q", META[n][0] == D0, "A_n c", META[n][0][0], "Q c", D0[0], "A_n is a parent of Q", META[n][0] in quads[D0].P, "kind", kind, "s%2", s_ % 2)] += 1
                        # L24: post-Diamond split''')])
derive("ef4diam.py", "ext.py", [("if len(two) != 1 or two[0][0] != Q.C: continue",
"if len(two) != 1 or not (two[0][0] == Q.C or (two[0][0] in Q.P and isdiam(two[0][0]))): continue\n"
"            st[('R25 two-square member', 'Q copy' if two[0][0] == Q.C else 'big Diamond parent', kind[0], kind[1] % 2)] += 1")])
print("== PROBE ef4chain 1500")
for l in run("probe.py", "1500").splitlines():
    if "R25 PROBE" in l or l.startswith("RESULT") or "POST-DIAMOND" in l: print(l)
print("== EXT ef4diam 1500 (Q copy OR big Diamond parent as the two-square member)")
for l in run("ext.py", "1500").splitlines():
    if any(t in l for t in ("R25", "scope", "PATTERN", "LIFT", "GATES", "RESULT", "FAIL")): print(l)
print("== MUTANTS ef4diam 300")
T = "tgt_t = ga(Si[1], gk(r, e))"
INS = 'inscope = (kind[0] == "T4" and kind[1] % 2 == 1) or (kind[0] == "T5" and kind[1] % 2 == 0)'
for nm, o, n in (("Ma partner offset sign flipped", T, "tgt_t = gs(Si[1], gk(r, e))"),
                 ("Mb e rotated 90 degrees", T, "tgt_t = ga(Si[1], gk(r, gi(e)))"),
                 ("Mc partner side doubled", T, "tgt_t = ga(Si[1], gk(2 * r, e))"),
                 ("Md scope parity flipped", INS, 'inscope = (kind[0] == "T4" and kind[1] % 2 == 0) or (kind[0] == "T5" and kind[1] % 2 == 1)')):
    derive("ef4diam.py", "mut.py", [(o, n)])
    out = run("mut.py", "300").splitlines()
    res = [l for l in out if l.startswith("RESULT")]
    bp = [l.strip() for l in out if "both partners exist (actual" in l]
    print("  %s: %s | %s" % (nm, res[0] if res else "CRASH", " ; ".join(bp)))
