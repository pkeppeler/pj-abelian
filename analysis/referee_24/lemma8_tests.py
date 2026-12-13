"""R23 (referee_24 sec. 13): tests of PIECES.md sec. 3g (Lemma 8, recurrence by one burning pass, the repair) and of
lines/L29/burncheck.c, with an independent implementation (small_tests.dhar_unburnt / own subset brute force).
usage: L29_SCRATCH=... python3 lemma8_tests.py BURNCHECK_C [seed]
"""
import os, sys, json, itertools, subprocess, tempfile, shutil
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from small_tests import ustar, lap_full, nbsum_full, dhar_unburnt, u_real, SCR, System  # noqa: E402

SRC = sys.argv[1]; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 3
rng = np.random.default_rng(seed)
out = dict(fails=[])
def fail(m): out["fails"].append(m); print("FAIL", m, flush=True)

def recurrent_brute(o):
    """every nonempty A has p in A with Lap o(p) >= deg_A(p)  (all subsets; tiny grids)."""
    H, W = o.shape; e = lap_full(o); n = H * W
    for bits in range(1, 1 << n):
        A = np.array([(bits >> i) & 1 for i in range(n)], bool).reshape(H, W)
        deg = nbsum_full(A.astype(np.int64))
        if not (e[A] >= deg[A]).any(): return False
    return True

# 1. one Dhar pass decides recurrence (subset definition), and Lemma 8 (recurrent => o <= U*), exhaustively near U*
cnt = dict(cases=0, recurrent=0, recurrent_not_le=0, dhar_disagree=0)
for H, W in [(1, 2), (2, 2), (1, 4), (2, 3)]:
    U = ustar(H, W); n = H * W
    for d in itertools.product(range(-2, 3), repeat=n):
        o = U + np.array(d).reshape(H, W)
        rb = recurrent_brute(o); rd = not dhar_unburnt(o).any()
        cnt["cases"] += 1; cnt["recurrent"] += rb
        if rb != rd: cnt["dhar_disagree"] += 1
        if rb and (o > U).any(): cnt["recurrent_not_le"] += 1
out["exhaustive_tiny"] = cnt
if cnt["dhar_disagree"] or cnt["recurrent_not_le"]: fail("tiny exhaustive")

# 2. Lemma 8 and the repair on larger random full grids (own code): recurrent => <= U*; repair terminates, ends
#    recurrent, stays above any recurrent r <= o (proved in referee_24 sec. 13), in particular above U* - N
rep = dict(cases=0, recurrent_given=0, rounds_max=0)
for H, W in [(5, 5), (8, 11), (13, 9), (20, 20)]:
    U = ustar(H, W)
    for _ in range(60):
        kind = rng.integers(0, 3)
        if kind == 0: o = U + rng.integers(-3, 4, U.shape)
        elif kind == 1: o = (np.floor(u_real(H, W)) + rng.integers(-2, 6)).astype(np.int64) + (rng.random(U.shape) < 0.3)
        else: o = U + int(rng.integers(-2, 6))
        if not dhar_unburnt(o).any():
            rep["recurrent_given"] += 1
            if (o > U).any(): fail("Lemma 8: recurrent but not <= U*")
        N = int(max(0, (U - o).max())) + 1; r = U - N            # recurrent (Lemma 7 + monotonicity), r <= o
        if dhar_unburnt(r).any(): fail("U* - N not recurrent")
        oc = o.copy(); rounds = 0
        while True:
            A = dhar_unburnt(oc)
            if not A.any(): break
            if (oc[A] <= r[A]).any(): fail("repair unburnt set meets {o = r}")
            if (oc[A] <= np.minimum(o, U)[A] - 10**6).any(): break
            oc -= A; rounds += 1
            if rounds > 10 ** 5: fail("repair did not terminate"); break
        if (oc > U).any(): fail("repaired o not <= U*")
        rep["cases"] += 1; rep["rounds_max"] = max(rep["rounds_max"], rounds)
out["repair_full_grid"] = rep

