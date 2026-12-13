# Library: existence of integer superharmonic representatives for A_C, avoiding Annals secs. 9-10

Request: orchestrator, 2026-12-13. Librarian.
- Sources: local full texts of arXiv:1309.3267 v1 and v4, 1208.4839v2, 1708.09432v2, 2110.07556v2, 1909.07849v2 and 2007.05792v2, plus the grep of all 54 arXiv citers of LPS from earlier rounds.
- Quotes are short and verbatim.

## Bottom line

- **No published proof covers all circles C of the band packing without Annals secs. 9-10.**
- What does exist independently:
  - **(a)** explicit closed-form odometers for the **Ford and diamond circles** (Annals Sec. 4; v1 Sec. 2), with Lap <= 1 proved directly from a closed formula, not from Lemma 10.2/10.3;
  - **(b)** GAFA's **finite decision procedure** (Lemmas 3.1, 3.3, 3.4). It decides "A in Gamma" for any single rational A by stabilisation on a torus, and is self-contained apart from GAFA Sec. 2. So A_C in Gamma can be **certified circle by circle by computation**, for any finite list of circles.
- No closure or density argument giving all cones at once was found.

## (1) LPS GAFA (arXiv:1208.4839v2)

- **What it proves itself.**
  - Sec. 2: Prop. 2.1 (abelian toppling bound), Prop. 2.2 (min of supersolutions), Prop. 2.3 (Least Action Principle), Prop. 2.4.
  - Sec. 3:
    - "Lemma 3.1. A in Gamma if and only if the configuration Delta^1 ceil(q_A) is stabilizable, where q_A(x) := 1/2 x^t A x". The proof is two lines from the LAP.
    - "Lemma 3.3. If A has entries in (1/n)Z for a positive integer n, then Delta^1 ceil(q_A) is 2n-periodic."
    - "Lemma 3.4. An n-periodic configuration eta is stabilizable if and only if it is stabilizable on the torus T_n = Z^2/nZ^2." A self-contained proof is given ("It can be proved by appealing to [12, Theorem 2.8] ..., but we give a self-contained proof").
    - Algorithm (p. 10-11): "compute s = Delta^1 ceil(q_A) on the appropriate torus, and check if this is a stabilizable configuration ... topple vertices with >= 4 chips until either reaching a stable configuration, or until every vertex has toppled at least once, in which case Proposition 2.4 implies that s is not stabilizable."
    - Fact 3.5: tr A < 2 and A rational imply A in Gamma. Fact 3.6: tr A > 3 implies A not in Gamma.
    - Remark: c_0(a,b) = 2 on a in 2Z, "with additional work", unproved.
- **What it takes from the Annals paper.** Thm 1.2 (Gamma-bar = P-down) is cited from [17]. GAFA constructs no circle odometers. Its Sec. 7 (Apollonian triangulations, Thm 7.2) assumes the Hessians are in Gamma-bar.
- **Use for the project.** For each circle C whose A_C you need, run the torus test on Delta^1 ceil(q_{A_C}) with period 2n, where A_C has entries in (1/n)Z.
  - A stable outcome certifies A_C in Gamma (GAFA normalisation, cutoff 3), independent of Annals secs. 9-10.
  - Cost: the torus is (2n)^2 with n the denominator of A_C, which grows like the curvature. That is fine for the curvatures 12/28/52/76/148 seen in FINDINGS, and for any finite certified list.
  - It does not cover infinitely many circles.
  - Normalisation check: GAFA's Gamma uses Delta^1 u <= 3. The Annals one uses Delta g <= 1 (shift by I).
- **Independent of Annals 9-10: yes**, for any finite list of rational matrices.

## (2) Annals arXiv v1 (Sept 2013): Laplacian rule

