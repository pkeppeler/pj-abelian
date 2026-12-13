"""L25: Annals Lemma 9.6 (l.induct-adjacency), the trichotomy DIAG uses, certified per circle (generic AND FD).

For every circle C0 with 1 < c0 <= K (canonical tile odometer h0 on T0, Def. 9.3 / annals_odo):
  R-part: for each right-lattice neighbour h = h0(. - u) + al.x, (u, al) = +-(v_0i, a_0i) with v_0i = i v_i0,
          a_0i = -i a_i0 (Lemma 5.1(c) flip rule), every non-degenerate subtile of h whose footprint meets T0 is
          S-adjacent to h0 (subtile-lattice adjacent, the subtile being of a parent circle).
  S-part: for each parent C_i (c_i >= 1) and s = 0..3, the placement h of C_i with
          cent(h) - cent(h0) = i^s (v_i0 + v_0i)/2,  slope(h) - slope(h0) = (-i)^s (a_i0 + a_0i)/2
          (subtile-lattice adjacent to h0; it must be an integral placement), and every non-degenerate subtile k of
          h0 whose footprint meets T(h): (h, k) is L* (left-lattice; unit circles: referee 12 F1 reading), or S in
          either direction.
Translation invariance (Lemma 10.1 form of odometer translation) makes this a finite statement per circle.
9.6D (the forms DIAG uses), at every vertex x where the pair owns two opposite squares sA, sB:
      R-step: decompose the member owning FEWER squares at x (R is symmetric; tie: either); every subtile owning
              its square of the diagonal must be admissible (L*, R or S) with the other member;
      S-step: decompose h0 (the larger circle); SOME subtile owning sA must be admissible with h.
   Checked for every circle, Ford and Diamond included. The full trichotomy (9.6 as stated) fails for Ford and
   Diamond tiles (units of two different unit circles meet; Ford corner touches) and is reported separately.
Usage: python3 lemma96.py K
"""
import sys, time
from collections import Counter
from fractions import Fraction as Fr
from l25common import *
import annals_odo as AO

def mi(z): return (z[1], -z[0])     # multiply by -i

