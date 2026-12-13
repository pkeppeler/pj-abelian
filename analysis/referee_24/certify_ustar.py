"""R23 (referee_24 sec. 12): independent certificate that the comparison target of idfree.py is U*.
Reads the brute-force identity file (H x W uint8, as cached by common29.brute_full) and, with code written here:
  1. U = rint(Poisson(e)) on the FULL grid (own DST solve), check Lap U == e exactly (integer potential, 0 on sink);
  2. Lap U <= 3 (admissible);
  3. own Dhar burning on e = Lap U, full grid: every cell burns.
By Lemma 7 (PIECES.md sec. 1, refereed in referee_24 sec. 3), 1-3 imply U = U*. Then compares with
common29.load_identity's quarter U (what idfree.py compares against).
usage: python3 certify_ustar.py BRUTE_RAW W H   (cwd lines/L29 for the load_identity comparison; L29_SCRATCH set)
"""
import sys, os, json
import numpy as np
from scipy import fft
raw, W, H = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
e = np.fromfile(raw, np.uint8).reshape(H, W).astype(np.int64)
ky = 2 * np.cos(np.pi * np.arange(1, H + 1) / (H + 1)) - 2
kx = 2 * np.cos(np.pi * np.arange(1, W + 1) / (W + 1)) - 2
U = np.rint(fft.idstn(fft.dstn(e.astype(float), type=1) / (ky[:, None] + kx[None, :]), type=1)).astype(np.int64)
def lap(U):
    L = -4 * U.copy(); L[1:] += U[:-1]; L[:-1] += U[1:]; L[:, 1:] += U[:, :-1]; L[:, :-1] += U[:, 1:]; return L
ok_pot = bool(np.array_equal(lap(U), e))
ok_adm = bool((e <= 3).all())
# Dhar burning, own implementation (queue)
un = np.full((H, W), 4, np.int64); un[0] -= 1; un[-1] -= 1; un[:, 0] -= 1; un[:, -1] -= 1
burnt = e >= un
from collections import deque
q = deque(map(tuple, np.argwhere(burnt)))
while q:
    y, x = q.popleft()
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        yy, xx = y + dy, x + dx
        if 0 <= yy < H and 0 <= xx < W and not burnt[yy, xx]:
            un[yy, xx] -= 1
            if e[yy, xx] >= un[yy, xx]:
                burnt[yy, xx] = True; q.append((yy, xx))
ok_burn = bool(burnt.all())
out = dict(W=W, H=H, potential_exact=ok_pot, admissible=ok_adm, all_burn=ok_burn, U_min=int(U.min()),
           symmetric=bool(np.array_equal(e, e[::-1]) and np.array_equal(e, e[:, ::-1])))
try:
    sys.path.insert(0, os.getcwd())
    from common29 import load_identity
    eq, Uq, H_, src = load_identity(W, H)
    out["load_identity_quarter_equals_own_U"] = bool(np.array_equal(Uq, U[:Uq.shape[0], :Uq.shape[1]]))
    out["load_identity_source"] = src
except Exception as ex:
    out["load_identity_error"] = str(ex)[:100]
print(json.dumps(out))
