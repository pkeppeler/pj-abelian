# tools/ystrict: generators for `YLeaves.lean` and `YFaith.lean`

Python only proposes certificates; Lean re-checks every identity and every sign. Needs `sympy`, `numpy`,
`python-flint`. Run from this directory (`REPO` = repository root, default `../../../..`):

1. `python3 extract_leaves.py`: runs `lines/L11/ystrict_proof.py` up to Part 3 (its log goes to `./ys_base.log`, the
   L11 log is not touched), picks the band-0 fans exactly as the script does, certifies S1 (`Z` vs `U_L`) and the four
   S3 relations, and records every polynomial that `bern2.Cert2.positive` accepted (`ys_leaves.pkl`).
2. `python3 gen_leaves.py`: writes `ys_leaves.lean` (the 19 `ys0_*` lemmas: reduced polynomial in Horner form,
   `bern 2 [bern N R0 s, bern N R1 s, bern N R2 s] w` identity, coefficient signs from `tau_mem`).
3. `python3 gen_faith_rq.py` (writes `faith_rq.pkl`: `orient(S(b), S(a), gLmb)` over `Q(t, r, q)`),
   `python3 gen_faith_coord.py` (writes `ys_coord.lean`: the child contact and scale as explicit fractions),
   `python3 gen_faith.py` (writes `ys_faith.lean`, the end-to-end chain for `ys0_S3_gLmb_P_0`).
   `c0.txt`, `c1.txt`: the band-0 top curve `q = -c0/c1` (`BOUND[1]` = curve `R4` of `ystrict_proof.py`).
   `mirror.py`: the sympy mirror of the Lean definitions (`hexY`, `contY`, children).

The files in `SandpileL8/` were assembled from these outputs with the header text added by hand.
