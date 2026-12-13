"""L23 M18: where a Ford block's own decomposition seam meets its boundary (vertex level), for (DF) (L25 CHAINS.md 2.3).

Canonical frame. F = the q x q block [0,q)^2 of squares (local coordinates, square = lower-left corner) of a Ford circle
C0 with Farey parents of sizes q1 > q2 (q1 + q2 = q; q2 = 1 for a unit parent), line (1,0), line in slot 3 (Annals'
normalisation C1 = the q1-circle, C2 = the q2-circle, C3 = the line). Then:
  LAYOUT  the owner of the local square (a,b) is
            T2- (q2-block) if a < q2 and b < q2;     T1+ (q1-block) if a >= q2 and b < q1;
            T1- (q1-block) if a < q1 and b >= q2;    T2+ (q2-block) if a >= q1 and b >= q1
          (T1+ and T1- overlap on [q2,q1)^2).
  LATTICE Lambda_{C0} = <(q,0), (q2,q)>.
  SEAM    the seam meets dF in exactly 4 vertices, and at each one F owns exactly 2 squares, from two different blocks;
          the 2 outside squares lie in ONE neighbouring tile F + lam:
   E1 x = (q2,0):  NE T1+, NW T2- | SW, SE in F - (q2,q) at local (2q2-1, q-1), (2q2, q-1):
                   SW = T1- if 2q2 - 1 < q1 else T2+;  SE = T1- if 2q2 < q1 else T2+
   E2 x = (0,q2):  NE T1-, SE T2- | NW, SW in F - (q,0) at local (q-1, q2), (q-1, q2-1): both T1+
   E3 x = (q1,q):  SW T1-, SE T2+ | NW, NE in F + (q2,q) at local (q1-q2-1, 0), (q1-q2, 0):
                   NW = T2- if q1 - q2 - 1 < q2 else T1+;  NE = T2- if q1 - q2 < q2 else T1+
   E4 x = (q,q1):  NW T2+, SW T1+ | NE, SE in F + (q,0) at local (0,q1), (0,q1-1): both T1-
  RIGHT   the same outside squares in the right-lattice tiling F + i Lambda, i Lambda = <(0,q), (-q,q2)> (owners are
          the subtiles of right neighbours, i.e. the S-partners R_i^t of F):
   E1 SW, SE in F - (0,q) at local (q2-1, q-1), (q2, q-1): both T1-
   E2 NW in F + (-q,q2) at local (q-1, 0): T1+;   SW in F + (-q,q2-q) at local (q-1, q-1): T2+
   E3 NW, NE in F + (0,q) at local (q1-1, 0), (q1, 0): both T1+
   E4 NE in F + (q,q1) at local (0, 0): T2-;      SE in F + (q,-q2) at local (0, q-1): T1-
  Proof: LAYOUT is the sec. 4 Ford tile with its Def. 9.3 subtiles (identified symbolically, REPORT 9.6), LATTICE is
  L27 CH.md sec. 7 Fact 2 in this frame; the rest is elementary from these two (a square at local row/column outside
  [0,q) is moved into [0,q)^2 by the lattice vector named, and LAYOUT is applied there). This script checks LAYOUT,
  LATTICE and SEAM on every Ford circle 4 < c <= K, after mapping its class onto the canonical frame by a symmetry of
  the square (other line: transpose; line in slot 2: mirror), and records, for each outside piece, its relation
  (annals_web: L/R/S) to F and to the inside piece owning the OPPOSITE square.
Usage: python3 annals_fordseam.py K"""
import sys
from collections import Counter
import annals_odo as AO
import annals_web as AW
from annals_odo import ga, gs, gi, gk

D4 = [lambda a, b, q: (a, b), lambda a, b, q: (q - 1 - a, b), lambda a, b, q: (a, q - 1 - b), lambda a, b, q: (q - 1 - a, q - 1 - b),
      lambda a, b, q: (b, a), lambda a, b, q: (q - 1 - b, a), lambda a, b, q: (b, q - 1 - a), lambda a, b, q: (q - 1 - b, q - 1 - a)]

