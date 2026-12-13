"""Discrete contact points vs L x continuum contacts (L10 closed-form pieces): deviation in cells.
Usage: python contact_cont.py W1,W2,..."""
import os, sys, json, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
from fractions import Fraction as Fr
from inspect_patches import load
from contacts import gap
from continuum import lookup
sys.path.insert(0, os.path.join(HERE, '../L10'))
from l10core import gap as cgap
Ws=[int(x) for x in sys.argv[1].split(',')]
dev=[]
for W in Ws:
    Z=load(W); owner=Z['owner']; ps=Z['patches']; L=W+1
    pairs=collections.Counter()
    for a_,b_ in ((owner[:,:-1],owner[:,1:]),(owner[:-1,:],owner[1:,:])):
        m=(a_>=0)&(b_>=0)&(a_!=b_)
        for i,j in zip(a_[m],b_[m]): pairs[(int(min(i,j)),int(max(i,j)))]+=1
    for (i,j),n in pairs.items():
        Pi,Pj=ps[i],ps[j]
        if Pi.A==Pj.A: continue
        li=lookup(Pi.A); lj=lookup(Pj.A)
        if not li or not lj: continue
        g=gap(Pi,Pj)
        if g is None: continue
        (zx,zy),val,det=g
        try:
            zc,vc=cgap(li[0][1],lj[0][1])
        except Exception: continue
        d=(float(zx)-L*zc[0], float(zy)-L*zc[1])
        dev.append((W,li[0][0],lj[0][0],d[0],d[1],float(zx),float(zy),n))
dev.sort(key=lambda t:(t[1],t[2],t[0]))
D=np.array([[t[3],t[4]] for t in dev])
print(len(dev),'pairs; |dev| quantiles x', np.quantile(np.abs(D[:,0]),[.5,.9,1]).round(2),' y',np.quantile(np.abs(D[:,1]),[.5,.9,1]).round(2))
for t in dev[:60]: print('%5d %-10s %-10s dev=(%7.2f,%7.2f) z=(%.1f,%.1f) bnd=%d'%t)
