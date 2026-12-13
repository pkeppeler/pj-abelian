"""Referee 11: independent check of L21 P2 (chains: K2, K3, IP) and P3 (Lemma L (ii)-(v), and Lemma A's conclusion)
on every cluster of Theorem R's recursion. Imports nothing from lines/L21 and nothing from lines/L20.

Tile backend: analysis/referee_8/ref8_tiles.py, used ONLY for build() (tiles and their subtile placements:
Def. 7.1). Everything else (the Lemma 10.3 pattern, the recursion, groups, chain order, all checks) is written here.

Recursion (L20 sec. 2, Theorem R): start with {T_C}; sub-pieces = non-degenerate subtiles of the copies, deduplicated
as (circle, position); groups = classes under "share a square"; children = groups whose F is nonempty. ALL such
groups are followed, singletons included (L21's scripts follow only multi-piece groups).

Per cluster, with copies ordered along their common step:
  ONE    all copies are pieces of one circle, at arithmetic positions (k >= 2);
  K2     U_j cap U_{j+1} is exactly the square set of one piece that is a sub-piece of both;
  K3     that piece is T_tau^s(U_j) = T_tau^{-s}(U_{j+1}) with tau, s constant along the chain;
  IP     U_a cap U_b subset of U_c for a < c < b (and the number of overlapping non-consecutive pairs is recorded);
  L-ii   W cap int V_l = W_l;  L-iii  W_l pairwise disjoint;  L-iv  edge at y in W_l separating in the chain iff in
         {V_l};  L-v  no separating edge joins W_l, W_m (l != m);
  LAP    ambient Lap g_C equals the copy's own pattern on int V_l (consistency of the k <= 1 inheritance);
  G45    on W: d <= 1, Sigma a forest, at most one d = 1 point per Sigma component;
  A      Lemma A's conclusion: the largest stable subset of Z lies in F;
  SEAM   counts the points of int(union V_l) that are in no int V_l (they would be extra W points if Z were the
         interior of the union).
Usage: python3 ref11_chains.py K
"""
import sys, os, time
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "referee_8"))
import ref8_tiles as R8   # build() only

N4 = ((1, 0), (0, 1), (-1, 0), (0, -1))

def corners(q): return ((q[0], q[1]), (q[0] + 1, q[1]), (q[0], q[1] + 1), (q[0] + 1, q[1] + 1))
def sq_at(v): return ((v[0], v[1]), (v[0] - 1, v[1]), (v[0] - 1, v[1] - 1), (v[0], v[1] - 1))
def interior(S):
    c = Counter(v for q in S for v in corners(q)); return {v for v, n in c.items() if n == 4}
def footprint(S): return {v for q in S for v in corners(q)}
def along(y, z):
    """the two squares along the unit edge yz"""
    if y[0] == z[0]:
        m = min(y[1], z[1]); return (y[0] - 1, m), (y[0], m)
    m = min(y[0], z[0]); return (m, y[1] - 1), (m, y[1])

