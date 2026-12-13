import sys, os
import os; _h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *
K=int(sys.argv[1]); quads, units, globs, laps, fd, get = build_all(K)
st=Counter()
for q in sorted(quads.values(), key=lambda q:q.C[0]):
    if fd[q.C]: continue
    g=globs[q.C]; W0=full_world(q,(0,0),(0,0),0)
    unit_of={}
    for p in W0:
        if p["C"][0]==1:
            (s,)=tuple(p["sq"]); unit_of.setdefault(s,[]).append(p)
    for s,ps in unit_of.items():
        if s not in q.sq: continue
        for p in ps:
          for d in ((1,0),(-1,0),(0,1),(0,-1)):
            s2=ga(s,d)
            far=[c for c in verts_of({s2}) if c not in verts_of({s})]
            vals=tuple(sorted(int(Gp(globs,p,z)-g(z)) for z in far))
            st[vals]+=1
print(sorted(st.items(), key=lambda t:-t[1])[:12])
