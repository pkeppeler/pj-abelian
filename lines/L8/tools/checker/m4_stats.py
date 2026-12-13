import pickle
from collections import Counter
D=pickle.load(open("m4_rec.pkl","rb"))
REC=D["REC"]
inst=set()
for r in REC:
    for kind,lst in (("strict",r["strict"]),("nonneg",r["nonneg"])):
        for t in lst:
            inst.add((r["k"], t, r["box"], kind, r["oe"]))
print("records", len(REC), "unique test instances", len(inst))
print(Counter((x[3]) for x in inst))
print(Counter(x[1][0] for x in inst))
boxes=Counter(x[2] for x in inst); print("distinct boxes", len(boxes))
print(Counter(r["rel"][1] if isinstance(r["rel"][1],str) else 'x' for r in REC))
ks=sorted(set(x[0] for x in inst)); print("pieces", ks)
