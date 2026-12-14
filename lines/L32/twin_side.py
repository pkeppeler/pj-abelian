"""L32: side test for the |P| = 2 phase choice (PREREG_side.md). Reads the per-class gamma-threshold counts and the
data class from twin_phases_{W}.log (committed), the patch centroids from L29's owner maps.
Usage: python3 twin_side.py DATA_DIR"""
import sys, os, re, json
from fractions import Fraction as Fr
import numpy as np
D = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
def refl_equiv(A, B):
    for (a, b) in ((B[0], B[1]), (B[1], B[0])):
        c = -B[2]
        if A[0] + A[1] == a + b and (A[0] - a).denominator == 1 and (A[2] - c).denominator == 1: return True
    return False
rule = None; allok = True
for W in (3001, 4800, 7801):
    info = {}
    for line in open(os.path.join(HERE, "twin_phases_%d.log" % W)):
        m = re.match(r"W=\d+ (\w+) A=\(([^)]*)\).*per class \{([^}]*)\} \| data = class \[([0-9, ]*)\]", line)
        if not m: continue
        A = tuple(Fr(x) for x in m.group(2).split(","))
        cnt = {int(k): int(v) for k, v in (kv.split(":") for kv in m.group(3).split(","))}
        data = [int(x) for x in m.group(4).split(",") if x.strip()]
        info[A] = (m.group(1), cnt, data)
    recs = json.load(open(os.path.join(D, "w%d_patches.json" % W)))["pieces"]
    own = np.load(os.path.join(D, "w%d_patch_owner.npz" % W))["owner"]
    cen = {}
    for r in recs:
        A = tuple(Fr(x) for x in r["A"])
        if A in info: ys, xs = np.nonzero(own == r["id"]); cen[A] = (ys.mean(), xs.mean())
    ties = [A for A, (_, c, _) in info.items() if len(set(c.values())) < len(c)]
    lab = {A: ("maj" if d and c[d[0]] == max(c.values()) else "min") for A, (_, c, d) in info.items() if A not in ties}
    pairs = []
    keys = sorted(info, key=str)
    for i, A in enumerate(keys):
        for B in keys[i + 1:]:
            if refl_equiv(A, B): pairs.append((A, B))
    paired = {x for p in pairs for x in p}
    print("W=%d |P|=2 Hessians %d (kinds %s), ties %d, in mirror pairs %d, unpaired %d" % (W, len(info), sorted({k for k, _, _ in info.values()}), len(ties), len(paired), len(info) - len(paired)))
    sides = {1: [], -1: []}; n3 = True
    for A, B in pairs:
        dy, dx = cen[A][0] - cen[B][0], cen[A][1] - cen[B][1]
        sA = int(np.sign(dy if abs(dy) >= abs(dx) else dx)); sB = -sA
        split_eq = sorted(info[A][1].values()) == sorted(info[B][1].values()); n3 &= split_eq
        for X, s in ((A, sA), (B, sB)):
            if X in lab: sides[s].append(lab[X])
        print("  pair A=(%s) side %+d %s split %s | A'=(%s) side %+d %s split %s | axis %s | N3 %s" % (",".join(map(str, A)), sA, lab.get(A), sorted(info[A][1].values()),
              ",".join(map(str, B)), sB, lab.get(B), sorted(info[B][1].values()), "row" if abs(dy) >= abs(dx) else "col", split_eq))
    n1 = bool(sides[1]) and bool(sides[-1])
    hmaj = all(l == "maj" for s in sides.values() for l in s)
    hpos = (n1 and len(set(sides[1])) == 1 and len(set(sides[-1])) == 1 and sides[1][0] != sides[-1][0])
    unpaired = [lab.get(A) for A in info if A not in paired]
    print("  side +1: %s ; side -1: %s ; unpaired labels: %s" % (sides[1], sides[-1], unpaired))
    print("  gates: N1 (both sides present) %s, N2 ties excluded %d, N3 equal splits across pairs %s" % (n1, len(ties), n3))
    cons = "H_maj" if hmaj else ("H_pos" if hpos else "neither")
    if W == 3001:
        rule = cons; print("  RULE read off 3001: %s" % rule)
    else:
        ok = n1 and n3 and cons == rule; allok &= ok
        print("  HELD OUT: consistent with %s -> %s" % (cons, "PASS" if ok else ("UNDECIDED (gate)" if not (n1 and n3) else "FAIL")))
print("# rule %s; held-out %s" % (rule, "PASS" if allok else "not passed"))
