"""Referee 3b, check (d): mutation tests. Each mutation perturbs one geometric object of a certificate script slightly
so that a certified inequality becomes false; the script (run on a sandbox copy) must then fail.
Usage: python mutation.py <sandbox dir containing copies of lines/L10 and lines/L11>   Log: mutation.log
"""
import os, sys, shutil, subprocess, time
HERE = os.path.dirname(os.path.abspath(__file__))
SBX = os.path.abspath(sys.argv[1])
LOG = open(os.path.join(HERE, os.environ.get("MUTLOG", "mutation.log")), "w")
def log(*a):
    s = " ".join(str(x) for x in a); print(s); LOG.write(s + "\n"); LOG.flush()

M = [
 ("L11", "wall_hex_proof.py", "M(0, line_at_x(zam, ca, 0))]", "M(0, line_at_x(zam, ca, 0) - sp.Rational(1, 100))]",
  "container vertex A lowered by 0.01 (normalised)"),
 ("L11", "wall_hex_proof.py", "AL = lambda p: (sW * p)", "AL = lambda p: (sW * sp.Rational(101, 100) * p)",
  "left child map scaled by 1.01"),
 ("L11", "pside_hex_proof.py", "M([0, line_at_x(zam, ca, 0)])]", "M([0, line_at_x(zam, ca, 0) - sp.Rational(1, 100)])]",
  "mode container vertex A lowered by 0.01"),
 ("L11", "pside_hex_proof.py", "AR = lambda p: (M([g, 0]) + (1 - g) * p)", "AR = lambda p: (M([g - sp.Rational(1, 200), 0]) + (1 - g) * p)",
  "right child container shifted left by 0.005 (overlaps the left child / crosses x = sigma)"),
 ("L11", "topwall_beta3.py", "zab = (wa + Dw / 2, Dw)", "zab = (wa + Dw / 2, Dw * sp.Rational(13, 10))",
  "root wall hexagon (and roof) raised by 0.3 Dw (about 0.06 > margin 0.038)"),
 ("L11", "topwall_beta3.py", "zab = (wa + Dw / 2, Dw)", "zab = (wa + Dw / 2, Dw * sp.Rational(23, 20))",
  "roof raised by 0.15 Dw (about 0.03 < margin 0.038 at eps = 1): should still PASS (control)"),
 ("L11", "yside2_parts.py", "z = (Sa[0] + m[0] + r * m[1] + (Sbrel[1] - m[1]) / r, Sa[1] + m[1])",
  "z = (Sa[0] + m[0] + r * m[1] + (Sbrel[1] - m[1]) / r, Sa[1] + m[1] + dX / 8)", "root Y contact raised toward the seam by dX/8"),
 ("L11", "yunit_contacts.py", "z = (m[0] + r * m[1] + (Sb[1] - m[1]) / r, m[1])",
  "z = (m[0] + r * m[1] + (Sb[1] - m[1]) / r, m[1] + sp.Rational(1, 10))", "root Y contact of I_n moved by 0.1 in eta"),
 ("L11", "alpha_proof.py", "zab_ = (wa_ + Dw_ / 2, Dw_)", "zab_ = (wa_ + Dw_ / 2, Dw_ * sp.Rational(21, 20))",
  "wall containers 5% taller (the touching pair at eta = S_eta(m) must now overlap)"),
 ("L11", "alphaP_proof.py", "zab = (va + Dv / 2, Dv)", "zab = (va + Dv / 2, Dv * sp.Rational(21, 20))",
  "left-wall containers 5% taller"),
 ("L11", "crosscontacts.py", "WL, _ = wcont(2 * one, wa, Dw * sWf(one))", "WL, _ = wcont(2 * one, wa, Dw * sWf(one) * sp.Rational(3, 2))",
  "top-wall left child container 1.5x larger (reaches across the line l)"),
 ("L11", "yunit_contacts.py", "H = [(0, 0), (-1, -r), (-2, -(2 * r + 1))", "H = [(0, 0), (-1, -r), (-2 * 3, -(2 * r + 1) * 3)",
  "z_am pushed 3x further out"),
 ("L11", "ystrict_proof.py", '("R4", -3, ("R", "BR", "Sb"))', '("R4", -3, ("R", "BR", "Sm"))',
  "follow-up: heptagon step on j = -3 told that B_R = S(m) (false); the exact coincidence check must fail"),
 ("L10", "leftwall_beta3.py", "i_ = Xd + eps*Yd - (T*X0*(1 - LAM) + eps*Y0*(1 - MU)/T)",
  "i_ = Xd + eps*Yd - (T*X0*(1 - LAM) + eps*Y0*(1 - MU)/T) - iv.mpf('1e-4')", "condition (i) lowered by 1e-4 (margin at eps = 1 is 8.0e-5)"),
]
res = []
for (line, fname, old, new, what) in M:
    d = os.path.join(SBX, line + "_mut")
    if os.path.exists(d): shutil.rmtree(d)
    shutil.copytree(os.path.join(SBX, line), d)
    if line == "L11" and not os.path.exists(os.path.join(SBX, "L10")):
        raise SystemExit("need sandbox L10")
    src = open(os.path.join(d, fname)).read()
    assert src.count(old) == 1, (fname, old)
    open(os.path.join(d, fname), "w").write(src.replace(old, new))
    t0 = time.time()
    p = subprocess.run([sys.executable, fname], cwd=d, capture_output=True, text=True, timeout=3000)
    out = p.stdout
    nfail = out.count("FAIL") + out.count("certified > 0: False")
    verdict = "rejected" if (p.returncode != 0 or nfail > 0) else "PASSED"
    log(f"{fname:22s} | {what}\n    -> exit {p.returncode}, {nfail} FAIL lines: {verdict}  [{time.time() - t0:.0f}s]")
    for l in out.splitlines():
        if "FAIL" in l or "False" in l:
            log("       e.g. " + l.strip()[:150]); break
    res.append((fname, what, verdict))
log("SUMMARY: " + "; ".join(f"{f}: {v}" for f, _, v in res))
