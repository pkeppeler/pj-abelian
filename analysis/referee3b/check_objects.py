"""Referee 3b, check (a) object match and (b) covering, at real nodes.

1. Internal consistency of the independent model (model.py, written from L10 NOTES):
   Thm 4 (Q = rho_0 tau^(2j), j = #R - #L - k on [-k-1, -k]), Thm 2 / 2.1 (hexagon contacts = children's z_ab),
   tangent-line bookkeeping of Thm 5 at shared contacts (the separating line of L11 1.5/2.5/3.7).
2. Each L11 script's symbolic objects, evaluated at real nodes and mapped back to real coordinates, against model.py.
   The script prefixes (object definitions only) are exec'd from a SANDBOX COPY of lines/L11 (they open their log file).
Usage: python check_objects.py <sandbox copy of lines/L11>   (log: check_objects.log)
"""
import sys, os, re, time
import mpmath as mp
import sympy as sp
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from model import *

SBX = os.path.abspath(sys.argv[1])
LOG = open(os.path.join(HERE, "check_objects.log"), "w")
BAD = []
def log(*a):
    s = " ".join(str(x) for x in a); print(s); LOG.write(s + "\n"); LOG.flush()
def rep(ok, msg):
    log(("  ok   " if ok else "  FAIL ") + msg)
    if not ok: BAD.append(msg)

DEPTH = int(os.environ.get("DEPTH", "9"))
UNITS = [-1, -2, -3, -6]
tol = mp.mpf(10)**-35

# ----------------------------------------------------------------- 1. model consistency
log("== 1. model consistency (independent code from the NOTES), depth", DEPTH, "units", UNITS)
worstQ = 0; nQ = 0; worstC = 0; worstT = 0; CFG = {}
jset = {}
for n in UNITS:
    k = -n - 1
    for nd in tree(unit_root(n), DEPTH):
        j = nd.path.count("R") - nd.path.count("L") - k
        Q = nd.Q(); ratio = Q / (RHO0 * TAU**(2 * j))
        worstQ = max(worstQ, abs(ratio - 1)); nQ += 1
        jset[j] = jset.get(j, 0) + 1
        if nd.depth == DEPTH: continue
        L, R = nd.children()
        for fam in ("P", "Y"):
            hx = nd.hexP() if fam == "P" else nd.hexY()
            zl = L.zP() if fam == "P" else L.zY(); zr = R.zP() if fam == "P" else R.zY()
            worstC = max(worstC, mp.norm(hx[2] - zl), mp.norm(hx[4] - zr))
            hl = L.hexP() if fam == "P" else L.hexY(); hr = R.hexP() if fam == "P" else R.hexY()
            sc = abs(nd.dX) + abs(nd.dY)
            # common tangent line at z_am: c_m, z_am, c_b(L) collinear with z_am between; c_a, c_a(L) on one ray
            zam, cm, ca = hx[2], hx[3], hx[1]
            col = abs(cross(cm - zam, hl[5] - zam)) / sc**2
            between = ((cm - zam).T * (hl[5] - zam))[0]
            sameray = abs(cross(ca - zam, hl[1] - zam)) / sc**2
            sr = ((ca - zam).T * (hl[1] - zam))[0]
            zmb = hx[4]
            col2 = abs(cross(cm - zmb, hr[1] - zmb)) / sc**2
            bet2 = ((cm - zmb).T * (hr[1] - zmb))[0]
            sameray2 = abs(cross(hx[5] - zmb, hr[5] - zmb)) / sc**2
            sr2 = ((hx[5] - zmb).T * (hr[5] - zmb))[0]
            worstT = max(worstT, col, sameray, col2, sameray2)
            # adjacent right-angle wedges: exactly one ray shared, the other two opposite
            cfg = (fam, int(mp.sign(between)), int(mp.sign(sr)), int(mp.sign(bet2)), int(mp.sign(sr2)))
            CFG[cfg] = CFG.get(cfg, 0) + 1
            if not (between * sr < 0 and bet2 * sr2 < 0):
                rep(False, f"tangent bookkeeping {fam} at {nd.a},{nd.b}")
