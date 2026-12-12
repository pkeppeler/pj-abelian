"""Wide leaf range [0.5, 20]: sampled leaf sets only (no search), depth 1..6, three root aspect ratios.
Non-admissible sets (some node has no parent t with sigma in (0,1)) are counted and excluded."""
import numpy as np, warnings; warnings.filterwarnings("ignore")
import seam_solver as S
from adversarial import leafsets
rng = np.random.default_rng(5)
for rho in (0.1, 0.77, 3.0):
    for depth in (1, 2, 3, 4, 6):
        devs, bad = [], 0
        for name, lv in leafsets(depth, 0.5, 20.0, rng).items():
            st = S.Subtree(depth, lv); t, it, ok = st.solve(rho, maxit=60)
            if ok: devs.append(abs(np.log(t/S.TAU)))
            else: bad += 1
        print(f"leaves in [0.5,20] rho {rho:4.2f} depth {depth}: admissible sets {len(devs)}, non-admissible {bad}, max |log t_root/tau| {max(devs):.3e}", flush=True)
