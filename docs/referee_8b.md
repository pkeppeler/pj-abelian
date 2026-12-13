# Referee 8b: Lemma BR, the finite web reduction, and the arXiv v1 maximality arguments

Objects:
- `analysis/recurrence/LEMMA_BR.md` (orchestrator, c386828);
- `docs/library/MAXIMALITY.md` sec. 3;
- arXiv 1309.3267 v1 (Sept 2013) and v4, read from the arXiv LaTeX (not committed; short quotes only).

Scripts: `analysis/referee_8/v1_checks.py`, log `v1_checks.log`. They import only my own `ref8_tiles.py`.

## Verdicts

| part | verdict |
|---|---|
| 1(a) Lemma BR | **PASS WITH FIX**: the proof is correct, but it must be stated with one-sided witnesses to give what PROOF.md uses |
| 1(b) finite web reduction | **PASS**: (W2) holds; (W3) is redundant |
| 1(c) Ford and diamond via Lemma BR | **PASS**: both can drop Annals Lemma 4.4 and both Prop. 4.3 reductions; exact inputs listed below |
| 2a v1 Prop. 2.3 (Ford) | **FAILS**, but not on the q = 3 set: its "otherwise" step is false from q = 4 on |
| 2b v1 Lemmas 8.2 / 8.5 (general) | **8.5 is false as stated** (its first reduction fails; explicit periodic counterexample from c = 12). Credit it only as a partial prior appearance of the cycle idea |

## 1(a) Lemma BR (by hand)

**The proof is correct.** I checked each line.
- A ∈ int Γ gives A + δI ∈ Γ for some δ > 0.
- g - f = -(δ/2)|x|^2 + o(|x|^2) → -∞, so the maximum m is attained and Y = {g - f = m} is finite and nonempty.
- At y ∈ Y, each neighbour outside Y contributes at most -1 to Δ(g - f)(y), because the values are integers below m.
- So Δg(y) <= Δf(y) - 4 + n_Y(y) <= n_Y(y) - 3. That is exactly stability as defined in L20 and referee 8.
- No periodicity and no bound on Δg are used.

**The fix: one-sided witnesses.** Annals' (1.2) (`e.super`) is two-sided: g = (1/2)x^t A x + o(|x|^2). But the lower
half of the main theorem uses (a2) as **m(C) ∉ int Γ_3**, where Γ_3 has **one-sided** witnesses:
w >= x·Ax/2 - o(|x|^2) (`lines/L9/PROOF.md` sec. 2; `lines/L13/C1a_hessians.md` sec. 1).
- C1a_hessians sec. 2 only claims Γ_3 ⊇ Γ_Annals + I, not equality.
- So "A_C ∉ int Γ_Annals" does not by itself give "m(C) ∉ int Γ_3".

The proof covers the one-sided case verbatim. It only uses g <= q_A + o(|x|^2) and f >= q_{A+δI} - o(|x|^2), which
is enough for g - f → -∞. State it that way:

> **Lemma BR'.** Let g : Z^2 → Z with g(x) <= (1/2)x^t A x + o(|x|^2), and suppose no nonempty finite set is stable
> for Δg. Then for no δ > 0 is there an f : Z^2 → Z with Δf <= 1 and f(x) >= (1/2)x^t (A + δI) x - o(|x|^2).

Then (a2) in PROOF.md's form follows as in C1a_hessians sec. 2:
- if m(C) + δI ∈ Γ_3 with witness w, then f = w - e has Δf <= 1 and f >= q_{A_C + δI} - o(|x|^2) - O(|x|);
- e(x) = x_1(x_1-1)/2 + x_2(x_2-1)/2 is the shift between Γ_3 and Annals' normalisation;
- f contradicts Lemma BR' with g = g_C.

g_C = q_{A_C} + b·x + (periodic) gives the growth hypothesis. That is (a1)-level input, certified to c <= 600.

