"""R17: L21 JC.md 2.46 (fa02e2c), Lemma C and the Y-centred successor, checked with my own code on L23's data.
Rows: every even-s T4 source triple of annals_succ.faces (L23, imported read-only; '--unit' as L21's r2_bridge sets it).
Own code: which members are X (centre), Y = X + i^s v_i0 and Z (from Q's own v_i0); the two-square member; the frame
of W = the two-square T_Q-translate (X if the two-square member is X or Z, Y if it is Y); W's L-complex (Q's six cells,
T1+ replaced by T1+ minus Q4^-, translated by t_W + L, L = span(v01, v02) of Q); the cell owning each square at x.
Checks per row:
  C1  exactly 3 distinct cells own the 4 squares at x;
  C2  the partition of the 4 squares by cell equals the partition by member (X, Y, Z);
  C3  W's cell is one of W's own six cells (lambda = 0 in W's frame): U = that Def. 9.3 piece (tilde for T1+);
  C4  H_Z: Z's squares at x lie in one cell contained in Z;
  C5  x - t_W = rho_Q(f) + lambda for exactly one face f of G(Q) (annals_succ.rho_table), and the three cells at x are
      that face's members (mirror Q: phi-transported, names slots 2<->3 and offsets (a, b) -> (b - a, b), since Annals
      v_0k = -(stored v_0phi(k))) translated by ONE common lattice vector.
Usage: python3 r17_lemmaC.py K L23_DIR"""
import sys, itertools
sys.path.insert(0, sys.argv[2]); K = int(sys.argv[1]); sys.argv = ['x', '--unit']
import annals_succ as S, annals_odo as AO, annals_rho as R
from collections import Counter
quads = AO.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
def gi(a): return (-a[1], a[0])
def sq4(v): return [(v[0], v[1]), (v[0] - 1, v[1]), (v[0] - 1, v[1] - 1), (v[0], v[1] - 1)]
cellcache = {}
def cells_of(Q):
    if Q.C in cellcache: return cellcache[Q.C]
    sub = {u["lab"]: u for u in Q.subs if not u["deg"]}
    T1p, T1m = sub[(1, "+")]["sq"], sub[(1, "-")]["sq"]
    cells = {}
    for lab, u in sub.items():
        Ssq = set(u["sq"])
        if lab == (1, "+"): Ssq -= set(T1m)
        cells["T%d%s" % lab] = Ssq
    vs, _ = AO.vi0(Q); v01, v02 = gi(vs[0]), gi(vs[1]); det = v01[0] * v02[1] - v01[1] * v02[0]
    def coords(u):      # u = a v01 + b v02 ?
        a = (u[0] * v02[1] - u[1] * v02[0]); b = (v01[0] * u[1] - v01[1] * u[0])
        if a % det or b % det: return None
        return (a // det, b // det)
    cellcache[Q.C] = (cells, coords, sub)
    return cellcache[Q.C]
st = Counter(); bad = []
for q in sorted(quads.values(), key=lambda q: q.C[0]):
    if not (S.generic(q) or S.mirror(q)): continue
    T, META = S.config(q, quads)
    def piece(n): C, P, t = META[n]; return (C, (P.D[0] + 2 * t[0], P.D[1] + 2 * t[1]))
    for face, src in S.faces(q):
        common = set.intersection(*[AO.verts_of(T[n]) for n in src]); (x,) = tuple(common)
        kind, ix, D0, s_ = S.instance([piece(n) for n in src], quads)
        if kind != "T4" or s_ % 2: continue
        st["even-s T4 rows"] += 1
        Q = quads.get(D0)
        if Q is None: st["row: centre circle not in quads (unit?)"] += 1; continue
        if not (S.generic(Q) or S.mirror(Q)): st["row: Q Ford/Diamond (no G(Q))"] += 1; continue
        vs, _ = AO.vi0(Q)
        pcs = {n: piece(n) for n in src}
        same = [n for n in src if pcs[n][0] == D0]; other = [n for n in src if pcs[n][0] != D0]
        if len(same) != 2 or len(other) != 1: bad.append(("member circles", q.C, face)); continue
        Zn = other[0]; Xn = Yn = None
        for a, b in itertools.permutations(same):
            d = ((pcs[b][1][0] - pcs[a][1][0]) // 2, (pcs[b][1][1] - pcs[a][1][1]) // 2)
            dz = (pcs[Zn][1][0] - pcs[a][1][0], pcs[Zn][1][1] - pcs[a][1][1])   # doubled
            for i in range(3):
                v = vs[i]
                for _ in range(s_):
                    v = gi(v)
                v0i = gi(v)
                if d == v and dz == (v[0] + v0i[0], v[1] + v0i[1]): Xn, Yn = a, b
        if Xn is None: bad.append(("cannot identify X, Y", q.C, face)); continue
        role = {Xn: "X", Yn: "Y", Zn: "Z"}
        S4 = sq4(x); own = [[n for n in src if s in T[n]] for s in S4]
        if any(len(o) != 1 for o in own): bad.append(("squares at x not single-member", q.C, face, own)); continue
        own = [o[0] for o in own]
        two = [n for n in src if own.count(n) == 2]
        if len(two) != 1: bad.append(("no unique two-square member", q.C, face)); continue
        tw = role[two[0]]
        Wn = Yn if tw == "Y" else Xn
        tW = ((pcs[Wn][1][0] - Q.D[0]) // 2, (pcs[Wn][1][1] - Q.D[1]) // 2)
        cells, coords, sub = cells_of(Q)
        def cell(z):
            zl = (z[0] - tW[0], z[1] - tW[1]); hits = []
            for nm, cs in cells.items():
                for c in cs:
                    lam = coords((zl[0] - c[0], zl[1] - c[1]))
                    if lam is not None: hits.append((nm, lam)); break
            return hits
        cl = [cell(z) for z in S4]
        if any(len(h) != 1 for h in cl): bad.append(("square not in exactly one cell", q.C, face, cl)); continue
        cl = [h[0] for h in cl]
        c1 = len(set(cl)) == 3
        c2 = all((cl[a] == cl[b]) == (own[a] == own[b]) for a in range(4) for b in range(4))
        wcell = [cl[k] for k in range(4) if own[k] == Wn][0]
        c3 = wcell[1] == (0, 0)
        zc = [cl[k] for k in range(4) if own[k] == Zn][0]
        zsq = {(z[0] + tW[0] + zc[1][0] * 0, z[1]) for z in []}
        # Z's cell squares in absolute coordinates
        vs01 = gi(vs[0]); vs02 = gi(vs[1])
        lamv = (zc[1][0] * vs01[0] + zc[1][1] * vs02[0], zc[1][0] * vs01[1] + zc[1][1] * vs02[1])
        zcell_abs = {(c[0] + tW[0] + lamv[0], c[1] + tW[1] + lamv[1]) for c in cells[zc[0]]}
        c4 = zcell_abs <= T[Zn]
        rt = S.rho_table(Q, quads)
        xl2 = (2 * (x[0] - tW[0]) - Q.D[0], 2 * (x[1] - tW[1]) - Q.D[1])
        fm = []
        for f, off in rt.items():
            dd = ((xl2[0] - off[0]), (xl2[1] - off[1]))
            if dd[0] % 2 or dd[1] % 2: continue
            lam = coords((dd[0] // 2, dd[1] // 2))
            if lam is not None: fm.append((f, lam))
        c5 = len(fm) == 1
        if c5:
            f, lam = fm[0]
            members = []
            for tok in f.split():
                nm, o = tok.split("@"); o = (0, 0) if o == "0" else tuple(int(t) for t in o.strip("()").split(","))
                members.append((nm, (o[0] + lam[0], o[1] + lam[1])))
            if S.mirror(Q):   # phi: names slots 2<->3; Annals v_0k = -(stored v_0phi(k)), so offset (a, b) -> (b - a, b)
                members = [(S.mren(nm), (o[1] - o[0], o[1])) for nm, o in members]
            found = sorted(set(cl))
            shifts = {(fc[1][0] - mc[1][0], fc[1][1] - mc[1][1]) for fc in found for mc in members if fc[0] == mc[0]}
            c5 = any(sorted((nm, (o[0] + d_[0], o[1] + d_[1])) for nm, o in members) == found for d_ in shifts)
        res = (c1, c2, c3, c4, c5)
        st[("two-square member", tw, "C1..C5", res)] += 1
        if not all(res): bad.append(("FAIL", q.C, face, tw, res, "fm", fm, "cells", sorted(set(cl)), "mirrorQ", S.mirror(Q)))
for k_ in sorted(st, key=str): print(k_, st[k_])
print("failures:", len(bad), bad[:5]); print("# RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
