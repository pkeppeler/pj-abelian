# Copy of small_tests.py with the "fixed" peel taken from L29 peel.c at f7c553e (path set at top of the run; see referee_24 sec. 10).
"""R23 (referee_24) small-grid tests of PIECES.md sec. 1 / 1b: Lemma 2, Lemma 7 (peel), Theorem 3, Theorem 4.

Independent pieces (not taken from L29):
  * the identity by explicit toppling, e = stab(6 - stab(6))  (own numpy code);
  * U* by cell-level least action from floor(u_R) - 1 (own Jacobi), checked Lap U* == e;
  * Phi, need, admissibility, the criterion, and a Dhar peel (own Python).
Code under test (from lines/L29): psys.System (solve, kmax, G, criterion), lsys.c, lsys2.c, lsys3.c, lsys4.c, peel.c.

usage: python3 small_tests.py [ntrials] [seed]     (env L29_SCRATCH = scratch dir for compiled kernels)
"""
import os, sys, subprocess, itertools, json
import numpy as np

HERE = "/home/user/pj-abelian/analysis/referee_24"
ROOT = os.path.abspath(os.path.join(HERE, "../.."))
sys.path.insert(0, os.path.join(ROOT, "lines/L29"))
from psys import System, criterion  # noqa: E402
import common29  # noqa: E402
SCR = common29.SCR


