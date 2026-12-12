import numpy as np, json, sys
W=int(sys.argv[1]); hs=range(int(sys.argv[2]),int(sys.argv[3])+1,int(sys.argv[4]))
rows=[]
for h in hs:
    a=np.fromfile(f"sweepdata/w{W}_h{h}.raw",dtype=np.uint8).reshape(h,W)
    cy,cx=h//2,W//2
    v=a[cy,cx]
    r=a[cy]; lo=hi=cx
    while lo>0 and r[lo-1]==v: lo-=1
    while hi<W-1 and r[hi+1]==v: hi+=1
    c=a[:,cx]; t=b=cy
    while t>0 and c[t-1]==v: t-=1
    while b<h-1 and c[b+1]==v: b+=1
    # largest axis-aligned solid block around center: check the rectangle is fully solid
    blk=a[t:b+1,lo:hi+1]; solid=bool((blk==v).all())
    rows.append(dict(h=h,ratio=round(h/W,3),center=int(v),bw=hi-lo+1,bh=b-t+1,solid=solid))
json.dump(rows,open(f"sweepdata/w{W}.json","w"))
for r in rows[::5]: print(r)
