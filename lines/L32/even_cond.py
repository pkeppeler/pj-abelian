"""L32: even-s T4 rows (L23 11.18's open family; L21 JC 2.34). CONDITIONAL successor table, and its VAL.

Hypothesis NL(i, s) (the nesting lemma, in the form Proposition A needs at Y). Let (X, Y, Z) be a T4 instance at a generic
Q (either orientation, stored labels) with s even, Y = T_Q + i^s v_i0 = T_Q +- v_i0 (not an L-translate), Z = P_i at
i^s (v_i0 + v_0i)/2. Write m = i - 1, k = i + 1 (cyclic). Then the Q-cell at x holding Y's squares is
    c(i, 0) = R_m^2 = T_m^- - v_0k,      c(i, 2) = R_m^0 = T_m^+ + v_0k      (e.leftdecomp placements),
and it lies inside Y.
(The cell is read off the data; that it is the SAME cell, R_{i-1}^{2|0}, for every circle and both orientations is part
of what the VAL checks. NL is NOT proved here: see NOTES sec. 7 for the obstruction.)

Conditional lemma (proved here by identities, given NL): the successor face f is the unique face of G (Annals Q) resp.
G_m = phi(G) (mirror Q) with one cell in X (its six pieces at 0), the cell c(i, s), and Z's cell (input (a)).
`sym` prints, per type, the candidate faces from X and Z alone, and the face selected by c(i, s).
`val K` recomputes every even-s T4 non-terminal row to c0 <= K and checks:
  (V1) the Q-cell at x holding Y's squares is c(i, s)   (type-constant, both orientations);
  (V2) c(i, s) lies inside Y                           (NL itself, on the data);
  (V3) the matched canonical successor equals the conditional face;
and gates non-vacuity: every one of the 12 (orientation, i, s) types has >= 1 row, and every check runs on >= 1 row.
Usage: python3 even_cond.py sym | val K   [--mutate: NL cell offset uses v_0(i+2) instead of v_0(i+1); must FAIL]"""
import sys, os, itertools
from collections import Counter
_h = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_h, "..", "L23"))
MODE = sys.argv[1]; ARG = sys.argv[2] if len(sys.argv) > 2 else None; MUTATE = "--mutate" in sys.argv
_src = open(os.path.join(_h, "dt2b_sym.py")).read(); _argv = sys.argv; sys.argv = ["dt2b_sym.py"]
NS = {"__file__": os.path.join(_h, "dt2b_sym.py")}
exec(compile(_src[:_src.index("# ---- END OF TABLE DEFINITIONS")], "dt2b_sym.py", "exec"), NS)
sys.argv = _argv
I, vi0, v0, lco, norm = NS["I"], NS["vi0"], NS["v0"], NS["lco"], NS["norm"]
ORIENT = {"A": "Annals Q (G)", "M": "mirror Q (G_m = phi(G))"}
E = {1: (1, 0), 2: (0, 1), 3: (-1, -1)}           # v_01, v_02, v_03 in L-coordinates

def ncell(i, s):
    m = (i + 1) % 3 + 1; k = i % 3 + 1             # m = i - 1, k = i + 1 (cyclic)
    # cross-check the L-coordinates of v_0k by identity
    assert lco(v0[k]) == E[k]
    if MUTATE: k = (k % 3) + 1    # mutant: wrong lattice vector v_0(k+1) in the NL cell
    return ("T%d-" % m, (-E[k][0], -E[k][1])) if s == 0 else ("T%d+" % m, E[k])

def cond(o, i, s):
    table = NS["TABLES"][ORIENT[o]]
    z = NS["cell_of_parent"](i, I ** s * (vi0[i] + v0[i]) / 2)
    X = [(p, (0, 0)) for p in NS["PIECES"]]
    cand = {}
    for norm_cells, f in table.items():          # faces with one X cell and Z's cell (any third cell)
        for c in norm_cells:
            if c[0] != z[0]: continue
            lam = (z[1][0] - c[1][0], z[1][1] - c[1][1])
            sh = [(n, (a + lam[0], b + lam[1])) for n, (a, b) in norm_cells]
            for xc in [cc for cc in sh if cc in X and cc != z]:
                third = [cc for cc in sh if cc not in (z, xc)]
                if len(third) == 1: cand.setdefault(third[0], set()).add(f)
    c = ncell(i, s)
    hits = {table[norm([xc, c, z])] for xc in X if norm([xc, c, z]) in table}
    return z, cand, c, hits

RES = []
def check(name, ok, det=""):
    RES.append(ok); print("%s  %s%s" % ("PASS" if ok else "FAIL", name, ("  | " + det) if det else ""))

if MODE == "sym":
    for o in "AM":
        for s in (0, 2):
            for i in (1, 2, 3):
                z, cand, c, hits = cond(o, i, s)
                print("[%s] T4 i=%d s=%d  Z cell %s; candidates (third cell -> face): %s" % (o, i, s, z, {"%s@%s" % k: sorted(v) for k, v in cand.items()}))
                check("[%s] T4 i=%d s=%d: given NL (Y-cell %s@%s), exactly one face" % (o, i, s, c[0], c[1]), len(hits) == 1, str(sorted(hits)))
                check("[%s] T4 i=%d s=%d: the NL cell is one of the X/Z candidates" % (o, i, s), c in cand)
