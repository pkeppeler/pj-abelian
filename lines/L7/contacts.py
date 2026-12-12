"""L7 data checks of the contact hypotheses (H2 a-d), from exact integer fits and from the legacy Ford fits.

Inputs (read only):
  * L3c exact fits of P_n = (2,1,-n), Y_n = (1,2,-n) for 19 band-regime identities W = 150..7200
    (git show origin/claude/line-L3c-corner:lines/L3c/measure.json). Convention there:
    U = a/2 X^2 - n X Y + b/2 Y^2 + p X + q Y + r0 in cell units, X = column + 1, Y = row + 1, L = W + 1.
  * legacy/agentA/ford8_4800.json, legacy/agentA/ford_all_7200.json: fitted Ford pieces (continuum units,
    piece = 1/2 x.A.x + g.x + r), S = critical point of P - Y.
Output: printed tables + lines/L7/contacts.json.
"""
import json, os, subprocess, sys
from fractions import Fraction as Fr
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.join(HERE, "..", "..")
out = {}


def crit_value(A, g, r):
    z = np.linalg.solve(A, -g); return r + 0.5 * g @ z, z


# ---------------------------------------------------------------- integer levels (exact fits)
raw = subprocess.run(["git", "-C", REPO, "show", "origin/claude/line-L3c-corner:lines/L3c/measure.json"],
                     capture_output=True, text=True).stdout
M = json.loads(raw)


def piece(rawfit, n, side):
    a, b = (2.0, 1.0) if side == "P" else (1.0, 2.0)
    return np.array([[a, -n], [-n, b]], float), np.array([rawfit["p"], rawfit["q"]]), rawfit["r0"]


print("Integer levels: gaps in cell^2 units (continuum gap = value / L^2). Lattice-exact contacts give multiples of 1/8.")
print(f"{'W':>5} {'n':>2} | {'P_n/Y_n':>9} {'P_n/P_n+1':>10} {'Y_n/Y_n+1':>10} | {'wall P':>9} {'wall Y':>9} | ctrl {'P_n/P_n+2':>10} {'Y_n/Y_n+2':>10}")
rows = []
for W, levels in M.items():
    W = int(W); L = W + 1
    pcs = {(r["n"], s): piece(r["raw"][i], r["n"], s) for r in levels for i, s in enumerate(("P", "Y"))}
    nmax = max(r["n"] for r in levels)
    for n in range(nmax + 1):
        rec = dict(W=W, n=n)
        P, Y = pcs[(n, "P")], pcs[(n, "Y")]
        rec["PY"] = crit_value(P[0] - Y[0], P[1] - Y[1], P[2] - Y[2])[0]
        for s in ("P", "Y"):
            if (n + 1, s) in pcs:
                A, B = pcs[(n, s)], pcs[(n + 1, s)]
                rec[s + "+1"] = crit_value(A[0] - B[0], A[1] - B[1], A[2] - B[2])[0]
            if (n + 2, s) in pcs:
                A, B = pcs[(n, s)], pcs[(n + 2, s)]
                rec[s + "+2"] = crit_value(A[0] - B[0], A[1] - B[1], A[2] - B[2])[0]
        lv = levels[n]
        rec["wallP"], rec["wallY"] = lv["wallP"] * L * L, lv["wallY"] * L * L
        rec["cells"] = lv["cells"]
        rows.append(rec)
        f = lambda k: f"{rec[k]:+10.3f}" if k in rec else " " * 10
        if W in (600, 1200, 2400, 4800, 7200) and n <= 4:
            print(f"{W:5d} {n:2d} | {rec['PY']:+9.3f} {f('P+1')} {f('Y+1')} | {rec['wallP']:+9.3f} {rec['wallY']:+9.3f} | {f('P+2')} {f('Y+2')}")
out["integer_levels"] = rows

# summary: fraction lattice-exact (|value - k/8| < 1e-6 with |value| <= 1/4) and max value / L (continuum gap * L)
print("\nSummary over all 19 widths, levels n = 0..4 (patch cells >= 50 on both pieces):")
summ = {}
for key in ("PY", "P+1", "Y+1", "wallP", "wallY", "P+2", "Y+2"):
    vals = [(r[key], r["W"] + 1) for r in rows if key in r and r["n"] <= 4 and min(r["cells"]) >= 50]
    v = np.array([x for x, _ in vals]); Ls = np.array([l for _, l in vals])
    small = np.abs(v) <= 0.25 + 1e-9
    scaled = np.abs(v) / Ls            # continuum gap times L
    summ[key] = dict(n=len(v), lattice_exact=float(small.mean()), max_gap_times_L=float(scaled.max()),
                     median_gap_times_L=float(np.median(scaled)), min_abs_cells2=float(np.abs(v).min()),
                     max_abs_continuum=float((np.abs(v) / Ls**2).max()), sign=f"{(v > 0.25).sum()} pos / {(v < -0.25).sum()} neg")
    s = summ[key]
    print(f"  {key:6s}: n={s['n']:3d}  |gap|<=1/4 cell^2: {100*s['lattice_exact']:5.1f}%   max |gap|*L (continuum) = {s['max_gap_times_L']:.3f}"
          f"   median {s['median_gap_times_L']:.4f}   max continuum |gap| {s['max_abs_continuum']:.1e}   signs {s['sign']}")
