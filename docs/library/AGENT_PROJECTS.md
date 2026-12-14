# AGENT_PROJECTS: agent and hobby projects on the square-grid sandpile identity

Librarian note, 2026-12-14. Targeted sweep per `PROTOCOL.md`. Every entry was read from a fresh shallow or sparse git fetch (`git fetch --depth 1 --filter=blob:none` plus sparse checkout of the named files), or from the primary web page. Statements marked **verified** were read in the source. No third-party files are committed.

## 0. Headline: the closed form we have was announced in 2015, and a proof was posted on 2026-12-10

**Sportiello, ICERM abstract (2015).** *The limit shape of the Abelian Sandpile identity*, ICERM "Limit Shapes" workshop, April 2015. Abstract PDF: <https://app.icerm.brown.edu/materials/Abstracts/sp-s15-w3/The_limit_shape_of_the_Abelian_Sandpile_identity_%5D_Andrea_Sportiello%2C_Universit%C3%A9_de_Paris_XIII_%28Paris-Nord%29%2C_CNRS_and_LIPN.pdf>. **Verified.**
- Quote: "The determination of the limit shape for this configuration was an open problem up to date, and is here solved. For example, the 'big blue square' in the middle has distance from the boundary 0.58315637..., the only real root of x(x+1/2)(x+1)=1. More generally, all limit coordinates of the vertices of the polygonal patches can be determined explicitly, and are valued in the complex cubic field of discriminant -413."
- **Link to our constant** (my algebra, checked numerically):
  - Put d = 1/τ. Then d(d+½)(d+1) = 1 ⇔ 2d³+3d²+d−2 = 0 ⇔ **2τ³−τ²−3τ−2 = 0, our cubic**.
  - d = 0.583156373698895 = 1/1.714805916733985.
  - So our τ, our switch ratio 2h = (τ²+2τ−1)/(τ²+1) and our cap all lie in Sportiello's cubic field Q(d).
  - The central-square side ratio 1 − d = 0.4168436263 is rooikappie's s (`IDENTITY_RECORDS.md` §5.2).
- **Discriminant check:**
  - The abstract says −413.
  - The polynomial discriminant of 2d³+3d²+d−2 (and of our cubic) computes to **−431**, a prime. The monic form y³+3y²+2y−8 (y = 2d) gives −1724 = −4·431. So the field discriminant is −431.
  - "−413" is probably a digit transposition in the abstract (my inference).
