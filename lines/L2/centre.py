"""beta = S_eta(0), h = int S_xi = -w_eta(0), from exact P0 (2,1,0) / Y0 (1,2,0) fits, vs W."""
import json, numpy as np
from fractions import Fraction as Fr
from pieces import Field, piece
out = []
for W in (600, 720, 840, 1000, 1200, 1440, 1680, 2000, 2400, 2880, 4800, 7200):
    U = np.load(f"/tmp/claude-0/s/044447033645/scratchpad/big/U{W}.npy"); L = W+1; F = Field(U, L)
    P = piece(F, (2, 1, 0), 1, 0); Y = piece(F, (1, 2, 0), 1, (0,))
    A = P["A"]-Y["A"]; g = P["g"]-Y["g"]; S = np.linalg.solve(A, -g); v = P["A"]@S + P["g"]; w = v - S
    b, h = S[1], -w[1]
    out.append(dict(W=W, beta=b, h=h, Sxi=S[0], intSeta=-w[0], ratio2h=2*h, ratio_from_beta=2*np.sqrt(0.5-b*b)))
    print(f"W={W:5d} beta {b:.6f}  h {h:.6f}  h^2+b^2 {h*h+b*b:.6f}  2h {2*h:.6f}  2sqrt(1/2-b^2) {2*np.sqrt(.5-b*b):.6f}  S_xi {S[0]:.6f} intS_eta {-w[0]:.6f}", flush=True)
json.dump(out, open("data/centre_vs_W.json", "w"), indent=1)
