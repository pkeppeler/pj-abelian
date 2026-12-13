"""Referee 9: mutation tests of the L21 certificates lines/L21/p1_check.py and lines/L21/p1_check_ref8.py.
Each mutant is either a textual change to the checker's source (exec'd in a fresh namespace) or a deliberately
wrong tile fed to the unmodified checker. A good certificate must FAIL on every mutant. Run at small K for speed.
Also demonstrates that one sub-check of p1_check.py (S2 'centre in int Q') is vacuous.
Usage: python3 -I r9_mutation.py [K]
"""
import sys, os, types
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
P1 = os.path.join(ROOT, "lines", "L21", "p1_check.py")
P8 = os.path.join(ROOT, "lines", "L21", "p1_check_ref8.py")

def load(path, edits=()):
    src = open(path).read()
    for old, new in edits:
        assert src.count(old) == 1, ("mutation anchor not unique", old)
        src = src.replace(old, new)
    g = {"__name__": "mutant", "__file__": path}
    exec(compile(src, path, "exec"), g)
    return g

def run_p1(g, K):
    _, st, fails = g["run"](K)
    return not fails, sorted({f[0] for f in fails})

def run_r8(g, K):
    import io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): rc = g["main"](K)
    fl = [l.strip() for l in buf.getvalue().splitlines() if l.strip().startswith("FAIL")]
    return rc == 0, fl

