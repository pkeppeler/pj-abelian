r"""L24: provenance + certificate for U4800.npy (the exact least-action potential U* at W = 4800, quarter).
Produces it with L29's loader from a read-only worktree of L29's branch, then CERTIFIES it independently:
  (1) Lap U = e (the verified identity), with L29's conventions: quarter of the W x H grid, sink outside, reflection
      symmetry across the last row/column (neighbour across the axis = the cell itself);
  (2) admissible: e <= 3; U <= 0;
  (3) least (L29 Lemma 7, Dhar): every cell burns in the burning test on e (a cell burns when e(p) >= its number of
      unburnt neighbours; sink cells count as burnt; the mirror neighbour across an axis is the cell itself).
Usage: python3 ucheck.py L29_WORKTREE OUT.npy
  L29_WORKTREE: `git worktree add --detach DIR origin/claude/line-L29-pieces` (needs numpy, scipy)."""
import sys, os, hashlib
from collections import deque
import numpy as np
wt, out = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(wt, "lines", "L29"))
from common29 import load_identity
eq, U, H, src = load_identity(4800)
np.save(out, U)
Hq, Wq = U.shape
print("source", src, "H", H, "shape", U.shape, U.dtype, "sha256", hashlib.sha256(open(out, "rb").read()).hexdigest())
Up = np.zeros((Hq + 2, Wq + 2), np.int64); Up[1:-1, 1:-1] = U; Up[-1, 1:-1] = U[-1, :]; Up[1:-1, -1] = U[:, -1]
lap = Up[:-2, 1:-1] + Up[2:, 1:-1] + Up[1:-1, :-2] + Up[1:-1, 2:] - 4 * U
ok1 = np.array_equal(lap, eq.astype(np.int64)); ok2 = bool((eq <= 3).all() and (U <= 0).all())
print("(1) Lap U = e:", ok1, " (2) e <= 3 and U <= 0:", ok2)
# (3) burning test
e = eq.astype(np.int64)
unb = np.full((Hq, Wq), 4, np.int64)          # unburnt neighbour count; sink neighbours are burnt
unb[0, :] -= 1; unb[:, 0] -= 1                 # top row and left column touch the sink
burnt = np.zeros((Hq, Wq), bool)
q = deque(zip(*np.nonzero(e >= unb)))
nb = 0
while q:
    r, c = q.popleft()
    if burnt[r, c]: continue
    burnt[r, c] = True; nb += 1
    mirror = []
    if r == Hq - 1: mirror.append((r, c))      # neighbour across the horizontal axis is itself
    if c == Wq - 1: mirror.append((r, c))
    for (rr, cc) in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
        if 0 <= rr < Hq and 0 <= cc < Wq and not burnt[rr, cc]:
            unb[rr, cc] -= 1
            if e[rr, cc] >= unb[rr, cc]: q.append((rr, cc))
    for (rr, cc) in mirror:
        pass                                    # the cell itself is now burnt; nothing else to update
print("(3) burning test: burnt %d of %d cells:" % (nb, Hq * Wq), nb == Hq * Wq)
print("RESULT", "PASS" if ok1 and ok2 and nb == Hq * Wq else "FAIL")
