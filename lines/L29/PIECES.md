# L29: the exact grid from piece-level equations

Branch `claude/line-L29-pieces`. Labels: **[proved]** (argument given here), **[cert]** (exact integer computation,
every cell compared with a verified identity), **[measured]**, **[conjecture]**.

Conventions as L1/L15: quarter = rows 0..Hq-1, cols 0..Wq-1 of the W x H grid, reflection-symmetric, sink outside;
X = col + 1, Y = row + 1, L = W + 1; Lap U(p) = sum of the 4 neighbours - 4 U(p) (sink = 0); U* is the least integer
function with Lap U <= 3 ("admissible"), and e = Lap U* is the identity.

## SUMMARY (milestone 1)

SUMMARY_PLACEHOLDER

## 1. The system and what is proved about it

**Data.** A *version* v is an integer function F_v on Z^2 (in practice: quadratic + LPS periodic pattern of one
Hessian A, any lattice translate t of the pattern, any integer linear part m) with a *domain* D_v (a set of cells)
and ONE integer unknown k_v (its constant). A set R of *free cells* carries one integer unknown g_p each. Every cell is
covered by some domain or by R. Parameters theta = (k, g); the generated function is

    G_theta(p) = min( { k_v + F_v(p) : p in D_v }  U  { g_p : p in R } ).

theta is *admissible* if G_theta is (Lap G_theta <= 3 everywhere, sink = 0). Sub-patches, kink lines and sub-patch
splits are not separate unknowns: several versions of one piece share a domain and the min decides where each holds.

**Lemma 1 [proved].** G_{theta ^ theta'} = G_theta ^ G_theta' (componentwise min commutes with the min over versions),
and the min of two admissible functions is admissible (at p, if f attains the min, the neighbours of min(f, h) are
<= those of f, so Lap min(f, h)(p) <= Lap f(p)). So the admissible set A is closed under ^.

**Lemma 2 [proved].** theta in A implies G_theta >= U* (least action), hence k_v >= c_v := max_{D_v} (U* - F_v) and
g_p >= U*(p). So A is bounded below; if A is nonempty it has a least element theta* (take, for each of the finitely
many coordinates, an element of A attaining the coordinate's minimum, and their ^).

**Theorem 3 (exactness criterion) [proved].** Put theta_env = (c, U*|R). Then

    G_{theta*} = U*   <=>   for every cell p not in R:  min_{v : p in D_v} (F_v(p) + c_v) = U*(p),

and in that case theta* = theta_env: every version's constant is k*_v = c_v, the least constant that puts F_v above U*
on its domain. Proof. (<=) G_{theta_env} = U* is admissible, so theta* <= theta_env and G_{theta*} <= U*; Lemma 2
gives >= and theta* >= theta_env. (=>) G_{theta*} = U*, so Lemma 2 gives theta* >= theta_env, hence
G_{theta_env} <= U*; and G_{theta_env} >= U* by the choice of c.
The criterion is evaluated from U* in O(#pairs) operations without solving anything (`psys.criterion`); it is how
domain policies are scanned below. Free cells never violate it, and a version can only fail it on non-free cells.

**Theorem 4 (solving without U*) [proved].** need_theta(p) := ceil((sum_{q~p} G_theta(q) - 3)/4). The map
Phi(theta) = theta v N(theta), N(theta)_p = need_theta(p) on R, N(theta)_v = max_{p in D_v} (need_theta(p) - F_v(p)),
satisfies (a) theta <= theta* => Phi(theta) <= theta*; (b) Phi(theta) = theta <=> theta in A. Hence from any
theta0 <= theta* the iterates increase, stay below theta*, stop after finitely many steps (each non-final step raises a
coordinate by >= 1, all are bounded by theta*), and stop exactly at theta*.
(a): G* := G_{theta*} >= G_theta, so 4 G*(p) >= sum G*(q) - 3 >= sum G_theta(q) - 3, i.e. G*(p) >= need_theta(p); every
term of the min defining G*(p) is >= G*(p). (b): need(p) <= G(p) <=> Lap G(p) <= 3.
A valid start: U* >= u_R, Lap u_R = 3 (reals), u_R = 0 on the sink (U* - u_R is superharmonic and vanishes on the sink),
and theta0 = (max_{D_v} (floor(u_R) - 1 - F_v), floor(u_R) - 1) <= theta_env <= theta*. The continuum V of L14 is also
below U* at every width tested [measured, L14]; starting from it is allowed because the end result is checked anyway.
Implementation: `psys.System.solve` (numpy) and `lsys.c` (same Jacobi iteration in C; identical iterates).

**Corollary 5 (no hidden global mode) [proved].** The least solution of the system is unique, and when the
criterion holds it IS the identity. So "the system does not determine the data" cannot occur: two different
admissible data sets can exist, but only one is least, and least action selects it. What can fail is the modelling
(the family does not contain U*), which the criterion detects. In particular the "one global vertical mode tied to
c(W)" of L15 and the +-1-2 sub-patch ambiguity of L18 are not extra information for this system; they are outputs.
They are free only for LOCAL rules (one parent, one cusp), which do not see the global least-action constraint.

**Lemma 6 (undercut sets reach the sink) [proved].** Let F be an integer function with Lap F <= 3 on Z^2 (any
version function). Every 4-connected component C of N_F = {p in grid : F(p) < U*(p)} contains a cell adjacent to the
sink. Proof: otherwise f = F on C, U* elsewhere is admissible (on C its neighbours outside C carry U* <= F; off C its
neighbours in C carry F < U*) and f < U* on C, contradicting minimality.
Consequence: a version's domain must avoid N_F, and N_F is a union of channels running from the piece's boundary to
the sink (the saddle sectors at contacts, continued). A domain one cell too large usually reaches into such a channel.

**Lemma 7 (peel from above) [proved; grid form of L16 Lemma P].** Let G be admissible. Then G = U* iff every cell
burns in Dhar's test on e = Lap G (a cell burns when e(p) >= its number of unburnt neighbours; sink = burnt). If the
unburnt set A is nonempty, G - 1_A is admissible and still >= U*. Proof: G - 1_A is admissible iff deg_A(p) >= e(p) + 1
on A, which is what survival means; if G != U*, A' = {G - U* = max} satisfies it (G - 1_A' = min(G, U* + max - 1)), so
the largest such set is nonempty; and G - 1_A >= U* because G - 1_A is admissible. So repeated peeling from the least
piece solution reaches U* exactly, and its cost (rounds, cells lowered) measures how far the piece system is from
exact. Implementation: `peel.c`.

DETAILS_PLACEHOLDER
