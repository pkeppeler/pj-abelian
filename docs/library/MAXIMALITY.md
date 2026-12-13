# Library: other proofs of maximality / "A_C lies on dGamma" (LPS Annals Prop. 4.3, Lemma 10.5)

Request: orchestrator, 2026-12-13. Librarian.
- Sources: local full texts of arXiv:1309.3267 v1-v4, 1208.4839v2, 1708.09432v2, 2110.07556v2 and 1909.07849v2, plus a grep of all 54 arXiv-available citers of LPS GAFA/Annals (list in `docs/literature_apollonian.md`).
- Quotes are short and verbatim, apart from line breaks.

## Bottom line

- **No independent published proof of maximality for general circles was found.** GAFA and Pegden-Smart cite the Annals paper for it.
- **No erratum acknowledges Prop. 4.3 / Lemma 10.5.** The only acknowledged corrections concern the toppling cutoff.
- **Two things are useful, though.**
  1. **arXiv v1 of the Annals paper (Sept 2013) has a different maximality argument** for both Ford circles and general circles. v2 (May 2014) replaced it with the Claim-based induction that survives into v4. The v1 argument is a sketch, but its structure ("every point has >= 2 neighbours inside, yet every cycle meets the tile boundary") is close to the project's Lemma A.
  2. **You may not need maximality at all.** For "A_C in dGamma", *recurrence* of g_C suffices. Bou-Rabee proves exactly this implication and uses it for the F-lattice (Adv. Math. 2024), where maximality fails. Recurrence is a finite-set burning condition, which is the "no nonempty finite stable set" form the project already works with (referee_8, "Stability and Dhar").

## (1) LPS GAFA (arXiv:1208.4839v2): relies on Annals for maximality

- p. 3-4: "In the companion paper [17], a function g_A ... is constructed ... Moreover, the functions g_A are maximally stable, in the sense that g >= g_A and Delta^1 g <= 1 implies that g - g_A is bounded. By adding x_1^2 to each such g_A and M(2,0,2) to each A, this construction from [17] gives the following theorem: Theorem 1.2 ([17]). Gamma-bar = P-down."
- What GAFA proves itself (Sec. 3, p. 11):
  - Lemma 3.1: A in Gamma iff Delta^1 ceil(q_A) is stabilizable.
  - Lemmas 3.3-3.4: the torus reduction.
  - Facts 3.5/3.6: tr A < 2 implies A in Gamma; tr A > 3 implies A not in Gamma.
  - "With additional work, but without requiring the techniques of [17], the above results can be used to show that c_0(a,b) = 2 for all a in 2Z and b in R, confirming Theorem 1.2 along the vertical lines x = a for a in 2Z."
- **Independent of Annals Prop. 4.3 / Lemma 10.5: only for the vertical lines a in 2Z, and only as a remark ("additional work", no proof given).** Nothing for circle peaks.

## (2) Pegden-Smart, "Stability of patterns" (arXiv:1708.09432v2): reuses Annals

- Sec. 2.4: "The main theorem from [12] states that Gamma is the closure of its extremal points and that the set of extremal points has a special structure." Here [12] is the Annals paper.
- Prop. 7 ([12]): Gamma^+ := {P in Gamma : there is eps > 0 such that P - eps I <= B in Gamma implies B <= P}, and A in Gamma iff A = lim A_n with A_n <= P_n in Gamma^+.
- Prop. 8 ([12]) lists properties of the odometers (periodicity, tile T, ...).
- Both are cited without proof. **Not independent.**
- Sec. 2.5, the only correction to the Annals paper mentioned anywhere: "the published version of the paper [12] is inconsistent in its use of the cutoff, so that in a few places, a value of 2 appears where 0 would be correct; this inconsistency has been corrected in the arXiv version of the paper." This is unrelated to Prop. 4.3 / Lemma 10.5.

## (3) Errata, versions, author pages

