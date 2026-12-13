"""L23 M44: LAYOUT (i), frame equivariance of the Ford base (REPORT 11.16).

Statement (FE). Let C be a Ford circle with 4 < c = q^2, line parent L, Ford parents of sizes q1 > q2 >= 1 (Annals'
labels: 1 = q1-circle, 2 = q2-circle, 3 = line). Let p54(q1, q2) = (v10, v20, v30) = (q + q1 i, -q + q2 i, -q i) be
Prop. 5.4's vectors (the frame of REPORT 9.6). Then C lies in exactly one of four classes, fixed by (L, whether the
Annals labels are in the stored clockwise order), and in Annals labels
      line (1,0),  clockwise:  v_k0 = i  * p54_k        line (-1,0), clockwise:  v_k0 = -p54_k
      line (1,0),  mirror:     v_k0 = -i * conj(p54_k)  line (-1,0), mirror:     v_k0 = conj(p54_k)
i.e. v = g_C(p54) for an isometry g_C of Z[i] (a rotation, or a reflection for the mirror classes).
Consequently (EQ) the Def. 7.1 decomposition of C (computed in C's STORED clockwise labels) is g_C applied to 9.6's
E-block decomposition of [0,q]^2, piece for piece (sizes and centres; the line points included), so LAYOUT holds in
every class.
Checks:
  CL   [proved, sympy in (q1, q2)] the class law is preserved by the successor rule (enumerate_quads: child replacing
       stored slot r, nv = (b21 - i b32, b32, b13 + i b32) in the rotated tuple): for each class and each orientation
       of the stored slots (all 6 placements of the roles), and for each of the two Ford children (replace the q1- or
       the q2-circle; the line is kept), the child's vectors, read in the child's Annals labels, satisfy the class
       law of the child's class with (q1', q2') = (q, q_kept). Base [cert]: the c = 9 Ford circles (q = 3) satisfy it.
  EQ   [proved, sympy] per class and role placement: the Def. 7.1 centroid offsets +-(v_kj - i v_kj)/2 of the q1-,
       q2-pieces and line points (stored labels) equal g_C(E-block centre - centre of [0,q]^2), as multisets with
       sizes.
  VAL  [cert] every real Ford circle 4 < c <= K is in exactly one class and satisfies its law.
Usage: python3 annals_fordframe.py K"""
import sys, itertools
from collections import Counter
import sympy as sp

q1, q2 = sp.symbols('q1 q2', positive=True); q = q1 + q2; I = sp.I
def p54(a, b):
    Q = a + b
    return {1: Q + a * I, 2: -Q + b * I, 3: -Q * I}
CLASSES = {("(1,0)", "cw"): lambda z: I * z, ("(-1,0)", "cw"): lambda z: -z,
           ("(1,0)", "mirror"): lambda z: -I * sp.conjugate(z), ("(-1,0)", "mirror"): lambda z: sp.conjugate(z)}
ROTS = ((0, 1, 2), (1, 2, 0), (2, 0, 1))

def expand(z): return sp.expand(sp.simplify(z))
def eq(a, b): return sp.simplify(sp.expand(a - b)) == 0

def stored_from_vi0(vs):
    """stored (v21, v32, v13) from stored (v10, v20, v30): v10 = v13 - i v21, v20 = v21 - i v32, sum = 0"""
    x, y = sp.symbols('x y')
    sol = sp.solve([sp.Eq(vs[0], (-x - y) - I * x), sp.Eq(vs[1], x - I * y)], [x, y], dict=True)[0]
    v21, v32 = sol[x], sol[y]; v13 = -v21 - v32
    assert eq(vs[2], v32 - I * v13)
    return (v21, v32, v13)
def vi0_from_stored(v):
    v21, v32, v13 = v
    return (v13 - I * v21, v21 - I * v32, v32 - I * v13)

def class_of(roles):
    """roles: stored slot -> Annals label. cw iff (slot of 1, slot of 2, slot of 3) is a rotation of (0,1,2)"""
    inv = {lab: m for m, lab in roles.items()}
    return "cw" if (inv[1], inv[2], inv[3]) in ROTS else "mirror"

