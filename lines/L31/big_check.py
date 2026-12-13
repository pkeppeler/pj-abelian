"""L31: check c = 2W + 2 a1 + b1 (sec. 2.3 (C)) at one large width outside the table.
Computes the certified v_inf with lines/L16/hs.c: scan 1..1000 for a seed, then `scale` to W (any guess gives the same
certified answer). Then runs extract.py and tests the P0-P1 contact.
usage: python3 lines/L31/big_check.py [W=4800] [workdir]      (W = 4800: about 15 min on one core)"""
import sys, os, subprocess, tempfile, json
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
from extract import feats
W=int(sys.argv[1]) if len(sys.argv)>1 else 4800
wd=sys.argv[2] if len(sys.argv)>2 else tempfile.mkdtemp(); os.makedirs(wd,exist_ok=True)
hs=os.path.join(wd,'hs'); subprocess.run(['gcc','-O3','-march=native','-o',hs,os.path.join(here,'../L16/hs.c'),'-lm'],check=True)
if not os.path.exists(os.path.join(wd,'v1000.bin')):
    subprocess.run([hs,'scan','1','1000','0.75',os.path.join(wd,'scan1000.tsv'),wd],check=True,env=dict(os.environ,HS_DUMP='1000'),stdout=subprocess.DEVNULL)
if not os.path.exists(os.path.join(wd,f'v{W}.bin')):
    subprocess.run([hs,'scale','1000',os.path.join(wd,'v1000.bin'),str(W),'0.75','60','0.002',os.path.join(wd,f's{W}.tsv'),wd],check=True,stdout=subprocess.DEVNULL)
row=[l.split('\t') for l in open(os.path.join(wd,f's{W}.tsv')) if not l.startswith('W')][-1]
assert row[14]=='1', 'not certified'
d=feats(W,os.path.join(wd,f'v{W}.bin')); c=d['c']
T=lambda n:n*(n+1)//2
zs=lambda A,B: A[2]-B[2]==(A[0]-B[0])*(A[1]-B[1])
P0t=(-(W+1),-(c+1),T(c+1))
hits=[tuple(x[:3]) for x in d['P1']['cells'] if x[2]==T(-x[1]) and zs(P0t,tuple(x[:3]))]
print(f'W={W}: certified c={c}; P0 tangent cell present: {any(tuple(x[:3])==P0t for x in d["P0"]["cells"])}')
for a,b,e in hits: print(f'  tangent P1 cell ({a},{b}) touches P0: 2W + 2a1 + b1 = {2*W+2*a+b}  ->', 'OK' if 2*W+2*a+b==c else 'FAIL')
if not hits: print('  hypotheses of (C) not met at this W (no stored tangent P1 cell touching P0)')
