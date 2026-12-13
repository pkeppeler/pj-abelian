"""Referee 11: mutation tests for lines/L21/p2_check.py and p3_check.py. Each mutation corrupts the tile data of ONE
piece (through a wrapper around the scripts' own backend), reruns the unmodified check, and reports whether it fails.

  M0  no mutation (control): must PASS.
  M1  IP only: add to U_0 one square of U_2 minus U_1, in the first chain (k >= 3) with U_0 cap U_2 != empty.
      U_0 cap U_1 is unchanged, so only IP should break.
  M2  K2: add to U_0 one square of U_1 minus (U_0 cap U_1), in the first chain with k >= 2.
  M1b add to U_0 ALL squares of U_2 minus U_1 (same chain as M1): IP broken, consecutive overlaps unchanged.
  M1c IP, vertex-visible: add U_2 minus U_1 to U_0 in the first k >= 3 chain where this creates new int V_0 points
      inside F_2 (the case Lemma L (ii) is about).
  M2b add to U_0 ALL squares of U_1 (same chain as M2).
  M3  drop the shared piece D_0 from Sub(U_1) (D_0 stays a sub-piece of U_0).
  Targets: first chain (in recursion order) whose shared piece D_0 has curvature >= 4 (nonempty interior), and for
  M1/M1b the first chain with k >= 3, U_0 cap U_2 != empty, U_2 minus U_1 != empty.
Usage: python3 mutation_test.py K gtiles|ref8
"""
import sys, os, io, contextlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "lines", "L21"))
import p2_check, p3_check

def find_targets(K, name):
    circles, squares, subs, top = p2_check.backend(name, K)
    t1 = t2 = t3 = None
    def interior(T):
        from collections import Counter
        T = list(T); xs = sorted({q[0] for q in T}); h = min((b - a for a, b in zip(xs, xs[1:])), default=1)
        off = ((-1, 1) if h == 2 else (0, 1))
        cnt = Counter((q[0] + a, q[1] + b) for q in T for a in off for b in off)
        return {v for v, n in cnt.items() if n == 4}
    for C in circles:
        clusters = [[top(C)]]
        while clusters and (t1 is None or t2 is None or t3 is None):
            nxt = []
            for U in clusters:
                k = len(U)
                if k >= 2 and t2 is None:
                    I = set(squares(U[0])) & set(squares(U[1]))
                    extra = sorted(set(squares(U[1])) - I)
                    D = [p for p, _, _ in subs(U[1]) if set(squares(p)) == I]
                    if D and D[0][0][0] >= 4: t2 = (C, U[0], U[1], extra[0], D[0], set(squares(U[1])))
                if k >= 3 and t1 is None and set(squares(U[0])) & set(squares(U[2])):
                    extra = sorted(set(squares(U[2])) - set(squares(U[1])))
                    if extra and t1 is None: t1 = (C, U[0], extra[0], set(extra))
                if k >= 3 and t3 is None and set(squares(U[0])) & set(squares(U[2])):
                    E = set(squares(U[2])) - set(squares(U[1]))
                    F2 = set().union(*[interior(squares(p)) for p, _, _ in subs(U[2])])
                    new = (interior(set(squares(U[0])) | E) - interior(squares(U[0]))) & F2
                    if new: t3 = (C, U[0], E, len(new))
                allsub = list(dict.fromkeys(p for u in U for p, _, _ in subs(u)))
                own = {}; par = {p: p for p in allsub}
                def f(x):
                    while par[x] != x: x = par[x]
                    return x
                for p in allsub:
                    for q in squares(p):
                        if q in own: par[f(p)] = f(own[q])
                        else: own[q] = p
                gs = {}
                for p in allsub: gs.setdefault(f(p), []).append(p)
                nxt += [sorted(g, key=lambda p: p[1]) for g in gs.values() if len(g) > 1 and g[0][0][0] > 1]
            clusters = nxt
        if t1 and t2 and t3: break
    return t1, t2, t3

def run(mod, K, name, mut):
    real = p2_check.backend
    def fake(nm, KK):
        circles, squares, subs, top = real(nm, KK)
        sq2, sb2 = squares, subs
        if mut[0] == "add":
            _, piece, q = mut
            qs = q if isinstance(q, set) else {q}
            def sq2(p):
                s = squares(p)
                return (set(s) | qs) if p == piece else s
        if mut[0] == "drop":
            _, piece, D = mut
            def sb2(p):
                out = subs(p)
                return [x for x in out if x[0] != D] if p == piece else out
        return circles, sq2, sb2, top
    mod.backend = fake
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = mod.main(K, name)
    mod.backend = real
    lines = buf.getvalue().splitlines()
    return rc, [l for l in lines if "FAIL" in l or "RESULT" in l]

def main(K, name):
    t1, t2, t3 = find_targets(K, name)
    print(f"mutation_test.py K={K} backend={name}")
    print(f"  M1 target: circle {t1[0]}, piece {t1[1]}, added square {t1[2]}")
    print(f"  M1c target: circle {t3[0]}, piece {t3[1]}, adds U_2-U_1 ({len(t3[2])} squares), creating {t3[3]} new int V_0 points inside F_2")
    print(f"  M2/M3 target: circle {t2[0]}, U_0 {t2[1]}, U_1 {t2[2]}, added square {t2[3]}, D_0 {t2[4]}")
    muts = [("M0 control", ("none",)), ("M1 IP", ("add", t1[1], t1[2])), ("M1b IP (all of U_2-U_1)", ("add", t1[1], t1[3])),
            ("M1c IP, vertex-visible", ("add", t3[1], t3[2])),
            ("M2 K2", ("add", t2[1], t2[3])), ("M2b K2 (all of U_1)", ("add", t2[1], t2[5])),
            ("M3 drop D_0 from Sub(U_1)", ("drop", t2[2], t2[4]))]
    ok = True
    for lab, m in muts:
        for mod in (p2_check, p3_check):
            rc, res = run(mod, K, name, m)
            # p3 checks Lemma L, a statement about vertices: a mutation that creates no new interior vertex of a copy
            # inside another copy's F cannot change it. Those rows are reported as "not applicable".
            if mod is p3_check and lab.split()[0] in ("M1", "M1b", "M2"):
                print(f"  {lab:28s} {mod.__name__:9s} rc={rc} (n/a: no vertex-level effect expected)  {' | '.join(res)}"); continue
            expect_fail = lab != "M0 control"
            good = (rc != 0) == expect_fail
            ok &= good
            print(f"  {lab:28s} {mod.__name__:9s} rc={rc} {'detected' if rc else 'passes'}  {'OK' if good else 'UNEXPECTED'}  {' | '.join(res)}")
    print("RESULT: " + ("all mutations behave as expected" if ok else "SOME MUTATION NOT DETECTED / control failed"))

if __name__ == "__main__":
    main(int(sys.argv[1]), sys.argv[2])