out["integer_summary"] = summ
print("  controls (non-tangent pairs) in continuum units, by W (they converge to nonzero limits):")
for n in range(3):
    for key in ("P+2", "Y+2"):
        vals = [(r["W"], r[key] / (r["W"] + 1)**2) for r in rows if r["n"] == n and key in r and r["W"] >= 1200]
        print(f"    n={n} {key}: " + "  ".join(f"{W}:{v:.5f}" for W, v in vals))

# ---------------------------------------------------------------- Ford levels (legacy fits)
def load_ford(path):
    R = json.load(open(path)); pc = {}
    for x in R:
        tq = Fr(x["p"], x["q"]); q = x["q"]; c = float(tq)
        pc[tq] = dict(P=(np.array([[1 + 1 / q**2, c], [c, 1.]]), np.array(x["P"]["g"]), x["P"]["r"]),
                      Y=(np.array([[1., c], [c, 1 + 1 / q**2]]), np.array(x["Y"]["g"]), x["Y"]["r"]),
                      S=np.array(x["S"]), q=q, cells=min(x["cells"]), PYgap=x["gap"])
    return pc


ford = {W: load_ford(os.path.join(REPO, "legacy", "agentA", f)) for W, f in ((4800, "ford8_4800.json"), (7200, "ford_all_7200.json"))}
print("\nFord pieces: P/Y gap at the same c (Ford formula), Farey-neighbour gaps vs non-neighbour gaps (continuum units)")
fres = {}
for W, pc in ford.items():
    big = {t: v for t, v in pc.items() if v["cells"] >= 300}
    py = np.array([abs(v["PYgap"]) for v in big.values()])
    nb, non, zero_pairs = [], [], []
    ts = sorted(big)
    for i, a in enumerate(ts):
        for b in ts[i + 1:]:
            det = b.numerator * a.denominator - a.numerator * b.denominator
            scale = float(b - a) * np.sum((big[b]["S"] - big[a]["S"])**2)   # natural size of q_a - q_b near the seam
            for side in ("P", "Y"):
                A, B = big[a][side], big[b][side]
                g, z = crit_value(A[0] - B[0], A[1] - B[1], A[2] - B[2])
                rec = (str(a), str(b), side, g, g / scale)
                (nb if det == 1 else non).append(rec)
                if det == 1 and b == 0: zero_pairs.append(rec)
    nbv = np.abs([r[3] for r in nb]); nov = np.abs([r[3] for r in non])
    nbs = np.abs([r[4] for r in nb]); nos = np.abs([r[4] for r in non])
    nb_nz = [r for r in nb if r[1] != "0"]
    nbz = np.abs([r[4] for r in nb_nz])
    nbL = nbv * (W + 1); noL = nov * (W + 1)
    print(f"  W={W}: |gap|*L  neighbours: median {np.median(nbL):.4f} max {nbL.max():.3f}   non-neighbours: median {np.median(noL):.2f} 5th pct {np.percentile(noL,5):.3f}"
          f"   P/Y same c: max {(py*(W+1)).max():.3f}")
    fres[W] = dict(points=len(big), nb_gapL_max=float(nbL.max()), non_gapL_median=float(np.median(noL)), non_gapL_5pct=float(np.percentile(noL, 5)), PY_gap_median=float(np.median(py)), PY_gap_max=float(py.max()),
                   nb_pairs=len(nb), nb_gap_median=float(np.median(nbv)), nb_gap_max=float(nbv.max()),
                   nb_scaled_median=float(np.median(nbs)), nb_scaled_max_excl_c0=float(nbz.max()),
                   non_pairs=len(non), non_gap_median=float(np.median(nov)), non_scaled_median=float(np.median(nos)),
                   non_scaled_10pct=float(np.percentile(nos, 10)),
                   c0_P_pairs={f"[{r[0]},{r[1]}]": (r[3], r[4]) for r in zero_pairs if r[2] == "P"},
                   c0_Y_pairs={f"[{r[0]},{r[1]}]": (r[3], r[4]) for r in zero_pairs if r[2] == "Y"})
    f = fres[W]
    print(f"  W={W}: {f['points']} Ford points (>=300 cells). P/Y gap median {f['PY_gap_median']:.1e}, max {f['PY_gap_max']:.1e}")
    print(f"     Farey neighbours ({f['nb_pairs']} side-pairs): |gap| median {f['nb_gap_median']:.1e}, max {f['nb_gap_max']:.1e};"
          f" scaled median {f['nb_scaled_median']:.1e}, max (pairs not ending at 0) {f['nb_scaled_max_excl_c0']:.1e}")
    print(f"     non-neighbours ({f['non_pairs']}): |gap| median {f['non_gap_median']:.1e}; scaled median {f['non_scaled_median']:.1e}, 10th pct {f['non_scaled_10pct']:.1e}")
    print("     pairs [a, 0], P side (gap, scaled):", {k: (f"{v[0]:+.1e}", f"{v[1]:+.2f}") for k, v in f["c0_P_pairs"].items()})
    print("     pairs [a, 0], Y side (gap, scaled):", {k: (f"{v[0]:+.1e}", f"{v[1]:+.2f}") for k, v in f["c0_Y_pairs"].items()})
