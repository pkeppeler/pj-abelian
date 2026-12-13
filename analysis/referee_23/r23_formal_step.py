"""R22 (referee_23): independent symbolic re-derivation of SINST sec. 2 (base and step), with the slope side coded
directly from the a-rules of annals_odo (successor na, child a_i0, Def. 9.3 slope offsets, inverse step derived by
hand), NOT by applying the twin map tau.  Imports nothing from L23/L27 except the face table (annals_rho.FACES) and
the mirror renaming rule, which are data.

Positions: forms in the basis (v21, v32).  Slopes: forms in the basis (a21, a32).  All arithmetic exact over Q(i).
Rules (Annals genealogy: C3 parent of C2 parent of C1; mirror: C2 parent of C3, only v23/a23 change):
  v13 = -(v21 + v32);  v12 = i v21, v23 = i v32 (mirror: -i v32), v31 = -i v13
  a13 = -(a21 + a32);  a12 = -i a21, a23 = -i a32 (mirror: +i a32), a31 = +i a13
  v10 = v13 - i v21, v20 = v21 - i v32, v30 = v32 - i v13;  v0i = i vi0
  a10 = a13 + i a21, a20 = a21 + i a32, a30 = a32 + i a13;  a0i = -i ai0
  Def. 9.3: T_i^+- at +-(v_kj - i v_kj)/2, slope +-(a_kj + i a_kj)/2, (i,j,k) cyclic, so P1<-v32, P2<-v13, P3<-v21
  Q1 = (C1; C4, C2, C3) by inverting annals_odo's successor rule:
      nv = (b21 - i b32, b32, b13 + i b32)  =>  u21 = v21 + i v32, u32 = v32, u13 = v13 - i v32
      na = (c21 + i c32, c32, c13 - i c32)  =>  w21 = a21 - i a32, w32 = a32, w13 = a13 + i a32
  R tiles (positions only): R_i0 = T_i^+ + v_0k, R_i1 = T_i^+ - v_0j, R_i2 = T_i^- - v_0k, R_i3 = T_i^- + v_0j.
STEP: for each of the 36 instance types at Q with the CLAIMED slope table (the hypothesis H_j), find every nesting
match of every face (as dt2b_sym), build the successor members as actual pieces (target + Def. 9.3 child, positions
AND slopes), identify the successor triple as a T4/T5 instance for Q1 from positions, and test that its slope
differences are the claimed table for Q1 with Q1's own a-vectors: rotation (-i)^s (TWIN) and, as control, i^s (NEG).
BASE: the four junction faces at q (T-pieces and Q/S pieces with hierarchy slopes), instance T4 for the quad of the
older of C2/C3 with the pair vector of (C3, C2) (Annals) or (C2, C3) (mirror).
Usage: python3 r23_formal_step.py [--mut-inv] [--mut-child]"""
import sys, os, itertools
from fractions import Fraction as Fr
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lines", "L23"))
_argv = sys.argv; sys.argv = [sys.argv[0]]
import annals_rho as R
sys.argv = _argv
MUT_INV = "--mut-inv" in sys.argv       # mutant: use the v-rule (un-conjugated) for Q1's a-vectors
MUT_CHILD = "--mut-child" in sys.argv   # mutant: Def. 9.3 slope offset +-(a - i a)/2 (un-conjugated)

def g(a, b=0): return (Fr(a), Fr(b))
def gm(x, y): return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])
def gadd(x, y): return (x[0] + y[0], x[1] + y[1])
I, MI, ONE, H = g(0, 1), g(0, -1), g(1), g(Fr(1, 2))
def add(*xs):
    r = (g(0), g(0))
    for x in xs: r = (gadd(r[0], x[0]), gadd(r[1], x[1]))
    return r
def sc(c, x): return (gm(c, x[0]), gm(c, x[1]))
def neg(x): return sc(g(-1), x)
def sub(x, y): return add(x, neg(y))
def ipow(c, s):
    r = ONE
    for _ in range(s): r = gm(r, c)
    return r
Z0 = (g(0), g(0))

