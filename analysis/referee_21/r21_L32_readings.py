"""R21 item 3 (L32 NOTES sec. 1 corollary, sec. 2 (L)): every reading of each of the six faces' source triples as a
Lemma 7.3 instance, independently of L32's and L23's matchers. Exact sympy, v21 = a+ib, v32 = c+id.
Pieces (relative to cent T0): T_i^+- = +-w_i, R_i^t (e.leftdecomp), and the Def. 7.1 pieces of T1+- for
Q1 = (C1; C4, C2, C3) in its stored order (C4, C2, C3): stored vectors u21 = v21 + i v32, u32 = v32, u13 = v13 - i v32
(inverse successor step); piece of Q1-slot m at cent(T1^sg) +- (u_kj - i u_kj)/2, (k,j) = (3,2),(1,3),(2,1).
Q_i^+- are T1+'s pieces, S_i^+- are T1-'s (i = circle 2, 3, 4).
Readings searched: every ordering, centre circle C1 (parents C4, C2, C3) or C2 (parent C3; Annals) / stored 3
(parent stored 2; mirror), every parent, every s; T4, and T5 on BOTH pair orders (rotation pairs are instances;
reversed pairs are recorded separately). Mirror q: source triples are mren images, genealogy v(2,3) = -i v32.
Expected (L32 sec. 2 (L)): exactly one instance reading per triple, with the listed X and s.
Usage: python3 r21_L32_readings.py"""
import sys, itertools
import sympy as sp
a, b, c, d = sp.symbols("a b c d", real=True); I = sp.I
v21 = a + I * b; v32 = c + I * d; v13 = -v21 - v32
w = {1: (v32 - I * v32) / 2, 2: (v13 - I * v13) / 2, 3: (v21 - I * v21) / 2}
vi0 = {1: v13 - I * v21, 2: v21 - I * v32, 3: v32 - I * v13}; v0 = {i: I * vi0[i] for i in vi0}
pos = {}
for (i, j, k) in ((1, 2, 3), (2, 3, 1), (3, 1, 2)):
    pos["T%d+" % i] = (i, w[i]); pos["T%d-" % i] = (i, -w[i])
    pos["R%d0" % i] = (i, w[i] + v0[k]); pos["R%d1" % i] = (i, w[i] - v0[j])
    pos["R%d2" % i] = (i, -w[i] - v0[k]); pos["R%d3" % i] = (i, -w[i] + v0[j])
u21, u32, u13 = v21 + I * v32, v32, v13 - I * v32
uw = {4: (u32 - I * u32) / 2, 2: (u13 - I * u13) / 2, 3: (u21 - I * u21) / 2}   # Q1 slots (C4, C2, C3)
for pre, sg in (("Q", 1), ("S", -1)):
    for circ in (2, 3, 4):
        pos["%s%d+" % (pre, circ)] = (circ, sg * w[1] + uw[circ]); pos["%s%d-" % (pre, circ)] = (circ, sg * w[1] - uw[circ])
def z(e): return sp.expand(e) == 0
def mren(n):
    k, i, r = n[0], int(n[1]), n[2:]
    if k in "TQS": return k + str({1: 1, 2: 3, 3: 2, 4: 4}[i]) + r
    return k + str({1: 1, 2: 3, 3: 2}[i]) + str((1, 0, 3, 2)[int(r)])
def quads(orient):
    p1 = {2: v21, 3: -I * v13}; p1[4] = -(p1[2] + p1[3])       # parent -> C1 vectors
    Q = {1: ((4, 2, 3), p1)}
    if orient == "annals": Q[2] = ((3,), {3: v32})
    else: Q[3] = ((2,), {2: -I * v32})
    return Q
def readings(tri, Q):
    out = []
    for X, Y, Z in itertools.permutations(tri):
        (cX, oX), (cY, oY), (cZ, oZ) = pos[X], pos[Y], pos[Z]
        if cX not in Q: continue
        order, vv = Q[cX]
        rp = {(order[m], order[(m + 1) % len(order)]) for m in range(len(order))} if len(order) > 1 else set()
        for s in range(4):
            r = I ** s
            for Di, v in vv.items():
                h = (v + I * v) / 2
                if cY == cX and cZ == Di and z(oY - oX - r * v) and z(oZ - oX - r * h): out.append(("T4", X, s))
                for Dj, vj in vv.items():
                    if Dj == Di or cY != Di or cZ != Dj: continue
                    if z(oY - oX - r * h) and z(oZ - oX - r * (vj - I * vj) / 2):
                        out.append(("T5" if (Di, Dj) in rp else "T5-REVERSED", X, s, (Di, Dj)))
    return out
FACES = [("T-only+", ("Q2+", "T2+", "T3-")), ("T-only-", ("S2-", "T2-", "T3+")), ("overlap(T2+)", ("Q2+", "S3-", "T2+")),
         ("overlap(T2-)", ("Q3+", "S2-", "T2-")), ("T5+", ("R10", "R31", "T2+")), ("T5-", ("R12", "R33", "T2-"))]
EXP = {("annals", "T-only+"): ("T4", "T2+", 3), ("annals", "T-only-"): ("T4", "T2-", 1), ("annals", "overlap(T2+)"): ("T4", "Q2+", 1),
       ("annals", "overlap(T2-)"): ("T4", "S2-", 3), ("annals", "T5+"): ("T5", "R10", 0), ("annals", "T5-"): ("T5", "R12", 2),
       ("mirror", "T-only+"): ("T4", "Q3+", 3), ("mirror", "T-only-"): ("T4", "S3-", 1), ("mirror", "overlap(T2+)"): ("T4", "T3+", 1),
       ("mirror", "overlap(T2-)"): ("T4", "T3-", 3), ("mirror", "T5+"): ("T5", "R11", 0), ("mirror", "T5-"): ("T5", "R13", 2)}
ok = True
for orient in ("annals", "mirror"):
    for name, src in FACES:
        tri = tuple(mren(n) for n in src) if orient == "mirror" else src
        rs = readings(tri, quads(orient)); inst = [r for r in rs if r[0] != "T5-REVERSED"]
        good = len(inst) == 1 and inst[0][:3] == EXP[(orient, name)]
        ok &= good
        print(orient, name, tri, "instance readings:", inst, "| reversed-pair T5 matches:", [r for r in rs if r[0] == "T5-REVERSED"], "| L32 (L):", EXP[(orient, name)], "OK" if good else "MISMATCH")
# mutant: drop the i in u21 (wrong inverse step) -> junction readings must change
print("# RESULT", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
