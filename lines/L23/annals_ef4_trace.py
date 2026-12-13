"""L23 M66: (EF-4) clause 1 (U Ford, x a same-sign seam end at terminal states): census and own traces (REPORT 11.25).

Independent cross-check of L27 PCHAIN's (F') (written without reading pchain_check.py). Two parts.

CENSUS: at every face of G(q) (q generic, both orientations, --unit) whose centre quadruple Q (annals_succ.instance)
is not generic, classify: centre type (Ford c > 4, ROOT4 c = 4, Diamond), instance kind, s parity, face orbit, U
(the two-square member) as centre copy or parent tile and its circle type, and the split at x: one-owner (one Def.
9.3 piece owns both squares), same-sign or opposite-sign split. Trace-free, so it shows which combinations EXIST.

TRACES: base states = every face of G(C0), C0 generic, whose rho x has its four squares inside T0 and owned by three
distinct level-1 pieces of C0 (the JC junction states; the c4 = 0 centre is not a face and is REPORT 11.21 (c)).
From a face of G(q) with generic centre Q, the step is annals_succ's canonical successor (translation frame, the
unique face of G(Q) at x whose members lie inside the source members, lattice-shift condition); the trace stops at
the first face whose centre is Ford, ROOT4 or Diamond, and records that terminal combination as in CENSUS. Any
failure to find a unique successor is counted (!).
Usage: python3 annals_ef4_trace.py K"""
import sys
K = int(sys.argv[1]); sys.argv = ['x', '--unit']
from collections import Counter
import annals_succ as S, annals_odo as AO
from annals_odo import verts_of, gi

quads = AO.enumerate_quads(K); units = {}
def get(C):
    if C[0] == 0: return None
    if C[0] == 1:
        if C not in units: units[C] = AO.unit_quad(C)
        return units[C]
    return quads[C]
for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, Counter())

def ctype(C):
    if C[0] == 1: return "unit"
    Q = quads[C]
    if any(p[0] == 0 for p in Q.P): return "ROOT4" if C[0] == 4 else "Ford"
    if sum(1 for p in Q.P if p[0] == 1) >= 2: return "Diamond"
    return "generic"

CFG = {}
def cfg(q):
    if q.C not in CFG: CFG[q.C] = S.config(q, quads)
    return CFG[q.C]

INFO = {}
def info(qC, face):
    """(terminal combination or None, successor (QC, face') or None, error or None) for face of G(q)"""
    key = (qC, face)
    if key in INFO: return INFO[key]
    q = quads[qC]; T, META = cfg(q); src = dict(S.faces(q))[face]
    def piece(n): C, P, t = META[n]; return (C, (P.D[0] + 2 * t[0], P.D[1] + 2 * t[1]))
    (x,) = tuple(set.intersection(*[verts_of(T[n]) for n in src]))
    kind, ix, D0, s_ = S.instance([piece(n) for n in src], quads); Q = quads[D0]
    sqs = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
    ct = ctype(D0)
    if ct != "generic":
        two = [n for n in src if sum(s in T[n] for s in sqs) == 2][0]
        C, P, t = META[two]
        if C[0] == 1 or not getattr(P, "subs", None): sp = "unit U"
        else:
            own = []
            for s in sqs:
                if s not in T[two]: continue
                own += [u["lab"] for u in P.subs if not u["deg"] and (s[0] - t[0] - u["t"][0], s[1] - t[1] - u["t"][1]) in u["P"].sq]
            sp = "one-owner" if own[0] == own[1] else ("same-sign" if own[0][1] == own[1][1] else "opposite-sign")
        combo = (ct, kind, "s even" if s_ % 2 == 0 else "s odd", face, "U centre copy" if C == D0 else "U parent tile",
                 "U " + ctype(C), sp)
        INFO[key] = (combo, None, None); return INFO[key]
    # canonical successor (as annals_succ.main)
    tab_faces = S.faces_of(Q, quads)
    if tab_faces is None: INFO[key] = (None, None, "no face table for generic Q (!)"); return INFO[key]
    vq, _ = AO.vi0(Q); L1, L2 = gi(vq[0]), gi(vq[1]); det = L1[0] * L2[1] - L1[1] * L2[0]
    def inL(u): return (u[0] * L2[1] - u[1] * L2[0]) % det == 0 and (L1[0] * u[1] - L1[1] * u[0]) % det == 0
    tX = META[src[ix]][2]; xq = (x[0] - tX[0], x[1] - tX[1])
    srcQ = {n: {(a - tX[0], b - tX[1]) for (a, b) in T[n]} for n in src}
    good = []
    for f, rf, mem, how in tab_faces:
        lam = (xq[0] - rf[0], xq[1] - rf[1])
        if not inL(lam): continue
        hits = []
        for m, Sm in mem.items():
            S_ = {(a + lam[0], b + lam[1]) for (a, b) in Sm}
            h = [n for n in src if S_ <= srcQ[n]]
            if len(h) != 1: break
            hits.append(h[0])
        else:
            if len(set(hits)) == 3: good.append(f)
    if len(good) != 1: INFO[key] = (None, None, "successor not unique: %d (!)" % len(good)); return INFO[key]
    INFO[key] = (None, (D0, good[0]), None); return INFO[key]

