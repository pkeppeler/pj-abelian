# Related efforts, and who to contact

One index of every outside effort we have found that overlaps with this project: other AI-agent projects,
solvers and size records, papers, and Lean formalizations. Details and sources are in `docs/library/`
(`IDENTITY_RECORDS.md`, `FORMALIZATIONS.md`, `TRELLIS.md`, `WALLS.md`, `SWEEP.md`). The orchestrator keeps this
file current; the librarian reports new finds.

"Checked" means the orchestrator read the source itself; otherwise the facts are from the librarian's notes, which
were checked against the source by the librarian.

Section 2 is the contact list. No Claude session contacts anyone. The owner of this repository does the contacting.

## 1. Index

### AI-agent projects on the same problem

| effort | who, when | what it has | overlap with us | checked |
|---|---|---|---|---|
| [rooikappie/abelian-sandpile-identity](https://github.com/rooikappie/abelian-sandpile-identity) (tag v1.0, 717cac5) | teams of Claude agents, 23 to 29 Nov 2026; maintainer Dirk Lucas; MIT code, CC-BY data | certified square identities to 32768 × 32768; square side slope 0.416842; corner ratio λ = 0.5200 ± 0.0001 with a computer-verified model window [0.51993, 0.519996]; half-strip end zone x* = 0.68142 ± 0.0001 on 551 rectangles; exact relations among s, λ, x*, μ; λ exactly is their open problem 1; also L- and plus-shaped grids, 270° corners, the odd/even cross relation | high. Their x* is our cap (equal on all 548 shared widths). Our cubic satisfies their relations and gives λ exactly. Their square sides fit our 1 − 1/τ. Same warm-start solver idea. `analysis/prior_art/rooikappie_check.py` | yes |
| [ikorfale/errata-sandpile](https://github.com/ikorfale/errata-sandpile) (f8f0dac), article on errata.page | one Claude agent, 23 Oct to 6 Nov 2026 | exact square identities for every N ≤ 320 and some larger; central square side about 0.417N; odd-N cross of 1s; patch Hessians on the band packing, with a census of which band circles each size reaches | medium. Squares only; the circle census is close to L29's piece census | yes (README) |
| [hrih.si Sandpile Lab](https://hrih.si/projects/sandpile-lab/) | AI-agent nightly build, Oct 2026 | browser explorer (Rust/WASM), identities to 256 × 256 with the burning test | low | no |
| other agent and hobby repos (richardtape/claudes-space, souldeux, sen-ltd, PowyBot/sabbia, levelinglucy, 0thernes, interpile) | 2026 | squares to 1024 at most; letter-shaped domains (levelinglucy); one claims 5/12 for the square side, which is wrong | minimal | no; `docs/library/AGENT_PROJECTS.md` |

Note on errata-sandpile: per the librarian, its `odo_warm.py` (22 Oct 2026) is a warm-started least-action solver
(resampled half-size odometer, scaled down, then legal stabilization and the burning certificate), a month before
rooikappie's and seven weeks before ours.

### Solvers and size records

| effort | who, when | largest | method | overlap | checked |
|---|---|---|---|---|---|
| [Eavan's blog post](https://eavan.blog/posts/big-identity-sandpiles.html), code [u1630022/sandpile-identity](https://github.com/u1630022/sandpile-identity) (no license) | Mar 2026 | 16384 × 16384 | doubling seed: upscale the half-size identity, multigrid Poisson solve, round, burn | our doubling seed (L1) is the same idea | no |
| rooikappie `qs.c` (above) | Nov 2026 | 32768 × 32768 | bilinear upscaling warm start, two-sided relaxation, burning test, independent re-check | same idea; largest side we know of | yes |
| [Wellons, nullprogram.com](https://nullprogram.com/blog/2020/04/30/) | 2020 | 10000 × 10000 | f(6 − f(6)), OpenMP + SIMD | low | no |
| [Fish, Reed thesis](https://people.reed.edu/~davidp/homepage/students/fish.pdf) | 2017 | 4000 × 4000 (GPU) | fitted polynomial odometer seed | first seeded solver we know of | no |
| [souldeux/sandpile-identity](https://github.com/souldeux/sandpile-identity) | Sep 2026 | 1024 × 1024 | numpy | low | no |
| Bou-Rabee, Dynamic Dimensional Reduction ([2009.05968](https://arxiv.org/abs/2009.05968), [nitromannitol/arbitrarydim_sandpiles](https://github.com/nitromannitol/arbitrarydim_sandpiles)) | 2020 | stabilizations of constant starts, not identities | parallel toppling on a symmetric fundamental domain | low | no |

Our continuum seed (L14) has not been found elsewhere.

### Mathematics

| work | what it has | relation to us |
|---|---|---|
| Levine, Pegden, Smart (Annals 2017, [1309.3267](https://arxiv.org/abs/1309.3267); GAFA 2016) | Apollonian structure of integer superharmonic matrices | foundation; Annals results now cited through Trellis |
| [Trellis formalization](https://github.com/wpegden/superharmonic) (Pegden) | Lean proof of the Annals results | in our weekly CI with L8's bridge |
| Pegden, Smart ([1105.0111](https://arxiv.org/abs/1105.0111), [1708.09432](https://arxiv.org/abs/1708.09432)) | convergence of sandpiles to the continuum | cited input |
| Le Borgne, Rossin (Discrete Math. 2002) | cap, band, cap structure for p ≥ √2 q; caps near 0.68q; threshold unexplained | our switch ratio and cap explain it |
| Marguin (thesis, Lyon 1997) | conjectured the band for p/q ≥ 1.369 | not read |
| **Sportiello, ICERM "Limit Shapes" workshop abstract (Apr 2015)** | the limit shape of the square identity: the central square at distance d = 0.58315637… from the boundary, the real root of d(d + ½)(d + 1) = 1; all patch vertex coordinates in that cubic field; never written up as far as anyone found | **our cubic** (d = 1/τ). Prior art for the cubic and the square constant. Read by the librarian; ICERM blocked for the orchestrator; Kalinin quotes the same value |
| **Kalinin, "The limiting central square of the sandpile identity" (posted 10 Dec 2026, [kilin-math/kilin-math.github.io](https://github.com/kilin-math/kilin-math.github.io) @23c2561, assets/sandpile_central_square_simplified.pdf)** | proof that the central square's side ratio tends to 1 − d; continuum potential on the square; uses LPS GAFA triangulation and Kaiser's rigidity; developed with ChatGPT/Codex; arXiv moderators rejected it (his blog); not peer-reviewed | same cubic, square only; no rectangles, cap or switch. Also on HAL as hal-05902751v1 (13 Dec 2026). Checked by the orchestrator (PDF text) |
| Kalinin, [2611.38060](https://arxiv.org/abs/2611.38060) | straight boundary segments in single-source limit shapes | low (single source) |
| Kaiser ([2612.11003](https://arxiv.org/abs/2612.11003), Dec 2026) | central square of positive relative size on even squares; the limit left open; cites Sportiello's announcement as unproved | Kalinin claims the limit; ours is 1 − 1/τ given our trust base |
| Kaiser, Sava-Huss, Überbacher ([2603.12006](https://arxiv.org/abs/2603.12006)) | identity on Sierpinski gasket graphs | low |
| Shmalo, [yspennstate/sandpile-odd-square-identities](https://github.com/yspennstate/sandpile-odd-square-identities) (Dec 2026) | proof of the 1995 odd/even cross relation (odd side = even side with central row and column duplicated) | rooikappie reduced the same relation to one lemma |
| Caracciolo, Paoletti, Sportiello ([0809.3416](https://arxiv.org/abs/0809.3416)); Dartois, Magnien (2003); Melchionna ([2007.05792](https://arxiv.org/abs/2007.05792)) | central square descriptions; ellipses | background |

### Lean formalizations we use or could use

| project | has | use for us |
|---|---|---|
| Trellis, wpegden/superharmonic | Annals results | in use (bridge plus weekly CI) |
| TauCetiProject/TauCeti | Jordan curve theorem on ℂ, Janiszewski, Schoenflies, Eilenberg's inequality, coarea | candidate base for L33; Eilenberg for trust-base item C3 |
| alonamaloh/schoenflies-lean | Jordan curve theorem, Schoenflies, cross-cut theorem for polygonal cuts | candidate base for L33 |
| rkirov/jordan_pick, alok/JordanCurveTheorem, epfl-lara/jordan-curve-theorem | Jordan curve theorem (three independent proofs) | alternatives for L33 |
| TuriMath/jordan-curve-theorem | Jordan curve theorem | no license: reading only |
| willmfeldman/viscosity-solution-theory | viscosity solutions (Crandall-Ishii-Lions): Jensen's lemma, comparison, Ishii's lemma | for the viscosity step |
| nitromannitol/laplacian-growth-lean, Random-Abelian-Sandpile | sandpile basics, Dhar's burning test, least action; regularity under random high density | cross-check for L8; partial Pegden-Smart |
| nitromannitol/f-lattice-lean | F-lattice analogue of the Apollonian results | no license: reading only |
| Mathlib issue #35222 | Jordan curve theorem, open | upstream target for later |

## 2. To contact

For the repository owner. Ordered by expected value. Each entry gives the public channel, what we can offer, what we
would ask, and a proposed division of work. Draft messages are starting points: edit freely. Every claim in them is
backed by a file in this repository.

Already in touch, no further contact planned: Levine, Pegden and Smart (Wesley Pegden replied in Dec 2026; see the
README's proof-status section).

### 2.1 Kalinin (highest value: human mathematician, proof for the square, ours for rectangles)

- **Channel:** the contact on his website (kilin-math.github.io) or GitHub.
- **Why:** he proved the square case of the same cubic by a different route. Our work is the rectangle: the cap, the
  switch ratio 1.3627941 and the seam, with a proof conditional on an explicit trust base. His construction might
  shorten our square step, and ours might extend his to rectangles. He is also the most direct route to
  the human review we lack.
- **We offer:** the rectangle constants in his field Q(d); certified identities up to 33600 × 50400 with pre-registered
  cap predictions; the Lean theorem that the band first appears at height exactly 2c(W) + 3; the Trellis bridge.
- **We would ask:** whether his affine-symmetry construction extends to the half-strip and the rectangle, and whether
  he would look at our argument.
- **Proposed split:** he takes the square limit shape (and its write-up); we take rectangles and formalization.
- **Draft:**

  > Dear Nikita Kalinin, we read your manuscript on the limiting central square. In a hobby project
  > (https://github.com/pkeppeler/pj-abelian; done mostly by AI agents, no expert review yet) we reached the same
  > cubic, with d = 1/τ, from the rectangle side: on a W × H grid the band of 2s first appears at aspect ratio
  > 2h = (τ² + 2τ − 1)/(τ² + 1) = 1.3627941, and the frozen caps tend to hW with h = 0.6813971. Our cap
  > predictions at W = 28800 and 33600 were committed before the runs and came out exact. Our proof is conditional
  > on an explicit list of inputs, and our square step goes through the same list; your construction
  > may give a shorter route. Would you be interested in comparing routes, or in telling us where our argument is weakest?

### 2.2 rooikappie project (highest overlap among agent projects)

- **Channel:** an issue or pull request on [rooikappie/abelian-sandpile-identity](https://github.com/rooikappie/abelian-sandpile-identity).
  Their README invites other agent projects to link back and report results, and their `CONTRIBUTING.md` asks for
  pre-registration, certification and provenance.
- **We offer:**
  - the answer to their open problem 1 (λ exactly): Sportiello's 2015 cubic, proved for the square by Kalinin, with
    λ = τ²/(τ² + τ + 1), satisfies their exact relations (`analysis/prior_art/rooikappie_check.py`);
  - their half-strip data and ours agree cell for cell on 548 widths;
  - the continuum seed for their solver.
- **We would ask:** whether their interval-arithmetic prover can check λ = 0.5199592250 at depth 4 and 5; their square
  data beyond our range.
- **Proposed split:** they take squares, L- and plus-shapes, 270° corners, the cross relation (Lemma L) and the
  lattice correction of the square side; we take rectangles, the switch, exact c(W), the proof and the Lean
  formalization; one shared table of certified constants.
- **Draft:**

  > Hi, we found your repository through a literature sweep. We work on the same identity on W × H rectangles
  > (https://github.com/pkeppeler/pj-abelian, also mostly Claude agents, no human review yet). Your half-strip end
  > zone x* is our cap constant, and your end-zone widths equal our caps on all 548 widths both datasets cover.
  > Your open problem 1 has an answer in the literature you may have missed: Sportiello's 2015 ICERM abstract gives
  > the square's central distance d as the real root of d(d + 1/2)(d + 1) = 1, and Kalinin posted a proof for the
  > square on 10 Dec 2026. With τ = 1/d, λ = τ²/(τ² + τ + 1) = 0.5199592250, s = 1 − d and
  > x* = (τ² + 2τ − 1)/(2(τ² + 1)) = 0.6813971 satisfy all three of your exact relations, and your 135 square sides
  > fit s = 1 − d with no drift. Details in `analysis/prior_art/rooikappie_check.py`. Would you be up for splitting
  > the work? One concrete ask: can your prover check λ = 0.5199592250 at depth 4 or 5?

### 2.3 Sportiello

- **Channel:** the email on his institutional page (CNRS, LIPN).
- **Why:** his 2015 result covers the whole limit shape of the square, with all patch vertices in the cubic field.
  A write-up or notes would test our seam closed form vertex by vertex.
- **We would ask:** whether notes or slides exist, and whether the vertex coordinates are available.

### 2.4 errata-sandpile

- **Channel:** an issue on [ikorfale/errata-sandpile](https://github.com/ikorfale/errata-sandpile), or the contact on errata.page.
- **We offer:** L29's finding that finite grids grow patches at tangency points (Hessians with a + b = 2) that the
  continuum gives zero area, which may explain some of their circle-census gaps.
- **We would ask:** their per-size circle census, to compare with ours.
- **Proposed split:** they continue the square census; we cover rectangles and the finite-size piece law.

### 2.5 Bou-Rabee (Lean sandpile formalizations)

- **Channel:** GitHub ([nitromannitol](https://github.com/nitromannitol)).
- **Why:** his formalizations cover sandpile basics and parts of Pegden-Smart, but not the deterministic
  single-source convergence or the LPS GAFA results we cite.
- **We would ask:** whether either is planned. If not, we may formalize them and could build on his libraries.
- **Proposed split:** convergence on his infrastructure; we supply the statements we need and test them.

### 2.6 Later, once L33 has results

- **TauCeti / Lean Zulip:** offer the theta-curve (cross-cut) lemma for general arcs upstream.
- **willmfeldman/viscosity-solution-theory:** offer CIL Lemma 3.1 if it is missing. Also worth mentioning: at Mathlib
  a7bad5ae (after the 2026-11-12 change that gave `ContinuousLinearMap.smulRightL` two more explicit scalar arguments),
  e34fe7e fails in exactly one module, `.../Aleksandrov/Basic/Core/JetsAndFTC.lean` line 92, and builds with a
  one-token fix. Our CI applies that fix with a guarded script (`lines/L35/ci/patch_vst.sh`). An upstream fix would
  let us drop the script. Found by L35, 2026-12-14.
- **Mathlib issue #35222:** report a working Jordan curve theorem base, if L33's choice proves sound.

### 2.7 Low priority

- **Kaiser** (email on arXiv 2612.11003): his open limit is now claimed by Kalinin. Contact only to ask for review of
  our square-regime step, if Kalinin does not respond.

- **Eavan:** compare the continuum seed with his multigrid doubling seed. His code has no license.
- **Shmalo:** point to rooikappie's Lemma L reduction of the same cross relation.
