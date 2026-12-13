# Links for the user to try personally (three hard-to-get sources)

Librarian, 2026-12-13. I checked each URL from this container with curl. Tags:
- [reached: open full text]
- [reached: landing page, paywalled or login]
- [catalogue record only]
- [could not reach: blocked or 404]: blocked FROM HERE (bot check or proxy). These usually work in a normal browser.

## 1. Le Borgne & Rossin, "On the identity of the sandpile group", Discrete Math. 256(3) (2002) 775-790, published version

- https://doi.org/10.1016/S0012-365X(02)00347-3 [reached: DOI redirect] Resolves to the ScienceDirect article page.
- https://www.sciencedirect.com/science/article/pii/S0012365X02003473 [could not reach: blocked (HTTP 403 bot check)]
  - The publisher page. OpenAlex marks this article **"bronze" open access**, with pdf_url https://www.sciencedirect.com/science/article/pii/S0012365X02003473/pdf.
  - Elsevier's open archive for older Discrete Math issues means the PDF should download free in a browser. **Try this first.**
- https://hal.science/hal-00016377 (file: https://hal.science/hal-00016377/document) [reached earlier: open full text; now bot-gated from here]
  - The HAL record carries the DM 2002 citation, but the file is the French LaCIM-style text (q >= p(2+3 sqrt2)/2).
  - HAL API: **version 1 only**; there is no v2.
- https://hal.science/hal-00308113 [catalogue record only, via the HAL API: submitType "notice", no file] A second HAL record for the same DM article (authors "Yvan Le Borgne, D. Rossin"), metadata only.
- https://www.researchgate.net/publication/220184868_On_the_Identity_of_the_Sandpile_Group [could not reach: 403] The ResearchGate entry; it may offer "request full text" from the authors.
- https://dblp.org/rec/journals/dm/BorgneR02.html [could not reach: bot check] The DBLP record. The URL is my guess from DBLP's key pattern; it is not confirmed.
- **Author pages to try** (not checked here): Yvan Le Borgne (LaBRI, Bordeaux) and Dominique Rossin (LIX, École polytechnique) personal pages, or e-mail the authors.

## 2. O. Marguin, PhD thesis (Lyon, 1997)

- **Title as cited in the literature:** "Application de méthodes algébriques à l'étude algorithmique d'automates cellulaires et à l'analyse par ondelettes", PhD, Université Claude Bernard Lyon 1, 1997.
  - Source: the bibliography quoted in `docs/literature.md`, and a ResearchGate citation record.
  - A ResearchGate record also lists a **1992** thesis with the title truncated before "et à l'analyse par ondelettes", whose abstract mentions reversible cellular automata and linear sandpiles. **The date conflicts (1992 vs 1997); unresolved.**
- https://math.univ-lyon1.fr/~mizony/seminaireME.html [could not reach: proxy failure from here; found by web search]
  - A Lyon 1 seminar listing. The search snippet shows Olivier Marguin giving talks on this wavelet/cellular-automata topic and separately on "états stables des tas de sable".
  - Possible lead to the author and his supervisor.
- https://theses.fr/ — search "Marguin" [could not reach: proxy failure]. The national thesis catalogue, which covers theses defended since 1985. **Try in a browser:** https://theses.fr/?q=Marguin
- https://www.sudoc.abes.fr/ — search author "Marguin, Olivier" [not attempted from here]. The SUDOC union catalogue would give the library holdings (BU Lyon 1, Doua), shelf marks and possibly a microfiche.
- **HAL / TEL:** the HAL API (authLastName_s:Marguin) returns **no Olivier Marguin record** (56 hits, all other people). So there is no TEL copy.
- https://www.researchgate.net/publication/386622536_Structure_of_some_sand_pile_model [could not reach: 403] Title from web search only. It may be a Marguin item ("Structure of some sand pile model"), unverified.
- **Not found:** the supervisor, any LIP / ENS Lyon research report (RR-97-xx) by Marguin, any arXiv paper by O. Marguin, and any source quoting "1.369". The value p/q > 1.369 attributed to the thesis could not be traced to any online text.
- **Suggestion:** a BU Lyon 1 inter-library loan, or an e-mail to the Institut Camille Jordan / LIP archives.

## 3. Andrea Sportiello's ansatz for the sandpile identity on the square

- https://icerm.brown.edu/programs/sp-s15/w3 [reached: open program page]
  - ICERM "Limit Shapes" workshop (Spring 2015, workshop 3). The schedule data on the page lists "Andrea Sportiello, Université de Paris XIII (Paris-Nord): The limit shape of the Abelian Sandpile identity", 14 April 2015 (scheduleId 327).
  - ICERM's video archive (https://icerm.brown.edu/video_archive/ [reached]) may host the recording.
- https://mediacapture.brown.edu:8443/ess/echo/presentation/04785061-9244-4e81-9437-88896dd4d459 [could not reach: port 8443 not reachable from here] **The video of the talk**, linked from Igor Pak's video list. Try in a browser; it may need an old Echo360 player.
- https://www.math.ucla.edu/~pak/lectures/Math-Videos/comb-videos.htm [reached: open page] Igor Pak's combinatorics video collection: "Andrea Sportiello, The limit shape of the Abelian Sandpile identity, ICERM, Apr 14 2015", with the link above. No slides listed.
- https://mathinstitutes.org/videos/videos/364 [could not reach: 404] A search result claimed the talk was in the math-institutes video database; this URL is dead.
- http://mathstat.helsinki.fi/mathphys/sokal/abstracts/sportiello.html [could not reach: 503] A Helsinki (Sokal workshop) abstract: "The identity of the Abelian Sandpile Model", Sportiello (LIPN, Paris 13). The snippet says the identity shows "convergence to a peculiar fractal shape". Undated, no slides.
- https://lipn.univ-paris13.fr/~sportiello/ [reached: redirect page] It redirects to index_ita.html, which returns 404. **The homepage appears broken or moved.** Try the LIPN staff directory (Université Sorbonne Paris Nord).
- https://pi.math.cornell.edu/~levine/apollonian-slides.pdf [reached: open full text] Levine's slides "Apollonian structure in the abelian sandpile". They list "Limit shape 2: Identity element of the sandpile group of an n x n square grid: Le Borgne-Rossin 2002. Sportiello 2015+". There are no details of the ansatz.
- https://par.nsf.gov/servlets/purl/10203121 [reached: open full text] The NSF-PAR copy of Pegden-Smart, "Stability of patterns". It mentions "The ansatz of Sportiello [17]" and the "perfect Sierpinski" n = 3^m sandpiles.
- https://csauthors.net/andrea-sportiello [reached] A publication list (about 17 papers, 2006-2024). It shows no paper stating the identity ansatz.
- **Not found:** written slides, an arXiv preprint, an Oberwolfach report, or any IHP/CIRM/Milan/Florence seminar abstract stating the ansatz or a constant for the central square. **The ICERM video is the only primary source located.**
