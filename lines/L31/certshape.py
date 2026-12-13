"""L31: shape of the refutation certificate across W (orchestrator items (a)-(c)).
For each width, the true top_step survivor and the wrong survivors whose axis column lies pointwise above the truth
(these complete to supersolutions; see axisfill.py). For each wrong one, the top level set of (fill - v_inf) is a
removable set [proved: if u >= v_inf are supersolutions, {u - v = max} is removable from u]. Reports its cell count,
bounding box, and the box in scaled coordinates (rows/W, columns/W), plus b - yd of the truth (the defect gap).
v_inf at each W: hs.c `scale` from a certified W = 1000 seed (scan 1..1000 first, about 5 min), certified as usual.
usage: python3 lines/L31/certshape.py   (about 30 min)"""
import os, sys, subprocess, tempfile, re
here=os.path.dirname(os.path.abspath(__file__))
CASES=[(606,(114,92,413),[(113,0,413)]),(1000,(189,145,681),[(188,0,681),(187,0,682)]),(1500,(283,282,1022),[(282,0,1022)]),
       (1994,(376,344,1359),[(375,0,1359)]),(2008,(379,250,1368),[(378,0,1368),(377,0,1369)]),(2502,(472,341,1705),[(471,0,1705)]),
       (2950,(557,394,2010),[(556,0,2010)])]
wd=os.environ.get('CERTSHAPE_DIR') or tempfile.mkdtemp()
hs=os.path.join(wd,'hs')
if not os.path.exists(hs): subprocess.run(['gcc','-O3','-march=native','-o',hs,os.path.join(here,'../L16/hs.c'),'-lm'],check=True)
seed=os.path.join(wd,'v1000.bin')
if not os.path.exists(seed):
    subprocess.run([hs,'scan','1','1000','0.75',os.path.join(wd,'seed.tsv'),wd],check=True,env=dict(os.environ,HS_DUMP='1000'),stdout=subprocess.DEVNULL)
for W,true,wrong in CASES:
    f=os.path.join(wd,f'v{W}.bin')
    if not os.path.exists(f):
        subprocess.run([hs,'scale','1000',seed,str(W),'0.75','60','0.002',os.path.join(wd,f's{W}.tsv'),wd],check=True,
                       env=dict(os.environ,HS_DUMP=str(W)),stdout=subprocess.DEVNULL)
    args=[str(W),f]+[str(t) for x in [true]+wrong for t in x]
    out=subprocess.run([sys.executable,os.path.join(here,'axisfill.py')]+args,capture_output=True,text=True,check=True,
                       env=dict(os.environ,AXISFILL_QUICK='1')).stdout
    print(f'W={W} truth (b,yd,c)={true}, b - yd = {true[0]-true[1]}')
    cur=None
    for line in out.splitlines():
        m=re.match(r"W=\d+ candidate \(b=(-?\d+), yd=(-?\d+), c'=(-?\d+).*Lap > 1: (\d+) .*mirror breaks: (\d+).*differing from true v: (\d+)",line)
        if m: cur=tuple(map(int,m.groups()[:3])); ok=m.group(4)=='0' and m.group(5)=='0'; ndiff=int(m.group(6)); continue
        m=re.search(r"max excess (\d+)\): (\d+) components; smallest has (\d+) cells, rows (\d+)\.\.(\d+), columns (\d+)\.\.(\d+)",line)
        if m and cur!=true:
            ex,nc,n,y0,y1,x0,x1=map(int,m.groups()); xc=W//2+1
            # the set is computed on the left half (columns 1..W/2); its mirror image completes it
            full_x0,full_x1=x0,(W+1-x0 if x1==W//2 else x1); full_n=2*n if x1==W//2 else n
            print(f'  wrong {cur}: passes {ok}, cells differing {ndiff}, max excess {ex}; top level set {full_n} cells (half: {n}),'
                  f' rows {y0}..{y1}, columns {full_x0}..{full_x1}; size {y1-y0+1} x {full_x1-full_x0+1};'
                  f' scaled rows {y0/W:.3f}..{y1/W:.3f}, columns {full_x0/W:.3f}..{full_x1/W:.3f}; area/W^2 {full_n/W**2:.5f}')
