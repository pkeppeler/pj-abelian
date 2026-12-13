"""L31: per-family envelope offsets o - min p (RECURSION.md 2.7), from L29's records.
For every record r with nonzero periodic part, o_eff(r) = minus the raw saddle value against each exact-quadratic
record whose raw saddle lies in (-3/2, 1) (widened from the (-3/2, 1/2) of w600_contacts.py to catch Diamond k = 5, s = 389/720, per L24); shift = o_eff - min p. Prints one row per family:
U Hessian, trace of the v-Hessian, most common shift, number of records, and the records that disagree.
usage: python3 lines/L31/shift_table.py path/to/w*_pieces.json [more ...]"""
import json, sys
from fractions import Fraction as F
from collections import defaultdict, Counter
for path in sys.argv[1:]:
    d=json.load(open(path)); P=d['pieces']
    co=lambda p: [F(x) for x in p['A']]+[F(x) for x in p['beta']]+[F(p['gamma'])]
    def raw(i,j):
        a1,b1,c1,x1,y1,g1=co(P[i]); a2,b2,c2,x2,y2,g2=co(P[j])
        A,B,C,D,E,G=(a1-a2)/2,c1-c2,(b1-b2)/2,x1-x2,y1-y2,g1-g2
        det=4*A*C-B*B
        if det==0: return None
        x=(-2*C*D+B*E)/det; y=(-2*A*E+B*D)/det
        return A*x*x+B*x*y+C*y*y+D*x+E*y+G
    pmin={i:min(F(v) for v in p['p'].values()) for i,p in enumerate(P)}
    q1=[i for i,p in enumerate(P) if all(F(v)==0 for v in p['p'].values())]
    fam=defaultdict(dict)
    for r in range(len(P)):
        if r in q1: continue
        sh=set()
        for j in q1:
            s=raw(r,j)
            if s is not None and F(-3,2)<s<F(1): sh.add(-s-pmin[r])
        if sh: fam[tuple(P[r]['A'])][r]=sorted(sh)
    print(f"# {path}: W = {d['meta']['W']}")
    print("| U Hessian (a, b, c) | trace(v-Hessian) | shift = o - min p | records | disagreeing records (id: shifts) |")
    print("|---|---|---|---|---|")
    rows=[]
    for f,recs in fam.items():
        C=Counter(s for v in recs.values() for s in v); mode=C.most_common(1)[0][0]
        dis={r:v for r,v in recs.items() if mode not in v}
        tr=F(f[0])+F(f[1])-2
        rows.append((-tr,f,tr,mode,len(recs),dis))
    for _,f,tr,mode,n,dis in sorted(rows):
        print(f"| ({', '.join(f)}) | {tr} | {mode} | {n} | {'; '.join(f'#{r}: '+','.join(map(str,v)) for r,v in dis.items()) or '-'} |")
