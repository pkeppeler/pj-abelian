"""Piece-level least-action system (L29).

System Sigma(V, D, R) on the quarter of a W x H grid (reflection-symmetric, sink outside):
* versions v in V: an integer function F_v on Z^2 with Lap F_v <= 3 everywhere (quadratic + LPS periodic pattern,
  any lattice translate t and integer linear part m), a domain D_v (set of cells), and ONE integer unknown k_v
  (the constant). Value on D_v: k_v + F_v.
* free cells p in R: one integer unknown g_p each.
* G(theta)(p) = min( min_{v : p in D_v} (k_v + F_v(p)),  g_p if p in R ).  Every cell must be covered.
Admissible: Lap G <= 3 on every cell (sink = 0).

Facts [proved, NOTES sec. 1]: theta -> G(theta) commutes with componentwise min, so the admissible set is a
min-closed lattice; its least element theta* exists; G(theta*) >= U*; G(theta*) = U* iff U* = G(theta) for some
theta. theta* is the limit of the monotone (Kleene/Jacobi) iteration
    need(p) = ceil((sum_{q~p} G(q) - 3) / 4),   g_p <- max(g_p, need(p)),
    k_v <- max(k_v, max_{p in D_v} (need(p) - F_v(p)))
from any theta0 <= theta*, e.g. theta0 from the proved lower bound U* >= ceil(u_R), Lap u_R = 3 (real Poisson).
"""
import numpy as np

INF = np.int64(1) << 60


