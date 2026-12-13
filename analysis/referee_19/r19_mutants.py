"""Referee 19: mutation tests of the scripts REPORT 9.6 / 9.7 cite. Each mutant is a text substitution in a copy of the
L23 script, written next to it in a CLEAN archive directory (git archive HEAD | tar -x), and run there.
'caught' = the mutant exits non-zero, raises, or prints RESULT FAIL.
Usage: python3 r19_mutants.py CLEAN_L23_DIR {ford|diamondid|diamondsym}
"""
import sys, os, subprocess

MUT = {
 "ford": ("annals_fordid_sym.py", [], [
  ("F1 wrong offset: E3 centroid shifted by +1 in x",
   '"E3": (q1 + q2 / 2 + q2 / 2 * I,', '"E3": (q1 + 1 + q2 / 2 + q2 / 2 * I,'),
  ("F2 wrong slope: E2 without the (p2,p2) affine term",
   'p1 / 2 * (1 + I) + p2 * (1 + I), 1)', 'p1 / 2 * (1 + I), 1)'),
  ("F3 printed erratum a30 = -p i used",
   'a10, a20, a30 = p1 + p * I, p2 - p * I, -p ', 'a10, a20, a30 = p1 + p * I, p2 - p * I, -p * I '),
  ("F4 wrong centroid: cent0 = (q/2)(1 - i)",
   'cent0 = (q / 2) * (1 + I)', 'cent0 = (q / 2) * (1 - I)'),
  ("F5 orientation-reversed frame: Lemma 5.1(b) with +i (conjugated labels)",
   'sp.Eq(v10, v13 - I * v21), sp.Eq(v20, v21 - I * v32)', 'sp.Eq(v10, v13 + I * v21), sp.Eq(v20, v21 + I * v32)'),
  ("F6 wrong slot: E3 declared a C1 piece",
   'p2 / 2 * (1 + I) + p1 * I, 2)', 'p2 / 2 * (1 + I) + p1 * I, 1)'),
  ("F7 DROPPED CASE: E4 removed",
   '     "E4": (q2 / 2 + (q1 + q2 / 2) * I, p2 / 2 * (1 + I) + p1, 2)}', '}'),
  ("F8 DUPLICATE: E4 replaced by a copy of E1 (two pieces claim T_1^+, T_2^- unclaimed)",
   '"E4": (q2 / 2 + (q1 + q2 / 2) * I, p2 / 2 * (1 + I) + p1, 2)}', '"E4": (q1 / 2 * (1 + I), p1 / 2 * (1 + I), 1)}'),
 ]),
 "diamondid": ("annals_diamondid_sym.py", [], [
  ("D1 wrong centroid: unit (k-1,k) moved to (k,k)",
   '"unit (k-1,k)": unit(k - 1, k) + (1,)', '"unit (k-1,k)": unit(k, k) + (1,)'),
  ("D2 wrong slot: unit (k-1,k) (mixed difference 1, circle (1,1+2i)) declared C2",
   '"unit (k-1,k)": unit(k - 1, k) + (1,)', '"unit (k-1,k)": unit(k - 1, k) + (2,)'),
  ("D3 wrong offset: C_{k-1} copy at T_{k-1}+(0,1) instead of +(0,2)",
   '"C_{k-1} on T_{k-1}+(0,2)": ((k + 1) * I,', '"C_{k-1} on T_{k-1}+(0,2)": (k * I,'),
  ("D4 wrong slope: T_{k-1}+(0,2) piece without the x1 - x2 + 1 affine term",
   '((k + 1) / 2) * (1 - I), 3)', '((k - 1) / 2) * (1 - I), 3)'),
  ("D5 wrong Prop 5.5 data (v20, v30 changed, sum still 0)",
   'v10, v20, v30 = k + 1 + k * I, -k - 1 + k * I, -2 * k * I', 'v10, v20, v30 = k + 1 + k * I, -k - 1 + (k + 1) * I, -(2 * k + 1) * I'),
  ("D6 orientation-reversed frame: Lemma 5.1(b) with +i",
   'sp.Eq(v10, v13 - I * v21), sp.Eq(v20, v21 - I * v32)', 'sp.Eq(v10, v13 + I * v21), sp.Eq(v20, v21 + I * v32)'),
  ("D7 DROPPED CASE: unit (-k,k) removed",
   ', "unit (-k,k)": unit(-k, k) + (2,)}', '}'),
  ("D8 wrong base value: slope of unit squares from f'(a) = a for all a (drops the a < 0 branch)",
   'fp = a if a.subs(k, 10) >= 0 else a + 1', 'fp = a'),
 ]),
 "diamondsym": ("annals_diamond_sym.py", ["12"], [
  ("S1 wrong floor parity: floor(t^2/4) = (t^2 + [t odd])/4 in the symbolic closed form",
   'return sp.Rational(1, 2) * a1 * (a1 - 1) - (t ** 2 - mt) / 4', 'return sp.Rational(1, 2) * a1 * (a1 - 1) - (t ** 2 + mt) / 4'),
  ("S2 wrong Lemma 4.5 rule G3 a-vector (0,-k) -> (1,-k), numeric and symbolic",
   None, None),
  ("S3 wrong boundary family: s = 1 equation read as |x1| + |x2-k| = k + 2s",
   'if s2 > 0: X2 = K + (K + s - ax1)', 'if s2 > 0: X2 = K + (K + 2 * s - ax1)'),
  ("S4 DROPPED CASE: boundary points with s = 1 skipped in the enumeration",
   '            if inT0(x, k): continue\n            s = abs(x[0]) + abs(x[1] - k) - k\n',
   '            if inT0(x, k): continue\n            s = abs(x[0]) + abs(x[1] - k) - k\n            if s == 1: continue\n'),
  ("S5 DROPPED CASE: one neighbour direction (0,-1) not summed in the symbolic Laplacian",
   '        for d, info in zip(((1, 0), (-1, 0), (0, 1), (0, -1)), nb):', '        for d, info in zip(((1, 0), (-1, 0), (0, 1)), nb):'),
 ]),
}

def run(clean, which):
    fn, args, muts = MUT[which]
    src = open(os.path.join(clean, fn)).read()
    print("== %s (%s %s)" % (which, fn, " ".join(args)))
    for name, old, new in muts:
        if old is None:   # S2: two coordinated substitutions
            reps = [("((-k - 1, k), (0, -k), -(k * (k + 1) // 2))]", "((-k - 1, k), (1, -k), -(k * (k + 1) // 2))]"),
                    ("((-K - 1, K), (0, -K), -K * (K + 1) / 2)]", "((-K - 1, K), (1, -K), -K * (K + 1) / 2)]")]
        else:
            reps = [(old, new)]
        m = src
        for o, n in reps:
            assert m.count(o) == 1, (name, o)
            m = m.replace(o, n)
        mf = os.path.join(clean, "_r19_mut.py")
        open(mf, "w").write(m)
        p = subprocess.run([sys.executable, mf] + args, cwd=clean, capture_output=True, text=True, timeout=1200)
        out = p.stdout + p.stderr
        caught = p.returncode != 0 or "RESULT FAIL" in out or "Traceback" in out
        lines = [l for l in out.splitlines() if "NO MATCH" in l or "RESULT" in l or "Error" in l or "FAIL" in l]
        print("%-8s %s" % ("CAUGHT" if caught else "MISSED", name))
        for l in lines[:4]: print("         | " + l[:150])
        os.remove(mf)

if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2])
