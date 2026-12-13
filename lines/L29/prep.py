"""Cache the inputs for width W: exact U*, segmentation (scoring + pattern catalogue), continuum piece map."""
import sys, os, pickle, time
from common29 import load_identity, SCR
from seg29 import segment_U
from cont29 import continuum

def segmentation(W, H=None, log=print):
    f = os.path.join(SCR, f"seg_{W}.pkl")
    if os.path.exists(f):
        return pickle.load(open(f, "rb"))
    eq, U, H, src = load_identity(W, H)
    t0 = time.time()
    pats, owner, Ue = segment_U(U, W, H, M=24)
    out = dict(pats=pats, owner=owner, shapeE=Ue.shape, H=H)
    pickle.dump(out, open(f, "wb"))
    log(f"segmentation {W}: {len(pats)} patches, {time.time() - t0:.0f}s")
    return out

if __name__ == "__main__":
    W = int(sys.argv[1])
    what = sys.argv[2] if len(sys.argv) > 2 else "both"
    if what in ("seg", "both"): s = segmentation(W)
    if what in ("cont", "both"):
        eq, U, H, src = load_identity(W)
        continuum(W, H)
