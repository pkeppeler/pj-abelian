# L21 P2: the Step B classification (every cluster of Theorem R's recursion is a chain)

Brief: `docs/lines.md` sec. L21, item (P2). Statement to prove: `lines/L20/general_repair.md` sec. 4 (previously
[cert] to c <= 1500 only); referee 8 sec. 6 noted it as a missing piece of the gap statement.

Labels: [proved], [cert], [cited] as in `P1_single_tiles.md`. Annals = LPS arXiv 1309.3267 v4 (LaTeX).

## 0. Result

**Theorem P2 [proved, given (K1)].** Every cluster of Theorem R's recursion is a *chain* (definition below)
satisfying (K2) and (IP), and its multi-piece groups are exactly those of the L20 sec. 4 table:

| cluster (chain of k copies of P) | multi-piece groups |
|---|---|
| k = 1 | one 2-chain T_1^± of P_1, if T_1^± overlap; else none |
| k >= 2, shared pieces of type 1 | one (k+1)-chain of P_1, if T_1^± overlap; else none |
| k >= 2, shared pieces of type 2 or 3 | k 2-chains (each copy's T_1^±), if T_1^± overlap; else none |

All other sub-pieces are singletons (single-tile clusters of their own circle). The child chains satisfy (K2) and
(IP) again, have the parent's step (for the (k+1)-chain) and shared pieces of type = the position of C_4 among the
parents of P_1.

The only input is the single-tile statement (K1), which is [cited] for general circles (Annals proof of Lemma 7.3:
Claims `c.doubledecomp`, `c.applytop`) and [proved] for Ford and diamond circles from the shape lemmas of
`P1_single_tiles.md` sec. 3.2-3.3. Everything is [cert] to c <= 1500 with both tile implementations
(`p2_check.py`, sec. 4).

T_1^± overlap iff c_4 > 0 and c_1 > 1: [cited] (Q = Q_4^- is C_4's tile, empty iff C_4
is a line; T_1^± are single squares at distinct positions if c_1 = 1) and [cert] (`p1_check.py`, H1).

## 1. Definitions

- A *piece* is a placed tile: a circle P ∈ B and a position. Pieces are identified by (circle, position), not by
  their square sets; this is how `stepA.py` and `ref8_tiles.py` deduplicate sub-pieces.
- The *sub-pieces* of a piece U of a circle P with c > 1 are its non-degenerate subtiles T_i^±(U) (Def. 7.1),
  i = 1, 2, 3 the parent position (1 = youngest parent P_1, the largest curvature).
- A *chain* of P is a list U_0, ..., U_{k-1} (k >= 1) of pieces of P such that
  - (K2) for each j, U_j ∩ U_{j+1} (as square sets) equals the square set of one piece D_j that is a sub-piece of
    both U_j and U_{j+1};
  - (IP) interval property: U_a ∩ U_b ⊂ U_c whenever a < c < b;
  - (K3) for k >= 2 there are a parent position τ and a sign σ with D_j = T_τ^σ(U_j) = T_τ^{-σ}(U_{j+1}) for all j.
- (K3) makes the chain arithmetic with step w = off(T_τ^σ) - off(T_τ^{-σ}) = 2 off(T_τ^σ). τ is the *type*.
  (The parent position is forced anyway: D_j is a subtile of U_j and of U_{j+1} of one circle, and the three parents
  of P are distinct circles. The sign alternation is what step 3 below establishes for the children.)

**(K1)** For every circle P with c > 1: two distinct non-degenerate subtiles of P share a square only if they are
T_1^+ and T_1^-, and if they do, T_1^+ ∩ T_1^- is the square set of the C_4-subtile of T_1^+ (labelled Q_4^-) and
also of the C_4-subtile of T_1^- (S_4^+), and these two are the same piece. Here C_4 = 2(P_1 + P_2 + P_3) - P is
the Soddy precursor, one of the parents of P_1.
- General circles: Claim `c.doubledecomp` gives S_4^+ = Q_4^- (same circle, same position), so Q_4^- ⊂ T_1^+ ∩ T_1^-.
  Claim `c.applytop` gives that T_1^+ \ Q_4^-, T_1^-, T_2^±, T_3^± are tiles of one tiling, so they pairwise do not
  overlap; hence T_1^+ ∩ T_1^- ⊂ Q_4^-, and no other pair overlaps (T_1^+ ∩ T_i^± ⊂ Q_4^- ∩ T_i^± ⊂ T_1^- ∩ T_i^± =
  ∅ for i = 2, 3). [cited]
- Ford: `P1_single_tiles.md` sec. 3.2. In Annals' frame T_1^± (the C_{p_1q_1} blocks) sit at the bottom-left and
  top-right corners, the C_{p_2q_2} blocks at the other two, and the four corner blocks of sides q_1, q_2, q_2, q_1
  cover the q x q block with disjoint interiors except for the larger pair, which overlap in the centred block of
  side |q_1 - q_2|. Say q_1 > q_2 (the other case is the mirror image). The overlap [q_2, q_1]^2 is the top-right
  corner block of T_1^+ = [0, q_1]^2 and the bottom-left corner block of T_1^- = [q_2, q]^2. C_4 = C_{p_1-p_2, q_1-q_2},
  and (p_1, q_1) = (p_4, q_4) + (p_2, q_2) with p_4 q_1 - q_4 p_1 = p_1 q_2 - q_1 p_2 = 1, so C_4 is the parent of C_1
  in Annals' "first" position (the one with p'q - q'p = 1), whose blocks sit at the bottom-left and top-right
  corners of the C_1 tile (shape lemma applied to C_1 in the same frame). So the overlap is the C_4 block of both.
  [proved, given `p.fordlattice` and sec. 5 symmetry reduction, cited]
- Diamond: T_1^± = D_{k-1} ± i, whose own C_{k-2} subtiles are D_{k-2} + i ± i and D_{k-2} - i ± i; the overlap is
  D_{k-2}, the common piece D_{k-2} (circle C_{k-2} = C_4, same position). The unit subtiles are the four squares
  missed by D_{k-1} ± i. [proved, given `p.diamondlattice`, cited]

## 2. Proof of Theorem P2

Induction along the recursion. The top cluster {T_C} is a chain with k = 1. Let U_0, ..., U_{k-1} be a chain of P
(K2, IP), of type τ if k >= 2.

**Step 1 (which sub-pieces share squares).** Let S ≠ S' be sub-pieces sharing a square.
- (a) Same copy U_m: by (K1), {S, S'} = {T_1^+(U_m), T_1^-(U_m)}.
- (b) No copy has both S and S' as sub-pieces; S of U_m, S' of U_{m'}, m < m': S ∩ S' ⊂ U_m ∩ U_{m'} ⊂ U_m ∩ U_{m+1} = D_m (IP if m' > m + 1, then
  K2). So S meets D_m, a sub-piece of U_m: S = D_m, or {S, D_m} = T_1^±(U_m) by (K1). Likewise S' = D_{m'-1} or
  {S', D_{m'-1}} = T_1^±(U_{m'}).
- (c) In (b) with m' >= m + 2: also S ∩ S' ⊂ U_{m+1} ∩ U_{m+2} = D_{m+1} (IP twice, K2), so D_m ∩ D_{m+1} ≠ ∅.
  Both are sub-pieces of U_{m+1}, and distinct (D_m = T_τ^{-σ}(U_{m+1}), D_{m+1} = T_τ^σ(U_{m+1})). By (K1),
  τ = 1 and T_1^± of U_{m+1} overlap.

- (d) One piece in two copies. Let a piece S be a sub-piece of U_m and of U_{m'}, m < m'. Then S ⊂ U_m ∩ U_{m'} ⊂
  D_m (as in (b)). If S ≠ D_m, the two distinct sub-pieces S, D_m of U_m overlap, so {S, D_m} = T_1^±(U_m) by (K1).
  Likewise S = D_{m'-1} or {S, D_{m'-1}} = T_1^±(U_{m'}).
  - τ ∈ {2, 3}: D_m and D_{m'-1} are not T_1 pieces, so S = D_m = D_{m'-1}. The D_j sit at distinct positions
    (D_j = D_0 + jw, w ≠ 0, by (K3)), so m' = m + 1. Hence a piece shared by two copies is a shared piece D_m, and in
    particular a T_1 pair of one copy never shares a piece with the T_1 pair of another: the k pairs below are
    k distinct groups of 2 distinct pieces.
  - τ = 1: S is a T_1 piece of both copies; this is consistent with Step 2, where the T_1 pieces of all copies are
    listed as V_0, ..., V_k, which are at distinct positions (V_l = V_0 + lw) and so are k + 1 distinct pieces.

**Step 2 (the groups).** "Big" means: T_1^± of P overlap (then they overlap in every copy).
- k = 1: only (a); one group {T_1^+, T_1^-} if big.
- τ ∈ {2, 3}: D_m is of type τ ≠ 1, so in (b) S = D_m and S' = D_{m'-1} (the alternatives make D_m or D_{m'-1}
  one of T_1^±). Then (c) is impossible (it forces τ = 1), so m' = m + 1 and S = S' = D_m, not a pair of distinct
  pieces. So only (a): the groups are the k pairs {T_1^+(U_j), T_1^-(U_j)} if big.
- τ = 1, not big: (a) never happens; in (b) the alternatives need T_1^± to overlap, so S = D_m = S'; contradiction.
  All singletons.
- τ = 1, big: every S in (a), (b), (c) is a T_1-subtile of some copy (D_m = T_1^σ(U_m) is one). Put
  V_0 = T_1^{-σ}(U_0), V_l = T_1^σ(U_{l-1}) = T_1^{-σ}(U_l) = D_{l-1} (1 <= l <= k-1), V_k = T_1^σ(U_{k-1}).
  These are all the T_1-subtiles of all copies, k + 1 distinct pieces, and V_l, V_{l+1} are T_1^{-σ}, T_1^σ of
  U_l, which overlap. So they form one group, and every other sub-piece is a singleton.

**Step 3 (the multi-piece groups are chains, with K2 and IP).**
- A pair {T_1^+(U), T_1^-(U)}: K2 is (K1) (the overlap is the C_4 piece of both, with opposite signs:
  Q_4^- in T_1^+, S_4^+ in T_1^-); IP is vacuous.
- The (k+1)-chain V: consecutive V_l, V_{l+1} are T_1^{-σ}(U_l), T_1^σ(U_l); by (K1) their overlap is the C_4
  piece of both, with opposite signs. Steps: V_{l+1} - V_l = U_l - U_{l-1} = w (and = 2 off(T_1^σ)), so V is
  arithmetic with the parent's step. IP: let a < c < b and x ∈ V_a ∩ V_b. V_a ⊂ U_a and V_b ⊂ U_{b-1}, with
  a <= c - 1 < c <= b - 1, so by IP for U (or trivially if indices coincide), x ∈ U_{c-1} ∩ U_c = D_{c-1} = V_c.
- In both cases the shared pieces are C_4-pieces, so the child's type is the position of C_4 among the parents of
  P_1, and the signs alternate as required in sec. 1.

(K3) for the children: shown in the two items above. This completes the induction. ∎

Remarks.
- Non-consecutive copies do overlap (Ford staircases; L20 sec. 3.3). (IP) is the statement that controls them:
  such overlaps lie in every intermediate copy. [cert]: 210,668 non-consecutive overlapping copy pairs
  to c <= 1500 (`p2_check_*_1500.log`), all satisfying IP.
- The proof never uses the sizes of the circles beyond (K1), so it covers all six tangency orders of Annals Fig.
  `f.sixdecompositions` at once.
- "Groups whose circle has c > 1" in Theorem R (referee 8 cosmetic item 5) is now justified: every group is one
  circle.

## 3. What remains for the chains (P3)

P2 fixes the combinatorics of the clusters. G1 is proved (L20). For chains with k >= 2, G2, G3, G5 and the overlap
half of G4 are open; see `P3_chains.md`.

## 4. Certificates

| script | backend | range | log |
|---|---|---|---|
| `p2_check.py 1500 gtiles --log` | `lines/L20/gtiles.py` | all 4024 circles | `p2_check_gtiles_1500.log` |
| `p2_check.py 1500 ref8 --log` | `analysis/referee_8/ref8_tiles.py` | all 4024 circles | `p2_check_ref8_1500.log` |

Per chain cluster of the recursion: K1 (on the copied circle), K2, IP, groups = prediction, child chains arithmetic.
The recursion here follows only multi-piece groups (single tiles are the top clusters of their own circles), so the
cluster count is smaller than `stepA.py`'s.
