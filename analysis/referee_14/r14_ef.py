"""R14 sec. 12: L21 JC.md 2.16 checks, own code (r14_96.py machinery; nothing from lines/).
 (A) symbolic: for the four (EF) pairs in the line-slot-3 Ford normalisation, which parent P gives the L relation
     (identity in generic v21, v32, a21, a32), using r14_96's two-normalisation engine;
 (B) geometric, every Ford circle 4 < c <= K with the line in slot 3: the same-sign seam ends of T0 (boundary vertices
     where T0 owns exactly two squares, split between T_j^s and T_k^s of the same sign) and which S-placement
     (C_i, s) owns each outside square there; compare with L21's claim
       E2 (T1-, T2- inside): NW by R11 = (C1, s=0), SW by R20 = (C2, s=3);
       E4 (T2+, T1+ inside): NE by R22 = (C2, s=1), SE by R13 = (C1, s=2);
     and the Lemma-0 partner of each (edge-adjacent inside square) is L-related to it (numeric, Annals' strict L).
Usage: python3 -I r14_ef.py K"""
import sys, io, contextlib
from collections import Counter
K = sys.argv[1] if len(sys.argv) > 1 else "300"
sys.argv = ["r14_96.py", K]; G = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(open("r14_96.py").read(), "r14_96.py", "exec"), G)
sp, I_ = G["sp"], G["I_"]
# (A)
v, a, par, Ls = G["setup"](2)        # line in data slot 2 = Annals slot 3
def Lvia(ii, d_c, d_s):
    out = []
    for P in par.get(ii, []):
        for t in (1, -1):
            if G["zero"](d_c - t * v[(P, ii)]) and G["zero"](d_s - t * a[(P, ii)]): out.append((P, t))
    return out
vkj = {1: v[(3, 2)], 2: v[(1, 3)], 3: v[(2, 1)]}; akj = {1: a[(3, 2)], 2: a[(1, 3)], 3: a[(2, 1)]}
print("(A) symbolic, line in slot 3 (Annals C3 = line; P = 3 means via the line):")
for (ii, s, jj, sgn, name) in ((1, 0, 1, -1, "E2 NW-NE (R11, T1-)"), (2, 3, 2, -1, "E2 SW-SE (R20, T2-)"),
                               (2, 1, 2, 1, "E4 NE-NW (R22, T2+)"), (1, 2, 1, 1, "E4 SE-SW (R13, T1+)")):
    hc = I_**s * (v[(ii, 0)] + v[(0, ii)]) / 2; hs = (-I_)**s * (a[(ii, 0)] + a[(0, ii)]) / 2
    kc = sgn * (vkj[jj] - I_ * vkj[jj]) / 2; ks = sgn * (akj[jj] + I_ * akj[jj]) / 2
    print(f"   {name}: L via (P, sign) = {Lvia(ii, kc - hc, ks - hs)}")
# (B)
AQ, TILE, place, subs, verts = G["AQ"], G["TILE"], G["place"], G["subs"], G["verts"]
add, sub, mi, mmi, vi0, ai0 = G["add"], G["sub"], G["mi"], G["mmi"], G["vi0"], G["ai0"]
st = Counter(); bad = []
for C0, q in sorted(AQ.items(), key=lambda t: t[0][0]):
    P = q[1]
    if C0[0] <= 4 or P[2][0] != 0: continue          # Ford, line in slot 3 only
    h0 = place(C0, TILE[C0][1], (0, 0)); S0 = subs(h0)
    lab = {}; 
    for (k_, (s_, sg)) in S0:
        for sq in k_["sq"]: lab.setdefault(sq, set()).add((s_ + 1, "+" if sg == 1 else "-"))
    V = vi0(*q[2]); Aa = ai0(*q[3])
    plc = {}
    for i in range(2):
        sv = add(V[i], mi(V[i])); sa = add(Aa[i], mmi(Aa[i]))
        for s in range(4):
            h = place(P[i], add(h0["X"], sv), sa)
            for sq in h["sq"]: plc.setdefault(sq, set()).add((i + 1, s))
            sv = mi(sv); sa = mmi(sa)
    T0sq = h0["sq"]
    for x in verts(T0sq):
        around = [(x[0] + dx, x[1] + dy) for dx in (-1, 1) for dy in (-1, 1)]   # doubled centres of the 4 squares
        ins = [s for s in around if s in T0sq]
        if len(ins) != 2: continue
        labs = [lab[s] for s in ins]
        if any(len(l) != 1 for l in labs): continue
        (j1, s1), (j2, s2) = list(labs[0])[0], list(labs[1])[0]
        if j1 == j2 or s1 != s2: continue                 # same-sign seam end between two different subtiles
        end = "E2" if s1 == "-" else "E4"
        for o in [s for s in around if s not in T0sq]:
            owners = plc.get(o, set())
            # edge-adjacent inside square (shares an edge with o): differs in exactly one coordinate
            adj = [s for s in ins if (s[0] == o[0]) != (s[1] == o[1])][0]
            st[(end, tuple(sorted(lab[adj])), tuple(sorted(owners)))] += 1
for k_ in sorted(st): print("   (B)", k_, st[k_])
