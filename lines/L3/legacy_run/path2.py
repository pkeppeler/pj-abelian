import sys; sys.path.insert(0, "/home/user/pj-abelian/lines/L3/legacy_run")
import numpy as np
from path import step
def classify(t1, pattern, depth=40):
    r, t = 1.0, t1; ts = []
    for d in range(depth):
        side = pattern[d % len(pattern)]
        try: ok, r, t, z = step(r, t, side)
        except Exception: ok = False
        if ok: ts.append(t)
        if not ok or t > 4 or t < 1.3:
            if ok and t > 4: return +1, d, ts
            if ok and t < 1.3: return -1, d, ts
            return (+1 if len(ts) >= 2 and ts[-1] > ts[-2] else -1), d, ts
    return 0, depth, ts
for pattern in sys.argv[1].split(","):
    lo, hi = 1.70, 1.72
    assert classify(lo, pattern)[0] == -1 and classify(hi, pattern)[0] == +1, (classify(lo, pattern), classify(hi, pattern))
    for it in range(60):
        mid = 0.5*(lo+hi); c = classify(mid, pattern)[0]
        if c == -1: lo = mid
        elif c == +1: hi = mid
        else: break
    c, d, ts = classify(0.5*(lo+hi), pattern)
    print(f"path {pattern:5s}: T(1) = {0.5*(lo+hi):.13f}  bounded for {d} levels; t along path: " + " ".join(f"{x:.5f}" for x in ts[:12]), flush=True)
