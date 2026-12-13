"""R21: the face table of G at mirror and one-unit-parent circles, read off the real tilde tiling (not from names).
For every circle q with c0 <= K, no line parent, at most one unit parent, in Annals order (c(P0) > c(P1) > c(P2)) or
mirror order (c(P0) > c(P2) > c(P1)):
  - build the tilde cells T~1+ = T1+ minus Q4- (Q4- = S4+ belongs to the T1- cell), T1-, T2+-, T3+- and their
    translates by a v01 + b v02 (stored slots; v0i = i v_i0), |a|, |b| <= W;
  - for each face orbit F of annals_rho.FACES, take the source triple (relabelled by L23's mren at mirror circles),
    find its common vertex x (must be unique) and list ALL tilde cells having a square at x;
  - check: exactly 3 cells at x (no 4-cell point; (F2)); the 12 x's are pairwise distinct mod nothing (same window);
  - compare the 3 cells (orbit, offset), normalised by a common translation, with the face string of FACES:
      Annals order: the string itself;
      mirror: (A) mren on names, offsets KEPT  vs  (B) mren on names, offsets mapped by M(a, b) = (b - a, b),
      which is the map kappa induces on L (kappa(v_0i) = -eps v'_0i', R16 S3; for eps = -1 composed with sigma).
Usage: python3 r21_faces.py K L23_DIR [--mutM]   (--mutM: use M(a,b) = (a, b - a), a wrong map, as a mutant)"""
import sys
sys.path.insert(0, sys.argv[2]); sys.argv = [sys.argv[0], sys.argv[1], "--unit"] + sys.argv[3:]
from collections import Counter
import annals_odo as AO, annals_rho as R, annals_succ as SU
from annals_odo import gi, verts_of

K = int(sys.argv[1]); W = 3; MUT = "--mutM" in sys.argv
quads = AO.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())

def parse(face):
    out = []
    for tok in face.split():
        n, o = tok.split("@"); out.append((n, (0, 0) if o == "0" else tuple(int(t) for t in o.strip("()").split(","))))
    return out
def norm(cells):
    cells = sorted(cells); b = cells[0][1]
    return tuple(sorted((n, (o[0] - b[0], o[1] - b[1])) for n, o in cells))
M = (lambda o: (o[0], o[1] - o[0])) if MUT else (lambda o: (o[1] - o[0], o[1]))
PHI = {"T1+": "T1+", "T1-": "T1-", "T2+": "T3+", "T2-": "T3-", "T3+": "T2+", "T3-": "T2-"}

st = Counter(); bad = []
for q in sorted(quads.values(), key=lambda q: q.C):
    r = [p[0] for p in q.P]
    if 0 in r or r.count(1) > 1: continue
    if r[0] > r[1] > r[2]: orient = "annals"
    elif r[0] > r[2] > r[1]: orient = "mirror"
    else: continue
    unit = "one unit parent" if 1 in r else "no unit parent"
    T, _ = SU.config(q, quads)
    q4 = T.get("Q4-", set())
    tl = {"T1+": T["T1+"] - q4, "T1-": T["T1-"], "T2+": T["T2+"], "T2-": T["T2-"], "T3+": T["T3+"], "T3-": T["T3-"]}
    vs, _ = AO.vi0(q); v01, v02 = gi(vs[0]), gi(vs[1])
    def cells_at(x):
        sqs = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
        out = set()
        for n, S in tl.items():
            for a in range(-W, W + 1):
                for b in range(-W, W + 1):
                    t = (a * v01[0] + b * v02[0], a * v01[1] + b * v02[1])
                    if any((s[0] - t[0], s[1] - t[1]) in S for s in sqs): out.add((n, (a, b)))
        return out
    xs = []
    for face, src in R.FACES:
        if orient == "mirror": src = tuple(SU.mren(n) for n in src)
        common = set.intersection(*[verts_of(T[n]) for n in src])
        if len(common) != 1: bad.append(("not unique", q.C, face)); continue
        (x,) = tuple(common); xs.append(x)
        cs = cells_at(x)
        st[(orient, unit, "cells at rho", len(cs))] += 1
        if len(cs) != 3: bad.append(("cells", q.C, face, sorted(cs))); continue
        got = norm(cs); lit = parse(face)
        if orient == "annals":
            ok = got == norm(lit); st[(orient, unit, "face = FACES string", ok)] += 1
            if not ok: bad.append(("annals face", q.C, face, got))
        else:
            A = norm([(PHI[n], o) for n, o in lit]); B = norm([(PHI[n], M(o)) for n, o in lit])
            st[(orient, unit, "face = (A) offsets kept", got == A)] += 1
            st[(orient, unit, "face = (B) offsets mapped by M", got == B)] += 1
            if got != B: bad.append(("mirror face", q.C, face, got, B))
    st[(orient, unit, "12 distinct rho", len(set(xs)) == 12)] += 1
    if len(set(xs)) != 12: bad.append(("rho not distinct", q.C))
for k in sorted(st, key=str): print(k, st[k])
print("failures:", len(bad), bad[:4])
print("# RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
