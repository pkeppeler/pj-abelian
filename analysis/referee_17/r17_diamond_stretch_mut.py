"""R17: does annals_diamondbase.py's STRETCH check have teeth? Mutants of the stretch (Lemma S), run on L23's own model:
  M1  stretch by ONE column (parity-breaking)                 -> expected: differences
  M2  stretch at gaps >= 3 (a = c + 1), not >= 4               -> informative: where Lemma S's threshold is needed
  M3  stretch at gaps >= 4 but insert at a = c + 1 instead of c + 2 (the copied columns touch the left boundary)
Also (S) a sharper invariant than the predicates' booleans: the NUMBER of common vertices of each T3/T4/T5 triple and
the common-vertex/edge counts of each touching pair are compared before/after a valid stretch, up to the expected
growth (unique triple points must stay unique).
Usage: python3 r17_diamond_stretch_mut.py L23_DIR"""
import sys, re
sys.path.insert(0, sys.argv[1]); d = sys.argv[1]
src = open(d + "/annals_diamondbase.py").read()
def run(tag, new_src):
    ns = {"__name__": "x"}
    import io, contextlib
    buf = io.StringIO(); sys.argv = ["x", "26"]
    try:
        with contextlib.redirect_stdout(buf): exec(compile(new_src, tag, "exec"), ns); ns["main"]()
    except SystemExit: pass
    out = [l for l in buf.getvalue().splitlines() if l.startswith("STRETCH")]
    print("%-50s %s" % (tag, " | ".join(out)))
    return out
run("baseline (gap >= 4, insert 2 at a = c + 2)", src)
m1 = src.replace("if hi > a: bb[c] += 2", "if hi > a: bb[c] += 1")
assert m1 != src; run("M1 insert ONE column", m1)
m2 = src.replace("if c2 - c1 < 4: continue", "if c2 - c1 < 3: continue").replace("                    a = c1 + 2\n", "                    a = c1 + 1\n")
assert m2 != src; run("M2 gaps >= 3, a = c + 1", m2)
m3 = src.replace("                    a = c1 + 2\n", "                    a = c1 + 1\n")
assert m3 != src; run("M3 gaps >= 4, a = c + 1", m3)
m4 = src.replace("if c2 - c1 < 4: continue", "if c2 - c1 < 2: continue").replace("                    a = c1 + 2\n", "                    a = c1\n")
run("M4 gaps >= 2, a = c (insert at the boundary)", m4)
