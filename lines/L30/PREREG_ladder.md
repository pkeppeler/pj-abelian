# L30 pre-registration: the s0 ladder sum (route (b)), written before computing

Context: L31 RECURSION 2.3-2.4c. Chain law b_k - b_{k+1} = (a_k + a_{k+1} + 1)/2 between tangent Y cells. One free
integer per level, proved left free by all local laws (2.4c). s0 = b_K + sum_{k<K} (a_k + a_{k+1} + 1)/2 + 1 for every K
at which the chain laws hold down to level K.

Observation made before computing (algebra only): the sum telescopes. If the chain law holds at levels 0..K-1, then
s0 is the same for every K, i.e. it equals the K = 1 expression. So deviations of deep levels cannot accumulate in s0.
Each deeper term is cancelled exactly by the change in b_K. Contraction is therefore not the right notion.

Quantity: for each W in L31's data/table.tsv with W >= 200 and tangent Y cells present at levels 0..5:
* e_k(W) = a_k(W) - (m_k L + q_k) for k = 1..5, where m_k, q_k come from a least-squares fit over those W;
* the same for b_k and for s0.
Spread = max - min over W.

Predictions:
* Q1: the per-level spreads of e_k are >= 3 for k = 1..5. These are L31's free digits.
* Q2: the spread of s0's residual is <= 3.0, smaller than the per-level spreads. The digits cancel through the
  telescoping identity, not through any decay with k.
* Q3: wherever the chain laws hold at levels 0..K-1, the identity s0 = b_K + sum ... + 1 is exact (0 failures).

Decision rule:
* If Q1-Q3 hold, route (b) reduces exactly to an O(1) bound on ONE level, e.g. |b_1 + (a_0 + a_1 + 1)/2 - continuum|
  <= C. That single-level integer is L31's free integer, which no local law fixes (2.4b, 2.4c). Then route (b) has no
  contraction mechanism to exploit, and I stop it.
* If Q2 fails (s0's spread >= the per-level spreads), I report accumulation and stop as well.
