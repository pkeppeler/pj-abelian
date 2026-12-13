# L21 running log (topological route: chains)

Branch `claude/line-L21-chains`. Brief: `docs/lines.md` sec. L21. Annals LaTeX fetched into a scratch directory
outside the repo (not committed).

## 2026-12-13

### P1 (single tiles, |X| = 2): settled, see `P1_single_tiles.md`
- Read the proof of Annals Lemma 7.3 (claims c.doubledecomp, c.applytop, c.isolatetwin; the "L^+ is a path"
  argument at the end of c.applytop's proof).
- Result: X ⊂ {x, ρx} for every single tile, so G5 (hence G1-G5) holds for every single-tile cluster.
  - General circles: [proved] from cited Annals inputs (c.doubledecomp, c.applytop, c.isolatetwin edge part,
    Lemma 7.3 T1).
  - Ford and diamond circles: [proved] via explicit shape lemmas (from Def. 7.1 + Props. p.fordlattice,
    p.diamondlattice [cited]), no use of c.isolatetwin.
- Finding: Annals' isolated-twin property in its full (vertex) form FAILS for every overlapping Ford tile (the
  diagonal square at each point of X lies in T_2^±). Annals does not claim it for Ford circles, so no error in Annals;
  but it means the corner part of c.isolatetwin cannot be used uniformly. The proof avoids it (Step 3 uses
  pinch-freeness of A = T_1^+ \ Q instead), and needs only the edge form (E).
- Certificates: `p1_check.py 1500` (gtiles) and `p1_check_ref8.py 1500` (referee-8 tiles), both PASS, 4024 circles.