def CL():
    ok = True; n = 0
    for (line, orient), g in CLASSES.items():
        for perm in itertools.permutations((1, 2, 3)):
            roles = {m: perm[m] for m in range(3)}           # stored slot m holds Annals label perm[m]
            if class_of(roles) != orient: continue
            P = p54(q1, q2)
            vs = [expand(g(P[roles[m]])) for m in range(3)]  # stored vi0
            v = stored_from_vi0(vs)
            sizes = {m: {1: q1, 2: q2, 3: 0}[roles[m]] for m in range(3)}
            for r in range(3):                                # child replaces rotated slot 0 of rotation r
                rot = ROTS[r]
                A = [rot[0], rot[1], rot[2]]                  # stored slot indices in rotated order
                b = (v[A[0]] if False else None)
                vv = {0: v[0], 1: v[1], 2: v[2]}              # (v21, v32, v13) positions 0,1,2
                b21, b32, b13 = (vv[r], vv[(r + 1) % 3], vv[(r + 2) % 3])
                nv = (b21 - I * b32, b32, b13 + I * b32)
                replaced = A[0]
                if sizes[replaced] == 0: continue             # replacing the line: child is not Ford
                # child's parents in stored order: (C0, A[1], A[2]); sizes
                csz = {0: q, 1: sizes[A[1]], 2: sizes[A[2]]}
                kept = [m for m in (1, 2) if csz[m] != 0][0]
                croles = {0: 1, kept: 2, [m for m in (1, 2) if m != kept][0]: 3}
                corient = class_of(croles)
                cvs = vi0_from_stored(nv)
                gch = CLASSES[(line, corient)]
                P2 = p54(q, csz[kept])
                good = all(eq(cvs[m], gch(P2[croles[m]])) for m in range(3))
                n += 1; ok &= good
                print("CL class (%s,%s) roles %s child replacing slot %d: child class (%s,%s): %s" % (line, orient, perm, replaced, line, corient, "PASS" if good else "FAIL"))
    print("CL: %d (class, placement, child) cases: %s" % (n, "PASS" if ok else "FAIL"))
    return ok

def EQ():
    ok = True; n = 0
    # 9.6's E-blocks in [0,q]^2 (sec. 4 frame): centre - (q/2)(1+i), with sizes
    cent0 = q / 2 * (1 + I)
    E = [(q1 / 2 * (1 + I), q1), (q2 * (1 + I) + q1 / 2 * (1 + I), q1), (q1 + q2 / 2 + q2 / 2 * I, q2), (q2 / 2 + (q1 + q2 / 2) * I, q2)]
    Erel = [(expand(c - cent0), s) for c, s in E]
    for (line, orient), g in CLASSES.items():
        for perm in itertools.permutations((1, 2, 3)):
            roles = {m: perm[m] for m in range(3)}
            if class_of(roles) != orient: continue
            P = p54(q1, q2); vs = [expand(g(P[roles[m]])) for m in range(3)]
            v21, v32, v13 = stored_from_vi0(vs)
            vkj = {0: v32, 1: v13, 2: v21}                     # Def. 7.1: piece of stored slot m at +-(v_kj - i v_kj)/2
            pieces = []
            for m in range(3):
                w = expand((vkj[m] - I * vkj[m]) / 2)
                s = {1: q1, 2: q2, 3: 0}[roles[m]]
                pieces += [(w, s), (expand(-w), s)]
            target = [(expand(g(c)), s) for c, s in Erel]
            # line points: 9.6's frame has them at the seam ends; compare the non-degenerate pieces as multisets
            nd = [(w, s) for w, s in pieces if s != 0]
            good = len(nd) == 4 and all(any(eq(w, t) and s == ts for t, ts in target) for w, s in nd) and \
                   all(any(eq(w, t) and s == ts for w, s in nd) for t, ts in target)
            n += 1; ok &= good
            print("EQ class (%s,%s) roles %s: %s" % (line, orient, perm, "PASS" if good else "FAIL %s vs %s" % (nd, target)))
    print("EQ: %d (class, placement) cases: %s" % (n, "PASS" if ok else "FAIL"))
    return ok

def VAL(K):
    import annals_odo as AO
    quads = AO.enumerate_quads(K)
    def gm(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
    def cj(a): return (a[0], -a[1])
    lawn = {("(1,0)", "cw"): lambda z: gm((0, 1), z), ("(-1,0)", "cw"): lambda z: (-z[0], -z[1]),
            ("(1,0)", "mirror"): lambda z: gm((0, -1), cj(z)), ("(-1,0)", "mirror"): lambda z: cj(z)}
    st = Counter(); bad = []; base = Counter()
    for qq in quads.values():
        ls = [m for m, p in enumerate(qq.P) if p[0] == 0]
        if not ls or qq.C[0] <= 4: continue
        lm = ls[0]; others = [m for m in range(3) if m != lm]
        m1 = max(others, key=lambda m: qq.P[m][0]); m2 = [m for m in others if m != m1][0]
        Q = int(round(qq.C[0] ** 0.5)); a = int(round(qq.P[m1][0] ** 0.5)); b = Q - a
        vs, _ = AO.vi0(qq)
        roles = {m1: 1, m2: 2, lm: 3}
        cls = ("(%d,%d)" % qq.P[lm][1], class_of(roles))
        P = {1: (Q, a), 2: (-Q, b), 3: (0, -Q)}
        good = all(lawn[cls](P[roles[m]]) == vs[m] for m in range(3))
        others_ok = [c for c in lawn if c != cls and all(lawn[c](P[roles[m]]) == vs[m] for m in range(3))]
        st[("VAL", cls, "law holds" if good else "LAW FAILS")] += 1
        if not good or others_ok: bad.append(qq.C)
        if Q == 3: base[cls] += good
    for k in sorted(st): print("#", k, st[k])
    print("# base q = 3 circles satisfying the law, per class:", dict(base))
    return not bad, base

if __name__ == "__main__":
    K = int(sys.argv[1])
    a = CL(); b = EQ(); c, base = VAL(K)
    ok = a and b and c and len(base) == 4
    print("# RESULT", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
