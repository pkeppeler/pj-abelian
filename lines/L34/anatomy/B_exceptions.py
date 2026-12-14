"""Part B (post hoc): the exceptions of P1 on 200..3800. Output: B_out.txt, exceptions.tsv"""
from lib import *
import collections, json
out = open('B_out.txt', 'w')
def P(*a):
    print(*a); print(*a, file=out)
d = np.load('base.npz'); Ws, s, t, phi, psi, err, yd, pd, c, b, R, MY, delta, pred = [d[k] for k in 'Ws s t phi psi err yd pd c b R MY delta pred'.split()]
Sig = np.load('base2.npz')['Sig']; par = Ws % 2; L = Ws + 1; x = np.load('x.npy'); eps = np.load('eps.npy')
mu = np.where(par == 0, Sig[par == 0].mean(), Sig[par == 1].mean()); eta = Sig - mu
E = err != 0
P(f'E: {E.sum()} of {len(Ws)} ({E.mean():.4f}); errors c - P1: {dict(collections.Counter(err[E].tolist()))}; by parity (even,odd): +1 {(E&(err==1)&(par==0)).sum()},{(E&(err==1)&(par==1)).sum()}  -1 {(E&(err==-1)&(par==0)).sum()},{(E&(err==-1)&(par==1)).sum()}')
P('signed P1 phase x of the exceptions: err=+1 in [%.4f, %.4f] (before the P1 step), err=-1 in [%.4f, %.4f] (after it); |x| quantiles 50/90/100%%: %.3f %.3f %.3f' % (
    x[err == 1].min(), x[err == 1].max(), x[err == -1].min(), x[err == -1].max(), *np.quantile(np.abs(x[E]), [.5, .9, 1])))
band = (x >= -0.14) & (x < 0.11)
P(f'band -0.14 <= x < 0.11 holds {band.sum()} widths ({band.mean():.3f}) and all {E.sum()} exceptions; exception rate inside {E[band].mean():.3f}')
P('exception rate by x (bins of 0.02, both parities):')
for lo in np.arange(-0.14, 0.12, 0.02):
    m = (x >= lo) & (x < lo + 0.02); P(f'   [{lo:+.2f},{lo+0.02:+.2f}): {E[m].sum():3d}/{m.sum():3d} = {E[m].mean():.2f}')
for p in (0, 1):
    for e in (1, -1):
        m = (par == p) & (err == e)
        P(f'parity {p} err {e:+d}: n {m.sum()}; delta in [{delta[m].min():.3f},{delta[m].max():.3f}]; phi in [{phi[m].min():.3f},{phi[m].max():.3f}]; psi circular hist (5 bins) {np.histogram(psi[m], bins=5, range=(0,1))[0].tolist()}; ydef>0 share {(yd[m]>0).mean():.2f}; (R-T(c))/(c+1) in [{(1-pd[m]/(c[m]+1)).min():.3f},{(1-pd[m]/(c[m]+1)).max():.3f}]; Sigma-mean in [{eta[m].min():.3f},{eta[m].max():.3f}] mean {eta[m].mean():+.3f}')
