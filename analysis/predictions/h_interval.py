"""Interval of h consistent with the predicted large-width caps under L1's offset band.

A cap c at width W is predicted as the integer(s) in h(W+1) + [-0.12, 0.93]. So an observed cap allows
h in [(c - 0.93)/(W+1), (c + 0.12)/(W+1)]. Intersect over the predicted widths. W = 13200 is left out: its
prediction missed by one row, i.e. the band was too narrow there (see README).
Caps are the verified ones listed in the README (L1, L14, L16)."""
import math
caps = {10800: 7360, 14400: 9813, 16800: 11449, 19200: 13084, 24000: 16355, 28800: 19625, 33600: 22896}
h_cubic = 1.3627941399 / 2
def interval(ws):
    return (max((caps[w] - 0.93) / (w + 1) for w in ws), min((caps[w] + 0.12) / (w + 1) for w in ws))
for label, ws in [("up to 24000", [w for w in caps if w <= 24000]), ("plus 28800", [w for w in caps if w <= 28800]),
                  ("plus 33600", list(caps))]:
    lo, hi = interval(ws)
    print(f"{label:12s} h in [{lo:.7f}, {hi:.7f}], width {hi - lo:.2e}, contains cubic h {h_cubic:.7f}: {lo <= h_cubic <= hi}")
for w in (28800, 33600):
    for name, h in (("cubic", h_cubic), ("old fit", 0.681425)):
        x = h * (w + 1)
        print(w, name, "predicts", [n for n in range(math.ceil(x - 0.12), math.floor(x + 0.93) + 1)], "observed", caps[w])
