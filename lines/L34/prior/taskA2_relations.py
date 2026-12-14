"""Task A addendum [exploratory]. (1) every S-unit Pisot integer as +-eps^k * product of the Pisot prime generators
pi_a, pi_b, pi_c, pi_7, pi_7' (smallest Pisot generator of each prime); (2) identities with tau, lambda, mu, K;
(3) multiplier order of the frequency module M = Z + Z h + Z beta and of M2 = Z/2 + Z h + Z beta, and which Pisot
integers lie in it. PARI."""
import math, csv
import cypari2
pari = cypari2.Pari(); pari.allocatemem(400*10**6); pari.default('realprecision', 60)
pari('K=bnfinit(x^3-x^2-6*x-8,1); r=K.roots[1]; eps=Mod(21*x^2+51*x+49,K.pol)')
pari('P2=idealprimedec(K,2); P7=idealprimedec(K,7); SP=concat(P2,P7)')
rows = list(csv.DictReader(open('pisot_candidates.tsv'), delimiter='\t'))
names = ['pi_a', 'pi_b', 'pi_c', 'pi_7', "pi_7'"]
gen = {}
def elt(r):
    return 'Mod(%s,K.pol)' % r['in_sigma']
def val(e):
    return tuple(int(pari(f'idealval(K,{e},SP[{j}])')) for j in range(1, 6))
for r in rows:
    r['v'] = val(elt(r)) if r['S_unit{2,7}'] == '1' else None
for i, nm in enumerate(names):
    tgt = tuple(1 if j == i else 0 for j in range(5))
    g = next(r for r in rows if r['v'] == tgt)
    gen[nm] = g
    print(nm, '=', g['alpha'][:14], ' minpoly', g['minpoly'], ' norm', g['norm'], ' =', g['in_sigma'])
epsv = float(pari('subst(lift(eps),x,r)'))
out = []
for r in rows:
    if r['v'] is None: r['rel2'] = ''; continue
    q = elt(r)
    for nm, e in zip(names, r['v']):
        if e: q += f"/({elt(gen[nm])})^{e}"
    pari(f'q={q}')
    assert abs(int(pari('norm(q)'))) == 1
    qv = float(pari('subst(lift(q),x,r)'))
    k = round(math.log(abs(qv)) / math.log(epsv))
    assert int(pari(f'q==eps^({k})')), (r['alpha'], k, qv)
    parts = ([f'eps^{k}'] if k else []) + [nm + (f'^{e}' if e != 1 else '') for nm, e in zip(names, r['v']) if e]
    r['rel2'] = ' '.join(parts) if parts else '1'
with open('pisot_candidates.tsv', 'w') as f:
    hdr = [h for h in rows[0].keys() if h not in ('v', 'rel2')] + ['relation_pisot_generators']
    f.write('\t'.join(hdr) + '\n')
    for r in rows:
        f.write('\t'.join(r[h] for h in hdr[:-1]) + '\t' + r['rel2'] + '\n')
print('\nS-units below 140 in generators:')
for r in rows:
    if r['v'] is not None and float(r['alpha']) < 140:
        print(f"  {float(r['alpha']):10.5f}  ({r['factorisation']})  = {r['rel2']}")
# identities
pari('tau=Mod(x/2,K.pol); Kk=tau^2+tau+1; mu=1/Kk; lam=tau^2/Kk')
def E(nm): return elt(gen[nm])
def find(v):
    return next(r for r in rows if abs(float(r['alpha']) - v) < 1e-4)
checks = [
 ('pi_c == tau*pi_b', f"{E('pi_c')}==tau*{E('pi_b')}"),
 ('pi_a*pi_b*pi_c == 2*eps^2', f"{E('pi_a')}*{E('pi_b')}*{E('pi_c')}==2*eps^2"),
 ("pi_7*pi_7' == 7*eps", f"{E('pi_7')}*{E(names[4])}==7*eps"),
 ('alpha(4.4296)  == mu*pi_7   (= pi_b^2/eps)', f"{elt(find(4.42961))}==mu*{E('pi_7')}"),
 ('alpha(7.5959)  == tau*mu*pi_7 (= pi_b pi_c/eps)', f"{elt(find(7.59592))}==tau*mu*{E('pi_7')}"),
 ('alpha(13.0255) == lambda*pi_7 (= pi_c^2/eps)', f"{elt(find(13.02554))}==lam*{E('pi_7')}"),
 ('alpha(4.4296)*eps == pi_b^2', f"{elt(find(4.42961))}*eps=={E('pi_b')}^2"),
 ('alpha(12.0255) == alpha(13.0255) - 1', f"{elt(find(12.02554))}=={elt(find(13.02554))}-1"),
 ('alpha(8.5959) == alpha(7.5959) + 1', f"{elt(find(8.59592))}=={elt(find(7.59592))}+1"),
 ('alpha(4.4296) == sigma + 1 = 2 tau + 1', f"{elt(find(4.42961))}==Mod(x+1,K.pol)"),
 ('alpha(7.5959) == tau*(2 tau+1)', f"{elt(find(7.59592))}==tau*(2*tau+1)"),
 ('alpha(13.0255) == tau^2*(2 tau+1)', f"{elt(find(13.02554))}==tau^2*(2*tau+1)"),
 ('pi_7 == (2 tau+1)*K, K = tau^2+tau+1', f"{E('pi_7')}==(2*tau+1)*Kk"),
]
print('\nidentities (PARI exact, 1 = true):')
for nm, c in checks: print(f'  {nm:55s}', pari(c))
print('  1/lambda =', pari('subst(lift(1/lam),x,r)'), ' 1/lambda^2 =', pari('subst(lift(1/lam^2),x,r)'), ' 1/mu = K =', pari('subst(lift(Kk),x,r)'))
print('  2tau+1 minpoly', pari('minpoly(Mod(x+1,K.pol))'), ' conj modulus', pari('abs(subst(x+1,x,K.roots[2]))'))
# integer multiples n * (1/lambda)^k, n*tau^k, n*K^k that are Pisot integers?
print('\ninteger multiples n*g^k (g = 1/lambda, tau, K=1/mu, 1/tau, lambda, mu), k=1..12: Pisot-integer possible iff the least n making it integral has n*|conj(g)|^k < 1')
for nm, g in [('1/lambda', '1/lam'), ('tau', 'tau'), ('K=1/mu', 'Kk'), ('tau^2', 'tau^2'), ('K/tau', 'Kk/tau'), ('1/tau', '1/tau'), ('lambda', 'lam'), ('mu', 'mu')]:
    res = []
    for k in range(1, 13):
        n = int(pari(f'denominator(nfalgtobasis(K,({g})^{k}))'))
        cm = float(pari(f'abs(subst(lift(({g})^{k}),x,K.roots[2]))'))
        rv = float(pari(f'subst(lift(({g})^{k}),x,r)'))
        res.append((k, n, round(n * cm, 3), n * rv > 1 and n * cm < 1))
    print(f'  {nm:9s}', ' '.join(f'k={k}:n={n},n|conj|={c}{"*PISOT*" if ok else ""}' for k, n, c, ok in res[:6]), ' any Pisot for k<=12:', any(ok for *_, ok in res))

