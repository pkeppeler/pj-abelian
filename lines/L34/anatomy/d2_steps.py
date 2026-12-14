from lib import *
import collections
d = np.load('base.npz'); Ws, s, t, phi, psi, err, yd, pd, c, b, R, MY, delta, pred = [d[k] for k in 'Ws s t phi psi err yd pd c b R MY delta pred'.split()]
par = Ws % 2; sig = b + c - (yd > 0) - (pd > 0); L = Ws + 1
for name, v in (('b', b), ('sigma = b+c-[yd>0]-[pd>0]', sig), ('b+c', b + c), ('c', c)):
    dv = v[1:] - v[:-1]
    print(name, 'step by parity of W: even', dict(sorted(collections.Counter(dv[par[1:] == 0].tolist()).items())), ' odd', dict(sorted(collections.Counter(dv[par[1:] == 1].tolist()).items())))
    dv2 = v[2:] - v[:-2]
    print('    two-step:', dict(sorted(collections.Counter(dv2.tolist()).items())))
# joint (db, yd before >0, yd after >0) for odd W
db = b[1:] - b[:-1]
print('odd W: (db, [yd(W-1)>0], [yd(W)>0]):', dict(sorted(collections.Counter(zip(db[par[1:] == 1].tolist(), (yd[:-1] > 0)[par[1:] == 1].tolist(), (yd[1:] > 0)[par[1:] == 1].tolist())).items())))
print('even W: (db, [yd(W-1)>0], [yd(W)>0]):', dict(sorted(collections.Counter(zip(db[par[1:] == 0].tolist(), (yd[:-1] > 0)[par[1:] == 0].tolist(), (yd[1:] > 0)[par[1:] == 0].tolist())).items())))
# by 900-blocks: counts of db=+2 (even), db = -1/0 (odd)
for lo in range(200, 3800, 600):
    m = (Ws[1:] > lo) & (Ws[1:] <= lo + 600)
    print(f'  W {lo+1}..{lo+600}: even-W db {dict(sorted(collections.Counter(db[m & (par[1:]==0)].tolist()).items()))} odd-W db {dict(sorted(collections.Counter(db[m & (par[1:]==1)].tolist()).items()))}')
# real-valued step of bt
bt = np.sqrt(2 * MY + 0.25) - 0.5
dbt = bt[1:] - bt[:-1]
for p in (0, 1):
    v = dbt[par[1:] == p]
    print(f'parity {p}: d triroot(MY): min {v.min():.4f} max {v.max():.4f}; count at min-cap (<= -0.99): {(v <= -0.99).sum()}; hist', np.histogram(v, bins=np.arange(-2.25, 2.26, 0.25))[0].tolist())
# where b - beta L extremes
x_ = b - beta * L
for p in (0, 1): print(f'parity {p}: b - beta L in [{x_[par==p].min():.3f},{x_[par==p].max():.3f}]; at W=3118: {x_[3118-200]:.3f}; top5 even:', sorted(zip(np.round(x_[par==p],3).tolist(), Ws[par==p].tolist()))[-5:])
