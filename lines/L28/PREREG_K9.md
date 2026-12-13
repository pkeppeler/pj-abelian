# L28 pre-registration K9: k-synchronized automata for c(W) (k = 2, 3), base-3 K6, K4 rerun (before any run)

## Class K9(k, s)
A DFA with at most s states over the alphabet {0..k-1}^2 reading msd-first digit pairs (w_i, c_i) such that, for
every string x it reads, x is accepted iff x encodes a pair (W, C) with C = c(W). Encoding: a string of length n
encodes W = sum w_i k^(n-1-i), C = sum c_i k^(n-1-i); leading (0,0) pairs are allowed (any n >= the digit length of
max(W, C) gives a valid encoding), so EVERY string is well-formed. Membership is DECIDED by certified data iff
1 <= W <= Wmax (Wmax = 3800, data/c_W.tsv); strings with W = 0 or W > Wmax are undecided and never used.

## Statistic N_k(Wmax) (Myhill-Nerode lower bound)
A set U of prefixes is separated if for every pair u != u' in U there is a suffix v such that uv and u'v are both
decided and exactly one is accepted. Then any DFA in K9 has >= |U| states (two prefixes reaching the same state
accept the same extensions) [proved]. Search: fix a suffix length q; prefixes u = (Wu, Cu) with Wu >= 1,
(Wu + 1) k^q - 1 <= Wmax; row(u) = the set of v = (Wv, Cv), 0 <= Wv, Cv < k^q, with Cu k^q + Cv = c(Wu k^q + Wv).
All entries of these rows are decided; prefixes with distinct rows are separated (a differing entry is a separating
suffix). One "dead" prefix (empty row) is added if some candidate has an empty row. N_k = max over q of #distinct rows.
Committed certificate: certs/k9.json with, per base, the prefix list and ONE separating suffix per pair; checker
check_k9.py verifies every pair exactly from data/c_W.tsv (integers only).
Reported: N_k(3800) and N_k(1900) (same procedure restricted to W <= 1900), k = 2, 3.

## Base-3 K6
check_k6.py generalised to base k (k = 2 reproduces the committed numbers): 3-kernel lower bound of
e = c - floor(hW + b) for every real b, and the rank of the 3-kernel matrix of c, on W = 1..3800.

## K4 rerun
gen_k1k2k4k8.py + check_k1k2k4k8.py on 1..3800 (existing certificate type on new data), retrying P in
{734, 828, 850, 872, 894, 928, 982}.

## SANITY FORECAST (not a pass/fail on any formula)
"N_k grows with the data (N_k(3800) > N_k(1900)) and N_k(3800) >= 20 for k = 2 and k = 3."
