"""L31: upward pin of P0 (orchestrator request). Inputs: the extracted cells of P1 and Y0 at width W (data/feats.jsonl.gz,
or a feats.json for widths outside the table). For each candidate c' in c-6..c+6 build P0(c') cells:
the tangent cell (-(W+1), -(c'+1), T(c'+1)) plus defect variants (da, db, de) with da in {0,1}, db in {0,1},
de in -(c'+1)..0 (de free in that range: the defect constant is a row, the P-defect row pd for (0,1)).
Conditions (zero saddle = exact contact, equivalent to agreement along a full p-minimiser line, L24 Thm 13.2):
 (cusp) the TANGENT P0(c') has a zero saddle with some P1 cell;
 (rung) some P0(c') variant has a zero saddle with some Y0 cell.
Prints the surviving c' for each condition and for both.
usage: python3 lines/L31/uppin.py W [feats.json]"""
import json, gzip, os, sys
from fractions import Fraction as Fr
T=lambda n:n*(n+1)//2
W=int(sys.argv[1])
d=(json.load(open(sys.argv[2])) if len(sys.argv)>2 else json.loads([l for l in gzip.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'data','feats.jsonl.gz'),'rt') if json.loads(l)['W']==W][0]))
c=d['c']
def quad(fam,k,cell):
    a,b,e=cell
    return (Fr(-1,2),Fr(-k),Fr(1),Fr(1,2)+a,Fr(b),Fr(e)) if fam=='Y' else (Fr(0),Fr(-k),Fr(1,2),Fr(a),Fr(-1,2)+b,Fr(e))
def sad(q1,q2):
    A,B,C,D,E,G=[p-q for p,q in zip(q1,q2)]; det=4*A*C-B*B
    if det==0: return None
    x=(-2*C*D+B*E)/det; y=(-2*A*E+B*D)/det
    return A*x*x+B*x*y+C*y*y+D*x+E*y+G,(x,y)
zs=lambda A,B: A[2]-B[2]==(A[0]-B[0])*(A[1]-B[1])
P1=[tuple(x[:3]) for x in d['P1']['cells']]; Y0=[tuple(x[:3]) for x in d['Y0']['cells']]
cusp=[]; rung=[]; info={}
for cp in range(c-6,c+7):
    t=(-(W+1),-(cp+1),T(cp+1))
    if any(zs(t,p) for p in P1): cusp.append(cp)
    hits=[]
    for da in (0,1):
        for db in (0,1):
            # variant cell: slopes (a+da, b+db); constant chosen so that the variant ties with the tangent cell on a lattice line
            # (defect line): e = T(cp+1) - de, de in 0..cp+1
            q0=quad('P',0,(t[0]+da,t[1]+db,0))
            for y0 in Y0:
                qy=quad('Y',0,y0)
                # zero saddle is one equation in e: solve directly
                s=sad((q0[0],q0[1],q0[2],q0[3],q0[4],Fr(0)),qy)
                if s is None: continue
                e_needed=-s[0]          # constant making the saddle zero
                if e_needed.denominator==1:
                    de=T(cp+1)-int(e_needed)
                    if (da,db)==(0,0) and de!=0: continue
                    if 0<=de<=cp+1 or (da,db)==(0,0): hits.append(((da,db,de),y0,(float(s[1][0]),float(s[1][1]))))
    if hits: rung.append(cp); info[cp]=hits[:3]
both=sorted(set(cusp)&set(rung))
xc=W//2+1; g=xc*(W+1-xc); MY=d['MY']
pdok=[cp for cp in both if any(h[0]==(0,1,T(cp+1)-g+MY) for h in info[cp]) and 0<=T(cp+1)-g+MY<=cp]
print(f'W={W} c={c}: cusp condition (tangent P0(c\') touches a P1 cell): {cusp}')
print(f'        rung condition (a P0(c\') variant touches a Y0 cell with zero saddle): {rung}')
print(f'        both: {both}  -> {"UNIQUE and correct" if both==[c] else "not unique/correct"}')
for cp in both: print('          ',cp,info[cp])
print(f"        both + rung defect constant = pd' = T(c'+1) - g(xc) + MY (L16 identity, uses Y0's MY = T(b) - yd): {pdok}")
