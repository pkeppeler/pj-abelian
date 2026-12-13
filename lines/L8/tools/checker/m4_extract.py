"""Run ystrict_proof.py (current) with recording of every certified test instance."""
import sys, time, pickle
sys.path.insert(0, __import__("os").environ.get("REPO", "../../../..") + "/lines/L11")
exec(open("ys_base2.py").read())
REC = []          # (k, test, box, kind, open_edges, cells)
CTX_REL = [None]
# instrument Cert2 to record leaf cells of the internal s-bisection
_cells = []
_orig_prec = C2._prec
def _prec(mats, ds, dw, Mw, s0, s1, rw0, rw1, open_edges, d):
    ok = _orig_prec.__func__(C2, mats, ds, dw, Mw, s0, s1, rw0, rw1, open_edges, d) if False else None
    return None
# simpler: re-run C2.positive / nonneg on recorded instances later in Lean-mirror; here record (test, box) only
_strict_ok = strict_ok; _nonneg_ok = nonneg_ok
def certify_strict(cands, k, open_edges, box=(F(0), F(1), F(0), F(1)), depth=0):
    s0, s1, w0, w1 = box
    def marg(c):
        m = np.inf
        Sg = np.linspace(float(s0), float(s1), 7)[1:-1]; Wg = np.linspace(float(w0), float(w1), 5)
        S2, W2 = np.meshgrid(Sg, Wg)
        for tst in c[0] + c[1]:
            bp = bpoly(tst, k)
            if bp is None:
                if tst in c[0]: return -np.inf
                continue
            v = num_eval(red(bp), S2, W2); m = min(m, (v / (np.abs(v).max() + 1e-300)).min())
        return m
    for c in sorted(cands, key=lambda c: -marg(c))[:10]:
        if all(strict_ok(tst, k, box, open_edges) for tst in c[0]) and all(nonneg_ok(tst, k, box) for tst in c[1]):
            REC.append(dict(rel=CTX_REL[0], k=k, box=box, strict=list(c[0]), nonneg=list(c[1]), oe=open_edges, cand=c))
            return 1
    if depth >= 10: return None
    ms, mw = (s0 + s1) / 2, (w0 + w1) / 2
    n = 0
    for b in ((s0, ms, w0, mw), (ms, s1, w0, mw), (s0, ms, mw, w1), (ms, s1, mw, w1)):
        x = certify_strict(cands, k, open_edges, b, depth + 1)
        if x is None: return None
        n += x
    return n
_orig_cr = certify_relation
def certify_relation(cands, k, s0=F(0), s1=F(1), w0=F(0), w1=F(1), depth=0):
    res = _orig_cr(cands, k, s0, s1, w0, w1, depth)
    if res is not None and depth == 0:
        for (a, b, c_, d_, cert) in res:
            REC.append(dict(rel=CTX_REL[0], k=k, box=(a, b, c_, d_), strict=[], nonneg=[t for t in cert if bpoly(t, k) is not None], oe=None, cand=cert))
    return res
src = open("ys_main2.py").read()
# tag relations
src = src.replace("        n = certify_strict(cands, k, open_edges)\n", "        CTX_REL[0] = (k, lab, pnt, cont)\n        n = certify_strict(cands, k, open_edges)\n")
src = src.replace("            if certify_relation([tests_valid(*fan(key, c), pair)], k) is None: continue\n",
                  "            CTX_REL[0] = (k, 'fan3', key, c, pair)\n            if certify_relation([tests_valid(*fan(key, c), pair)], k) is None: continue\n            CTX_REL[0] = (k, 'fanstrict', key, c)\n")
src = src.replace("                res = certify_relation(cands_region(tau, reg), k) or", "                CTX_REL[0] = (k, 'LYii', nm, i, j)\n                res = certify_relation(cands_region(tau, reg), k) or")
src = src.replace("                res = certify_relation(cands_tri(x, y), k) or", "                CTX_REL[0] = (k, 'LYiii', n1, i, n2, j)\n                res = certify_relation(cands_tri(x, y), k) or")
src = src.replace("out.close()\nsys.exit(1 if FAIL else 0)", "")
FANS = {}
src = src.replace("    if len(fans) < 3: continue\n", "    if len(fans) < 3: continue\n    FANS[k] = (dict(fans), dict(CUR), kind)\n")
exec(src)
pickle.dump(dict(REC=REC, FANS=FANS, NAMES=NAMES, ACTIVE=ACTIVE, TRI_T=TRI_T, FAIL=FAIL), open("m4_rec.pkl", "wb"))
print("records", len(REC), "FAIL", len(FAIL))