- **arXiv 1309.3267 submission history:** v1 12 Sep 2013 (82 KB); v2 22 May 2014; v3 9 Feb 2017; v4 17 Jul 2017. The comment field of the latest version reads "56 pages, many figures. Typo in T1.1 corrected (2 -> 0)". This is the cutoff typo above.
- **No erratum or corrigendum found** in the arXiv comments or in any citing paper. I grepped all 54 arXiv citers for `erratum|corrigendum|gap in the proof|error in|incorrect|Proposition 4.3|Lemma 10.5`. The only hits are those papers' own Prop. 4.3 / Lemma 10.5, unrelated.
- Author web pages were not checked individually. The arXiv version is what the authors point to (per Pegden-Smart Sec. 2.5).
- **The version history matters.** The text of v3 and v4 is identical for Prop. 4.3 and Lemma 10.5. v2 already has the same Claim, as Prop. 3.3 and Lemma 9.4.
- **v1 differs:**
  - **v1 Prop. 2.3 (Ford).** Maximality argument: assume X infinite connected with Delta(g + 1_X) <= 1 and X-bar = Z^2 \ X connected. Then X-bar lies in an L_pq-translate of [1, q-1]^2. "We claim that X-bar must be contained in the interior of one of the E_i", by a case analysis on points lying in exactly 2, 3 or 4 of the E_i boundaries. Then "Since X-bar is contained in the interior of one of the E_i, we can pass recursively to the corresponding parent. Eventually, we find ourselves in the case q = 1".
    - Note: there is no Claim with the hypothesis "(Y \ [1,q-1]^2) meets at most one E_i". v1 simply asserts that X-bar is inside one E_i.
    - **Check whether your q = 3 counterexample also breaks v1's "X-bar inside one E_i" step.** If it is a set straddling an E_i boundary with no witness, then v1's case analysis is incomplete in the same way.
  - **v1 Lemma 8.2 (maximality criterion).** "If g : Z^2 -> Z is superharmonic and, for every non-empty and coinfinite set X, there is a vertex x in X such that Delta g(x) - Delta 1_X(x) > 1, then g is maximal." The proof takes X = {h - g = min}. This is the finite/coinfinite "no stable set" criterion. It differs from v4 Lemma 4.4, which uses infinite connected X.
  - **v1 Lemma 8.4.** The interior Laplacian rule Delta g_C0(x) = 3 - k - 1_{c(T)}(x), where k is the number of subtile boundaries through x. This is the same content as v4 Lemma 10.3.
  - **v1 Lemma 8.5 (general circles), whole argument.**
    - "If X is not contained in T \ dT for some T ... there is a point x in X such that Delta g_C(x) = 1 and Delta 1_X(x) < 0. Thus, we may assume X in T_C \ dT_C."
    - "If X in T_i^+- \ dT_i^+- for some i, then we conclude by induction (knowing that g_Ci is maximal)."
    - "Otherwise, if X does not satisfy the requirement ..., then any y in Y = X \ U(T_i^+- \ dT_i^+-) has at least 2 lattice neighbors in Y, considering the two cases of Lemma 8.4. This contradicts that X does not intersect dT_C, since all cycles of T \ U(T_i^+- \ dT_i^+-) intersect dT."
    - **Assessment:**
      - It is a different route from v4's Claim. It is a one-paragraph sketch.
      - It needs (a) the "each point of the web part of X has >= 2 neighbours in it" count and (b) "every cycle of the web inside T meets dT". (b) is a tree/forest statement; compare the project's Lemma A, steps 3-4: Sigma is a forest, and leaves.
      - It does not obviously handle X that is partly inside subtile interiors and partly on the web; the v1 text silently assumes the case split is exhaustive.
      - So it is **not an independent complete proof**. It is, however, a prior appearance of the forest/cycle idea, which may be worth citing as the authors' original route.

## (4) Citing works that reprove or generalise