rep(worstQ < tol, f"Thm 4: Q / (rho_0 tau^(2j)) - 1 <= {mp.nstr(worstQ, 3)} over {nQ} nodes; j values seen {sorted(jset)}")
rep(worstC < tol, f"Thm 2 + 2.1: hexagon vertex z_am/z_mb = child's z_ab (P and Y), max dev {mp.nstr(worstC, 3)}")
rep(worstT < tol, f"Thm 5 tangent bookkeeping: c_m, z_am, c_b(L) collinear and c_a, z_am, c_a(L) collinear; mirror at z_mb (P, Y): max {mp.nstr(worstT, 3)}")
log("  wedge configurations at z_am / z_mb (family, sign <c_m-z_am, c_b(L)-z_am>, sign <c_a-z_am, c_a(L)-z_am>, same at z_mb): ", CFG)
log("  (+,-): parent and child share the ray z_am->c_m, separating line = line z_am c_m (the one L11 1.5/2.5 use);")
log("  (-,+): they share the ray z_am->c_a instead (Y side only, when Lam_Y(parent), Lam_Y(child) differ in sign).")
# rho_0 position (S3 corner, Q = 1)
log("  rho_0 =", mp.nstr(RHO0, 20), " tau^-1 =", mp.nstr(1 / TAU, 12), " tau^-2 =", mp.nstr(TAU**-2, 12))
rep(TAU**-2 < RHO0 < 1 and abs(RHO0 - 1 / TAU) > mp.mpf("0.1"),
    "rho_0 in (tau^-2, 1) and != tau^-1: Q never 1, Q never tau^(odd) (S3 corners not real)")
# wall consistency
worstW = 0
for left in (False, True):
    for n in (-1, -3):
        for nd in tree(wall_root(n, left), DEPTH - 1):
            if nd.depth == DEPTH - 1: continue
            L, R = nd.children(); hx = nd.hexW()
            worstW = max(worstW, mp.norm(hx[2] - L.z()), mp.norm(hx[4] - R.z()))
rep(worstW < tol, f"walls: hexagon z_am/z_mb = child contact (L10 3.1 (c)), max dev {mp.nstr(worstW, 3)}")

# ----------------------------------------------------------------- 2. scripts' objects
def prefix(fname, start_marker, end_marker=None):
    src = open(os.path.join(SBX, fname)).read()
    i = src.index(start_marker) if start_marker else 0
    j = src.index(end_marker, i) if end_marker else len(src)
    return src[i:j]
def run_prefix(fname, end_marker, extra=""):
    g = {"__file__": os.path.join(SBX, fname), "__name__": "prefix"}
    cwd = os.getcwd(); os.chdir(SBX); sys.path.insert(0, SBX)
    try:
        exec(compile(prefix(fname, None, end_marker) + "\n" + extra, fname, "exec"), g)
    finally:
        os.chdir(cwd)
    return g
def num(e, subs):
    return mp.mpf(str(sp.N(sp.sympify(e).subs(subs), 60)))

log("== 2a. wall_hex_proof.py: normalised hexagon / container vs L10 3.1 + Thm 5 (top and left wall)")
g = run_prefix("wall_hex_proof.py", "Zh = hexagon(r)")
rs = g["s"] / (1 - g["s"])
worst = 0; cnt = 0; worstc = 0
for left in (False, True):
    for n in (-1, -2, -5):
        for nd in tree(wall_root(n, left), 6):
            r = nd.r; sv = sp.Rational(nd.kb, nd.ka + nd.kb)
            hx_s = g["hexagon"](sp.Rational(nd.kb, nd.ka))
            hx_m = nd.hexW()
            for P_s, P_m in zip(hx_s, hx_m):
                real = V(nd.wa + nd.Dw * mp.mpf(str(sp.N(P_s[0], 60))), nd.Dw * mp.mpf(str(sp.N(P_s[1], 60))))
                worst = max(worst, mp.norm(real - P_m) / nd.Dw); cnt += 1
            # container contains all descendant hexagons (depth 4 below), numerically
            cont = [V(nd.wa + nd.Dw * mp.mpf(str(sp.N(p[0], 60))), nd.Dw * mp.mpf(str(sp.N(p[1], 60)))) for p in g["container"](sp.Rational(nd.kb, nd.ka))]
            if nd.depth <= 2:
                for d in tree(nd, 4):
                    for p in d.hexW():
                        worstc = min(worstc, signed_inside(cont, p) / nd.Dw)
