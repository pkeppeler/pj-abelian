"""Map the identity's cap into integer-quadratic pieces: windows where U_id coincides exactly with an
integer quadratic a x(x-1)/2 + b y(y-1)/2 + c x y + alpha x + beta y + gamma (a,b,c,alpha,beta,gamma in Z).
Detect via exact integer second differences being constant on a k x k window."""
import numpy as np, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."))
from sandpile.core import load, exact_U, second_diffs
from collections import Counter
W, H = int(sys.argv[1]), int(sys.argv[2])
a = load(f"/tmp/claude-0/s/341368454067/scratchpad/ids/w{W}_h{H}.raw", W, H)
U = exact_U(a)
dxx, dyy, dxy = second_diffs(U)
from scipy.ndimage import minimum_filter, maximum_filter
k = 5
const = np.ones_like(U, bool)
for d in (dxx, dyy, dxy):
    const &= (minimum_filter(d, k) == maximum_filter(d, k))
cap = 819 if W == 1200 else None
top = slice(0, H // 2)
c = const[top]
print("fraction of top half in constant-integer-Hessian windows:", c.mean().round(4))
from sandpile.core import cap_rows
cr = cap_rows(a)
cc = const[:cr]
print("cap rows", cr, "fraction of cap:", cc.mean().round(4))
cnt = Counter(zip(dxx[:cr][cc], dyy[:cr][cc], dxy[:cr][cc]))
for key, n in cnt.most_common(25):
    print(key, n, round(n / cc.size, 4))
np.save("/tmp/claude-0/s/341368454067/scratchpad/const_%d.npy" % W, const[:cr])