# 3. burncheck.c vs own implementation on symmetric quarters (all parities), plus mutants of burncheck.c
src = open(SRC).read()
mutants = {
    "orig": src,
    "M1_no_multiplicity": src.replace("for (int k2 = 0; k2 < 4; k2++) if (nb[k2 * n + j] == c) un[j]--;", "un[j]--;"),
    "M2_strict_burn": src.replace("if (e[c] >= u) {", "if (e[c] > u) {").replace("if (e[j] >= un[j]) {", "if (e[j] > un[j]) {"),
    "M3_sink_unburnt": src.replace("for (int k = 0; k < 4; k++) if (nb[k * n + c] >= 0) u++;", "u = 4;"),
    "M4_lap_sign": src.replace("e[c] = s - 4 * G[c];", "e[c] = 4 * G[c] - s;"),
}
for k, v in mutants.items():
    if k != "orig" and v == src: fail(f"mutant {k} did not apply")
exes = {}
for k, v in mutants.items():
    p = os.path.join(SCR, f"bc_{k}.c"); open(p, "w").write(v)
    exes[k] = os.path.join(SCR, f"bc_{k}")
    subprocess.run(["gcc", "-O2", "-o", exes[k], p], check=True)
def run(exe, S, G, repair=False):
    d = tempfile.mkdtemp(dir=SCR)
    open(os.path.join(d, "meta.txt"), "w").write(f"{S.n}\n")
    S.nb.astype(np.int32).tofile(os.path.join(d, "nb.i32")); np.asarray(G, np.int64).tofile(os.path.join(d, "G.i64"))
    subprocess.run([exe, d] + (["repair"] if repair else []), check=True, timeout=5)
    un = int(open(os.path.join(d, "burn.txt")).read().split()[0])
    Go = np.fromfile(os.path.join(d, "G.out.i64"), np.int64) if repair else None
    shutil.rmtree(d); return un, Go
stat = {k: dict(cases=0, verdict_wrong=0, repair_wrong=0) for k in mutants}
for H, W in [(6, 4), (7, 5), (9, 8), (10, 13), (13, 9), (15, 11), (20, 21), (12, 16), (31, 21)]:
    U = ustar(H, W); Hq, Wq = (H + 1) // 2, (W + 1) // 2; S = System(W, H, Hq, Wq)
    for t in range(16):
        kind = t % 4
        if kind == 0: o = U.copy()
        elif kind == 1: o = U + rng.integers(-2, 3, U.shape)
        elif kind == 2: o = U + (rng.random(U.shape) < 0.1).astype(np.int64)
        else: o = (np.floor(u_real(H, W)) - 1).astype(np.int64) + int(rng.integers(0, 4))
        o = np.minimum.reduce([o, o[::-1], o[:, ::-1], o[::-1, ::-1]])     # symmetric
        A = dhar_unburnt(o); truth = not A.any()
        # own repair on the full grid
        oc = o.copy()
        while True:
            B = dhar_unburnt(oc)
            if not B.any(): break
            oc -= B
        for k, exe in exes.items():
            try:
                un, _ = run(exe, S, o[:Hq, :Wq].ravel())
                un2, Go = run(exe, S, o[:Hq, :Wq].ravel(), repair=True)
            except Exception:
                stat[k]["verdict_wrong"] += 1; stat[k]["cases"] += 1; continue
            stat[k]["cases"] += 1
            if (un == 0) != truth or un != int(A[:Hq, :Wq].sum()): stat[k]["verdict_wrong"] += 1
            if not np.array_equal(Go, oc[:Hq, :Wq].ravel()): stat[k]["repair_wrong"] += 1
out["burncheck_vs_own"] = stat
if stat["orig"]["verdict_wrong"] or stat["orig"]["repair_wrong"]: fail("burncheck.c disagrees with own implementation")
for k in mutants:
    if k != "orig" and not (stat[k]["verdict_wrong"] or stat[k]["repair_wrong"]): fail(f"mutant {k} not caught")
out["fails_n"] = len(out["fails"])
print(json.dumps(out))
