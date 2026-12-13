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
    """Versions are stored in GROUPS sharing one domain: group gi has cells (int32) and a matrix F (nver x ncells,
    int32 or int64). Version ids are global, in order of addition."""
    def __init__(self, W, H, Hq, Wq, disk=None):
        """disk: optional path of a scratch file; version values are then streamed there (int32) and memory-mapped,
        so only the domains stay in RAM."""
        self.W, self.H, self.Hq, self.Wq = W, H, Hq, Wq
        self.disk = disk; self._fh = open(disk, "wb") if disk else None; self._off = 0; self._mm = None
        n = Hq * Wq
        idx = np.arange(n).reshape(Hq, Wq)
        # left, up: sink at col/row -1;  right/down: mirror past the quarter, sink past the grid
        left = np.full((Hq, Wq), -1); left[:, 1:] = idx[:, :-1]
        up = np.full((Hq, Wq), -1); up[1:, :] = idx[:-1, :]
        right = np.full((Hq, Wq), -1); right[:, :-1] = idx[:, 1:]
        if W - 1 >= Wq: right[:, -1] = idx[:, W - 1 - Wq]
        down = np.full((Hq, Wq), -1); down[:-1, :] = idx[1:, :]
        if H - 1 >= Hq: down[-1, :] = idx[H - 1 - Hq, :]
        self.nb = np.stack([a.ravel() for a in (left, up, right, down)])  # (4, n), -1 = sink
        self.n = n
        self.groups = []      # (cells, F matrix)
        self.ver_tag = []; self.ver_group = []
        self.R = np.zeros(n, bool)

    def add_group(self, cells, Fs, tags=None):
        cells = np.asarray(cells, np.int32)
        F = np.asarray(Fs)
        if F.ndim == 1: F = F[None]
        lo, hi = F.min(), F.max()
        F = F.astype(np.int32 if (lo > -2 ** 31 + 2 ** 26 and hi < 2 ** 31 - 2 ** 26) else np.int64)
        gi = len(self.groups)
        if self._fh is not None:
            assert F.dtype == np.int32
            F.tofile(self._fh)
            self.groups.append((cells, (self._off, F.shape)))
            self._off += F.size
        else:
            self.groups.append((cells, F))
        tags = tags if tags is not None else [None] * len(F)
        self.ver_tag.extend(tags); self.ver_group.extend([gi] * len(F))

    def add_version(self, cells, F, tag=None):
        self.add_group(cells, np.asarray(F)[None], [tag])

    def _F(self, gi):
        c, F = self.groups[gi]
        if isinstance(F, tuple):
            off, shp = F
            return self._mm[off:off + shp[0] * shp[1]].reshape(shp)
        return F

    def iter_groups(self):
        for gi in range(len(self.groups)):
            yield gi, self.groups[gi][0], self._F(gi)

    @property
    def npairs(self):
        return int(sum((F[1][0] * F[1][1]) if isinstance(F, tuple) else F.size for c, F in self.groups))

    def finalize(self):
        if self._fh is not None:
            self._fh.close(); self._fh = None
            self._mm = np.memmap(self.disk, np.int32, "r") if self._off else np.zeros(0, np.int32)
        self.nv = len(self.ver_tag)
        self.ver_group = np.asarray(self.ver_group, np.int64)
        self.gfirst = np.r_[0, np.cumsum([(F[1][0] if isinstance(F, tuple) else len(F)) for c, F in self.groups])].astype(np.int64)
        covered = np.zeros(self.n, bool)
        for c, F in self.groups: covered[c] = True
        unc = ~covered & ~self.R
        if unc.any():
            raise ValueError(f"{unc.sum()} cells covered by nothing")

    def versions_min(self, k):
        """min over versions only (INF where no version)."""
        G = np.full(self.n, INF, np.int64)
        for gi, c, F in self.iter_groups():
            kk = k[self.gfirst[gi]:self.gfirst[gi + 1]]
            m = np.full(len(c), INF, np.int64)
            for j in range(len(F)):
                np.minimum(m, kk[j] + F[j], out=m)
            G[c] = np.minimum(G[c], m)
        return G

    def G(self, k, g):
        G = self.versions_min(k)
        G[self.R] = np.minimum(G[self.R], g[self.R])
        return G

    def kmax(self, need):
        """per version: max over its domain of need - F."""
        out = np.empty(self.nv, np.int64)
        for gi, c, F in self.iter_groups():
            nc = need[c]
            for j in range(len(F)):
                out[self.gfirst[gi] + j] = np.max(nc - F[j])
        return out

    def nbsum(self, G):
        s = np.zeros(self.n, np.int64)
        for d in range(4):
            j = self.nb[d]
            s += np.where(j >= 0, G[np.maximum(j, 0)], 0)
        return s

    def lap(self, G):
        return self.nbsum(G) - 4 * G

    def solve_c(self, k, g, maxit=10 ** 7, exe=None, kernel="lsys"):
        """same iteration in C: kernel "lsys" (Jacobi, as solve) or "lsys2" (worklist schedule, same fixed point).
        Returns (k, g, iterations); for lsys2 iterations = outer passes."""
        import os, subprocess, tempfile, shutil
        from common29 import SCR
        here = os.path.dirname(os.path.abspath(__file__))
        exe = exe or os.path.join(SCR, kernel)
        src = os.path.join(here, kernel + ".c")
        if not os.path.exists(exe) or os.path.getmtime(exe) < os.path.getmtime(src):
            subprocess.run(["gcc", "-O3", "-march=native", "-o", exe, src], check=True)
        d = tempfile.mkdtemp(dir=SCR)
        ng = len(self.groups)
        gstart = np.r_[0, np.cumsum([len(c) for c, F in self.groups])].astype(np.int64)
        open(os.path.join(d, "meta.txt"), "w").write(f"{self.n} {self.nv} {ng} {maxit}\n")
        self.nb.astype(np.int32).tofile(os.path.join(d, "nb.i32"))
        self.R.astype(np.uint8).tofile(os.path.join(d, "R.u8"))
        np.asarray(g, np.int64).tofile(os.path.join(d, "g.i64")); np.asarray(k, np.int64).tofile(os.path.join(d, "k.i64"))
        gstart.tofile(os.path.join(d, "gstart.i64")); self.gfirst.tofile(os.path.join(d, "gfirst.i64"))
        with open(os.path.join(d, "gcells.i32"), "wb") as f:
            for c, F in self.groups: c.astype(np.int32).tofile(f)
        if self.disk:
            os.symlink(os.path.abspath(self.disk), os.path.join(d, "F.i32"))
        else:
            with open(os.path.join(d, "F.i32"), "wb") as f:
                for c, F in self.groups:
                    assert F.dtype == np.int32, "version values must fit in int32"
                    F.tofile(f)
        subprocess.run([exe, d], check=True)
        g2 = np.fromfile(os.path.join(d, "g.out.i64"), np.int64); k2 = np.fromfile(os.path.join(d, "k.out.i64"), np.int64)
        it = int(open(os.path.join(d, "it.txt")).read().split()[0])
        shutil.rmtree(d)
        if it < 0: raise RuntimeError("no convergence")
        return k2, g2, it

    def peel(self, G, exe=None):
        """lower an admissible G >= U* to U* by repeated Dhar burning (peel.c). Returns (G, rounds, cells lowered)."""
        import os, subprocess, tempfile, shutil
        from common29 import SCR
        here = os.path.dirname(os.path.abspath(__file__))
        exe = exe or os.path.join(SCR, "peel")
        if not os.path.exists(exe) or os.path.getmtime(exe) < os.path.getmtime(os.path.join(here, "peel.c")):
            subprocess.run(["gcc", "-O3", "-march=native", "-o", exe, os.path.join(here, "peel.c")], check=True)
        d = tempfile.mkdtemp(dir=SCR)
        open(os.path.join(d, "meta.txt"), "w").write(f"{self.n}\n")
        self.nb.astype(np.int32).tofile(os.path.join(d, "nb.i32"))
        np.asarray(G, np.int64).tofile(os.path.join(d, "G.i64"))
        subprocess.run([exe, d], check=True)
        G2 = np.fromfile(os.path.join(d, "G.out.i64"), np.int64)
        r, a = map(int, open(os.path.join(d, "peel.txt")).read().split())
        shutil.rmtree(d)
        return G2, r, a

    def solve(self, k, g, maxit=10 ** 7, log=None, every=1000):
        """Jacobi Kleene iteration to the least fixed point above (k, g) (numpy reference version)."""
        k = k.copy(); g = g.copy()
        for it in range(maxit):
            G = self.G(k, g)
            need = -((3 - self.nbsum(G)) // 4)  # ceil((s - 3) / 4)
            viol = need > G
            if not viol.any():
                return k, g, it
            g = np.where(self.R, np.maximum(g, need), g)
            if self.nv:
                k = np.maximum(k, self.kmax(need))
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
    set to 0 on free cells."""
    U = np.asarray(U).ravel()
    c = Sy.kmax(U)
    E = Sy.versions_min(c) - U
    E[Sy.R] = 0
    return c, E
