"""R21 (item 2): coverage of L27's A. W2 10.12/10.13 define A as THE level-1 subtile of T0 owning two squares at a
level-1 junction x (x = rho of one of the four junction faces), when A is a Diamond tile. L27's scripts (dgg_inv.py,
diamond_term.py) instead pick A among the T-members of the face's SOURCE triple. Independent census, from the real
tiles: for every generic C0 (Annals or mirror order, at most one unit parent) with a Diamond parent, every junction
face, compute x, the owner (level-1 subtile T_i^+-) of each square at x, the two-square owner A, its circle kind, and
whether A is itself a member of the source triple.
Kinds: U unit, F Ford (a line parent, includes c = 4), D Diamond (two unit parents, no line), g generic.
Usage: python3 r21_junction_A.py K L23_DIR"""
import sys
sys.path.insert(0, sys.argv[2]); sys.argv = [sys.argv[0], sys.argv[1], "--unit"]
from collections import Counter
import annals_odo as AO, annals_succ as SU
from annals_odo import verts_of
K = int(sys.argv[1]); quads = AO.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
def kind(C):
    if C[0] == 1: return "U"
    if C[0] == 0: return "L"
    r = [p[0] for p in quads[C].P]
    return "F" if 0 in r else "D" if r.count(1) >= 2 else "g"
st = Counter(); ex = []
for q in sorted(quads.values(), key=lambda q: q.C):
    if not (SU.generic(q) or SU.mirror(q)): continue
    fam = "".join(sorted(kind(P) for P in q.P))
    if "D" not in fam: continue
    T, META = SU.config(q, quads)
    for face, src in SU.faces(q):
        if not all("@0" in t for t in face.split()): continue
        (x,) = tuple(set.intersection(*[verts_of(T[n]) for n in src]))
        sqs = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
        own = {}
        for s in sqs:
            o = [n for n in ("T1+", "T1-", "T2+", "T2-", "T3+", "T3-") if s in T[n]]
            own[s] = o[0] if len(o) == 1 else ("Q4-overlap" if len(o) == 2 else "outside")
        cnt = Counter(own.values())
        two = [n for n, c in cnt.items() if c == 2]
        if len(two) != 1: st[(fam, "no unique two-square subtile", str(sorted(cnt.items())))] += 1; continue
        A = two[0]
        if A in ("Q4-overlap", "outside"): st[(fam, "two-square owner", A)] += 1; continue
        kA = kind(META[A][0])
        inSrc = A in src
        st[(fam, "A", A[:2], kA, "A in source triple" if inSrc else "A NOT in source triple")] += 1
        if kA == "D" and not inSrc and len(ex) < 5: ex.append((q.C, face, A, src))
        if kA == "D" and not inSrc:
            # level-0 strict step (W2 10.14 step 1): one source member holds both A-squares and it is a Def. 9.3 piece
            # of A (Q pieces for T1+, S pieces for T1-), so x is not a split tip of A by the split-tip lemma 10.1 (E1)
            sqA = [s for s in sqs if own[s] == A]
            hold = [n for n in src if all(s in T[n] for s in sqA)]
            piece = len(hold) == 1 and hold[0][0] == ("Q" if A == "T1+" else "S") and T[hold[0]] <= T[A]
            st[(fam, "A = T1 Diamond: one source member holds both A-squares and is a Def. 9.3 piece of A", piece)] += 1
for k in sorted(st, key=str): print(k, st[k])
tot = sum(v for k, v in st.items() if len(k) == 5 and k[3] == "D")
miss = sum(v for k, v in st.items() if len(k) == 5 and k[3] == "D" and k[4].startswith("A NOT"))
print("# Diamond two-square A at junctions: %d; not a member of the source triple: %d" % (tot, miss))
for e in ex: print("EX", e)
