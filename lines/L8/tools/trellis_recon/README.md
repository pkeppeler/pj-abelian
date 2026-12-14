# Trellis reconcile checks (TRELLIS_CHECK.md sec. 6)

Run with the L23 directory as first argument (they import L23's `annals_96sym`, `annals_strings_sym`, `annals_odo`):

- `python3 -I o81sign.py ../../../L23` : Lemma 8.1 offsets in our symbolic basis vs Trellis's `BoundaryStringConcatenation` (item 1).
- `python3 -I witness.py ../../../L23` : Trellis's unit-string witness root (4,1+4i) (and (4,7+4i)) with our data (item 2).
- `python3 -I tocheck.py ../../../L23 1500` : our tile odometers vs Trellis `TileOdometer` clauses (centroid, line points, domain squares/slope), c <= 1500 (item 4).

Logs: `*.log`.