- **v1 Lemma 8.3** (= v4 Lemma 10.2) and **v1 Lemma 8.4** (= v4 Lemma 10.3) state the same rule, Delta g_C0(x) = 3 - k - 1_{c(T)}(x).
- **Proof structure in v1, same route as v4.**
  - Induction on tile area, through the tile-odometer adjacency types (left-lattice, right-lattice, subtile-lattice) and the double decomposition of T_1^+-.
  - Lemma 8.3 base case: "the statement can be checked by hand; it is sufficient to check for the circle (1, 1)". The inductive step passes to a subodometer h' with N-bar(x) inside T(h') U T(h_2), then cites the adjacency Lemmas 7.5/7.7.
  - Lemma 8.4:
    - Case "x != c(T_0), k = 2": via Def. 7.2 and Lemma 8.3.
    - The subcase x in dT_1^+ intersect dT_1^-: via the Q/S decomposition of Claim 5.5.
    - Case x = c(T): reduced to a Ford computation using g^+_pq(x - (q,q)) = g^-_pq(x) - (p,p).x + p^2.
  - **The k = 3 case is not treated explicitly in v1.** v4 adds it ("First consider the case where k = 3 ...").
  - v1 notes: "cases 4 and 5 arise in the initial decomposition only for the cases covered in Section 2 ... we do not recheck the conditions; they are included just for completeness."
- **Assessment:** not independent. It is the same induction with fewer cases written out, so any defect L23 found in v4's Lemma 10.2/10.3 cases is at least as present in v1.

## (3) Citers

- **Pegden-Smart 1708.09432:** cites Annals Props. 7-8 for the odometers. Its own Sec. 4 builds the (0,1)^2 cutoff-2 solution from [11] (GAFA) and [12] (Annals). No new existence proof.
- **Bou-Rabee 2110.07556 (F-lattice):** constructs odometers on the **F-lattice** only (hyperbola family M(n,d), Thm 1.3), by a new recursion with boundary strings and pseudo-square tiles (Beauquier-Nivat, Prop. 4.1). Not applicable to Z^2 circles. The method is independent of Annals, but the lattice is different.
- **Bou-Rabee 1909.07849:** uses Gamma as a black box. No odometer construction.
- **Melchionna 2007.05792:** works with A in Gamma^+ "for a certain set of 2x2 symmetric matrices Gamma^+", using the LPS odometers. No new existence proof.
- **Kalinin-Shkolnikov (1502.06284, 1509.02303, 1711.04285):** constant background 3 only (solitons). No circle odometers.
- **All other citers** (grep over 54 arXiv full texts on 2026-12-12/13): none constructs Z^2 circle odometers.

## (4) Computer-assisted or alternative constructions

- **Annals Remark 10.4 + appendix + supplementary code.**
  - "The appendix lists all such patterns associated to circles in B of curvature 1 <= c <= 100." The arXiv version includes a larger appendix, and Matlab/Octave code is on Pegden's site and arXiv (Annals Sec. 1.5).
  - The authors warn: "there is no guarantee in general that the function so constructed is integer valued". So these patterns are generated by the (now questioned) Lemma 10.3 rule. They are not certificates.
  - However, for any listed pattern one can integrate it and check integrality, Delta <= 1 and the periodicity (1.5) directly. That is a finite certificate per circle, equivalent in strength to GAFA's torus test.
- **Caracciolo-Paoletti-Sportiello / Paoletti thesis Ch. 5:** an experimental protocol generating "backgrounds" recursively (string/background duality, Thm 10). No proof that the backgrounds are Delta of integer odometers with Delta <= 1. LPS (Annals Sec. 1.4) only "believe" that they coincide with the Delta g_C.
- **Sportiello ICERM 2015 ("The limit shape of the Abelian sandpile identity"), cited by Pegden-Smart [17]:** no written version found (as in earlier rounds).
- **Not found:** any fractal or IFS construction of the integer odometers, or any density/closure argument such as "Gamma-bar is closed and contains a dense set of peaks". Note that Ford and diamond peaks are not dense in the packing.

## Suggested route (mine)

- For the upper bound, if the project only needs A_C in Gamma-bar for an **explicit finite set** of circles, plus Ford and diamond families:
  - certify each of the finite set with GAFA's torus test (an independent, simple, finite computation; it could also be done by a reflective checker in Lean);
  - cite Annals Sec. 4 closed forms for the Ford and diamond families (Lemmas 4.1-4.2 / v1 2.1-2.2).
- If infinitely many general circles are needed (the full gasket fill), nothing in print avoids Annals secs. 9-10.
