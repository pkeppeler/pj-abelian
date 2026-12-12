"""Centre-column statistics of a continuum solution u (interior array, grid h = 1/N, xi = 1/2 at i0 = N/2 - 1).
h: median of eta + sqrt(2 v) over the P0 stretch (v_etaeta ~ 1); beta: intersection of linear fits of v_eta on
the Y0 (v_etaeta ~ 2) and P0 stretches.  Also checks h^2 + beta^2 against 1/2 and v(1/2, 0) = 1/4."""
import numpy as np, sys, glob, re, json


def stats(u, N):
    i0 = N // 2 - 1
    xb = (i0 + 1) / N
    v = np.concatenate([[0.25], u[:, i0] - xb * (xb - 1)])      # include wall value v = 1/4 at eta = 0
    eta = np.arange(len(v)) / N
    vyy = np.full(len(v), np.nan); vyy[1:-1] = (v[2:] - 2 * v[1:-1] + v[:-2]) * N * N
    vy = np.full(len(v), np.nan); vy[1:-1] = (v[2:] - v[:-2]) * N / 2
    P = np.where(np.abs(vyy - 1) < 0.02)[0]
    Y = np.where(np.abs(vyy - 2) < 0.02)[0]
    k = np.where(v > 1e-12)[0].max()
    P = P[(P < k - 1)]
    h = float(np.median(eta[P] + np.sqrt(2 * v[P]))) if len(P) else np.nan
    beta = np.nan
    if len(P) > 3 and len(Y) > 3:
        pp = np.polyfit(eta[P], vy[P], 1); py = np.polyfit(eta[Y], vy[Y], 1)
        beta = float((py[1] - pp[1]) / (pp[0] - py[0]))
    return dict(h=h, beta=beta, h2b2=h * h + beta * beta, nP=len(P), nY=len(Y),
                Ymax=float(eta[Y].max()) if len(Y) else np.nan, Pmin=float(eta[P].min()) if len(P) else np.nan)


if __name__ == "__main__":
    rows = []
    for f in sorted(glob.glob("/tmp/claude-0/s/341368454067/scratchpad/h*_N*_r*_R*_gz*.npy")):
        m = re.search(r"/h(\w*?)_N(\d+)_r([\d.]+)_R(\d+)_gz(\d)(_fl[\d.e-]+)?\.npy", f)
        tag, N, r0, R, gz = m.group(1), int(m.group(2)), float(m.group(3)), int(m.group(4)), int(m.group(5))
        st = stats(np.load(f), N)
        st.update(tag=tag, N=N, r0=r0, R=R, gz=gz, inner=int(m.group(6) is not None))
        rows.append(st)
    rows.sort(key=lambda d: (d["gz"], d["inner"], -d["r0"], d["R"], d["N"], d["tag"]))
    seen = set()
    for d in rows:
        key = (d["gz"], d["inner"], d["r0"], d["R"], d["N"])
        if key in seen: continue
        seen.add(key)
        print("gz" if d["gz"] else ("inner" if d["inner"] else "outer") + " r0=%.4f" % d["r0"], "R", d["R"], "N", d["N"], "h %.5f beta %.5f h2+b2 %.5f nP %d nY %d" % (d["h"], d["beta"], d["h2b2"], d["nP"], d["nY"]))
    json.dump(rows, open("colstats.json", "w"), indent=1)