# runs and gaps
EW = Ws[E]; gaps = np.diff(EW)
P('gaps between consecutive exceptions: min %d, median %d, mean %.1f, max %d; most common: %s' % (gaps.min(), np.median(gaps), gaps.mean(), gaps.max(), collections.Counter(gaps.tolist()).most_common(8)))
P('consecutive widths both in E:', [(int(a), int(a) + 1) for a, g in zip(EW[:-1], gaps) if g == 1], '; runs of length >= 3: none' if not any((gaps[:-1] == 1) & (gaps[1:] == 1)) else 'runs>=3 exist')
# null for gaps: same-size window of the rotation
Bn = Ws[(x >= -0.035) & (x < 0.0135)]
P(f'   for comparison, the pure rotation set {{-0.035 <= x < 0.0135}} ({len(Bn)} widths) has most common gaps {collections.Counter(np.diff(Bn).tolist()).most_common(8)}')
P('   exceptions per 400 widths (+1/-1): ' + ' '.join(f'{(E&(err==1)&(Ws>=lo)&(Ws<lo+400)).sum()}/{(E&(err==-1)&(Ws>=lo)&(Ws<lo+400)).sum()}' for lo in range(200, 3800, 400)))
# relation to defect classes
P('exception rate by class: ydef=0: %.4f (%d/%d); ydef>0: %.4f (%d/%d)' % (E[yd == 0].mean(), E[yd == 0].sum(), (yd == 0).sum(), E[yd > 0].mean(), E[yd > 0].sum(), (yd > 0).sum()))
P('   inside the band: ydef=0: %.3f; ydef>0: %.3f' % (E[band & (yd == 0)].mean(), E[band & (yd > 0)].mean()))
# margin rule
fl = 1 - pd / (c + 1)       # (R - T(c))/(c+1)
P('margin rules (fl = (R - T(c))/(c+1)):')
for m_ in (0.05, 0.10, 0.14):
    S = fl <= m_; P(f'   fl <= {m_}: {S.sum()} widths, contains {(S & (err == 1)).sum()}/{(err == 1).sum()} of the +1 exceptions; precision {(S & (err == 1)).sum() / S.sum():.3f}')
for m_ in (0.70, 0.68, 0.673):
    S = (fl >= m_); P(f'   fl >= {m_} (pdef within {(1-m_)-beta/h:.3f}(c+1) of its minimum b, or pdef = 0): {S.sum()} widths, contains {(S & (err == -1)).sum()}/{(err == -1).sum()} of the -1 exceptions; precision {(S & (err == -1)).sum() / S.sum():.3f}')
# exact criterion
a = np.where(par == 0, 0.20, 0.01); ell = s - 0.5 + a; xp = (h * L - a) % 1
crit = np.where(xp + ell > 1, 1, np.where(xp + ell <= 0, -1, 0))
P('exact criterion err = +1 iff x\' + l > 1, -1 iff x\' + l <= 0 (x\' = {hL - a}, l = s - 1/2 + a): mismatches with err:', (crit != err).sum())
P('   l = s - 1/2 + a: even mean %.3f sd %.3f, odd mean %.3f sd %.3f' % (ell[par == 0].mean(), ell[par == 0].std(), ell[par == 1].mean(), ell[par == 1].std()))
# Sigma inside the band: does eta separate exceptions from non-exceptions at the same x?
P('inside the band, Sigma - parity mean (eta), by x sign and outcome:')
for name, m in (('x<0, P1 right (c not yet stepped)', band & (x < 0) & ~E), ('x<0, err +1 (stepped early)', band & (x < 0) & E), ('x>=0, P1 right (stepped)', band & (x >= 0) & ~E), ('x>=0, err -1 (late)', band & (x >= 0) & E)):
    P(f'   {name}: n {m.sum()} eta mean {eta[m].mean():+.3f} sd {eta[m].std():.3f} range [{eta[m].min():.3f},{eta[m].max():.3f}]')
# linear discriminant: early step iff eta < A + B x ?
for name, m, e in (('x<0', band & (x < 0), 1), ('x>=0', band & (x >= 0), -1)):
    best = None
    for B in np.arange(-8, 8.01, 0.25):
        z = eta[m] - B * x[m]; lab = (err[m] == e)
        zs = np.sort(z)
        for thr in zs:
            for sgn in (1, -1):
                predlab = (z <= thr) if sgn == 1 else (z > thr)
                w = (predlab != lab).sum()
                if best is None or w < best[0]: best = (w, B, thr, sgn)
    P(f'   best linear cut on (x, eta) for {name}: misclassified {best[0]} of {m.sum()} (exceptions there: {(err[m]==e).sum()});  rule: exception iff eta - ({best[1]:+.2f})x {"<=" if best[3]==1 else ">"} {best[2]:+.3f}')
# L31 sets (W <= 2964)
sets = {int(k): v for k, v in json.load(open('l31_sets.json')).items()}
l31 = load_l31()
m2 = Ws <= 2964
st = np.array([sets.get(int(W), 'none').split(':')[0] for W in Ws])
P(f'\nL31 (W 200..2964): {m2.sum()} widths, {E[m2].sum()} exceptions')
for k in ('skipped', 'pinned', 'sep_right', 'undecided'):
    mm = m2 & (st == k); P(f'   L31 status {k}: {mm.sum()} widths, {E[mm].sum()} exceptions (rate {E[mm].mean():.4f}); in band: {(mm & band).sum()} widths, exception rate {E[mm & band].mean():.3f}')
