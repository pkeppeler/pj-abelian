"""Referee 19: mutants of my own r19_diamond97 checks S4 (Lemma 4.5 families) and N1 (union); each must fail.
Usage: python3 r19_diamond97_selftest.py"""
src = open('r19_diamond97.py').read()
def load(old, new, tag):
    m = src.replace(old, new); assert m != src, tag
    ns = {}; exec(compile(m.replace('if __name__ == "__main__":', 'if False:'), tag, 'exec'), ns); return ns
ns = load("2: ((k + 1, k), (k, 1), k * (k + 1) / 2), 3:", "2: ((k + 1, k), (k, 1), k * (k + 1) / 2 + 1), 3:", "m1")
print("S4 mutant (G2 constant +1): families identity holds ->", ns['lemma45_families'](), "(expected False)")
ns = load("else: fam = {(j, j) for j in range(1, kk + 1)} | {(j + 1, j) for j in range(0, kk)}", "else: fam = {(j, j) for j in range(1, kk + 1)}", "m2")
print("S4 mutant (G3 family (j+1,j) dropped): overlap-set mismatches k<=12 ->", ns['lemma45_sets'](12), "(expected > 0)")
ns = load("elif gi == 2: fam = {(-j, j) for j in range(1, kk + 1)}", "elif gi == 2: fam = {(-j, j) for j in range(1, kk)}", "m3")
print("S4 mutant (Annals' printed range j = 1..k-1 for (-j,j), l.780): overlap-set mismatches k<=12 ->", ns['lemma45_sets'](12), "(expected 12)")
ns = load('"u1": {(k - 1, k)}, "u2": {(-k, k - 1)}, "u3": {(k - 1, k - 1)}, "u4": {(-k, k)}}\n        own',
          '"u1": {(k, k)}, "u2": {(-k, k - 1)}, "u3": {(k - 1, k - 1)}, "u4": {(-k, k)}}\n        own', "m4")
ns['n1'](12); print("N1 mutant (unit (k-1,k) -> (k,k)): result ->", ns['results'][-1], "(expected False; the FAIL line above is this mutant)")
