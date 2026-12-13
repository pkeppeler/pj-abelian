"""R19 (referee_20): mutation tests for annals_fordframe.py (11.16), annals_fordbase.py (11.14 double decomposition
and T6) and L21's c4z_derive.py, plus R19's own r20_fe_signed.py.

Each mutant is a literal text substitution applied to the script's source in memory (asserted to apply exactly once);
the mutated source is exec'd with the script's own directory on sys.path. No file in lines/ is written; c4z_derive is
exec'd without any argument (it has no --log path), so it writes nothing.
A mutant is CAUGHT if the run reports a failure (or raises); MISSED if it reports PASS.
Usage: python3 r20_mutants.py PATH_TO_CLEAN_REPO K_VAL"""
import sys, io, os, contextlib, traceback, subprocess

ROOT = sys.argv[1]; K = int(sys.argv[2])
L23 = os.path.join(ROOT, "lines", "L23"); L21 = os.path.join(ROOT, "lines", "L21")
HERE = os.path.dirname(os.path.abspath(__file__))

def load(path, subs):
    src = open(path).read()
    for old, new in subs:
        n = src.count(old)
        assert n == 1, ("substitution does not apply exactly once", old, n)
        src = src.replace(old, new)
    return src

def run_ns(path, subs, call, cwd):
    src = load(path, subs)
    sys.path.insert(0, cwd)
    for m in [m for m in list(sys.modules) if m.startswith("annals_")]: del sys.modules[m]
    ns = {"__name__": "mut", "__file__": path}
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile(src, path, "exec"), ns)
            res = call(ns)
    except SystemExit as e:
        res = ("exit", e.code)
    except Exception as e:
        res = ("raised", type(e).__name__ + ": " + str(e)[:80])
    finally:
        sys.path.remove(cwd)
    return res, buf.getvalue()

# ---------------------------------------------------------------- annals_fordframe (11.16)
FF = os.path.join(L23, "annals_fordframe.py")
def ff_call(ns):
    a = ns["CL"](); b = ns["EQ"](); c, base = ns["VAL"](K)
    return {"CL": a, "EQ": b, "VAL": c and len(base) == 4}
FF_MUT = [
    ("none (control)", []),
    ("successor sign: nv21 = b21 + i b32", [("nv = (b21 - I * b32, b32, b13 + I * b32)", "nv = (b21 + I * b32, b32, b13 + I * b32)")]),
    ("swap the two reflection-class maps", [('("(1,0)", "mirror"): lambda z: -I * sp.conjugate(z), ("(-1,0)", "mirror"): lambda z: sp.conjugate(z)',
                                              '("(1,0)", "mirror"): lambda z: sp.conjugate(z), ("(-1,0)", "mirror"): lambda z: -I * sp.conjugate(z)')]),
    ("reflection class (1,0) mirror: -i conj -> +i conj", [('("(1,0)", "mirror"): lambda z: -I * sp.conjugate(z)', '("(1,0)", "mirror"): lambda z: I * sp.conjugate(z)')]),
    ("rotation class (-1,0) cw: -z -> z", [('("(-1,0)", "cw"): lambda z: -z', '("(-1,0)", "cw"): lambda z: z')]),
    ("class_of inverted (cw <-> mirror)", [('return "cw" if (inv[1], inv[2], inv[3]) in ROTS else "mirror"', 'return "mirror" if (inv[1], inv[2], inv[3]) in ROTS else "cw"')]),
    ("child roles: kept circle and line swapped", [("croles = {0: 1, kept: 2, [m for m in (1, 2) if m != kept][0]: 3}", "croles = {0: 1, kept: 3, [m for m in (1, 2) if m != kept][0]: 2}")]),
    ("child sizes (q1', q2') = (q_kept, q)", [("P2 = p54(q, csz[kept])", "P2 = p54(csz[kept], q)")]),
    ("p54: v30 = +q i", [("return {1: Q + a * I, 2: -Q + b * I, 3: -Q * I}", "return {1: Q + a * I, 2: -Q + b * I, 3: Q * I}")]),
    ("EQ: Def. 7.1 offset (v + i v)/2", [("w = expand((vkj[m] - I * vkj[m]) / 2)", "w = expand((vkj[m] + I * vkj[m]) / 2)")]),
    ("EQ: swap T^+ and T^- of every piece (sign labels)", [("pieces += [(w, s), (expand(-w), s)]", "pieces += [(expand(-w), s), (w, s)]")]),
    ("EQ: Def. 7.1 slot map rotated (slot 0 -> v13)", [("vkj = {0: v32, 1: v13, 2: v21}", "vkj = {0: v13, 1: v21, 2: v32}")]),
    ("EQ: E3 size q1 instead of q2", [("(q1 + q2 / 2 + q2 / 2 * I, q2)", "(q1 + q2 / 2 + q2 / 2 * I, q1)")]),
    ("VAL: reflection laws swapped", [('("(1,0)", "mirror"): lambda z: gm((0, -1), cj(z)), ("(-1,0)", "mirror"): lambda z: cj(z)}',
                                       '("(1,0)", "mirror"): lambda z: cj(z), ("(-1,0)", "mirror"): lambda z: gm((0, -1), cj(z))}')]),
]

