# Lemma BR: recurrence on finite sets puts A_C on the boundary of Gamma

Orchestrator note, 2026-12-13. Status: **refereed, PASS WITH FIX** (referee 8b, `docs/referee_8b.md`, d4db37c). The fix
(one-sided statement, Lemma BR' below, and covering in the reduction) is applied here.
Source of the idea: A. Bou-Rabee, "Integer superharmonic matrices on the F-lattice", Adv. Math. 436 (2024),
arXiv:2110.07556, sec. 1.2 (found by the librarian, `docs/library/MAXIMALITY.md`). He states it on the F-lattice;
below it is written out on Z^2 in the Annals conventions, with the burning (stable set) form of recurrence used in
`lines/L20/general_repair.md` and `docs/referee_8.md`.

## Conventions (Annals 1309.3267 v4, sec. 1)

- Delta g(x) = sum over the 4 neighbours y of x of (g(y) - g(x)).
- A in S^2 is integer superharmonic, A in Gamma, if some g : Z^2 -> Z has g(x) = (1/2) x^t A x + o(|x|^2) and
  Delta g <= 1 everywhere (Annals (1.2)).
- For a periodic pattern s = Delta g, a set Y is **stable** if n_Y(y) >= s(y) + 3 for every y in Y, where n_Y(y) is the
  number of lattice neighbours of y in Y. Equivalently Delta(g - 1_Y) <= 1 on Y.
- (a2) for a circle C, as the lower half of the main theorem uses it (`lines/L9/PROOF.md` sec. 0): A_C is not in
  int Gamma.

## Lemma BR' (one-sided; the form the main theorem uses)

The lower half of the main theorem uses (a2) as **m(C) not in int Gamma_3**, where Gamma_3 has one-sided witnesses:
Gamma_3 = {A : some w : Z^2 -> Z has Lap w <= 3 and w(x) >= (1/2) x^t A x - o(|x|^2)} (`lines/L9/PROOF.md` sec. 2,
`lines/L13/C1a_hessians.md` sec. 1). Annals' (1.2) is two-sided, and C1a_hessians only shows
Gamma_3 contains Gamma_Annals + I. So the lemma is stated one-sidedly (referee 8b, sec. 1(a)).

**Lemma BR'.** Let g : Z^2 -> Z with g(x) <= (1/2) x^t A x + o(|x|^2), and suppose no nonempty finite set Y in Z^2 is
stable for s = Delta g. Then for no delta > 0 is there an f : Z^2 -> Z with Delta f <= 1 and
f(x) >= (1/2) x^t (A + delta I) x - o(|x|^2).

**Proof.** Suppose such f and delta exist. Then g - f <= -(delta/2)|x|^2 + o(|x|^2), which tends to -infinity, so g - f
attains its maximum m, and Y = {g - f = m} is finite and nonempty. Let y in Y. Neighbours of y in Y contribute 0 to
Delta(g - f)(y), and since g - f is integer valued, neighbours outside Y contribute at most -1. So
Delta(g - f)(y) <= -(4 - n_Y(y)), and

    Delta g(y) <= Delta f(y) - 4 + n_Y(y) <= n_Y(y) - 3.

So n_Y(y) >= Delta g(y) + 3 for every y in Y. Y is a nonempty finite stable set, a contradiction. QED

**Corollary ((a2) in PROOF.md's form).** If g_C satisfies the hypotheses of Lemma BR' with A = A_C, then
m(C) = A_C + I is not in int Gamma_3.
*Proof.* If m(C) + delta I were in Gamma_3 with witness w, then f = w - e, with e(x) = x_1(x_1 - 1)/2 + x_2(x_2 - 1)/2
(Lap e = 2, Hessian I; the shift of C1a_hessians sec. 1), has Delta f <= 1 and
f >= (1/2) x^t (A_C + delta I) x - o(|x|^2) - O(|x|). This contradicts Lemma BR' with g = g_C. QED

Notes.
- No bound on Delta g, no periodicity and no infinite sets are used. Compare Annals Lemma 4.4 (`l.suffmax`), which
  assumes Delta g periodic, quantifies over infinite connected X, and proves the stronger maximality of Annals
  Thm 1.2 ("g >= g_C, Delta g <= 1 implies g - g_C bounded"). The main theorem never uses that stronger form
  (referee 8b).
- **Finiteness is essential.** Periodic co-infinite stable sets exist for 492 of the 498 circles with c <= 300
  (X = Z^2 minus (h + Lambda), h an interior vertex whose neighbours all have Lap <= 0; smallest: the diamond c = 12).
  This is also why arXiv v1 Lemma 8.5 is false as stated (referee 8b, sec. 2b; `analysis/referee_8/v1_checks.py`).
- Growth: Annals Thm 1.2 and (1.5) give g_C(x) - (1/2) x^t A_C x - b.x periodic, so g_C = (1/2) x^t A_C x + O(|x|).
  This is (a1)-level input, certified for c <= 600 by two integer-odometer constructions.

## Reduction to tile interiors (finite-set version of Theorem R step 2)

Hypotheses, all already inputs of Theorem R (`lines/L20/general_repair.md`, referee 8 sec. 2):
- (W1) s = Delta g_C equals 1 on the web (the union of tile boundaries of T_C + Lambda): remark after Annals
  Lemma 10.2, [cert] to c <= 600.
- (W2) the web is connected as a subgraph of the grid graph and infinite: from Thm 7.4 (tiling by discs), [cert] to
  c <= 1500.
- (Cov) covering: every vertex of Z^2 lies in the footprint of some tile of T_C + Lambda.
- (W3) a neighbour z of an interior vertex y of a tile T lies in foot(T) (both squares along yz are in T). This
  follows from the definitions (referee 8b: it is not an extra hypothesis).
- (R_T) no nonempty set Y in int T is stable, for every tile T of T_C + Lambda (by periodicity, Annals (1.5), it
  suffices for T = T_C).

**Claim.** Under (W1), (W2), (Cov), (W3) and (R_T), no nonempty finite Y in Z^2 is stable for s = Delta g_C.

**Proof.** Let Y be finite and stable. If y in Y lies on the web, then s(y) = 1 by (W1), so n_Y(y) >= 4: all four
neighbours of y are in Y, in particular its web neighbours. By (W2) every web point is then in Y, so Y is infinite, a
contradiction. So Y avoids the web, and by (Cov) Y is contained in the union of the tile interiors. For y in Y in
int T, every neighbour of y in Y is in foot(T) by (W3) and off the web, so in int T. So Y meets int T in a stable set,
which is empty by (R_T). Hence Y is empty. QED

## Consequence (referee 8b, sec. 1(b)-(c))

(a2) for a circle C follows from (R_T), (W1), (W2), (Cov), Lambda-periodicity of Delta g_C, and
g_C <= q_{A_C} + o(|x|^2). **Annals Lemma 4.4, the infinite-X reduction, and Delta g_C <= 1 drop out of (a2).**
(Delta g_C <= 1 stays an (a1) input.) The open part of the general-circle proof, (R_T) for every circle (via Lemma A
and G0-G5), is unchanged: Lemma BR' shortens the trust base but does not close the gap.

Ford and diamond. Both repairs prove (R_T) for arbitrary subsets of the tile interior ((IR_q) in
`lines/L13/C1a_ford_repair.md`; Lemma D in `analysis/diamond_orch/DIAMOND.md`), so they plug into Lemma BR' directly.
- Ford then needs: (IR_q); Annals Lemma 4.2, first clause (Lap periodic, = 1 on the tile boundary); covering and web
  connectivity of the L_pq-translates of [0,q]^2 (elementary: rows of q x q squares shifted by q_1); growth from the
  Lemma 4.1 translation rules. No longer needed: Lemma 4.4, both Prop. 4.3 reductions, Lemma B.
- Diamond then needs: Lemmas D0 and D; the web clause of Lemma 4.6, covering and web connectivity (referee 7);
  "all four neighbours of a point of T_k^0 lie in T_k" (proof of D0), which plays the role of (W3); growth from the
  Lemma 4.5 rules. No longer needed: Lemma 4.4, reduction 1, D-F3.
