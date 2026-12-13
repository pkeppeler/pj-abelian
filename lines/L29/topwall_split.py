"""Top-wall child (1/4, 2, -1/2) at W = 600: for each of its three versions in data/w600_pieces.json, the wall value
(R1': min_X E(X, 0) + 1/8) and the zero-saddle values (R2') against every Y0 / Y1 version. usage: python topwall_split.py RGEN_PY"""
import json, sys, importlib.util
from fractions import Fraction as Fr
spec=importlib.util.spec_from_file_location("rg",sys.argv[1]); rg=importlib.util.module_from_spec(spec); spec.loader.exec_module(rg)
P=json.load(open('data/w600_pieces.json'))['pieces']
rec=lambda i: {'A':P[i]['A'],'beta':P[i]['beta'],'gamma':P[i]['gamma'],'o':min(Fr(v) for v in P[i]['p'].values())}
for i,r in enumerate(P):
    if r['A'] in (['1/4','2','-1/2'],['1','2','0'],['1','2','-1']): print(i, r['A'], r['beta'], r['gamma'], r['cells_owned'])
child=[i for i,r in enumerate(P) if r['A']==['1/4','2','-1/2']]
par=[i for i,r in enumerate(P) if r['A'] in (['1','2','0'],['1','2','-1'])]
for ci in child:
    E=rg._env(P[ci]['A'],P[ci]['beta'],P[ci]['gamma'],rec(ci)['o'])
    print('child',ci,'wall top',rg._wall(E,'top')[0])
    for pi in par:
        try: s=rg._saddle(E,rg._env(P[pi]['A'],P[pi]['beta'],P[pi]['gamma'],rec(pi)['o'])); print('   saddle with',pi,P[pi]['A'],s[0],[float(t) for t in s[1]])
        except Exception as e: print('   ',pi,e)
