"""Task A [exploratory, post hoc]. Enumerate all Pisot algebraic integers of O_K, K = Q(sigma), sigma^3 - sigma^2 - 6 sigma - 8 = 0,
with real embedding in (1, BOUND) and complex conjugates of modulus < 1. PARI (cypari2). One thread.
Output: pisot_candidates.tsv (all), stdout summary."""
import sys, math
import numpy as np
import cypari2
pari = cypari2.Pari()
pari.allocatemem(400 * 10**6)
pari.default('realprecision', 60)
BOUND = 3000
pari('K=bnfinit(x^3-x^2-6*x-8,1)')
print('signature [r1,r2] =', pari('K.sign'), ' field disc', pari('K.disc'), ' class number', pari('K.no'),
      ' unit rank', pari('#K.fu'), ' torsion', pari('K.tu[1]'), ' bnfcertify', pari('bnfcertify(K)'))
print('integral basis', pari('K.zk'), ' index [O_K:Z[sigma]] =', pari('K.index'))
pari('eps=K.fu[1]; r=K.roots[1]; if(abs(subst(lift(eps),x,r))<1, eps=1/eps); if(subst(lift(eps),x,r)<0, eps=-eps)')
print('eps =', pari('lift(eps)'), '=', pari('subst(lift(eps),x,K.roots[1])'), ' minpoly', pari('minpoly(eps)'),
      ' |conj| =', pari('abs(subst(lift(eps),x,K.roots[2]))'), ' norm', pari('norm(eps)'))
print('eps^2 =', pari('subst(lift(eps^2),x,K.roots[1])'))

# prime labels (L31 units.py): tau = p_c/p_b; 2 = p_a p_b p_c; 7 = q7 q7' (deg 1, 2); lambda = p_c^2/q7
pari('P2=idealprimedec(K,2); P7=idealprimedec(K,7)')
pari('ftau=idealfactor(K,Mod(x/2,K.pol))')
lab = {}
for i in range(1, 4):
    v = int(pari(f'idealval(K,Mod(x/2,K.pol),P2[{i}])'))
    lab[('2', i)] = {1: 'p_c', -1: 'p_b', 0: 'p_a'}[v]
for i in range(1, 3):
    lab[('7', i)] = 'q7' if int(pari(f'P7[{i}].f')) == 1 else "q7'"
print('prime labels', lab)
assert int(pari('idealval(K,Mod((x/2)^2/((x/2)^2+x/2+1),K.pol),P7[1])')) == (-1 if lab[('7', 1)] == 'q7' else 0)

zk = [pari(f'K.zk[{i}]') for i in (1, 2, 3)]
r_real = float(pari('K.roots[1]'))
r_c = complex(pari('real(K.roots[2])'), pari('imag(K.roots[2])'))
wr = [float(pari(f'subst(K.zk[{i}],x,K.roots[1])')) for i in (1, 2, 3)]
wc = [complex(float(pari(f'real(subst(K.zk[{i}],x,K.roots[2]))')), float(pari(f'imag(subst(K.zk[{i}],x,K.roots[2]))'))) for i in (1, 2, 3)]
print('basis embeddings real', wr, ' complex', wc)
# alpha = a + b w2 + c w3. Conditions: 1 < a + b wr2 + c wr3 < BOUND, |a + b wc2 + c wc3| < 1.
# Im: b Im wc2 + c Im wc3 in (-1,1); Re: a + b Re wc2 + c Re wc3 in (-1,1).
# eliminate a: alpha - Re(conj) = b (wr2 - Re wc2) + c (wr3 - Re wc3) in (0, BOUND+1).
cands = []
i2, i3 = wc[1].imag, wc[2].imag
# both b, c bounded: solve 2x2 for (b,c) from (Im, alpha-Re) box corners
A = np.array([[i2, i3], [wr[1] - wc[1].real, wr[2] - wc[2].real]])
Ainv = np.linalg.inv(A)
corners = [Ainv @ np.array([u, v]) for u in (-1, 1) for v in (0, BOUND + 1)]
bmin = math.floor(min(c[0] for c in corners)) - 1; bmax = math.ceil(max(c[0] for c in corners)) + 1
for b in range(bmin, bmax + 1):
    # c range from Im condition
    lo = (-1 - b * i2) / i3; hi = (1 - b * i2) / i3
    if lo > hi: lo, hi = hi, lo
    for c in range(math.floor(lo) - 1, math.ceil(hi) + 2):
        im = b * i2 + c * i3
        if abs(im) >= 1.0000001: continue
        rec = b * wc[1].real + c * wc[2].real
        for a in range(math.floor(-1 - rec) - 1, math.ceil(1 - rec) + 2):
            re = a + rec
            if re * re + im * im >= 1.0000001: continue
            al = a + b * wr[1] + c * wr[2]
            if 1 - 1e-7 < al < BOUND + 1e-7:
                cands.append((al, a, b, c))