def main(K):
    t0 = time.time()
    quads, tiles, get = R8.build(K)
    circles = sorted(tiles, key=lambda C: (C[0], C[1]))
    # canonical data per circle: squares, subtiles [(circle, shift, label i, sign)], interior, Lemma 10.3 pattern
    SQ, SUB, INT, LAP, CEN = {}, {}, {}, {}, {}
    def ensure(C):
        if C in SQ: return
        t = get(C)
        SQ[C] = t.S; CEN[C] = t.cen2; INT[C] = interior(t.S)
        SUB[C] = [(P, sh, i // 2 + 1, "+-"[i % 2]) for i, (P, sh, pt) in enumerate(t.subs) if sh is not None] if C[0] > 1 else []
    for C in circles:          # increasing curvature: subtiles first
        ensure(C)
        for P, sh, _, _ in SUB[C]: ensure(P)
        lap = {}
        bnd = []
        for P, sh, _, _ in SUB[C]:
            S = {(q[0] + sh[0], q[1] + sh[1]) for q in SQ[P]}; I = interior(S)
            bnd.append((P, sh, I, footprint(S) - I))
        for x in INT[C]:
            k = sum(1 for b in bnd if x in b[3])
            if k >= 2:
                lap[x] = 3 - k - (1 if (2 * x[0], 2 * x[1]) == CEN[C] else 0)
            else:
                vals = {LAP[P][(x[0] - sh[0], x[1] - sh[1])] for P, sh, I, _ in bnd if x in I}
                assert len(vals) == 1, ("pattern", C, x)
                lap[x] = vals.pop()
        LAP[C] = lap
    st = Counter(); fails = []
    sqc = {}
    def S(p):
        if p not in sqc: sqc[p] = frozenset((q[0] + p[1][0], q[1] + p[1][1]) for q in SQ[p[0]])
        return sqc[p]
    def subs(p):
        C, t = p
        return [((P, (t[0] + sh[0], t[1] + sh[1])), i, sg) for P, sh, i, sg in SUB[C]]
    def intr(p):
        C, t = p; return {(v[0] + t[0], v[1] + t[1]) for v in INT[C]}

    for Ctop in circles:
        lapC = LAP[Ctop]
        todo = [[(Ctop, (0, 0))]]
        while todo:
            U = todo.pop()
            k = len(U); P = U[0][0]; tag = (Ctop, P, k, U[0][1])
            st["clusters"] += 1; st[f"clusters k={min(k, 5)}{'+' if k >= 5 else ''}"] += 1
            if any(u[0] != P for u in U): fails.append(("ONE: group has several circles", tag)); continue
            # order along the step and test arithmetic
            U = sorted(U, key=lambda p: p[1])
            if k >= 2:
                w = (U[1][1][0] - U[0][1][0], U[1][1][1] - U[0][1][1])
                if any((U[j + 1][1][0] - U[j][1][0], U[j + 1][1][1] - U[j][1][1]) != w for j in range(k - 1)):
                    fails.append(("ONE: not arithmetic", tag)); continue
            sl = [subs(u) for u in U]
            # K2, K3
            shared = []
            for j in range(k - 1):
                I = S(U[j]) & S(U[j + 1])
                a = {p: (i, sg) for p, i, sg in sl[j]}; b = {p: (i, sg) for p, i, sg in sl[j + 1]}
                com = [p for p in a if p in b and S(p) == I]
                if len(com) != 1: fails.append(("K2", tag)); break
                p = com[0]
                if a[p][0] != b[p][0] or a[p][1] == b[p][1]: fails.append(("K3 alternation", tag)); break
                shared.append(a[p])
            else:
                if len(set(shared)) > 1: fails.append(("K3 constant", tag))
                if k >= 2: st[f"chains with shared type {shared[0][0]}"] += 1
            # IP
            for a_ in range(k):
                for b_ in range(a_ + 2, k):
                    I = S(U[a_]) & S(U[b_])
                    if I:
                        st["IP: overlapping non-consecutive pairs"] += 1
                        if any(not I <= S(U[c_]) for c_ in range(a_ + 1, b_)): fails.append(("IP", tag))
            # Z, F, W and the per-copy W_l
            allsub = list(dict.fromkeys(p for s in sl for p, _, _ in s))
            owner = {}
            for p in allsub:
                for q in S(p): owner.setdefault(q, set()).add(p)
            intV = [intr(u) for u in U]
            Z = set().union(*intV)
            Fl = [set().union(*[intr(p) for p, _, _ in s]) if s else set() for s in sl]
            F = set().union(*Fl)
            W = Z - F
            Wl = [intV[l] - Fl[l] for l in range(k)]
            if k >= 2:
                st["chain clusters (k>=2)"] += 1
                unionS = set().union(*[S(u) for u in U])
                seam = interior(unionS) - Z
                st["SEAM: points of int(union) outside every int V_l"] += len(seam)
                st["SEAM: chain clusters with such points"] += bool(seam)
                for l in range(k):
                    if W & intV[l] != Wl[l]: fails.append(("L-ii", tag, l))
                    for m in range(l + 1, k):
                        if Wl[l] & Wl[m]: fails.append(("L-iii", tag, l, m))
                st["W points in chain clusters"] += len(W)
            idx = {}
            for l in range(k):
                for y in Wl[l]: idx.setdefault(y, l)
            # LAP: ambient pattern = copy's own pattern on int V_l
            for l, u in enumerate(U):
                C, t = u; lp = LAP[C]
                for v in intV[l]:
                    if lapC[v] != lp[(v[0] - t[0], v[1] - t[1])]: fails.append(("LAP ambient != copy pattern", tag)); break
            # separating edges, L-iv, L-v, deficits, Sigma
            s = {}; sig = []
            for y in W:
                l = idx[y]; mine = {p for p, _, _ in sl[l]}; cnt = 0
                for e in N4:
                    z = (y[0] + e[0], y[1] + e[1]); a, b = along(y, z)
                    com = owner.get(a, set()) & owner.get(b, set())
                    sepc = not com; seps = not (com & mine)
                    if k >= 2 and sepc != seps: fails.append(("L-iv", tag))
                    if sepc:
                        cnt += 1
                        if z in W:
                            if k >= 2 and idx[z] != l: fails.append(("L-v", tag))
                            if y < z: sig.append((y, z))
                s[y] = cnt
            d = {y: 3 - s[y] - lapC[y] for y in W}
            if any(v > 1 for v in d.values()): fails.append(("G4", tag))
            par = {y: y for y in W}
            def f(x):
                while par[x] != x: par[x] = par[par[x]]; x = par[x]
                return x
            for y, z in sig:
                ry, rz = f(y), f(z)
                if ry == rz: fails.append(("Sigma has a cycle", tag)); break
                par[ry] = rz
            ones = Counter(f(y) for y in W if d[y] == 1)
            st["deficit-1 points"] += sum(ones.values())
            if any(v > 1 for v in ones.values()): fails.append(("G5", tag))
            # A: largest stable subset of Z lies in F
            Y = set(Z); ch = True
            while ch:
                ch = False
                for y in list(Y):
                    if sum((y[0] + e[0], y[1] + e[1]) in Y for e in N4) < lapC[y] + 3: Y.discard(y); ch = True
            if not Y <= F: fails.append(("A: stable set leaves F", tag))
            # groups -> children
            par2 = {p: p for p in allsub}
            def g(x):
                while par2[x] != x: par2[x] = par2[par2[x]]; x = par2[x]
                return x
            for q, ps in owner.items():
                ps = list(ps)
                for p in ps[1:]: par2[g(p)] = g(ps[0])
            groups = {}
            for p in allsub: groups.setdefault(g(p), []).append(p)
            for grp in groups.values():
                if any(INT[p[0]] for p in grp): todo.append(grp)
                else: st["groups with empty F (dropped)"] += 1
    out = [f"ref11_chains.py: backend ref8_tiles.build only, {len(circles)} circles with 1 < c <= {K}, {time.time() - t0:.0f} s"]
    for k_, v in sorted(st.items()): out.append(f"  {k_}: {v}")
    for k_, v in Counter(x[0] for x in fails).items(): out.append(f"  FAIL {k_}: {v}")
    seen = set()
    for x in fails:
        if x[0] not in seen: seen.add(x[0]); out.append(f"    first: {x}")
    out.append("RESULT: " + ("PASS" if not fails else "FAIL"))
    print("\n".join(out))
    open(os.path.join(HERE, f"ref11_chains_{K}.log"), "w").write("\n".join(out) + "\n")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1])))
