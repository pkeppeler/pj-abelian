"""L27 (T7-D) Dgg: which (R2) row types do the successor-face chains from Dgg junctions pass through?
Uses L23's annals_succ.py (read-only import) to compute, for a generic q and a face F of G(q): the T4/T5 instance
(kind, s, centre circle Q) of F's source triple and the canonical successor face f of G(Q) (or TERMINAL). Starting
at each level-1 junction face of a Dgg circle that has a Diamond member, the chain is followed to its terminal.
Recorded per step: kind, s parity, whether x lies on the Q4^- part of a T1+-placed C1 tile (overlap-adjacent, the
tilde subtlety of L23 11.18), and the terminal type (Ford / Diamond).
L23's status table (REPORT 11.18): canonical (R2) proved for T5 and odd-s T4 rows away from the overlap; even-s T4
weak only; overlap-adjacent open.  Usage: python3 dgg_chain.py K"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_h, "..", "L23"))
K = int(sys.argv[1]); sys.argv = ["x", "--unit"]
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
    kindc = lambda C: "U" if C[0] == 1 else ("F" if isford(C) else "D" if (C in quads and sum(1 for p in quads[C].P if p[0] == 1) >= 2) else "g")
    memo = {}
    def step(q, face):
        """-> (kind, s, Q circle, successor face or None, terminal type or None, overlap_adjacent)"""
        key = (q.C, face)
        if key in memo: return memo[key]
        T, META = S.config(q, quads)
        def piece(n): C, P, t = META[n]; return (C, (P.D[0] + 2 * t[0], P.D[1] + 2 * t[1]))
        src = dict(S.faces(q))[face]
        common = set.intersection(*[verts_of(T[n]) for n in src]); (x,) = tuple(common)
        ins = S.instance([piece(n) for n in src], quads)
        if ins is None: memo[key] = None; return None
        kind, ix, D0, s_ = ins; Q = quads[D0]
        fd = any(p[0] == 0 for p in Q.P) or sum(1 for p in Q.P if p[0] == 1) >= 2
        tX = META[src[ix]][2]; xq = (x[0] - tX[0], x[1] - tX[1])
        srcQ = {n: {(a - tX[0], b - tX[1]) for (a, b) in T[n]} for n in src}
        # overlap-adjacent: some non-centre member is a full T1+-placed copy of Q's C1 tile and x lies on its Q4^- part
        ovl = False
        if not fd:
            TQ, _ = S.config(Q, quads)
            if "Q4-" in TQ:
                for n in src:
                    if n == src[ix] or META[n][0] != Q.P[0]: continue
                    # the member, in Q's frame, is T1+ + mu for some mu? (compare with TQ["T1+"])
                    t1 = TQ["T1+"]; mS = srcQ[n]
                    off = (min(a for a, b in mS) - min(a for a, b in t1), min(b for a, b in mS) - min(b for a, b in t1))
                    _v, _ = AO.vi0(Q); _L1, _L2 = gi(_v[0]), gi(_v[1]); _d = _L1[0] * _L2[1] - _L1[1] * _L2[0]
                    _inLo = (off[0] * _L2[1] - off[1] * _L2[0]) % _d == 0 and (_L1[0] * off[1] - _L1[1] * off[0]) % _d == 0
                    # M51/M52 fix (L23 annals_r2.py 2361ec0): the placement must be an L_Q-translate of T1+
                    if {(a + off[0], b + off[1]) for (a, b) in t1} == mS and _inLo:
                        q4 = {(a + off[0], b + off[1]) for (a, b) in TQ["Q4-"]}
                        if xq in verts_of(q4): ovl = True
        if fd:
            memo[key] = (kind, s_, D0, None, "Ford" if any(p[0] == 0 for p in Q.P) else "Diamond", ovl); return memo[key]
        FQ = S.faces_of(Q, quads) or []
        good = []
        vq, _ = AO.vi0(Q); L1, L2 = gi(vq[0]), gi(vq[1]); det = L1[0] * L2[1] - L1[1] * L2[0]
        def inL(u): return (u[0] * L2[1] - u[1] * L2[0]) % det == 0 and (L1[0] * u[1] - L1[1] * u[0]) % det == 0
        for f, rf, mem, how in FQ:
            lam = (xq[0] - rf[0], xq[1] - rf[1])
            if not inL(lam): continue
            ok = True; hits = set()
            for m, Sm in mem.items():
                S_ = {(a + lam[0], b + lam[1]) for (a, b) in Sm}
                hit = [n for n in src if S_ <= srcQ[n]]
                if len(hit) != 1: ok = False; break
                hits.add(hit[0])
            if ok and len(hits) == 3: good.append(f)
        memo[key] = (kind, s_, D0, good[0] if len(good) == 1 else None, None if len(good) == 1 else "UNMATCHED", ovl)
        return memo[key]
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if not (S.generic(q) or S.mirror(q)): continue
        if sorted(kindc(P) for P in q.P) != ["D", "g", "g"]: continue
        T, META = S.config(q, quads)
        for face, src in S.faces(q):
            if not all("@0" in part for part in face.split()[0:3]): continue      # the four junction faces
            if not any(kindc(META[n][0]) == "D" for n in src): continue
            chain = []; cur = (q, face)
            for _ in range(40):
                r = step(*cur)
                if r is None: chain.append("NOINST"); break
                kind, s_, D0, f, term, ovl = r
                typ = ("T5" if kind == "T5" else "T4 odd s" if s_ % 2 else "T4 even s") + (" OVERLAP-ADJ" if ovl else "")
                chain.append(typ)
                if term: chain.append("TERMINAL " + term); break
                cur = (quads[D0], f)
            types = set(t for t in chain if not t.startswith("TERMINAL"))
            covered = all(t in ("T5", "T4 odd s") for t in types)
            st[("Dgg chain uses only canonical-proved rows (T5 / odd-s T4, no overlap-adjacent)", covered)] += 1
            st[("terminal", chain[-1])] += 1
            for t in types: st[("row type used", t)] += 1
            st[("chain length", len(chain) - 1)] += 1
            if not covered and len(ex) < 6: ex.append((q.C, face, chain))
    for k in sorted(st, key=str): print("  ", k, st[k])
    for e in ex: print("EX", e)

if __name__ == "__main__":
    main()
