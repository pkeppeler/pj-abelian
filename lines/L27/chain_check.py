import sys
import os; _h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *
K=int(sys.argv[1]); quads, units, globs, laps, fd, get = build_all(K)
st=Counter()
ESQ = (((1, 0), (0, 3)), ((0, 1), (0, 1)), ((-1, 0), (1, 2)), ((0, -1), (2, 3)))
for q in sorted(quads.values(), key=lambda q:q.C[0]):
    if fd[q.C]: continue
    g=globs[q.C]; W0=full_world(q,(0,0),(0,0),0)
    kids=defaultdict(list)
    for i,p in enumerate(W0): kids[p["pid"]].append(i)
    def desc(i):
        out=[i]
        for k in kids[i]: out+=desc(k)
        return out
    subs=[i for i,p in enumerate(W0) if p["depth"]==1 and p["pid"]==0]
    for x in q.h:
        sq4=sqs_at(x); own=[[i for i in subs if s in W0[i]["sq"]] for s in sq4]
        if any(len(o)!=1 for o in own): continue
        labs=[o[0] for o in own]
        if len(set(labs))!=3: continue
        for (d,(a_,b_)) in ESQ:
            Bi,Ci=labs[a_],labs[b_]
            rest=[k for k in range(4) if k not in (a_,b_)]
            if Bi==Ci or labs[rest[0]]!=labs[rest[1]] or labs[rest[0]] in (Bi,Ci): continue
            Ai=labs[rest[0]]; y=ga(x,d)
            box=[(x[0]+i,x[1]+j) for i in range(-2,3) for j in range(-2,3)]
            for side,Xi,sidx in (("B",Bi,a_),("C",Ci,b_)):
                X=W0[Xi]
                # A-square adjacent to s_X: the one sharing an edge with it
                sX=sq4[sidx]
                adjA=[sq4[k] for k in rest if abs(sq4[k][0]-sX[0])+abs(sq4[k][1]-sX[1])==1]
                cands=[j for j in desc(Ai) if W0[j]["C"]==X["C"] and any(s in W0[j]["sq"] for s in adjA)]
                if not cands: st[(side,"no piece of B's circle in A at x")]+=1; continue
                chainok=[j for j in cands if all(Gp(globs,W0[j],z)==Gp(globs,X,z) for z in box)]
                st[(side,"piece of same circle in A at x; chain with %s on 5x5 box"%side, bool(chainok))]+=1
for k,v in sorted(st.items(),key=str): print(k,v)