def frame(mirror):
    v, a = {}, {}
    v[2, 1] = (ONE, g(0)); v[3, 2] = (g(0), ONE); v[1, 3] = neg(add(v[2, 1], v[3, 2]))
    a[2, 1] = (ONE, g(0)); a[3, 2] = (g(0), ONE); a[1, 3] = neg(add(a[2, 1], a[3, 2]))
    v[1, 2] = sc(I, v[2, 1]); a[1, 2] = sc(MI, a[2, 1])
    v[3, 1] = sc(MI, v[1, 3]); a[3, 1] = sc(I, a[1, 3])
    if mirror: v[2, 3] = sc(MI, v[3, 2]); a[2, 3] = sc(I, a[3, 2])
    else: v[2, 3] = sc(I, v[3, 2]); a[2, 3] = sc(MI, a[3, 2])
    v[1, 0] = sub(v[1, 3], sc(I, v[2, 1])); v[2, 0] = sub(v[2, 1], sc(I, v[3, 2])); v[3, 0] = sub(v[3, 2], sc(I, v[1, 3]))
    a[1, 0] = add(a[1, 3], sc(I, a[2, 1])); a[2, 0] = add(a[2, 1], sc(I, a[3, 2])); a[3, 0] = add(a[3, 2], sc(I, a[1, 3]))
    for i in (1, 2, 3): v[0, i] = sc(I, v[i, 0]); a[0, i] = sc(MI, a[i, 0])
    # Q1 = (C1; P1=C4, P2=C2, P3=C3)
    u = {"21": add(v[2, 1], sc(I, v[3, 2])), "32": v[3, 2], "13": sub(v[1, 3], sc(I, v[3, 2]))}
    if MUT_INV: w = {"21": add(a[2, 1], sc(I, a[3, 2])), "32": a[3, 2], "13": sub(a[1, 3], sc(I, a[3, 2]))}
    else: w = {"21": sub(a[2, 1], sc(I, a[3, 2])), "32": a[3, 2], "13": add(a[1, 3], sc(I, a[3, 2]))}
    def d93(x, y): return (sc(H, sub(x, sc(I, x))), sc(H, sub(y, sc(I, y)) if MUT_CHILD else add(y, sc(I, y))))
    T = {}
    for (i, j, k) in ((1, 2, 3), (2, 3, 1), (3, 1, 2)):
        p, s_ = d93(v[k, j], a[k, j]); T[i, 1] = (i, p, s_); T[i, -1] = (i, neg(p), neg(s_))
    Q1 = {}   # circle index -> (pos, slope) Def 9.3 offset inside a C1 tile
    for circ, key in ((4, "32"), (2, "13"), (3, "21")):
        p, s_ = d93(u[key], w[key]); Q1[circ, 1] = (circ, p, s_); Q1[circ, -1] = (circ, neg(p), neg(s_))
    # Q1's child vectors: P1=C4, P2=C2, P3=C3
    u0 = {4: sub(u["13"], sc(I, u["21"])), 2: sub(u["21"], sc(I, u["32"])), 3: sub(u["32"], sc(I, u["13"]))}
    if MUT_INV: w0 = {4: sub(w["13"], sc(I, w["21"])), 2: sub(w["21"], sc(I, w["32"])), 3: sub(w["32"], sc(I, w["13"]))}
    else: w0 = {4: add(w["13"], sc(I, w["21"])), 2: add(w["21"], sc(I, w["32"])), 3: add(w["32"], sc(I, w["13"]))}
    pc = {}
    for i in (1, 2, 3):
        for sg, ch in ((1, "+"), (-1, "-")): pc["T%d%s" % (i, ch)] = T[i, sg][:2]
    for (i, j, k) in ((1, 2, 3), (2, 3, 1), (3, 1, 2)):
        tp, tm = T[i, 1][1], T[i, -1][1]
        pc["R%d0" % i] = (i, add(tp, v[0, k])); pc["R%d1" % i] = (i, sub(tp, v[0, j]))
        pc["R%d2" % i] = (i, sub(tm, v[0, k])); pc["R%d3" % i] = (i, add(tm, v[0, j]))
    for circ in (4, 2, 3):
        for sg, ch in ((1, "+"), (-1, "-")):
            pc["Q%d%s" % (circ, ch)] = (circ, add(T[1, 1][1], Q1[circ, sg][1]))
            pc["S%d%s" % (circ, ch)] = (circ, add(T[1, -1][1], Q1[circ, sg][1]))
    # hierarchy slopes of level-1 / level-2 pieces of T0 (for the base)
    hs = {}
    for i in (1, 2, 3):
        for sg, ch in ((1, "+"), (-1, "-")): hs["T%d%s" % (i, ch)] = T[i, sg][2]
    for circ in (4, 2, 3):
        for sg, ch in ((1, "+"), (-1, "-")):
            hs["Q%d%s" % (circ, ch)] = add(T[1, 1][2], Q1[circ, sg][2]); hs["S%d%s" % (circ, ch)] = add(T[1, -1][2], Q1[circ, sg][2])
    return dict(v=v, a=a, T=T, Q1=Q1, u0=u0, w0=w0, pc=pc, hs=hs)

