"""Monotone wide-stencil scheme for the minimal u on the half-strip [0,1] x [0, L] with
D^2 u in Gamma' := {t <= 2 + floor} u U_C {A <= N_C},  N_C = M(z_C) + (1 + r_C/2) I,
M(z) = [[z1/2, z2/2], [z2/2, -z1/2]], plus optional obstacle u >= band = xi(xi - 1).
u = 0 on the side and top walls; u = band for eta >= L (truncation).

A <= N_C is imposed only along the stencil directions E (an outer relaxation that tightens as E grows).
The 'floor' option is the 5-point Laplacian <= 2 + floor.
With floor = r0 and options = all circles with r >= r0 (all periodic copies in range), Gamma' contains
Gamma-bar, so the minimal u is a lower bound on the Gamma-bar-minimal u (continuum relaxation).

Fixed-point iteration u <- max(band, min_o T_o(u)) (Jacobi), monotone.
Coordinates: a = u_xixi, b = u_etaeta, c = u_xieta (eta down; Gamma-bar is symmetric in c).
"""
import numpy as np
from math import gcd


def directions(R):
    E = []
    for p in range(0, R + 1):
        for q in range(-R, R + 1):
            if (p == 0 and q <= 0) or gcd(p, abs(q)) != 1 or p * p + q * q > R * R:
                continue
            E.append((p, q))
    return E


class Scheme:
    def __init__(self, N, L, options, floor, R=2, obstacle=True, workers=None, full=False):
        self.full = full
        self.N, self.h = N, 1.0 / N
        self.M = int(round(L * N))
        self.floor = floor
        self.obstacle = obstacle
        h = self.h
        N, M = self.N, self.M
        I, J = np.meshgrid(np.arange(1, N), np.arange(1, M), indexing="xy")   # shape (M-1, N-1)
        self.I, self.J = I, J
        xi = I * h
        self.band = xi * (xi - 1)
        self.E = directions(R)
        self.arms = []
        for (p, q) in self.E:
            arm = []
            for sgn in (1, -1):
                dp, dq = sgn * p, sgn * q
                # fraction s in (0,1] until a wall (xi=0, xi=1, eta=0); bottom: band beyond M
                s = np.ones(I.shape)
                if dp > 0: s = np.minimum(s, (N - I) / dp)
                if dp < 0: s = np.minimum(s, I / (-dp))
                if dq < 0: s = np.minimum(s, J / (-dq))
                if full and dq > 0: s = np.minimum(s, (M - J) / dq)
                wall = s < 1 - 1e-12
                ti = np.clip(I + dp, 0, N); tj = J + dq
                inside = (~wall) & (tj <= M - 1) & (tj >= 1) & (ti >= 1) & (ti <= N - 1)
                below = (~wall) & (tj >= M)
                fixed = np.zeros(I.shape)
                xi_t = (I + dp) * h
                fixed[below] = 0.0 if full else (xi_t * (xi_t - 1))[below]
                # points exactly on a wall at full step (ti==0 or N, or tj==0): value 0, inside False
                arm.append((s, inside, np.where(inside, tj - 1, 0), np.where(inside, ti - 1, 0), fixed))
            th = np.arctan2(q, p)
            self.arms.append(dict(arm=arm, len2=(p * p + q * q) * h * h,
                                  c2=np.cos(2 * th), s2=np.sin(2 * th)))
        opts = np.asarray(options, float).reshape(-1, 3)   # (r, z1, z2)
        self.opts = opts
        # lambda_C(e) = 1 + r/2 + (z1 cos2th + z2 sin2th)/2
        self.lam = np.array([[1 + r / 2 + (z1 * d["c2"] + z2 * d["s2"]) / 2 for d in self.arms]
                             for (r, z1, z2) in opts])          # (nopt, ndir)

    def arm_terms(self, u):
        """per direction: A = u_f/s_f + u_b/s_b, Bc = 1/s_f + 1/s_b, K = (s_f+s_b)/2 * len2"""
        out = []
        for d in self.arms:
            A = 0.0; Bc = 0.0; ssum = 0.0
            for (s, inside, tj, ti, fixed) in d["arm"]:
                val = np.where(inside, u[tj, ti], fixed)
                A = A + val / s; Bc = Bc + 1 / s; ssum = ssum + s
            out.append((A, Bc, ssum / 2 * d["len2"]))
        return out

    def T(self, u, terms=None):
        terms = terms or self.arm_terms(u)
        h2 = self.h ** 2
        # floor option: 5-point
        P = np.pad(u, ((1, 0), (1, 1)))          # top wall and side walls zero
        P = np.vstack([P, np.concatenate([[0], (np.arange(1, self.N) * self.h) * (np.arange(1, self.N) * self.h - 1), [0]])[None]])
        nb = P[:-2, 1:-1] + P[2:, 1:-1] + P[1:-1, :-2] + P[1:-1, 2:]
        best = (nb - (2 + self.floor) * h2) / 4
        if len(self.opts):
            A = np.stack([t[0] for t in terms]); Bc = np.stack([t[1] for t in terms]); K = np.stack([t[2] for t in terms])
            base = A / Bc                    # (ndir, ...)
            coef = K / Bc
            for ch in range(0, len(self.opts), 16):
                lam = self.lam[ch:ch + 16]   # (nc, ndir)
                tc = (base[None] - lam[:, :, None, None] * coef[None]).max(1)   # (nc, ...)
                best = np.minimum(best, tc.min(0))
        if self.obstacle:
            best = np.maximum(best, self.band)
        return best

    def solve(self, u0, tol=1e-12, maxit=200000, check=2000, verbose=False):
        u = u0.copy()
        for it in range(maxit):
            un = self.T(u)
            if it % check == 0:
                d = np.abs(un - u).max()
                if verbose: print(it, d, flush=True)
                if d < tol: return un, it
            u = un
        return u, maxit


def option_list(C, r0, z1range=(-3, 5), z2range=(-14, 14)):
    """all periodic copies (z + (2j, 2k)) of circles with r >= r0 whose centres fall in the ranges."""
    out = []
    for (cx, cy, r) in C:
        if r < r0 - 1e-12: continue
        if not (-1 <= cy < 1): continue
        for j in range(-4, 5):
            for k in range(-10, 11):
                z1, z2 = cx + 2 * j, cy + 2 * k
                if z1range[0] <= z1 <= z1range[1] and z2range[0] <= z2 <= z2range[1]:
                    out.append((r, z1, z2))
    return np.array(sorted(set(out)))