class System:
    def __init__(self, W, H, Hq, Wq):
        self.W, self.H, self.Hq, self.Wq = W, H, Hq, Wq
        n = Hq * Wq
        idx = np.arange(n).reshape(Hq, Wq)
        nb = []
        # left, up: sink at col/row -1;  right/down: mirror past the quarter, sink past the grid
        left = np.full((Hq, Wq), -1); left[:, 1:] = idx[:, :-1]
        up = np.full((Hq, Wq), -1); up[1:, :] = idx[:-1, :]
        right = np.full((Hq, Wq), -1); right[:, :-1] = idx[:, 1:]
        if W - 1 >= Wq: right[:, -1] = idx[:, W - 1 - Wq]
        down = np.full((Hq, Wq), -1); down[:-1, :] = idx[1:, :]
        if H - 1 >= Hq: down[-1, :] = idx[H - 1 - Hq, :]
        self.nb = np.stack([a.ravel() for a in (left, up, right, down)])  # (4, n), -1 = sink
        self.n = n
        self.ver_cells = []; self.ver_F = []; self.ver_tag = []
        self.R = np.zeros(n, bool)

    def add_version(self, cells, F, tag=None):
        self.ver_cells.append(np.asarray(cells, np.int64)); self.ver_F.append(np.asarray(F, np.int64))
        self.ver_tag.append(tag)
        return len(self.ver_cells) - 1

    def finalize(self):
        nv = len(self.ver_cells)
        lens = np.array([len(c) for c in self.ver_cells], np.int64)
        self.nv = nv
        if nv:
            pc = np.concatenate(self.ver_cells); pf = np.concatenate(self.ver_F)
            pv = np.repeat(np.arange(nv), lens)
        else:
            pc = np.zeros(0, np.int64); pf = pc.copy(); pv = pc.copy()
        self.pv, self.pc, self.pf = pv, pc, pf
        self.vstart = np.r_[0, np.cumsum(lens)[:-1]]
        self.lens = lens
        o = np.argsort(pc, kind="stable")
        self.o = o
        pcs = pc[o]
        self.cstarts = np.flatnonzero(np.r_[True, pcs[1:] != pcs[:-1]]) if len(pcs) else np.zeros(0, np.int64)
        self.ccells = pcs[self.cstarts] if len(pcs) else pcs
        covered = np.zeros(self.n, bool); covered[pc] = True
        unc = ~covered & ~self.R
        if unc.any():
            raise ValueError(f"{unc.sum()} cells covered by nothing")

    def G(self, k, g):
        G = np.full(self.n, INF, np.int64)
        if self.nv:
            val = (k[self.pv] + self.pf)[self.o]
            G[self.ccells] = np.minimum.reduceat(val, self.cstarts)
        G[self.R] = np.minimum(G[self.R], g[self.R])
        return G

    def nbsum(self, G):
        s = np.zeros(self.n, np.int64)
        for d in range(4):
            j = self.nb[d]
            s += np.where(j >= 0, G[np.maximum(j, 0)], 0)
        return s

    def lap(self, G):
        return self.nbsum(G) - 4 * G

    def solve_c(self, k, g, maxit=10 ** 7, exe=None):
        """same iteration in C (lsys.c); exe defaults to $L29_SCRATCH/lsys, built on demand."""
        import os, subprocess, tempfile, shutil
        from common29 import SCR
        here = os.path.dirname(os.path.abspath(__file__))
        exe = exe or os.path.join(SCR, "lsys")
        if not os.path.exists(exe):
            subprocess.run(["gcc", "-O3", "-march=native", "-o", exe, os.path.join(here, "lsys.c")], check=True)
        d = tempfile.mkdtemp(dir=SCR)
        n, nv, npairs = self.n, self.nv, len(self.pc)
        open(os.path.join(d, "meta.txt"), "w").write(f"{n} {nv} {npairs} {maxit}\n")
        self.nb.astype(np.int32).tofile(os.path.join(d, "nb.i32"))
        self.R.astype(np.uint8).tofile(os.path.join(d, "R.u8"))
        np.asarray(g, np.int64).tofile(os.path.join(d, "g.i64")); np.asarray(k, np.int64).tofile(os.path.join(d, "k.i64"))
        np.r_[self.vstart, npairs].astype(np.int64).tofile(os.path.join(d, "vstart.i64"))
        self.pc.astype(np.int32).tofile(os.path.join(d, "pc.i32")); self.pf.astype(np.int64).tofile(os.path.join(d, "pf.i64"))
        cnt = np.bincount(self.pc, minlength=n)
        np.r_[0, np.cumsum(cnt)].astype(np.int64).tofile(os.path.join(d, "cover.i64"))
        self.o.astype(np.int32).tofile(os.path.join(d, "cpair.i32"))
        subprocess.run([exe, d], check=True)
        g2 = np.fromfile(os.path.join(d, "g.out.i64"), np.int64); k2 = np.fromfile(os.path.join(d, "k.out.i64"), np.int64)
        it = int(open(os.path.join(d, "it.txt")).read())
        shutil.rmtree(d)
        if it < 0: raise RuntimeError("no convergence")
        return k2, g2, it

    def solve(self, k, g, maxit=10 ** 7, log=None, every=1000):
        """Jacobi Kleene iteration to the least fixed point above (k, g). Returns (k, g, iterations)."""
        k = k.copy(); g = g.copy()
        for it in range(maxit):
            G = self.G(k, g)
            s = self.nbsum(G)
            need = -((3 - s) // 4)  # ceil((s - 3) / 4)
            viol = need > G
            if not viol.any():
                return k, g, it
            g = np.where(self.R, np.maximum(g, need), g)
            if self.nv:
                req = need[self.pc] - self.pf
                kmax = np.maximum.reduceat(req, self.vstart) if len(req) else req
                k = np.maximum(k, kmax)
            if log and it % every == 0:
                log(f"  it {it}: violations {int(viol.sum())}")
        raise RuntimeError("no convergence")


def real_lower_bound(W, H, Hq, Wq):
    """u_R with Lap u_R = 3 exactly (reals), u_R = 0 on the sink. U* >= u_R [proved: U* - u_R is superharmonic, 0 on
    the sink]. Returned as floor(u_R) - 1 to be safe against float error, which keeps it a lower bound."""
    from qpipe import quarter_poisson
    u = quarter_poisson(np.full((Hq, Wq), 3.0), W, H)
    return (np.floor(u) - 1).astype(np.int64).ravel()


def criterion(Sy, U):
    """Exactness test without solving [proved equivalent, PIECES.md sec. 1, Thm 3]:
    G(theta*) = U*  <=>  for every covered non-free cell p: min_{v : p in D_v} (F_v(p) + c_v) = U*(p),
    where c_v = max_{D_v} (U* - F_v) (the least constant putting version v above U* on its domain).
    Returns (c, E) with E(p) = min_v (F_v(p) + c_v) - U*(p) >= 0 on covered cells (INF elsewhere); E is
    ignored on free cells."""
    U = np.asarray(U).ravel()
    c = np.array([np.max(U[cl] - F) for cl, F in zip(Sy.ver_cells, Sy.ver_F)], np.int64)
    E = Sy.G(c, np.full(Sy.n, INF, np.int64)) - U
    E[Sy.R] = 0
    return c, E
