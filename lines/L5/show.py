import sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, ".")
from sandpile.core import load
import os
IDS=os.environ["IDS"]
W=int(sys.argv[1]); Hs=[int(h) for h in sys.argv[2].split(",")]
fig,ax=plt.subplots(1,len(Hs),figsize=(4*len(Hs),6))
for a_,H in zip(np.atleast_1d(ax),Hs):
    a=load(f"{IDS}/w{W}_h{H}.raw",W,H)
    a_.imshow(a,cmap="viridis",interpolation="nearest"); a_.set_title(f"{W}x{H}")
plt.tight_layout(); plt.savefig(sys.argv[3],dpi=90)
