"""L31: exact contact laws on L29's piece records at W = 600 (lines/L29/data/w600_pieces.json, L29 1b959e9;
pass another path as argv[1]). Convention (L29 README): on its owned cells a record is
  U = a X^2/2 + c X Y + b Y^2/2 + beta.(X,Y) + gamma + p[residue],   p periodic with mean 0.
Envelope of a record: E = a X^2/2 + c X Y + b Y^2/2 + beta.(X,Y) + gamma + o, with o = min p.
Checks, exact in Fractions:
 (R1') side-wall tangency: for records with dxx v = 0 (U_XX = 2) whose bbox reaches X <= 30, max/min over Y of E(0, Y)
       (the extremum of the quadratic in Y); law: = -1/8 for the versions that touch the wall.
 (R2') contacts: for every pair of records with nonsingular Hessian difference, the saddle value of E_i - E_j.
       Law: 0 for touching pieces. Also derives, for each record, the offset o_eff that makes its saddle with a q = 1
       (exact quadratic, p = 0) neighbour vanish, and checks that one o_eff fits all of its contacts.
usage: python3 lines/L31/w600_contacts.py [path]"""
import json, sys, os
from fractions import Fraction as F
from collections import defaultdict, Counter
here=os.path.dirname(os.path.abspath(__file__))
path=sys.argv[1] if len(sys.argv)>1 else os.path.join(here,'../L29/data/w600_pieces.json')
d=json.load(open(path)); P=d['pieces']
def co(p):
    a,b,c=[F(x) for x in p['A']]; bx,by=[F(x) for x in p['beta']]; return a,b,c,bx,by,F(p['gamma'])
pmin={i:min(F(v) for v in p['p'].values()) for i,p in enumerate(P)}
def vH(p): a,b,c=[F(x) for x in p['A']]; return (a-2,b,c)
def saddle(i,j,oi,oj):
    a1,b1,c1,x1,y1,g1=co(P[i]); a2,b2,c2,x2,y2,g2=co(P[j])
    A,B,C,D,E,G=(a1-a2)/2,c1-c2,(b1-b2)/2,x1-x2,y1-y2,g1+oi-g2-oj
    det=4*A*C-B*B
    if det==0: return None
    x=(-2*C*D+B*E)/det; y=(-2*A*E+B*D)/det
    return A*x*x+B*x*y+C*y*y+D*x+E*y+G,(x,y)
name=lambda i: f"#{i}{tuple(str(t) for t in vH(P[i]))}"
print(f"W={d['meta']['W']}: {len(P)} records")
print("(R1') side-wall records (dxx v = 0), extremum over Y of E(0,Y):")
for i,p in enumerate(P):
    a,b,c,bx,by,g=co(p)
    if a==2 and b!=0 and p['bbox_rowcol'][2]<=30:
        Ys=-by/b; print(f"   {name(i):28s} bbox X from {p['bbox_rowcol'][2]+1}: {b*Ys*Ys/2+by*Ys+g+pmin[i]}")
print("(R2') zero-saddle contacts of envelopes (o = min p):")
zero=[]; near=[]
for i in range(len(P)):
    for j in range(i+1,len(P)):
        s=saddle(i,j,pmin[i],pmin[j])
        if s is None: continue
        if s[0]==0: zero.append((i,j,s[1]))
        elif abs(s[0])<1: near.append((i,j,s[0]))
for i,j,pt in zero: print(f"   {name(i):28s} -- {name(j):28s} at ({pt[0]}, {pt[1]})")
print("   nonzero but |saddle| < 1 (o = min p does not fit these pairs):")
for i,j,s in near: print(f"   {name(i):28s} -- {name(j):28s} saddle {s}")
# effective offsets: for each record r with p != 0, o_eff from each q=1 neighbour with |raw saddle| small
print("(R2'') effective offsets o_eff (zero saddle with exact-quadratic neighbours), per record with p != 0:")
q1=[i for i in range(len(P)) if all(F(v)==0 for v in P[i]['p'].values())]
eff=defaultdict(set)
for r in range(len(P)):
    if r in q1: continue
    for j in q1:
        s=saddle(r,j,0,0)
        if s and abs(s[0]+F(1,2))<1: eff[r].add(-s[0])
for r in sorted(eff): print(f"   {name(r):28s} o_eff candidates {sorted(str(x) for x in eff[r])}   min p = {pmin[r]}")

# (R2-fam) per-family offsets: shift(family) = o_eff - min p, the most common value over the family's records.
#   Then count zero-saddle pairs with o = min p + shift(family), and list families whose records disagree.
fam=lambda i: tuple(P[i]['A'])
shifts=defaultdict(Counter)
for r,S in eff.items():
    for o in S: shifts[fam(r)][o-pmin[r]]+=1
famshift={f:C.most_common(1)[0][0] for f,C in shifts.items()}
disagree={f:dict(C) for f,C in shifts.items() if len(C)>1}
off={i:pmin[i]+famshift.get(fam(i),F(0)) for i in range(len(P))}
z=0; nz=0
for i in range(len(P)):
    for j in range(i+1,len(P)):
        s=saddle(i,j,off[i],off[j])
        if s is None: continue
        if s[0]==0: z+=1
        elif abs(s[0])<1: nz+=1
print("(R2-fam) families with a nonzero shift o - min p:", {str(f):str(v) for f,v in famshift.items() if v!=0})
print("         families whose records give different shifts:", len(disagree), [(str(f),{str(k):v for k,v in C.items()}) for f,C in list(disagree.items())[:6]])
print(f"         zero-saddle pairs with per-family offsets: {z}; remaining pairs with 0 < |saddle| < 1: {nz}")
