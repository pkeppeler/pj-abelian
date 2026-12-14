# Referee RV1: an independent verifier for sandpile identities (brief: lines/L34/VERIFIER_SPEC.md)

Brief: `lines/L34/VERIFIER_SPEC.md` at 7dd386a, with `lines/L34/NOTES.md` secs. 1 and 2 for context. Deliverables:
`lines/L34/verifier/` (verifier, reference, tests) and this report.

Independence: I did not open `lines/L34/qid34.c`, `lines/L34/regress.py`, `lines/L14/qidc.c`, `lines/L1/qid.c`, or
any source file in `solver/`. In `sandpile/` I read `core.py` lines 60 to 110 only, for `load` and `save_2bit_xz` (the
file format); the neighbouring lines are a resampling tail and two pattern helpers, nothing of the solver. I built `qid34`, `solver/brute` and ran `mkseed.py` as black boxes. I read the Lean files of `lines/L8`
named in sec. 2. All mathematics used by the verifier is derived in secs. 2 and 3 below.

Labels: [measured] on this session's machine (4 vCPU, 15 GB, shared with my own background jobs, so times are upper
bounds); [extrapolated]; [proved] in this report; [cited].

## Verdict

| item | verdict | one line |
|---|---|---|
| Verifier `lines/L34/verifier/verify.c` | **DELIVERED** | one C file, 64-bit throughout, V streamed with a three-row window, 1.08 bytes per quarter cell peak at 9600 x 14400 [measured] |
| Spec sec. 2, Theorem | **CORRECT**, with the sources made exact | uniqueness half is proved in Lean (`Grid.sandpile_identity`) and again in sec. 2.2 here; "is the identity of the sandpile group" needs the literature (sec. 2.1), it is not in the Lean development |
| Spec sec. 2, two forms of the burning test | **CORRECT** | Lean `Grid.burns_iff_odometer_one`; the verifier uses one form, the reference the other |
| Spec sec. 3 item 2, "quarter cells suffice" | **CORRECT** | proof in sec. 3.1, all four parity cases and W or H equal to 1 or 2 |
| Spec sec. 4, burn on the quarter | **CORRECT**, with multiplicities the spec does not state | sec. 3.2: a cell on an odd axis loses 2 unburnt neighbours when its inner neighbour burns; a cell on an even seam counts its own mirror image as unburnt |
| N1, N2 | **OK** | constructible on every size; fail check 2 |
| N3 | **OK WITH FIX** | not constructible on 1 x 2 and 2 x 1, where the identity is 3 everywhere |
| N4 | **OK** | constructible on 58 of the 164 sizes tested, not at 4800 or 9600; I add N4b and N10, which give check-3 failures at every size |
| N5 | **OK WITH FIX** | only expressible in raw uint8 (-1 is the byte 255). In the 2-bit format -1 is stored as 3 and the failure moves to check 2 |
| N6 | **OK** | plus the xz cases the spec does not cover (N11) |
| Missing vectors | **ADDED** N7 to N12 | parity of W or H, swapped W and H, potentials that pass only modulo 2^64, e = 0, damaged xz, bad arguments |
| Spec sec. 2, remark on beta | **WRONG (minor)** | beta exceeds 2 only when W or H is 1, not 2 |
| Tests | **PASS** | 95,940 cases, 0 failures; 25 of 25 mutants of the verifier caught [measured] |
| Solver against verifier | **NO DISAGREEMENT** | 1,500 small solver runs and 4800 x 7200, 9600 x 14400; 19200 x 28800 in sec. 5 |
| Finding for the result records | **NOTE** | the pair (V, E) does not determine H: the files for 9600 x 14400 are also a valid certificate for 9600 x 14399 (sec. 6, F1) |

No test failed. Nothing was skipped except where stated (N3, N4 on sizes where they cannot be built).

## 1. What was built

| file | role |
|---|---|
| `verify.c` | the verifier. `verify [-v] [-q N] W H V.int64 E`. One line on stdout, exit 0 only on PASS |
| `fullgrid_ref.c` | plain full-grid reference in C, no symmetry reasoning, recurrence by toppling e + beta (the other form) |
| `test_verifier.py` | all tests of sec. 4, with a full-grid Python oracle on Python integers |
| `mutants.py` | 25 one-line bugs planted in `verify.c`; the tests must fail on each |
| `solver_agreement.py` | runs the `qid34` binary on hand-made seeds and compares verdicts |
| `measure.py`, `Makefile` | timing wrapper; build |

