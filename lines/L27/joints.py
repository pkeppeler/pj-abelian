"""L27: generic-level side of Omega(C) (orchestrator, L21 split).
(a) The JOINT SET of T's boundary strings: for each of T's six neighbour directions u (parent C_i, c_i >= 1), the
    crossed faces F of the string tiling along the segment D_- -> D_+ (consecutive tiles of R or of S plus the tile
    across), and rho(F) = the common vertex of the three tiles' footprints. Closed form: rho(F) = cent(X) + kappa(F),
    X the face's first R-tile, with kappa depending only on the face type (two edge vectors of Lambda_{C_i}); the
    string tiles themselves from STRINGS.md's closed form (ct_string).
(b) Arc ends: rho(F^0), rho(F^last) of each direction; claim: a boundary vertex x of T is a triple point of T's
    world iff it is an arc end, so "two-tile at x" (the (W2) condition ct_predict needs) <=> x not an arc end.
Checks, for every generic T with c <= K:
  J1  every rho(F) exists (the three footprints share exactly one vertex) and lies on pi = T n (T + u);
  J2  the joint set of direction u = exactly the vertices of pi at which the owner of the T-side square or of the
      T'-side square (among the C_i string tiles) changes along pi, plus pi's two endpoints;
  J3  kappa(F) depends only on (circle, face type): one offset per type;
  B1  x in dT is a triple point of T's world <=> x is an arc end of some direction.
Usage: python3 joints.py K"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _h); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from corner_tower import *

def main():
    K = int(sys.argv[1])
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); fails = []; kappa = {}
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        tiles0 = [q.sq] + [{ga(s, u) for s in q.sq} for (u, al, b) in q.nb]
        V0 = verts_of(q.sq)
        arc_ends = set()
        for k in range(6):
            Ci = q.P[k // 2]
            if Ci[0] == 0: continue
            u = q.nb[k][0]; Tp = tiles0[1 + k]
            Dm = ga(q.D, gs(u, gi(u))); Dp = ga(q.D, ga(u, gi(u)))
            R = ct_string(quads, Ci, Dm, Dp, q.C); S = ct_string(quads, Ci, Dp, Dm, q.C)
            E2 = [gk(2, e) for e in ct_edges(quads, Ci, q.C)]
            fp = {}
            def foot(Dc):
                if Dc not in fp:
                    t, sqs = ct_tile_at(get, units, Ci, Dc); fp[Dc] = (t, sqs)
                return fp[Dc][1]
            Rset, Sset = set(R), set(S)
            faces = []
            for path, other in ((R, Sset), (S, Rset)):
                for X, Y in zip(path, path[1:]):
                    Z = [ga(X, e) for e in E2 if ga(X, e) in other and gs(Y, ga(X, e)) in E2]
                    if len(Z) != 1:
                        st[("J1 face across a string edge not unique", len(Z))] += 1; continue
                    faces.append((X, Y, Z[0], path is R))
            pi = verts_of(q.sq) & verts_of(Tp)
            rhos = []
            for (X, Y, Z, onR) in faces:
                cv = verts_of(foot(X)) & verts_of(foot(Y)) & verts_of(foot(Z))
                ok = len(cv) == 1
                st[("J1 three footprints share exactly one vertex", ok)] += 1
                if not ok: fails.append(("J1", q.C, k)); continue
                r = next(iter(cv))
                st[("J1 rho on pi", r in pi)] += 1
                if r not in pi: fails.append(("J1pi", q.C, k, r))
                key = (Ci, gs(Y, X), gs(Z, X))
                off = gs(gk(2, r), X)
                if key in kappa and kappa[key] != off:
                    st["J3 kappa not unique"] += 1; fails.append(("J3", key))
                kappa[key] = off
                rhos.append(r)
            # J2: owner changes along pi
            def owner(s, side):
                path = R if side == 0 else S
                o = [Dc for Dc in path[1:-1] if s in foot(Dc)]
                return o[0] if len(o) == 1 else None
            changes = set()
            for x in pi:
                sq4 = sqs_at(x)
                Ts = [s for s in sq4 if s in q.sq]; Ps = [s for s in sq4 if s in Tp]
                oT = {owner(s, 0) for s in Ts}; oP = {owner(s, 1) for s in Ps}
                if len(oT) > 1 or len(oP) > 1 or None in oT or None in oP or len(Ts) + len(Ps) < 4:
                    changes.add(x)
            J = set(rhos)
            ok2 = J == changes
            st[("J2 joint set == owner-change vertices + ends of pi", ok2)] += 1
            if not ok2 and len(fails) < 10: fails.append(("J2", q.C, k, sorted(J - changes)[:3], sorted(changes - J)[:3]))
            if faces:
                arc_ends.add(rhos[0])
                rl = [r for (X, Y, Z, onR), r in zip(faces, rhos) if onR]
                if rl: arc_ends.add(rl[-1])
            # ends of pi
            deg = Counter()
            for x in pi:
                deg[x] = sum(1 for d in N4 if ga(x, d) in pi and any(
                    {s for s in sqs_at(x) if s in q.sq} & {s for s in sqs_at(ga(x, d)) if s in q.sq} for _ in [0]))
        # B1
        inn, bd = interior_boundary(q.sq)
        for x in bd:
            own = set()
            for s in sqs_at(x):
                own |= {j for j, tt in enumerate(tiles0) if s in tt}
            triple = len(own) == 3
            st[("B1 triple point <=> arc end", triple == (x in arc_ends))] += 1
            if triple != (x in arc_ends) and len(fails) < 12: fails.append(("B1", q.C, x, triple))
    st[("J3 face types (circle, step, across)", len(kappa))] += 1
    for k in sorted(st, key=str): print("  ", k, st[k])
    for f in fails[:12]: print("FAIL", f)
    print("RESULT", "PASS" if not fails else "FAIL")

if __name__ == "__main__":
    main()
