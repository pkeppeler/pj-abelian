"""R21: R16's (S3) consequence "T3-T5 are kappa-invariant" (referee_17 sec. 2.1), checked as a statement about triples.
Given VEC (w21 = eps i conj v13, w32 = eps i conj v32, w13 = eps i conj v21; slots 2 <-> 3), the kappa-image of every
T3/T4/T5 instance of q (every parent / rotation pair, every rotation s) must be a T3/T4/T5 instance of r = conj q,
for SOME choice of centre among its T0-translates, some parent (pair) of r and some rotation s'. Exact, sympy.
Records which way it happens: T4 needs the centre SWAPPED to the other T0-translate; T5 maps (i, j) to (j', i'),
again a rotation pair of r's stored order (conjugation reverses the clockwise order). Mutant: drop the centre swap
(only the original centre allowed) -> T4 images must fail.
Usage: python3 r21_kappa_t45.py"""
import sys, itertools
import sympy as sp
a, b, c, d = sp.symbols("a b c d", real=True); I = sp.I
v21 = a + I * b; v32 = c + I * d; v13 = -v21 - v32
def z(e): return sp.expand(e) == 0
def vecs(x21, x32, x13):
    vi0 = {1: x13 - I * x21, 2: x21 - I * x32, 3: x32 - I * x13}
    return vi0
ROTP = {(1, 2), (2, 3), (3, 1)}
def instances(vi0):
    out = []
    for s in range(4):
        r = I ** s
        for i in (1, 2, 3):
            v = vi0[i]; hp = (v + I * v) / 2
            out.append(("T4", i, s, [(0, 0), (0, r * v), (i, r * hp)]))
            for j in (1, 2, 3):
                if j == i: continue
                out.append(("T3", (i, j), s, [(0, 0), (0, r * v), (0, -r * vi0[j])]))
                if (i, j) in ROTP:
                    vj = vi0[j]; out.append(("T5", (i, j), s, [(0, 0), (i, r * hp), (j, r * (vj - I * vj) / 2)]))
    return out
def is_instance(tri, inst, swap=True):
    cents = [m for m in tri if m[0] == 0] if swap else [tri[0]]
    for X in cents:
        rel = sorted([(m[0], sp.expand(m[1] - X[1])) for m in tri], key=lambda t: str(t))
        for kind, par, s, pat in inst:
            if sorted(p[0] for p in pat) != sorted(m[0] for m in rel): continue
            for perm in itertools.permutations(rel):
                if all(p[0] == m[0] and z(p[1] - m[1]) for p, m in zip(pat, perm)): return (kind, par, s)
    return None
ok = True; SW = {0: 0, 1: 1, 2: 3, 3: 2}
for eps in (1, -1):
    w = (eps * I * sp.conjugate(v13), eps * I * sp.conjugate(v32), eps * I * sp.conjugate(v21))
    iq, ir = instances(vecs(v21, v32, v13)), instances(vecs(*w))
    tally = {}; mut_fail = 0
    for kind, par, s, pat in iq:
        img = [(SW[m[0]], sp.conjugate(m[1])) for m in pat]
        h = is_instance(img, ir)
        key = (kind, h[0] if h else None,
               "centre swapped" if h and is_instance(img, ir, swap=False) is None else "same centre")
        if kind == "T5" and h: key += ("pair %s -> %s" % (par, h[1]),)
        tally[key] = tally.get(key, 0) + 1
        ok &= h is not None and h[0] == kind
        if kind == "T4" and is_instance(img, ir, swap=False) is None: mut_fail += 1
    for k in sorted(tally, key=str): print("eps=%+d" % eps, k, tally[k])
    print("eps=%+d mutant (no centre swap): T4 images that fail: %d of 12" % (eps, mut_fail))
    ok &= mut_fail > 0
print("# RESULT", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