# ---------------------------------------------------------------- annals_fordbase (11.14: double decomposition, T6)
FB = os.path.join(L23, "annals_fordbase.py")
def fb_call(ns):
    out = {}
    nfail = 0; nchk = 0; t6fail = 0
    for (vsign, orient) in ((1, "cw"), (-1, "mirror")):
        rots = ns["ROT"] if orient == "cw" else ns["ROT_MIRROR"]
        O = ns["objects"](vsign=vsign, rots=rots); xs, ys = ns["forms"](O)
        bps, reps = ns["cells"](xs, ys)
        for name, r, q1, q2 in reps:
            res = ns["check_cell"](q1, q2, O, rots, transport=(orient == "mirror"))
            nchk += len(res); bad = [k for k, v in res.items() if not v]
            nfail += len(bad); t6fail += len([k for k in bad if k.startswith("T6")])
    out["cells: failing checks"] = "%d/%d (T6: %d)" % (nfail, nchk, t6fail)
    st, bad = ns["val"](K)
    out["VAL circles failing"] = len(bad)
    out["VAL DD pieces matched"] = st["VAL double decomposition piece matched"]
    out["caught"] = bool(nfail or bad)
    return out
def qs(name, new):
    """replace the rectangle/point of QS[name] (exact text of the original entry -> new)"""
    return new
FB_MUT = [
    ("none (control)", []),
    ("drop Q4- (empty)", [('"Q4-": [rect(frm(0, 1), frm(1, 0), frm(0, 1), frm(1, 0))]', '"Q4-": []')]),
    ("Q4- := Q4+ (S4+ = Q4- broken)", [('"Q4-": [rect(frm(0, 1), frm(1, 0), frm(0, 1), frm(1, 0))]', '"Q4-": [rect(frm(0, 2), frm(1, 1), frm(0, 0), frm(1, -1))]')]),
    ("swap Q2+ and Q2- (sign)", [('"Q2+": [rect(frm(1, 0), frm(1, 1), frm(1, -1), frm(1, 0))], "Q2-": [rect(frm(0, 1), frm(0, 2), frm(0, 0), frm(0, 1))]',
                                 '"Q2-": [rect(frm(1, 0), frm(1, 1), frm(1, -1), frm(1, 0))], "Q2+": [rect(frm(0, 1), frm(0, 2), frm(0, 0), frm(0, 1))]')]),
    ("swap Q2+ and S2+ (T1+ / T1- slot)", [('"Q2+": [rect(frm(1, 0), frm(1, 1), frm(1, -1), frm(1, 0))]', '"Q2+": [rect(frm(1, -1), frm(1, 0), frm(1, 0), frm(1, 1))]'),
                                           ('"S2+": [rect(frm(1, -1), frm(1, 0), frm(1, 0), frm(1, 1))]', '"S2+": [rect(frm(1, 0), frm(1, 1), frm(1, -1), frm(1, 0))]')]),
    ("swap Q3+ and S3- (line points)", [('"Q3+": [point(frm(0, 1), frm(0, 1))]', '"Q3+": [point(frm(1, 0), frm(1, 0))]'),
                                        ('"S3-": [point(frm(1, 0), frm(1, 0))]', '"S3-": [point(frm(0, 1), frm(0, 1))]')]),
    ("Q3+ moved to (q2, 0)", [('"Q3+": [point(frm(0, 1), frm(0, 1))]', '"Q3+": [point(frm(0, 1), frm(0, 0))]')]),
    ("swap Q4+ and S4- (unused by T6)", [('"Q4+": [rect(frm(0, 2), frm(1, 1), frm(0, 0), frm(1, -1))]', '"Q4+": [rect(frm(0, 0), frm(1, -1), frm(0, 2), frm(1, 1))]'),
                                         ('"S4-": [rect(frm(0, 0), frm(1, -1), frm(0, 2), frm(1, 1))]', '"S4-": [rect(frm(0, 2), frm(1, 1), frm(0, 0), frm(1, -1))]')]),
    ("Q4+ breakpoint form 2q2 -> q1 (x0)", [('"Q4+": [rect(frm(0, 2), frm(1, 1), frm(0, 0), frm(1, -1))]', '"Q4+": [rect(frm(1, 0), frm(1, 1), frm(0, 0), frm(1, -1))]')]),
    ("VAL: C4 / kept-circle names swapped", [('circ = "4" if w["C"] == C4 else ("2" if w["C"] == c2 else "3")', 'circ = "2" if w["C"] == C4 else ("4" if w["C"] == c2 else "3")')]),
    ("T6 transport off (PHI_R identity)", [("PHI_R = (1, 0, 3, 2)", "PHI_R = (0, 1, 2, 3)")]),
    ("T6 (c): Q4- replaced by Q4+ in the RHS", [('| V("Q4-") |', '| V("Q4+") |')]),
]

