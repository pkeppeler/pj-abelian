"""L27 W2.md 10.12: the invariant along Dgg successor-face chains.
For every level-1 junction face of a Dgg circle whose source triple has a Diamond member A at depth 1 (a T-piece of
T0) owning exactly two squares at x, follow the canonical successor chain (L23 annals_succ, read-only) and track the
A-side member A_j (the member of the j-th source triple that contains A's two squares at x). Checked per step:
  (N1) exactly one member of the source triple contains both squares of A at x;
  (N2) the A-side member at level j+1, shifted back, is contained in the A-side member at level j;
  (N3) the three members own all four squares at x (touching triple, T4 picture);
  (N4) at the first step where A_{j+1} != A_j, A_{j+1} is a Def. 9.3 piece of A_j (depth exactly 1);
and recorded: the first strict step (if any), the kind of A_{j+1} there, and, for chains with no strict step, the
role of A at the Diamond terminal (centre X or a parent placement) and the terminal picture at x.
Usage: python3 dgg_inv.py K [--all]   (--all: every family with a Diamond parent, not only Dgg)"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_h, "..", "L23"))
K = int(sys.argv[1]); ALL = "--all" in sys.argv; sys.argv = ["x", "--unit"]
import annals_succ as S, annals_odo as AO
from annals_odo import ga, gs, gi, gk, verts_of
from collections import Counter

def main():
    quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
    isford = lambda C: C in quads and any(p[0] == 0 for p in quads[C].P)
    isdia = lambda C: C in quads and sum(1 for p in quads[C].P if p[0] == 1) >= 2
    kindc = lambda C: "U" if C[0] == 1 else ("F" if isford(C) else "D" if isdia(C) else "g")
    def sqs_at(x): return [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
    def pieces_of(C, t):
        """Def. 9.3 pieces of the tile of circle C placed at translation t: list of (circle, squares)."""
        if C[0] == 1: return []
        Q = quads[C]; out = []
        for u in Q.subs:
            if u["deg"]: continue
            out.append((u["C"], {(a + t[0] + u["t"][0], b + t[1] + u["t"][1]) for (a, b) in u["P"].sq}))
        return out
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if not (S.generic(q) or S.mirror(q)): continue
        fam = "".join(sorted(kindc(P) for P in q.P))
        if not ALL and fam != "Dgg": continue
        if "D" not in fam: continue
        T0, META0 = S.config(q, quads)
        for face, src0 in S.faces(q):
            if not all("@0" in part for part in face.split()[0:3]): continue
            common = set.intersection(*[verts_of(T0[n]) for n in src0]); (x0,) = tuple(common)
            Am = [n for n in src0 if n.startswith("T") and kindc(META0[n][0]) == "D"
                  and sum(s in T0[n] for s in sqs_at(x0)) == 2]
            if not Am: continue
            (nA,) = Am; sqA = {s for s in sqs_at(x0) if s in T0[nA]}
            st["two-square Diamond T-member rows"] += 1; st[("family", fam)] += 1
            path = []; rows = []
            cur_q, cur_face = q, face; prevA = set(T0[nA]); prevmeta = META0[nA]; first = None; log = []
            for lev in range(40):
                T, META = S.config(cur_q, quads); src = dict(S.faces(cur_q))[cur_face]
                common = set.intersection(*[verts_of(T[n]) for n in src]); (x,) = tuple(common)
                own = [n for n in src if sqA <= T[n]]
                st[("N1 exactly one member holds both A-squares", len(own) == 1)] += 1
                cover = all(sum(s in T[n] for n in src) == 1 for s in sqs_at(x))
                st[("N3 members own the four squares at x once each", cover)] += 1
                (n,) = own; An = T[n]
                path.append((cur_face.split()[0][:3] + " " + " ".join(p.split("@")[0] for p in cur_face.split()[1:3]) if False else cur_face, n))
                st[("N2 A_j+1 inside A_j", An <= prevA)] += 1
                if An != prevA and first is None:
                    C, P, t = prevmeta
                    pcs = pieces_of(C, t)
                    hit = [c for (c, sq) in pcs if sq == An]
                    st[("N4 first strict step: A_j+1 is a Def 9.3 piece of A_j", len(hit) == 1)] += 1
                    first = (lev, kindc(META[n][0]) + ("(c=%d)" % META[n][0][0] if kindc(META[n][0]) != "D" else ""))
                    # both A-squares in one piece of A_j => not a split tip of A_j (and A_j = A)
                    st[("first strict step: A_j is A itself", prevA == T0[nA] if lev > 0 else True)] += 1
                    st[("first strict step at level", lev, "A_j+1 kind", first[1])] += 1
                prevA = set(An); prevmeta = META[n]
                piece = lambda m: (META[m][0], (META[m][1].D[0] + 2 * META[m][2][0], META[m][1].D[1] + 2 * META[m][2][1]))
                ins = S.instance([piece(m) for m in src], quads)
                kind, ix, D0, s_ = ins; Q = quads[D0]
                fd = any(p[0] == 0 for p in Q.P) or sum(1 for p in Q.P if p[0] == 1) >= 2
                st[("A is the centre of the instance", src[ix] == n)] += 1
                ovl = False
                if not fd:
                    tX0 = META[src[ix]][2]; xq0 = (x[0] - tX0[0], x[1] - tX0[1])
                    TQ, _ = S.config(Q, quads)
                    for m in src:
                        if m == src[ix] or META[m][0] != Q.P[0]: continue
                        mS = {(a - tX0[0], b - tX0[1]) for (a, b) in T[m]}; t1 = TQ["T1+"]
                        off = (min(a for a, b in mS) - min(a for a, b in t1), min(b for a, b in mS) - min(b for a, b in t1))
                        _v, _ = AO.vi0(Q); _L1, _L2 = gi(_v[0]), gi(_v[1]); _d = _L1[0] * _L2[1] - _L1[1] * _L2[0]
                        _inLo = (off[0] * _L2[1] - off[1] * _L2[0]) % _d == 0 and (_L1[0] * off[1] - _L1[1] * off[0]) % _d == 0
                        # M51/M52 fix (L23 annals_r2.py 2361ec0): the placement must be an L_Q-translate of T1+
                        if {(a + off[0], b + off[1]) for (a, b) in t1} == mS and _inLo:
                            if xq0 in verts_of({(a + off[0], b + off[1]) for (a, b) in TQ["Q4-"]}): ovl = True
                typ = ("T5" if kind == "T5" else "T4 odd s" if s_ % 2 else "T4 even s") + (" OVERLAP-ADJ" if ovl else "") + (" [terminal]" if fd else "")
                rows.append(typ); st[("row", typ)] += 1
                if fd:
                    term = "Ford" if isford(D0) else "Diamond"
                    st[("terminal", term)] += 1
                    st[("FACE PATH", tuple(f for f, _ in path))] += 1
                    st[("ROW PATH", tuple(rows))] += 1
                    if any("OVERLAP" in r for r in rows): print("OVL-CHAIN", q.C, face, rows)
                    if first is None:
                        role = "centre X" if src[ix] == n else "parent placement (%s, c=%d)" % (kindc(META[n][0]), META[n][0][0])
                        # is x a split tip of A_j at the terminal? check directly via A_j's own pieces
                        C, P, t = META[n]; pcs = pieces_of(C, t)
                        holders = [i for i, (c, sq) in enumerate(pcs) if sqA & sq]
                        pic = "one piece" if len(holders) == 1 else "two pieces"
                        st[("no strict step; terminal role of A", role, kind, "s%2", s_ % 2, "A-squares in", pic)] += 1
                        if len(ex) < 8: ex.append((q.C, face, lev, role, kind, s_, pic))
                    break
                # successor face
                tX = META[src[ix]][2]; xq = (x[0] - tX[0], x[1] - tX[1])
                srcQ = {m: {(a - tX[0], b - tX[1]) for (a, b) in T[m]} for m in src}
                vq, _ = AO.vi0(Q); L1, L2 = gi(vq[0]), gi(vq[1]); det = L1[0] * L2[1] - L1[1] * L2[0]
                def inL(u): return (u[0] * L2[1] - u[1] * L2[0]) % det == 0 and (L1[0] * u[1] - L1[1] * u[0]) % det == 0
                good = []
                for f, rf, mem, how in (S.faces_of(Q, quads) or []):
                    lam = (xq[0] - rf[0], xq[1] - rf[1])
                    if not inL(lam): continue
                    ok = True; hits = set()
                    for m, Sm in mem.items():
                        S_ = {(a + lam[0], b + lam[1]) for (a, b) in Sm}
                        hit = [k for k in src if S_ <= srcQ[k]]
                        if len(hit) != 1: ok = False; break
                        hits.add(hit[0])
                    if ok and len(hits) == 3: good.append((f, lam))
                if len(good) != 1: st["UNMATCHED"] += 1; break
                f, lam = good[0]; sh = (tX[0] + lam[0], tX[1] + lam[1])
                mv = lambda Sx: {(a - sh[0], b - sh[1]) for (a, b) in Sx}
                prevA = mv(prevA); sqA = mv(sqA)
                C, P, t = prevmeta; prevmeta = (C, P, (t[0] - sh[0], t[1] - sh[1]))
                cur_q, cur_face = Q, f
    for k in sorted(st, key=str): print("  ", k, st[k])
    for e in ex: print("EX", e)

if __name__ == "__main__":
    main()
