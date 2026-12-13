"""L24: the topological count (*) of LAP.md sec. 5, per circle, with L23's literal construction.
For each C0 (1 < c0 <= K): generic/FD, c4 = 2(c1+c2+c3) - c0, number of squares in T_1^+ n T_1^- (must be c4 when
generic), k-histogram of interior points (k = 3, k = 4), whether cent(T0) is a k >= 2 point, sum of (k-2) over
k >= 2 points, and the predicted-pattern identity sum_{int T0}(1 - Lap g) = c0 - 1 (Lap g is the true Laplacian).
Usage: python3 counts.py K
"""
import sys, os, time
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "L23"))
import annals_odo as AO
from annals_odo import interior_boundary

def main():
    K = int(sys.argv[1]); t0 = time.time()
    quads = AO.enumerate_quads(K)
    units = {}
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
        lap, g = AO.global_check(q, Counter(), fd)
        c0 = q.C[0]; c4 = 2 * sum(p[0] for p in q.P) - c0
        nd = [u for u in q.subs if not u["deg"]]
        plus = [u for u in nd if u["lab"] == (1, "+")]; minus = [u for u in nd if u["lab"] == (1, "-")]
        ov = len(plus[0]["sq"] & minus[0]["sq"]) if plus and minus else 0
        inn0, bd0 = interior_boundary(q.sq)
        bds = [interior_boundary(u["sq"])[1] for u in nd]
        D0 = q.D; cent = (D0[0] // 2, D0[1] // 2) if D0[0] % 2 == 0 and D0[1] % 2 == 0 else None
        kh = Counter(); s2 = 0; centk = None
        for x in inn0:
            k = sum(1 for b in bds if x in b)
            kh[k] += 1
            if k >= 2: s2 += k - 2
            if x == cent: centk = k
        defect = sum(1 - lap[x] for x in inn0)
        tag = "FD" if fd else "gen"
        st["%s circles" % tag] += 1
        st["%s c4=%s overlap=c4:%s" % (tag, "0" if c4 == 0 else ">=1", ov == c4)] += 1
        st["%s n3=%d n4=%d sum(k-2)=%d centre_k=%s" % (tag, kh[3], kh[4], s2, centk if centk is None or centk < 2 else centk)] += 1
        ok = defect == c0 - 1
        st["%s sum_int(1-Lap)=c-1:%s" % (tag, ok)] += 1
        if not ok: bad.append(q.C)
    for k in sorted(st): print("  ", k, st[k])
    print("identity failures:", bad[:10])
    print("K =", K, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
