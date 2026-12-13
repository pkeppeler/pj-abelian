"""L23 M29: successor faces for L21's (T7) recursion. For every generic normalised circle q (c0 <= K) and each of the 12 face
orbits of Claim 7.7's G (annals_77graph), the source triple (annals_rho.FACES) is an exact T4/T5 instance for the quadruple
Q of its centre circle (P1/P2), at rotation s. The SUCCESSOR face is the face F' of G(Q) whose rho, in Q's frame (translate
to the centre tile X, rotate by i^-s), equals x = rho(F). Reported per (circle, face):
  SUCC c0 w0 | face | source | instance (T4/T5, centre circle, s) | successor face of G(Q) | two-square member at x
If Q is Ford/Diamond (not generic), the step is TERMINAL and the R-tile partners of the source triple are recorded.
Also: is L21's overlap candidate (Q2+/S2-, T1-/T1+, T2+/T2-) a T4/T5 instance (canonicity question)?
Usage: python3 annals_succ.py K"""
import sys, itertools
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

def generic(q): return not any(p[0] <= 1 for p in q.P) and q.P[0][0] > q.P[1][0] > q.P[2][0]

def rho_table(q, quads, cache={}):
    if q.C in cache: return cache[q.C]
    T, META = config(q, quads); out = {}
    for face, src in R.FACES:
        common = set.intersection(*[verts_of(T[n]) for n in src])
        if len(common) == 1:
            (r,) = tuple(common); out[face] = (2 * r[0] - q.D[0], 2 * r[1] - q.D[1])
    cache[q.C] = out; return out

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
        if not generic(q): continue
        T, META = config(q, quads)
        def piece(n): C, P, t = META[n]; return (C, (P.D[0] + 2 * t[0], P.D[1] + 2 * t[1]))
        for face, src in R.FACES:
            common = set.intersection(*[verts_of(T[n]) for n in src]); (x,) = tuple(common)
            sqs = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
            two = [n for n in src if sum(s_ in T[n] for s_ in sqs) == 2]
            ins = instance([piece(n) for n in src], quads)
            if ins is None: st["source not an instance (!)"] += 1; print("SUCC", q.C, face, "NO INSTANCE"); continue
            kind, ix, D0, s_ = ins; Xc = piece(src[ix])[1]; Q = quads[D0]
            fd = any(p[0] == 0 for p in Q.P) or sum(1 for p in Q.P if p[0] == 1) >= 2
            if fd:
                succ = "TERMINAL (Q = %s is %s); R-tile partners: %s" % (D0, "Ford" if any(p[0] == 0 for p in Q.P) else "Diamond", [n for n in src if n.startswith("R")])
            elif not generic(Q):
                succ = "Q NOT IN ANNALS SLOT ORDER (mirror/unit case, not handled)"
            else:
                tab = rho_table(Q, quads)
                vq, _ = AO.vi0(Q); L1, L2 = gi(vq[0]), gi(vq[1])          # L_Q = span(v_0i), undoubled
                det = L1[0] * L2[1] - L1[1] * L2[0]
                def inL(w):    # w doubled; is w/2 in L_Q (w even, coordinates integral)?
                    if w[0] % 2 or w[1] % 2: return False
                    u = (w[0] // 2, w[1] // 2)
                    return (u[0] * L2[1] - u[1] * L2[0]) % det == 0 and (L1[0] * u[1] - L1[1] * u[0]) % det == 0
                d = gs(gk(2, x), Xc)
                TQ, MQ = config(Q, quads)
                srcmap = dict(R.FACES)
                sqs_x = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
                Xname = src[ix]
                gown = {}
                for sq_ in sqs_x:
                    o = [n for n in src if sq_ in T[n]]
                    gown[sq_] = "X" if Xname in o else ("other" if o else "none")
                good = []
                for r_ in range(4):
                    y = d
                    for _ in range(r_): y = gi(y)
                    for f, off in tab.items():
                        w = gs(y, off)
                        if not inL(w): continue
                        lam2 = w            # doubled lattice shift
                        ok = True
                        for sq_ in sqs_x:
                            c = (2 * sq_[0] + 1 - Xc[0], 2 * sq_[1] + 1 - Xc[1])
                            for _ in range(r_): c = gi(c)
                            c = (c[0] + Q.D[0] - lam2[0], c[1] + Q.D[1] - lam2[1])
                            if c[0] % 2 == 0 or c[1] % 2 == 0: ok = False; break
                            sqQ = ((c[0] - 1) // 2, (c[1] - 1) // 2)
                            o = [n for n in srcmap[f] if sqQ in TQ[n]]
                            inside = any(n[0] in "TQS" for n in o); outside = any(n[0] == "R" for n in o)
                            if gown[sq_] == "X" and not inside: ok = False; break
                            if gown[sq_] == "other" and not outside and not (o and not inside): ok = False; break
                        if ok: good.append(((r_ - s_) % 4, f))
                rel_r = {}
                for k_, f in good: rel_r.setdefault(k_, []).append(f)
                succ = ("successor face %s (rotation r-s=%d)" % (good[0][1], good[0][0]) if len(set(good)) == 1 else
                        ("AMBIGUOUS %s" % sorted(set(good)) if good else "NO MATCH"))
                for k_, m in rel_r.items(): st[("rotation r-s", k_)] += 1
            st[(face, kind, "terminal" if "TERMINAL" in succ else ("matched" if succ.startswith("successor") else ("ambiguous" if succ.startswith("AMB") else ("mirror" if "NOT IN" in succ else "unmatched"))))] += 1
            if succ.startswith("successor"): st[("successor map", face, succ)] += 1
            JX = {"T1+@0 T2+@0 T3-@0": ["Q2+", "T2+", "T3-"], "T1-@0 T2-@0 T3+@0": ["S2-", "T2-", "T3+"]}
            if face in JX:
                st[("SELFTEST junction face -> P2 triple", face, "PASS" if sorted(src) == sorted(JX[face]) else "FAIL")] += 1
            print("SUCC %d %s | %s | %s | %s centre %s s=%d | %s | two-square member %s" % (q.C[0], q.C[1], face, " ".join(src), kind, src[ix], s_, succ, two))
    # canonicity of the overlap-face successor
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if not generic(q): continue
        T, META = config(q, quads)
        def piece(n): C, P, t = META[n]; return (C, (P.D[0] + 2 * t[0], P.D[1] + 2 * t[1]))
        for cand in (("Q2+", "S3-", "T2+"), ("Q2+", "T1-", "T2+"), ("Q3+", "S2-", "T2-"), ("S2-", "T1+", "T2-")):
            st[("overlap candidate", cand, "T4/T5 instance" if instance([piece(n) for n in cand], quads) else "NOT an instance")] += 1
    for k in sorted(st, key=str): print("#", k, st[k])

if __name__ == "__main__":
    main()
