"""L23 M6: Lemma 8.1 offsets and the decomposition of boundary strings in the proof of Lemma 9.7
(l.odomboundarystring), symbolically (same basis and normalisation as annals_96sym.py), for i = 1, 2, 3.

For a tile U of circle C_u and a parent C_p of C_u, the C_p boundary string of U runs from R^-(U) to R^+(U) with
  cent(R^+-(U)) = cent(U) + (v(C_p,C_u) +- v(C_u,C_p))/2,  slope = slope(U) + (a(C_p,C_u) +- a(C_u,C_p))/2
(the statement of Lemma 9.7 prints "(v_i0 +- v_0i)/2" for the SLOPE; it must be a: typo).
Checked:
  O81  Lemma 8.1 offsets (e.rioffset): cent(R_i^+) - cent(T_i^-) = v_ki and cent(T_i^-) - cent(R_i^-) = -v_ji as
       printed, with matching slopes (e.string-slopes), for i = 1, 2, 3. Result: the second offset is +v_ji (sign
       typo in Annals; also checked numerically on real tiles, c <= 200, all 294 circles, in the M6 session).
  DEC  for i = 1, 2, 3, each half (R_i^- -> T_i^-) and (T_i^- -> R_i^+) is either two consecutive tiles (offset
       +-v(P, C_i), P a parent of C_i: left-lattice neighbours) or the C_i boundary string (R^-(U), R^+(U)) of a
       subtile U whose circle has C_i as a parent, positions AND slopes. Annals writes out i = 1 and i = 3 and says
       i = 2 is "similar".
Usage: python3 annals_strings_sym.py
"""
import sys
from annals_96sym import v, a, pl, vadd, vneg, vscale, HALF, I, PARENTS, gq

def endpoints(Uname, p):
    u, cu, su = pl[Uname]
    Rp = (vadd(cu, vscale(HALF, vadd(v[(p, u)], v[(u, p)]))), vadd(su, vscale(HALF, vadd(a[(p, u)], a[(u, p)]))))
    Rm = (vadd(cu, vscale(HALF, vadd(v[(p, u)], vneg(v[(u, p)])))), vadd(su, vscale(HALF, vadd(a[(p, u)], vneg(a[(u, p)])))))
    return Rm, Rp

def main():
    ok = True
    T0 = "T0"
    rot = {1: (2, 3), 2: (3, 1), 3: (1, 2)}
    for i in (1, 2, 3):
        j, k = rot[i]
        Rm, Rp = endpoints(T0, i)                    # the C_i boundary string of T0
        Tm = (pl["T%d-" % i][1], pl["T%d-" % i][2])
        d1 = (vadd(Rp[0], vneg(Tm[0])), vadd(Rp[1], vneg(Tm[1])))
        d2 = (vadd(Tm[0], vneg(Rm[0])), vadd(Tm[1], vneg(Rm[1])))
        o1 = d1 in ((v[(k, i)], a[(k, i)]), (vneg(v[(k, i)]), vneg(a[(k, i)])))
        o2p = d2 == (v[(j, i)], a[(j, i)]); o2m = d2 == (vneg(v[(j, i)]), vneg(a[(j, i)]))
        print("O81 i=%d: R+ - T- = +-v_%d%d with matching slope: %s;  T- - R- = %s" %
              (i, k, i, o1, "+v_%d%d (Annals prints -v_%d%d: sign typo)" % (j, i, j, i) if o2p else
               "-v_%d%d (as printed)" % (j, i) if o2m else "NEITHER"))
        ok &= o1 and (o2p or o2m)
        found = []
        halves = (("R%d- -> T%d-" % (i, i), Rm, Tm), ("T%d- -> R%d+" % (i, i), Tm, Rp))
        for (nm, A_, B_) in halves:
            hit = None
            dd = (vadd(B_[0], vneg(A_[0])), vadd(B_[1], vneg(A_[1])))
            for P in PARENTS[i]:
                for sg in (gq(1), gq(-1)):
                    if dd == (vscale(sg, v[(P, i)]), vscale(sg, a[(P, i)])): hit = "two consecutive tiles (offset +-v(C%d,C%d): C_%d lattice neighbours, left-lattice adjacent)" % (P, i, i)
            for U in ("T1+", "T1-", "T2+", "T2-", "T3+", "T3-"):
                u = pl[U][0]
                if hit or i not in PARENTS[u]: continue
                Um, Up = endpoints(U, i)
                if Um == A_ and Up == B_: hit = "the C_%d boundary string of %s" % (i, U)
            found.append((nm, hit))
            if hit is None: ok = False
        print("DEC i=%d:" % i, found)
    print("RESULT", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
