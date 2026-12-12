import sys, numpy as np
sys.path.insert(0, __import__("os").path.dirname(__file__) + "/../..")
from sandpile.core import load, exact_U
W, H, src, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
U = exact_U(load(src, W, H)); L = W + 1
np.save(out, U[:int(0.5*L), :int(0.66*L)].copy()); print(W, "ok")
