"""L31: top-wall law min_X E(X, 0) = -1/8 on L29's records #17, #20, #21 (w600_pieces.json), for L29's generator check.
Convention (L29 data README): U* = a X^2/2 + c X Y + b Y^2/2 + beta.(X, Y) + gamma + p on owned cells, X = col + 1,
Y = row + 1; the top wall is Y = 0, the side wall X = 0. Envelope E = quadratic + beta.(X, Y) + gamma + o, o = min p.
Top-wall law (mirror of the side-wall law min_Y E(0, Y) = -1/8): for versions touching the top wall,
  min over X of E(X, 0) = gamma + o - beta_X^2 / (2 a) = -1/8, attained at X0 = -beta_X / a.
The c X Y term vanishes on Y = 0, so U_XY does not enter. The transposed form (min over Y at X = 0) is also printed,
to show what a side-wall transcription gives on these records.
usage: python3 lines/L31/topwall_check.py [path/to/w600_pieces.json]
default: reads lines/L29/data/w600_pieces.json, else `git show origin/claude/line-L29-pieces:...`."""
import json, os, sys, subprocess
from fractions import Fraction as F
here=os.path.dirname(os.path.abspath(__file__))
path=sys.argv[1] if len(sys.argv)>1 else os.path.join(here,'../L29/data/w600_pieces.json')
if os.path.exists(path): d=json.load(open(path))
else: d=json.loads(subprocess.run(['git','-C',here,'show','origin/claude/line-L29-pieces:lines/L29/data/w600_pieces.json'],capture_output=True,text=True,check=True).stdout)
P=d['pieces']
for i in (17,20,21):
    p=P[i]; a,b,c=[F(x) for x in p['A']]; bx,by=[F(x) for x in p['beta']]; g=F(p['gamma']); o=min(F(v) for v in p['p'].values())
    r0,r1,c0,c1=p['bbox_rowcol']
    m=g+o-bx*bx/(2*a); X0=-bx/a
    print(f"#{i}: A=({a},{b},{c}) beta=({bx},{by}) gamma={g} min p={o}; owned rows Y {r0+1}..{r1+1}, X {c0+1}..{c1+1}")
    print(f"     top-wall form  min_X E(X,0) = {m}  at X0 = {X0}   ({'= -1/8: law holds' if m==F(-1,8) else f'= -1/8 + {m+F(1,8)}'})")
    print(f"     transposed     min_Y E(0,Y) = {g+o-by*by/(2*b)}  (side-wall form; meaningless for these records)")
