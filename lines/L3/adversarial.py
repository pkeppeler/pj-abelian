"""Global-uniqueness probe. For a single unit-interval subtree (r=1) with fixed root aspect ratio, the root t is a
function Phi^d of the depth-d leaf values. If sup over a large leaf set K of |log Phi^d(K)/tau| -> 0, then every
bounded exact solution whose node values lie in K has t = tau at the root (its depth-d values are in K for all d).
We sample K adversarially: constants, log-uniform random, alternating extremes, half/half, and a random search that
maximises the root deviation. Also records how often a node has more than one admissible root."""
import numpy as np, warnings, json, sys; warnings.filterwarnings("ignore")
from seam_solver import Subtree, TAU, node_F
def root_t(depth, leaves, rho):
    st = Subtree(depth, leaves); t0, it, ok = st.solve(rho); return t0, ok
def leafsets(depth, lo, hi, rng):
    n = 2**depth; L = {}
    for c in np.exp(np.linspace(np.log(lo), np.log(hi), 7)): L[f"const {c:.3g}"] = np.full(n, c)
    for k in range(6): L[f"random#{k}"] = np.exp(rng.uniform(np.log(lo), np.log(hi), n))
    L["alternate lo/hi"] = np.where(np.arange(n) % 2 == 0, lo, hi); L["alternate hi/lo"] = np.where(np.arange(n) % 2 == 0, hi, lo)
    L["left lo right hi"] = np.where(np.arange(n) < n//2, lo, hi); L["left hi right lo"] = np.where(np.arange(n) < n//2, hi, lo)
    return L
if __name__ == "__main__":
    lo, hi = float(sys.argv[1]), float(sys.argv[2]); rng = np.random.default_rng(0); out = {}
    for rho in (0.1, 0.77, 3.0):
        for depth in (1, 2, 3, 4, 6):
            devs = []; nbad = 0
            for name, lv in leafsets(depth, lo, hi, rng).items():
                t, ok = root_t(depth, lv, rho); nbad += (not ok)
                if ok: devs.append(abs(np.log(t/TAU)))
            # random search maximising the root deviation (coordinate-wise flips between lo and hi)
            best = 0.0
            for trial in range(3):
                lv = np.exp(rng.uniform(np.log(lo), np.log(hi), 2**depth))
                t, ok = root_t(depth, lv, rho)
                if not ok: continue
                cur = abs(np.log(t/TAU))
                for sweep in range(2 if depth <= 6 else 1):
                    for i in rng.permutation(2**depth)[:min(32, 2**depth)]:
                        for newv in (lo, hi):
                            lv2 = lv.copy(); lv2[i] = newv
                            t2, ok2 = root_t(depth, lv2, rho)
                            if ok2 and abs(np.log(t2/TAU)) > cur: lv, cur = lv2, abs(np.log(t2/TAU))
                best = max(best, cur)
            out[f"rho={rho},depth={depth}"] = dict(max_sampled=max(devs) if devs else None, max_search=best, nodes_not_ok=nbad)
            print(f"leaves in [{lo},{hi}] rho {rho:4.2f} depth {depth}: max |log t_root/tau| sampled {max(devs) if devs else float('nan'):.3e}, adversarial {best:.3e}, "
                  f"leaf sets with a non-admissible node {nbad}", flush=True)
    json.dump(out, open(f"adversarial_{lo}_{hi}.json", "w"), indent=1)
