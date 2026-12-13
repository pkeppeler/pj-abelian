"""Run L31's recursion.py (lines/L31/recursion.py on the orchestrator branch) with ustar_hook replaced by envelopes.
Hooks (V[y, x] = v(x, y) on rows 0..c+2, columns 0..W+1, v = U - X(X - L), the format of L31's hook):
  true    : U* itself (control; must reproduce L31's own result)
  env_gen : min of the exact level-0/1 formulas (P0, P1, Y0, Y1 sub-patches) and the side-wall Farey piece Q(1/2),
            from data/w600_pieces.json, each extended to the whole strip (L31's proposed blind hook)
  env_all : min of all 45 exact records of the W = 600 least solution
The number of rows is taken from the true c in every variant: the hook's shape is the one place recursion.py reads c
from, and only for the printout.
usage: python hook_envelope.py PATH/TO/lines/L31/recursion.py   (from the orchestrator branch)
"""
import sys, importlib.util, json, tempfile
import numpy as np
from common29 import load_identity

exec(open("envelope_test.py").read().split("# which records undercut")[0])   # reuses F, d, gen-free helpers, U, c
spec = importlib.util.spec_from_file_location("rec", sys.argv[1]); rec = importlib.util.module_from_spec(spec); spec.loader.exec_module(rec)
L_ = W + 1


def to_V(G):
    """quarter array (rows Y-1, cols X-1, X <= Wq) -> L31's V (rows y = 0..c+2, cols x = 0..W+1), mirrored in x."""
    v = G - (X * (X - L_))
    full = np.zeros((c + 3, W + 2), np.int64)
    xs = np.arange(1, W + 1); xq = np.minimum(xs, W + 1 - xs)          # mirror column
    full[1:c + 3, 1:W + 1] = v[0:c + 2, xq - 1]
    full[0, 1:W + 1] = xs * (W + 1 - xs)
    return full


gen = [i for i, r in enumerate(d["pieces"]) if r["A"] in (["2", "1", "0"], ["2", "1", "-1"], ["1", "2", "0"], ["1", "2", "-1"], ["2", "1/4", "-1/2"])]
hooks = {"true": U, "env_gen": np.min([F[i] for i in gen], axis=0), "env_all": np.min(F, axis=0)}
for nm, G in hooks.items():
    Vh = to_V(G)
    rec.ustar_hook = lambda W_, wd, Vh=Vh: Vh
    print("=== hook:", nm, flush=True)
    sv = rec.main(W, tempfile.mkdtemp())

# Blind per-candidate variant: for each candidate (P0, P1, Y1) cell triple the hook is the min of THOSE THREE ladder
# formulas only (L31's convention, checked against U* at W = 600: P_k(x, y) = (W+1) x + a x + b y + e + y(y-1)/2 - k x y;
# Y_k = (W+1) x + a x + b y + e - x(x-1)/2 + y^2 - k x y), row 0 = g. No U*, no hs.c, no true record enters.
spec2 = importlib.util.spec_from_file_location("rec2", __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "l31_recursion_cand.py"))
rec2 = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(rec2)
def cand_hook(W_, P0, P1, Y1, Hh, Wp):
    yy, xx = np.mgrid[0:Hh, 0:Wp]
    def P(cell, k): a, b, e = cell; return (W_ + 1) * xx + a * xx + b * yy + e + yy * (yy - 1) // 2 - k * xx * yy
    def Yk(cell, k): a, b, e = cell; return (W_ + 1) * xx + a * xx + b * yy + e - xx * (xx - 1) // 2 + yy * yy - k * xx * yy
    V = np.minimum(np.minimum(P(P0, 0), P(P1, 1)), Yk(Y1, 1))
    V = np.minimum(V, np.minimum(xx * (W_ + 1 - xx), (W_ + 1 - xx) * xx))  # never above the row-0 data g
    V[0, :] = xx[0] * (W_ + 1 - xx[0]); V[:, 0] = 0; V[:, -1] = 0
    return V
rec2.CAND_HOOK = cand_hook
rec2.ustar_hook = lambda W_, wd, Vh=to_V(U): Vh     # only used for the array shape (rows = true c + 3)
print("=== hook: per-candidate blind envelope (P0, P1, Y1 formulas only)", flush=True)
rec2.main(W, tempfile.mkdtemp())
