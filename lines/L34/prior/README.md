# Exploratory checks on the c(W) word (L34, 2026-12-14)

**Everything here is exploratory and post hoc.** No test was pre-registered, the data (W = 1..3800) had already been
used by L28, and nothing here is a certificate. The purpose was to decide whether the self-similarity test of
L34 NOTES sec. 5 deserves compute. Written by a sub-agent of the L34 session; not refereed.

Data: `lines/L28/data/c_W.tsv`. u(W) = c(W) - c(W-1), k(W) = c(W) - floor(h(W+1)).

| file | content |
|---|---|
| `taskA_pisot.py`, `taskA_out.txt`, `pisot_candidates.tsv` | PARI: arithmetic of K = Q(tau); all 909 Pisot algebraic integers of O_K below 3000 with norm, conjugate modulus, factorisation |
| `taskA2_relations.py`, `taskA2_out.txt` | relations of those to tau, lambda, mu, eps |
| `taskBC.py`, `taskBC_out.txt` | factor complexity and repetition of u and k against nulls (Sturmian, polygon torus codings, Markov, Tribonacci, a substitution with inflation 2 tau + 1) |
| `dil.c`, `taskD_scan.py`, `taskD_analyse.py`, `taskD_peaks.py`, `taskD_out*.txt`, `taskD_peaks_out.txt` | dilation scan: does a block near s x n depend only on the local context at n? s from 1.2 to 700 |
| `task_extra.py`, `task_extra_out.txt` | the seven level-1 slots at stride eps |
| `common.py` | data loading and null words |

Rerun: `pip install numpy cypari2`; `python taskA_pisot.py`, `python taskBC.py` (both reproduce the saved outputs
byte for byte from this directory). The dilation scan needs `gcc -O3 -shared -fPIC -o dil.so dil.c` and writes
`scan_*.npz` files of about 3.5 MB each next to the scripts; those are not committed and the scan was not rerun from
this directory.

Summary and reading: L34 `NOTES.md` sec. 6.