cands.sort()
print('float candidates', len(cands))

def primename(p, idx):
    return lab.get((str(p), idx))

rows = []
pari('SP=concat(P2,P7)')
for al, a, b, c in cands:
    pari(f'g=Mod({a}*K.zk[1]+({b})*K.zk[2]+({c})*K.zk[3],K.pol)')
    mp = pari('minpoly(g)')
    if int(pari('poldegree(minpoly(g))')) != 3: continue
    alpha = pari('subst(lift(g),x,K.roots[1])')
    cm = pari('abs(subst(lift(g),x,K.roots[2]))')
    if not (float(alpha) > 1 and float(alpha) < BOUND and float(cm) < 1): continue
    assert float(cm) < 1 - 1e-12 and float(alpha) > 1 + 1e-12, (al, a, b, c)
    nrm = int(pari('norm(g)'))
    F = pari('idealfactor(K,g)')
    nf = int(pari('#idealfactor(K,g)~'))
    fac = []; sunit = True
    for i in range(1, nf + 1):
        p = int(pari(f'idealfactor(K,g)[{i},1].p')); f = int(pari(f'idealfactor(K,g)[{i},1].f')); e = int(pari(f'idealfactor(K,g)[{i},2]'))
        name = None
        if p in (2, 7):
            for j in range(1, (4 if p == 2 else 3)):
                if int(pari(f'idealfactor(K,g)[{i},1]==P{p}[{j}]')):
                    name = lab[(str(p), j)]
        else:
            sunit = False
            name = f'P{p}' + ('' if f == 1 else f'(f={f})')
            # distinguish several degree-1 primes over the same p by the root of the defining poly mod p
            if f == 1:
                rt = pari(f'my(pr=idealfactor(K,g)[{i},1]); lift(nfmodpr(K, Mod(x,K.pol), nfmodprinit(K,pr)))')
                name = f'P{p}[s={rt}]'
        fac.append(name + (f'^{e}' if e != 1 else ''))
    val = [int(pari(f'idealval(K,g,SP[{j}])')) for j in range(1, 6)]   # order: P2[1..3], P7[1..2]
    rows.append(dict(alpha=float(alpha), alpha_s=str(pari('precision(subst(lift(g),x,K.roots[1]),30)')), coef=(a, b, c), sig=str(pari('lift(g)')), minpoly=str(mp), norm=nrm,
                     conj=float(cm), fac=' '.join(fac) if fac else '(1) unit', sunit=sunit, unit=(abs(nrm) == 1), val=val))
print('verified Pisot integers of O_K with 1 < alpha <', BOUND, ':', len(rows))

# relations for S-units: alpha = +- eps^k 2^b 7^c tau^d mu^e ?  valuation vectors in order SP
def vals(expr):
    return [int(pari(f'idealval(K,Mod({expr},K.pol),SP[{j}])')) for j in range(1, 6)]