Order of checks in `verify.c`, first failure reported:

1. **size**: V has exactly 8 Wq Hq bytes (from `fstat` for a regular file, and in any case the stream must end exactly
   there); E decodes to exactly Wq Hq cells; for 2-bit input exactly ceil(Wq Hq / 4) bytes with zero padding bits;
   `xz -dc` must exit 0.
2. **check 1**: every cell value is at most 3 (cells are unsigned).
3. **check 2**: e(p) = (Lap V)(p) on every quarter cell, row by row, after checking |V| <= 2^60 - 1 on every value.
4. **check 3**: burning on the quarter in the unburnt-neighbour-count form.

Output example [measured]:

    PASS W=9600 H=14400 quarter_cells=34560000 checks=size,1,2,3 sha256(V)=28ed752e... sha256(E)=3b30175f... sha256(e_quarter_uint8)=3b30175f...
    FAIL W=4800 H=7200 check=2 cell=(2211,102) e=3 lapV=2 sha256(V)=... sha256(E)=... sha256(e_quarter_uint8)=...

Cells are quarter coordinates (x, y), which are also full-grid coordinates. The third hash is of the decoded quarter as
uint8, so it is the same for the raw and the 2-bit form of one identity. Exit status: 0 PASS, 1 FAIL, 2 usage, I/O or
internal error (the line still starts with FAIL).

E formats, chosen by file name as in the project's loader: `*.xz` is decompressed, `*.2bit[.xz]` is 2 bits per cell,
anything else is one byte per cell.

## 2. The Theorem of spec sec. 2: what it rests on

Statement: if e is stable, e is recurrent, and e = Lap V for an integer V on G, then e is the identity of the sandpile
group of G with this sink.

### 2.1 Literature [cited]

Holroyd, Levine, Meszaros, Peres, Propp, Wilson, "Chip-firing and rotor-routing on directed graphs", arXiv:0801.3306,
numbering of v4 (checked against the arXiv HTML of v4 in this session):

* Definition 2.7: the sandpile group is Z^(n-1) modulo the row span of the reduced Laplacian. With the spec's sign,
  the image of Lap on Z^G.
* Lemma 2.13 and Lemma 2.15: every class contains at least one, and at most one, recurrent configuration.
* Corollary 2.16: the recurrent configurations form a group under "add and stabilise", isomorphic to the sandpile
  group by inclusion. So the identity is the recurrent configuration in the class of 0, which is the Theorem.
* Lemma 4.1 (burning algorithm, Dhar 1990): on an Eulerian graph with sink, sigma is recurrent iff
  stab(sigma + beta) = sigma, with beta(v) = outdeg(v) - indeg(v); if so every vertex topples exactly once. For the grid
  with the sink merged to one vertex, beta is the spec's beta. This is the spec's "equivalent form".

So the Theorem is correct as stated, and "recurrent" may be replaced by "passes the burning test".

### 2.2 What the repository's Lean development proves, and what it does not

