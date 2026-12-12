import sys, numpy as np, json, os
W = int(sys.argv[1]); out = {}
for H in map(int, sys.argv[2:]):
    f = f"big/w{W}_h{H}.raw"
    if not os.path.exists(f): continue
    a = np.fromfile(f, dtype=np.uint8).reshape(H, W); cy, cx = H//2, W//2
    v = int(a[cy, cx]); r, c = a[cy], a[:, cx]
    lo = hi = cx
    while lo > 0 and r[lo-1] == v: lo -= 1
    while hi < W-1 and r[hi+1] == v: hi += 1
    t = b = cy
    while t > 0 and c[t-1] == v: t -= 1
    while b < H-1 and c[b+1] == v: b += 1
    solid = bool((a[t:b+1, lo:hi+1] == v).all())
    kind = "band" if (v == 2 and hi-lo+1 == W) else ("pillar" if v == 2 and solid else "none")
    out[H] = dict(ratio=round(H/W, 4), kind=kind, width=hi-lo+1 if v == 2 else 0, height=b-t+1 if v == 2 else 0)
    print(H, out[H])
json.dump(out, open(f"big/center_w{W}.json", "w"))
