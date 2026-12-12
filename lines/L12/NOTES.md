# L12: Apollonian curves as de Rham curves; link to the seam

Side line, outside the main proof (lines/L9/PROOF.md does not depend on anything here).
Branch `claude/line-L12-apollonian`. Labels: **[proved]** (argument written out; finite identities checked by the named
script), **[numerical]**, **[conjecture]**. No novelty is claimed: de Rham, Stern's sequence and Minkowski's ? are classical,
and the literature line decides what is known.

Notation. T = de Rham trisection: an open polygon (V_0, ..., V_m) becomes the polygon whose vertices are
(2V_i + V_{i+1})/3, (V_i + 2V_{i+1})/3 for i = 0..m-1, in order. s(n) = Stern's diatomic sequence
(s(0)=0, s(1)=1, s(2n)=s(n), s(2n+1)=s(n)+s(n+1)). ? = Minkowski's function, normalised by ?(0)=0, ?(1)=1,
?(mediant(a,b)) = (?(a)+?(b))/2 for Farey neighbours a, b in [0,1].

## 1. Exact identification (task 1)  [proved]; script `t1_identity.py`, log `t1_identity.log`

LPS sec. 6 step on a triangle (p1, c, p2): s = (p1+c+p2)/3, c1 = (2p1+c)/3, c2 = (2p2+c)/3, children (p1, c1, s), (s, c2, p2).
Level-n LPS triangles = the 2^n triangles after n steps, ordered left to right.

**Theorem 1.** Let Q = (2p1 - c, c, 2p2 - c) and V = T^n(Q) = (V_0, ..., V_{2^n+1}). Then for every n >= 0 the level-n
LPS triangles are exactly, in order,

    ( mid(V_{i-1}, V_i),  V_i,  mid(V_i, V_{i+1}) ),   i = 1, ..., 2^n.

So the level-n LPS points p (shared endpoints) are exactly the 2^n + 1 edge midpoints of T^n(Q), and the LPS control
points c are exactly its interior vertices. No affine normalisation is needed (both constructions are affine-equivariant).

Proof. Induction on n; n = 0 is the definition of Q (p1, p2 are the midpoints of its two edges). For the step it suffices
to treat one triple (A, B, C) = (V_{i-1}, V_i, V_{i+1}), because T acts edge by edge: the two new vertices coming from edge
V_{i-1}V_i are shared by the images of the triples centred at V_{i-1} and V_i. Write p1 = (A+B)/2, c = B, p2 = (B+C)/2.
T produces from (A, B, C) the four consecutive vertices
  A' = (2A+B)/3, B' = (A+2B)/3, C' = (2B+C)/3, D' = (B+2C)/3.
Now B' = (2p1 + c)/3 = c1 and C' = (2p2 + c)/3 = c2 (since A = 2p1 - c, C = 2p2 - c); mid(A', B') = (A+B)/2 = p1;
mid(C', D') = (B+C)/2 = p2; mid(B', C') = (A + 4B + C)/6 = (p1 + c + p2)/3 = s. Hence the triples centred at B' and at C'
are (p1, c1, s) and (s, c2, p2), the two LPS children, in order. []

(Lean-sized: the step is four linear identities in R^2, plus bookkeeping that T is a concatenation over edges.)

**Limit.** Let L_n = max edge length of T^n(Q). An edge of T^n(Q) is either a middle third (length l/3) or joins
(V_{i-1}+2V_i)/3 to (2V_i+V_{i+1})/3 (length |V_{i+1}-V_{i-1}|/3 <= 2L/3), so L_n <= (2/3)^n L_0. An edge midpoint of
T^n(Q) stays an edge midpoint of T^{n+1}(Q) (the middle third keeps it), so the level-n points are nested. Put
gamma(k/2^n) = k-th edge midpoint of T^n(Q) (k = 0..2^n). Every later point gamma(t), t in [k/2^n, (k+1)/2^n], lies in
the level-n triangle i = k+1 (its LPS descendants lie in its convex hull), of diameter <= 2 L_n. So gamma extends to a
continuous curve on [0, 1], and T^n(Q) (cut to the part between its first and last edge midpoints) converges to it in
Hausdorff distance. **The LPS Apollonian curve with data (p1, c, p2) is the de Rham trisection curve of the polygon
(2p1 - c, c, 2p2 - c)**, with LPS's dyadic order as the de Rham parameter. Equivalently it is the attractor of the two
affine maps fixed by (p1, c, p2) -> (p1, c1, s) and (p1, c, p2) -> (s, c2, p2).

**Normal frame** c = 0, p1 = e1, p2 = e2 (every Apollonian curve is an affine image of this one):

    f0(x, y) = (2/3 + (x - y)/3, y/3),    f1(x, y) = (x/3, 2/3 + (y - x)/3),
    linear parts (1/3)[[1,-1],[0,1]] and (1/3)[[1,0],[-1,1]];  gamma(t/2) = f0(gamma(t)), gamma((1+t)/2) = f1(gamma(t)).

**Corollary 2 (exact points and tangents)** [proved; `t1_identity.py` (B), (C) to n = 10 in exact arithmetic].
In the normal frame, with v_j = (-s(2^n - j), s(j)):

    gamma(k/2^n) = (1, 0) + 3^{-n} sum_{j=0}^{k-1} (v_j + v_{j+1}),   i.e.   y(k/2^n) = 3^{-n} sum_{j<k} s(2j+1),
    x(t) = y(1 - t)   (the swap x <-> y reverses the curve),
    tangent at gamma(k/2^n)  parallel to  (-s(2^n - k), s(k)),  so  u(t) := y'/(y' - x') = ?^{-1}(t)  at dyadic t.

Proof. Edge vectors of T^n(Q): a middle third is 1/3 of its parent edge; the new edge between two cut points is
1/3 of (sum of the two parent edges it joins). Initially the edges are 2(-1, 0), 2(0, 1). By induction the edges of T^n(Q)
are 2 * 3^{-n} w_j with w_j running through the depth-n Stern-Brocot row of vectors between (-1,0) and (0,1) (each new
vector is the sum of its neighbours): w_j = (-s(2^n - j), s(j)), using the standard facts that s(j)/s(2^n + j) is the
depth-n Farey row on [0,1] and s(2^n + j) = s(j) + s(2^n - j). The k-th edge midpoint is p1 plus half of edge 0, all of
edges 1..k-1, and half of edge k. The direction b/(a+b) of w = (-a, b) is the Farey fraction s(j)/s(2^n+j), which by the
mediant definition of ? equals ?^{-1}(j/2^n). The y-form uses s(j) + s(j+1) = s(2j+1). The edge through a midpoint is a
supporting line of the convex curve there, so it is the tangent (C^1 is shown in sec. 2). []

Remarks. (i) Consistency check of the y-formula across levels is the identity s(4j+1) + s(4j+3) = 3 s(2j+1).
(ii) The LPS height ratio 1/3 (sec. 2, (D) in the script) holds exactly at every level.