def main(K):
    res = []
    # ---- baselines
    res.append(("p1_check baseline", True, *run_p1(load(P1), K)))
    res.append(("p1_check_ref8 baseline", True, *run_r8(load(P8), K)))
    # ---- p1_check.py textual mutants
    M = [
        ("p1: W keeps subtile interiors (S3 should fail)",
         [("        for (l_, s_, Tp) in subs: Fs |= G.interior_boundary(Tp)[0]\n",
           "        for (l_, s_, Tp) in subs: pass\n")]),
        ("p1: (E) tested against T_1^+ only",
         [("not in T1[\"+\"] | T1[\"-\"] for q in Q for e in E4)", "not in T1[\"+\"] for q in Q for e in E4)")]),
        ("p1: labels from B instead of A (should still pass: symmetric)",
         [("lab = [\"+\" if o in A else \"-\" for (u, w, o) in cyc]", "lab = [\"+\" if o in B else \"-\" for (u, w, o) in cyc]")]),
        ("p1: rho-orbit test about a wrong centre",
         [("if (a[0] + b[0], a[1] + b[1]) != (0, 0): fails.append((\"S2 not a rho-orbit\", tag))",
           "if (a[0] + b[0], a[1] + b[1]) != (2, 0): fails.append((\"S2 not a rho-orbit\", tag))")]),
        ("p1: A := T_1^+ (Q not removed) (equivalent on true data)",
         [("A = T1[\"+\"] - Q; B = T1[\"-\"] - Q", "A = T1[\"+\"]; B = T1[\"-\"] - Q")]),
    ]
    for name, ed in M:
        ok, why = run_p1(load(P1, ed), K)
        expect = name.endswith("symmetric)") or name.endswith("(equivalent on true data)")
        res.append((name, expect, ok, why))
    # ---- p1_check.py data mutant: T_1^- of the smallest overlapping general circle moved by one square
    g = load(P1)
    G = g["G"]; orig = G.build_all
    def bad_build(K_):
        nodes = orig(K_)
        for C in sorted(nodes, key=lambda C: (C[0], C[1])):
            nd = nodes[C]
            if g["kind"](nd) != "general": continue
            T1 = [s for s in nd.subs if s[4] == 1 and s[2] is not None]
            if len(T1) == 2 and (T1[0][2] & T1[1][2]):
                nd.subs = [(P, d, (G.shift(Tp, (2, 0)) if (lab == 1 and sg == "-") else Tp), sg, lab)
                           for (P, d, Tp, sg, lab) in nd.subs]
                break
        return nodes
    G.build_all = bad_build
    try: res.append(("p1: data, T_1^- shifted by one square", False, *run_p1(g, K)))
    finally: G.build_all = orig
    # ---- p1_check_ref8.py textual mutants
    M8 = [
        ("r8: W keeps subtile interiors", [("        for i, S in pcs: Fs |= R.inner(S)\n", "        for i, S in pcs: pass\n")]),
        ("r8: rho about the wrong point", [("rho = lambda q: (p[0] - 1 - q[0], p[1] - 1 - q[1])", "rho = lambda q: (p[0] - q[0], p[1] - 1 - q[1])")]),
        ("r8: (E) tested against T_1^+ only", [("not in (Tp | Tm) for q in Q for e in N4)", "not in Tp for q in Q for e in N4)")]),
        ("r8: A := T_1^+ (Q not removed)", [("A = Tp - Q; B = Tm - Q", "A = Tp; B = Tm - Q")]),
    ]
    for name, ed in M8:
        res.append((name, False, *run_r8(load(P8, ed), K)))
    # ---- p1_check_ref8.py data mutant
    g8 = load(P8); R = g8["R"]; orig8 = R.build
    def bad_build8(K_):
        quads, tiles, get = orig8(K_)
        for C in sorted(tiles, key=lambda C: (C[0], C[1])):
            T = tiles[C]
            if T.subs[0][1] is None: continue
            Tp = R.shift(get(T.subs[0][0]).S, T.subs[0][1]); Tm = R.shift(get(T.subs[1][0]).S, T.subs[1][1])
            if Tp & Tm:
                P, sh, pt = T.subs[1]; T.subs = [T.subs[0], (P, (sh[0] + 1, sh[1]), pt)] + list(T.subs[2:]); break
        return quads, tiles, get
    R.build = bad_build8
    try: res.append(("r8: data, T_1^- shifted by one square", False, *run_r8(g8, K)))
    finally: R.build = orig8
    # ---- the H3 predicate itself is sensitive (the textual mutant above only weakens it on data that satisfy it)
    ann = [(x, y) for x in range(3) for y in range(3) if (x, y) != (1, 1)]
    diag = [(0, 0), (1, 1)]
    ell = [(0, 0), (1, 0), (0, 1)]
    dbl = lambda S: frozenset((2 * x + 1, 2 * y + 1) for (x, y) in S)
    pf1 = g["pinchfree_disc"]; pf8 = g8["pf_disc"]
    for nm, S, want in (("annulus", ann, False), ("two diagonal squares", diag, False), ("L-tromino", ell, True)):
        res.append((f"p1 pinchfree_disc on {nm}", want, pf1(dbl(S)), []))
        res.append((f"r8 pf_disc on {nm}", want, pf8(frozenset(S)), []))
    # ---- vacuity of p1_check's S2 centre test: a rho-symmetric Q not containing the centre passes it
    Qbad = {(3, 1), (-3, -1)}          # two squares (doubled centres), rho-symmetric about 0, centre 0 not in I(Q)
    disj3 = any((0, 0) == ((s[0] + t[0]) // 2, (s[1] + t[1]) // 2) for s in Qbad for t in Qbad)
    res.append(("p1: S2 centre test on a rho-symmetric Q with centre outside I(Q) (vacuity demo)", True, disj3, []))
    # ---- report
    bad = 0
    print(f"r9_mutation.py, K = {K}")
    for name, expect_pass, passed, why in res:
        good = (passed == expect_pass)
        bad += not good
        print(f"  [{'ok ' if good else 'BAD'}] {name}: checker {'PASSES' if passed else 'FAILS'}"
              f" (expected {'PASS' if expect_pass else 'FAIL'}) {why if why else ''}")
    print("RESULT: " + ("all mutants behave as expected" if not bad else f"{bad} unexpected"))
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 300))