def main():
    K = int(sys.argv[1]); t0 = time.time()
    W = World(K)
    st = Counter(); bad = []; badD = []
    def diag_used(k, parent, partner):
        """does subtile k of `parent` own a square opposite a square of `partner` at some common vertex?"""
        for x in k[4] & partner[4]:
            sq = sqs_at(x)
            for (a, b) in DIAGS:
                if sq[a] in k[3] and sq[b] in partner[3]: return True
        return False
    for q in sorted(W.quads.values(), key=lambda q: q.C[0]):
        kind = "fd" if W.is_fd(q) else "gen"
        h0 = place(q, (0, 0), (0, 0))
        subs0 = subs_of(h0)
        vs, as_ = AO.vi0(q)
        st["circles_" + kind] += 1
        # R-part
        for i in range(3):
            v0i, a0i = gi(vs[i]), mi(as_[i])
            for sg in (1, -1):
                h = place(q, gk(sg, v0i), gk(sg, a0i))
                assert W.rel(h0, h) & {"R"}, ("not R", q.C)
                for (k, lab) in subs_of(h):
                    if not (k[4] & h0[4]): continue
                    r = W.rel(k, h0)
                    st["R-part pairs_" + kind] += 1
                    if "S" not in r or k[0][0] >= q.C[0]:
                        bad.append(("R", kind, q.C, q.P, i, sg, lab, tuple(sorted(r))))

        # 9.6D, R-step (fewer-squares rule)
        for i in range(3):
            v0i, a0i = gi(vs[i]), mi(as_[i])
            for sg in (1, -1):
                h = place(q, gk(sg, v0i), gk(sg, a0i))
                for x in h[4] & h0[4]:
                    sq = sqs_at(x)
                    nh = sum(1 for s_ in sq if s_ in h[3]); n0 = sum(1 for s_ in sq if s_ in h0[3])
                    for (a_, b_) in DIAGS:
                        if not (sq[a_] in h[3] and sq[b_] in h0[3]): continue
                        opts = []
                        if nh <= n0: opts.append((h, h0, sq[a_]))
                        if n0 <= nh: opts.append((h0, h, sq[b_]))
                        ok = any(all(W.rel(k, oth) & {"L*", "R", "S"} for (k, _) in subs_of(dec) if sA in k[3])
                                 for (dec, oth, sA) in opts)
                        st["9.6D R-step configs_" + kind_of(W, q.C)] += 1
                        if not ok: badD.append(("R-step", kind_of(W, q.C), q.C, q.P, i, sg, x))
        # S-part
        for i in range(3):
            Ci = q.P[i]
            if Ci[0] == 0: continue
            Pi = W.get(Ci)
            sv = ga(vs[i], gi(vs[i])); sa = ga(as_[i], mi(as_[i]))   # v_i0 + v_0i, a_i0 + a_0i
            for s in range(4):
                dv, da = sv, sa
                for _ in range(s): dv = gi(dv); da = mi(da)
                Dh = ga(q.D, dv)                       # doubled centroid
                tt = gs(Dh, Pi.D)
                if tt[0] % 2 or tt[1] % 2:
                    bad.append(("S-placement not integral", q.C, i, s)); continue
                t = (tt[0] // 2, tt[1] // 2)
                Sh = (q.S[0] + Fr(da[0], 2), q.S[1] + Fr(da[1], 2))
                al = (Sh[0] - Pi.S[0], Sh[1] - Pi.S[1])
                if al[0].denominator != 1 or al[1].denominator != 1:
                    bad.append(("S-slope not integral", q.C, i, s)); continue
                h = place(Pi, t, (int(al[0]), int(al[1])))
                assert "S" in W.rel(h, h0), ("constructed placement not S", q.C, i, s)
                for x in h[4] & h0[4]:
                    sq = sqs_at(x)
                    for (a_, b_) in DIAGS:
                        if not (sq[a_] in h0[3] and sq[b_] in h[3]): continue
                        ok = any(W.rel(k, h) & {"L*", "R", "S"} for (k, _) in subs0 if sq[a_] in k[3])
                        st["9.6D S-step configs_" + kind_of(W, q.C)] += 1
                        if not ok: badD.append(("S-step", kind_of(W, q.C), q.C, q.P, i, s, x))
                for (k, lab) in subs0:
                    if not (k[4] & h[4]): continue
                    r = W.rel(h, k)
                    st["S-part pairs_" + kind] += 1
                    st["S-part %s_%s" % ("".join(sorted(r & {"L*", "S"})) or "NONE", kind)] += 1
                    if not (r & {"L*", "S"}):
                        bad.append(("S", kind, q.C, q.P, i, s, lab, tuple(sorted(r))))

    for k in sorted(st): print("  ", k, st[k])
    for b in [b for b in bad if b[1] == "gen"][:10]: print("FAIL 9.6", b)
    for b in badD[:12]: print("FAIL 9.6D", b)
    print("9.6D failures by step and kind:", dict(Counter((b[0], b[1]) for b in badD)))
    nf = Counter((b[0], b[1]) for b in bad)
    print("9.6 full trichotomy failures:", dict(nf))
    print("K =", K, "9.6 generic failures", sum(1 for b in bad if b[1] == "gen"), "9.6D failures", len(badD),
          "time %.1fs" % (time.time() - t0))
    print("RESULT 9.6 generic", "PASS" if not any(b[1] == "gen" for b in bad) else "FAIL")
    print("RESULT 9.6D generic + Diamond", "PASS" if not any(b[1] in ("gen", "diamond") for b in badD) else "FAIL")
    print("RESULT 9.6D Ford", "PASS" if not any(b[1] == "ford" for b in badD) else "FAIL (S-step corner configurations; see CHAINS.md sec. 2.3)")

if __name__ == "__main__":
    main()
