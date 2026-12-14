# PROTOCOL: standing search protocol for library requests

Librarian note, 2026-12-14. Part 1 is a post-mortem of why the sweeps missed Trellis. Part 2 is the protocol every future library request follows unless the request says otherwise.

## 1. Post-mortem: why the sweeps missed Trellis

### What existed and when

- `github.com/wpegden/superharmonic` was last pushed 2026-11-10 (GitHub search metadata).
- It is linked from the "Trellis" nav item on https://www.math.cmu.edu/~wes/.
- The Trellis system paper is arXiv 2606.09674.
- So it was public before this project's first sweep on 2026-12-12.

### What my searches actually covered (reconstructed from this session's tool log)

- **57 WebSearch queries, all topical.** They covered de Rham / Apollonian curves / Stern / Minkowski ?, sandpile identities, Paoletti, Marguin, Sportiello, Berend–Frougny, records and complexity. Two queries were about Lean tooling: "Lean 4 Mathlib Jordan curve theorem formalization polygon 2025 2026" and the theta-curve query.
- **No query** ever asked "has LPS / GAFA / Pegden–Smart been formalized?" Before 2026-12-14 (after the user's email), **no query** combined an author name with Lean, formalization or GitHub.
- **Fetched hosts** (count = commands that touched each):
  - arXiv: about 54.
  - Metadata APIs: OpenAlex 10, Crossref 3, HAL API 2, Semantic Scholar 4 (all 429 or failed).
  - Primary sources: e-periodica / GDZ (de Rham), mathnet.ru, eudml, zbMATH, journal pages.
  - Lean: Loogle 6. This searches Mathlib names only.
  - Code: a handful of GitHub README reads, reached by following web-search hits (jordan_pick, alok/JordanCurveTheorem, TuriMath, LeanCert).
  - Isabelle: isa-afp.org 3.
- **Never consulted before 2026-12-14:**
  - Pegden's homepage. The first fetch of `math.cmu.edu/~wes/` was during the TRELLIS request itself.
  - Any author homepage or CV, for Levine, Pegden or Smart.
  - **GitHub repository search** by keyword or by user.
  - Lean Zulip, Reservoir, blueprint lists, Mathlib PRs.
  - "Cited by" lists. Semantic Scholar rate-limited, and I did not fall back to OpenAlex `cites:` for 1309.3267.

### What would have caught it (tested today)

| check | result |
|---|---|
| General web search: `"integer superharmonic" Lean formalization` | **missed** (no hit) |
| General web search: `Levine Pegden Smart Apollonian ... formalized Lean Trellis` | **missed**: "no source on a Lean formalization ... or on a tool called Trellis" |
| `gh api search/repositories q=superharmonic` | **hit, rank 1**: `wpegden/superharmonic`, "Lean formalization of The Apollonian structure of integer superharmonic matrices of Levine, Pegden, and Smart" |
| `gh api search/repositories q=user:wpegden` | **hit**. It lists 12 repos, including the Trellis projects `superharmonic`, `spgt` (Strong Perfect Graph Theorem), `goldberg_seymour`, `twobites` and `trellis` |
| Pegden homepage nav bar | **hit** ("Trellis") |

**Root cause.**
1. The web search engine behind WebSearch does not index fresh GitHub repos or small personal pages well.
2. My briefs were topical ("find literature on X"), and I read "formalization" as tooling (JCT, Bernstein), not "is *this paper* formalized?".
3. I never ran the cheap, high-yield checks: author homepages, then GitHub search by title keyword and by author handle.
4. The cost of the miss: a full, sorry-free Lean proof of the main cited theorem was unknown for two days.

**Same failure, caught today.** The same `q=superharmonic` search also returns **`nitromannitol/f-lattice-lean`**, "Lean 4 formalization of Integer superharmonic matrices on the F-lattice" (arXiv 2110.07556), pushed 2026-12-13. A topical web search would not have found it either. It is outside this session's GitHub scope, so I have read only the search metadata. It is followed up in `FORMALIZATIONS.md`, section 2.

## 2. Standing protocol

Every library request runs the checklist below, in this order, unless the request narrows it. Every report ends with a **"Sources checked"** block listing each source and query actually run, with the outcome (hit / no hit / blocked). "Not found" is only claimed for sources in that block.

### 2.0 Identify the targets

- For each cited work, list:
  - title keywords (2 to 3 distinctive words, e.g. "superharmonic", "Apollonian", "sandpile");
  - arXiv id and DOI;
  - every author and their known students and coauthors;
  - their GitHub/GitLab handles, found from homepages or from a GitHub search.
- Always ask both questions:
  - (a) What literature exists on X?
  - (b) **Is X (or the paper citing it) formalized, implemented, or computed somewhere?**

### 2.1 Papers

- arXiv: the abs page, all versions, the listing by author name, and full-text search of recent listings.
- The journal page (version of record, errata).
- **Cited-by:**
  - OpenAlex `filter=cites:<W-id>`, the primary route; no key needed.
  - Semantic Scholar `/citations`, with a retry after 429.
  - Google Scholar "cited by", via the web search engine, if reachable.
  - Crossref `is-referenced-by` counts.
- Theses: HAL / theses.fr, ProQuest snippets, university repositories, and Reed / students' pages.
- Talks and slides: speaker homepages, institute video archives (ICERM, IAS, MSRI/SLMath, Oberwolfach reports, BIRS), YouTube.

### 2.2 People

- The homepage, CV and "software / projects" page of each author **and** of known students, postdocs and frequent coauthors. Read the nav bar and any links named "code", "projects", "Lean" or "formalization".
- GitHub/GitLab: `search/users`, then `search/repositories q=user:<handle>`. Read repo descriptions and push dates.

### 2.3 Code

- `gh api -X GET search/repositories -f q=<title keyword>`. Also with `language:lean`, with `topic:lean4`, and with "formalization", "blueprint", "autoformalization" and "trellis".
- `gh api -X GET search/code -f q=<distinctive identifier>`, e.g. a theorem name, "sandpile", "Dhar".
- GitLab search, via the web search engine with `site:gitlab.com`.
- Software Heritage (archive.softwareheritage.org) for deleted or moved repos, if reachable.

### 2.4 Lean

- Mathlib: Loogle by name and type, and the mathlib4 docs search.
- **Mathlib PRs and issues**: `gh api search/issues q=repo:leanprover-community/mathlib4 <keyword>`. This needs mathlib4 in scope; otherwise use web search with `site:github.com/leanprover-community/mathlib4`.
- **Lean Zulip archive**: `site:leanprover-community.github.io/archive <keyword>`, plus `leanprover.zulipchat.com` public streams if reachable.
- **Reservoir** (reservoir.lean-lang.org), the Lean package registry: search by keyword.
- Blueprint project lists: the leanblueprint "projects using blueprint" list, the Lean community "projects" page, the Lean FRO and lean-lang.org showcase, and lean-eval problem pages.
- Indexes: LeanDojo / Lean benchmarks, the Trellis project list on Pegden's site, and Harmonic / DeepMind / other autoformalization releases from 2025–2026.

### 2.5 Other provers

- Isabelle AFP (isa-afp.org search and topic index).
- HOL Light (its `Multivariate/` and `100/` directories, and Flyspeck).
- Mizar MML (mizar.org/library abstracts).
- Coq/Rocq: coq-community, MathComp and extensions, the Coq package index (opam), and the Rocq platform.
- Metamath (set.mm search).
- Also: Freek Wiedijk's "Formalizing 100 Theorems" list, which records JCT and similar per system.

### 2.6 Informal sources

- MathOverflow / Math.SE; blogs (author blogs, Tao, Gil Kalai, Xena, Lean community blog); YouTube; Hacker News.
- News from 2025–2026: AI-for-math announcements and autoformalization projects.

### 2.7 Recency

- Run at least one query per target restricted to **2025–2026**, e.g. "<keyword> 2026" and "<keyword> Lean 2026".
- Check arXiv listings from the last 12 months.
- Re-check GitHub push dates. A repo pushed in the last week counts as live news (e.g. `f-lattice-lean`).

### 2.8 Reporting rules

- Mark each fact **verified** (read in the source itself), **snippet** (search-result text only), **not found** (searched, sources listed) or **blocked** (source unreachable; name it).
- Give a direct link and, for code, the pinned commit, toolchain and license.
- Do not build or run downloaded code; read and grep it only.
- Flag anything outside the session's GitHub scope as "metadata only".

### 2.9 Constants: search every equivalent form (lesson from Sportiello 2015, added 2026-12-14)

Our cubic was announced by Sportiello in 2015 as "the only real root of x(x+1/2)(x+1)=1" (0.58315637…). We searched only τ = 1.7148059 and 2h = 1.3627941, so we missed that it is the same number field (d = 1/τ). For every constant the project treats as its own, search **all** of the following before claiming novelty:

- **Numeric transforms:** the value itself, its reciprocal, 1 − x, x/2 and 2x, 1/(1 − x). Use 6–8 significant digits, and also 10+ digit OEIS sequence form.
- **Polynomial forms:** the minimal polynomial in every normalisation (monic, primitive integer, reversed / reciprocal polynomial, substitutions x → 1/x, 1 − x, 2x), written both as an expanded polynomial and as a product such as x(x+½)(x+1) = 1.
- **The field discriminant** (here −431; note the 2015 abstract prints −413).
- **Related constants of the same field.** Current list:
  - d = 0.5831563737, with 2d³ + 3d² + d − 2;
  - s = 1 − d = 0.4168436263;
  - τ = 1/d = 1.7148059167, with 2t³ − t² − 3t − 2;
  - λ = 0.5199592250, with 7λ³ − 10λ² + 11λ − 4;
  - 2h = 1.3627941399, with 13x³ + 23x² − 21x − 47;
  - x\* = h = 0.6813970699;
  - X = 0.1889392312;
  - μ = 0.1768232388.
- **Venues:**
  - arXiv full text (via web search and Google Scholar), plus arXiv author listings of the known players;
  - GitHub code search (polynomial strings; bare decimals are swamped by data files, so pair them with a keyword);
  - OEIS (`oeis.org/search?q=d,i,g,i,t,s`);
  - HAL (`api.archives-ouvertes.fr`);
  - MathOverflow;
  - conference abstract archives (ICERM, Oberwolfach, BIRS) and talk pages of known players.
- **Record what was searched**, as in §2.8.

### 2.10 Survey candidate libraries to the file level (lesson from TauCeti, added 2026-12-14)

For any "not in Mathlib" item, a candidate library counts as surveyed only after:
- listing its whole source tree (`find … -name '*.lean'`);
- grepping the full tree for the item's key nouns. For the cross-cut case: crosscut, theta, Janiszewski, separat, filledHull, frontier;
- reading the `## Main results` docstring of every file that matches.

A README or a top-level directory summary is not enough. The first FORMALIZATIONS survey stopped at TauCeti's `PlaneSeparation/` and missed `Conformal/PrimeEnd/Crosscut/Decomposition.lean`, which already proves the general cross-cut decomposition. That cost a planned ~380-line port.

### 2.11 Check for an existing project replacement first (added 2026-12-14)

Before searching for a proof of a cited claim:
- read `docs/citations_hardening.md` and the line files it points to (for example `lines/L13/`);
- state in the report whether the project already has a replacement, and where.
