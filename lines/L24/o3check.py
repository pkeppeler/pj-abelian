r"""L24 (O3): at the junctions of generic tiles no square lies in two subtiles (every junction is a 2-1-1 split).
Checks, for every generic C (1 < c <= K, L23's annals_odo construction):
  O3     no k = 3 point x of int T has a square at x lying in two subtiles (i.e. in Q = T_1^+ n T_1^-);
  O3a    W n foot(Q) = the change vertices (P1): every point of int T on dQ with k >= 2;
  O3b    at each such point: number of Q-squares at x (1 or 2); if 1, the square diagonal to it lies in T_1^+ u T_1^-
         (the vertex form of Annals Claim c.isolatetwin); and k(x) = 2;
  O3c    vertex-form isolated twin globally: every square sharing a vertex with Q lies in T_1^+ u T_1^-;
  2-1-1  every junction has square multiplicities (2, 1, 1).
Usage: python3 o3check.py K"""
import sys, os, time
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L23"))
import annals_odo as AO
from annals_odo import interior_boundary, verts_of

def sqs_at(x): return ((x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1))

def main():
    K = int(sys.argv[1]); t0 = time.time()
    quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    st = Counter(); bad = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        AO.build(q, get, Counter())
        fd = any(p[0] == 0 for p in q.P) or sum(1 for p in q.P if p[0] == 1) >= 2
        if fd: continue
        st["generic circles"] += 1
        nd = [u for u in q.subs if not u["deg"]]
        plus = [u for u in nd if u["lab"] == (1, "+")][0]; minus = [u for u in nd if u["lab"] == (1, "-")][0]
        Q = plus["sq"] & minus["sq"]; T1 = plus["sq"] | minus["sq"]
        st["with overlap" if Q else "no overlap"] += 1
        inn, bd = interior_boundary(q.sq)
        bds = [interior_boundary(u["sq"])[1] for u in nd]
        Qv = verts_of(Q) if Q else set()
        # O3c
        for s in q.sq:
            if s in T1: continue
            sv = {(s[0], s[1]), (s[0] + 1, s[1]), (s[0], s[1] + 1), (s[0] + 1, s[1] + 1)}
            if sv & Qv:
                st["O3c FAIL"] += 1; bad.append(("O3c", q.C, s))
        for x in inn:
            k = sum(1 for b in bds if x in b)
            sq4 = sqs_at(x)
            own = [[u for u in nd if s in u["sq"]] for s in sq4]
            if k == 3:
                multi = any(len(o) > 1 for o in own)
                st["junctions"] += 1
                if multi: st["O3 FAIL"] += 1; bad.append(("O3", q.C, x))
                else:
                    pat = tuple(sorted(Counter(o[0]["lab"] for o in own).values()))
                    st["junction pattern %s" % (pat,)] += 1
            if Q and x in Qv and k >= 2:
                nq = sum(1 for s in sq4 if s in Q)
                st["change vertex: Q-squares at x = %d, k = %d" % (nq, k)] += 1
                if nq == 1:
                    qs = [s for s in sq4 if s in Q][0]
                    m = (2 * x[0] - 1 - qs[0], 2 * x[1] - 1 - qs[1])   # diagonal square
                    st["O3b diagonal square in T_1^+ u T_1^-: %s" % (m in T1)] += 1
                if k != 2: bad.append(("O3b", q.C, x, k))
    for k_ in sorted(st): print("  ", k_, st[k_])
    for b in bad[:10]: print("FAIL", b)
    print("RESULT", "PASS" if not bad else "FAIL", " K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