rep(worst < tol, f"wall hexagon (script, normalised, mapped by (w_a + Dw x, Dw y)) = model, {cnt} vertices, max dev {mp.nstr(worst, 3)}")
rep(worstc > -mp.mpf(10)**-30, f"descendant wall hexagons (4 levels) inside the script's container Pi_Z: min signed distance/Dw {mp.nstr(worstc, 3)} (0 = touching)")

log("== 2b. pside_hex_proof.py: mode hexagons/containers, Minkowski recombination vs model hexP")
g = run_prefix("pside_hex_proof.py", "C = Cert(maxdepth=14)")
t_ = g["t"]; r_ = g["r"]
def realX(p): return V(p[0] / 2, (p[1] + p[0]) / 2)
def realY(p): return V(p[0] / 2, (p[1] - p[0]) / 2)
worst = 0; cnt = 0; worstc = mp.inf
for n in (-1, -2, -5):
    for nd in tree(unit_root(n), 6):
        rr = sp.Rational(nd.kb, nd.ka)
        hX = [V(*(num(c, {t_: TAU}) for c in p)) for p in g["hexagon"]("X", rr)]
        hY = [V(*(num(c, {t_: TAU}) for c in p)) for p in g["hexagon"]("Y", rr)]
        hm = nd.hexP()
        for a, b, c in zip(hX, hY, hm):
            real = nd.Sa + nd.dX * realX(a) + nd.dY * realY(b)
            worst = max(worst, mp.norm(real - c) / (nd.dX + nd.dY)); cnt += 1
        if nd.depth <= 1:
            cX = [realX(V(*(num(c, {t_: TAU}) for c in p))) for p in g["container"]("X", rr)]
            cY = [realY(V(*(num(c, {t_: TAU}) for c in p))) for p in g["container"]("Y", rr)]
            # Minkowski sum hull of nd.dX cX + nd.dY cY: test descendants against all edge normals of both
            pts = [nd.Sa + nd.dX * u + nd.dY * v for u in cX for v in cY]
            # convex hull (gift wrap, mp)
            P0 = min(pts, key=lambda p: (p[0], p[1])); hull = [P0]
            while True:
                cand = pts[0] if pts[0] is not hull[-1] else pts[1]
                for p in pts:
                    if p is hull[-1]: continue
                    o = orient(hull[-1], cand, p)
                    if o < -mp.mpf(10)**-40 or (abs(o) <= mp.mpf(10)**-40 and mp.norm(p - hull[-1]) > mp.norm(cand - hull[-1])): cand = p
                if cand is hull[0] or len(hull) > 60: break
                hull.append(cand)
            hull = hull[::-1] if sum(cross(hull[i], hull[(i + 1) % len(hull)]) for i in range(len(hull))) < 0 else hull
            for d in tree(nd, 5):
                for p in d.hexP() + [d.Sa, d.Sb]:
                    worstc = min(worstc, signed_inside(hull, p) / (nd.dX + nd.dY))
rep(worst < tol, f"P hexagon: S(a) + dX L_X(Z_X) + dY L_Y(Z_Y) = model hexP, {cnt} vertices, max dev {mp.nstr(worst, 3)}")
rep(worstc > -mp.mpf(10)**-30, f"descendant P hexagons and seam points (5 levels) inside the Minkowski container: min signed dist/(dX+dY) {mp.nstr(worstc, 3)}")