def canon_owner(a, b, q1, q2):
    o = set()
    if a < q2 and b < q2: o.add("T2-")
    if a >= q2 and b < q1: o.add("T1+")
    if a < q1 and b >= q2: o.add("T1-")
    if a >= q1 and b >= q1: o.add("T2+")
    return o

def predicted(q, q1, q2):
    """canonical SEAM table: x -> {corner: (where, owner)} ; where = 'F' or lam."""
    o = lambda a, b: canon_owner(a, b, q1, q2)
    return {
        (q2, 0): {"NE": ("F", o(q2, 0)), "NW": ("F", o(q2 - 1, 0)), "SW": ((-q2, -q), o(2 * q2 - 1, q - 1)), "SE": ((-q2, -q), o(2 * q2, q - 1))},
        (0, q2): {"NE": ("F", o(0, q2)), "SE": ("F", o(0, q2 - 1)), "NW": ((-q, 0), o(q - 1, q2)), "SW": ((-q, 0), o(q - 1, q2 - 1))},
        (q1, q): {"SW": ("F", o(q1 - 1, q - 1)), "SE": ("F", o(q1, q - 1)), "NW": ((q2, q), o(q1 - q2 - 1, 0)), "NE": ((q2, q), o(q1 - q2, 0))},
        (q, q1): {"NW": ("F", o(q - 1, q1)), "SW": ("F", o(q - 1, q1 - 1)), "NE": ((q, 0), o(0, q1)), "SE": ((q, 0), o(0, q1 - 1))},
    }

