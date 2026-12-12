"""Paint all Ford pieces (q <= Q, c in [-2,0]) plus the band/other big pieces into a label map; save for adjacency analysis."""
import sys, json, numpy as np
from fractions import Fraction as Fr
from pieces import Field, piece
W, Q = int(sys.argv[1]), int(sys.argv[2])
U = np.load(f"/tmp/claude-0/s/044447033645/scratchpad/big/U{W}.npy"); L = W+1; F = Field(U, L)
lab = np.zeros(U.shape, np.int16); names = ["none"]
fr = sorted({Fr(p, q) for q in range(1, Q+1) for p in range(-2*q, 1) if Fr(p, q).denominator == q}, key=lambda f: (f.denominator, -f))
for c in fr:
    q = c.denominator; pinv = pow(c.numerator % q, -1, q) if q > 1 else 0
    for side, Hs, pv in (("P", (1+Fr(1, q*q), 1, c), pinv), ("Y", (1, 1+Fr(1, q*q), c), (pinv,))):
        try: p = piece(F, Hs, q, pv, keep=True)
        except np.linalg.LinAlgError: continue
        if not (p and p.get("ok")): continue
        ys, xs = p["cells_yx"]; names.append(f"{side}{c}"); lab[ys, xs] = len(names)-1
np.save(f"/tmp/claude-0/s/044447033645/scratchpad/big/lab{W}.npy", lab); json.dump(names, open(f"data/labnames_W{W}.json", "w"))
print(W, len(names)-1, "pieces painted; coverage of crop", (lab > 0).mean())
