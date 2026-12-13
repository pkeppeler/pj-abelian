"""L23 M6: Annals Lemma 9.6 (l.induct-adjacency), the omitted "checked by hand using the lattice rules" step, done
SYMBOLICALLY, hence for every circle at once.

Setting (Annals' normalisation in secs. 7-9, general case): proper quadruple (C0; C1, C2, C3), C3 a parent of C2,
C2 a parent of C1, so parents(C1) = {C4, C2, C3}, C3 in parents(C2). Every vector is written in the basis
{v21, v32} (resp. {a21, a32}) with Gaussian-rational coefficients, using only Lemma 5.1:
  (a) v21 + v32 + v13 = 0, a21 + a32 + a13 = 0;
  (b) v10 = v13 - i v21, a10 = a13 + i a21 (and rotations);
  (c) v(child, parent) = i v(parent, child), a(child, parent) = -i a(parent, child);
and, for the parents of C1, v(C4,C1) = -(v(C2,C1) + v(C3,C1)) (Lemma 5.1(a) for C1's own quadruple).
Placements (Def. 7.1 / Def. 9.3 and the R_i^t of the proof of Lemma 9.6 = e.leftdecomp):
  cent(T_i^+-) = +-(v_kj - i v_kj)/2, slope(h_i^+-) = +-(a_kj + i a_kj)/2 (relative to h0);
  R_i^0 = T_i^+ + v_0k, R_i^1 = T_i^+ - v_0j, R_i^2 = T_i^- - v_0k, R_i^3 = T_i^- + v_0j (slopes with a_0k, a_0j).
Adjacency relations (sec. 9): L (same circle C, offset +-v(P,C) with slope +-a(P,C), P a parent of C);
R (same circle, +-v(C,P), +-a(C,P)); S (circle of one is a parent P of the other's circle C: offset
i^s (v(P,C) + v(C,P))/2 with slope (-i)^s (a(P,C) + a(C,P))/2).
The pairs: every pair (T_i^+-, R_s^t) drawn adjacent in Annals Fig. f.righttile (parsed from tile4.tikz;
adjacency = >= 2 shared vertices; the layout equals the real one for every in-scope circle to c <= 1500,
annals_fig.py). Also reported: the T-T pairs (Lemma 9.10's list).
A pair is "proved" if one relation holds as an identity in the basis (i.e. for all values of v21, v32, a21, a32).
Usage: python3 annals_96sym.py [path/to/tile4.tikz | fig_tile4_adjacency.txt]   (default: the committed derived file)
"""
import sys
from fractions import Fraction as Fr
import annals_tiles73 as A7
from annals_odo import verts_of

# Gaussian rationals as (re, im) Fractions; a vector = tuple of 2 Gaussian rationals (coefficients of the basis)
def gq(a, b=0): return (Fr(a), Fr(b))
def gadd(x, y): return (x[0] + y[0], x[1] + y[1])
def gmul(x, y): return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])
I = gq(0, 1); ONE = gq(1); HALF = gq(Fr(1, 2))
def vadd(u, w): return tuple(gadd(a, b) for a, b in zip(u, w))
def vscale(c, u): return tuple(gmul(c, a) for a in u)
def vneg(u): return vscale(gq(-1), u)
ZERO = (gq(0), gq(0))

# v basis: v21 = (1,0), v32 = (0,1)
v = {}
v[(2, 1)] = (ONE, gq(0)); v[(3, 2)] = (gq(0), ONE); v[(1, 3)] = vneg(vadd(v[(2, 1)], v[(3, 2)]))
a = {}
a[(2, 1)] = (ONE, gq(0)); a[(3, 2)] = (gq(0), ONE); a[(1, 3)] = vneg(vadd(a[(2, 1)], a[(3, 2)]))
# flips, Lemma 5.1(c) applied to a proper quadruple: v(child, parent) = i v(parent, child), a(child, parent) =
# -i a(parent, child). With C3 parent of C2 parent of C1: v12 = i v21, v23 = i v32, v13 = i v31.
v[(1, 2)] = vscale(I, v[(2, 1)]); a[(1, 2)] = vscale(gq(0, -1), a[(2, 1)])
v[(2, 3)] = vscale(I, v[(3, 2)]); a[(2, 3)] = vscale(gq(0, -1), a[(3, 2)])
v[(3, 1)] = vscale(gq(0, -1), v[(1, 3)]); a[(3, 1)] = vscale(I, a[(1, 3)])
# children: v_i0
for (i, j, k) in ((1, 2, 3), (2, 3, 1), (3, 1, 2)):
    v[(i, 0)] = vadd(v[(i, k)], vneg(vscale(I, v[(j, i)])))      # v10 = v13 - i v21
    a[(i, 0)] = vadd(a[(i, k)], vscale(I, a[(j, i)]))            # a10 = a13 + i a21
    v[(0, i)] = vscale(I, v[(i, 0)]); a[(0, i)] = vscale(gq(0, -1), a[(i, 0)])
