# Independent identity verifier: specification for a referee session

Status: draft by line L34 for review. The verifier is to be written by a session that has not read the solver sources.

## 1. Why this exists

From W of about 47,000 upward, an identity can only be recomputed by the same fast solver that produced it, so the
project's rule "a second run reproduces it byte for byte" stops being an independent check. The owner decided
(L34 NOTES sec. 1) to replace it, for new sizes, with a verifier that checks a certificate. The verifier is then the
whole trusted base for those results: the seed, the toppler and the hardware are untrusted.

Independence is the point. Do not read or reuse code from `lines/L1/`, `lines/L14/`, `lines/L34/qid34.c`, `solver/`
or `sandpile/`. Work from the statement in sec. 2. Where a choice of algorithm exists, prefer one that differs from
"topple with a stack" (sec. 4 suggests one).

## 2. The statement to certify

Grid G = {0..W-1} x {0..H-1}, W, H >= 1. Two cells are neighbours if they differ by 1 in exactly one coordinate.
A cell has 4 neighbour slots; slots outside G are the sink. For f: G -> Z put

    (Lap f)(p) = sum of f(q) over neighbours q of p inside G, minus 4 f(p).

A configuration e: G -> Z is *stable* if 0 <= e <= 3 everywhere. Let beta(p) = number of sink slots of p (0 in the
interior, 1 on an edge, 2 at a corner, more when W or H is 1 or 2).

**Theorem.** If e is stable, e is recurrent, and e = Lap V for some V: G -> Z, then e is the identity of the sandpile
group of G with this sink.

Reason: every class of Z^G modulo the image of Lap contains exactly one recurrent configuration, and the identity is
the recurrent configuration in the class of 0. State in your report which reference or Lean statement you rely on for
this (the repository's Lean development has the burning test and least-action statements; cite them, do not assume).

**Recurrence (Dhar).** e stable is recurrent iff the following burns every cell: start with all cells unburnt; a
cell p may burn when e(p) >= (number of unburnt neighbours of p inside G); repeat until no cell can burn. Equivalent
form: stabilising e + beta topples every cell exactly once.

## 3. Inputs and outputs

    verify W H V.int64 E

* `V.int64`: little-endian int64, row-major, Hq rows of Wq values, Wq = ceil(W/2), Hq = ceil(H/2). Entry (y, x) is
  V at cell (x, y). V on all of G is the extension V(x, y) = V(W-1-x, y) = V(x, H-1-y).
* `E`: the claimed identity on the same quarter, either raw uint8 (Hq x Wq, row-major) or the project's `.q.2bit.xz`
  format (read `sandpile/core.py` `save_2bit_xz` and `load` for the format only; reimplement the reader). e on all of
  G is the same symmetric extension.
* The files must have exactly the expected sizes. Anything else is a FAIL, not a warning.

Checks, all on the full-grid meaning of sec. 2:

1. 0 <= e <= 3 on every cell.
2. e(p) = (Lap V)(p) on every cell. You may check quarter cells only, but then your report must contain the short
   argument that the symmetric extension makes this sufficient, including the cells on a mirror axis for odd and
   for even W and H.
3. e is recurrent.

Output: one line with PASS or FAIL, the first failing check and cell if any, and the sha256 of both input files.
Exit status 0 only on PASS.

## 4. Engineering requirements

* Sizes up to 1e10 quarter cells: 64-bit indices and file offsets throughout.
* V is read as a stream with a bounded number of rows in memory. It must never be loaded whole.
* Memory for check 3 should be about 2 bytes per quarter cell or less; say what you achieved.
* No silent integer overflow: bound |V| and the sums in check 2, or use checked arithmetic.
* Single-threaded is fine. Check 2 is one pass. Check 3 is a breadth-first burn; using the "unburnt neighbour count"
  form of sec. 2 rather than toppling e + beta makes it a different algorithm from the solver's.
* Symmetric reduction of check 3 to the quarter is allowed, with the argument in the report. A plain full-grid
  implementation used to cross-check the quarter one on small sizes is expected.
* Language: your choice. One file if possible, no dependencies beyond a standard toolchain and xz.

## 5. Tests the report must include

Positive, small: for every W, H in 1..12 and a few larger sizes of each parity, compute the identity by your own
brute-force method, obtain V by your own exact method, and show PASS. Compare your identities with `solver/brute`
output as a cross-check (running that binary is allowed; reading its source is not needed).

Negative, each must FAIL at the stated check:

| vector | construction | must fail |
|---|---|---|
| N1 | e with one cell changed to another value in 0..3 | check 2 |
| N2 | V with one cell changed by 1 | check 2 |
| N3 | e' = 3 everywhere with the V of the true identity | check 2 (e' is stable and recurrent) |
| N4 | V' = V + 1 everywhere and e' = Lap V' = e - beta, on a size where e - beta >= 0 | check 3 (e' is stable and in the zero class, not recurrent) |
| N5 | as N4 on a size where e - beta has a negative cell | check 1 |
| N6 | truncated or over-long V or E file | size check |

Scale: produce (V, E) pairs yourself by running the solver as a black box (building and running it is allowed;
reading `qid34.c` is not):

    gcc -O3 -march=native -o $SCRATCH/qid34 lines/L34/qid34.c
    L14_SCRATCH=$SCRATCH python lines/L34/mkseed.py 4800 $SCRATCH/U0.int64     # about 5 minutes
    $SCRATCH/qid34 4800 7200 $SCRATCH/U0.int64 $SCRATCH/e.raw $SCRATCH/V.int64  # V = out.U, E = out.raw

Do this at 4800 x 7200 and 9600 x 14400 at least, and compare E with the stored identities in `lines/L14/data/`
where one exists (19200 x 28800 takes about 1.5 hours of solver time; optional). Report time and peak memory on each.
Keep all generated files outside the repository.

## 6. Deliverables

Under the referee's own directory: the verifier source, a test script, and a report listing every check run, the
proof obligations of sec. 3 item 2 and sec. 4, anything in this specification that was wrong or ambiguous, and any
case where the verifier and the solver disagreed.

## Addendum after referee RV1 (docs/referee_V1.md, commit cb471e2 on claude/referee-v1-verifier)

The referee delivered `lines/L34/verifier/verify.c` and found the following in this specification. The text above
is left as the referee read it; these corrections apply.

* **F1: the pair (V, E) does not determine H.** The same two quarter files pass as W x H and as W x (H-1) when H
  is even and the middle rows are a band of 2s (9600 x 14400 also passes as 9600 x 14399). Both are true
  identities. L34 re-checked the statement on a small grid: the brute-force identities of 64 x 96 and 64 x 95 have
  the same quarter. Consequence: every result record stores W and H next to the hashes, and a byte match against a
  stored identity is evidence for the pair (W, H or H-1), not for H alone. Width parity is caught by check 2.
* The burning test on the quarter needs multiplicities this text omits: a cell on an odd axis loses 2 when its
  inner neighbour burns, and a cell on an even seam counts its own mirror image as unburnt. Proof in the report,
  section 3.2.
* Section 2, remark on beta: beta > 2 occurs only when W or H is 1, not 2.
* N3 cannot be built on 1 x 2 and 2 x 1 (the identity is all 3). N4 exists on 58 of 164 tested sizes and not at
  4800 or 9600; the referee added N4b and N10, which fail check 3 at every size. N5 applies to raw uint8 only.
* Left open by this text and fixed by the referee: the size check for xz input (decoded length, zero padding bits,
  xz exit status), a bound on V (|V| <= 2^60 - 1 is enforced), and the order of the size check and check 1.
