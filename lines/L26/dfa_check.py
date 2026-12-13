r"""L26: (DF-a), the corner-only Ford patterns of Lemma 9.6's S-part, checked as symbolic identities.

(DF-a) (L25 CHAINS.md sec. 0.3 / 2.5): when DIAG' makes a SPLIT S-step at a Ford piece D, it uses the relation of a
pair (k, P). Here k is a subtile of D, and P is D's S-partner (an S-placement of a parent circle). The pair may meet in a single
vertex only ("corner contact"). L23 10.13 and R14 sec. 10 proved the Ford identities for EDGE-contact pairs only.
This script covers the corner-contact ones:
  * it runs R14's independent engine analysis/referee_14/r14_96.py (Def. 7.1 tiles, v/a data, rel_L / rel_S and the
    symbolic setup for both line slots) on circles c <= K;
  * for every Ford circle with c > 4, every S-placement h of a non-line parent (C_i, rotation s), and every subtile k
    of the canonical tile that meets h in CORNER contact only, it records the pattern (line slot, "S", i, s, j, sign)
    in R14's FORDPAT format, with the numeric relation (REL / noREL) at every circle where it occurs;
  * every pattern is then checked as a sympy identity with R14's sym_check (generic symbols for the quadruple
    data; Lemma 5.1 (a)-(c) with the line in its slot), both line slots;
  * c = 4 (the two Ford circles (4, 1+4i), (4, 7+4i)) is a finite check: numeric relation of every corner pair.
Expected: the REL corner patterns are identities; the noREL ones are exactly L25's 4 "Ford corner configurations" per
circle ((DF-b), DF.md), which sym_check must reject.
Usage (from a checkout with analysis/referee_14): python3 -I dfa_check.py K
"""
import sys, os, io, contextlib
from collections import defaultdict, Counter
K = sys.argv[1] if len(sys.argv) > 1 else "300"
HERE = os.path.dirname(os.path.abspath(__file__))
ENG = os.path.join(HERE, "..", "..", "analysis", "referee_14", "r14_96.py")
sys.argv = ["r14_96.py", K]; G = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(open(ENG).read(), ENG, "exec"), G)
AQ, TILE, place, subs = G["AQ"], G["TILE"], G["place"], G["subs"]
add, mi, mmi, vi0, ai0 = G["add"], G["mi"], G["mmi"], G["vi0"], G["ai0"]
rel_L, rel_S, contact, kind, sym_check = G["rel_L"], G["rel_S"], G["contact"], G["kind"], G["sym_check"]

PAT = defaultdict(Counter)        # pattern -> Counter of REL / noREL
C4 = Counter()
for C0 in sorted(AQ, key=lambda C: C[0]):
    if C0 not in TILE: continue
    q = AQ[C0]
    if kind(q) != "ford": continue
    h0 = place(C0, TILE[C0][1], (0, 0)); S0 = subs(h0)
    V = vi0(*q[2]); Aa = ai0(*q[3])
    ls = [ii for ii, p in enumerate(q[1]) if p[0] == 0][0]
    for i in range(3):
        Ci = q[1][i]
        if Ci[0] < 1: continue
        sv = add(V[i], mi(V[i])); sa = add(Aa[i], mmi(Aa[i]))
        for s in range(4):
            h = place(Ci, add(h0["X"], sv), sa)
            for (k, lab) in S0:
                Vs = k["V"] & h["V"]
                if not Vs or contact(Vs) != "corner": continue
                ok = rel_L(h, k) or rel_S(h, k) or rel_S(k, h)
                if C0[0] == 4:
                    C4[(C0, ("S", i, s) + lab, "REL" if ok else "noREL", len(Vs))] += 1
                    continue
                PAT[(ls, "S", i, s) + lab]["REL" if ok else "noREL"] += 1
            sv = mi(sv); sa = mmi(sa)

print(f"=== Ford corner-contact S-patterns, circles 4 < c <= {K}: numeric relation and symbolic identity ===")
nrel = nnorel = bad = 0
for pat in sorted(PAT):
    cnt = PAT[pat]
    if len(cnt) != 1: print("  MIXED numeric relation across circles:", pat, dict(cnt)); bad += 1; continue
    numrel = next(iter(cnt))
    ident = sym_check(pat)
    agree = (numrel == "REL") == ident
    if numrel == "REL": nrel += 1
    else: nnorel += 1
    if not agree: bad += 1
    print(f"  line slot {pat[0]+1} {pat[1:]} x{sum(cnt.values())}: numeric {numrel}, symbolic {'IDENTITY' if ident else 'not an identity'}  {'ok' if agree else 'DISAGREE'}")
print(f"patterns: {len(PAT)}  (REL {nrel}, noREL {nnorel}); disagreements / mixed: {bad}")
circles = Counter(pat[0] for pat in PAT)
print("noREL patterns per line slot:", dict(Counter(p[0] for p in PAT if 'noREL' in PAT[p])))
print("\n=== c = 4 (finite check) ===")
for k_ in sorted(C4): print("  ", k_, C4[k_])
print("RESULT DF-a", "PASS" if bad == 0 else "FAIL")
