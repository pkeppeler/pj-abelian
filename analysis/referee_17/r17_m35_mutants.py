"""R17 (task 3): mutants against L23 M35 (fdcc6f4): annals_79.py (R) check and annals_77graph.py lift checks.
  M79a  (R) tested against the vertices of Q4^- translated by (+3, 0) instead of Q4^-  -> must report failures;
  M79b  (R) tested with T~1^- translated by (+5, 0)                                    -> must report failures;
  M77c  every quotient edge offset doubled (lift disconnected: index 4)                 -> (C) must fail;
  M77o  one face orbit's edge offset perturbed                                          -> (O) or (S) must fail.
Usage: python3 r17_m35_mutants.py K L23_DIR"""
import sys, io, contextlib, subprocess, os, tempfile, shutil
K, L = sys.argv[1], sys.argv[2]
ok = True
def run_mut(fname, old, new, args, tag, want_fail_text):
    global ok
    d = tempfile.mkdtemp(); shutil.copytree(L, d + "/L", dirs_exist_ok=True)
    p = d + "/L/" + fname; s = open(p).read(); assert old in s, (tag, "anchor missing"); open(p, "w").write(s.replace(old, new, 1))
    r = subprocess.run([sys.executable, fname] + args, cwd=d + "/L", capture_output=True, text=True)
    caught = r.returncode != 0 and want_fail_text in r.stdout
    print("%s: rc=%d, caught=%s | %s" % (tag, r.returncode, caught, " / ".join(l for l in r.stdout.splitlines() if want_fail_text in l or "RESULT" in l)[:300]))
    ok &= caught; shutil.rmtree(d)
run_mut("annals_79.py", "Q4=T[\"Q4-\"]; V4=verts_of(Q4)", "Q4=T[\"Q4-\"]; V4={(x+3,y) for (x,y) in verts_of(Q4)}", [K], "M79a", "(R) holds', False")
# (b- drawn from T~1^+ instead is NOT a valid mutant: adjacent pairs inside T~1^+ always exist; the reduction never
#  needs b- outside T1^+, so nothing is lost.) Valid: T~1^- translated by (+5, 0).
run_mut("annals_79.py", "Tm=T[\"T1-\"]-Q4", "Tm={(x+5,y) for (x,y) in T[\"T1-\"]-Q4}", [K], "M79b", "(R) holds', False")
run_mut("annals_77graph.py", "        d = add(lb, neg(la))\n        edges.add((a, b, d))", "        d = add(lb, neg(la)); d = (2 * d[0], 2 * d[1])\n        edges.add((a, b, d))", [], "M77c", "P3 lift (C)")
run_mut("annals_77graph.py", "        d = add(lb, neg(la))\n        edges.add((a, b, d))", "        d = add(lb, neg(la))\n        if {x, y} == {'R10', 'T2+'}: d = add(d, (1, 0))\n        edges.add((a, b, d))", [], "M77o", "P3")
print("# RESULT", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
