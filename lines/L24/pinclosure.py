r"""L24 (LAP 13.11): the pinning closure of a contact pair of wall records.
A0 = owned cells of records (i, j). Repeat: every p in A with e(p) + out_A(p) >= 4 whose outside neighbours include a
GRID cell gets all its outside grid neighbours added to A (free cells and other records alike: L29's full system).
Stop when every failing cell's outside neighbours are sink cells only. Reports |A_final|, the records it absorbed
(with owned-cell overlap), the unowned (free) cells absorbed, the sink sides of the final failures, and the bounding
box. Quarter with reflection across the symmetry axes (even or odd W, H): a neighbour across an axis is its mirror cell.
Usage: python3 pinclosure.py patches.json owner.npz U.npy [max_pairs]"""
import sys, json
import numpy as np
from collections import deque, Counter
from fractions import Fraction as F
P = json.load(open(sys.argv[1])); W = P['meta']['W']; H = P['meta']['H']; P = P['pieces']
own = np.load(sys.argv[2])['owner']; U = np.load(sys.argv[3]); Hq, Wq = U.shape
# mirror across the symmetry axes: full-grid column cc >= Wq is column (W-1) - cc, row rr >= Hq is row (H-1) - rr
mc = (W - 1) - Wq; mr = (H - 1) - Hq
Up = np.zeros((Hq + 2, Wq + 2), np.int64); Up[1:-1, 1:-1] = U; Up[-1, 1:-1] = U[mr, :]; Up[1:-1, -1] = U[:, mc]
e = Up[:-2, 1:-1] + Up[2:, 1:-1] + Up[1:-1, :-2] + Up[1:-1, 2:] - 4 * U
co = lambda r: [F(x) for x in r['A']] + [F(x) for x in r['beta']] + [F(r['gamma'])]
def nbrs(r, c):
    out = []
    for rr, cc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
        if rr < 0: out.append(('sinkT', None))
        elif cc < 0: out.append(('sinkL', None))
        elif rr >= Hq: out.append(('grid', (mr, cc)))
        elif cc >= Wq: out.append(('grid', (rr, mc)))
        else: out.append(('grid', (rr, cc)))
    return out
def closure(A0):
    A = A0.copy()
    def fails(r, c):
        o = sum(1 for (t, q) in nbrs(r, c) if t.startswith('sink') or (t == 'grid' and not A[q]))
        return e[r, c] + o >= 4
    q = deque(zip(*np.nonzero(A)))
    inq = A.copy()
    while q:
        r, c = q.popleft(); inq[r, c] = False
        if not A[r, c] or not fails(r, c): continue
        for (t, qq) in nbrs(r, c):
            if t == 'grid' and not A[qq]:
                A[qq] = True
                for (t2, q2) in nbrs(*qq) + [('grid', qq)]:
                    if t2 == 'grid' and A[q2] and not inq[q2]: q.append(q2); inq[q2] = True
    sides = Counter()
    for r, c in zip(*np.nonzero(A)):
        if fails(r, c):
            for (t, qq) in nbrs(r, c):
                if t.startswith('sink'): sides[t] += 1
    return A, sides
wall = [i for i, r in enumerate(P) if F(r['A'][0]) == 2 and r['bbox_rowcol'][2] <= 30]
ladder = {}
for i in wall:
    a, b, c = [F(x) for x in P[i]['A']]
    if b == 1 and all(F(v) == 0 for v in P[i]['p'].values()) and c <= 0: ladder.setdefault(int(-c), []).append(i)
pmin = {i: min(F(v) for v in P[i]['p'].values()) for i in wall}
def zs(i, j):
    a1, b1, c1, x1, y1, g1 = co(P[i]); a2, b2, c2, x2, y2, g2 = co(P[j])
    if c1 == c2: return False
    Yc = -(x1 - x2) / (c1 - c2)
    return (b1 - b2) / 2 * Yc * Yc + (y1 - y2) * Yc + (g1 + pmin[i]) - (g2 + pmin[j]) == 0
maxp = int(sys.argv[4]) if len(sys.argv) > 4 else 99
print("W =", W, "quarter", (Hq, Wq))
for k in sorted(ladder):
    if k + 1 not in ladder: continue
    done = 0
    for i in ladder[k]:
        for j in ladder[k + 1]:
            if done >= 1 or not zs(i, j): continue
            done += 1
            A0 = (own == i) | (own == j)
            A, sides = closure(A0)
            recs = Counter(own[A]); free = int(recs.pop(-1, 0))
            absorbed = {int(r_): n for r_, n in recs.items() if r_ not in (i, j)}
            lev = sorted({int(-F(P[r_]['A'][2])) for r_ in absorbed if F(P[r_]['A'][0]) == 2 and F(P[r_]['A'][1]) == 1})
            rows, cols = np.nonzero(A)
            print("pair P%d (#%d) - P%d (#%d): |A0| = %d, |A_final| = %d (%.1f%% of quarter); free cells absorbed %d; other records touched %d (ladder levels %s); final failures by sink side %s; bbox rows %d-%d cols %d-%d" % (
                k, i, k + 1, j, int(A0.sum()), int(A.sum()), 100.0 * A.sum() / A.size, free, len(absorbed), lev, dict(sides), rows.min(), rows.max(), cols.min(), cols.max()), flush=True)
