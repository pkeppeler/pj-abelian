"""Diagnostic figure: cap residual from the OLS line, and beta vs 1/W (one series per panel)."""
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from fits import load, series
rows = load()
INK, MUTED, ACC, GRID = '#1f2328', '#6e7781', '#2a6fdb', '#d8dee4'
fig, ax = plt.subplots(1, 2, figsize=(11, 4.2), dpi=110)
Ws, X, N = series(rows, 'cap'); k = Ws >= 840
c = np.polyfit(X[k], N[k], 1)
ax[0].axhspan(-0.5, 0.5, color=GRID, alpha=0.5, lw=0)
ax[0].scatter(Ws, N - np.polyval(c, X), s=22, color=ACC, zorder=3)
ax[0].axhline(0, color=MUTED, lw=1)
ax[0].set_xscale('log'); ax[0].set_xlabel('W'); ax[0].set_ylabel('cap - (%.6f W + %.3f)  [cells]' % tuple(c))
ax[0].set_title('Cap residual (band = rounding width)', color=INK, fontsize=11)
Wb, Xb, B = series(rows, 'beta'); kb = Wb >= 840
ax[1].scatter(1 / Wb, B / Xb, s=22, color=ACC, zorder=3)
cb = np.polyfit(Xb[kb], B[kb], 1); xx = np.linspace(0, 1 / 840, 50)
ax[1].plot(xx, cb[0] + cb[1] * xx, color=MUTED, lw=1.5)
ax[1].axhline(0.188939, color=INK, lw=1, ls='--'); ax[1].text(2e-5, 0.188939 + 4e-5, 'baseline 0.188939', fontsize=8, color=INK)
ax[1].set_xlim(0, 1 / 800); ax[1].set_ylim(0.1870, 0.1896)
ax[1].set_xlabel('1/W'); ax[1].set_ylabel('beta (crease / exact contact)')
ax[1].set_title('beta vs 1/W, linear fit W >= 840', color=INK, fontsize=11)
for a in ax:
    a.grid(color=GRID, lw=0.6); [s.set_color(GRID) for s in a.spines.values()]; a.tick_params(colors=MUTED)
plt.tight_layout(); plt.savefig('fits.png')