- **A. Bou-Rabee, "Integer superharmonic matrices on the F-lattice", Adv. Math. 436 (2024) 109400; arXiv:2110.07556v2. The most relevant hit.**
  - Different lattice. On the square lattice it summarises LPS's maximality proof but does not reprove it: "Levine-Pegden-Smart showed that their constructed odometers were maximal using the fact that their Laplacians have a 'web of 0s', an infinite connected subgraph of 0s." On the F-lattice "there is no such web ... and no hyperbola odometer is maximal."
  - His route to the boundary uses recurrence. Sec. 1.2, after Thm 1.3:
    - "integer superharmonic matrices with odometers are on dGamma_F. Indeed, if g were recurrent but not on the boundary of Gamma_F there would exist an integer superharmonic f >= g + delta|x|^2 for some delta > 0. However, on the boundary of a lattice ball of radius n, B_n, sup_{dB_n}(g - f) <= -n delta for all n sufficiently large, contradicting the definition of recurrent".
    - Recurrent (Sec. 1.1, eq. (3)): for every integer superharmonic f and finite strongly connected X, sup_X(g - f) <= sup_{dX}(g - f).
  - Recurrence is checked by burning: "Proposition 6.2. [HLM+08] An integer superharmonic function g is recurrent if and only if every nonempty induced subgraph of the F-lattice is allowed for s := Delta g + 1", where H is allowed if some vertex v has s(v) >= in-degree of v in H.
    - HLM+08 is Holroyd, Levine, Mészáros, Peres, Propp, Wilson, arXiv:0801.3306.
    - The two definitions are equivalent by "[BR21, Proposition 3.3]", the sandpile maximum/comparison principle in Bou-Rabee, Ann. Probab. 49 (2021); arXiv:1909.07849. I checked that Prop. 3.3 there is the stable/recurrent maximum and comparison principle.
  - **Relevance:** the argument is lattice-independent. On Z^2 it says: if g_C (with Hessian A_C and Delta g_C <= 1) is recurrent, then A_C is in dGamma. Recurrence needs a burnable vertex only in every **finite** nonempty set. Maximality (no infinite stable set) is not needed for the boundary statement.
  - **Caveat:** this gives "A_C on dGamma" (what PROOF.md's C1(a) actually needs, per lines.md L13 item 3). It does not give the full Annals Thm 1.2 (Gamma-bar = closure of the union of cones), which also needs the covering. Also the recurrence test still has to be proved for all finite sets in a periodic pattern, which is the same combinatorial core, but without the infinite-X reduction and without the Claim's extra hypotheses.
- **Kalinin-Shkolnikov (1502.06284, 1711.04285), Lang-Shkolnikov, Melchionna, Kaiser, Bou-Rabee 1909.07849 / 2009.05968, Chen-Kudler-Flam (1807.08748):** they use the Annals results (or not at all) and do not reprove maximality. Full-text grep; nothing found.
- **"Chen-Kalinin sandpile tropical":** I found no such paper among the citers or on arXiv. Nearest: Kalinin-Prieto, "Some statistics about Tropical Sandpile Model" (arXiv:1906.02802), which is unrelated to maximality.
- **Theses:** none located that reprove the Annals result. Not exhaustively searched; Pegden's and Smart's students were not enumerated.

## (5) Characterisation of Gamma independent of Annals Sec. 10

**Not found.** The only partial independent statements are:
- GAFA's vertical-line remark (c_0 = 2 on a in 2Z), unproved there.
- GAFA Lemmas 3.1-3.4, which give a finite torus test deciding A in Gamma for each fixed rational A.
  - This can certify individual non-memberships A_C + eps I not in Gamma (trace or stabilizability on a torus) for specific rational eps.
  - It cannot certify the boundary statement for all eps > 0 without an extra argument.

## Suggested next steps (mine)

1. Run the project's q = 3 counterexample against v1's Prop. 2.3 step ("X-bar must be contained in the interior of one of the E_i") to see whether the v1 route also fails there.
2. Consider replacing "maximal" by "recurrent" for C1(a). Bou-Rabee's 6-line argument, transposed to Z^2, plus a burning certificate over finite sets in the tile, may close the general-circle case without the Claim's extra hypotheses. The project's "no nonempty finite stable set" formulation (referee_8, "Stability and Dhar") is already this condition.