**Is this exactly what PROOF.md uses?** Yes. Sec. 0 and C1(a)(a2) use only "m(C) ∉ int Γ_3" (subsolution half of
Theorem V). The stronger Annals Thm 1.2 maximality ("g >= g_C, Δg <= 1 ⇒ g - g_C bounded") is never used downstream.
C1a_hessians sec. 2 already derives (a2) from maximality via exactly the "+ε I witness" argument, and Lemma BR' short-
circuits it.

## 1(b) The finite web reduction (by hand)

**The claim is correct.** Take a finite stable Y and y ∈ Y on the web.
- s(y) = 1 forces all four neighbours into Y, including y's web neighbours.
- Repeating along the web puts the whole web component of y into Y.
- The web is Λ-periodic and nonempty, hence infinite, so Y would be infinite. Contradiction.
- So Y misses the web.
- Every vertex is in the footprint of some tile, so a vertex off the web is interior to a tile.
- A neighbour z of an interior vertex y of T lies in foot(T): both squares along yz are in T. So z ∈ int T or z ∈ ∂T.
  Hence a Y-neighbour of y ∈ int T is in int T, Y ∩ int T is stable, and (R_T) plus periodicity of Δg_C empties it.

**(W2) holds as stated.**
- Each I(T) is a closed disc (Thm 7.4), so ∂I(T) is a closed curve made of grid edges whose vertices are exactly ∂T.
- The tiles cover the plane and the tile adjacency graph is connected; adjacent tiles share a boundary vertex.
- So the web is connected in the grid graph.
- [cert] to c <= 1500 via the tiling check (`gtiles.build_all`, and my `ref8_tiles.py`).

**(W3) is redundant.** It follows from the neighbour fact above: an edge leaving int T lands in foot(T). It can stay
as a remark. What the proof does use, and should list, is **covering**: every vertex is in foot(T) for some tile T.

**Consequence.** With Lemma BR', the inputs for (a2) at C are:
- (R_T);
- (W1) Δg_C = 1 on the web;
- (W2);
- covering;
- Λ-periodicity of Δg_C;
- g_C <= q_{A_C} + o(|x|^2).

Annals Lemma 4.4, the infinite-X reduction, and Δg_C <= 1 drop out of (a2). Δg_C <= 1 is still needed for (a1).
This shortens the trust base but does not touch the open part, which is (R_T) for general circles.

## 1(c) Ford and diamond (by hand)

Both repairs prove a finite statement about **arbitrary** subsets of the tile interior: no stable nonempty
Y ⊂ int T. They put no connectivity, simple-connectivity or boundary hypotheses on Y.
- Ford: (IR_q) in `lines/L13/C1a_ford_repair.md` sec. 1, "the greatest Y in [1, m-1]^2 with Lap(g - 1_Y) <= 1 on Y
  is empty".
- Diamond: Lemma D in `analysis/diamond_orch/DIAMOND.md`.

That is exactly (R_T), so both plug into Lemma BR' with no extra work.

**Ford (all q) then needs only:**
- (IR_q) [proved, refereed by referee 7];
- Annals Lemma 4.2, first clause: Δg_pq is L_pq-periodic and = 1 on [0,q]^2 \ [1,q-1]^2 [explicit published proof];
- covering of Z^2 by the L_pq-translates of [0,q]^2, and connectivity of the union of their boundaries.
  - Both are elementary: L_pq = <(0,q), (q,q_1)>, so the translates are rows of q×q squares shifted by q_1.
  - Interiors are translates of [1,q-1]^2.
- growth: g_pq(x + v) = g_pq(x) + x·A_pq v + g_pq(v) for v ∈ L_pq (Lemma 4.1 rules, first sentence of the proof of
  Prop. 4.3), which gives g_pq = q_{A_pq} + b·x + periodic.

**No longer needed for (a2):**
- Lemma 4.4;
- reduction 1 (X, X^C connected);
- reduction 2 (X^C in one tile);
- Lemma B (Δg <= 1 on Z^2), which stays an (a1) input.