elif MODE == "val":
    K = int(ARG); sys.argv = ["x", "--unit"]
    import annals_succ as S, annals_odo as AO
    from annals_odo import gi, verts_of
    S.UNIT = True
    quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
    COND = {(o, i, s): cond(o, i, s) for o in "AM" for i in (1, 2, 3) for s in (0, 2)}
    st = Counter()
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if not (S.generic(q) or S.mirror(q)): continue
        T, META = S.config(q, quads)
        for face, src in S.faces(q):
            (x,) = tuple(set.intersection(*[verts_of(T[n]) for n in src]))
            piece = lambda m: (META[m][0], (META[m][1].D[0] + 2 * META[m][2][0], META[m][1].D[1] + 2 * META[m][2][1]))
            ins = S.instance([piece(n) for n in src], quads)
            if ins is None or ins[0] != "T4" or ins[3] % 2: continue
            kind, ix, D0, s_ = ins; Q = quads[D0]
            if any(p[0] == 0 for p in Q.P) or sum(1 for p in Q.P if p[0] == 1) >= 2: continue
            if not (S.generic(Q) or S.mirror(Q)): st["Q outside scope (!)"] += 1; continue
            o = "M" if S.mirror(Q) else "A"
            Yn = [n for j_, n in enumerate(src) if j_ != ix and META[n][0] == D0][0]
            Zn = [n for n in src if META[n][0] != D0][0]
            i = list(Q.P).index(META[Zn][0]) + 1
            tX = META[src[ix]][2]
            TQ, _ = S.config(Q, quads)
            vq, _ = AO.vi0(Q); L1, L2 = gi(vq[0]), gi(vq[1])
            sqs = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
            ysq = [sq for sq in sqs if sq in T[Yn]]
            def cellset(nm, ab):
                mu = (ab[0] * L1[0] + ab[1] * L2[0], ab[0] * L1[1] + ab[1] * L2[1])
                cs = {(u + tX[0] + mu[0], v + tX[1] + mu[1]) for u, v in TQ[nm]}
                if nm == "T1+" and "Q4-" in TQ: cs -= {(u + tX[0] + mu[0], v + tX[1] + mu[1]) for u, v in TQ["Q4-"]}
                return cs
            z, cand, c, hits = COND[(o, i, s_)]
            cs = cellset(*c)
            v1 = all(sq in cs for sq in ysq) and len(ysq) >= 1
            v2 = cs <= T[Yn]
            st[("type rows", o, "i=%d" % i, "s=%d" % s_)] += 1
            st[("V1 Y's squares at x lie in c(i,s)", v1)] += 1
            st[("V2 c(i,s) inside Y (NL)", v2)] += 1
            # matched successor (copied matcher, as dt2b_val.py)
            xq = (x[0] - tX[0], x[1] - tX[1]); srcQ = {m: {(a - tX[0], b - tX[1]) for (a, b) in T[m]} for m in src}
            det = L1[0] * L2[1] - L1[1] * L2[0]
            def inL(u): return (u[0] * L2[1] - u[1] * L2[0]) % det == 0 and (L1[0] * u[1] - L1[1] * u[0]) % det == 0
            good = []
            for f, rf, mem, how in (S.faces_of(Q, quads) or []):
                lam = (xq[0] - rf[0], xq[1] - rf[1])
                if not inL(lam): continue
                ok = True; hs = set()
                for m, Sm in mem.items():
                    S_ = {(a + lam[0], b + lam[1]) for (a, b) in Sm}
                    hit = [kk for kk in src if S_ <= srcQ[kk]]
                    if len(hit) != 1: ok = False; break
                    hs.add(hit[0])
                if ok and len(hs) == 3: good.append(f)
            if len(good) != 1: st["successor unmatched (!)"] += 1; continue
            v3 = hits == {good[0]}
            st[("V3 conditional face = matched successor", v3)] += 1
            st[("successor", o, "i=%d" % i, "s=%d" % s_, good[0])] += 1
    for k in sorted(st, key=str): print("  ", k, st[k])
    ntypes = sum(1 for k in st if k[0] == "type rows")
    check("non-vacuity: all 12 (orientation, i, s) types occur", ntypes == 12, "%d types" % ntypes)
    for v in ("V1 Y's squares at x lie in c(i,s)", "V2 c(i,s) inside Y (NL)", "V3 conditional face = matched successor"):
        check("%s: %d rows, 0 failures" % (v, st[(v, True)]), st[(v, True)] > 0 and st[(v, False)] == 0, "failures %d" % st[(v, False)])
    check("no anomalies", st["Q outside scope (!)"] == 0 and st["successor unmatched (!)"] == 0)
print("# RESULT", "PASS" if all(RES) else "FAIL"); sys.exit(0 if all(RES) else 1)