log("== 2c. yside_hex_proof.py / ystrict_proof.py: octagon container vs model octY, at the node's own (r, dX, dY, S(a))")
for fname in ("yside_hex_proof.py", "ystrict_proof.py"):
    g = run_prefix(fname, 'log("Part 0: exact identities")')
    t_ = g["t"]
    worst = 0; cnt = 0
    for n in (-1, -2, -4):
        for nd in tree(unit_root(n), 7):
            rr = sp.Rational(nd.kb, nd.ka)
            o = sp.Matrix([sp.Float(str(nd.Sa[0]), 50), sp.Float(str(nd.Sa[1]), 50)])
            Hs = g["container"](rr, sp.Float(str(nd.dX), 50), sp.Float(str(nd.dY), 50), o)
            Hm = nd.octY()
            for P_s, P_m in zip(Hs, Hm):
                ps = V(num(P_s[0], {t_: TAU}), num(P_s[1], {t_: TAU}))
                worst = max(worst, mp.norm(ps - P_m) / (nd.dX + nd.dY)); cnt += 1
    rep(worst < mp.mpf(10)**-25, f"{fname}: octagon = model (L11 3.7 verbal definition), {cnt} vertices, max dev {mp.nstr(worst, 3)}")
    # the normalised objects HP/HL/HR at (s, q) of a node equal the node's real objects after normalisation
    q_, r_ = g["q"], g["r"]
    worst = 0
    for n in (-1, -3):
        for nd in tree(unit_root(n), 5):
            if nd.depth == 5: continue
            L, R = nd.children(); sc = nd.dX + nd.dY
            sub = {r_: sp.Rational(nd.kb, nd.ka), q_: sp.Float(str(nd.dY / sc), 50), t_: sp.Float(str(TAU), 50)}
            for key, mnode in (("HP", nd), ("HL", L), ("HR", R)):
                for P_s, P_m in zip(g[key], mnode.octY()):
                    ps = nd.Sa + sc * V(num(P_s[0], sub), num(P_s[1], sub))
                    worst = max(worst, mp.norm(ps - P_m) / sc)
            if fname == "ystrict_proof.py":
                LL, LR = L.children(); RL, RR = R.children()
                for nm, gnode in (("gLam", LL), ("gLmb", LR), ("gRam", RL), ("gRmb", RR)):
                    P_s = g["PTS"][nm]
                    ps = nd.Sa + sc * V(num(P_s[0], sub), num(P_s[1], sub))
                    worst = max(worst, mp.norm(ps - gnode.zY()) / sc)
    rep(worst < mp.mpf(10)**-25, f"{fname}: normalised (s, q) objects HP, HL, HR{' and grandchild contacts' if 'strict' in fname else ''} = real node objects, max dev {mp.nstr(worst, 3)}")

log("== 2d. eps-family scripts: objects in (t, e) at e = tau^(-2k), scaled by lam^k, vs model, k = 0..8")
def eps_cmp(label, pairs_fn, g, kmax=8):
    worst = 0
    t_, e_ = g["t"], g["e"]
    for k in range(kmax + 1):
        sub = {t_: sp.Float(str(TAU), 60), e_: sp.Float(str(TAU**(-2 * k)), 60)}
        for P_s, P_m in pairs_fn(k):
            ps = LAM**k * V(num(P_s[0], sub), num(P_s[1], sub))
            worst = max(worst, mp.norm(ps - P_m) / LAM**k)
    rep(worst < mp.mpf(10)**-25, f"{label}: max dev {mp.nstr(worst, 3)}")

g = run_prefix("topwall_beta3.py", "NSUB = 4")
def tw_pairs(k):
    n = -1 - k; W = wall_root(n); hx = W.hexW()
    zab, ca, zam, cm, zmb, cb = hx
    out = [(g["zab"], zab), (g["ca"], ca), (g["cb"], cb), (g["zam"], zam), (g["zmb"], zmb),
           ((g["wa"], 0), V(W.wa, 0)), ((g["wb"], 0), V(W.wb, 0))]
    # seam points: those of [n, n+1] and of [n+1, n+2]
    return out
eps_cmp("topwall_beta3: root wall hexagon of [n, n+1], touches", tw_pairs, g)
# seam points used by topwall: Farey points of [n, n+1] (depth 5) and of [n+1, n+2]
worst = 0
t_, e_ = g["t"], g["e"]
for k in (0, 1, 2, 5):
    sub = {t_: sp.Float(str(TAU), 60), e_: sp.Float(str(TAU**(-2 * k)), 60)}
    P = g["seam_pts"](k >= 1)
    real = [nd.Sa for nd in tree(unit_root(-1 - k), 5)] + [unit_root(-1 - k).Sb]
    if k >= 1: real += [nd.Sa for nd in tree(unit_root(-k), 5)] + [unit_root(-k).Sb]
    for p in P:
        ps = LAM**k * V(num(p[0], sub), num(p[1], sub))
        d = min(mp.norm(ps - q) for q in real)
        worst = max(worst, d / LAM**k)
