"""Referee 22, item 3 (L21 JC 2.49): the [cert] input "on even-s T4 rows the successor face is a Claim-7.5 face",
re-certified WITHOUT nesting. Row selection as L21 r2_bridge.py (even-s T4 source instances with generic centre Q;
annals_succ / annals_odo read-only). W = the two-square member's T_Q-frame: Y's translate if Y owns two squares at x,
else X (sec. 2.46; Z two-square is read in X's frame). For each row, in W's frame:
  K reading:     faces f of G(Q) with x_W - rho(f) in L_Q (vertex criterion; P4 distinctness says exactly one);
  sigma reading: faces with x_W - sigma(rho(f)) in L_Q, sigma(p) = D_Q - p (central reflection about cent T_Q, the
                 vertex of sigma(f) in K_sigma = sigma(K)); sigma preserves the face classes.
Class: Claim-7.5 face (source contains an R tile) or P2 face (Q/S source).
Gates: rows > 0; K reading exactly one face per row; every face found (either reading) is a Claim-7.5 face.
Usage: python3 r22_evens_face.py K"""
import sys, os
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "..", "lines", "L23"))
K = int(sys.argv[1]); sys.argv = ['x', '--unit']
import annals_succ as S, annals_odo as AO
from collections import Counter
quads = AO.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
st = Counter(); rows = 0
for q in sorted(quads.values(), key=lambda q: q.C[0]):
    if not (S.generic(q) or S.mirror(q)): continue
    T, META = S.config(q, quads)
    def piece(n): C, P, t = META[n]; return (C, (P.D[0] + 2 * t[0], P.D[1] + 2 * t[1]))
    for face, src in S.faces(q):
        common = set.intersection(*[AO.verts_of(T[n]) for n in src]); (x,) = tuple(common)
        kind, ix, D0, s_ = S.instance([piece(n) for n in src], quads)
        if kind != "T4" or s_ % 2: continue
        Q = quads[D0]
        if any(p[0] == 0 for p in Q.P) or sum(1 for p in Q.P if p[0] == 1) >= 2: continue
        vq, _ = AO.vi0(Q); L1, L2 = AO.gi(vq[0]), AO.gi(vq[1])
        det = L1[0] * L2[1] - L1[1] * L2[0]
        def inL(u): return (u[0] * L2[1] - u[1] * L2[0]) % det == 0 and (L1[0] * u[1] - L1[1] * u[0]) % det == 0
        FQ = S.faces_of(Q, quads)
        if FQ is None: st["faces_of None (!)"] += 1; continue
        sqs = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
        two = [n for n in src if sum(s in T[n] for s in sqs) == 2]
        if len(two) != 1: st["no unique two-square member (!)"] += 1; continue
        nX = src[ix]; role = "X" if two[0] == nX else ("Y" if META[two[0]][0] == D0 else "Z")
        nW = two[0] if role == "Y" else nX
        tW = META[nW][2]; xW = (x[0] - tW[0], x[1] - tW[1])
        assert {(a - tW[0], b - tW[1]) for (a, b) in T[nW]} == set(Q.sq)
        rows += 1
        Dq = Q.D
        def cls(srcnames): return "P2 face (Q/S source)" if any(m[0] in "QS" for m in srcnames) else "Claim-7.5 face"
        hk = [(f, cls(mem.keys())) for f, rf, mem, how in FQ if inL((xW[0] - rf[0], xW[1] - rf[1]))]
        hs = [(f, cls(mem.keys())) for f, rf, mem, how in FQ if inL((xW[0] - (Dq[0] - rf[0]), xW[1] - (Dq[1] - rf[1])))]
        st[("K reading: faces at x", len(hk), "role of two-square member", role)] += 1
        st[("sigma reading: faces at x", len(hs))] += 1
        for f, c in hk: st[("K", c)] += 1
        # is the successor triple tau' = S(f) + lambda a TERMINAL instance (centre Ford/Diamond)? Then (EF-4) works
        # with tau' itself, i.e. with the successor of this even-s step.
        TQ2, MQ2 = S.config(Q, quads); fmQ = dict(S.faces(Q))
        def pieceQ(n): C, P, t = MQ2[n]; return (C, (P.D[0] + 2 * t[0], P.D[1] + 2 * t[1]))
        for f, c in hk:
            insf = S.instance([pieceQ(n) for n in fmQ[f]], quads)
            if insf is None: st["successor source not an instance (!)"] += 1; continue
            Q2 = quads.get(insf[2])
            kindQ2 = "unit/none" if Q2 is None else ("Ford" if any(p_[0] == 0 for p_ in Q2.P) else ("Diamond" if sum(1 for p_ in Q2.P if p_[0] == 1) >= 2 else "generic"))
            st[("even-s step -> successor triple centre", kindQ2)] += 1
        for f, c in hs: st[("sigma", c)] += 1
for k, v in sorted(st.items(), key=str): print(v, k)
print("rows", rows)
bad = (rows == 0) + sum(v for k, v in st.items() if isinstance(k, tuple) and k[0] == "K reading: faces at x" and k[1] != 1) \
      + sum(v for k, v in st.items() if isinstance(k, tuple) and k[0] in ("K", "sigma") and k[1].startswith("P2")) \
      + sum(v for k, v in st.items() if "(!)" in str(k))
print("RESULT", "PASS" if not bad else "FAIL (%d)" % bad)