def solve2(c1, c2, rhs):
    """x c1 + y c2 = rhs over Q(i) (2 coordinates); returns (x, y) or None."""
    det = gadd(gm(c1[0], c2[1]), neg((gm(c1[1], c2[0]), g(0)))[0])
    det = (gm(c1[0], c2[1])[0] - gm(c1[1], c2[0])[0], gm(c1[0], c2[1])[1] - gm(c1[1], c2[0])[1])
    n = det[0] ** 2 + det[1] ** 2
    if n == 0: return None
    inv = (det[0] / n, -det[1] / n)
    x = gm(inv, (gm(rhs[0], c2[1])[0] - gm(rhs[1], c2[0])[0], gm(rhs[0], c2[1])[1] - gm(rhs[1], c2[0])[1]))
    y = gm(inv, (gm(c1[0], rhs[1])[0] - gm(c1[1], rhs[0])[0], gm(c1[0], rhs[1])[1] - gm(c1[1], rhs[0])[1]))
    return x, y

def inst(kind, s, wi, bi, wj=None, bj=None):
    """(pos, slope TWIN, slope NEG) offsets of Y, Z from X."""
    r, t, n = ipow(I, s), ipow(MI, s), ipow(I, s)
    if kind == "T4":
        return ((sc(r, wi), sc(t, bi), sc(n, bi)),
                (sc(gm(r, H), add(wi, sc(I, wi))), sc(gm(t, H), sub(bi, sc(I, bi))), sc(gm(n, H), sub(bi, sc(I, bi)))))
    return ((sc(gm(r, H), add(wi, sc(I, wi))), sc(gm(t, H), sub(bi, sc(I, bi))), sc(gm(n, H), sub(bi, sc(I, bi)))),
            (sc(gm(r, H), sub(wj, sc(I, wj))), sc(gm(t, H), add(bj, sc(I, bj))), sc(gm(n, H), add(bj, sc(I, bj)))))

def find_instance(mem, centre, par):
    """mem: 3 x (circle, pos, slope). par: circle -> (w, b). Return list of (kind, s, okTWIN, okNEG)."""
    out = []
    for X, Y, Zm in itertools.permutations(mem):
        if X[0] != centre: continue
        dY, dZ = sub(Y[1], X[1]), sub(Zm[1], X[1]); sY, sZ = sub(Y[2], X[2]), sub(Zm[2], X[2])
        for s in range(4):
            for ci, (wi, bi) in par.items():
                if Y[0] == centre and Zm[0] == ci:
                    (pY, tY, nY), (pZ, tZ, nZ) = inst("T4", s, wi, bi)
                    if dY == pY and dZ == pZ: out.append(("T4", s, sY == tY and sZ == tZ, sY == nY and sZ == nZ))
                for cj, (wj, bj) in par.items():
                    if cj != ci and Y[0] == ci and Zm[0] == cj:
                        (pY, tY, nY), (pZ, tZ, nZ) = inst("T5", s, wi, bi, wj, bj)
                        if dY == pY and dZ == pZ: out.append(("T5", s, sY == tY and sZ == tZ, sY == nY and sZ == nZ))
    return out

def mren(n):
    MS = {1: 1, 2: 3, 3: 2}; MT = (1, 0, 3, 2); k, i, rest = n[0], int(n[1]), n[2:]
    return k + str(MS[i]) + (rest if k in "TQS" else str(MT[int(rest)]))

