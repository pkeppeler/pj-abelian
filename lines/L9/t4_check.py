"""Numerical check of T4 (lines/L9/NOTES.md sec. 1).

For each W: v_inf = least integer v >= 0, Lap v <= 1 on the half-strip (top data g = x(W+1-x)),
c = last row with v_inf != 0. Then for H around 2c+2 compute the identity independently with
solver/brute ((6 - stab 6) stab, idempotence + burning test), its exact integer potential U, and check
  * H <= 2c+1: no row with U = B;
  * H >= 2c+2: U = B + v_inf(y) + v_inf(H+1-y) exactly; rows with U = B are exactly c+1..H-c;
  * rows of e that are all 2: exactly c+2..H-c-1 (empty for H <= 2c+2);
  * sandpile.core.cap_rows (brief's cap convention) = c+1 when the band exists.
usage: python lines/L9/t4_check.py W1 W2 ...
"""
import json, os, subprocess, sys, tempfile
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from sandpile.core import exact_U, cap_rows, lap

HERE = os.path.dirname(os.path.abspath(__file__))
BRUTE = os.path.join(HERE, "..", "..", "solver", "brute")
HALF = os.path.join(HERE, "halfstrip")


def v_inf(W):
    D = int(0.75 * (W + 1)) + 10
    with tempfile.NamedTemporaryFile(suffix=".i32") as f:
        subprocess.run([HALF, str(W), str(D), f.name], check=True)
        v = np.fromfile(f.name, np.int32).reshape(D, W).astype(np.int64)
    nz = np.nonzero(v.any(axis=1))[0]
    c = int(nz[-1]) + 1 if len(nz) else 0  # rows are 1-based
    assert c < D - 2, "truncation too shallow"
    assert np.all(v.any(axis=1)[:c]), "zero row inside the cap"
    # sanity: v >= 0 and Lap v <= 1 with top data g
    g = np.arange(1, W + 1) * (W - np.arange(1, W + 1) + 1)
    P = np.zeros((D + 2, W + 2), np.int64); P[1:-1, 1:-1] = v; P[0, 1:-1] = g
    L = P[:-2, 1:-1] + P[2:, 1:-1] + P[1:-1, :-2] + P[1:-1, 2:] - 4 * v
    assert v.min() >= 0 and L.max() <= 1
    return v, c


def identity(W, H):
    with tempfile.NamedTemporaryFile(suffix=".raw") as f:
        r = subprocess.run([BRUTE, str(W), str(H), f.name], capture_output=True, text=True)
        assert r.returncode == 0 and "PASS" in r.stdout and "FAIL" not in r.stdout, r.stdout
        return np.fromfile(f.name, np.uint8).reshape(H, W).astype(np.int64)


def check(W, extra=()):
    v, c = v_inf(W)
    D = v.shape[0]
    x = np.arange(1, W + 1)
    B = x * (x - W - 1)
    out = {"W": W, "c": c, "last_row_max": int(v[c - 1].max()), "H": {}}
    for H in sorted(set([2 * c - 1, 2 * c, 2 * c + 1, 2 * c + 2, 2 * c + 3, 2 * c + 4, *extra])):
        e = identity(W, H)
        U = exact_U(e)
        vH = U - B[None, :]
        assert vH.min() >= 0  # Le Borgne-Rossin
        zero_rows = [y + 1 for y in range(H) if not vH[y].any()]
        two_rows = [y + 1 for y in range(H) if np.all(e[y] == 2)]
        rec = {"zero_rows": [zero_rows[0], zero_rows[-1], len(zero_rows)] if zero_rows else [],
               "two_rows": [two_rows[0], two_rows[-1], len(two_rows)] if two_rows else [],
               "cap_rows": cap_rows(e.astype(np.uint8))}
        if H >= 2 * c + 2:
            pred = np.zeros((H, W), np.int64)
            k = min(H, D)
            pred[:k] += v[:k]
            pred[H - k:] += v[:k][::-1]
            rec["exact_sum_formula"] = bool(np.array_equal(vH, pred))
            assert rec["exact_sum_formula"]
            assert zero_rows == list(range(c + 1, H - c + 1))
            assert two_rows == list(range(c + 2, H - c))
            if H >= 2 * c + 3:
                assert rec["cap_rows"] == c + 1
        else:
            assert zero_rows == [], (W, H, zero_rows)
            # the top cap of the H x W identity dominates v_inf (domain monotonicity)
            k = min(H, D)
            assert np.all(vH[:k] >= v[:k]) and np.all(vH[H - k:] >= v[:k][::-1])
        out["H"][H] = rec
        print(W, H, rec, flush=True)
    return out


if __name__ == "__main__":
    res = [check(int(a)) for a in sys.argv[1:]]
    with open(os.path.join(HERE, "t4_check.json"), "w") as f:
        json.dump(res, f, indent=1)
