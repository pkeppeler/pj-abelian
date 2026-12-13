"""Offsets beta - L*grad q (lattice units) of true sub-patches (>= 200 quarter cells) against the continuum piece
holding most of their cells, same Hessian only. usage: python offsets.py W"""
import sys; 
import numpy as np
from prep import segmentation
from cont29 import continuum
W=int(sys.argv[1]); from common29 import find_file; H=find_file(W)[1] or 3*W//2
sg=segmentation(W); c=continuum(W,H); PID=c['PID']; pl=c['plist']; Hq,Wq=PID.shape
D=[]
for P in sg['pats']:
  q=(P.ys<Hq)&(P.xs<Wq)
  if q.sum()<200: continue
  ids=PID[P.ys[q],P.xs[q]]; ids=ids[ids>=0]
  if not len(ids): continue
  pid=np.bincount(ids).argmax(); p=pl[pid]
  if max(abs(p[0]-float(P.A[0])),abs(p[1]-float(P.A[1])),abs(p[2]-float(P.A[2])))>1e-7: continue
  d=(float(P.beta[0])-(W+1)*p[3], float(P.beta[1])-(W+1)*p[4])
  D.append(d)
D=np.array(D); print(len(D),'patches matched'); 
print('dx quantiles',np.quantile(D[:,0],[0,.05,.5,.95,1]).round(2)); print('dy quantiles',np.quantile(D[:,1],[0,.05,.5,.95,1]).round(2))
print('sup-norm quantiles',np.quantile(np.abs(D).max(1),[.5,.9,.99,1]).round(2))
