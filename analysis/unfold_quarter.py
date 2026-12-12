import sys, lzma, numpy as np
src, W, H, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
assert W % 2 == 0 and H % 2 == 0
Wq, Hq = W // 2, H // 2
b = np.frombuffer(lzma.open(src, "rb").read(), np.uint8)
q = np.stack([b & 3, (b >> 2) & 3, (b >> 4) & 3, b >> 6], 1).ravel()[:Wq * Hq].reshape(Hq, Wq)
print("quarter last row all 2:", bool((q[-1] == 2).all()), " first row all 2:", bool((q[0] == 2).all()))
full = np.empty((H, W), np.uint8)
full[:Hq, :Wq] = q; full[:Hq, Wq:] = q[:, ::-1]; full[Hq:] = full[:Hq][::-1]
full.tofile(out)
rows2 = np.all(full == 2, axis=1); cy = H // 2
i = cy
while i >= 0 and rows2[i]: i -= 1
print("cap rows (rows above central band of 2s):", i + 1)
