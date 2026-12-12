import sys, json; sys.path.insert(0,'lines/L5'); from pieces import *
rows=[]
for W,Hs in [(300,[300,330,350,370,390,400]),(600,[600,660,700,740,780,800,810,814,816]),(1200,[1200,1320,1400,1480,1560,1600,1620,1628,1632]),(2400,[3200,3240,3256,3264])]:
  for H in Hs:
    o=centre_pieces(W,H)
    lo,hi,t,b=o['box']; s=W+1
    ec=(H+1)/(2*s)
    xiL=-(o['P0L']['coef'][0]+0.5)
    etaT=-(o['Y0T']['coef'][1]+ec)
    q=o['Q0']['coef']; k0=q[2]-1/8-ec**2/2
    pinP=o['P0L']['coef'][2]-ec**2/2
    pinY=o['Y0T']['coef'][2]-1/8
    resmax=max(o[k]['res'] for k in ['Q0','P0L','P0R','Y0T','Y0B'])
    r=dict(W=W,H=H,rho=H/W,ec=ec,lo=lo,hi=hi,t=t,b=b,xiL=xiL,xiL_box=(lo+0.5)/s, etaT=etaT, etaT_box=(t+0.5)/s,k0=k0,
           tangP=k0+1/8+xiL**2/2, tangY=k0+(etaT**2+ec**2)/2, pinP=pinP,pinY=pinY,res=resmax,
           coefs={k:list(o[k]['coef']) for k in ['Q0','P0L','P0R','Y0T','Y0B']})
    rows.append(r)
    print(f"{W} {H} rho={H/W:.4f} xiL={xiL:.6f} (box {r['xiL_box']:.6f}) etaT={etaT:.6f} (box {r['etaT_box']:.6f}) k0={k0:.6f} tangP={r['tangP']:.1e} tangY={r['tangY']:.1e} pinP={pinP:.1e} pinY={pinY:.1e} res={resmax:.0e}",flush=True)
json.dump(rows,open('lines/L5/centre_pieces.json','w'),indent=1)
