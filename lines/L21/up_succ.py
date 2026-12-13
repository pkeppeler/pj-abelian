"""L21 up_succ.py (JC.md sec. 2.37): a COPY of L23's lines/L23/annals_succ.py (M29, read-only original; changes marked L21)
with the successor quadruple Q allowed to have ONE unit parent: generic()/mirror() accept a single unit parent and pick the
face order by slot (unit in slot 2: Annals order; unit in slot 1: mirror relabelling), per up_rho.py. Source circles q are
unchanged (no unit parent), as in L23's run.
Original docstring: L23 M29: successor faces for L21's (T7) recursion. For every generic normalised circle q (c0 <= K) and each of the 12 face
orbits of Claim 7.7's G (annals_77graph), the source triple (annals_rho.FACES) is an exact T4/T5 instance for the quadruple
Q of its centre circle (P1/P2), at rotation s. The SUCCESSOR face is the face F' of G(Q) whose rho, in Q's frame (translate
to the centre tile X, rotate by i^-s), equals x = rho(F). Reported per (circle, face):
  SUCC c0 w0 | face | source | instance (T4/T5, centre circle, s) | successor face of G(Q) | two-square member at x
If Q is Ford/Diamond (not generic), the step is TERMINAL and the R-tile partners of the source triple are recorded.
Also: is L21's overlap candidate (Q2+/S2-, T1-/T1+, T2+/T2-) a T4/T5 instance (canonicity question)?
Usage: python3 annals_succ.py K"""
import sys, os, itertools
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'L23'))  # L21
from collections import Counter
import annals_odo as AO
import annals_rho as R
from annals_odo import ga, gs, gi, gk, verts_of

def config(q, quads):
    vs, _ = AO.vi0(q); v0 = {m + 1: gi(vs[m]) for m in range(3)}
    sub = {u["lab"]: u for u in q.subs}
    T = {}; META = {}
    for i in (1, 2, 3):
        for sg in "+-":
            u = sub[(i, sg)]; T["T%d%s" % (i, sg)] = {(x + u["t"][0], y + u["t"][1]) for (x, y) in u["P"].sq}
            META["T%d%s" % (i, sg)] = (u["C"], u["P"], u["t"])
    for (i, j, k) in R.ROT:
        for nm, base, v in (("R%d0" % i, "T%d+" % i, v0[k]), ("R%d1" % i, "T%d+" % i, gk(-1, v0[j])),
                            ("R%d2" % i, "T%d-" % i, gk(-1, v0[k])), ("R%d3" % i, "T%d-" % i, v0[j])):
            T[nm] = {(x + v[0], y + v[1]) for (x, y) in T[base]}; C_, P_, t_ = META[base]; META[nm] = (C_, P_, ga(t_, v))
    Q1 = quads[q.P[0]]; C4 = [P for P in Q1.P if P not in q.P][0]
    idx = {C4: 4, q.P[1]: 2, q.P[2]: 3}
    for sgT, pre in (("+", "Q"), ("-", "S")):
        t1 = sub[(1, sgT)]
        for u in Q1.subs:
            if u["deg"]: continue
            nm = "%s%d%s" % (pre, idx[u["C"]], u["lab"][1])
            T[nm] = {(x + t1["t"][0] + u["t"][0], y + t1["t"][1] + u["t"][1]) for (x, y) in u["P"].sq}
            META[nm] = (u["C"], u["P"], ga(t1["t"], u["t"]))
    return T, META

MIRROR_SLOT = {1: 1, 2: 3, 3: 2}; MIRROR_T = (1, 0, 3, 2)
def mren(n):
    k, i, rest = n[0], int(n[1]), n[2:]
    return k + str(MIRROR_SLOT[i]) + (rest if k in "TQS" else str(MIRROR_T[int(rest)]))

def mirror(q): return (not any(p[0] == 0 for p in q.P)) and sum(p[0] == 1 for p in q.P) <= 1 and q.P[0][0] > q.P[2][0] > q.P[1][0]   # L21: one unit parent allowed

def faces(q):
    """Claim 7.7 face orbits with source triples. Annals slot order: annals_rho.FACES (P4). Transposed order
    (c(P0) > c(P2) > c(P1)): the same table under the unique relabelling slots 2<->3, R index t -> (1,0,3,2)
    (found by exhaustive search over 288 relabellings; the only one giving 12 single-vertex faces) [cert per circle]."""
    if mirror(q): return [(f, tuple(mren(n) for n in src)) for f, src in R.FACES]
    return list(R.FACES)