# ---------------------------------------------------------------- independent identity and U*
def stabilize(c):
    c = c.astype(np.int64).copy()
    while True:
        t = c >= 4
        if not t.any():
            return c
        k = np.where(t, c // 4, 0)
        c -= 4 * k
        c[1:] += k[:-1]; c[:-1] += k[1:]; c[:, 1:] += k[:, :-1]; c[:, :-1] += k[:, 1:]


def identity_topple(H, W):
    six = np.full((H, W), 6, np.int64)
    return stabilize(six - stabilize(six))


def lap_full(U):
    L = -4 * U.astype(np.int64)
    L[1:] += U[:-1]; L[:-1] += U[1:]; L[:, 1:] += U[:, :-1]; L[:, :-1] += U[:, 1:]
    return L


def nbsum_full(U):
    return lap_full(U) + 4 * U


def u_real(H, W):
    from scipy import fft
    ky = 2 * np.cos(np.pi * np.arange(1, H + 1) / (H + 1)) - 2
    kx = 2 * np.cos(np.pi * np.arange(1, W + 1) / (W + 1)) - 2
    r = fft.dstn(np.full((H, W), 3.0), type=1) / (ky[:, None] + kx[None, :])
    return fft.idstn(r, type=1)


def ceil4(a):
    return -((-a) // 4)


def ustar(H, W):
    U = (np.floor(u_real(H, W)) - 1).astype(np.int64)
    while True:
        need = ceil4(nbsum_full(U) - 3)
        if (need <= U).all():
            return U
        U = np.maximum(U, need)


# ---------------------------------------------------------------- own peel (Dhar), own Phi
def dhar_unburnt(G):
    H, W = G.shape
    e = lap_full(G)
    un = np.full((H, W), 4)
    un[0] -= 1; un[-1] -= 1; un[:, 0] -= 1; un[:, -1] -= 1
    burnt = np.zeros((H, W), bool)
    stack = [tuple(p) for p in zip(*np.nonzero(e >= un))]
    for p in stack: burnt[p] = True
    while stack:
        y, x = stack.pop()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            yy, xx = y + dy, x + dx
            if 0 <= yy < H and 0 <= xx < W and not burnt[yy, xx]:
                un[yy, xx] -= 1
                if e[yy, xx] >= un[yy, xx]:
                    burnt[yy, xx] = True; stack.append((yy, xx))
    return ~burnt


def peel_py(G, check=True):
    G = G.copy(); rounds = 0
    while True:
        if check and (lap_full(G) > 3).any():
            raise ValueError("not admissible")
        A = dhar_unburnt(G)
        if not A.any():
            return G, rounds
        G -= A; rounds += 1


def admissible(G):
    return bool((lap_full(G) <= 3).all())


def largest_set_brute(G):
    """largest A with deg_A(p) >= e(p) + 1 on A (tiny grids only)."""
    H, W = G.shape; e = lap_full(G); n = H * W
    best = np.zeros((H, W), bool)
    for bits in range(1 << n):
        A = np.array([(bits >> i) & 1 for i in range(n)], bool).reshape(H, W)
        Ai = A.astype(np.int64)
        deg = nbsum_full(Ai)
        if (deg[A] >= e[A] + 1).all() and A.sum() > best.sum():
            best = A
    return best


# ---------------------------------------------------------------- random systems
def T(x):
    return x * (x + 1) // 2


def random_system(rng, H, W, U):
    """random disjoint rectangles as domains (each one group), several versions per group, R = the rest
    (+ sometimes some domain cells too). Version kinds: U* + const + sparse 0/1 noise; quadratic with
    Lap = a + b <= 3; arbitrary small random integers."""
    S = System(W, H, H, W)          # Hq = H, Wq = W: full grid, no mirror
    taken = np.zeros((H, W), bool)
    Y, X = np.mgrid[0:H, 0:W]
    for _ in range(rng.integers(1, 6)):
        h, w = rng.integers(1, H + 1), rng.integers(1, W + 1)
        y0, x0 = rng.integers(0, H - h + 1), rng.integers(0, W - w + 1)
        m = np.zeros((H, W), bool); m[y0:y0 + h, x0:x0 + w] = True
        m &= ~taken
        if not m.any(): continue
        taken |= m
        ys, xs = np.nonzero(m)
        Fs = []
        for _v in range(rng.integers(1, 5)):
            kind = rng.integers(0, 3)
            if kind == 0:
                F = U + rng.integers(-50, 50) + (rng.random(U.shape) < rng.choice([0, 0.05, 0.2])) * rng.integers(0, 3, U.shape)
            elif kind == 1:
                a = int(rng.integers(-3, 4)); b = int(rng.integers(-3, 4 - max(a, -3)))
                b = min(b, 3 - a)
                F = a * T(X) + b * T(Y) + int(rng.integers(-2, 3)) * X * Y + int(rng.integers(-20, 21)) * X + int(rng.integers(-20, 21)) * Y
            else:
                F = rng.integers(-30, 30, U.shape)
            Fs.append(F[ys, xs])
        S.add_group(ys * W + xs, np.array(Fs, np.int64).astype(np.int32))
    R = ~taken.ravel()
    if rng.random() < 0.3:
        R |= rng.random(H * W) < 0.2
    S.R = R
    S.finalize()
    return S


def Phi(S, k, g):
    G = S.G(k, g)
    need = ceil4(S.nbsum(G) - 3)
    g2 = np.where(S.R, np.maximum(g, need), g)
    k2 = np.maximum(k, S.kmax(need)) if S.nv else k
    return k2, g2


def run_kernel(S, k0, g0, kernel):
    try:
        k, g, it = S.solve_c(k0, g0, maxit=200000, kernel=kernel)
        return k, g
    except Exception as ex:
        return None


def main():
    ntr = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    rng = np.random.default_rng(seed)
    out = dict(trials=0, nonconv=0, crit_true=0, crit_false=0, fails=[])
    def fail(msg):
        out["fails"].append(msg); print("FAIL", msg, flush=True)

    # 0. identity / U* cross-check, and the peel from G = 0 (any admissible start works)
    sizes = [(1, 1), (1, 5), (2, 2), (3, 4), (5, 5), (6, 9), (11, 7), (15, 20), (24, 16), (31, 40)]
    peel0 = []
    for H, W in sizes:
        U = ustar(H, W)
        if not np.array_equal(lap_full(U), identity_topple(H, W)): fail(f"U* vs toppling {H}x{W}")
        Z = np.zeros((H, W), np.int64)
        Gp, r = peel_py(Z)
        if not np.array_equal(Gp, U): fail(f"peel from 0 {H}x{W}")
        peel0.append((H, W, r, int(-U.min())))
    out["peel_from_zero"] = peel0
    print("peel from G = 0 reaches U* (H, W, rounds, max|U*|):", peel0, flush=True)

    # 1. survivors = largest set (brute force over subsets) on tiny grids, random admissible G
    nb = 0
    for H, W in [(2, 2), (2, 3), (3, 3), (3, 4)]:
        U = ustar(H, W)
        for _ in range(60):
            # random admissible G: min of U* + c and random shifted quadratics with Lap <= 3 and >= 0 on the sink ring
            Y, X = np.mgrid[-1:H + 1, -1:W + 1]
            G = U + rng.integers(0, 4)
            for _q in range(rng.integers(0, 3)):
                a = int(rng.integers(-2, 3)); b = int(min(rng.integers(-2, 3), 3 - a))
                F = a * T(X) + b * T(Y) + int(rng.integers(-1, 2)) * X * Y + int(rng.integers(-5, 6)) * X + int(rng.integers(-5, 6)) * Y
                ring = np.ones(F.shape, bool); ring[1:-1, 1:-1] = False
                F = F - F[ring].min()        # >= 0 on the sink ring => grid Lap <= Z^2 Lap = a + b <= 3
                G = np.minimum(G, F[1:-1, 1:-1] + int(rng.integers(0, 3)))
            if not admissible(G): fail("generator not admissible"); continue
            if (G < U).any(): fail("Lemma 2 violated by random admissible G")
            A = dhar_unburnt(G); B = largest_set_brute(G)
            if not np.array_equal(A, B): fail(f"Dhar survivors != largest set {H}x{W}")
            if A.any() != (not np.array_equal(G, U)): fail("all-burn iff G = U* violated")
            nb += 1
    out["survivor_brute_cases"] = nb

    # 2. peel.c: random admissible G -> U*, equal to own peel; non-admissible G -> abort rc 2
    peel_exe = os.path.join(SCR, "peel_r24")
    subprocess.run(["gcc", "-O2", "-o", peel_exe, os.path.join(ROOT, "lines/L29/peel.c")], check=True)
    def peel_c(G):
        import tempfile, shutil
        H, W = G.shape
        S = System(W, H, H, W)
        d = tempfile.mkdtemp(dir=SCR)
        open(os.path.join(d, "meta.txt"), "w").write(f"{S.n}\n")
        S.nb.astype(np.int32).tofile(os.path.join(d, "nb.i32")); G.astype(np.int64).ravel().tofile(os.path.join(d, "G.i64"))
        r = subprocess.run([peel_exe, d], capture_output=True)
        res = None
        if r.returncode == 0:
            res = (np.fromfile(os.path.join(d, "G.out.i64"), np.int64).reshape(H, W), int(open(os.path.join(d, "peel.txt")).read().split()[0]))
        shutil.rmtree(d)
        return r.returncode, res
    npc = nabort = 0
    for H, W in [(5, 5), (8, 11), (16, 12), (20, 30)]:
        U = ustar(H, W)
        Y, X = np.mgrid[-1:H + 1, -1:W + 1]
        for _ in range(25):
            G = U + int(rng.integers(0, 6))
            for _q in range(rng.integers(0, 4)):
                a = int(rng.integers(-2, 3)); b = int(min(rng.integers(-2, 3), 3 - a))
                F = a * T(X) + b * T(Y) + int(rng.integers(-1, 2)) * X * Y + int(rng.integers(-9, 10)) * X + int(rng.integers(-9, 10)) * Y
                ring = np.ones(F.shape, bool); ring[1:-1, 1:-1] = False
                F = F - F[ring].min()
                G = np.minimum(G, F[1:-1, 1:-1] + int(rng.integers(0, 40)))
            rc, res = peel_c(G)
            if rc != 0 or not np.array_equal(res[0], U): fail(f"peel.c on admissible G {H}x{W} rc={rc}")
            Gp, r = peel_py(G)
            if res is not None and r != res[1]: fail("peel.c rounds != own peel rounds")
            npc += 1
            # non-admissible: bump one cell up by 1..3 next to a cell with e = 3
            Gb = G.copy(); e = lap_full(Gb)
            cand = np.argwhere(e >= 2)
            if len(cand):
                y, x = cand[rng.integers(len(cand))]
                for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    if 0 <= y + dy < H and 0 <= x + dx < W:
                        Gb[y + dy, x + dx] += 2; break
                if not admissible(Gb):
                    rc, res = peel_c(Gb)
                    if rc != 2: fail(f"peel.c did not abort on non-admissible input (rc={rc})")
                    nabort += 1
    out["peel_c_cases"] = npc; out["peel_c_aborts"] = nabort

    # 2b. what the admissibility check protects. (i) G >= U*, NOT admissible: the peel without the check still ends at
    # U*, and every round's unburnt set lies in {G > U*} (strengthened Lemma 7, proved in referee_24 sec. 3).
    # (ii) G < U* somewhere (then G is never admissible, Lemma 2): without the check the peel ends at a wrong grid.
    ok_ge = wrong_lt = tried_lt = 0
    for H, W in [(3, 3), (4, 5), (6, 6), (8, 9), (12, 10)]:
        U = ustar(H, W)
        for _ in range(400):
            G = U + (rng.random(U.shape) < 0.5) * rng.integers(0, 6, U.shape)
            if admissible(G): continue
            Gc = G.copy()
            while True:
                A = dhar_unburnt(Gc)
                if not A.any(): break
                if (Gc[A] <= U[A]).any(): fail("unburnt set meets {G = U*} for G >= U*"); break
                Gc -= A
            if np.array_equal(Gc, U): ok_ge += 1
            else: fail("peel without check from non-admissible G >= U* did not end at U*")
        for _ in range(400):
            G = U + rng.integers(-2, 4, U.shape)
            if not (G < U).any(): continue
            tried_lt += 1
            if admissible(G): fail("Lemma 2 contrapositive: G < U* somewhere but admissible")
            Gp, r = peel_py(G, check=False)
            if not np.array_equal(Gp, U): wrong_lt += 1
    out["nocheck_ge_ok"] = ok_ge; out["nocheck_lt_tried"] = tried_lt; out["nocheck_lt_wrong_end"] = wrong_lt

    # 2c. quarter conventions (psys.System neighbour table with mirrors, peel.c on the quarter) vs the full grid
    nq = 0; qstat = {}
    fixed_exe = os.path.join(SCR, "peel_fixed_r24")
    subprocess.run(["gcc", "-O2", "-o", fixed_exe, "/tmp/claude-0/s/863578555023/scratchpad/clean2/lines/L29/peel.c"], check=True)
    for H, W in [(6, 4), (7, 5), (9, 8), (10, 13), (15, 11), (20, 21), (12, 16), (30, 20), (31, 21)]:
        U = ustar(H, W)
        if not (np.array_equal(U, U[::-1]) and np.array_equal(U, U[:, ::-1])): fail("U* not symmetric")
        Hq, Wq = (H + 1) // 2, (W + 1) // 2
        Sq = System(W, H, Hq, Wq)
        for _ in range(10):
            G = U + int(rng.integers(0, 5)) + (rng.random(U.shape) < 0.2) * rng.integers(0, 3, U.shape)
            G = np.minimum.reduce([G, G[::-1], G[:, ::-1], G[::-1, ::-1]])  # symmetric
            if not np.array_equal(Sq.lap(G[:Hq, :Wq].ravel()), lap_full(G)[:Hq, :Wq].ravel()): fail(f"quarter Lap {H}x{W}")
            if admissible(G):
                import tempfile, shutil
                for exe in (peel_exe, fixed_exe):
                    d = tempfile.mkdtemp(dir=SCR)
                    open(os.path.join(d, "meta.txt"), "w").write(f"{Sq.n}\n")
                    Sq.nb.astype(np.int32).tofile(os.path.join(d, "nb.i32")); G[:Hq, :Wq].astype(np.int64).ravel().tofile(os.path.join(d, "G.i64"))
                    rc = subprocess.run([exe, d], capture_output=True).returncode
                    key = ("orig" if exe == peel_exe else "fixed", "W odd" if W % 2 else "W even", "H odd" if H % 2 else "H even",
                           "abort" if rc == 2 else ("U*" if rc == 0 and np.array_equal(np.fromfile(os.path.join(d, "G.out.i64"), np.int64).reshape(Hq, Wq), U[:Hq, :Wq]) else f"WRONG rc={rc}"))
                    qstat[" / ".join(key)] = qstat.get(" / ".join(key), 0) + 1
                    if "WRONG" in key[3] or (exe == fixed_exe and rc != 0): fail(f"quarter peel {key} {H}x{W}")
                    shutil.rmtree(d)
                nq += 1
    out["quarter_peel_cases"] = nq; out["quarter_peel_stats"] = qstat

    # 3. random systems: Theorems 3 and 4, all kernels, several starts
    kernels = ["lsys", "lsys2", "lsys3", "lsys4"]
    for t in range(ntr):
        H, W = int(rng.integers(2, 14)), int(rng.integers(2, 14))
        U = ustar(H, W); Uf = U.ravel()
        S = random_system(rng, H, W, U)
        lb = (np.floor(u_real(H, W)) - 1).astype(np.int64).ravel()
        k0, g0 = S.kmax(lb), lb.copy()
        try:
            ks, gs_, it = S.solve(k0, g0, maxit=3000)
        except RuntimeError:
            out["nonconv"] += 1
            continue
        out["trials"] += 1
        Gs = S.G(ks, gs_)
        if not admissible(Gs.reshape(H, W)): fail(f"t{t}: Python solve end not admissible")
        if (Gs < Uf).any(): fail(f"t{t}: Lemma 2: G(theta*) < U*")
        # least-ness: each coordinate of theta* is the least over A. Check: lowering any single coordinate by 1 breaks A
        for v in range(S.nv):
            k2 = ks.copy(); k2[v] -= 1
            if admissible(S.G(k2, gs_).reshape(H, W)):
                # still admissible: allowed only if version v never attains the min (then theta* is not least) -> fail
                fail(f"t{t}: k*_{v} - 1 still admissible: theta* not least")
                break
        for p in np.nonzero(S.R)[0][:20]:
            g2 = gs_.copy(); g2[p] -= 1
            if admissible(S.G(ks, g2).reshape(H, W)):
                fail(f"t{t}: g*_{p} - 1 still admissible"); break
        # kernels
        for kn in kernels:
            r = run_kernel(S, k0, g0, kn)
            if r is None:
                fail(f"t{t}: kernel {kn} failed"); continue
            if not (np.array_equal(r[0], ks) and np.array_equal(r[1][S.R], gs_[S.R])):
                fail(f"t{t}: kernel {kn} end point differs from Python solve")
        # Theorem 3
        c, E = criterion(S, Uf)
        crit = bool((E[~S.R] == 0).all())
        exact = bool(np.array_equal(Gs, Uf))
        if crit != exact: fail(f"t{t}: Theorem 3 criterion {crit} but exact {exact}")
        if crit:
            out["crit_true"] += 1
            if not (np.array_equal(ks, c) and np.array_equal(gs_[S.R], Uf[S.R])): fail(f"t{t}: theta* != theta_env")
        else:
            out["crit_false"] += 1
        if (ks < c).any() or (gs_[S.R] < Uf[S.R]).any(): fail(f"t{t}: theta* < theta_env somewhere")
        # Theorem 4 (a): random theta <= theta*  =>  Phi(theta) <= theta*
        for _ in range(5):
            kt = ks - rng.integers(0, 5, ks.shape); gt = np.where(S.R, gs_ - rng.integers(0, 5, gs_.shape), gs_)
            kp, gp = Phi(S, kt, gt)
            if (kp > ks).any() or (gp[S.R] > gs_[S.R]).any(): fail(f"t{t}: Theorem 4(a) violated")
        # Theorem 4 (b): random theta: fixed point iff admissible
        for _ in range(5):
            kt = ks + rng.integers(-3, 4, ks.shape); gt = np.where(S.R, gs_ + rng.integers(-3, 4, gs_.shape), gs_)
            kp, gp = Phi(S, kt, gt)
            fp = np.array_equal(kp, kt) and np.array_equal(gp[S.R], gt[S.R])
            if fp != admissible(S.G(kt, gt).reshape(H, W)): fail(f"t{t}: Theorem 4(b) violated")
        # other lower starts: theta_env (always <= theta*) and theta_env minus noise
        for start in ("env", "env-noise"):
            kk = c.copy(); gg = Uf.copy()
            if start == "env-noise":
                kk = kk - rng.integers(0, 30, kk.shape); gg = gg - rng.integers(0, 30, gg.shape)
            r = run_kernel(S, kk, gg, kernels[t % 4])
            if r is None or not (np.array_equal(r[0], ks) and np.array_equal(r[1][S.R], gs_[S.R])):
                fail(f"t{t}: start {start} gives a different end point")
        # start ABOVE theta*: ends at a fixed point >= start, generally not theta*
        if t < 50 and S.nv:
            kk = ks + 1
            r = run_kernel(S, kk, gs_, "lsys")
            if r is not None and np.array_equal(r[0], ks): fail(f"t{t}: start above reached theta*?")
    out["fails_n"] = len(out["fails"])
    print(json.dumps(out, default=str))


if __name__ == "__main__":
    main()
