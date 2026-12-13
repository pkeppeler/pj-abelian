# L13 task 2: C1(f), full measure of the fill (LPS GAFA sec. 7.2), checked line by line

**Statement used** (PROOF.md sec. 6, C1(f); ledger N0; L10 2.4 "acute gap (LPS: full measure)"): inside an acute gap,
the union of the Apollonian triangles has full measure in the gap region; quantitatively, each newly placed triangle
V_l covers at least a fixed fraction kappa of the region R_l it subdivides, so the unfilled area after t levels is at
most (1 - kappa)^t times the initial one.

**Our replacement** (proved in `C11_extension.md` sec. 5, Proposition M): with k_i the curvatures of the gap's three
circles and k_0 that of their successor,

    area(V_l) / area(R_l) = 4 k_0 / (3 (7 k_0 + 3 (k_1 + k_2 + k_3))) > 2/15,

so the unfilled area after t levels is <= (13/15)^t |R|. The proof uses the closed forms area(Delta_s) = (k_s/k_0) area(T)
(outer control triangles) and area(V) = (4/21) area(T) (T = contact triangle), both new as identities (the second is LPS's
unproved remark).

## LPS's argument, step by step (arXiv 1208.4839v2, sec. 7.2)

| # | LPS step | check | verdict |
|---|---|---|---|
| 1 | Prop. 7.6 (triangle with angle >= a opposite a side <= L has area <= C_a L^2; two angles >= a on a side >= L give area >= D_a L^2) | elementary, correct | OK |
| 2 | "the 6 straight sides of V_1, V_2, V_3 form a convex boundary for Z" | right angles at the contacts; convexity is LPS Thm 7.1, itself unproved in LPS (only asserted) | OK as a claim; proved in our Prop. T (T1) |
| 3 | "Letting Y_t = B \ S_t" | B is undefined (presumably Z) | typo |
| 4 | "Y_t is a disjoint union of open R_l bordered by three pairwise intersecting Apollonian triangles, and X_{t+1} contains in each R_l an Apollonian triangle V_l" | this is the finite-level structure (Thm 7.1 and the Claim), asserted not proved | gap (topology), closed by our Prop. K, T |
| 5 | "it suffices that A(V_l) >= kappa A(R_l) ... giving mu(Y_t) <= (1 - kappa)^{t-1} mu(Y_1)" | correct given 4 and null boundaries | OK |
| 6 | R_l contained in Delta' u Delta_i u Delta_j u Delta_k (contact triangle plus three outer tangent triangles) | correct (our T1: cl R_l = T u conv(gamma_s), conv(gamma_s) in Delta_s) | OK |
| 7 | "Observations 6.5, 6.6, and 7.6 imply area(Delta_i) universally bounded relative to Delta'" | Obs. 6.5 (angles > arctan(3/4)) rests on Prop. 4.5(4), stated without proof ("rather straightforward"); Obs. 6.5 concerns the vertex triangle of an Apollonian triangle, while here it is applied to the contact triangle Delta' of R_l, which is not the vertex triangle of one Apollonian triangle (its vertices are contacts of three different pieces). Obs. 6.6 rests on Prop. 4.5(1), also unproved | gap (unproved inputs, loose application). Our M1 gives the exact ratio area(Delta_i)/area(Delta') = k_i/k_0 < 1 |
| 8 | "the bound angle x_s x_t x_u > pi/4" for the contact triangle | stated without argument | true: our A5 proves every contact-triangle angle is in (45, 90) deg |
| 9 | the three corner pieces of Delta' outside Delta'' (vertex triangle of V_l) have area bounded by that of Delta'' (Obs. 6.5) | same unproved input as 7 | gap; our M2 gives area(Delta'') = area(Delta')/3 exactly |
| 10 | Lemma 6.4: area(V_l) = (4/7) area(Delta'') | proof is a complete geometric-series computation (re-derived in C11_extension (D3) and M2; the three sides of V_l have the common apex X_0, which is the centroid of (y_1, y_2, y_3) since mu_s is proportional to \|e_s\|/t_s, constant in s, as LPS Lemma 6.1 says; the area computation does not need this) | OK |
| 11 | remark: mu(V_l) = (4/21) A(Delta') "can in fact be shown" | no proof given | true: our M2 |
| 12 | "kappa = kappa' kappa'' ... mu(Y_t) = (1 - kappa)^{t-1} mu(Y_1)" | "=" should be "<="; no value of kappa | typo; kappa = 2/15 here |

**Classification.** The structure of LPS's argument is right, and the claim is true. The proof as printed rests on
Prop. 4.5 and Obs. 6.5, 6.6, which have no proofs, applies Obs. 6.5 to a triangle it does not cover, and gives no
kappa. All of this is bypassed: Proposition M gives exact ratios, and the explicit universal kappa = 2/15.

**Numerics.** `omega_scan.py` (1681 circle triples, radius ratios 10^-5..10^5): kappa in [0.13359, 0.15888], the
minimum approached as one radius -> 0, i.e. as (k_1 + k_2 + k_3)/k_0 -> 1. Identities M1, M2, M4 hold to 3e-8.
`anchor_exact.py`: M1, M2 exactly at our P-side gap (-1, -1/2, 0), where sum k_s/k_0 = 1/2 (L10 Theorem 5's
area(Z) = (3/2) area(T)) and kappa = 4*12/(3(84 + 18)) = 16/102 = 0.1569.

**For our gaps specifically.** Our root triples are Ford triples (curvatures q_a^2, q_m^2, q_b^2 with
q_m = q_a + q_b; k_0 = 4(q_a^2 + q_a q_b + q_b^2), L10 Theorem 6), so (k_1 + k_2 + k_3)/k_0 = 1/2 at the root and kappa_root = 4/(3(7 + 3/2))
= 8/51 = 0.157. Deeper triples are general, so the universal 2/15 is the relevant bound.

**Residual risk: low** (exact identities, checked exactly at one point and numerically on a wide grid; the proof
uses only A4, A5 and D3 of C11_extension.md).
