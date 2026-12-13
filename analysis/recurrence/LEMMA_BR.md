# Lemma BR: recurrence on finite sets puts A_C on the boundary of Gamma

Orchestrator note, 2026-12-13. Status: written out by the orchestrator, **not yet refereed** (sent to referee 8).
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

## Lemma BR

Let g : Z^2 -> Z with g(x) = (1/2) x^t A x + o(|x|^2). Suppose no nonempty finite set Y in Z^2 is stable for
s = Delta g. Then A is not in int Gamma.

**Proof.** Suppose A in int Gamma. Then A + delta I in Gamma for some delta > 0, so there is f : Z^2 -> Z with
Delta f <= 1 and f(x) = (1/2) x^t A x + (delta/2)|x|^2 + o(|x|^2). Then g - f = -(delta/2)|x|^2 + o(|x|^2) tends
to -infinity, so g - f attains its maximum m, and Y = {g - f = m} is finite and nonempty. Let y in Y. Neighbours of y
in Y contribute 0 to Delta(g - f)(y), and since g - f is integer valued, neighbours outside Y contribute at most -1.
So Delta(g - f)(y) <= -(4 - n_Y(y)), and

    Delta g(y) <= Delta f(y) - 4 + n_Y(y) <= n_Y(y) - 3.

So n_Y(y) >= Delta g(y) + 3 for every y in Y. Y is a nonempty finite stable set, a contradiction. QED

Notes.
- No hypothesis Delta g <= 1, no periodicity, and no infinite sets are used. Compare Annals Lemma 4.4 (`l.suffmax`),
  which assumes Delta g periodic and quantifies over infinite connected X, and proves the stronger "maximal"
  property of Theorem 1.2. The lower half needs only "not in int Gamma".
- The construction gives g_C with g_C(x) - (1/2) x^t A_C x - b.x L_C-periodic (Annals Thm 1.2 and (1.5); in the
  project this is cited input (a1), and certified for c <= 600 by two integer-odometer constructions). So
  g_C = (1/2) x^t A_C x + O(|x|), and Lemma BR applies to g_C.

## Reduction to tile interiors (finite-set version of Theorem R step 2)

Hypotheses, all already inputs of Theorem R (`lines/L20/general_repair.md`, referee 8 sec. 2):
- (W1) s = Delta g_C equals 1 on the web (the union of tile boundaries of T_C + Lambda): remark after Annals
  Lemma 10.2, [cert] to c <= 600.
- (W2) the web is connected as a subgraph of the grid graph and infinite: from Thm 7.4 (tiling by discs), [cert] to
  c <= 1500.
- (W3) no grid edge joins interior points of two different tiles (referee 8 sec. 2, by hand: the two squares along
  such an edge would lie in both tiles).
- (R_T) no nonempty set Y in int T is stable, for every tile T of T_C + Lambda (by periodicity, Annals (1.5), it
  suffices for T = T_C).

**Claim.** Under (W1)-(W3) and (R_T), no nonempty finite Y in Z^2 is stable for s = Delta g_C.

**Proof.** Let Y be finite and stable. If y in Y lies on the web, then s(y) = 1 by (W1), so n_Y(y) >= 4: all four
neighbours of y are in Y, in particular its web neighbours. By (W2) every web point is then in Y, so Y is infinite, a
contradiction. So Y avoids the web, i.e. Y is contained in the union of the tile interiors. For y in Y in int T, every
neighbour of y in Y is off the web, so in some tile interior, and by (W3) in int T. So Y meets int T in a stable set,
which is empty by (R_T). Hence Y is empty. QED

## Consequence

(a2) for a circle C follows from (R_T), (W1), (W2), (W3) and the growth of g_C. **Annals Lemma 4.4 is no longer
needed**, nor the infinite-X form of Theorem R step 2. The open part of the general-circle proof, (R_T) for every
circle (via Lemma A and G0-G5), is unchanged: Lemma BR shortens the trust base but does not close the gap.

The Ford and diamond repairs use Lemma 4.4 plus two reductions to reach statements about finite sets inside one tile.
With Lemma BR and the reduction above, those same finite statements should suffice, and Lemma 4.4 drops out there too.
This is for the referee to confirm, including that (W1)-(W3) hold in the Ford and diamond settings.
