"""L17: the constructed pillar-regime u* against L5's measured data (exact integer piece fits on verified identities).
Inputs (read-only): lines/L5/corner*.json (pillar corner XL, YT in cells), lines/L5/seam_vs_rho_{2400,4800}.json
(seam S and int S at c = -1, -2, -3 from the P_n / Y_n fits).  No fitting: every prediction is the closed form.
Log: compare_L5.log
"""
import json, glob, os
import numpy as np
from l17core import *
HERE = os.path.dirname(os.path.abspath(__file__)); L5 = os.path.join(HERE, '..', 'L5')
out = open(os.path.join(HERE, 'compare_L5.log'), 'w')
def log(*a):
    s = ' '.join(str(x) for x in a); print(s); out.write(s + '\n')

# ---- pillar corner ----
rows = {}
for f in sorted(glob.glob(os.path.join(L5, 'corner*.json'))):
    for r in json.load(open(f)):
        if r['XL'] is None: continue
        rows[(r['W'], r['H'])] = r
# L5's own wall-law residual (XL^2 - YT^2) - (H1^2 - W1^2)/4, in units of 2 XL cells, flags failed piece fits
flag = {k: r for k, r in rows.items() if abs(r['wall']) / (2 * r['XL']) > 3}
for k in flag: rows.pop(k)
log(f'1. Pillar corner: {len(rows)} verified identities (W x H, H >= W). Prediction XL = xiL(rho) W1, YT = etaT(rho) W1,')
log('   rho = H1/W1, xiL = [(1+rho)/tau + tau(rho-1)]/4, etaT = [(1+rho)/tau - tau(rho-1)]/4 (closed form, no fit).')
log(f'   excluded {len(flag)} entries whose L5 wall-law residual exceeds 3 cells (failed centre fit, not a pillar corner):')
for (W, H), r in sorted(flag.items()):
    W1, H1 = W + 1., H + 1.; xl, et = pillar_corner(H1 / W1)
    log(f'     {W} x {H}: L5 XL {r["XL"]:.1f} YT {r["YT"]:.1f} box {r["box"]}, wall residual {r["wall"] / (2 * r["XL"]):.0f} cells; prediction XL {xl * W1:.2f} YT {et * W1:.2f}')
log('     (re-measured on freshly generated identities with fresh_check.py: see fresh_check.log)')
log('   residuals in cells (meas - pred):')
byW = {}
for (W, H), r in sorted(rows.items()):
    W1, H1 = W + 1., H + 1.; rho = H1 / W1
    xl, et = pillar_corner(rho)
    dx, dy = r['XL'] - xl * W1, r['YT'] - et * W1
    byW.setdefault(W, []).append((rho, dx, dy))
for W, L in sorted(byW.items()):
    L = np.array(L)
    msg = f'   W={W:5d}: n={len(L):2d} rho in [{L[:,0].min():.3f}, {L[:,0].max():.3f}]  dXL mean {L[:,1].mean():+.2f} sd {L[:,1].std():.2f}' \
          f'   dYT mean {L[:,2].mean():+.2f} sd {L[:,2].std():.2f}'
    if len(L) >= 4 and np.ptp(L[:, 0]) > 0.05:
        sx = np.polyfit(L[:, 0], L[:, 1], 1)[0]; sy = np.polyfit(L[:, 0], L[:, 2], 1)[0]
        msg += f'   slope vs rho (cells per unit rho): XL {sx:+.2f}, YT {sy:+.2f}'
    log(msg)
sq = sorted((W, x[1]) for W, L in byW.items() for x in L if abs(x[0] - 1) < 1e-12 and W >= 1000)
Wq = np.array([w for w, _ in sq], float); dq = np.array([d for _, d in sq])
A = np.stack([Wq + 1, (Wq % 2 == 0) * 1., (Wq % 2 == 1) * 1.], 1)
sol, res_, *_ = np.linalg.lstsq(A, dq, rcond=None)
rr = dq - A @ sol; sig = np.sqrt(rr @ rr / (len(dq) - 3) * np.linalg.inv(A.T @ A)[0, 0])
log(f'   squares W >= 1000 (n = {len(dq)}): residual = s W1 + b_parity: s = {sol[0]:+.2e} +- {sig:.1e} per cell '
    f'(i.e. x0_meas - 1/(2tau); pull {sol[0] / sig:+.2f}), b_even {sol[1]:+.2f}, b_odd {sol[2]:+.2f} cells, rms {np.sqrt(np.mean(rr**2)):.2f}')
allr = np.array([x for L in byW.values() for x in L]); big = np.array([x for W, L in byW.items() if W >= 1000 for x in L])
log(f'   all: max |dXL| {np.abs(allr[:,1]).max():.2f}, max |dYT| {np.abs(allr[:,2]).max():.2f} cells;  W >= 1000: max {np.abs(big[:,1:]).max():.2f} cells')
# x0 and rates from the W = 4800 and 2400 sweeps (measured, compared with the closed form)
for W in (2400, 4800):
    L = [(r['H'] + 1.) / (W + 1.) for (w, h), r in rows.items() if w == W]
    if len(L) < 3: continue
    rr = [(rho, rows[(W, int(round(rho * (W + 1) - 1)))]) for rho in sorted(L)]
    rho = np.array([x[0] for x in rr]); XL = np.array([x[1]['XL'] for x in rr]) / (W + 1.); YT = np.array([x[1]['YT'] for x in rr]) / (W + 1.)
    wr = np.polyfit(rho, 1 - 2 * XL, 1)[0]; hr = np.polyfit(rho, rho - 2 * YT, 1)[0]
    x0 = (XL + YT) / (1 + rho)
    log(f'   W={W}: measured width rate {-wr:.5f} (pred {(1 + TAU**2) / (2 * TAU):.5f}), height rate {hr:.5f} (pred {1 + (TAU**2 - 1) / (2 * TAU):.5f}); '
        f'x0 over the sweep {x0.min():.6f}..{x0.max():.6f} (pred 1/(2tau) = {1 / (2 * TAU):.6f}, one cell {1 / (W + 1) / (1 + rho.mean()):.1e})')

# ---- seam at integer levels ----
log('\n2. Seam at c = -1, -2, -3 vs rho (L5 seam_vs_rho): (meas - pred) x W1, in cells')
for W in (2400, 4800):
    d = json.load(open(os.path.join(L5, f'seam_vs_rho_{W}.json')))
    for e in d:
        rho = e['rho']; X0, Y0 = pillar_amps(rho); s = Seam(X0, Y0, 2)
        parts = []
        for n in (1, 2, 3):
            if str(n) not in e: continue
            k, sx, se, ix, ie, R = s.at(-n)
            pred = np.array([sx, se, ix, ie]); meas = np.array(e[str(n)])
            parts.append(' '.join(f'{v:+5.1f}' for v in (meas - pred) * (W + 1)))
        log(f'   W={W} rho={rho:.4f}: ' + ' | '.join(parts) + '   [S_xi S_eta I_xi I_eta per level]')
log('\n3. Model parameters: tau = %.10f, x0 = 1/(2tau) = %.7f, rho* = %.7f, beta = %.7f' % (TAU, 1 / (2 * TAU), RHOSTAR, BETA))
out.close()