**Diamond (all k) then needs only:**
- Lemmas D0 and D [proved; referee 7];
- the web clause of Lemma 4.6 [proved for all k by referee 7, `diamond_allk.py`];
- the covering T_k + L_k = Z^2 and web connectivity [referee 7, by hand];
- "all four neighbours of a point of T_k^0 lie in T_k" (stated in the proof of D0). This is what replaces (W3) here,
  since the diamond "tiles" T_k are vertex sets;
- growth from the Lemma 4.5 translation rules [consistency proved by referee 7].

The covering is only a covering, but interiors are disjoint (`diamond_web.py`), and the reduction needs neither.
Lemma 4.4, reduction 1 and D-F3 (Δg <= 1 everywhere) drop out of (a2).

Both write-ups should switch their last step to Lemma BR' and keep Lemma 4.4 only as a remark.

## 2a. v1 Prop. 2.3 (Ford) against the q = 3 set (by hand and machine)

v1's argument:
- reduce to X̄ = Z^2 \ X connected and X̄ ⊆ [1,q-1]^2 (correct);
- then claim "X̄ must be contained in the interior of one of the E_i. Otherwise ... there is an x ∈ X̄ that lies in
  at least two of the boundaries of the E_i", followed by a 2/3/4-boundary case split;
- then recurse to the parent.

**The q = 3 set does not break v1.**
- L13's Y = {(2,2),(3,2),(3,3),(2,3)} contains tile-boundary points, so it is not admissible in v1. v1 never states the
  v4 Claim with boundary parts.
- Its interior part {(2,2)} lies in int E_2 = {(2,2)} (q = 3, p = 1: E_1 = [0,2]^2, E_2 = [1,3]^2). v1 handles that
  by recursion.

**v1 fails anyway, one step later, at q = 4.**
- The "otherwise" sentence is false when E_1 and E_2 overlap.
- Example: p/q = 1/4, q_1 = 3, q_2 = 1, E_1 = [0,3]^2, E_2 = [1,4]^2, E_3 = [3,4]×[0,1], E_4 = [0,1]×[3,4].
- On [1,3]^2 the number of E-boundaries through each point is (rows y = 3, 2, 1):

        3 1 1
        1 0 1
        1 1 3

- X̄ = {(2,1), (2,2), (3,2)} is connected and lies in [1,3]^2. It is not inside one int E_i: (2,1) ∉ int E_2 = [2,3]^2
  and (3,2) ∉ int E_1 = [1,2]^2. Yet every point lies on at most one E-boundary.
- So none of v1's cases applies and its recursion has nowhere to go.

`v1_checks.py` part (1): this happens in 450 of the 488 Ford tiles with 3 <= q <= 40. In every one, a connected set
of points on at most one E-boundary straddles int E_1 and int E_2.

Assessment:
- v1's conclusion is true, since (IR_q) shows no nonempty stable X̄ exists at all.
- But its proof has the same gap as v4's Claim: the coupled region int E_1 ∪ int E_2.
- v1 just asserts the gap away where v4 hides it in an induction hypothesis.
- The pointwise assertions in the case split (e.g. "exactly three ... Δ1_X(x) >= 2") are also unproved.
- **v1 does not supply a proof for Ford circles.** The chain induction remains necessary.

## 2b. v1 Lemmas 8.2 and 8.5 (general circles)

**v1 Lemma 8.2 is correct as an implication.** It says: if every nonempty co-infinite X has x ∈ X with
Δg(x) - Δ1_X(x) > 1, then g is maximal. The proof takes X = {h - g = min}.

**v1 Lemma 8.5 claims that hypothesis for every g_C, and that is false.**
- Take X = Z^2 \ (h + Λ_C), with h an interior vertex whose four neighbours all have Δg_C <= 0, and no point adjacent
  to two holes.