# multiplier order of M = Z + Z h + Z beta
pari('h=(tau^2+2*tau-1)/(2*(tau^2+1)); beta=(1+16*tau-8*tau^2)/26')
print('\nh =', pari('subst(lift(h),x,r)'), ' beta =', pari('subst(lift(beta),x,r)'), ' beta^2+h^2 =', pari('subst(lift(beta^2+h^2),x,r)'))
for label, basis in [('M = Z+Zh+Zbeta', ['Mod(1,K.pol)', 'h', 'beta']), ('M2 = Z/2+Zh+Zbeta', ['Mod(1/2,K.pol)', 'h', 'beta'])]:
    pari('B=matconcat([%s])' % ','.join(f'nfalgtobasis(K,{b})' for b in basis))   # columns = basis of M in zk coords
    # x in O(M) iff x*b_i in M for all i: x = sum c_j zk_j; condition B^-1 * (zk_j * b_i) integral combos
    # build the lattice of c in Q^3 with B^-1 * Mult(c) * B integral: solve via matrix of 9 linear forms, kernel mod 1
    pari('Bi=B^-1')
    pari('F=matrix(9,3,rr,j, my(i=(rr-1)\\3+1, l=(rr-1)%3+1); (Bi*nfeltmul(K, K.zk[j], nfbasistoalg(K,B[,i])~~)~~)[l])') if False else None
    # simpler: build forms numerically exact with rationals
    forms = []
    for i in range(1, 4):
        for j in range(1, 4):
            col = pari(f'Bi*nfalgtobasis(K, K.zk[{j}]*nfbasistoalg(K,B[,{i}]))')
            forms.append((i, j, [pari(f'(Bi*nfalgtobasis(K, K.zk[{j}]*nfbasistoalg(K,B[,{i}])))[{l}]') for l in range(1, 4)]))
    # F[(i,l), j] ; c integral vector in Z^3 (x in O_K necessarily) such that F c in Z^9
    pari('F=matrix(9,3)')
    for i, j, col in forms:
        for l in range(3):
            pari(f'F[{(i-1)*3+l+1},{j}]={col[l]}')
    d = int(pari('denominator(F)'))
    pari(f'G=F*{d}')
    # lattice {c in Z^3: G c = 0 mod d}
    pari(f'L=matkermod(G,{d})') 
    pari(f'L=mathnf(matconcat([L,{d}*matid(3)]))')
    idx = int(pari('matdet(L)'))
    print(f'{label}: multiplier order O(M) has index {idx} in O_K; HNF basis (zk coords, columns):', pari('L'))
    tot = {100: [0, 0], 700: [0, 0], 3000: [0, 0]}
    ins = []
    for r in rows:
        a, b, c = eval(r['coef_zk(a,b,c)'])
        ok = int(pari(f'my(v=L^-1*[{a},{b},{c}]~); denominator(v)==1'))
        r['inO_' + label[:2].strip()] = ok
        for Bd in tot:
            if float(r['alpha']) < Bd:
                tot[Bd][1] += 1; tot[Bd][0] += ok
        if ok and float(r['alpha']) < 140: ins.append(round(float(r['alpha']), 4))
    print('   Pisot integers inside O(M):', {k: f'{v[0]}/{v[1]}' for k, v in tot.items()}, ' those < 140:', ins)
    print('   eps in O(M):', pari('my(v=L^-1*nfalgtobasis(K,eps)); denominator(v)==1'), ' 2tau in O(M):', pari('my(v=L^-1*nfalgtobasis(K,Mod(x,K.pol))); denominator(v)==1'))
