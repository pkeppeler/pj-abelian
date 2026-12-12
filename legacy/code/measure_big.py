import numpy as np, os
def load(W,H): return np.fromfile(f"big/w{W}_h{H}.raw",dtype=np.uint8).reshape(H,W)
def band(a):
    H,W=a.shape; full=np.all(a==2,axis=1)
    cy=H//2
    if not full[cy]: return None
    t=b=cy
    while t>0 and full[t-1]: t-=1
    while b<H-1 and full[b+1]: b+=1
    return t,b
rows=[]
for W,H in [(200,300),(240,360),(300,450),(360,540),(420,630),(500,750),(600,900)]:
    if not os.path.exists(f"big/w{W}_h{H}.raw"): continue
    a=load(W,H); r=band(a)
    if r is None: print(f"{W}x{H}: no full-width band at center"); continue
    t,b=r; bh=b-t+1; off=H-bh
    rows.append((W,off,off/W,t,H-1-b))
    print(f"W={W}: band {bh} rows, frozen caps {t} top / {H-1-b} bottom, offset {off} = {off/W:.4f} W")
if os.path.exists("big/w300_h452.raw") and os.path.exists("big/w300_h450.raw"):
    a,b=load(300,450),load(300,452); ra,rb=band(a),band(b)
    top=np.array_equal(a[:ra[0]],b[:rb[0]]); bot=np.array_equal(a[ra[1]+1:],b[rb[1]+1:])
    print(f"300x450 vs 300x452: offsets {450-(ra[1]-ra[0]+1)} vs {452-(rb[1]-rb[0]+1)}, top caps identical: {top}, bottom caps identical: {bot}")
