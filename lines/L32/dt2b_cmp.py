"""L32: case-by-case comparison of L32's level-Q table (lines/L32/dt2b_sym.py, cells via Proposition A) with L27's
(lines/L27/dt2b_sym.py, W2.md 10.16, nesting of f's source triple), imported read-only. Annals-order Q (L27's scope).
For every instance type (T4 and T5, all s, all slots, both pair orders) compare the set of faces found; and check that
the two lambda's differ by the constant shift between a face's cell offsets and its source triple's placements.
Usage: python3 dt2b_cmp.py [PATH to L27 dt2b_sym.py]   (default ../L27/dt2b_sym.py)"""
import sys, os, hashlib, importlib.util
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_h, "..", "L23"))
p27 = sys.argv[1] if len(sys.argv) > 1 else os.path.join(_h, "..", "L27", "dt2b_sym.py")
print("L27 file %s, git blob %s" % (p27, hashlib.sha1(b"blob %d\0" % os.path.getsize(p27) + open(p27, "rb").read()).hexdigest()))
src = open(os.path.join(_h, "dt2b_sym.py")).read(); argv = sys.argv; sys.argv = ["dt2b_sym.py"]
NS = {"__file__": os.path.join(_h, "dt2b_sym.py")}
exec(compile(src[:src.index("# ---- END OF TABLE DEFINITIONS")], "dt2b_sym.py", "exec"), NS)
spec = importlib.util.spec_from_file_location("l27_dt2b", p27); L27 = importlib.util.module_from_spec(spec); spec.loader.exec_module(L27)
sys.argv = argv
table = NS["TABLES"]["Annals Q (G)"]
mine = {}
for s in range(4):
    for i in (1, 2, 3):
        h = NS["level_q"]("T4", i, s, None, table); mine[("T4", s, i)] = h if isinstance(h, list) else []
        for j in (1, 2, 3):
            if j != i:
                h = NS["level_q"]("T5", i, s, j, table); mine[("T5", s, i, j)] = h if isinstance(h, list) else []
theirs = {typ: L27.successors(tg) for typ, tg in L27.instance_types()}
# reference shift per face: L27's lambda places f's SOURCE members; L32's places f's CELLS (face orbit, first cell at
# its listed offset). For each face, (L27 lambda) - (L32 lambda) must be one constant.
G = NS["G"]; shift = {}; bad = 0; n = 0
for typ in sorted(theirs, key=str):
    f27 = sorted({x[0] for x in theirs[typ]}); f32 = sorted({x[0] for x in mine[typ]})
    ok = f27 == f32; n += 1; bad += not ok
    lam = ""
    if ok and f32:
        (f, cells), = mine[typ]
        # L32 lambda: offset of the face's first listed cell among the hit cells, minus its listed offset
        first = G[f][0]; c = [cc for cc in cells if cc[0] == first[0]][0]
        l32 = (c[1][0] - first[1][0], c[1][1] - first[1][1])
        (_, _, ab), = theirs[typ]; l27 = (int(ab[0]), int(ab[1]))
        d = (l27[0] - l32[0], l27[1] - l32[1]); shift.setdefault(f, set()).add(d); lam = "  lambda L27 %s, L32 %s" % (l27, l32)
    print("%s %-18s L27 %s | L32 %s%s" % ("AGREE" if ok else "DISAGREE", typ, f27 or "none", f32 or "none", lam))
okshift = all(len(v) == 1 for v in shift.values())
print("lambda shift constant per face (source placement vs cell offsets):", {f: sorted(v) for f, v in shift.items()}, okshift)
print("# %d types, %d disagree" % (n, bad))
print("# RESULT", "PASS" if bad == 0 and okshift else "FAIL"); sys.exit(0 if bad == 0 and okshift else 1)
