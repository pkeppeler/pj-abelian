"""Exact quarter potential U of a verified L1 identity, cropped to the gap window, saved to the scratch dir.
U is the minimal integer function with Lap U = e (exactness checked: Lap(rint(Poisson(e))) == e on the quarter).
Crop: xi in [0.10, 0.50], eta in [0.15, 0.52] (cols X = x + 1, rows Y = y + 1, xi = X/L, eta = Y/L).
Usage: python3 getU.py W [outdir]"""
import sys, os, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, REPO); sys.path.insert(0, os.path.join(REPO, "lines", "L1"))
from sandpile.core import load  # noqa
from qpipe import quarter_poisson, lap_quarter, qdims  # noqa

CROP = (0.10, 0.50, 0.15, 0.52)


def crop_box(W):
    L = W + 1
    x0, x1, y0, y1 = (int(np.floor(CROP[0] * L)), int(np.ceil(CROP[1] * L)), int(np.floor(CROP[2] * L)), int(np.ceil(CROP[3] * L)))
    Wq, Hq = qdims(W, int(round(1.5 * W)))
    return max(x0, 0), min(x1, Wq), y0, y1


def find(W):
    for d in (os.path.join(REPO, "lines", "L1", "data"),):
        for f in os.listdir(d):
            if f.startswith(f"w{W}_h"):
                return os.path.join(d, f), int(f.split("_h")[1].split(".")[0])
    raise FileNotFoundError(W)


def main():
    W = int(sys.argv[1]); out = sys.argv[2] if len(sys.argv) > 2 else os.environ.get("L18_WORK", ".")
    path, H = find(W); Wq, Hq = qdims(W, H)
    t = time.time()
    eq = load(path, Wq, Hq)
    U = np.rint(quarter_poisson(eq, W, H)).astype(np.int64)
    ok = np.array_equal(lap_quarter(U, W, H), eq.astype(np.int64))
    print(f"W={W} H={H} quarter {Hq}x{Wq} exact={ok} {time.time() - t:.0f}s", flush=True)
    assert ok
    x0, x1, y0, y1 = crop_box(W)
    np.savez(os.path.join(out, f"U{W}.npz"), U=U[y0:y1, x0:x1], e=eq[y0:y1, x0:x1], x0=x0, y0=y0, W=W, H=H)


if __name__ == "__main__":
    main()