def main():
    K = int(sys.argv[1]); quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
    V, _ = AW.collect_vectors(quads)
    st = Counter(); bad = []; rels = Counter()
    from fractions import Fraction as Fr
    lat = {}
    def lstar(p1, p2):
        if p1[0] != p2[0]: return False
        dD = gs(p2[1], p1[1])
        if dD[0] % 2 or dD[1] % 2 or dD == (0, 0): return False
        lam_ = (dD[0] // 2, dD[1] // 2)
        if p1[0][0] > 1:
            if p1[0] not in lat:
                v_, _ = AO.vi0(quads[p1[0]]); lat[p1[0]] = (v_[0], v_[1], v_[0][0] * v_[1][1] - v_[0][1] * v_[1][0])
            v1, v2, dt = lat[p1[0]]
            if (lam_[0] * v2[1] - lam_[1] * v2[0]) % dt or (v1[0] * lam_[1] - v1[1] * lam_[0]) % dt: return False
        Al_ = AO.Av(AO.AC(p1[0]), lam_)
        return (p2[2][0] - p1[2][0], p2[2][1] - p1[2][1]) == (Fr(Al_[0]), Fr(Al_[1]))
    def rel(p1, p2):
        out_ = {"L*"} if lstar(p1, p2) else set()
        return out_ | rel0(p1, p2)
    def rel0(p1, p2):
        if p1[0][0] > 1 or p2[0][0] > 1: return AW.relation(p1, p2, quads, V)
        if p1[0] != p2[0]: return set()
        dD = gs(p2[1], p1[1]); dS = (p2[2][0] - p1[2][0], p2[2][1] - p1[2][1]); A = AO.AC(p1[0])
        from fractions import Fraction as Fr
        for e in ((-1, -1), (1, 0), (0, 1)):
            for sg in (1, -1):
                Ae = AO.Av(A, gk(sg, e))
                if dD == gk(2 * sg, e) and dS == (Fr(Ae[0]), Fr(Ae[1])): return {"L"}
        return set()
    for q in quads.values():
        ls = [i for i, p in enumerate(q.P) if p[0] == 0]
        if not ls or q.C[0] <= 4: continue
        Q = int(round(q.C[0] ** 0.5)); xs = [x for x, y in q.sq]; ys = [y for x, y in q.sq]; ox, oy = min(xs), min(ys)
        subs = [u for u in q.subs if not u["deg"]]
        big = [u for u in subs if u["C"] == q.P[0]]; sm = [u for u in subs if u["C"] != q.P[0]]
        q1 = int(round(big[0]["C"][0] ** 0.5)); q2 = Q - q1
        # label map from the circle's labels to canonical T1+-/T2+- : by role (q1-blocks are T1, q2-blocks are T2), sign by layout
        # find the symmetry g with canon_owner(g(local)) matching block roles
        def role_owner(a, b):   # real owners of local square, as (role, label)
            g_ = (a + ox, b + oy)
            return {("T1" if u["C"] == q.P[0] else "T2", u["lab"]) for u in subs if g_ in u["sq"]}
        vs, _ = AO.vi0(q); L = [vs[0], vs[1]]; det = L[0][0] * L[1][1] - L[0][1] * L[1][0]
        def inl(v): return (v[0] * L[1][1] - v[1] * L[1][0]) % det == 0 and (L[0][0] * v[1] - L[0][1] * v[0]) % det == 0
        def lattice_ok(g):
            def lin(v):
                p0 = g(0, 0, Q); p1 = g(v[0], v[1], Q); return (p1[0] - p0[0], p1[1] - p0[1])
            def lin_inv(v):
                for w in [(v[0], v[1]), (-v[0], v[1]), (v[0], -v[1]), (-v[0], -v[1]), (v[1], v[0]), (-v[1], v[0]), (v[1], -v[0]), (-v[1], -v[0])]:
                    if lin(w) == v: return w
            gens = [lin_inv((Q, 0)), lin_inv((q2, Q))]
            return all(inl(w) for w in gens) and abs(gens[0][0] * gens[1][1] - gens[0][1] * gens[1][0]) == abs(det)
        found = None
        for gi_, g in enumerate(D4):
            if not lattice_ok(g): continue
            for flip in (False, True):
                ok = True; labmap = {}
                for a in range(Q):
                    for b in range(Q):
                        ca, cb = g(a, b, Q)
                        co = canon_owner(ca, cb, q1, q2)
                        ro = role_owner(a, b)
                        if {r for r, _ in ro} != {c[:2] for c in co}: ok = False; break
                        for (r, lab) in ro:
                            cand = [c for c in co if c[:2] == r]
                            if len(cand) == 1:
                                c = cand[0]
                                if flip: c = c[:2] + ("-" if c[2] == "+" else "+")
                                if labmap.setdefault(lab, c) != c: ok = False
                    if not ok: break
                if ok: found = (gi_, flip, labmap); break
            if found: break
        st["LAYOUT and LATTICE matched (some symmetry)"] += found is not None
        if not found: bad.append(("LAYOUT", q.C)); continue
        gi_, flip, labmap = found
        g = D4[gi_]
        # inverse map canonical local -> real local
        inv = {g(a, b, Q): (a, b) for a in range(Q) for b in range(Q)}
        # LATTICE: map canonical generators by the linear part of g
        def lin(v):
            p0 = g(0, 0, Q); p1 = g(v[0], v[1], Q)
            return (p1[0] - p0[0], p1[1] - p0[1])
        # the linear part of g^-1 applied to canonical lattice vectors must be in Lambda (g is an isometry of Z^2 up to translation)
        def lin_inv(v):
            # find w with lin(w) == v among small candidates
            for w in [(v[0], v[1]), (-v[0], v[1]), (v[0], -v[1]), (-v[0], -v[1]), (v[1], v[0]), (-v[1], v[0]), (v[1], -v[0]), (-v[1], -v[0])]:
                if lin(w) == v: return w
        gens = [lin_inv((Q, 0)), lin_inv((q2, Q))]
        okL = all(inl(w) for w in gens) and abs(gens[0][0] * gens[1][1] - gens[0][1] * gens[1][0]) == abs(det)
        st["LATTICE"] += okL
        if not okL: bad.append(("LATTICE", q.C, gens, L)); continue
        # SEAM: real seam ends
        def own_local(a, b): return {u["lab"] for u in subs if (a + ox, b + oy) in u["sq"]}
        ends = []
        for x in [(i, 0) for i in range(1, Q)] + [(0, j) for j in range(1, Q)] + [(i, Q) for i in range(1, Q)] + [(Q, j) for j in range(1, Q)]:
            ins = [s for s in [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)] if 0 <= s[0] < Q and 0 <= s[1] < Q]
            if len({frozenset(own_local(*s)) for s in ins}) > 1: ends.append(x)
        # map canonical predicted ends to real vertices: vertex v -> the vertex shared by the images of its 4 squares
        P = predicted(Q, q1, q2)
        cx_name = dict(zip(P.keys(), ["E1 (q2,0)", "E2 (0,q2)", "E3 (q1,q)", "E4 (q,q1)"]))
        def sq_of(x, corner):
            return {"NE": (x[0], x[1]), "NW": (x[0] - 1, x[1]), "SW": (x[0] - 1, x[1] - 1), "SE": (x[0], x[1] - 1)}[corner]
        real_ends = set()
        okS = True
        for cx, table in P.items():
            for corner, (where, cown) in table.items():
                cs = sq_of(cx, corner)
                if where == "F":
                    rs = inv[cs]; ro = {labmap[l] for l in own_local(*rs)}
                    if ro != cown: okS = False; bad.append(("SEAM inside", q.C, cx, corner, ro, cown))
                    real_ends.add(rs)
                else:
                    # canonical square cs lies in F + where; its local image cs - where is in [0,Q)^2
                    loc = (cs[0] - where[0], cs[1] - where[1])
                    if not (0 <= loc[0] < Q and 0 <= loc[1] < Q): okS = False; bad.append(("SEAM local range", q.C, cx, corner)); continue
                    rloc = inv[loc]; lam = lin_inv(where)
                    st["LEFT owner checked"] += 1
                    if not inl(lam): okS = False; bad.append(("SEAM lam", q.C, cx, corner, lam)); continue
                    # real square = real image of cs; check it equals rloc + lam (global coords)
                    gsq = (rloc[0] + ox + lam[0], rloc[1] + oy + lam[1])
                    ro = {labmap[l] for l in own_local(*rloc)}
                    if ro != cown: okS = False; bad.append(("SEAM outside", q.C, cx, corner, ro, cown))
                    # REL: the outside piece (subtile of the left-lattice translate h0(x - lam) + (A lam).x) vs h0 and vs
                    # the inside piece owning the opposite square
                    Al = AO.Av(AO.AC(q.C), lam)
                    if Al[0].denominator != 1 or Al[1].denominator != 1: bad.append(("A lam not integral", q.C)); continue
                    nbr = AW.place(q, lam, (int(Al[0]), int(Al[1])))
                    h0 = AW.place(q, (0, 0), (0, 0))
                    opp = {"NE": "SW", "SW": "NE", "NW": "SE", "SE": "NW"}[corner]
                    osq = inv[sq_of(cx, opp)]
                    for (pc, lab) in AW.subs_of(nbr):
                        if (rloc[0] + ox + lam[0], rloc[1] + oy + lam[1]) not in pc[3]: continue
                        for (pi_, labi) in AW.subs_of(h0):
                            if (osq[0] + ox, osq[1] + oy) not in pi_[3]: continue
                            r1 = rel(pc, h0) | {t + "^-1" for t in rel(h0, pc)}; r2 = rel(pc, pi_) | {t + "^-1" for t in rel(pi_, pc)}
                            case = ("q2=1" if q2 == 1 else "q2>1") + (", 2q2<q1" if 2 * q2 < q1 else ", 2q2>=q1")
                            rels[("LEFT tiling", case, cx_name[cx], corner, labmap[lab], "opp " + labmap[labi], "to F: " + (",".join(sorted(r1)) or "-"), "to opp: " + (",".join(sorted(r2)) or "none"))] += 1
                    # right-lattice tiling (i Lambda): the subtile of a right neighbour h0(x - mu) + (-i A? ) owning the square
                    gq = (rloc[0] + ox + lam[0], rloc[1] + oy + lam[1])
                    iL = [gi(L[0]), gi(L[1])]; iA = [AO.vi0(q)[1][0], AO.vi0(q)[1][1]]
                    hit = None
                    for m1 in range(-3, 4):
                        for m2 in range(-3, 4):
                            mu = ga(gk(m1, iL[0]), gk(m2, iL[1]))
                            if (gq[0] - mu[0], gq[1] - mu[1]) in q.sq:
                                amu = ga(gk(m1, (iA[0][1], -iA[0][0])), gk(m2, (iA[1][1], -iA[1][0])))   # a_0i = -i a_i0
                                hit = (mu, amu)
                    if hit is None: bad.append(("no right owner", q.C, cx, corner)); continue
                    mu, amu = hit
                    # canonical prediction for the right tiling (i Lambda = <(0,q), (-q,q2)>)
                    RP = {(q2, 0): {"SW": (0, -Q), "SE": (0, -Q)}, (0, q2): {"NW": (-Q, q2), "SW": (-Q, q2 - Q)},
                          (q1, Q): {"NW": (0, Q), "NE": (0, Q)}, (Q, q1): {"NE": (Q, q1), "SE": (Q, -q2)}}
                    muc = RP[cx][corner]; locc = (cs[0] - muc[0], cs[1] - muc[1])
                    if not (0 <= locc[0] < Q and 0 <= locc[1] < Q) or lin_inv(muc) != mu: okS = False; bad.append(("RIGHT mu", q.C, cx, corner, muc, mu))
                    else:
                        rown = {labmap[l] for l in own_local(*inv[locc])}
                        if rown != canon_owner(locc[0], locc[1], q1, q2): okS = False; bad.append(("RIGHT owner", q.C, cx, corner))
                        else: st["RIGHT owner as predicted"] += 1
                    rn = AW.place(q, mu, amu)
                    h0 = AW.place(q, (0, 0), (0, 0))
                    for (pc, lab) in AW.subs_of(rn):
                        if gq not in pc[3]: continue
                        for (pi_, labi) in AW.subs_of(h0):
                            if (osq[0] + ox, osq[1] + oy) not in pi_[3]: continue
                            r1 = rel(pc, h0) | {t + "^-1" for t in rel(h0, pc)}; r2 = rel(pc, pi_) | {t + "^-1" for t in rel(pi_, pc)}
                            case = ("q2=1" if q2 == 1 else "q2>1") + (", 2q2<q1" if 2 * q2 < q1 else ", 2q2>=q1")
                            rels[("RIGHT tiling (S-partners)", case, cx_name[cx], corner, labmap[lab], "opp " + labmap[labi], "to F: " + (",".join(sorted(r1)) or "-"), "to opp: " + (",".join(sorted(r2)) or "none"))] += 1
                    # relation of the outside piece to F and to the inside piece owning the opposite square
                    opp = {"NE": "SW", "SW": "NE", "NW": "SE", "SE": "NW"}[corner]
        st["SEAM (4 ends, owners as predicted)"] += okS and len(ends) == 4
        if len(ends) != 4: bad.append(("SEAM count", q.C, ends))
        st["class q2=%s" % ("1 (unit)" if q2 == 1 else ">1")] += 1
        st["symmetry %d flip %s" % (gi_, flip)] += 1
    for k in sorted(st): print("  ", k, st[k])
    print("REL table (case, end, corner, outside piece, opposite inside piece, relation to F, relation to opposite): count")
    for k in sorted(rels): print("   ", k, rels[k])
    print("failures:", len(bad), bad[:6]); print("RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
