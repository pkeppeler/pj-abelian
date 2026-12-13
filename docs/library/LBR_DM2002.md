# Le Borgne & Rossin, Discrete Math. 256 (2002) 775-790: what the journal version says

Source: the published PDF, supplied by the user on 2026-12-13 (16 pages). It is not committed. This note gives only
short quotes and derived facts. Page numbers are the journal's. Text was extracted with pdftotext, which displaces
some √ signs; each one below was checked against the layout.

Their convention: p × q grid, p the long side, both "p ≥ √2 q" (abstract, English) and "q ≥ √2 p" (French résumé)
appear. Our W × H with H tall corresponds to their q × p.

## What it states

- **Theorem 7 (p. 783):** "The identity of the sandpile group on rectangular grids of size p × q with p ≥ q√2 are
  made of three parts. The two extremal ones are of size k × q with q/2 < k < q/√2. The central one is filled
  uniformly with two chips."
  - The proof is a direct toppling computation: an upper bound (sec. 4.1.1) and a lower bound.
  - Before it: "We state formally this conjecture for p ≥ 1.41q".
- **Marguin's conjectures (p. 776).** Cited as "[8, p. 48]", O. Marguin, PhD thesis, Université Claude Bernard Lyon
  1, **1997**, under the title in docs/library/LINKS_USER.md. Two conjectures:
  1. "The 2n × 2n grid identities have a central square kernel filled with two chips whose size is linear with
     the size of the grid" (the first, "previously noticed by Dhar et al."). The (2n+1) × (2n+1) identity equals
     the even one except for one vertical and one horizontal central line.
  2. "For rectangular identities of size p × q with p/q ≥ 1.369 have a vertical, uniform and central zone filled
     uniformly with 2 chips on each cell." The paper says it proves this second conjecture. What it actually proves
     is Theorem 7, i.e. for p/q ≥ √2.
  - Sec. 4 (p. 783) paraphrases Marguin with a different number: "strongly rectangular grids (p ≥ 1.36q) can be
    decomposed into three parts which does not depend on p, where k = O(q)".
- **0.68 (p. 788, Conclusion):** "Our result experiments tend to conjecture that the size of the extremal parts are
  near 0.68q × q which is not very far from the upper bound we give here."
- **Parabola (p. 789):** "We conjecture here that the equation of the border of the pseudo-triangles is a parabola."
- **The flip (p. 789):** "From the central square in the square grid to the strip in the rectangular case, there is
  some threshold phenomenon. ... the central square filled with two grains become more and more thin until it
  reaches a horizontal line. Then, it disappears and at the next step the vertical strip arises. There is no known
  explanation of this threshold as well as for the existence of the strip or the square."
  - Their orientation is rotated from ours: they widen the grid, and the pillar is their "horizontal line".
- Figures: Fig. 6 is the identity at 298 × 198; Fig. 7 at 500 × 500.
- Sec. 3 (single pile on a uniform background) has diffusion bounds and experimental radii
  r0 ≈ 0.383√n, r1 ≈ 0.484√n, r2 ≈ 0.800√n. These are not used by this project.

## Consequences for this repository

- The brief's attributions are **confirmed** for the journal version:
  - the three-part theorem for p ≥ √2 q, with caps between q/2 and q/√2;
  - caps near 0.68q (experimental);
  - the flip (square thins to a line, vanishes, strip appears), described as having "no known explanation";
  - the parabola conjecture;
  - Marguin's thesis cited for p/q ≥ 1.369 (conjecture 2), and paraphrased as p ≥ 1.36q in sec. 4.
- The earlier doubt (docs/paper/ISSUES.md D1; README before this note) came from the HAL preprint hal-00016377. That
  is a different, French text whose three-part result needs q ≥ p(2 + 3√2)/2. The journal version is the stronger
  one.
- Marguin's thesis itself is still unread. 1.369 is second-hand, via this paper. It is consistent with finite-size
  data: the switch ratio at width W is about 1.3628 + 2.5/W, so it is about 1.369 near W = 400.
- The cap bounds q/2 < k < q/√2 bracket our cap/W limit h = 0.68140 (0.5 < 0.6814 < 0.7071).
