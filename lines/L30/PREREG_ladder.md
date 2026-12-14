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

## Result (run at 15:30:17Z, `ladder_sum.py` on L31 data/table.tsv at the orchestrator head 0c63636+)
1462 widths with W >= 200 and tangent Y cells at levels 0..5 (W = 527..2964).

| level k | spread of a_k residual | spread of b_k residual |
|---|---|---|
| 1 | 5.53 | 1.91 |
| 2 | 5.76 | 1.81 |
| 3 | 5.20 | 1.74 |
| 4 | 3.55 | 1.67 |
| 5 | 3.34 | 1.66 |

* Q1 holds: the a_k residual spreads are 3.3-5.8 at every level. These are L31's free digits.
* Q2 holds: the s0 residual spread is 1.98, below every a_k spread.
* Q3 holds: wherever the chain law holds down to level K (1108, 521, 229, 104, 57 widths for K = 1..5), the
  telescoped value equals b_0 + 1 exactly (2019/2019). Also s0 = b_0 + 1 in 1462/1462: s0 is Y0's tangent row.
* Unregistered, but worth recording: the b_k residuals (the wall-contact rows) have spread < 2 at EVERY level, while
  the a_k (contact abscissae) wander by 3-6. The wall rows are pinned to O(1) at each level; the free digit sits in
  the abscissa, which the chain law converts into the next level's b.
* **Decision (pre-registered rule): route (b) stops.** The sum is an exact telescoping identity. It has no
  accumulation and no contraction to exploit. The bound |s0 - s0_cont| <= C is equivalent to bounding ONE level's
  wall row, |b_K - continuum| <= C, for any single K at which the chain laws hold. That is the same open
  problem at every level, and L31 2.4c proves that no local law fixes it.
