import json, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
rows = []
for f in ["lines/L5/corner_all.json", "lines/L5/corner_4800.json", "lines/L5/corner_pinch2400.json"]:
    rows += json.load(open(f))
tau = 1.7148059167339909; x0 = 1 / (2 * tau)
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
cols = {600: "#9aa", 1200: "#48a", 2400: "#c63", 4800: "#222"}
for W, c in cols.items():
    r = sorted([r for r in rows if r['W'] == W and abs(r['x0'] - 0.2915) < 0.003], key=lambda r: r['H'])
    if not r: continue
    rho = np.array([(q['H'] + 1) / (W + 1) for q in r])
    ax[0].plot(rho, [q['XL'] / (W + 1) for q in r], "o", c=c, ms=4, label=f"W={W}")
    ax[0].plot(rho, [q['YT'] / (W + 1) for q in r], "s", c=c, ms=4, mfc="none")
    ax[1].plot(rho, [q['x0'] for q in r], "o-", c=c, ms=4, label=f"W={W}")
rr = np.linspace(1, (tau ** 2 + 2 * tau - 1) / (tau ** 2 + 1), 50)
ax[0].plot(rr, x0 * (1 + rr) / 2 + (rr - 1) / (8 * x0), "k-", lw=0.8, label="law, x0 = 1/(2 tau)")
ax[0].plot(rr, x0 * (1 + rr) / 2 - (rr - 1) / (8 * x0), "k--", lw=0.8)
ax[0].axhline(0.5, c="gray", lw=0.5); ax[0].set_xlabel("rho = H1/W1"); ax[0].set_ylabel("xiL (o), etaT (s)")
ax[0].legend(fontsize=8); ax[0].set_title("pillar corner vs the linear law")
ax[1].axhline(x0, c="k", lw=0.8, label="model 1/(2 tau)"); ax[1].axhspan(0.29160 - 8e-5, 0.29160 + 8e-5, color="y", alpha=0.3, label="squares LSQ")
ax[1].set_xlabel("rho"); ax[1].set_ylabel("x0 = (XL+YT)/(W1+H1)"); ax[1].legend(fontsize=8); ax[1].set_title("x0 is rho-independent")
plt.tight_layout(); plt.savefig("lines/L5/fig_law.png", dpi=80)
