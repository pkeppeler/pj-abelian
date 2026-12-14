"""L31 c-only route, step 1: the clean table of top-step survivors, recounted from scratch (top_step.run on every
table width W >= 60 with usable input), in both modes: extracted (Y0's extracted centre cell) and blind (Y0-Y1 chain).
For each mode: wrong survivors by c' - c; widths whose survivors disagree on c, by the set of c' - c values; and
whether the truth survives there. Writes data/ctable_<mode>.tsv (W, true b yd c, survivors) for the c-ambiguous widths.
usage: python3 lines/L31/ctable.py   (about 1 min)"""
import os,sys,gzip,json
from collections import Counter
here=os.path.dirname(os.path.abspath(__file__)); src=open(os.path.join(here,'top_step.py')).read()
g={'__file__':os.path.join(here,'top_step.py')}; exec(src[:src.index("args=[a for a")],g); run=g['run']; g['SUMID']=True
Fall=[json.loads(l) for l in gzip.open(os.path.join(here,'data','feats.jsonl.gz'),'rt')]
for mode,chain in (('extracted',False),('blind',True)):
    g['CHAIN']=chain; C=Counter(); dc=Counter(); amb=Counter(); rows=[]
    for d in Fall:
        if d['W']<60: continue
        s=run(d,chain)
        if s is None: C['skipped']+=1; continue
        C['tested']+=1; t=(d['b'],d['yd'],d['c']); ok=t in s; C['truth survives']+=ok
        wrong=[x for x in s if x!=t]; C['widths with a wrong survivor']+=bool(wrong)
        for x in wrong: dc[x[2]-d['c']]+=1
        cs=sorted(set(x[2]-d['c'] for x in s))
        if len(cs)>1 or cs!=[0]:
            amb[(tuple(cs),ok)]+=1; rows.append((d['W'],d['b'],d['yd'],d['c'],s))
        else: C['c pinned (all survivors have c)']+=1
    print(f'== mode {mode}: {dict(C)}')
    print(f'   wrong survivors by c\' - c: {dict(sorted(dc.items()))} (total {sum(dc.values())})')
    print(f'   c-ambiguous or c-wrong widths: {len(rows)}; by (set of c\' - c among survivors, truth survives): {dict(sorted(amb.items()))}')
    print(f'   W range of these: {min(r[0] for r in rows)}..{max(r[0] for r in rows)}; first 8: {[r[0] for r in rows[:8]]}')
    with open(os.path.join(here,'data',f'ctable_{mode}.tsv'),'w') as f:
        f.write('W\tb\tyd\tc\tsurvivors(b,yd,c)\n')
        for W,b,yd,c,s in rows: f.write(f'{W}\t{b}\t{yd}\t{c}\t{";".join(f"{x[0]},{x[1]},{x[2]}" for x in s)}\n')
