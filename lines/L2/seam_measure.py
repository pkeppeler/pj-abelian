"""Measure seam points S(p/q) from exact Ford-piece fits (P: (1+1/q^2, 1, p/q), Y: (1, 1+1/q^2, p/q)).
Usage: seam_measure.py W Qmax cmin out.json"""
import sys, json, time, numpy as np
from fractions import Fraction as Fr
from pieces import Field, piece
W, Qmax, cmin, out = int(sys.argv[1]), int(sys.argv[2]), Fr(sys.argv[3]), sys.argv[4]
Qmin = int(sys.argv[5]) if len(sys.argv) > 5 else 1
U = np.load(f"/tmp/claude-0/s/044447033645/scratchpad/big/U{W}.npy"); L = W + 1
F = Field(U, L)
def Hc(c): return np.array([[1, c], [c, 1.]])
fracs = sorted({Fr(p, q) for q in range(Qmin, Qmax+1) for p in range(int(np.floor(float(cmin)*q)), 1)
                if Fr(p, q) >= cmin and Fr(p, q).denominator == q}, key=lambda f: (f.denominator, -f))
rows = []; t0 = time.time()
for c in fracs:
    q = c.denominator; pinv = pow(c.numerator % q, -1, q) if q > 1 else 0
    try:
        Pq = piece(F, (1+Fr(1, q*q), 1, c), q, pinv)
        Yq = piece(F, (1, 1+Fr(1, q*q), c), q, (pinv,))
    except np.linalg.LinAlgError:
        print(f"  {str(c):>7}: degenerate piece", flush=True); continue
    if not (Pq and Pq.get("ok") and Yq and Yq.get("ok")):
        print(f"  {str(c):>7}: missing P={None if not Pq else Pq.get('ok')} Y={None if not Yq else Yq.get('ok')}", flush=True); continue
    A = Pq["A"] - Yq["A"]; g = Pq["g"] - Yq["g"]; S = np.linalg.solve(A, -g)
    gap = 0.5*S@A@S + g@S + Pq["r"] - Yq["r"]
    v = Pq["A"]@S + Pq["g"]; u0 = 0.5*S@Pq["A"]@S + Pq["g"]@S + Pq["r"]
    cf = float(c); w = v - Hc(cf)@S; rho = u0 - v@S + 0.5*S@Hc(cf)@S
    rows.append(dict(c=cf, p=c.numerator, q=q, S=S.tolist(), v=v.tolist(), u=u0, w=w.tolist(), rho=rho, gap=gap, gapL2=gap*L*L,
                     cells=[Pq["cells"], Yq["cells"]], ncomp=[Pq["ncomp"], Yq["ncomp"]], bboxP=Pq["bbox"], bboxY=Yq["bbox"],
                     P=dict(g=Pq["g"].tolist(), r=Pq["r"]), Y=dict(g=Yq["g"].tolist(), r=Yq["r"])))
    json.dump(dict(W=W, L=L, rows=rows), open(out, "w"), indent=0)
    print(f"  {str(c):>7}: S ({S[0]:.6f}, {S[1]:.6f}) gap*L^2 {gap*L*L:+.2f} cells {Pq['cells']}/{Yq['cells']}  [{time.time()-t0:.0f}s]", flush=True)
json.dump(dict(W=W, L=L, rows=rows), open(out, "w"), indent=0)
