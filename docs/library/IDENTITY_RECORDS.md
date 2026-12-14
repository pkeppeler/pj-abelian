# IDENTITY_RECORDS: size records, prior methods, complexity

Librarian note, 2026-12-14. Every fact below was checked against the linked source and is marked **verified** (read in the source itself) or **not found** / **not verified**. No PDFs or full texts are committed. Search used WebSearch (extended mode) plus direct reads of the primary pages and PDFs.

Bottom line, up front:
- **Size.** The largest square-grid identity I could find anywhere is **16384 × 16384 (2.7e8 cells)**, from a blog post dated 2026-03-08. Our 28800 × 43200 (1.24e9 cells) and 33600 × 50400 (1.69e9 cells) are about 4.6× and 6.3× more cells. I found nothing larger.
- **Method: largely published, though not in a peer-reviewed venue.** The same blog post computes the n × n identity by:
  1. upscaling the n/2 identity;
  2. solving the discrete Poisson equation by multigrid to get a real odometer, then rounding it, which lands exactly on the zero class (ΔL t);
  3. iterated burning until stab(s + B) = s, which certifies recurrence.

  That is our "half-size identity via Poisson" seed, with burning as the certificate. Fish (Reed thesis, 2017) had already seeded with an approximate odometer, an empirical polynomial surface.
- **What I did not find:**
  - a seed taken from the continuum (PDE / integer-superharmonic) solution;
  - an explicit least-action two-sided correction in the Friedrich–Levine sense, applied to BTW identities;
  - any stated W³ cost analysis.

  These are the parts of ours that may still be new.

## 1. Largest identities on square-lattice domains

Sink is at the boundary (wired) unless stated.

