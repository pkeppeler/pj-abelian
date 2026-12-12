import json, numpy as np
from scipy.optimize import fsolve
Q = {k: (np.array(v["A"]), np.array(v["g"]), v["r"]) for k, v in json.load(open("big/seam_4800.json")).items()}
def crit(A1, g1, r1, A2, g2, r2):
    A = A1-A2; g = g1-g2; z = np.linalg.solve(A, -g); return 0.5*z@A@z + g@z + (r1-r2), z
def run(n):
    Ap, gp, rp = Q[f"Z+{n}"]; Am, gm, rm = Q[f"Z-{n}"]
    def eqs(x, fix):
        gP, rP, gM, rM = x[0:2], x[2], x[3:5], x[5]
        e = [crit(Ap, gP, rP, *Q[f"P{n}"])[0], crit(Ap, gP, rP, *Q[f"P{n+1}"])[0],
             crit(Am, gM, rM, *Q[f"Y{n}"])[0], crit(Am, gM, rM, *Q[f"Y{n+1}"])[0],
             crit(Ap, gP, rP, Am, gM, rM)[0], x[2] - fix]
        return e
    x0 = np.r_[gp, rp, gm, rm]
    out = []
    for d in np.linspace(-0.004, 0.004, 9):
        x = fsolve(eqs, x0, args=(rp + d,), xtol=1e-13)
        res = np.abs(eqs(x, rp + d)).max()
        gP, rP, gM, rM = x[0:2], x[2], x[3:5], x[5]
        _, S = crit(Ap, gP, rP, Am, gM, rM)
        _, V1 = crit(Ap, gP, rP, *Q[f"P{n}"]); _, V2 = crit(Ap, gP, rP, *Q[f"P{n+1}"])
        _, W1 = crit(Am, gM, rM, *Q[f"Y{n}"]); _, W2 = crit(Am, gM, rM, *Q[f"Y{n+1}"])
        uZp = lambda z: 0.5*z@Ap@z + gP@z + rP
        def ang(a, b, c):   # angle at b
            u, v = a-b, c-b; return np.degrees(np.arccos(u@v/np.linalg.norm(u)/np.linalg.norm(v)))
        out.append((d, rM - rm, res, S, ang(V1, S, V2), ang(W1, S, W2), ang(V1, V2, S), uZp(S)))
    print(f"level {n}.5 family (d = shift of Z+ constant; measured solution at d=0):")
    for d, dm, res, S, a1, a2, a3, us in out:
        print(f"  d={d:+.4f}  Z- shift {dm:+.5f}  resid {res:.0e}  seam ({S[0]:.4f},{S[1]:.4f})  u(seam) {us:+.5f}  "
              f"angle V1-S-V2 {a1:6.2f}  W1-S-W2 {a2:6.2f}  at V2 {a3:6.2f}")
for n in (0, 1):
    run(n)
