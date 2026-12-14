from lib import *
import json, collections
cw = load_cw()
bb = {W: (math.isqrt(8 * (r['MY'] + r['ydef']) + 1) - 1) // 2 for W, r in cw.items()}
u2 = [W for W in range(2, 3801) if cw[W]['c'] - cw[W - 1]['c'] == 2]; d2 = [W for W in range(2, 3801) if bb[W] - bb[W - 1] == -2]
print('u=2 at', u2, '; b drops by 2 at', d2, '; b drops by >2:', [W for W in range(2, 3801) if bb[W] - bb[W - 1] < -2])
print('b step outside {0,1,2} at even W (W>=200):', [W for W in range(200, 3801, 2) if bb[W] - bb[W - 1] not in (0, 1, 2)], ' outside {-1,0,1} at odd W:', [W for W in range(201, 3801, 2) if bb[W] - bb[W - 1] not in (-1, 0, 1)])
d = np.load('base.npz'); Ws, err, yd, pd, c, b = [d[k] for k in 'Ws err yd pd c b'.split()]
Sig = np.load('base2.npz')['Sig']; par = Ws % 2; x = np.load('x.npy')
mu = np.where(par == 0, Sig[par == 0].mean(), Sig[par == 1].mean()); eta = Sig - mu
i = 3118 - 200; m = (par == 0) & (Ws >= 1300)
print('eta(3118) = %.3f: rank among even W >= 1300: %d of %d from the top' % (eta[i], (eta[m] > eta[i]).sum() + 1, m.sum()))
print('widths with pdef = b+1 (W>=200):', Ws[pd == b + 1].tolist())
sets = {int(k): v.split(':')[0] for k, v in json.load(open('l31_sets.json')).items()}
st = np.array([sets.get(int(W), 'none') for W in Ws]); fl = 1 - pd / (c + 1)
band = (x >= -0.14) & (x < 0.11)
for k in ('pinned', 'sep_right', 'undecided', 'skipped'):
    mm = st == k
    print(f'{k}: n {mm.sum()}; fl hist (7 bins 0..0.7+): {np.histogram(fl[mm], bins=[0, .1, .2, .3, .4, .5, .6, 1.01])[0].tolist()}; ydef>0 share {(yd[mm] > 0).mean():.2f}; in band {band[mm].sum()}, x<0 in band {(band & (x < 0))[mm].sum()}, exceptions {(err[mm] != 0).sum()} (+1: {(err[mm] == 1).sum()}, -1: {(err[mm] == -1).sum()})')
print('undecided & exception:', Ws[(st == 'undecided') & (err != 0)].tolist())
# P1 on L31-undecided, all W>=60 in table
print('P1 wrong on undecided (W 200..2964):', ((st == 'undecided') & (err != 0)).sum(), 'of', (st == 'undecided').sum())
