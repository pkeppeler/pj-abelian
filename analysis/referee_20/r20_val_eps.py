"""R19 (referee_20): what annals_fordbase.py's VAL counter "double decomposition piece matched" counts.

The log prints 13536 at K = 1500; REPORT 11.14 says 9,024/9,024. This instruments val() in memory (text
substitutions, nothing written to lines/) and records, per circle, every D4 map g that reached the double-decomposition
stage, how many DD pieces matched under it, whether the later R/T4/T5 check rejected it, and its eps.
Usage: python3 r20_val_eps.py PATH_TO_lines/L23 K"""
import sys, os
from collections import Counter
L23 = sys.argv[1]; K = int(sys.argv[2])
sys.path.insert(0, L23)
src = open(os.path.join(L23, "annals_fordbase.py")).read()
for old, new in (
    ('st["VAL double decomposition piece matched"] += good',
     'st["VAL double decomposition piece matched"] += good; PERC[(q.C, D4.index(g), eps)] += 1; PERCF[(q.C, D4.index(g))] += (not good)'),
    ('if not okR: ok = False', 'if not okR: ok = False; RFAIL.add((q.C, D4.index(g)))'),
    ('if ok: done = eps; break', 'if ok: done = eps; DONEG[q.C] = D4.index(g); break')):
    assert src.count(old) == 1, old
    src = src.replace(old, new)
ns = {"__name__": "instr"}
exec(compile(src, "annals_fordbase(instrumented)", "exec"), ns)
ns["PERC"] = Counter(); ns["PERCF"] = Counter(); ns["DONEG"] = {}; ns["RFAIL"] = set()
st, bad = ns["val"](K)
PERC, PERCF, DONEG, RFAIL = ns["PERC"], ns["PERCF"], ns["DONEG"], ns["RFAIL"]
circ = Counter(c for (c, gi, e) in PERC)
print("K = %d: Ford circles with q2 >= 2 reaching the DD stage: %d" % (K, len(circ)))
print("counter 'double decomposition piece matched' = %d; DD piece mismatches under any g: %d" % (st["VAL double decomposition piece matched"], sum(PERCF.values())))
print("pieces matched under the FINAL (accepted) map: %d = %d circles x 12" % (sum(v for (c, gi, e), v in PERC.items() if DONEG.get(c) == gi), len(circ)))
by_eps = Counter()
for (c, gi, e), v in PERC.items():
    by_eps[("accepted" if DONEG.get(c) == gi else "rejected later by the R/T4/T5 check" if (c, gi) in RFAIL else "other", e)] += v
for k in sorted(by_eps, key=str): print("  pieces matched, map %s, eps = %+d: %d" % (k[0], k[1], by_eps[k]))
print("maps that passed F, labelled T pieces, v_i0 and DD but failed R/T4/T5: %d, all eps = +1: %s" % (
    len(RFAIL), all(e == 1 for (c, gi, e) in PERC if (c, gi) in RFAIL)))
print("circles finally matched with eps = -1: %d, eps = +1: %d, unmatched: %d" % (
    st["VAL Ford circle matched, eps = -1"], st["VAL Ford circle matched, eps = 1"], len(bad)))

# Diagnosis: in the eps = +1 branch, canpiece() flips the T sign AND applies sigma, i.e. it flips twice, so the "real"
# R tiles it builds are not the images of the real ones. Test: drop the sigma in canpiece only, rerun val().
old = '''                    S_ = concrete(PIECES[lab], q1, q2)
                    return S_ if eps == -1 else sg_(S_)'''
assert src.count(old) == 1
src2 = src.replace(old, '''                    S_ = concrete(PIECES[lab], q1, q2)
                    return S_''')
ns2 = {"__name__": "instr2"}
exec(compile(src2, "annals_fordbase(canpiece without sigma)", "exec"), ns2)
ns2["PERC"] = Counter(); ns2["PERCF"] = Counter(); ns2["DONEG"] = {}; ns2["RFAIL"] = set()
st2, bad2 = ns2["val"](K)
print("with canpiece's sigma removed: eps = -1: %d, eps = +1: %d, unmatched: %d; DD counter %d (= 12 x %d); R/T4/T5 rejections %d" % (
    st2["VAL Ford circle matched, eps = -1"], st2["VAL Ford circle matched, eps = 1"], len(bad2),
    st2["VAL double decomposition piece matched"], len(Counter(c for (c, gi, e) in ns2["PERC"])), len(ns2["RFAIL"])))