def census():
    st = Counter()
    for q in quads.values():
        if not (S.generic(q) or S.mirror(q)): continue
        for face, _ in S.faces(q):
            combo, _, err = info(q.C, face)
            if combo: st[combo] += 1
    return st

def bases(q):
    T, META = cfg(q); out = []
    lvl1 = {n: T[n] for n in T if n[0] == "T"}
    for face, src in S.faces(q):
        (x,) = tuple(set.intersection(*[verts_of(T[n]) for n in src]))
        sqs = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
        if not all(s in q.sq for s in sqs): continue
        owners = set()
        for s in sqs:
            o = [n for n, Sq in lvl1.items() if s in Sq]
            owners.add(o[0] if len(o) == 1 else "?")
        if len(owners) == 3 and "?" not in owners: out.append(face)
    return out

def main():
    cs = census()
    print("## CENSUS (trace-free): faces of G(q) with non-generic centre, by combination")
    agg = Counter()
    for k, v in sorted(cs.items()):
        print(" ", v, k); agg[(k[0], k[1], k[2], k[4], k[5], k[6])] += v
    print("## CENSUS aggregated over face orbits")
    for k, v in sorted(agg.items()): print(" ", v, k)
    st = Counter(); term = Counter(); nb = 0; lens = Counter()
    for q in quads.values():
        if not (S.generic(q) or S.mirror(q)): continue
        for face in bases(q):
            nb += 1; cur = (q.C, face); n = 0
            while True:
                combo, nxt, err = info(*cur)
                if err: st["trace error: " + err] += 1; break
                if combo: term[combo] += 1; break
                cur = nxt; n += 1
            lens[n] += 1
    print("## TRACES: %d base states (junction faces of generic C0 <= %d)" % (nb, K))
    print("## trace lengths (generic steps before the terminal face):", dict(sorted(lens.items())))
    agg = Counter()
    for k, v in sorted(term.items()):
        print(" ", v, k); agg[(k[0], k[1], k[2], k[4], k[5], k[6])] += v
    print("## TRACES aggregated over face orbits")
    for k, v in sorted(agg.items()): print(" ", v, k)
    tot = Counter()
    for k, v in term.items(): tot[k[0]] += v
    for k, v in sorted(tot.items()): print("# terminals at %s centres: %d" % (k, v))
    bad_ford = sum(v for k, v in term.items() if k[0] in ("Ford", "ROOT4") and k[6] != "same-sign")
    print("# Ford/ROOT4 terminals that are NOT a same-sign split: %d" % bad_ford)
    for k, v in sorted(st.items()): print("#", k, v)
    ok = not st and bad_ford == 0
    print("# RESULT", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