| size | domain | method | runtime / hardware | verified correct? | source | status |
|---|---|---|---|---|---|---|
| **16384 × 16384** | square, power-of-2 sizes only | Recursive. Upscale the n/2 identity (bilinear), multigrid-solve ΔL t = guess, round t, take ΔL t (on the zero lattice), then iterated burning to the fixed point. Uses 4-fold symmetry (quarter grid with modified edge toppling), AVX2 + OpenMP stabilizer, sparse stack for the tail. | "just under an hour", AMD Ryzen 7 4800H (8-core laptop CPU); thread count capped at core count | Implicitly yes: the loop stops at stab(s+B)=s, which the post proves implies recurrence. No separate burning test is reported. | [Eavan's blog, "The Biggest Identity Sandpiles and How to Compute Them", 2026-03-08](https://eavan.blog/posts/big-identity-sandpiles.html); code at [github.com/u1630022/sandpile-identity](https://github.com/u1630022/sandpile-identity/blob/master/tile2-sandpile.c) (not read) | verified (post) |
| 10000 × 10000 | square | Difference method f(6 − f(6)), OpenMP + SIMD, 32 piles per thread | "10 days", hardware not stated | Not stated (the method is correct by construction) | [Wellons, nullprogram.com, 2020-04-30](https://nullprogram.com/blog/2020/04/30/) | verified |
| 4000 × 4000 | square | GPU (WebGL). Best method is the "surface method": polynomial odometer estimate f = h + (s−h)(x²+y²) + (c+h−2s)x²y² with fitted h, s, c, then sink firings to the fixed point. | Runtime for the 4000 run not reported. Benchmarks are on an NVIDIA GTX 950 (2 GB, 768 cores). Memory, not time, was the limit. | Fixed point of sink firing, so yes by construction | [Fish, *A GPU approach to the Abelian sandpile model*, Reed BA thesis, May 2017](https://people.reed.edu/~davidp/homepage/students/fish.pdf) (Fig. 1, Ch. 2–3) | verified |
| 3000 × 3000 | square | not stated | not stated | not stated | cited by Wellons as "the biggest I could find" on Wikimedia Commons | **not found** (I did not locate the Commons file) |
| 1024 | square | `e = stab(6 − stab(6))`, C stabiliser | 26 min (per search snippet) | "checked by program" (README) | [ikorfale/errata-sandpile](https://github.com/ikorfale/errata-sandpile) (AI-agent repo) | **not verified**: repo outside this session's GitHub scope; search snippets disagree (N=1024 vs N≤320) |
| 511 × 511 | square | not stated | not stated | n/a | [Moore–Nilsson, cond-mat/9808183](https://arxiv.org/abs/cond-mat/9808183), Fig. 4 | verified |
| 400 × 400 | square | n/a (figure) | n/a | n/a | [Kaiser, arXiv 2612.11003](https://arxiv.org/abs/2612.11003) (Dec 2026), Fig. 1: side lengths 100, 200, 400. Main result: a central square of height 2, for even side lengths. | verified |
| 255 × 255 | square | animation of N×N for increasing N | n/a | n/a | [Commons: Scaling_sandpile_identity.gif](https://commons.wikimedia.org/wiki/File:Scaling_sandpile_identity.gif) (Moritz Lang, 2019; 255×255 px, 64 frames) | verified |
| 256 × 256 | square | browser (Rust/WASM), "about 770 million spills" | n/a | Dhar burning test in the app | [hrih.si Sandpile Lab](https://hrih.si/projects/sandpile-lab/) (AI-agent nightly build, Oct 2026) | verified |
| L = 100 (top-left corner shown) | square | n/a | n/a | n/a | [Caracciolo–Paoletti–Sportiello, 0809.3416](https://arxiv.org/abs/0809.3416), Fig. 2 (L = 50, 100) | verified |
| 50 × 50, 75 × 75 (burning steps) | rectangle | burning algorithm from the empty lattice | n/a | n/a | [Dartois–Magnien, DMTCS AB 2003](https://dmtcs.episciences.org/2308) | verified (no large sizes reported) |
| ellipses, k up to 242 | ellipse, not square | n/a | n/a | n/a | [Melchionna, 2007.05792](https://arxiv.org/abs/2007.05792), Fig. 2 | verified |
| disk, diameter 1–510 | circular domain | Fish's code plus a quadratic firing-script fit b + m(x²+y²); every diameter 1–510 checked by the sink-firing fixed point | d=510: 1.04 s (Xeon E5-1607 + Quadro K2000, browser) vs 28.48 s naive | yes, sink-firing fixed point for each d | [Grant, Reed BA thesis, May 2018](https://people.reed.edu/~davidp/homepage/students/grant.pdf), Ch. 3 | verified |

Other leads from the request:
- **Levine–Pegden–Smart / Pegden–Smart:** no identity figures with stated sizes in the GAFA paper, the Annals paper or [1708.09432](https://arxiv.org/abs/1708.09432). The latter shows Δu_n on the unit square for n = 3³…3⁶ and n = 600, but that is the integer-superharmonic Poisson problem, not the grid identity. Status: verified, no record.
- **Sportiello talks** (ICERM 2015 video, see `LINKS_USER.md`): the video is not machine-readable here, and I found no slides. Status: not found.
- **Alfaro–Valencia–Vargas** ([2008.13672](https://arxiv.org/abs/2008.13672)) formulate the identity as x*·Δ for an integer LP optimum. This is the least-action idea written as an LP. They report no large grid computations. Status: verified.

**My rough comparison (an estimate, not from any source).** Eavan's run used 8 cores for ~1 h at 16384² with 4-fold symmetry, about 8 core-hours. Scaling it by W³ to 28800 gives about 40 core-hours, against our 2.3 single-core hours. This assumes his recursion scales like ours, which he does not report: his only scaling data is the 64…1024 benchmark (1024² in 645 ms).

## 2. Least action / approximate odometer / multiscale seeds for BTW final states

- **Friedrich–Levine** ([arXiv 1006.1003](https://arxiv.org/abs/1006.1003); RSA 42 (2013) 185–213). Verified: they close by saying the remaining challenge "would then be to find a good approximation to the sandpile odometer function" for the abelian sandpile on Z². They report that the correction step "is quite fast if a good initial approximation is available".
- **Prior use of approximate-odometer seeds for BTW identities (verified):**
  - **Fish 2017** (link above). Empirical polynomial odometer seed, then sink firing to the fixed point. About an order of magnitude faster than the alternatives. Fish's conclusion suggests computing σ_id = L⁻¹ id directly.
  - **Grant 2018** (link above). The same idea on disks.
  - **Eavan 2026** (link above). The multiscale doubling seed: n/2 identity, then Poisson/multigrid odometer, then rounding, then iterated burning. The post credits Fish's surface method as its starting point. It explicitly frames this as "estimate its odometer t … any guess t′ ∈ Zⁿ would be valid", i.e. the seed is an odometer, so it lands on the zero lattice.
- **Citers of Friedrich–Levine:** for example [Chen–Kudler-Flam 1807.08748](https://arxiv.org/abs/1807.08748), Sierpinski gasket. That paper uses the Friedrich–Levine algorithm for rotor-router and the abelian stack, not for BTW. Verified.
  - I found **no peer-reviewed paper** that applies the Friedrich–Levine least-action correction, meaning under/overestimate fixes from an approximate odometer, to BTW identities or other BTW final states.
  - Coverage caveat: I did not get a full citation list. Semantic Scholar was rate-limited earlier in this project, so this is "not found", not "does not exist".
- **Continuum seed (odometer from the PDE / integer-superharmonic scaling limit):** not found anywhere.
- **Cost analysis (W³ vs W⁴):**
  - Not found in any source.
  - Fish found the naive methods "inadequate for grid graphs larger than around 500 × 500".
  - Eavan gives only empirical timings.

## 3. Single-source BTW record (n chips at the origin)

- **2³⁰ ≈ 1.07e9 chips, square lattice.** [Pegden, Single source sandpile](https://www.math.cmu.edu/~wes/sand.html) (also `sand.php`). Interactive zoomable image; the page's maximum exponent is 30.
  - Method, hardware and runtime: not stated on the page.
  - Status: verified (n), not found (method).
- Other figures (verified):
  - 5e8 grains: image by Stange, Fig. 1 of [Coulon et al., 2307.04636](https://arxiv.org/abs/2307.04636). Method not stated.
  - n = 4·10⁶: [LPS GAFA 1208.4839](https://arxiv.org/abs/1208.4839), Fig. 3.
  - n = 10³…10⁶: [Pegden–Smart 1105.0111](https://arxiv.org/abs/1105.0111), Fig. 1.
- For comparison, not BTW: Friedrich–Levine ran rotor-router aggregation up to N = 10¹⁰ chips using the approximate-odometer method. Verified.
- No BTW single-source run above 2³⁰ was found.

## 4. Complexity of sandpile prediction

- **Moore–Nilsson** ([cond-mat/9808183](https://arxiv.org/abs/cond-mat/9808183); J. Stat. Phys. 96 (1999) 205–224). Verified.
  - Sandpile Prediction is **P-complete in d ≥ 3**.
  - The **d = 1** problem is in **NC³**.
  - "The d = 2 case remains an interesting open problem."
  - Neighbourhood: von Neumann, radius 1.
- **Gajardo–Goles**, "Crossing information in two-dimensional sandpiles", TCS 369 (2006) 463–469.
  - Status: read via the survey only, not the primary text (paywalled). Not verified from the primary source.
  - Per [Formenti–Perrot survey 1909.12150](https://arxiv.org/abs/1909.12150), Thm 6: "It is impossible to perform elementary forms of signal cross-over in von Neumann and Moore neighborhoods of radius one." The survey notes that a precise definition of cross-over is needed for this impossibility statement.
- **What is proved in 2D, per the survey (verified in the survey):**
  - **Thm 7** (Formenti–Goles–Martin 2012; Gajardo–Goles): von Neumann of radius r ≥ 2 has P-complete PRED, S-PRED and 1st col-S-PRED. The same holds for the nondeterministic Kadanoff model of radius r ≥ 2.
  - **Thm 8** (Nguyen–Perrot, AUTOMATA 2018, [1709.00464](https://arxiv.org/abs/1709.00464)): "Any shape can perform cross-over starting from some scaling ratio", hence P-completeness for large scaled neighbourhoods.
  - **Thm 9**: every 2D sandpile model is **NC¹-hard** (via Miltersen, monotone planar circuits).
  - **Open question 4**: for von Neumann and Moore radius 1 in 2D, are the problems in NC, P-complete, or neither? Stated as "the major open problem".
- **Later work (verified): the problem is still open as of the latest sources.**
  - [Concha-Vega–Perrot 2506.21084](https://arxiv.org/abs/2506.21084) (2025): prediction is "P-complete … for subsets of the Moore neighborhood, but its complexity for the von Neumann neighborhood remains open". Planar neighbourhoods admit no timed crossover.
  - [Concha-Vega et al. 2606.26943](https://arxiv.org/abs/2606.26943) (Jun 2026): "We leave open what we consider our Holy Grail: the complexity of prediction in 2-dimensional uniform sandpiles with von Neumann or Moore neighborhoods."
  - [Montealegre–Ríos-Wilson et al. 2610.04311](https://arxiv.org/abs/2610.04311) (Oct 2026): proves the 2D majority rule P-complete. It restates that "the complexity of the classical prediction problem for the standard two-dimensional von Neumann sandpile remains open".
  - [Goles–Montealegre–Perrot 2101.04204](https://arxiv.org/abs/2101.04204): the *freezing* variant is in NC on the 2D von Neumann grid. This does not cover the classical model.
- **Relevance to our W³ claim:**
  - Nothing proved rules out a fast sequential algorithm. All of these results concern parallel complexity, NC vs P.
  - No known lower bound beats linear time for sequential identity computation.
  - So a W³ (or better) sequential algorithm conflicts with no theorem.
