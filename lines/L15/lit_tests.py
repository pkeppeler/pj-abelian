"""Literature tests requested by the orchestrator (after the final report).

T1 (Dhar-Sadhu-Chandra eq. 3): for adjacent patches with different Hessians, classify rank(A_i - A_j) (0, 1, 2). For
    rank-one jumps, test whether the shared boundary is a straight lattice line parallel to the kernel of the jump.
T2 (Kalinin-Shkolnikov / CPS strings): for adjacent same-Hessian pairs (defect lines), is dbeta = beta_j - beta_i a
    primitive vector of M_A (single string) or a multiple (multi-string)? Crease cell count per unit length vs that.
T3 (CPS 2010 p.3): kink direction (perpendicular to dbeta) - is it along a primitive vector of L_A = {v : A v in Z^2}?
"""
import os, sys, collections, math
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inspect_patches import load, lps_lattice_hnf
from integer_data import MA_basis


def adjacent(Z):
    owner = Z["owner"]; pairs = collections.Counter(); pts = collections.defaultdict(list)
    for (a_, b_), off in (((owner[:, :-1], owner[:, 1:]), (0, 1)), ((owner[:-1, :], owner[1:, :]), (1, 0))):
        m = (a_ >= 0) & (b_ >= 0) & (a_ != b_)
        ys, xs = np.nonzero(m)
        for y, x, i, j in zip(ys, xs, a_[m], b_[m]):
            k = (int(min(i, j)), int(max(i, j))); pairs[k] += 1; pts[k].append((y + off[0] / 2, x + off[1] / 2))
    return pairs, pts


def coords_in(B, v):
    (u1, u2), (w1, w2) = B
    det = u1 * w2 - w1 * u2
    return ((v[0] * w2 - w1 * v[1]) / det, (u1 * v[1] - u2 * v[0]) / det)


def main():
    Ws = [int(x) for x in sys.argv[1].split(",")]
    t1 = collections.Counter(); t2 = collections.Counter(); t3 = collections.Counter(); mult = collections.Counter()
    for W in Ws:
        Z = load(W); ps = Z["patches"]
        pairs, pts = adjacent(Z)
        for (i, j), n in pairs.items():
            Ai, Aj = ps[i].A, ps[j].A
            if n < 20: continue
            P = np.array(pts[(i, j)])
            if Ai != Aj:
                da, db, dc = Ai[0] - Aj[0], Ai[1] - Aj[1], Ai[2] - Aj[2]
                det = da * db - dc * dc
                rank = 0 if (da, db, dc) == (0, 0, 0) else (1 if det == 0 else 2)
                # straightness: residual of a total-least-squares line fit to the boundary midpoints
                c = P - P.mean(0); s = np.linalg.svd(c, compute_uv=False)
                straight = s[1] / np.sqrt(len(P)) < 0.6
                t1[f"rank {rank}"] += 1; t1[f"rank {rank}, straight boundary"] += bool(straight)
                if rank == 1:
                    # Delta A = t n n^T: kernel direction (interface direction per DSC) is perpendicular to n
                    n_ = np.array([float(da), float(dc)]) if da != 0 else np.array([float(dc), float(db)])
                    ker = np.array([-n_[1], n_[0]]); ker /= np.linalg.norm(ker)          # (x, y)
                    _, sv, vt = np.linalg.svd(c); d_ = np.array([vt[0][1], vt[0][0]])  # boundary direction (x, y)
                    t1["rank 1, boundary along ker(dA) within 5 deg"] += abs(d_ @ ker) > np.cos(np.radians(5))
                    t1["rank 1, max |perp. deviation| <= 1 cell"] += bool(np.abs(c @ np.array([vt[1][0], vt[1][1]])).max() <= 1.0)
            else:
                A = Ai
                dbv = (ps[j].beta[0] - ps[i].beta[0], ps[j].beta[1] - ps[i].beta[1])
                B = MA_basis(A); c1, c2 = coords_in(B, dbv)
                assert c1.denominator == 1 and c2.denominator == 1
                g = math.gcd(int(c1), int(c2))
                t2["pairs"] += 1; t2["primitive in M_A"] += g == 1; mult[g] += 1
                # kink direction: integer vector perpendicular to dbeta (in X, Y): (-dby, dbx), made primitive in Z^2
                v = (-dbv[1], dbv[0]); D = math.lcm(v[0].denominator, v[1].denominator)
                vi = (int(v[0] * D), int(v[1] * D)); gg = math.gcd(*vi); vi = (vi[0] // gg, vi[1] // gg)
                a, b, cc = A
                inL = (a * vi[0] + cc * vi[1]).denominator == 1 and (cc * vi[0] + b * vi[1]).denominator == 1
                # smallest multiple of the primitive Z^2 direction that lies in L_A
                k = next(m for m in range(1, 400) if ((a * vi[0] + cc * vi[1]) * m).denominator == 1 and ((cc * vi[0] + b * vi[1]) * m).denominator == 1)
                t3["pairs"] += 1; t3["direction in L_A (primitive Z^2 vector itself)"] += inL
                t3[f"multiple needed {k}"] += 1
                # measured boundary direction vs predicted
                c = P - P.mean(0); _, s, vt = np.linalg.svd(c)
                meas = vt[0]  # (dy, dx)
                pred = np.array([vi[1], vi[0]], float); pred /= np.linalg.norm(pred)
                t3["measured boundary within 5 deg of predicted"] += abs(meas @ pred) > np.cos(np.radians(5))
    print("T1 (different Hessians):", dict(t1))
    print("T2 (same Hessian, dbeta in M_A):", dict(t2), " multiplicity gcd counts:", sorted(mult.items())[:8])
    print("T3 (kink direction):", dict(sorted(t3.items())))

if __name__ == "__main__":
    main()
