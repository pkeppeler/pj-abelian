"""R14 sec. 11: L24's sec. 4 piece list of T_k vs R14's own Def. 7.1 tiles (r14_96.py), up to a grid symmetry and
translation, for both Diamond chains. Usage: python3 -I r14_diamond_pieces.py K"""
import sys, io, contextlib
K = sys.argv[1] if len(sys.argv) > 1 else "312"
sys.argv = ["r14_96.py", K]
G = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(open("r14_96.py").read(), "r14_96.py", "exec"), G)
def V4(s): return [(s[0], s[1]), (s[0] + 1, s[1]), (s[0], s[1] + 1), (s[0] + 1, s[1] + 1)]
def inT(k, x):
    a, b = abs(x[0]), abs(x[1] - k); return max(a, b, a + b - 1) <= k
def sqset(k): return {(a, b) for a in range(-k - 1, k + 1) for b in range(-2, 2 * k + 2) if all(inT(k, v) for v in V4((a, b)))}
def l24_pieces(k):   # doubled square centres, as in diamondsg.py
    lo = sqset(k - 1); P = []
    for t in ((0, 0), (0, 2)): P.append(frozenset((2 * (a + t[0]) + 1, 2 * (b + t[1]) + 1) for (a, b) in lo))
    for c in ((k - 1, k), (k - 1, k - 1), (-k, k), (-k, k - 1)): P.append(frozenset([(2 * c[0] + 1, 2 * c[1] + 1)]))
    return P
SYMS = [lambda p: (p[0], p[1]), lambda p: (-p[1], p[0]), lambda p: (-p[0], -p[1]), lambda p: (p[1], -p[0]),
        lambda p: (-p[0], p[1]), lambda p: (p[0], -p[1]), lambda p: (p[1], p[0]), lambda p: (-p[1], -p[0])]
def norm(pieces, f):
    allp = [f(p) for P in pieces for p in P]; mx = min(p[0] for p in allp); my = min(p[1] for p in allp)
    return sorted(sorted((f(p)[0] - mx, f(p)[1] - my) for p in P) for P in pieces)
out = []
for C, q in sorted(G["AQ"].items(), key=lambda t: t[0][0]):
    if not (sum(p[0] == 1 for p in q[1]) == 2 and not any(p[0] == 0 for p in q[1])): continue
    k = next(k for k in range(1, 100) if 2 * k * (k + 1) == C[0])
    h0 = G["place"](C, G["TILE"][C][1], (0, 0))
    mine = [s["sq"] for s, _ in G["subs"](h0)]
    target = norm(l24_pieces(k), SYMS[0])
    hits = [i for i, f in enumerate(SYMS) if norm(mine, f) == target]
    out.append((C, k, hits))
    print(f"Diamond {C}, k = {k}: Def 7.1 subtiles = L24's sec. 4 pieces under grid symmetries {hits}")
print("RESULT", "PASS" if all(h for *_, h in out) else "FAIL", f"({len(out)} Diamond circles)")