out["ford"] = {str(k): v for k, v in fres.items()}

# ---------------------------------------------------------------- localisation: m_ab between S(a) and S(b)
print("\nLocalisation (H3b): m_ab := J(w_a - w_b)/D from the fitted q_c, normalised position theta = (m - S_a)/(S_b - S_a)")
from_model = lambda r, tau=1.714805916733986: (tau / (tau + r), 1 / (1 + r * tau))
loc = {}
for W, pc in ford.items():
    big = {t: v for t, v in pc.items() if v["cells"] >= 300}
    def qc(t):
        v = big[t]; A, g, r = v["P"]; S = v["S"]; k = v["q"]; c = float(t)
        Hc = np.array([[1, c], [c, 1.]])
        grad = A @ S + g                      # = grad q_c(S) since P - q_c vanishes to 1st order at S
        w = grad - Hc @ S
        return w
    ts = sorted(big); rs = []
    for i, a in enumerate(ts):
        for b in ts[i + 1:]:
            if b.numerator * a.denominator - a.numerator * b.denominator != 1: continue
            D = float(b - a); m = (np.array([[0, 1], [1, 0]]) @ (qc(a) - qc(b))) / D
            Sa, Sb = big[a]["S"], big[b]["S"]
            X = lambda s: (s[0] + s[1], s[0] - s[1])
            mX, mY = X(m); XaS, YaS = X(Sa); XbS, YbS = X(Sb)
            thX = (mX - XaS) / (XbS - XaS); thY = (mY - YaS) / (YbS - YaS)
            r = big[b]["q"] / big[a]["q"]; mX0, mY0 = from_model(r)
            rs.append((str(a), str(b), r, thX, thY, mX0, mY0, abs(XbS - XaS), abs(YbS - YaS)))
    th = np.array([[x[3], x[4]] for x in rs])
    good = np.array([x[7] > 0.01 for x in rs])       # intervals where Delta X resolves well
    goodY = np.array([x[8] > 0.01 for x in rs])
    inside = ((th[:, 0] > 0) & (th[:, 0] < 1))
    print(f"  W={W}: {len(rs)} neighbour intervals; theta_X in (0,1): {inside.sum()}/{len(rs)};"
          f" on intervals with |dX| > 0.01 ({good.sum()}): theta_X - model rms {np.sqrt(np.mean((th[good,0] - np.array([x[5] for x in rs])[good])**2)):.3f}"
          f"; theta_Y - model rms ({goodY.sum()} with |dY|>0.01) {np.sqrt(np.mean((th[goodY,1] - np.array([x[6] for x in rs])[goodY])**2)):.3f}")
    for x in rs:
        if x[7] > 0.05: print(f"     [{x[0]},{x[1]}] r={x[2]:.3g}: theta_X {x[3]:.4f} (model {x[5]:.4f})  theta_Y {x[4]:.4f} (model {x[6]:.4f})  |dX| {x[7]:.3f} |dY| {x[8]:.3f}")
    loc[W] = rs
out["localisation"] = {str(k): v for k, v in loc.items()}
json.dump(out, open(os.path.join(HERE, "contacts.json"), "w"), indent=1, default=float)
