"""Task 3: test the baseline interval-shape assumptions against measured seam data.
Input: list of seam points with c=p/q, S, v (=grad u at S), u (=u(S)).
Per Farey interval [a,b] (a<b, both measured): mean m of S over [a,b] (from linear parts of q_c),
Cov(S_xi,S_eta) (from constants of q_c), normalised means thX, thY of X=xi+eta, Y=xi-eta,
implied tau_X, tau_Y; exact Farey law residuals; mediant split sigma vs baseline sigma(r)."""
import sys, json, numpy as np
from fractions import Fraction as Fr
import baseline as B
def Hc(c): return np.array([[1, c], [c, 1.]])
def load(path):
    d = {}
    J = json.load(open(path))
    if isinstance(J, dict): J = J["rows"]
    for x in J:
        if isinstance(x, dict): t = Fr(x["p"], x["q"]); S, v, u = map(np.array, (x["S"], x["v"], x["u"]))
        else: t = Fr(x[0]).limit_denominator(20); S, v, u = map(np.array, x[1:4])
        c = float(t); w = v - Hc(c)@S; rho = u - v@S + 0.5*S@Hc(c)@S
        d[t] = dict(S=S, w=w, rho=float(rho))
    return d
def interval(d, a, b):
    A, Bb = d[a], d[b]; D = float(b - a)
    m = np.array([-(Bb["w"]-A["w"])[1], -(Bb["w"]-A["w"])[0]])/D     # mean of S on [a,b]
    C = (Bb["rho"]-A["rho"])/D - m[0]*m[1]                            # Cov(S_xi,S_eta)
    return m, C
def X(s): return s[0]+s[1]
def Y(s): return s[0]-s[1]
def neighbours(ts):
    return [(a, b) for a in ts for b in ts if a < b and b.numerator*a.denominator - a.numerator*b.denominator == 1]
def run(d, label, out=None):
    ts = sorted(d); rows = []
    for a, b in neighbours(ts):
        ka, kb = a.denominator, b.denominator; r = kb/ka
        m, C = interval(d, a, b); Sa, Sb = d[a]["S"], d[b]["S"]; dS = Sb - Sa
        dX, dY = X(dS), Y(dS)
        thX = (X(m)-X(Sa))/dX; thY = (Y(m)-Y(Sa))/dY
        tX = B.t_from_theta(r, thX, 1); tY = B.t_from_theta(r, thY, -1)
        # exact Farey law per coordinate, normalised residual
        law = []
        for j in (0, 1):
            lhs = kb**2*(m[j]-Sa[j])**2 - ka**2*(m[j]-Sb[j])**2; rhs = 2*ka*kb*C
            law.append((lhs-rhs)/(kb**2*(m[j]-Sa[j])**2 + ka**2*(m[j]-Sb[j])**2))
        # baseline: Cov = (VarX - VarY)/4 with VarX = vX dX^2, VarY = vY dY^2 at tau
        Cmod = (B.var(r, 1)*dX**2 - B.var(r, -1)*dY**2)/4
        # implied separated variances (law per X and per Y): 2 Var X = f(X)/(ka kb), 2 VarY = -f(Y)/(ka kb)
        fX = kb**2*(X(m)-X(Sa))**2 - ka**2*(X(m)-X(Sb))**2; fY = kb**2*(Y(m)-Y(Sa))**2 - ka**2*(Y(m)-Y(Sb))**2
        mu = Fr(a.numerator+b.numerator, ka+kb)
        sig = None
        if mu in d:
            Sm = d[mu]["S"]; sig = ((X(Sm)-X(Sa))/dX, (Y(Sm)-Y(Sa))/dY)
        rows.append(dict(a=str(a), b=str(b), ka=ka, kb=kb, r=r, D=float(b-a), dX=dX, dY=dY, thX=thX, thY=thY, tX=tX, tY=tY,
                         thX_mod=B.theta(r, 1), thY_mod=B.theta(r, -1), C=C, C_mod=Cmod, law_xi=law[0], law_eta=law[1],
                         VX_sep=fX/(2*ka*kb*dX**2), VY_sep=-fY/(2*ka*kb*dY**2),
                         sigX=sig[0] if sig else None, sigY=sig[1] if sig else None,
                         sigX_mod=B.sigma(r, 1), sigY_mod=B.sigma(r, -1)))
    print(f"\n=== {label}: {len(ts)} seam points, {len(rows)} Farey intervals; baseline tau = {B.TAU:.10f}")
    print("  interval      ka kb   dX       dY     thX(meas/mod)    thY(meas/mod)    tauX    tauY  | lawres xi/eta | sigX meas/mod   sigY meas/mod")
    for x in sorted(rows, key=lambda x: (x["ka"]*x["kb"], x["a"])):
        s = (f"{x['sigX']:.4f}/{x['sigX_mod']:.4f}  {x['sigY']:.4f}/{x['sigY_mod']:.4f}" if x["sigX"] is not None else "-")
        print(f"  [{x['a']:>6},{x['b']:>6}] {x['ka']:2d} {x['kb']:2d} {x['dX']:+.4f} {x['dY']:+.4f}  {x['thX']:.4f}/{x['thX_mod']:.4f}  {x['thY']:.4f}/{x['thY_mod']:.4f}  {x['tX']:6.3f} {x['tY']:6.3f} | {x['law_xi']:+.1e} {x['law_eta']:+.1e} | {s}")
    if out: json.dump(rows, open(out, "w"), indent=1)
    return rows
if __name__ == "__main__":
    run(load(sys.argv[1]), sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
