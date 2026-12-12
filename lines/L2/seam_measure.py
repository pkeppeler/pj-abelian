"""Measure seam points S(p/q) from exact Ford-piece fits (P: (1+1/q^2, 1, p/q), Y: (1, 1+1/q^2, p/q)).
Usage: seam_measure.py W Qmax cmin out.json"""
import sys, json, time, numpy as np
from fractions import Fraction as Fr
from pieces import Field, piece, pieces_topk
W, Qmax, cmin, out = int(sys.argv[1]), int(sys.argv[2]), Fr(sys.argv[3]), sys.argv[4]
Qmin = int(sys.argv[5]) if len(sys.argv) > 5 else 1
U = np.load(f"/tmp/claude-0/s/044447033645/scratchpad/big/U{W}.npy"); L = W + 1
F = Field(U, L)
def Hc(c): return np.array([[1, c], [c, 1.]])
fracs = sorted({Fr(p, q) for q in range(Qmin, Qmax+1) for p in range(int(np.floor(float(cmin)*q)), 1)
                if Fr(p, q) >= cmin and Fr(p, q).denominator == q}, key=lambda f: (f.denominator, -f))
rows = []; t0 = time.time()
def near(S, p, tol=3):   # contact point (lattice coords X = col+1, Y = row+1) within tol cells of the piece's bounding box
    Xc, Yc_ = S[0]*L - 1, S[1]*L - 1; y0, y1, x0, x1 = p["bbox"]
    return (x0 - tol <= Xc <= x1 + tol) and (y0 - tol <= Yc_ <= y1 + tol)
for c in fracs:
    q = c.denominator; pinv = pow(c.numerator % q, -1, q) if q > 1 else 0
    try:
        Ps = pieces_topk(F, (1+Fr(1, q*q), 1, c), q, pinv); Ys = pieces_topk(F, (1, 1+Fr(1, q*q), c), q, (pinv,))
    except np.linalg.LinAlgError:
        print(f"  {str(c):>7}: degenerate piece", flush=True); continue
    mc = max(100, 3*q*q + 20)
    Ps = [p for p in Ps if p['cells'] >= mc]; Ys = [p for p in Ys if p['cells'] >= mc]
    best = None; cands = []
    for Pc in Ps:
        for Yc in Ys:
            A = Pc["A"] - Yc["A"]; g = Pc["g"] - Yc["g"]; S = np.linalg.solve(A, -g)
            gp = 0.5*S@A@S + g@S + Pc["r"] - Yc["r"]
            if not (near(S, Pc) and near(S, Yc)): continue
            cands.append((abs(gp)*L*L, min(Pc["cells"], Yc["cells"]), Pc, Yc))
    exact = [t for t in cands if t[0] < 1e-3]
    if exact: t = max(exact, key=lambda t: t[1]); best = (t[0], t[2], t[3])      # exact contact between the largest sub-pieces
    elif cands: t = min(cands, key=lambda t: t[0]); best = (t[0], t[2], t[3])   # no exact contact: smallest gap
    if best is None:
        print(f"  {str(c):>7}: missing P={len(Ps)} Y={len(Ys)}", flush=True); continue
    _, Pq, Yq = best; npairs = len(Ps)*len(Ys)
    nexact = 0
    for Pc in Ps:
        for Yc in Ys:
            A = Pc["A"] - Yc["A"]; g = Pc["g"] - Yc["g"]; S_ = np.linalg.solve(A, -g)
            if abs((0.5*S_@A@S_ + g@S_ + Pc["r"] - Yc["r"])*L*L) < 1e-3 and near(S_, Pc) and near(S_, Yc): nexact += 1
    rankP = next(i for i, p in enumerate(Ps) if p is Pq); rankY = next(i for i, p in enumerate(Ys) if p is Yq)
    A = Pq["A"] - Yq["A"]; g = Pq["g"] - Yq["g"]; S = np.linalg.solve(A, -g)
    gap = 0.5*S@A@S + g@S + Pq["r"] - Yq["r"]
    v = Pq["A"]@S + Pq["g"]; u0 = 0.5*S@Pq["A"]@S + Pq["g"]@S + Pq["r"]
    cf = float(c); w = v - Hc(cf)@S; rho = u0 - v@S + 0.5*S@Hc(cf)@S
    rows.append(dict(c=cf, p=c.numerator, q=q, S=S.tolist(), v=v.tolist(), u=u0, w=w.tolist(), rho=rho, gap=gap, gapL2=gap*L*L,
                     npairs=npairs, nexact=nexact, rankP=rankP, rankY=rankY, cells=[Pq["cells"], Yq["cells"]], ncomp=[Pq["ncomp"], Yq["ncomp"]], bboxP=Pq["bbox"], bboxY=Yq["bbox"],
                     P=dict(g=Pq["g"].tolist(), r=Pq["r"]), Y=dict(g=Yq["g"].tolist(), r=Yq["r"])))
    json.dump(dict(W=W, L=L, rows=rows), open(out, "w"), indent=0)
    print(f"  {str(c):>7}: S ({S[0]:.6f}, {S[1]:.6f}) gap*L^2 {gap*L*L:+.2f} cells {Pq['cells']}/{Yq['cells']}  [{time.time()-t0:.0f}s]", flush=True)
json.dump(dict(W=W, L=L, rows=rows), open(out, "w"), indent=0)
