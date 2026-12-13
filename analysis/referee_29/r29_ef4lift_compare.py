"""R28 addendum (docs/referee_29.md sec. 8 (a)): do the parent-class patterns of LAP 14.10 at the main-branch head equal
the 12 patterns of R28's filter-switched run (r29_ef4lift_parent.py on L24's earlier ef4lift.py)?
Both scripts are copied, patched only to print their pattern keys before the lift, and run at K.
Usage: python3 r29_ef4lift_compare.py <old extract root> <head extract root> K"""
import sys, os, subprocess
old_root, head_root, K = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]), sys.argv[3]
def keys(root, filt=None):
    path = os.path.join(root, "lines", "L24", "ef4lift.py"); src = open(path).read()
    if filt: assert src.count(filt[0]) == 1; src = src.replace(*filt)
    tgt = "    # ---- lift ----"; assert src.count(tgt) == 1
    src = src.replace(tgt, "    print('KEYS', repr(sorted((str(k[0]), str(k[1]), str(k[-3]) if len(k) == 5 else 'n/a', k[-2], k[-1], sorted(v)) for k, v in REC.items())))\n" + tgt)
    fn = path + ".r29dump.py"; open(fn, "w").write(src)
    r = subprocess.run([sys.executable, fn, K], capture_output=True, text=True, env=dict(os.environ, L23_DIR=os.path.join(root, "lines", "L23")))
    os.remove(fn)
    line = [l for l in r.stdout.splitlines() if l.startswith("KEYS")]; assert line, r.stderr[-800:]
    return eval(line[0][5:])
old = "            if len(two) != 1 or M[two[0]][0] != Q.C: continue\n"
isD = "(M[two[0]][0] in quads and M[two[0]][0][0] > 4 and M[two[0]][0] != Q.C and M[two[0]][0] in Q.P)"
mine = keys(old_root, (old, "            if len(two) != 1 or not %s: continue\n" % isD))
head = keys(head_root)
print("R28 parent-filter patterns:", len(mine), " head 14.10 patterns:", len(head))
def strip(k): return (k[0], k[1], k[3], k[4], tuple(k[5]))   # (chain, kind, U index, ownership bits, k values); class label dropped
print('head classes:', sorted({k[2] for k in head}))
hs = {strip(k) for k in head}; ms = {strip(k) for k in mine}
print("every R28 pattern (key, ui, ownership bits, k values) is a head pattern:", ms <= hs)
print("head patterns not in R28's run:", len(hs - ms), "(expected 12: the Q-copy class)")
cls = sorted({k[2] for k in head if strip(k) in ms}); print("head class of the matched patterns:", cls)
print("RESULT", "PASS" if ms <= hs and len(ms) == 12 and len(hs) == 24 and cls == ["big Diamond parent D_{k-1}"] else "FAIL")