# parents of C1 include C4: v(4,1) = -(v(2,1) + v(3,1)); v(1,4) = i v(4,1)
v[(4, 1)] = vneg(vadd(v[(2, 1)], v[(3, 1)])); a[(4, 1)] = vneg(vadd(a[(2, 1)], a[(3, 1)]))
v[(1, 4)] = vscale(I, v[(4, 1)]); a[(1, 4)] = vscale(gq(0, -1), a[(4, 1)])
PARENTS = {0: [1, 2, 3], 1: [2, 3, 4], 2: [3], 3: []}        # known parents within the configuration (C5, C6 unknown)

# placements: name -> (circle index, centroid offset, slope offset)
pl = {}
for (i, j, k) in ((1, 2, 3), (2, 3, 1), (3, 1, 2)):
    cv = vscale(HALF, vadd(v[(k, j)], vneg(vscale(I, v[(k, j)]))))
    ca = vscale(HALF, vadd(a[(k, j)], vscale(I, a[(k, j)])))
    pl["T%d+" % i] = (i, cv, ca); pl["T%d-" % i] = (i, vneg(cv), vneg(ca))
    Tp, Tm = pl["T%d+" % i], pl["T%d-" % i]
    pl["R%d0" % i] = (i, vadd(Tp[1], v[(0, k)]), vadd(Tp[2], a[(0, k)]))
    pl["R%d1" % i] = (i, vadd(Tp[1], vneg(v[(0, j)])), vadd(Tp[2], vneg(a[(0, j)])))
    pl["R%d2" % i] = (i, vadd(Tm[1], vneg(v[(0, k)])), vadd(Tm[2], vneg(a[(0, k)])))
    pl["R%d3" % i] = (i, vadd(Tm[1], v[(0, j)]), vadd(Tm[2], a[(0, j)]))

pl["T0"] = (0, ZERO, ZERO)

def relations(x, y):
    (ci, cx, sx), (cj, cy, sy) = pl[x], pl[y]
    dD = vadd(cy, vneg(cx)); dS = vadd(sy, vneg(sx))
    out = []
    if ci == cj:
        for P in PARENTS[ci]:
            for sg in (gq(1), gq(-1)):
                if dD == vscale(sg, v[(P, ci)]) and dS == vscale(sg, a[(P, ci)]): out.append("L(P=C%d)" % P)
                if dD == vscale(sg, v[(ci, P)]) and dS == vscale(sg, a[(ci, P)]): out.append("R(P=C%d)" % P)
    else:
        for (pa, pb, nm, D, S_) in ((x, y, "%s sla to %s" % (x, y), vneg(dD), vneg(dS)), (y, x, "%s sla to %s" % (y, x), dD, dS)):
            P, C = pl[pa][0], pl[pb][0]
            if P not in PARENTS[C]: continue
            sv = vadd(v[(P, C)], v[(C, P)]); sa = vadd(a[(P, C)], a[(C, P)])
            for s in range(4):
                isv = ONE; isa = ONE
                for _ in range(s): isv = gmul(isv, I); isa = gmul(isa, gq(0, -1))
                if D == vscale(gmul(isv, HALF), sv) and S_ == vscale(gmul(isa, HALF), sa): out.append(nm + " (s=%d)" % s)
    return out

def main():
    if len(sys.argv) > 1 and sys.argv[1].endswith(".tikz"):
        ft = A7.fig_graph(sys.argv[1])
        names = sorted(ft); Vs = {n: verts_of(ft[n]) for n in names}
        E = [(x, y) for i_, x in enumerate(names) for y in names[i_ + 1:] if len(Vs[x] & Vs[y]) >= 2]
    else:
        names, E, _ = A7.fig_from_txt(sys.argv[1] if len(sys.argv) > 1 else A7.FIG_TXT)
    tr = [(x, y) for (x, y) in E if {x[0], y[0]} == {"T", "R"}]
    tt = [(x, y) for (x, y) in E if x[0] == y[0] == "T"]
    bad = 0
    print("figure: %d adjacent pairs; %d T-R pairs (Lemma 9.6), %d T-T pairs" % (len(E), len(tr), len(tt)))
    for (x, y) in tr:
        r = relations(x, y)
        print("  T-R", x, y, "->", r if r else "NONE")
        if not any(t.startswith("L") or "sla" in t for t in r): bad += 1
    for (x, y) in tt:
        r = relations(x, y)
        print("  T-T", x, y, "->", r if r else "none (handled in Lemma 9.10 via the double decomposition)")
    # first statement of Lemma 9.6: each R_s^t (a subodometer of a right-lattice translate of h0) is sla to h0
    for nm in sorted(pl):
        if nm.startswith("R"):
            r = relations(nm, "T0")
            ok = any(t.startswith(nm + " sla to T0") for t in r)
            print("  R-T0", nm, "->", r if r else "NONE")
            if not ok: bad += 1
    print("RESULT", "PASS: every R_s^t is sla to h0, and every T-R pair drawn adjacent is L- or S-adjacent, as identities in the lattice rules"
          if not bad else "FAIL (%d T-R pairs with no L/S relation)" % bad)
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
