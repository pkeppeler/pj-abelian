"""L23 M26 (P4, vertex positions): the actual rho(F) for every face orbit of Claim 7.7's graph G, on every generic circle
(two parents > 1, Annals' normalisation c1 > c2 > c3) with c0 <= K. For each face orbit, its source triple
(annals_77graph.py / REPORT 11.7) is placed on the real tiles:
  T_i^+-  = Def. 9.3 subtiles of T0;  R_i^t = T_i^+- +- v_0j / v_0k (e.leftdecomp);
  Q_i^+-, S_i^+- = Def. 9.3 subtiles of T1^+ / T1^- (C1's own quadruple; C4 the parent of C1 not in q).
rho(F) = the common vertex of the source triple's footprints. Checked: it is UNIQUE (touching triple), and it lies on all
three tiles of F. Output, one line per (circle, face):
  RHO c0 w0 | face | source triple | rho - cent(T0) (doubled, i.e. 2 rho - D0)
Usage: python3 annals_rho.py K [--down] > log
  --down (M28, for L21's (T7-g)): at x, the member owning two squares is decomposed one level (Def. 9.3 subtiles);
  (i) one sub-piece owns both squares; (ii) the sub-triple (that sub-piece + the other two members) is again a T4/T5
  instance (which, centre quadruple, rotation s), and x is its unique common vertex. One DOWN line per (circle, face)."""
import sys
from collections import Counter
import annals_odo as AO
from annals_odo import ga, gs, gi, gk, verts_of

ROT = ((1, 2, 3), (2, 3, 1), (3, 1, 2))
FACES = [  # (face tiles with offsets in basis (v01, v02)), source triple names
    ("T1+@0 T1-@0 T2+@0", ("Q2+", "S3-", "T2+")), ("T1+@0 T1-@0 T2-@0", ("Q3+", "S2-", "T2-")),
    ("T1+@0 T1-@(0,1) T3+@(0,1)", ("R11", "T1-", "T3+")), ("T1+@0 T1-@(0,1) T3-@0", ("R11", "R32", "T1-")),
    ("T1+@0 T1-@(1,1) T2+@(1,1)", ("R10", "T1-", "T2+")), ("T1+@0 T1-@(1,1) T2-@0", ("R10", "R23", "T1-")),
    ("T1+@0 T2+@0 T3-@0", ("Q2+", "T2+", "T3-")), ("T1+@0 T2+@(1,1) T3+@(0,1)", ("R10", "R31", "T2+")),
    ("T1-@0 T2-@(-1,-1) T3-@(0,-1)", ("R12", "R33", "T2-")), ("T1-@0 T2-@0 T3+@0", ("S2-", "T2-", "T3+")),
    ("T2+@0 T2-@(-1,0) T3+@(-1,0)", ("R20", "T2-", "T3+")), ("T2+@0 T2-@(-1,0) T3-@0", ("R20", "R33", "T2-"))]

DOWN = "--down" in sys.argv
MIRROR = "--mirror" in sys.argv   # M32: also the transposed-order circles c(P0) > c(P2) > c(P1), FACES relabelled
MIRROR_SLOT = {1: 1, 2: 3, 3: 2}; MIRROR_T = (1, 0, 3, 2)
def mren(n):
    k, i, rest = n[0], int(n[1]), n[2:]
    return k + str(MIRROR_SLOT[i]) + (rest if k in "TQS" else str(MIRROR_T[int(rest)]))

def tri_pattern(pcs):
    """pcs: three (circle, doubled centroid). Is it a T4/T5 instance (some ordering, rotation s) for the quadruple of
    one of its circles (centre D0, with D0's own parent vectors vi0(quads[D0]))? Returns a description or None."""
    import itertools
    for (X, Y, Z) in itertools.permutations(pcs):
        D0 = X[0]
        if D0 not in QUADS: continue
        qq = QUADS[D0]; vs, _ = AO.vi0(qq)
        par = {P: vs[m] for m, P in enumerate(qq.P)}
        def rot(s_, v):
            for _ in range(s_): v = gi(v)
            return v
        dY = gs(Y[1], X[1]); dZ = gs(Z[1], X[1])
        for Pi, vi in par.items():
            v0i = gi(vi)
            for s_ in range(4):
                # T4: Y same circle as X at +i^s v_i0 (doubled: 2 v), Z of circle Pi at i^s (v_i0 + v_0i)
                if Y[0] == D0 and Z[0] == Pi and dY == rot(s_, gk(2, vi)) and dZ == rot(s_, ga(vi, v0i)):
                    return "T4 centre %s parent %s s=%d" % (D0, Pi, s_)
                for Pj, vj in par.items():
                    if Pj == Pi: continue
                    if Y[0] == Pi and Z[0] == Pj and dY == rot(s_, ga(vi, v0i)) and dZ == rot(s_, gs(vj, gi(vj))):
                        return "T5 centre %s parents %s,%s s=%d" % (D0, Pi, Pj, s_)
    return None

