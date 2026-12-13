"""Owner map of a gap fill (colour = piece whose exact formula holds, black = residue, dark = two formulas hold) with the
predicted patch outlines in red. Usage: python3 viz.py W tag a b side   (tag as in det_<tag>.json)"""
import sys,os,json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from detect import *
W=int(sys.argv[1]); tag=sys.argv[2]; a,b,side=Fr(sys.argv[3]),Fr(sys.argv[4]),sys.argv[5]
work=os.environ.get('L18_WORK', '.')
m=np.load(f'{work}/map_{tag}.npz'); res=json.load(open(f'{work}/det_{tag}.json'))
D=Data(f'{work}/U{W}.npz')
pcs,z,w=build(a,b,side,min_size=4/D.L)
r0,r1,c0,c1=m['box']
own=m['owner']; inR=m['inR']; nown=m['nown']
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
rng=np.random.default_rng(1); cols=rng.random((len(pcs)+1,3))*0.7+0.3
img=np.ones(own.shape+(3,))
img[own>=0]=cols[own[own>=0]]
img[(own<0)&inR]=[0,0,0]
img[nown>1]=img[nown>1]*0.5
crop=[int(x) for x in sys.argv[6:10]] if len(sys.argv)>9 else None
fig,ax=plt.subplots(figsize=(14,14))
ax.imshow(img,interpolation='nearest')
for p in pcs[3:]:
    tri=np.array([D.to_cell(q) for q in p.contacts.values()]); s=max(np.linalg.norm(tri[i]-tri[j]) for i in range(3) for j in range(i+1,3))
    if s<6: continue
    o=np.array([D.to_cell(q) for q in patch_outline(p,pcs,z)])
    ax.plot(o[:,1]-c0,o[:,0]-r0,'r-',lw=0.4)
if crop: ax.set_xlim(crop[2],crop[3]); ax.set_ylim(crop[1],crop[0])
plt.savefig(os.environ.get('L18_FIG', f'viz_{tag}.png'),dpi=40,bbox_inches='tight')
