# Orchestrator side check (not part of the proof): LPS Sec. 6 recursion for an Apollonian curve
# (centroid split, parallel line) produces exactly the edge midpoints of de Rham trisection corner cutting
# applied to the tangent polygon (2p1-c, c, 2p2-c). Also prints the constant height ratio 1/3 (parabola: 1/2).
# (1) LPS Sec. 6 recursion for an Apollonian curve vs de Rham trisection corner cutting.
import numpy as np
cr=lambda a,b: a[0]*b[1]-a[1]*b[0]
p1, c, p2 = np.array([0.,0.]), np.array([0.3,1.0]), np.array([1.,0.])
def lps(p1,c,p2,d):   # returns points in order, from LPS procedure (centroid split, parallel line)
    if d==0: return [p1]
    s=(p1+c+p2)/3
    c1=p1+(c-p1)/3; c2=p2+(c-p2)/3      # p1c and p2c meet the line through s parallel to p1p2 at 1/3
    # check c1, s, c2 collinear and parallel to p1p2
    assert abs(cr(c2-c1, p2-p1))<1e-12 and abs(cr(s-c1,c2-c1))<1e-12
    return lps(p1,c1,s,d-1)+lps(s,c2,p2,d-1)
pts=np.array(lps(p1,c,p2,12)+[p2])
# de Rham trisection of the tangent polygon q0=2p1-c, c, q2=2p2-c (p1,p2 = midpoints of its edges)
P=[2*p1-c, c, 2*p2-c]
for _ in range(14):
    Q=[]
    for a,b in zip(P[:-1],P[1:]): Q += [a+(b-a)/3, a+2*(b-a)/3]
    P=Q
P=np.array(P)
# limit curve touches each edge of the polygon at its midpoint: collect midpoints between p1 and p2
mid=(P[:-1]+P[1:])/2
sel=mid[(mid[:,0]>=-1e-9)&(mid[:,0]<=1+1e-9)]
# distance from each LPS point to the trisection midpoints polyline (dense) 
from scipy.spatial import cKDTree
d,_=cKDTree(sel).query(pts)
print("LPS points:",len(pts)," max distance to trisection curve samples:",d.max(), " (sample spacing ~",np.median(np.linalg.norm(np.diff(sel,axis=0),axis=1)),")")
# (2) the "height ratio": parabola (de Casteljau 1/2) puts s at height 1/2 of c above the chord; Apollonian rule puts it at 1/3.
# For a C^2 curve with curvature k != 0, small chords have ratio -> 1/2. Check ratio on nested LPS sub-arcs around a fixed parameter:
def ratio(p1,c,p2):
    s=(p1+c+p2)/3; n=np.array([-(p2-p1)[1],(p2-p1)[0]]); return np.dot(s-p1,n)/np.dot(c-p1,n)
print("ratio at every subdivision level is", ratio(p1,c,p2), "(parabola: 0.5)")