rep(worst < mp.mpf(10)**-25, f"topwall_beta3: every seam point used is a real seam point of [n,n+1] or [n+1,n+2], max dev {mp.nstr(worst, 3)}")

for fname, end in (("alpha_proof.py", "for case, name in"), ("yside2_parts.py", "for case, name in ((1")):
    g = run_prefix(fname, end)
    def oct_pairs(k):
        nd = unit_root(-1 - k); O = nd.octY()
        names = ["Sa", "A", "ca", "Z", "cb", "B", "Sb", "Ap"]
        return [(g["OCT"][nm], O[i]) for i, nm in enumerate(names)]
    eps_cmp(f"{fname}: Y octagon of the unit interval [n, n+1], n = -1-k", oct_pairs, g)
    if fname == "alpha_proof.py":
        def wc_pairs(k):
            out = []
            for i in (-1, 0, 1):
                n = -1 - k + i
                if n > -1: continue
                W = wall_root(n); hx = W.hexW()
                wc = g["wall_cont"](i)
                out += [(wc["z"], hx[0]), (wc["ca"], hx[1]), (wc["cb"], hx[5]), (wc["O"], V(W.wa, 0)), (wc["E"], V(W.wb, 0))]
            return out
        eps_cmp("alpha_proof.py: wall containers of [m-1,m], [m,m+1] (touches, z, apexes)", wc_pairs, g)

g = run_prefix("alphaP_proof.py", "for case, name in")
def ap_pairs(k):
    n = -1 - k; nd = unit_root(n); W = wall_root(n, left=True); hx = W.hexW()
    out = [(g["zP"], nd.zP())]
    W0, zw, Dv = g["lw"](0)
    out += [(zw, V(hx[0][1], hx[0][0]))]
    return out
eps_cmp("alphaP_proof.py: z^P of I_m and left-wall z of [m, m+1] (swapped)", ap_pairs, g)

g = run_prefix("crosscontacts.py", 'log("=== top wall vs seam-Y, n = m, m <= -2')
g2src = prefix("crosscontacts.py", "cc = t * (t + 1)", "sideP = lambda")
exec(g2src, g)
def cc_pairs(k):
    n = -1 - k; nd = unit_root(n); L, R = nd.children()
    out = [(a, b) for a, b in zip(g["YP"], nd.octY())] + [(a, b) for a, b in zip(g["YL"], L.octY())] + [(a, b) for a, b in zip(g["YR"], R.octY())]
    W = wall_root(n); WL, WR = W.children()
    for (cs, wn) in ((g["WL"], WL), (g["WR"], WR)):
        hx = wn.hexW()
        out += [(cs[4], hx[0]), (cs[3], hx[5]), (cs[5], hx[1]), (cs[0], V(wn.wa, 0)), (cs[1], V(wn.wb, 0))]
    out += [(g["zP"], nd.zP())]
    LW = wall_root(n, left=True); LWL, LWR = LW.children()
    for (cs, wn) in ((g["LWL"], LWL), (g["LWR"], LWR)):
        hx = wn.hexW()
        out += [(cs[4], V(hx[0][1], hx[0][0])), (cs[0], V(0, wn.wa))]
    return out
eps_cmp("crosscontacts.py: Y root/child octagons, wall child containers, z^P, left-wall child containers", cc_pairs, g)

g = run_prefix("yunit_contacts.py", "C = Cert(maxdepth=14)")
worst = 0
for k in range(0, 9):
    nd = unit_root(-1 - k); sc = nd.dX + nd.dY; qn = nd.dY / sc
    sub = {g["s"]: sp.Float(str(qn / num(g["q0"], {g["t"]: TAU})), 60), g["t"]: sp.Float(str(TAU), 60)}
    hx = nd.hexY()
    for i in (0, 2, 4):
        p = g["hx"][i]
        ps = nd.Sa + sc * V(num(p[0], sub), num(p[1], sub))
        worst = max(worst, mp.norm(ps - hx[i]) / sc)
rep(worst < mp.mpf(10)**-25, f"yunit_contacts.py: root contacts at q = q_n (s = q_n/q_0) = model, k = 0..8, max dev {mp.nstr(worst, 3)}")
log(f"RESULT: {'ALL OK' if not BAD else str(len(BAD)) + ' FAILED'}")
