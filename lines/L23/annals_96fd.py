"""L23 M13: Annals Lemma 9.6 (l.induct-adjacency) against L25's Ford/Diamond counterexample, and what otileR actually
needs from it. Independent of L25's code (uses only annals_odo / annals_web of this line).

For every circle C0 with 1 < c0 <= K (canonical tile odometer h0 = Def. 9.3 via annals_odo.build):
  R-part: h = right-lattice neighbour of h0, (u, al) = +-(v_0i, a_0i), v_0i = i v_i0, a_0i = -i a_i0; every
          non-degenerate subodometer k of h whose footprint meets T0. 9.6 claims: k is S-adjacent to h0.
  S-part: h = the placement of C_i (parent, c_i >= 1) with cent offset i^s (v_i0 + v_0i)/2 and slope offset
          (-i)^s (a_i0 + a_0i)/2; every non-degenerate subodometer k of h0 meeting T(h). 9.6 claims: (h, k) are L
          (L*: same circle, offset lam in Lambda, slope A lam), or S in either direction.
Each pair is classified by
  REL     whether 9.6's conclusion holds,
  CONTACT "edge" if the footprints share a grid edge, else "corner" (they meet in isolated vertices only),
  COMPAT  whether the two partial odometers are compatible (Def. 9.1: difference constant on the intersection),
  KIND    generic / ford / diamond (C0).
Claims checked (exit 1 on failure):
  G    generic circles: REL holds for every pair (Lemma 9.6 as stated, cert);
  FD   every pair at a Ford/Diamond circle for which REL fails is COMPAT (and corner failures are recorded);
  E    which REL failures have edge contact (these are the ones a compatibility induction cannot skip).
Usage: python3 annals_96fd.py K"""
import sys
from collections import Counter
from fractions import Fraction as Fr
import annals_odo as AO
import annals_web as AW
from annals_odo import ga, gs, gi, gk

def mi(z): return (z[1], -z[0])
def VAL(p, x): return p[7].h[(x[0] - p[5][0], x[1] - p[5][1])] + p[6][0] * x[0] + p[6][1] * x[1]
def COMPAT(p, r): return len({VAL(p, x) - VAL(r, x) for x in p[4] & r[4]}) <= 1
def CONTACT(V):
    V = set(V); return "edge" if any((x[0] + 1, x[1]) in V or (x[0], x[1] + 1) in V for x in V) else "corner"

def main():
    K = int(sys.argv[1]); quads = AO.enumerate_quads(K); units = {}; lat = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    st0 = Counter()
    for q in sorted(quads.values(), key=lambda q: q.C[0]): AO.build(q, get, st0)
    V, _ = AW.collect_vectors(quads)
    def in_lat(C, lam):
        if C[0] == 1: return True
        if C not in lat:
            vs, _ = AO.vi0(quads[C]); lat[C] = (vs[0], vs[1], vs[0][0] * vs[1][1] - vs[0][1] * vs[1][0])
        v1, v2, det = lat[C]
        return (lam[0] * v2[1] - lam[1] * v2[0]) % det == 0 and (v1[0] * lam[1] - v1[1] * lam[0]) % det == 0
    def lstar(p1, p2):
        if p1[0] != p2[0]: return False
        dD = gs(p2[1], p1[1])
        if dD[0] % 2 or dD[1] % 2 or dD == (0, 0): return False
        lam = (dD[0] // 2, dD[1] // 2)
        if not in_lat(p1[0], lam): return False
        Al = AO.Av(AO.AC(p1[0]), lam)
        return (p2[2][0] - p1[2][0], p2[2][1] - p1[2][1]) == (Fr(Al[0]), Fr(Al[1]))
    def rel(p1, p2):
        r = AW.relation(p1, p2, quads, V) if (p1[0][0] > 1 or p2[0][0] > 1) else set()
        if lstar(p1, p2): r.add("L*")
        return r
    def kind(q):
        if any(p[0] == 0 for p in q.P): return "ford"
        if sum(1 for p in q.P if p[0] == 1) >= 2: return "diamond"
        return "generic"
    st = Counter(); bad = []; ex = {}
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        kd = kind(q); h0 = AW.place(q, (0, 0), (0, 0)); subs0 = AW.subs_of(h0)
        vs, as_ = AO.vi0(q)
        def rec(part, ok, k, h, where):
            c = CONTACT(k[4] & h[4]); cp = COMPAT(k, h)
            key = (part, kd, "REL" if ok else "noREL", c, "compat" if cp else "INCOMPAT")
            st[key] += 1; ex.setdefault(key, (q.C, where))
            if kd == "generic" and not ok: bad.append(("G", key, q.C, where))
            if not ok and not cp: bad.append(("FD", key, q.C, where))
        for i in range(3):
            v0i, a0i = gi(vs[i]), mi(as_[i])
            for sg in (1, -1):
                h = AW.place(q, gk(sg, v0i), gk(sg, a0i))
                for (k, lab) in AW.subs_of(h):
                    if not (k[4] & h0[4]): continue
                    r = rel(k, h0)
                    rec("R", "S" in r and k[0][0] < q.C[0], k, h0, (i, sg, lab))
        for i in range(3):
            Ci = q.P[i]
            if Ci[0] == 0: continue
            Pi = get(Ci)
            sv = ga(vs[i], gi(vs[i])); sa = ga(as_[i], mi(as_[i]))
            for s in range(4):
                dv, da = sv, sa
                for _ in range(s): dv = gi(dv); da = mi(da)
                tt = gs(ga(q.D, dv), Pi.D)
                assert tt[0] % 2 == 0 and tt[1] % 2 == 0
                t = (tt[0] // 2, tt[1] // 2)
                Sh = (q.S[0] + Fr(da[0], 2), q.S[1] + Fr(da[1], 2)); al = (Sh[0] - Pi.S[0], Sh[1] - Pi.S[1])
                assert al[0].denominator == 1 and al[1].denominator == 1
                h = AW.place(Pi, t, (int(al[0]), int(al[1])))
                for (k, lab) in subs0:
                    if not (k[4] & h[4]): continue
                    r = rel(h, k)
                    rec("S", bool(r & {"L*", "S"}), k, h, (i, s, lab))
    for k in sorted(st): print("  ", k, st[k], " e.g.", ex[k])
    print("failures:", len(bad), bad[:5]); print("RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
