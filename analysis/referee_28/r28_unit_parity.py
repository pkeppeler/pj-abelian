"""R27 (referee_28 sec. 13): where does REPORT 9.6/9.7's unit rule (unit square with lower-left (a, b): a - b odd ->
the UPPER unit circle, (1, 1+2i) in period 0; a - b even -> the LOWER one, (1, 1)) hold?
Uses R27's own independent builder (r28_fdid_indep.py: forest + Def. 9.3), NOT the project code.
For every Diamond circle (both chains, periods -1..1, c <= K) and each of its four unit pieces:
  ABS   parity of a - b in the builder's absolute frame (tile placed by the forest);
  STAR  parity of a - b of the PREIMAGE square in C*'s sec. 4 frame (y = R x + t inverted, R = id or -90, as fixed
        by the labels in sec. 4), i.e. Annals' frame with T_k centred at (0, k).
Tabulated against the circle (upper / lower unit of the gap), the chain, and the parity of t1 + t2.
Usage: python3 -I r28_unit_parity.py K"""
import sys, os
from collections import Counter
K = sys.argv[1]
sys.argv = [sys.argv[0], K, "--periods", "-1,1"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r28_fdid_indep as M
quads = M.forest(int(K))
tiles = {}
def get(C):
    if C[0] == 1:
        tiles.setdefault(C, M.unit_tile(C)); return tiles[C]
    return tiles[C]
FD = [N for N, (nP, v, a) in quads.items() if sum(1 for P in nP if P[0] == 0) or sum(1 for P in nP if P[0] == 1) >= 2]
for N in sorted(FD, key=lambda C: C[0]):
    if any(P[0] > 1 and P not in tiles for P in quads[N][0]): continue
    tiles[N] = M.build(N, *quads[N], get)
tab = Counter(); star_ok = Counter()
for N in tiles:
    c, (w1, w2) = N
    if c <= 1 or w1 in (1, 2 * c - 1): continue                 # Diamonds only (Ford excluded geometrically)
    if sum(1 for P in quads[N][0] if P[0] == 1) < 2: continue
    yc = M.F(w2, c); n = int((yc - 1) // 2)
    if n not in (-1, 0, 1): continue
    upper = (1, (1, 2 * (n + 1))); lower = (1, (1, 2 * n))
    ks = [k for k in range(1, 100) if 2 * k * (k + 1) == c]; k = ks[0]
    right = M.F(w1, c) > 1
    Rinv = (lambda y: (-y[1], y[0])) if right else (lambda y: y)    # inverse of R = -90 is +90
    # translation t: R(T_k squares) + t = tile squares
    Rf = M.ROT["-90"] if right else M.ROT["id"]
    Rsq = {M.map_sq(Rf, s) for s in M.Tk_sq(k)}
    t = M.sub(min(tiles[N].sq), min(Rsq))
    for p in tiles[N].pieces:
        if p["deg"] or p["C"][0] != 1: continue
        (a, b), = p["sq"]
        abs_odd = (a - b) % 2
        y = M.sub((a, b), t)                                       # square of R(T_k), lower-left y
        # preimage square under R: corners of y's square mapped by R^-1, take min
        pts = [Rinv((y[0] + d0, y[1] + d1)) for d0 in (0, 1) for d1 in (0, 1)]
        xs = (min(q[0] for q in pts), min(q[1] for q in pts))
        star_odd = (xs[0] - xs[1]) % 2
        circ = "upper" if p["C"] == upper else ("lower" if p["C"] == lower else "other")
        if right: circ = {"upper": "lower", "lower": "upper"}.get(circ, circ)   # rho swaps the two units of the gap
        rule_star = (star_odd == 1) == (circ == "upper")
        rule_abs = (abs_odd == 1) == (circ == "upper")
        star_ok[rule_star] += 1
        tab[("right" if right else "left", "t1+t2 %s" % ("odd" if (t[0] + t[1]) % 2 else "even"),
             "ABS rule holds" if rule_abs else "ABS rule fails")] += 1
print("STAR (C*'s sec. 4 frame, circles pulled back by rho on the right chain): rule holds:", dict(star_ok))
for k_, v_ in sorted(tab.items()): print("ABS", k_, v_)
ok = star_ok.get(False, 0) == 0 and star_ok.get(True, 0) > 0
print("RESULT", "PASS" if ok else "FAIL")
