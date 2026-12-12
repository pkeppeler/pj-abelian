import cmath, math
from fractions import Fraction as F
def ford(c, k, side=+1):  # tangent to x=0 at y=2c, radius 1/k^2, side +1 right (P), -1 left (Y)
    r = 1.0/k**2
    return complex(side*r, 2*c), r
def soddy_inner(C):
    (z1,r1),(z2,r2),(z3,r3) = C
    k1,k2,k3 = 1/r1,1/r2,1/r3
    k4 = k1+k2+k3+2*math.sqrt(k1*k2+k2*k3+k3*k1)
    best=None
    for s in (1,-1):
        z4 = (k1*z1+k2*z2+k3*z3 + s*2*cmath.sqrt(k1*k2*z1*z2+k2*k3*z2*z3+k3*k1*z3*z1))/k4
        err = sum(abs(abs(z4-z)- (r+1/k4)) for z,r in C)
        if best is None or err<best[0]: best=(err,z4)
    return best[1], 1/k4, best[0]
def ang(v): return math.degrees(cmath.phase(v))
def linediff(a,b):  # angle diff of lines mod 180
    d=(a-b)%180; return min(d,180-d)
for (pa,ka),(pb,kb) in [((0,1),(1,1)),((0,1),(1,2)),((1,2),(1,1)),((1,3),(1,2)),((2,5),(1,2)),((0,1),(1,5)),((3,7),(1,2))]:
    a=F(pa,ka); b=F(pb,kb); km=ka+kb; m=F(pa+pb,km)
    r=kb/ka
    for side in (+1,-1):
        Ca=ford(float(a),ka,side); Cm=ford(float(m),km,side); Cb=ford(float(b),kb,side)
        zG,rG,err=soddy_inner([Ca,Cm,Cb])
        # T(r) edges
        if side==1:
            e_am_ab=complex(-2,-(2*r+1)); e_mb_ab=complex(2*r,-(r+2))
        else:  # coordinate swap
            e_am_ab=complex(-(2*r+1),-2); e_mb_ab=complex(-(r+2),2*r)
        edges={'a':e_am_ab,'b':e_mb_ab,'m':e_mb_ab-e_am_ab}
        Cs={'a':Ca,'b':Cb,'m':Cm}
        out=[]
        for key in 'abm':
            pred = ang(zG-Cs[key][0])/2
            out.append(round(linediff(ang(edges[key]),pred),9))
        print(side, (a,m,b), 'r=%.3f'%r, 'soddy err %.1e'%err, 'edge-vs-chordrule (deg):', out)