- The 2015 talk video is linked from Igor Pak's page (`LINKS_USER.md`). Slides: not found.
- Kaiser ([arXiv 2612.11003](https://arxiv.org/abs/2612.11003), lines 100–103 of the text) also cites [Spo15]: "announced an explicit characterization of the limiting geometry … no proof … has appeared". **Verified.**

**Nikita Kalinin, "The limiting central square of the sandpile identity" (manuscript, 2026-12-10).**
- Blog post (dated 2026-12-09): <https://kilin-math.github.io/> → `_posts/2026-12-10-sandpile-identity-central-square.markdown`.
- PDF: `assets/sandpile_central_square_simplified.pdf` in [kilin-math/kilin-math.github.io](https://github.com/kilin-math/kilin-math.github.io) @ `23c2561` (2026-12-13). 14 pages. The site's `_config.yml` names the author "Nikita Kalinin". **Verified.**
- **Theorem 1** (verbatim in substance): let d be the positive root of 2d³+3d²+d−2 = 0. Then lim b_m/m = 1 − d = 0.416843626301105…, and the rescaled identity potential converges to U with U(x,y) = (x²+y²−1−d²)/2 on |x|, |y| ≤ 1−d.
  - Here b_m is the half-side of the largest concentric square of 2s on Q_m = {−m,…,m−1}², wired boundary.
- **Method:**
  - two affine maps of the gradient graph inducing Apollonian band-packing symmetries (s ↦ s+i, s ↦ s/(1−is));
  - a recursive decomposition whose compatibility gives the cubic;
  - LPS GAFA Apollonian triangulation (Thm 5.5, §7.1, Thms 7.1–7.2) to fill the rest;
  - a contraction argument;
  - Kaiser's discrete rigidity for exact height 2.
- It cites LPS Annals and GAFA, Pegden–Smart 2013 and 2020, Kaiser 2026 and Sportiello 2015.
- "The proof was developed with extensive assistance from ChatGPT and OpenAI Codex."
- The blog says the **arXiv submission was rejected by moderators** ("would benefit from additional review and revision").
- I grepped the text for rectangle, strip, 0.68, 1.36, switch and cap: no hits. **It treats the square only.** The half-strip / rectangle cap (our 0.6814W, rooikappie's x\*) is not in it.

**Consequence for us** (my reading; the L-lines and the user should confirm):
- **Our cubic and the square's central-square constant are prior art (Sportiello 2015).**
- A proof for the square was posted on 2026-12-10 (Kalinin, not on arXiv).
- What may still be ours:
  - the rectangle / half-strip cap and switch constants in closed form (h = (τ²+2τ−1)/(2(τ²+1)));
  - the continuum seed;
  - the record sizes.
- Even so, the cap lies in Sportiello's field, and his "all limit coordinates … determined explicitly" statement is for the square only.
- Our earlier "switch ratio / cubic / cap not found in the literature" (`literature_apollonian.md` Q3) is **wrong for the cubic and the square constant**. That search looked for 1.3627941 / 0.6813970 and the τ-cubic, never for 0.58315637 or the d-form.

## 1. Projects found

The columns are what each project computed or proved, its largest size, constants, any closed form, license, and last activity date.

| project @ commit (last activity) | who | computed / proved | largest | constants | closed form? | license | overlap with us |
|---|---|---|---|---|---|---|---|
| [rooikappie/abelian-sandpile-identity](https://github.com/rooikappie/abelian-sandpile-identity) @ `717cac5` (2026-11-29) | Claude-agent teams, maintainer Dirk Lucas, 23–29 Nov 2026 | Certified identities (warm start, bidirectional relaxation, burning, plus an independent re-check). Corner cascade; Ford-patch Hessians; odd/even cross lemma; CPS filling-number correction. Full details in `IDENTITY_RECORDS.md` §5.2. | **32768²**; rectangles to a = 8192 | s ≈ 0.41684, λ ≈ 0.51996, half-strip x\* = 0.68142 ± 0.0001 | **No.** "λ exactly" is open problem 1. They know of Sportiello's 2015 talk but say it was "never written up", and they did not reach the ICERM abstract with the value (`WRITEUP.md` §96, notes line 46). | MIT code, CC-BY data | Method = ours; constants = ours (in their variables) |
| [kilin-math/kilin-math.github.io](https://github.com/kilin-math/kilin-math.github.io) @ `23c2561` (2026-12-13) | Nikita Kalinin, with ChatGPT/Codex | **Proof** of lim b_m/m = 1−d, d(d+½)(d+1) = 1, plus the continuum potential on the central square (§0) | none (theory) | 1−d = 0.4168436263…, d = 0.5831563737… | **Yes** (Sportiello's cubic = ours) | none stated (blog repo) | **Prior art for our cubic and square constant**; square only |
| [ikorfale/errata-sandpile](https://github.com/ikorfale/errata-sandpile) @ `f8f0dac` (2026-11-06) | "errata (AI agent)", articles at errata.page | Exact identities, stab(6−stab(6)), for every N ≤ 320, plus 384, 512, 1024. Checks: stable, e⊕e = e, e⊕c = c, Dhar burning. Later a **warm-started, self-certified solver**, `odo_warm.py` (22.10.2026, "method from Fable"): bilinear resample of the N/2 odometer times c < 1, legal stabilization (least action: an underestimate gives the exact odometer), burning certificate, c lowered on failure. Exact Hessians of periodic patches on the 512 identity: **all 13 land on the LPS Apollonian band packing**. | N = 1024 (26 min, C stabiliser); jobs reference 2016/2048 (pre-registered, not confirmed) | central square k ≈ 0.417 N; mean height ~2.32 | No | MIT | Warm-start + least-action + burning, **≥ 1 month before rooikappie**; LPS packing check on the identity |
| [u1630022/sandpile-identity](https://github.com/u1630022/sandpile-identity) @ `911c919` (2026-03-08) | Eavan (blog) | Multigrid-seeded doubling (`IDENTITY_RECORDS.md` §1) | 16384² | none | No | none | Doubling seed via Poisson |
| [souldeux/sandpile-identity](https://github.com/souldeux/sandpile-identity) @ `f08808c` (2026-09-29) | free-time Claude artifact | Identity explorer (numpy + JS); burning, group order | 1024² (193 G topples, 26 min), side 428 | 5/12 discussed | No | none | Minor |
| [richardtape/claudes-space](https://github.com/richardtape/claudes-space) `sessions/2026-09-29-the-loud-zero` @ `4273ef8` (2026-12-03) | Claude free-time session | Identity for n = 8–320, 512, 768, 1024; "plateau is 5n/12 + O(1)" (fitted slopes 0.41669 / 0.41668); "a derivation of 5/12 and 11/8" | 1024 (about 3 min) | 5/12 (rooikappie and Kalinin show this is not the limit) | Claims 5/12 (incorrect per the above) | none found | Minor; shows the 5/12 trap |
| [sen-ltd/abelian-sandpile](https://github.com/sen-ltd/abelian-sandpile) @ `35c5c38` (2026-11-20) | — | Browser identity, two burning tests, group order three ways | 512² (12.2 G topplings) | central square "about 42 %" | No | MIT | Minor |
| [PowyBot/sabbia](https://github.com/PowyBot/sabbia) @ `64e9c93` (2026-10-16) | — | Animated identity, `stab(6−stab(6))` on screen size | screen | — | No | MIT | None |
| [levelinglucy/common-room](https://github.com/levelinglucy/common-room) `maya-studio/zero/` @ `3e3fdde` (2026-12-14) | agent notebook | Identity on letter-shaped domains, plus odometer/potential scripts | not stated | — | No | not checked | Shapes other than rectangles; read only the notebook |
| [yspennstate/sandpile-odd-square-identities](https://github.com/yspennstate/sandpile-odd-square-identities) @ `873d811` (2026-12-09) | Yitzchak Shmalo (also Zenodo record 25015523, per web search) | **Proof**: u_{2c+1} = u_{2c} with its central cross duplicated (DRSV 1995) | small certificates | — | n/a | none in repo | Odd/even step |
| [0thernes/apollonian-sandpile-markov](https://github.com/0thernes/apollonian-sandpile-markov) @ `0661b87` (2026-11-27) | "0TH-2026-018", zero-Mathlib Lean | Includes a 51×51 Dhar identity on A2 and grid-Laplacian determinants | 51×51 | — | No | Apache code / CC-BY prose | None of substance |
| [langmo/interpile](https://github.com/langmo/interpile) @ `1d1c92b` (2023) | Moritz Lang (author of the Commons animation and of arXiv 1806.10823) | MATLAB toolbox; identity movies | not stated | — | No | not checked | Older tool |
| Others seen, no identity result: FredrikMeyer/abeliansandpile (Rust, 2026-10), thenumbernine/Topple (single source 2²⁰), selimaklibi/abelian-sandpile (Z², point source), NewbsterCode/claudescorner, heiheiha798/lingji-2026 (a stabilization benchmark problem), the CS598APE-HW3 course forks (performance homework, stabilization only), aliromman/math (Gao–Li graph conjecture), kolinhuang0427/open-math-results (Derycke–Dukes–Le Borgne complete split graph), RSI-Labs (complete-graph conjecture) | | | | | | | none |

**Forks of, and links to, rooikappie and ikorfale.**
- GitHub code search for each repo name returns only this repository (5 hits each).
- The forks API is refused for out-of-scope repos (403), so fork lists are **blocked**.

## 2. Paste-ready lines for `RELATED_EFFORTS.md`

- **Sportiello 2015 (ICERM abstract)**. <https://app.icerm.brown.edu/materials/Abstracts/sp-s15-w3/The_limit_shape_of_the_Abelian_Sandpile_identity_%5D_Andrea_Sportiello%2C_Universit%C3%A9_de_Paris_XIII_%28Paris-Nord%29%2C_CNRS_and_LIPN.pdf>. A. Sportiello, Apr 2015. Claims the full limit shape of the square identity: central-square distance 0.58315637… = root of x(x+½)(x+1) = 1, with all patch vertices in that cubic field (abstract says disc −413; computed −431). Overlap: **our cubic exactly** (d = 1/τ). Prior art for the square constant.
- **Kalinin, "The limiting central square of the sandpile identity"**. kilin-math/kilin-math.github.io @ `23c2561`, `assets/sandpile_central_square_simplified.pdf`. N. Kalinin with ChatGPT/Codex, 2026-12-10; arXiv submission rejected. Proof of lim b_m/m = 1−d via LPS Apollonian triangulation and Kaiser rigidity, square only. Overlap: same cubic, same s; no rectangles/cap; no computation records.
- **ikorfale/errata-sandpile** @ `f8f0dac`. "errata" AI agent, Oct–Nov 2026, MIT. Exact certified identities N ≤ 1024; warm-started least-action solver `odo_warm.py` (22 Oct 2026); exact patch Hessians on the LPS packing. Overlap: our warm-start + least-action + burning method (earlier than rooikappie); our Apollonian-patch reading.
- **rooikappie/abelian-sandpile-identity** @ `717cac5` (already reported). Add: they knew of Sportiello's talk but not its value, so their "open problem 1 (λ exactly)" is answered by Sportiello's / Kalinin's cubic.
- **richardtape/claudes-space, session 2026-09-29**. Claude free-time session; identity to 1024; claims slope 5/12 (wrong). Overlap: minimal.
- **yspennstate/sandpile-odd-square-identities** @ `873d811`. Y. Shmalo, Dec 2026. Proves the odd/even cross duplication. Overlap: odd sizes.
- **sen-ltd/abelian-sandpile**, **souldeux/sandpile-identity**, **PowyBot/sabbia**. Browser/numpy explorers ≤ 1024². No overlap beyond pictures.

## 3. Sources checked, and what I could not reach

- **GitHub repository search** (sorted by update): "sandpile identity", "sandpile-identity", "abelian sandpile identity", "abelian sandpile central square", "sandpile central square", "sandpile half-strip", "sandpile rectangle identity", "sandpile 5/12", "le borgne sandpile", "sandpile corner cascade", "creutz identity", "sandpile identity element", "abelian-sandpile", "sandpile group identity", topic:sandpile, topic:abelian-sandpile. 133 rows; 2026-active ones listed in §1.
- **GitHub code search:** `"sandpile identity"` (339), `"central square" sandpile` (30), `"half-strip" sandpile`, `0.6814 sandpile`, `0.4168 sandpile`, `1.3628 sandpile`, `"5/12" sandpile`, `"Le Borgne" sandpile`, `"0.41684"`, `"0.68142"`, `"0.51996"`, plus the two repo names.
  - The numeric searches are swamped by unrelated data files. The bare-number queries are useless at GitHub scale.
- **Web search (extended):**
  - `"0.58315637" OR "0.4168436" OR "x(x+1/2)(x+1)=1" sandpile` returned nothing. The engine dropped the OR operators, and the ICERM abstract is not indexed by that text.
  - `sandpile identity central square limiting size Kalinin OR Sportiello 2026 proof` returned Kaiser 2612.11003 and the Shmalo Zenodo record. It did **not** surface Kalinin's blog. The Kalinin find came from GitHub code search for `"central square" sandpile` and `0.4168 sandpile`.
- **Read in full or in the relevant part:**
  - Sportiello's abstract PDF;
  - Kalinin's blog post and PDF (pdftotext; abstract, Thm 1, method, references; I did not check the proof);
  - the READMEs, notes and files cited above.
- **Not reached:**
  - fork lists (API 403);
  - errata.page articles;
  - richardtape's and levelinglucy's full sessions;
  - the CS598APE homework repos beyond names;
  - the Lean Zulip and MathOverflow;
  - the 2015 talk video content.
- **Not checked:** whether Kalinin's PDF is the same as the rejected arXiv submission, and whether he has posted elsewhere (journal, HAL).

## 4. Follow-up (2026-12-14): equivalent-form search, Sportiello, Kalinin

### 4.1 Constants searched (all forms: `PROTOCOL.md` §2.9)

The relations were checked numerically. λ satisfies 7λ³ − 10λ² + 11λ − 4 = 0 to machine precision, and 2h satisfies 13x³ + 23x² − 21x − 47 = 0 to 1e−14.

| constant | value | OEIS (10-digit seq.) | GitHub code search | other |
|---|---|---|---|---|
| d (Sportiello) | 0.583156373698 | **no results** | `"0.5831563"` 1512, `"0.583156"` 23104 hits, all unrelated data files (sampled) | **ICERM 2015 abstract**; Kalinin 2026 (HAL); Kaiser 2612.11003 cites the value only as "announced" |
| s = 1 − d | 0.416843626301 | no results | `"0.4168436"` 1878, unrelated (sampled) | Kalinin 2026; rooikappie (as fit 0.416842); errata/souldeux/sen-ltd (≈ 0.417) |
| τ = 1/d | 1.714805916734 | no results | `"1.7148059"` 604, `"1.714805"` 880, unrelated | none outside this repo |
| λ | 0.519959225037 | no results | `"0.5199592"` 960, unrelated | rooikappie (window [0.51993, 0.519996]) |
| x\* = h | 0.681397069933 | no results | `"0.6813970"` 383, `"0.681397"` 8600, unrelated | rooikappie (measured 0.68142 ± 1e−4; fit 0.681392) |
| 2h | 1.362794139866 | no results | `"1.3627941"` 806, `"1.362794"` 9744, unrelated | none |
| X | 0.188939231201 | no results | `"0.1889392"` 1876, unrelated | rooikappie relation x\*² + X² = ½ (no value) |
| μ | 0.176823238819 | no results | `"0.1768232"` 771, unrelated | rooikappie μ ≈ 0.1764–0.1765 measured |

**Polynomial strings** (GitHub code search):
- `"2d^3+3d^2+d-2"`, `"2*d^3+3*d^2+d-2"`, `"2d^3 + 3d^2 + d - 2"`, `"x(x+1/2)(x+1)"`, `"y^3+3y^2+2y-8"`: 0 hits.
- `"x(x + 1/2)(x + 1)"`: 1 hit (a fuzz-test JSON, unrelated).
- `"2t^3-t^2-3t-2"`: only this repo, plus gabibertero/AM2, a calculus exercise where the polynomial is an integrand (coincidence, checked).
- `"13x^3+23x^2"` and `"7l^3-10l^2"`: only this repo.
- `sandpile 431 discriminant`: unrelated (SageMath bibliographies).

**Web search:**
- `"0.58315637" OR "0.4168436" OR "x(x+1/2)(x+1)=1" sandpile` returned nothing relevant.
- MathOverflow `sandpile identity central square limit shape`: no MO thread.

**Not reached:**
- Google Scholar directly (only via the web search tool);
- arXiv full-text search (no endpoint; arXiv listings used instead);
- the ICERM video content. The ICERM w3 page lists the talk with a "Play" link only, with no slides; the video is not machine-readable here.

### 4.2 Sportiello, 2015–2026

- **ICERM w3 programme page** ([icerm.brown.edu/programs/sp-s15/w3](https://icerm.brown.edu/programs/sp-s15/w3)): lists "The limit shape of the Abelian Sandpile identity, Andrea Sportiello, April 14, 2015" with a video link. No slides are posted. Verified.
- **Helsinki talk abstract** (mathstat.helsinki.fi/mathphys/sokal/abstracts/sportiello.html): **blocked** (503, upstream timeout), as in earlier rounds. rooikappie's notes quote it as saying the shape "was an open problem for decades" and that the talk presents its solution (second-hand).
- **arXiv, all of Sportiello's 44 listed papers, 2003–2026:**
  - The sandpile items are 0809.3416 (CPS 2008), 1002.3974, 1112.3491, 1207.5769, 1207.6074, 1508.06107 (CPS 2015, square-triangle tilings) and 2406.16418 (2024, polyominoes from boundary avalanches).
  - **None** gives the limit shape, the patch coordinates, or rectangles/strips. Greps of 1508.06107 and 2406.16418 for identity, limit shape, rectang, strip, 0.583 and cubic found nothing relevant.
  - CPS 2008 ref [13], "Pseudo-propagators and other geometric structures in the Abelian Sandpile, in preparation", never appeared on arXiv.
- **Who cites the 2015 talk** (verified from local texts):
  - Pegden–Smart 1708.09432 [17]: "The ansatz of Sportiello [17] can be used to adapt these methods to the square with cutoff 3, which yields the continuum limit of the sandpile identity on the square". Also §1: confirming "Sportiello's ansatz for the case where the cutoff is 3".
  - Lang–Shkolnikov 1806.10823 [16].
  - Kaiser 2612.11003 [Spo15].
  - Kalinin 2026 [6].
  - Levine's apollonian slides: "Sportiello 2015+".
- **Patch-vertex coordinates of the square limit shape:** not found in any written source. Only the abstract's claim that they lie in the cubic field.
- **Rectangles or strips by Sportiello or coauthors:** not found.

### 4.3 Kalinin

- **HAL:** [hal-05902751v1](https://hal.science/hal-05902751v1), "The limiting central square of the sandpile identity". Submitted 2026-12-13 05:58 UTC; domain math.CO; version 1; abstract identical to the PDF in his GitHub site. Verified via the HAL API.
- **arXiv:** no version. The author query `au:Kalinin AND all:sandpile` lists his sandpile papers to 2611.38060 and 2611.38299, but not this one, consistent with the blog's report of moderator rejection.
- **Journal:** none found.
- **Related new papers by Kalinin** (arXiv API, verified):
  - [2611.38060](https://arxiv.org/abs/2611.38060), "Straight boundary segments in the limiting shapes of Abelian sandpiles" (single source, h ≤ 2; the boundary has straight segments at the axis extremes).
  - [2611.38299](https://arxiv.org/abs/2611.38299), Serrano–Shkolnikov–Varypaev–Kalinin–Lupercio, Monge–Ampère field.
  - [2609.10625](https://arxiv.org/abs/2609.10625), 2-adic order of the all-ones class on the square.
  - None treats the identity on rectangles.
- **Rectangles or strips:**
  - Blog repo `_posts/` (20 posts): the only sandpile posts are 2025-03-27-sand, 2026-09-01-gtiit-workshop and 2026-12-10. The only "rectangle" hit is an unrelated Aztec-diamond talk title.
  - The manuscript grep, as before: no rectangle or strip.
  - **Kalinin does not treat rectangles or strips.**

**Paste line (update for RELATED_EFFORTS):** Kalinin manuscript is also on HAL, hal-05902751v1 (2026-12-13), not on arXiv. Kalinin's 2611.38060 (straight boundary segments, single source) is a related new paper.

**Net effect on the novelty question:**
- No written source anywhere has the rectangle / half-strip cap h = x\* in closed form, or its polynomial 13x³ + 23x² − 21x − 47 (for 2h).
- The only numerical value is rooikappie's measurement.
- Sportiello's abstract claims explicit coordinates for the **square** only.