# ---------------------------------------------------------------- L21 c4z_derive (copies of the FE helpers)
CZ = os.path.join(L21, "c4z_derive.py")
def cz_call(ns): return {"ok": ns["ok"]}
CZ_MUT = [
    ("none (control)", []),
    ("copied CLASSES: reflection maps swapped", [('("(1,0)", "mirror"): lambda z: -I * sp.conjugate(z), ("(-1,0)", "mirror"): lambda z: sp.conjugate(z)',
                                                  '("(1,0)", "mirror"): lambda z: sp.conjugate(z), ("(-1,0)", "mirror"): lambda z: -I * sp.conjugate(z)')]),
    ("copied class_of inverted", [('return "cw" if (inv[1], inv[2], inv[3]) in ROTS else "mirror"', 'return "mirror" if (inv[1], inv[2], inv[3]) in ROTS else "cw"')]),
    ("child(): successor sign", [("return (sp.expand(b21 - I * b32), b32, sp.expand(b13 + I * b32))", "return (sp.expand(b21 + I * b32), b32, sp.expand(b13 + I * b32))")]),
    ("STORED premise dropped for C (all 6 placements)", [("        if perm[0] != 1: continue                                     # STORED: slot 1 holds the q1-parent (see header)\n", "")]),
]

# ---------------------------------------------------------------- R19's own r20_fe_signed (mutant flag)
def own(mut):
    p = subprocess.run([sys.executable, os.path.join(HERE, "r20_fe_signed.py"), L23, mut], capture_output=True, text=True)
    last = p.stdout.strip().splitlines()[-1] if p.stdout.strip() else p.stderr.strip().splitlines()[-1]
    fails = [l.split(":")[0] for l in p.stdout.splitlines() if l.endswith("FAIL") or " raised " in l]
    return last, sorted(set(l.split()[0] for l in fails))

if __name__ == "__main__":
    print("# R19 mutants; clean repo at", ROOT, "; VAL to K =", K)
    for title, path, muts, call, cwd in (("annals_fordframe.py", FF, FF_MUT, ff_call, L23),
                                         ("annals_fordbase.py", FB, FB_MUT, fb_call, L23),
                                         ("L21 c4z_derive.py", CZ, CZ_MUT, cz_call, L21)):
        print("\n## %s" % title)
        for name, subs in muts:
            res, out = run_ns(path, subs, call, cwd)
            if isinstance(res, dict):
                if title == "annals_fordbase.py": caught = res.pop("caught")
                else: caught = not all(res.values())
            else:
                caught = True
            tag = "CONTROL " + ("PASS" if not caught else "FAIL(!)") if name.startswith("none") else ("CAUGHT" if caught else "MISSED")
            print("%-55s %-8s %s" % (name, tag, res))
    print("\n## r20_fe_signed.py (R19's own SEQ / RT / DD)")
    for mut in ("", "succsign", "swapmirror", "mirrorrot", "cwrefl", "def71sign", "swaplabels", "swap42", "dropQ4m"):
        last, fails = own(mut)
        exp = {"": "expected PASS", "swapmirror": "expected: SEQ/RT pass (frame-relative), DD's CL' fails",
               "succsign": "expected: SEQ/RT pass (no successor step), DD fails"}.get(mut, "expected FAIL")
        print("%-20s %s ; failing groups: %s ; %s" % (mut or "none (control)", last, fails, exp))
