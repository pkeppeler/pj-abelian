"""R28 (docs/referee_29.md): own mutants of L27's postdiam_slope.py (part A) and postdiam_chain.py (part B).

Each mutant is a textual patch applied to a copy of the script inside a clean `git archive` extract (never to the repo
tree). A mutant is KILLED when the patched script exits 1 with RESULT FAIL.
  A-dropform : part A, the partner's Def. 9.3 child offset keeps its numeric part but loses its formal part
               (positions right, slope shift forgotten). F = e still holds; tau(F) must fail.
  A-otherC   : part A compares tau(F) with A_{C'}(e), C' = the circle of the OTHER split piece.
  A-halfstep : part A uses (w - i w)/2 instead of (w - i w) for the formal part of every descent offset.
  B-dropchild: part B, the partner's slope is taken without its own Def. 9.3 shift (its member's al).
  B-otherC   : part B compares with A_{C'}(e), C' = the other split piece's circle.
Usage: python3 r29_mutants.py <clean extract root> K
"""
import sys, os, subprocess, shutil
root, K = os.path.abspath(sys.argv[1]), sys.argv[2]
L27 = os.path.join(root, "lines", "L27")
A = open(os.path.join(L27, "postdiam_slope.py")).read()
B = open(os.path.join(L27, "postdiam_chain.py")).read()
def patch(src, old, new):
    assert src.count(old) == 1, old
    return src.replace(old, new)
M = {}
M["A-dropform"] = patch(A, "                for P in [M] + [c[:3] for c in children(M[0], M[1], M[2])]:",
                        "                for P in [M] + [(c[0], c[1], (c[2][0], M[2][1], M[2][2])) for c in children(M[0], M[1], M[2])]:")
M["A-otherC"] = patch(A, "            want = AO.Av(AO.AC(Cs), (-e[0], -e[1]) if '--mut-sign' in MUT else e)",
                      "            want = AO.Av(AO.AC([c[0] for c in ch if c[0] != Cs][0] if any(c[0] != Cs for c in ch) else Cs), e)")
M["A-halfstep"] = patch(A, "        i_, sg = u[\"lab\"]; w = slot[i_]; off = fsub(w, fi(w))",
                        "        i_, sg = u[\"lab\"]; w = slot[i_]; off = fsub(w, fi(w)); off = (off[0], (Fr(off[1][0], 2), Fr(off[1][1], 2)), (Fr(off[2][0], 2), Fr(off[2][1], 2)))")
M["B-dropchild"] = patch(B, "                                    d = (slope(cand[0])[0] - slope(S_)[0], slope(cand[0])[1] - slope(S_)[1])",
                         "                                    pm = [act[n] for n in src if n != nu and (cand[0] == act[n] or cand[0] in children(act[n]))][0]\n"
                         "                                    cc = (cand[0][0], cand[0][1], pm[2])\n"
                         "                                    d = (slope(cc)[0] - slope(S_)[0], slope(cc)[1] - slope(S_)[1])")
M["B-otherC"] = patch(B, "d == AO.Av(AO.AC(S_[0]), e))] += 1",
                      "d == AO.Av(AO.AC([c[0] for c in ch if c[0] != S_[0]][0] if any(c[0] != S_[0] for c in ch) else S_[0]), e))] += 1")
for name, src in M.items():
    fn = os.path.join(L27, "r29_mut_%s.py" % name)
    open(fn, "w").write(src)
    r = subprocess.run([sys.executable, fn, K], cwd=L27, capture_output=True, text=True)
    out = r.stdout.splitlines()
    res = [l for l in out if l.startswith("RESULT")]
    keyl = [l.strip() for l in out if "SLOPE" in l and "GATE" not in l]
    print(name, "exit", r.returncode, res, "KILLED" if (r.returncode == 1 and res == ["RESULT FAIL"]) else "SURVIVED")
    for l in keyl: print("    ", l)
    if r.stderr.strip(): print("    stderr:", r.stderr.strip().splitlines()[-1])
    os.remove(fn)