def run(mirror):
    F = frame(mirror); v, a, T, Q1, pc = F["v"], F["a"], F["T"], F["Q1"], F["pc"]
    faces = [(f, tuple(mren(n) for n in src) if mirror else src) for f, src in R.FACES]
    tag = "mirror" if mirror else "annals"
    bad = 0; stat = {}
    # ---- BASE
    for f, src in faces:
        if not all("@0" in p for p in f.split()): continue
        mem = [(pc[n][0], pc[n][1], F["hs"][n]) for n in src]
        if mirror: centre, par = 3, {2: (v[2, 3], a[2, 3])}
        else: centre, par = 2, {3: (v[3, 2], a[3, 2])}
        res = find_instance(mem, centre, par)
        ok = len(res) >= 1 and all(r[2] for r in res)
        bad += not ok
        stat[("base", ok, "NEG holds" if any(r[3] for r in res) else "NEG fails")] = stat.get(("base", ok, "NEG holds" if any(r[3] for r in res) else "NEG fails"), 0) + 1
        print("BASE", tag, f, src, "->", res, "OK" if ok else "FAIL")
    # ---- STEP
    vi = {i: v[i, 0] for i in (1, 2, 3)}; ai = {i: a[i, 0] for i in (1, 2, 3)}
    def kids(t):
        c, p, s_ = t
        if c == 0: return [(T[k][0], add(p, T[k][1]), add(s_, T[k][2])) for k in T]
        if c == 1: return [(Q1[k][0], add(p, Q1[k][1]), add(s_, Q1[k][2])) for k in Q1]
        return []
    par1 = {c: (F["u0"][c], F["w0"][c]) for c in (4, 2, 3)}
    for s in range(4):
        types = [("T4", s, i, None) for i in (1, 2, 3)] + [("T5", s, i, j) for i in (1, 2, 3) for j in (1, 2, 3) if i != j]
        for kind, _, i, j in types:
            (pY, tY, _), (pZ, tZ, _) = inst(kind, s, vi[i], ai[i], vi.get(j), ai.get(j))
            if kind == "T4": tg = [(0, Z0, Z0), (0, pY, tY), (i, pZ, tZ)]
            else: tg = [(0, Z0, Z0), (i, pY, tY), (j, pZ, tZ)]
            matches = []
            for f, src in faces:
                mem = [pc[n] for n in src]
                for perm in itertools.permutations(range(3)):
                    opts = []
                    for mi, ti in zip(range(3), perm):
                        cm, om = mem[mi]; t = tg[ti]; o = []
                        if t[0] == cm: o.append(("=", sub(t[1], om), t))
                        for kd in kids(t):
                            if kd[0] == cm: o.append(("sub", sub(kd[1], om), kd))
                        opts.append(o)
                    for ch in itertools.product(*opts):
                        lam = ch[0][1]
                        if not all(c[1] == lam for c in ch): continue
                        xy = solve2(v[0, 1], v[0, 2], lam)
                        if xy is None or any(z[1] != 0 or z[0].denominator != 1 for z in xy): continue
                        newm = [c[2] for c in ch]      # successor actual members (circle, pos, slope)
                        res = find_instance(newm, 1, par1)
                        matches.append((f, "".join(c[0][0] for c in ch), res))
            needed = (kind == "T4" and s % 2 == 1) or (kind == "T5" and s % 2 == 0 and j == i % 3 + 1)
            if needed and len({m[0] for m in matches}) != 1: bad += 1; print("STEP", tag, (kind, s, i, j), "needed type without a unique face FAIL")
            if not matches: print("STEP", tag, (kind, s, i, j), "-> no symbolic match", "(needed!)" if needed else "(not needed)")
            for f, pat, res in matches:
                ok = len(res) >= 1 and all(r[2] for r in res)
                if not needed:
                    print("STEP", tag, (kind, s, i, j), "->", f, pat, res, "(not needed: info only)"); continue
                negok = any(r[3] for r in res)
                key = ("needed", kind, s % 2, "successor", res[0][0] if res else None, "s=%d" % res[0][1] if res else None, ok, "NEG holds" if negok else "NEG fails")
                stat[key] = stat.get(key, 0) + 1
                if not ok: bad += 1
                print("STEP", tag, (kind, s, i, j), "->", f, pat, res, "OK" if ok else "FAIL")
    for k in sorted(stat, key=str): print("#", tag, k, stat[k])
    return bad

if __name__ == "__main__":
    b = run(False) + run(True)
    print("RESULT", "PASS" if b == 0 else "FAIL (%d)" % b)