- Then Δ(g_C - 1_X) = Δg_C + #(hole neighbours) <= 1 on X. So X is nonempty, co-infinite and stable, with no
  violating point.
- `v1_checks.py` part (4) verifies this over a full period for 492 of the 498 circles with c <= 300.
- Smallest case: the diamond circle c = 12, h = its centre, Δg = 0 there and -1, -1, -2, -2 at the neighbours.
- (This X does not contradict maximality: g_C + 1_{h+Λ} is superharmonic but differs from g_C by a bounded amount.)

The failing step is v1's first reduction: "If X is not contained in T \ ∂T for some T ..., there is a point x ∈ X
such that Δg_C(x) = 1 and Δ1_X(x) < 0". When X contains the whole web, no web point has a neighbour outside X.
- This is why v4 switched to the "+1" side: infinite connected X with Δ(g + 1_X) <= 1 globally.
- It is why Lemma BR must quantify over **finite** sets. The co-infinite stable sets above show the finiteness is
  essential, not cosmetic.

**The interior part of v1 8.5 is the forest/cycle idea, incomplete.** It argues that the web part Y of X has minimum
degree >= 2 ("considering the two cases of Lemma 8.4"), while "all cycles of T \ ∪(T_i^± \ ∂T_i^±) intersect ∂T".
- The cycle statement is consistent with the data. `v1_checks.py` part (2): for all 1,228 single tiles with
  c <= 600, the grid graph induced on W = int T \ ∪ int T_i^± has no cycle.
- The degree claim is false at the deficit-1 points: centres, seam tips, corners. v1's own Lemma 8.4, case 3
  (k = 2, x = c(T), Δg = 0), gives degree bound 1 there.
  - Every single tile has 1 or 2 such points (referee 8, sec. 6; 378,980 single-tile clusters to c <= 1500).
  - Handling them is exactly L20's G4/G5 leaf argument.
- It does not handle X spread over several subtile interiors without meeting the web, e.g. straddling the overlapping
  T_1^±. That is L20's Step B.

**Credit.** Yes, cite v1 Lemma 8.5 in `lines/L20/general_repair.md` as a prior appearance of the cycle idea, with the
caveat that it is incomplete there. Suggested wording:

> The idea that the web part of a stable set has minimum degree >= 2 and so contains a cycle, which must meet ∂T,
> appears in a one-paragraph sketch in arXiv v1 of the Annals paper (Lemma 8.5). There it is incomplete: it misses
> the deficit-1 points (which force the leaves argument and G5) and sets spread across overlapping subtiles (Step B).
> Its first reduction is also false as stated (referee 8b, sec. 2b). v2 replaced it with the Claim-based induction.

Lemma A's contributions beyond v1:
- separating edges instead of the induced graph;
- the forest proof via G1-G3;
- the leaves argument via G4-G5;
- group separation.

## What I checked, and how

- By hand:
  - Lemma BR's proof, and the one-sided variant;
  - the finite web reduction;
  - the Ford and diamond input lists against `C1a_ford_repair.md` sec. 1 and 4, and `DIAMOND.md`;
  - v1 Prop. 2.3, Lemmas 8.2, 8.4 and 8.5 in the v1 LaTeX (section numbering: sec. 2 is "Two Degenerate Cases",
    sec. 8 is "Global odometers"; theorem counter per section, so `p.ford` = Prop. 2.3 and `l.maximal` = Lemma 8.5);
  - Γ_3 vs Annals Γ in PROOF.md and C1a_hessians.
- By machine (`v1_checks.py 40 600 300`, about 5 s):
  - parts (1), (1'): v1 Ford step;
  - part (2): cycles of the induced W-graph;
  - part (4): co-infinite stable sets against v1 Lemma 8.5.
- Not verified: anything in MAXIMALITY.md about Bou-Rabee's paper beyond the quoted argument. I did not read
  arXiv 2110.07556 or HLM+08.