tested = m2 & (st != 'skipped') & (st != 'none')
P(f'   tested {tested.sum()}: exceptions {E[tested].sum()}; undecided holds {E[m2 & (st == "undecided")].sum()} of them; share of undecided that are exceptions {E[m2 & (st == "undecided")].mean():.3f}; share of tested exceptions that are undecided {E[m2 & (st == "undecided")].sum() / max(1, E[tested].sum()):.3f}')
amb = m2 & ((st == 'sep_right') | (st == 'undecided'))
P(f'   c-ambiguous at the top step ({amb.sum()}): |x| median {np.median(np.abs(x[amb])):.3f}; share inside the band {band[amb].mean():.3f}; of band widths tested, share ambiguous {amb[band & tested].mean():.3f} vs outside band {amb[~band & tested].mean():.3f}')
# formula c = 2W + 2 a1 + b1 and ladder integers
ok = np.array([l31[int(W)]['P1_a'] is not None and int(W) in l31 for W in Ws[m2]])
a1 = np.array([l31[int(W)]['P1_a'] or 0 for W in Ws[m2]]); b1 = np.array([l31[int(W)]['P1_b'] or 0 for W in Ws[m2]])
f = 2 * Ws[m2] + 2 * a1 + b1
P(f'   c = 2W + 2 a1 + b1 with the table\'s P1 cell: holds in {(f[ok] == c[m2][ok]).sum()} of {ok.sum()} widths with a P1 cell; among exceptions with a P1 cell: {(f[ok & E[m2]] == c[m2][ok & E[m2]]).sum()} of {(ok & E[m2]).sum()}; no P1 tangent cell: {(~ok).sum()} widths, of which exceptions {(~ok & E[m2]).sum()}')
for key, sl in (('P1_a', None), ('P1_b', None), ('Y1_a', None), ('Y1_b', None), ('P2_a', None), ('Y2_a', None)):
    have = np.array([l31[int(W)][key] is not None for W in Ws[m2]]); v = np.array([l31[int(W)][key] or 0 for W in Ws[m2]]).astype(float)
    A = np.vstack([L[m2][have], np.ones(have.sum())]).T; co = np.linalg.lstsq(A, v[have], rcond=None)[0]; rr = v - (co[0] * L[m2] + co[1])
    bb = band[m2] & have; e1 = bb & (err[m2] == 1); e0 = bb & (x[m2] < 0) & (err[m2] == 0); f1 = bb & (err[m2] == -1); f0 = bb & (x[m2] >= 0) & (err[m2] == 0)
    P(f'   {key}: slope {co[0]:.6f}; residual (rows) in band, x<0: err+1 mean {rr[e1].mean():+.3f} sd {rr[e1].std():.3f} (n {e1.sum()}) vs right {rr[e0].mean():+.3f} sd {rr[e0].std():.3f} (n {e0.sum()}); x>=0: err-1 {rr[f1].mean():+.3f} sd {rr[f1].std():.3f} (n {f1.sum()}) vs right {rr[f0].mean():+.3f} sd {rr[f0].std():.3f} (n {f0.sum()})')
with open('exceptions.tsv', 'w') as fo:
    fo.write('W\tparity\tc\tP1\terr\tdelta\tx\tphi\tpsi\tydef\tpdef\tb\tfl_margin\tSigma\teta\tL31_status\n')
    for i in np.where(E)[0]:
        fo.write(f'{Ws[i]}\t{par[i]}\t{c[i]}\t{pred[i]}\t{err[i]:+d}\t{delta[i]:.4f}\t{x[i]:+.4f}\t{phi[i]:.4f}\t{psi[i]:.4f}\t{yd[i]}\t{pd[i]}\t{b[i]}\t{fl[i]:.4f}\t{Sig[i]:.4f}\t{eta[i]:+.4f}\t{sets.get(int(Ws[i]), "na")}\n')
out.close()
