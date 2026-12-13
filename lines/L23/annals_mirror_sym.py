"""L23 M34: mirror-orientation circles, symbolic (P1 and P2's TRI for the relabelled figure).

Mirror circle: stored slots (P1, P2, P3) with c(P1) > c(P3) > c(P2), i.e. Annals' (C1, C2, C3) = stored (1, 3, 2).
Genealogy in STORED labels: 2 is a parent of 1, 3 is a parent of 1, and 2 is a parent of 3 (Annals: C3 parent of C2).
Lemma 5.1(c), v(child, parent) = i v(parent, child), therefore gives
    v12 = i v21,  v13 = i v31   (as in Annals order),
    v23 = -i v32                (Annals order: v23 = +i v32)      <- the ONLY change,
and Q2 = (C2; C3, C5, C6) becomes (stored 3; stored 2, ...).
Def. 7.1 / e.leftdecomp placements use only v21, v32, v13 and v_0i, never v23. So they are the same linear forms in
both orientations; annals_76sym.py --mirror VAL confirms this on the real data.
Checks (exact, POLY degree 1 in v21, v32):
  P1m  every triangle of the RELABELLED figure (slots 2<->3, R index t -> (1,0,3,2); annals_succ.mren) containing an
       R tile is an exact T3/T4/T5 instance for Q1 = (1; 2, 3, 4) or Q2 = (3; 2) under the mirror genealogy;
  P1x  control: the UNrelabelled figure triangles under the mirror genealogy (how many fail);
  P2m  P2's TRI (C2/C3 triples of f.doubledecomp, no overlapping pair) relabelled, for Q2 = (3; 2).
Usage: python3 annals_mirror_sym.py"""
import sys, itertools
import annals_96sym as S
import annals_75sym as P1
import annals_76sym as P2
import annals_tiles73 as A7
from annals_succ import mren

I = S.I; NEGI = S.gq(0, -1)
# mirror genealogy: v23 = -i v32, a23 = +i a32 (a(child,parent) = -i a(parent,child), child 3, parent 2)
S.v[(2, 3)] = S.vscale(NEGI, S.v[(3, 2)]); S.a[(2, 3)] = S.vscale(I, S.a[(3, 2)])
S.PARENTS.clear(); S.PARENTS.update({0: [1, 2, 3], 1: [2, 3, 4], 3: [2], 2: []})
P2.Q2_SLOTS = (3, 2)
P1.QUADS.clear(); P1.QUADS.update({"Q1": (1, [2, 3, 4]), "Q2": (3, [2])})
assert S.vscale(I, S.v[(2, 3)]) == S.v[(3, 2)]          # v_0i = i v_i0 for D0 = 3, Di = 2

def p2name(n):   # P2 names: T/Q/S + index in {2,3,4} + sign; slots 2<->3, sign kept
    k, i, sg = n[0], int(n[1]), n[2:]
    return k + str({1: 1, 2: 3, 3: 2, 4: 4}[i]) + sg

def main():
    bad = []
    names, E, _ = A7.fig_from_txt(A7.FIG_TXT)
    adj = {frozenset(e) for e in E}
    tris = [t for t in itertools.combinations(sorted(names), 3) if all(frozenset(p) in adj for p in itertools.combinations(t, 2))]
    scope = [t for t in tris if any(x.startswith("R") for x in t)]
    nm = nx = 0
    for t in scope:
        tm = tuple(mren(x) for x in t)
        m = P1.match(tm)
        print("P1m", t, "->", tm, "->", m[0] if m else "NO MATCH")
        if m: nm += 1
        else: bad.append(("P1m", t))
        if not P1.match(t): nx += 1
    print("P1m: %d/%d relabelled Claim 7.5 triangles are exact T3/T4/T5 instances (mirror genealogy)" % (nm, len(scope)))
    print("P1x control: %d/%d UNrelabelled triangles fail under the mirror genealogy" % (nx, len(scope)))
    # P2: the 6 C2/C3 triples from the derived facts file
    fig = __file__.rsplit('/', 1)[0] + '/fig_tile5_adjacency.txt'
    pn, padj, pover = [], set(), set()
    for ln in open(fig):
        p = ln.split()
        if not p or p[0].startswith("#"): continue
        if p[0] == "TILE": pn.append(p[1])
        elif p[0] == "ADJ": padj.add(frozenset(p[1:3]))
        elif p[0] == "OVER": pover.add(frozenset(p[1:3]))
    C23 = [n for n in pn if n[1] in "23"]; n2 = k2 = 0
    for t in itertools.combinations(sorted(pn), 3):
        if not all(frozenset(p) in padj for p in itertools.combinations(t, 2)): continue
        if all(x[0] == "Q" or x == "S4+" for x in t) or all(x[0] == "S" or x == "Q4-" for x in t): continue
        if any(frozenset(p) in pover for p in itertools.combinations(t, 2)): continue
        if not all(x in C23 for x in t): continue
        tm = tuple(p2name(x) for x in t)
        m = P2.match(tm); n2 += 1; k2 += bool(m)
        print("P2m", t, "->", tm, "->", m if m else "NO MATCH")
        if not m: bad.append(("P2m", t))
    print("P2m: %d/%d relabelled C2/C3 triples are exact T4/T5 instances for Q2 = (3; 2)" % (k2, n2))
    print("failures:", bad); print("# RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
