"""Draw docs/img/cap-ratio.png: frozen cap / W for every verified width.

Data: caps of the small widths (legacy runs, W <= 720 plateau at 41/60) and
cap = c(W) + 1 from lines/L16/switch_rows_verified.md, plus W = 19200, 24000
(lines/L14). Reference lines: the plateau 41/60 and the exact limit h.
Run: python3 analysis/readme_cap_chart.py
"""
import re, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = pathlib.Path(__file__).resolve().parents[1]
caps = {200: 137, 240: 164, 300: 205, 360: 246, 420: 287, 500: 342, 600: 410, 720: 492}
for line in (root / "lines/L16/switch_rows_verified.md").read_text().splitlines():
    m = re.match(r"\|\s*(\d+)\s*\|\s*(\d+)\s*\|[^|]*\|\s*(\d+)\s*\|\s*(\d+)\s*\|", line)
    if m:
        W, c, cap = int(m.group(1)), int(m.group(3)), int(m.group(4))
        assert cap == c + 1
        caps[W] = cap
caps[19200] = 13084
caps[24000] = 16355
h = 0.6813970699328  # (tau^2 + 2 tau - 1) / (2 (1 + tau^2))

INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
W = sorted(caps)
fig, ax = plt.subplots(figsize=(9, 4.6), dpi=200)
ax.set_xscale("log")
for y, label, dy, va in [(41 / 60, "41/60 = 0.68333, small-grid plateau", 0.00012, "bottom"),
                         (h, "exact limit h = 0.681397  (switch ratio 2h = 1.3627941)", -0.00012, "top")]:
    ax.axhline(y, color=INK2, lw=1.5, ls=(0, (6, 4)), zorder=1)
    ax.text(26000, y + dy, label, color=INK2, fontsize=9, ha="right", va=va)
ax.scatter(W, [caps[w] / w for w in W], s=30, color=INK, zorder=3, edgecolors="white", linewidths=1)
ax.set_xlim(170, 30000)
ax.set_ylim(0.6808, 0.6853)
ax.set_xticks([200, 500, 1000, 2000, 5000, 10000, 24000])
ax.set_xticklabels(["200", "500", "1000", "2000", "5000", "10000", "24000"])
ax.set_xlabel("grid width W", color=INK2)
ax.set_ylabel("frozen cap height / W", color=INK2)
ax.set_title(f"Cap / W for {len(W)} verified widths", color=INK, fontsize=12, loc="left")
ax.grid(axis="y", color=GRID, lw=0.6)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
for s in ("left", "bottom"):
    ax.spines[s].set_color(AXIS)
ax.tick_params(colors=INK2, labelsize=9)
fig.tight_layout()
out = root / "docs/img/cap-ratio.png"
fig.savefig(out, facecolor="white")
print(out, len(W), "widths")
