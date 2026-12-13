"""Merge feats.jsonl files from run_range.sh workdirs into lines/L31/data/feats.jsonl.gz (one JSON object per W,
sorted, duplicates checked for equality) and lines/L31/data/table.tsv (centre columns + ladder tangent contacts).
Only widths whose hs.c scan row is certified are kept.
usage: python3 lines/L31/build_data.py WORKDIR [WORKDIR ...]"""
import sys, os, json, gzip
here=os.path.dirname(os.path.abspath(__file__)); os.makedirs(os.path.join(here,'data'),exist_ok=True)
F={}; cert={}
for wd in sys.argv[1:]:
    for l in open(os.path.join(wd,'scan.tsv')):
        p=l.split('\t')
        if p[0]=='W': continue
        cert[int(p[0])]=(int(p[1]),int(p[14]))
    for l in open(os.path.join(wd,'feats.jsonl')):
        d=json.loads(l); W=d['W']
        assert cert.get(W,(None,0))[1]==1 and cert[W][0]==d['c'], ('uncertified or mismatch',W)
        if W in F: assert F[W]==d, ('duplicate differs',W)
        F[W]=d
with gzip.open(os.path.join(here,'data/feats.jsonl.gz'),'wt') as o:
    for W in sorted(F): o.write(json.dumps(F[W],separators=(',',':'))+'\n')
cols=['W','c','MY','b','yd','pd','s0','dxxc']+[f'{f}{k}_{s}' for f in 'YP' for k in range(6) for s in ('a','b')]
with open(os.path.join(here,'data/table.tsv'),'w') as o:
    o.write('# L31 per-W table. c..dxxc: centre column (L16 defs). Y{k}_a,Y{k}_b / P{k}_a,P{k}_b: slopes (a,b) of the tangent cell of\n'
            '# ladder piece Y_k / P_k (extract.py docstring; contact at x=-a on the top wall for Y, y=-b on the side wall for P); "-" if none.\n')
    o.write('\t'.join(cols)+'\n')
    for W in sorted(F):
        d=F[W]; row=[d[k] for k in cols[:8]]
        for f in 'YP':
            for k in range(6):
                p=d.get(f'{f}{k}'); tt=p['t'] if p else None
                row+= [tt[0],tt[1]] if tt else ['-','-']
        o.write('\t'.join(map(str,row))+'\n')
Ws=sorted(F); gaps=[(a,b) for a,b in zip(Ws,Ws[1:]) if b!=a+1]
print(len(F),'widths',Ws[0],'..',Ws[-1],'gaps',gaps[:5])
