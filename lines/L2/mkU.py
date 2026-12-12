"""Exact integer potential of a verified identity, cropped to the top-left cap region. Saves int64 .npy."""
import sys, time, numpy as np
sys.path.insert(0, __import__("os").path.dirname(__file__) + "/../..")
from sandpile.core import load, exact_U
W, H, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
t0 = time.time()
e = load(f"data/identities/w{W}_h{H}.2bit.xz", W, H)
U = exact_U(e); del e
L = W + 1
np.save(out, U[:int(0.5*L), :int(0.66*L)].copy())
print(W, "done", time.time()-t0, "s; U min", U.min())