def generic(q): return (not any(p[0] == 0 for p in q.P)) and sum(p[0] == 1 for p in q.P) <= 1 and q.P[0][0] > q.P[1][0] > q.P[2][0]   # L21: one unit parent allowed
def nounit(q): return not any(p[0] <= 1 for p in q.P)   # L21: L23's original source-circle scope

def rho_table(q, quads, cache={}):
    if q.C in cache: return cache[q.C]
    T, META = config(q, quads); out = {}
    for face, src in faces(q):
        common = set.intersection(*[verts_of(T[n]) for n in src])
        if len(common) == 1:
            (r,) = tuple(common); out[face] = (2 * r[0] - q.D[0], 2 * r[1] - q.D[1])
    cache[q.C] = out; return out

def norm_sq(S):
    mx = min(x for x, y in S); my = min(y for x, y in S); return frozenset((x - mx, y - my) for x, y in S)

def faces_of(Q, quads, cache={}):
    """[(face name, rho vertex in Q's frame, {member: squares in Q's frame}, tag)] for G(Q)."""
    if Q.C in cache: return cache[Q.C]
    TQ, _ = config(Q, quads); fm = dict(faces(Q)); res = []
    for f, off in rho_table(Q, quads).items():
        res.append((f, ((off[0] + Q.D[0]) // 2, (off[1] + Q.D[1]) // 2), {m: TQ[m] for m in fm[f]}, " [mirror]" if mirror(Q) else ""))
    if len(res) != 12: res = None
    cache[Q.C] = res; return res

def instance(pcs, quads):
    """like annals_rho.tri_pattern but returns (kind, index of centre X in pcs, centre circle, s)"""
    for perm in itertools.permutations(range(3)):
        X, Y, Z = (pcs[p] for p in perm)
        D0 = X[0]
        if D0 not in quads: continue
        vs, _ = AO.vi0(quads[D0]); par = {P: vs[m] for m, P in enumerate(quads[D0].P)}
        def rot(s_, v):
            for _ in range(s_): v = gi(v)
            return v
        dY = gs(Y[1], X[1]); dZ = gs(Z[1], X[1])
        for Pi, vi in par.items():
            for s_ in range(4):
                if Y[0] == D0 and Z[0] == Pi and dY == rot(s_, gk(2, vi)) and dZ == rot(s_, ga(vi, gi(vi))): return ("T4", perm[0], D0, s_)
                for Pj, vj in par.items():
                    if Pj != Pi and Y[0] == Pi and Z[0] == Pj and dY == rot(s_, ga(vi, gi(vi))) and dZ == rot(s_, gs(vj, gi(vj))): return ("T5", perm[0], D0, s_)
    return None

def main():
    K = int(sys.argv[1]); quads = AO.enumerate_quads(K); units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())
    st = Counter()
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if not nounit(q) or not (generic(q) or mirror(q)): continue   # L21: sources as in L23
        T, META = config(q, quads)
        def piece(n): C, P, t = META[n]; return (C, (P.D[0] + 2 * t[0], P.D[1] + 2 * t[1]))
        for face, src in faces(q):
            common = set.intersection(*[verts_of(T[n]) for n in src]); (x,) = tuple(common)
            sqs = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
            two = [n for n in src if sum(s_ in T[n] for s_ in sqs) == 2]
            ins = instance([piece(n) for n in src], quads)
            if ins is None: st["source not an instance (!)"] += 1; print("SUCC", q.C, face, "NO INSTANCE"); continue
            kind, ix, D0, s_ = ins; Xc = piece(src[ix])[1]; Q = quads[D0]
            fd = any(p[0] == 0 for p in Q.P) or sum(1 for p in Q.P if p[0] == 1) >= 2
            if fd:
                succ = "TERMINAL (Q = %s is %s); R-tile partners: %s" % (D0, "Ford" if any(p[0] == 0 for p in Q.P) else "Diamond", [n for n in src if n.startswith("R")])
            else:
                tab = rho_table(Q, quads)
                st[("Q slot order", "Annals order" if generic(Q) else "other order", "rho table faces", len(tab))] += 1
                vq, _ = AO.vi0(Q); L1, L2 = gi(vq[0]), gi(vq[1])          # L_Q = span(v_0i), undoubled
                det = L1[0] * L2[1] - L1[1] * L2[0]
                def inL(w):    # w doubled; is w/2 in L_Q (w even, coordinates integral)?
                    if w[0] % 2 or w[1] % 2: return False
                    u = (w[0] // 2, w[1] // 2)
                    return (u[0] * L2[1] - u[1] * L2[0]) % det == 0 and (L1[0] * u[1] - L1[1] * u[0]) % det == 0
                # Tiles are translates: X = T_Q + t_X in q's frame, so q-frame -> Q-frame is the translation -t_X (no rotation).
                tX = META[src[ix]][2]
                xq = (x[0] - tX[0], x[1] - tX[1])
                srcQ = {n: {(a_ - tX[0], b_ - tX[1]) for (a_, b_) in T[n]} for n in src}
                assert srcQ[src[ix]] == Q.sq, "X != T_Q"
                FQ = faces_of(Q, quads)
                if FQ is None:
                    succ = ("UNIT-PARENT Q %s (outside P4's scope; orchestrator item 3)" % (D0,) if any(p[0] == 1 for p in Q.P)
                            else "NO FACE TABLE FOR Q (relabelled table does not give 12 faces)")
                    FQ = []
                good = []
                for f, rf, mem, how in FQ:
                    lam = (xq[0] - rf[0], xq[1] - rf[1])
                    if not inL((2 * lam[0], 2 * lam[1])): continue
                    corr = {}; ok = True
                    for m, Sm in mem.items():
                        S_ = {(a_ + lam[0], b_ + lam[1]) for (a_, b_) in Sm}
                        hit = [n for n in src if S_ <= srcQ[n]]
                        if len(hit) != 1: ok = False; break
                        corr[m] = (hit[0], "=" if S_ == srcQ[hit[0]] else "sub")
                    if ok: good.append((f + ("" if len({v[0] for v in corr.values()}) == 3 else " [NOT ONE-TO-ONE]") + how, corr))
                if len(good) == 1 and "NOT" not in good[0][0]:
                    f, corr = good[0]
                    succ = "successor face %s via %s" % (f, " ".join("%s->%s%s" % (m, corr[m][0], corr[m][1]) for m in sorted(corr)))
                    st[("member correspondence", face, f, " ".join(sorted("%s%s" % (corr[m][0][:1] + ("X" if corr[m][0] == src[ix] else ""), corr[m][1]) for m in corr)))] += 1
                elif FQ:
                    succ = ("AMBIGUOUS %s" % [g[0] for g in good]) if good else "NO MATCH (no G(Q) face at x' with members inside the source members)"
            st[(face, kind, ("unit-parent Q " if any(p[0] == 1 for p in Q.P) else "") + ("terminal" if "TERMINAL" in succ else "unit-parent Q (P4 scope)" if "UNIT-PARENT" in succ else (("matched" if generic(Q) else "matched (mirror Q)") if succ.startswith("successor") else ("ambiguous" if succ.startswith("AMB") else "unmatched"))))] += 1
            if succ.startswith("successor"): st[("successor map", face, succ)] += 1
            JX = {"T1+@0 T2+@0 T3-@0": ["Q2+", "T2+", "T3-"], "T1-@0 T2-@0 T3+@0": ["S2-", "T2-", "T3+"]}
            if face in JX:
                exp = [mren(n) for n in JX[face]] if mirror(q) else JX[face]
                st[("SELFTEST junction face -> P2 triple", face, "mirror q" if mirror(q) else "Annals q", "PASS" if sorted(src) == sorted(exp) else "FAIL")] += 1
            print("SUCC %d %s | %s | %s | %s centre %s s=%d | %s | two-square member %s" % (q.C[0], q.C[1], face, " ".join(src), kind, src[ix], s_, succ, two))
    # canonicity of the overlap-face successor
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if not nounit(q) or not (generic(q) or mirror(q)): continue   # L21: sources as in L23
        T, META = config(q, quads)
        def piece(n): C, P, t = META[n]; return (C, (P.D[0] + 2 * t[0], P.D[1] + 2 * t[1]))
        for cand in (("Q2+", "S3-", "T2+"), ("Q2+", "T1-", "T2+"), ("Q3+", "S2-", "T2-"), ("S2-", "T1+", "T2-")):
            if mirror(q): cand_q = tuple(mren(n) for n in cand)
            else: cand_q = cand
            st[("overlap candidate", cand, "mirror q" if mirror(q) else "Annals q", "T4/T5 instance" if instance([piece(n) for n in cand_q], quads) else "NOT an instance")] += 1
    for k in sorted(st, key=str): print("#", k, st[k])

if __name__ == "__main__":
    main()