gens = {'2': '2', '7': '7', 'tau': 'x/2', 'mu': '1/((x/2)^2+x/2+1)'}
V = {k: vals(e) for k, e in gens.items()}
print('valuation vectors (order', [lab[('2', 1)], lab[('2', 2)], lab[('2', 3)], lab[('7', 1)], lab[('7', 2)]], '):', V)
import itertools
M = np.array([V['2'], V['7'], V['tau'], V['mu']], dtype=float).T   # 5x4
def relation(row):
    v = np.array(row['val'], dtype=float)
    sol, res, rk, _ = np.linalg.lstsq(M, v, rcond=None)
    si = np.rint(sol).astype(int)
    if np.abs(M @ si - v).max() > 1e-9 or np.abs(sol - si).max() > 1e-6:
        return None
    b2, c7, d, e = (int(t) for t in si)
    a, b, c = row['coef']
    pari(f'g=Mod({a}*K.zk[1]+({b})*K.zk[2]+({c})*K.zk[3],K.pol)')
    pari(f'q=g/(2^({b2})*7^({c7})*Mod(x/2,K.pol)^({d})*Mod(1/((x/2)^2+x/2+1),K.pol)^({e}))')
    assert abs(int(pari('norm(q)'))) == 1 and int(pari('denominator(content(lift(q)))')) == 1
    qv = float(pari('subst(lift(q),x,K.roots[1])'))
    k = round(math.log(abs(qv)) / math.log(float(pari('subst(lift(eps),x,K.roots[1])'))))
    assert int(pari(f'q==eps^({k})')) or int(pari(f'q==-eps^({k})'))
    sgn = '' if int(pari(f'q==eps^({k})')) else '-'
    parts = []
    for nm, ex in (('eps', k), ('2', b2), ('7', c7), ('tau', d), ('mu', e)):
        if ex: parts.append(nm + (f'^{ex}' if ex != 1 else ''))
    return sgn + (' '.join(parts) if parts else '1')
for r in rows:
    r['rel'] = relation(r) if r['sunit'] else None

with open('pisot_candidates.tsv', 'w') as f:
    f.write('alpha\tcoef_zk(a,b,c)\tin_sigma\tminpoly\tnorm\tconj_modulus\tfactorisation\tunit\tS_unit{2,7}\trelation(eps,2,7,tau,mu; lambda=tau^2*mu)\n')
    for r in rows:
        f.write(f"{r['alpha_s']}\t{r['coef']}\t{r['sig']}\t{r['minpoly']}\t{r['norm']}\t{r['conj']:.6f}\t{r['fac']}\t{int(r['unit'])}\t{int(r['sunit'])}\t{r['rel'] or ''}\n")
for B in (10, 20, 50, 100, 200, 471, 700, 1000, 3000):
    sub = [r for r in rows if r['alpha'] < B]
    print(f'alpha < {B:5d}: {len(sub):4d} Pisot integers, {sum(r["unit"] for r in sub)} units, {sum(r["sunit"] for r in sub)} S-units(2,7), '
          f'{sum(1 for r in sub if r["rel"])} with relation in <eps,2,7,tau,mu>')
print('heuristic count (volume): BOUND*pi/(sqrt(431)/2) =', BOUND * math.pi / (math.sqrt(431) / 2))
print('\nsmallest 40:')
for r in rows[:40]:
    print(f"{r['alpha']:10.5f}  {r['minpoly']:34s} N={r['norm']:6d} |conj|={r['conj']:.4f}  ({r['fac']})  S={int(r['sunit'])} {r['rel'] or ''}")
print('\nall units and S-units:')
for r in rows:
    if r['sunit']:
        print(f"{r['alpha']:10.5f}  {r['minpoly']:34s} N={r['norm']:6d} |conj|={r['conj']:.4f}  ({r['fac']})  val={r['val']} rel: {r['rel']}")
