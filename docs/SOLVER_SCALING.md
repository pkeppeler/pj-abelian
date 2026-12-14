# Solver scaling: brief for a separate project chat

> **Superseded in part (2026-12-14).** Line L34 runs this project; its live record is `lines/L34/NOTES.md`. Changes
> since this brief: one identity at 471,000 ("Tier C") is dropped; the size table here ignores the 2^31 cell-index
> limit (L34's `qid34.c` widens indices to about W = 107,000); no GPU port; new sizes are accepted by an independent
> verifier (`lines/L34/VERIFIER_SPEC.md`) instead of a second identical run.

This is future goal 3 in the README ("How far the fast solver can go"). It is written to be pasted into a new chat
that will make the infrastructure decisions. Everything here comes from this repository; numbers marked
"extrapolated" are not measured.

## What the solver computes

The identity e of the abelian sandpile group on a W x H grid, sink at the boundary. The cap height c(W) is read off
it.

* e = Lap(U) for a unique integer potential U, zero on the sink. Start from Lap(U0) for any integer guess U0 <= U and
  topple legally (negative cells wait). By least action it ends exactly at e.
* A wrong guess cannot get through. The output is accepted only if it is stable, nonnegative and passes Dhar's
  burning test. A passing configuration is the identity whatever the guess. A bad guess costs time only.
* The guess comes from our continuum solution evaluated on every cell (line L14's continuum seed).
* The grid has a fourfold symmetry, so only a quarter is stored.
* Code: `lines/L14/` (seed builder and driver), `lines/L1/` (doubling seed, `qid` toppling core), `sandpile/core.py`.

## Measured performance (one CPU core)

| Grid | Time | Topplings | Peak memory |
|---|---|---|---|
| 4800 x 7200 | 10 min (doubling seed) | | |
| 7200 x 10800 | 21 min (doubling seed) | | |
| 28800 x 43200 | 2.4 h | 5.4e11 | |
| 33600 x 50400 | 4.7 h | 1.06e12 | 9.4 GB (seed builder alone 7.5 GB) |

* The 28800 and 33600 identities were each reproduced byte for byte from a clean copy.
* Remaining work grows like W^3 topplings. Memory grows like W^2, at about 16 to 22 bytes per stored quarter-grid
  cell at peak. Memory is the binding constraint today.
* Brute force (no seed) costs about W^4. It would take about 115 years at 33600 (extrapolated).

## Two properties that make scaling safe

* **Abelian property.** Topplings can happen in any order, including many at once, and the final configuration and
  per-cell toppling counts are the same. A parallel or GPU toppler is therefore exact, not an approximation. The
  output must be bit-identical for any thread count. That gives a free regression test against the stored
  identities.
* **Restart from anywhere.** Toppling any intermediate height field to stability gives the same answer. Checkpoint
  and restart need only the height field, which makes spot or preemptible instances safe to use.

## Rough sizes (extrapolated from the table, current memory layout)

| Width | Stored cells (quarter grid) | Memory | Single-core time |
|---|---|---|---|
| 47,000 | about 8e8 | about 13 to 18 GB | about 13 h |
| 67,200 | about 1.7e9 | about 27 to 37 GB | about 38 h |
| 134,400 | about 6.8e9 | about 110 to 150 GB | about 300 h |
| 471,000 | about 8.3e10 | about 1.3 to 1.8 TB | about 13,000 h |

H = 1.5 W here. c(W) alone needs only H of about 1.4 W.

## Why bother (scientific targets)

1. **Bigger verified identities.** These go to the README hero image and the cap-height data. They add little to the
   mathematics on their own.
2. **c(W) at many widths.** Each width is an independent job, so this is embarrassingly parallel.
3. **The one untested formula class for c(W).** Line L28 excluded nine classes of closed formula for c(W). The one it
   could not test is self-similarity under the fundamental unit eps = 470.917 of Q(tau) (`lines/L28/NOTES.md`,
   `lines/L28/CLASSES.md`, K7). A test compares c at a base width W with c at about 471 W.
   * Base widths near 100 put the partner near 47,000. That is 1.4 times our largest verified width and fits on one
     32 GB machine.
   * Base widths near 1,000 need partners near 471,000. That needs about 1.5 TB at the current memory layout, or a
     better layout.
   * Whether small base widths are a meaningful test is a mathematics question for the main project, not for the
     infrastructure chat.

## Engineering steps, cheapest first

1. Profile, then shrink the memory layout. At about 16 to 22 bytes per cell, a tighter layout is probably the
   cheapest factor of 2 in width. Check which arrays need int32.
2. A multithreaded exact toppler on CPU. Acceptance: bit-identical output against the stored 28800 and 33600
   identities.
3. Runs at 47,000 (the small-base unit test) and 67,200.
4. A GPU port, only if the cost per run justifies it. GPU memory (80 to 192 GB per card) caps the width unless the
   grid is tiled across cards.

## Decisions to make in the new chat

* **Who launches jobs.** You by hand, or Claude sessions holding a scoped cloud credential? The second needs an API
  key stored on a Claude environment, IAM limits (instance types, region), and a hard budget kill switch.
* **Provider.** AWS, GCP or Azure, against bare-metal rental of high-memory boxes and GPU clouds. Look up prices live:
  instance prices change often.
* **CPU high-memory or GPU.** CPU needs the least porting; GPU is faster per dollar only after a rewrite.
* **Spot or preemptible, with checkpointing.** Safe here because of the restart property above.
* **Budget.** A monthly cap, billing alerts, auto-shutdown on idle.
* **Account hygiene.** A separate personal account, MFA, no long-lived keys in any repository.
* **Data.** Big outputs go to object storage or release assets. The repository gets only compressed parts under 5 MB
  each, with SHA256SUMS and the run log (the 33600 identity is two parts, about 6 MB in all).
* **Reproducibility.** Pin the compiler and flags, record the instance type, and diff every new result against a
  stored identity before trusting a new machine.

## Rules from the main project

* A result counts only after the burning test passes and a second run reproduces it byte for byte.
* No personal details go to outside services.
* The main project's README claims change only after an independent rerun.