def down(x, src, T, META):
    sqs = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]     # NE NW SW SE
    own = {nm: [s_ for s_ in sqs if s_ in T[nm]] for nm in src}
    tags = []
    def subpieces(nm):
        C, P, t = META[nm]
        if P.kind != "gen": return None
        return [(u["lab"], u["C"], u["P"], ga(t, u["t"])) for u in P.subs if not u["deg"]]
    def owner_down(nm, s_):
        sp = subpieces(nm)
        if sp is None: return ("(unit, no decomposition)", META[nm][0], META[nm][1], META[nm][2])
        hit = [p for p in sp if (s_[0] - p[3][0], s_[1] - p[3][1]) in p[2].sq]
        return hit[0] if len(hit) == 1 else (("overlap" if hit else "none"), None, None, None) if len(hit) != 1 else hit[0]
    two = [nm for nm in src if len(own[nm]) == 2]
    if len(two) != 1:
        return "no unique two-square member: %s" % {k: len(v) for k, v in own.items()}, ["no unique 2-square member"]
    m = two[0]
    o2 = [owner_down(m, s_) for s_ in own[m]]
    lab_pair = [(o[0], o[1]) for o in o2]
    same = len({o[0] for o in o2}) == 1 and o2[0][1] is not None
    tags.append("(i) two squares of the 2-square member in ONE sub-piece: %s" % same)
    def piece_of(o): return (o[1], (o[2].D[0] + 2 * o[3][0], o[2].D[1] + 2 * o[3][1]))
    others = [nm for nm in src if nm != m]
    out = "member %s squares -> %s" % (m, lab_pair)
    if same:
        pa = tri_pattern([piece_of(o2[0])] + [(META[o][0], (META[o][1].D[0] + 2 * META[o][2][0], META[o][1].D[1] + 2 * META[o][2][1])) for o in others])
        full = [piece_of(o2[0])]
        okf = True
        for o in others:
            od = owner_down(o, own[o][0])
            if od[1] is None: okf = False; break
            full.append(piece_of(od))
        pb = tri_pattern(full) if okf else None
        tags.append("(ii-a) only member decomposed: %s" % ("T4/T5" if pa else "no pattern"))
        tags.append("(ii-b) all members decomposed: %s" % ("T4/T5" if pb else "no pattern"))
        out += "; (ii-a) %s; (ii-b) %s" % (pa, pb)
    return out, tags

def main():
    K = int(sys.argv[1]); quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
    global QUADS; QUADS = quads
    st = Counter(); bad = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        rr = [p[0] for p in q.P]
        if 0 in rr or rr.count(1) > ("--unit" in sys.argv) or (rr.count(1) == 1 and rr[0] <= 4): continue
        isu = rr.count(1) == 1
        ism = q.P[0][0] > q.P[2][0] > q.P[1][0]
        if not (q.P[0][0] > q.P[1][0] > q.P[2][0]) and not (MIRROR and ism): continue
        vs, _ = AO.vi0(q); v0 = {m + 1: gi(vs[m]) for m in range(3)}
        sub = {u["lab"]: u for u in q.subs}
        T = {}; META = {}      # META[name] = (circle, canonical P, translation t)
        for i in (1, 2, 3):
            for sg in "+-":
                u = sub[(i, sg)]; T["T%d%s" % (i, sg)] = {(x + u["t"][0], y + u["t"][1]) for (x, y) in u["P"].sq}
                META["T%d%s" % (i, sg)] = (u["C"], u["P"], u["t"])
        def sh(S, v): return {(x + v[0], y + v[1]) for (x, y) in S}
        for (i, j, k) in ROT:
            for nm, base, v in (("R%d0" % i, "T%d+" % i, v0[k]), ("R%d1" % i, "T%d+" % i, gk(-1, v0[j])),
                                ("R%d2" % i, "T%d-" % i, gk(-1, v0[k])), ("R%d3" % i, "T%d-" % i, v0[j])):
                T[nm] = sh(T[base], v); C_, P_, t_ = META[base]; META[nm] = (C_, P_, ga(t_, v))
        Q1 = quads[q.P[0]]; C4 = [P for P in Q1.P if P not in q.P][0]
        idx = {C4: 4, q.P[1]: 2, q.P[2]: 3}
        for sgT, pre in (("+", "Q"), ("-", "S")):
            t1 = sub[(1, sgT)]
            for u in Q1.subs:
                if u["deg"]: continue
                nm = "%s%d%s" % (pre, idx[u["C"]], u["lab"][1])
                T[nm] = {(x + t1["t"][0] + u["t"][0], y + t1["t"][1] + u["t"][1]) for (x, y) in u["P"].sq}
                META[nm] = (u["C"], u["P"], ga(t1["t"], u["t"]))
        for face, src in FACES:
            if MIRROR and ism: src = tuple(mren(n) for n in src)
            common = set.intersection(*[verts_of(T[n]) for n in src])
            ok = len(common) == 1
            if ok:
                (r,) = tuple(common)
                if not DOWN:
                    print("RHO %d %s | %s | %s | %s" % (q.C[0], q.C[1], face, " ".join(src), (2 * r[0] - q.D[0], 2 * r[1] - q.D[1])))
                else:
                    line, tags = down(r, src, T, META)
                    print("DOWN %d %s | %s | %s | %s" % (q.C[0], q.C[1], face, " ".join(src), line))
                    for t_ in tags: st[t_] += 1
                    pass
            if MIRROR: st[("mirror" if ism else "Annals order", "one unit parent" if isu else "no unit parent", "unique" if ok else "NOT unique")] += 1
            st["unique common vertex" if ok else "NOT unique (%d)" % len(common)] += 1
            if not ok: bad.append((q.C, face, len(common)))
    for k in sorted(st, key=str): print("#", k, st[k])
    print("# failures:", len(bad), bad[:5]); print("# RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