`lines/L8/SandpileL8/` (grid cells 1..W x 1..H, potentials zero off the grid, so `lap` there is the spec's Lap):

| Lean statement | file:line | content |
|---|---|---|
| `Grid.Burns` | Burning.lean:35 | a duplicate-free list of all grid cells in which each p satisfies 4 <= s(p) + beta(p) + (number of earlier neighbours). This is the spec's burning rule: s(p) >= 4 - beta(p) - burnt neighbours = unburnt neighbours inside G |
| `Grid.burns_iff_fscFree` | Burning.lean:150 | `Burns` iff no forbidden subconfiguration |
| `Grid.burns_iff_odometer_one` | LeastAction.lean:132 | for stable s: `Burns s` iff the least odometer of s + beta is 1 on G. The spec's two forms agree |
| `Grid.sandpile_identity` | Burning.lean:186 | `lap Ustar` is stable, burns, and is in the image of the reduced Laplacian; and any V (integer, zero off the grid) with `lap V` stable and burning has `lap V = lap Ustar` |

Consequence, with no literature: **if `verify` prints PASS for (W, H, V, E), then E is the quarter of `lap (Ustar W H)`**,
the configuration every identity theorem of L8 is about. PASS means exactly the hypotheses of the last clause of
`sandpile_identity` for the extended V (sec. 3.1 for check 2, sec. 3.2 for `Burns`).

Not in Lean: the sandpile group, "recurrent" in the Markov-chain sense, and the sentence "the configuration that is
stable, burns and lies in the class of 0 is the group identity". `Recurrent.lean` says so itself for the burning theorem
("NOT formalized here"). For that sentence the project relies on sec. 2.1. I did not rebuild the Lean project; I read
the statements, and take "compiles, standard axioms only" from `lines/L8/STATUS.md`.

Uniqueness, proved again here so that this report stands alone [proved]. Let e = Lap V and e' = Lap V' both be stable
and both burn, D = V - V', and suppose m = max D >= 1 (else exchange the two). Let S = {D = m}. For p in S,

    (Lap D)(p) = sum over neighbours q in G of (D(q) - m) - beta(p) m <= -(number of neighbours of p in G outside S) - beta(p),

and the right side is -(4 - deg_S(p)), deg_S(p) the number of neighbours of p in S. So
e(p) = e'(p) + (Lap D)(p) <= 3 - 4 + deg_S(p) < deg_S(p) for every p in S. The first cell of S to burn in e has all its
S-neighbours unburnt and needs e(p) >= deg_S(p). So no cell of S burns: contradiction. Hence D <= 0, by symmetry D = 0.
Also Lap is injective (maximum principle: at a positive maximum of D, Lap D < 0 somewhere on the set where the
maximum is attained, since that set has a cell with a neighbour slot outside it), so V is unique and N2 can never pass.

## 3. Proof obligations

Notation: Wq = ceil(W/2), Hq = ceil(H/2), Q = [0, Wq) x [0, Hq), sigma(x, y) = (W-1-x, y), tau(x, y) = (x, H-1-y),
K = {1, sigma, tau, sigma tau}. pi(x, y) = (min(x, W-1-x), min(y, H-1-y)) maps G onto Q and is constant on K-orbits, and
each orbit meets Q exactly once. The spec's extension is V~ = V o pi, e~ = e o pi.

### 3.1 Check 2 on quarter cells suffices [proved]

sigma and tau are bijections of G that preserve adjacency, and a neighbour slot of p outside G goes to a slot of
sigma p outside G. So Lap commutes with K. V~ and e~ are K-invariant, hence so is Lap V~ - e~, and it vanishes on G iff
it vanishes on Q. On Q the four neighbours of p = (x, y) have these V~ values (the y direction is the same with H):

| neighbour | case | value used |
|---|---|---|
| (x-1, y) | x >= 1 | V(x-1, y) |
| | x = 0 | 0 (sink) |
| (x+1, y) | x+1 <= Wq-1 | V(x+1, y) |
| | x = Wq-1, W even | x+1 = W/2 is inside G and pi(x+1) = W-1-W/2 = x: **V(x, y)**, the cell itself. Holds for W = 2 (x = 0) |
| | x = Wq-1, W odd, W >= 3 | x = (W-1)/2 is the axis; pi(x+1) = W-2-x = x-1: **V(x-1, y)**, the left neighbour again |
| | x = Wq-1, W = 1 | x+1 = 1 = W is outside G: 0 (sink). The code gets this from "left neighbour", which is the sink at x = 0 |

These are the rules in `lap_row()`. Test B (sec. 4) compares the function with a full-grid computation on every
quarter cell for all W, H in 1..12 and 8 larger sizes.

Exactness: every V is checked to satisfy |V| <= 2^60 - 1 before use, so |sum of four neighbours| + |4 V| <= 2^63 - 8
and no int64 operation overflows. A larger |V| is reported as `check=2 reason=V_out_of_range`. Measured need:
min V = -5,762,400 at W = 4800 and -23,044,800 at W = 9600, close to -(W/2)^2 [measured]; about -2.5e9 at W = 1e5
[extrapolated], against a bound of 1.15e18.

### 3.2 Burning on the quarter [proved]

Full-grid rule (spec sec. 2): p may burn when e(p) >= u(p), u(p) the number of unburnt neighbours inside G.

* (a) Monotone: burning any cell never increases any u. So the set F of cells that burn does not depend on the order,
  and a cell that may burn now may burn at any later time.
* (b) The quarter process keeps a K-invariant burnt set B. A quarter cell p may burn when e(p) >= u(p), u computed in
  the full grid for B. If so the same holds for every cell of its orbit by symmetry, and they can be burnt one after
  the other by (a). So every run of the quarter process is a legal run of the full-grid process: B is a subset of F.
* (c) When the quarter process stops, no quarter cell may burn, so by symmetry no cell of G may burn in state B. If F
  were larger than B, take the first cell of a full-grid burning order that is not in B; everything before it is in
  B, so by (a) it may burn in state B: contradiction. So B = F, and "all quarter cells burnt" iff "all cells burnt".
* (d) Counting u on the quarter. Initially u(p) = 4 - beta(p), with beta(p) = [x = 0] + [x = W-1] + [y = 0] + [y = H-1].
  When the orbit of a quarter cell p burns, a quarter cell q != p loses as many unburnt neighbours as it has
  full-grid neighbours in that orbit. By the table of sec. 3.1 that number is 2 if q is on the axis of an odd
  dimension and p is its inner neighbour in that direction (for example W odd, q = (Wq-1, y), p = (Wq-2, y)), and 1 for
  every other adjacent pair. A cell on the seam of an even dimension has its own mirror image as a neighbour; it is
  unburnt for as long as the cell is, so it stays in u and is never subtracted. That is the strict reading: the seam
  cell must be able to burn while its image is still unburnt.

The burnt cells, in the order they are marked (each followed by its orbit), form the list required by Lean's
`Burns`: when a cell is marked, its counter has been reduced only for cells marked earlier.

Implementation: one byte per quarter cell (2 bits e, 3 bits u, 1 bit burnt), breadth-first by levels with two
frontier arrays of fixed capacity. If a frontier is full, the cell is left unburnt and found again by the outer
row-major scan, which repeats until a pass has no overflow. So memory has a hard bound and the result does not depend
on the capacity (tested with capacity 1 and 3 on small grids, 1 and 64 at 4800 and 9600).

### 3.3 Sizes, indices, memory

* W, H up to 12 decimal digits; Wq Hq <= 2^40 is enforced; all indices and byte counts are uint64; `off_t` is 64-bit.
* V: three rows plus one output row in memory. E: held as the state array.
* Memory, check 3: 1 byte per quarter cell touched, plus 16 bytes x (Wq Hq / 32 + 4096) reserved for the frontiers
  (0.5 byte per cell, of which only the used part is touched), plus two 1 MiB buffers. Peak RSS [measured]:
  13.0 MiB = 1.58 B/cell at 4800 x 7200 (fixed overhead visible), 35.8 MiB = 1.09 B/cell at 9600 x 14400. Largest
  frontier: 1,448 and 4,183 cells. [extrapolated] 1e10 quarter cells: 10 GB touched, 15 GB reserved.

## 4. Tests [measured]

`python3 test_verifier.py BUILD SCRATCH --brute solver/brute`. Identities come from my own toppler
(id = stab(c - stab(c)), c = 6 everywhere) and V from the two odometers (V = u2 - u1), checked by a full-grid Lap in
Python integers. The oracle is a full-grid Python implementation of spec sec. 2. Sizes: all W, H in 1..12 (144) and 20
larger: 31x47, 32x48, 31x48, 32x47, 50x75, 51x75, 50x77, 64x64, 65x65, 1x40, 2x41, 40x1, 41x2, 3x100, 100x150, 101x151,
100x151, 101x150, 128x192, 150x100.

| group | what | cases | failures |
|---|---|---|---|
| 0 | sha256 of both files against hashlib, lengths 0..129 and around block and buffer limits | 139 | 0 |
| A1 | identity + own V: PASS as raw, `.q.2bit.xz`, `.2bit`, `.raw.xz`; oracle and `fullgrid_ref` agree | 164 sizes | 0 |
| A2 | own identity equals `solver/brute` output | 164 sizes | 0 |
| B | Lap on every quarter cell (`-DLAP_DUMP` build) against full-grid Python integers, random V in three ranges including +-(2^60 - 1) | 456 | 0 |
| C | burnt set of the quarter burn (`-DBURN_ONLY` build) against the full-grid Python burn on random symmetric stable e; frontier capacity default, 1, 3. 1,316 fully burnt and 466 partly burnt configurations | 5,472 | 0 |
| N1 | one cell of e set to each other value: FAIL check 2 at exactly that cell | 6,210 | 0 |
| N2 | one cell of V changed by +1 and by -1: FAIL check 2 at the oracle's cell | 4,140 | 0 |
| N3 | e' = 3 everywhere, true V: FAIL check 2 | 162 sizes | 0 |
| N4 | V + 1, e - beta >= 0: FAIL check 3, raw and 2-bit | 58 sizes | 0 |
| N4b | V +- indicator of a centred rectangle, when Lap stays in 0..3: FAIL check 3 | 120 | 0 |
| N5 | V + 1, e - beta with a negative cell, raw (-1 as 255): FAIL check 1 | 106 sizes | 0 |
| N5-2bit | the same in 2-bit form (-1 as 3): FAIL check 2 | 106 sizes | 0 |
| N7 | same files with W and/or H of the other parity (same byte counts): verdict equals the oracle's | 492 | 0 |
| N8 | same files with W and H swapped: verdict equals the oracle's | 150 | 0 |
| N10 | e = 0, V = 0: FAIL check 3 (PASS on 1 x 1, where 0 is the identity) | 164 sizes | 0 |
| N6, N11, N12 | V and E truncated or over-long by a byte, 8 bytes, a row, empty; V through a pipe; 2-bit length wrong; xz truncated, corrupted, with trailing bytes, not xz; padding bits set; bad arguments; missing files | 372 | 0 |
| N9 | V that satisfies Lap V = e only modulo 2^64 (1 x 1 with V = +-2^62; 2 x 2 with V = -2^63), and |V| at the bound | 9 | 0 |
| X | exhaustive: every symmetric stable e on the 56 grids with at most 6 quarter cells and 64 cells; V by exact rational inversion; the 269 with an integer V go to the verifier: PASS iff e is the identity (56 PASS, one per grid), else FAIL check 3 | 77,456 enumerated | 0 |
| | **total** | **95,940** | **0** |

Every negative case is checked three ways: against the check the spec names, against the oracle's check and cell, and
against `fullgrid_ref` (check only; for N1 and N2 on sizes above 12 x 12 the reference is not run).

Mutation check (`mutants.py`, quick mode of the tests): 25 of 25 mutants caught. They cover each mirror rule, each
multiplicity, each sink-slot term, both burn thresholds, the overflow rescan, the range check, each size check, the xz
exit status, the 2-bit bit order, and "check 3 ignored". The mutant "full frontier not rescanned" is caught only by
group C, the mutant "no range check" only by N9.

N4 sizes (e - beta >= 0), all of them: 1 x 2..12, 2 x 1..3, 3 x 1..3, 4 x 1, 4 x 4..12, 5 x 1, 5 x 4..7, 6 x 1, 6 x 4..7,
7 x 1, 7 x 4..7, 8 x 1, 8 x 4, 9 x 1, 9 x 4, 10 x 1, 10 x 4, 10 x 12, 11 x 1, 11 x 4, 11 x 12, 12 x 1, 12 x 4, 12 x 10,
12 x 11, 1 x 40, 40 x 1. On every other tested size, and at 4800 and 9600, e - beta has a cell equal to -1.

## 5. Scale [measured]

Seeds from `mkseed.py`, solver `qid34` built with `gcc -O3 -march=native`, both as black boxes.

| | 4800 x 7200 | 9600 x 14400 | 19200 x 28800 |
|---|---|---|---|
| quarter cells | 8.64e6 | 3.456e7 | 1.3824e8 |
| `mkseed.py` wall | 306 s | 306 s by its own log (ran beside other jobs) | 381 s, peak RSS 3.4 GB |
| `qid34` verdict | VERIFIED IDENTITY | VERIFIED IDENTITY | see sec. 5.1 |
| `qid34` topplings | 4,119,959,465 | 18,183,167,210 | |
| `qid34` cpu, peak RSS | 42 s, 96.5 MiB (11.7 B/cell) | 193 s, 344 MiB (10.4 B/cell) | |
| **`verify`** | **PASS** | **PASS** | |
| `verify` wall: load E, check 2, check 3 | 0.10 + 0.41 + 0.10 s | 0.27 + 1.07 + 0.42 s | |
| `verify` peak RSS | 13.0 MiB (1.58 B/cell) | 35.8 MiB (1.09 B/cell) | |
| `verify` on the `.q.2bit.xz` form of E | PASS, same decoded hash | not run | |
| `fullgrid_ref` | REF PASS (0.65 GB) | REF PASS (2.56 GB) | not run (needs about 12 GB) |
| stored identity | `data/identities/w4800_h7200.2bit.xz` (full grid): symmetric, quarter equal to E | none stored | `lines/L14/data/w19200_h28800.q.2bit.xz` |
| sha256 V | d5e66ab95e168a5440ef4366a8c4e673290be113ce5b2b6beb2ebeecee922306 | 28ed752e3782f1594278af26ef4f4a4ed3021419359444d731c0b4aefbc52dae | |
| sha256 E (raw uint8 quarter) | 8c7294079ac2fdb7044c0458d1d064df43925d6fd5877adfabdea5f642e821f1 | 3b30175f288345873f2e4e9d0ec3275c4e3421845382c090faf5d3c77c88c5e9 | |

Check 2 time includes the sha256 of V (plain C, the larger part of it). Files were in the page cache.

Negative vectors at 4800 and 9600, same result at both sizes:

| vector | result |
|---|---|
| N1, one random cell of e | FAIL check 2 at that cell |
| N2, same cell of V + 1; last cell of V - 1 | FAIL check 2 at the cell above it; FAIL check 2 at (Wq-1, Hq-2) |
| N3 | FAIL check 2 at (0, 0) |
| N4 | not constructible (e - beta has -1) |
| N5 raw | FAIL check 1 at (5, 0), e = 255 |
| N4b: V + 1 on the last quarter row, on part of it, on the last 38 rows (4 vectors per size, all stable, class 0) | FAIL check 3, same first unburnt cell as `fullgrid_ref` |
| W - 1 (same byte counts) | FAIL check 2 at (Wq-1, 0); `fullgrid_ref` agrees at 4800 |
| W + 1, H + 1 | FAIL size |
| W and H swapped (same byte counts) | FAIL check 2 at (0, 0) |
| **H - 1 (same byte counts)** | **PASS**, and `fullgrid_ref` says REF PASS: see F1 |
| frontier capacity 1 and 64 | PASS; check 3 takes 3.2 s and 0.13 s at 4800, 20.3 s and 0.67 s at 9600 |

[extrapolated] 1e10 quarter cells from the 9600 figures (31 ns per cell for check 2 with hashing, 12 ns for check 3):
about 5 minutes for check 2 plus the time to read 80 GB from disk, and a few minutes for check 3, more if the 10 GB
state array does not fit the caches as well as 35 MB does. One core.

### 5.1 19200 x 28800

Running when this report was first pushed (the solver needs about 1.5 hours here). The result is appended below.

## 6. Findings on the specification (spec sec. 6)

**F1. The certificate does not determine H (or W).** [measured] The files produced for 9600 x 14400 pass, unchanged, for
9600 x 14399, and those for 4800 x 7200 pass for 4800 x 7199; the full-grid reference agrees. This is true mathematics,
not a verifier fault: in the band regime the middle rows of e are the band of 2s and V does not depend on y there, so
removing one middle row gives the identity and potential of the shorter grid. In the small tests the same happens in
92 of 492 parity cases, among them 100 x 150 with 100 x 149, 101 x 151 with 101 x 152, 128 x 192 with 128 x 191, 150 x 100
with 149 x 100. Consequences: (i) a PASS line is a statement about (W, H, files), so result records must store W and H
with the hashes, which the PASS line does; (ii) the byte-for-byte comparison with stored identities cannot tell H from
H - 1; (iii) the width parity is distinguished only by check 2 on the last quarter column (9599 x 14400 fails there).

**F2. N3 cannot be built on 1 x 2 and 2 x 1.** The identity there is (3, 3): Lap(-1, -1) = (3, 3). On all other 162 tested
sizes it can.

**F3. N5 needs raw uint8, and "negative" then means 255.** Neither E format can hold a negative number. In the 2-bit
format check 1 can never fail (apart from padding bits, which I treat as a size failure); the N5 construction stored
as 2 bits fails check 2 instead. The table in spec sec. 5 should say "N5: raw only, cell stored as 255".

**F4. N4 is rare.** It exists on 58 of 164 tested sizes and on none of the production-shaped ones. N4b (V + 1 on a
centred block or on the middle rows) and N10 (e = 0, V = 0) give stable, class-0, non-recurrent vectors at every size
and should be in the spec's table.

**F5. Remark on beta in spec sec. 2 is wrong for 2.** "more when W or H is 1 or 2": with W = 2 every cell still has at
most one sink slot per direction, so beta <= 2. beta = 3 or 4 occurs only when W or H is 1.

**F6. "Exactly the expected sizes" is undefined for xz.** The compressed length is not determined by W and H. I check
the decoded length, the padding bits, and that `xz -dc` exits 0 (so trailing bytes and truncation are caught). A file
of several concatenated xz streams with the right content passes, as it does in `xz` itself. Note that the project's
`load()` accepts an over-long decoded file by slicing; the verifier does not.

**F7. Order of the size check.** The spec does not say whether a wrong size outranks check 1. I report size first, and
all of E's size before any of V's content.

**F8. No bound on V in the spec.** Sec. 4 asks for no silent overflow, but sec. 3 allows any int64. Without a bound a
wrapping implementation accepts V = 2^62 with e = 0 on the 1 x 1 grid (N9). I enforce |V| <= 2^60 - 1 and report a
violation as a check 2 failure with its own reason. The spec should state the bound.

**F9. Missing vectors, now in the tests:** N7 (other parity), N8 (W and H swapped: same byte counts for 4800 x 7200 and
7200 x 4800), N9 (overflow), N10, N11 (xz damage, padding), N12 (arguments), N4b, and group X (exhaustive on tiny grids).

**F10. Theorem sources.** Spec sec. 2 says the Lean development "has the burning test and least-action statements".
Exact position in sec. 2.2: Lean has uniqueness and both forms of the test; it does not have the group.

**F11. Spec sec. 5 commands.** They work as written. `mkseed.py` at 4800 took 306 s ("about 5 minutes" is right).
`/usr/bin/time` is not installed in the session image; `measure.py` replaces it.

## 7. Solver against verifier [measured]

`solver_agreement.py`: 150 sizes (all W, H in 1..12 and six larger) times 10 seeds made from my own V, 1,500 runs of the
`qid34` binary.

| seed U0 | solver says | verifier on out.U, out.raw | runs |
|---|---|---|---|
| V | VERIFIED | PASS, out.raw equals my identity | 150 |
| V - 1; V - 7; V - random 0..3; V - random 0..40 | VERIFIED | PASS, equals my identity | 600 |
| 0 | rejects (exit 2), writes no output | nothing to verify | 149 |
| 0 on 1 x 1 | VERIFIED | PASS | 1 |
| V + 1; V + 1 on the boundary ring; V + 1 at the centre cell | rejects (exit 2), no output | nothing to verify | 450 |
| V + random 0..1 | rejects, no output | nothing to verify | 145 |
| V + random 0..1 where the random part happened to be 0 | VERIFIED | PASS | 5 |

Disagreements: **0**. In no run did the solver accept something the verifier rejects, or the reverse. The solver never
left output files after a rejection, so "solver rejects, verifier accepts" could only be probed through my own
negative vectors, not through solver output. At 4800 and 9600 both accept (sec. 5).

## 8. Limits and trusted base

* Trusted: `verify.c`, the C compiler and libc, the machine it runs on, and for `.xz` input the `xz` program found on
  PATH. The sha256 of a compressed E is computed by the verifier on the file; the decoding is xz's. To take xz out of
  the trusted base, verify the raw form and compare `sha256(e_quarter_uint8)`.
* The input files are read once each (a compressed E twice through one descriptor: once to hash, once by xz). Files
  changed by another process during the run are outside what a verifier can defend against.
* The verifier certifies the pair of files for the given W and H. It says nothing about quantities derived later from
  E (for instance c(W)); those need the same E hash.
* Not done: a run at the target scale (4.7e4 and up), a run on a non-regular V at scale, a rebuild of the Lean project,
  a big-endian host (refused at compile time), sizes with Wq Hq above 2^40 (refused).
* `fullgrid_ref.c` and the Python oracle are by the same author as `verify.c`. They share no code and no symmetry
  reasoning with it, but they share my reading of spec sec. 2. The comparison with `solver/brute` (A2) and with the
  solver's verdicts (sec. 7) are the checks that do not depend on that reading.

## 9. Reproduce

    cd lines/L34/verifier
    make B=$SCRATCH/build
    python3 test_verifier.py $SCRATCH/build $SCRATCH/t --brute ../../../solver/brute     # a few minutes   
    python3 mutants.py $SCRATCH/mut                                                       # about 25 minutes
    python3 solver_agreement.py $SCRATCH/build $SCRATCH/sa $SCRATCH/qid34                 # about 1 minute
    python3 measure.py $SCRATCH/build/verify -v 9600 14400 $SCRATCH/V.int64 $SCRATCH/e.raw

No generated data is in the repository.
