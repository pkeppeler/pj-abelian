#!/bin/bash
# Rerun every L28 checker from a clean copy (needs python3 with numpy; sympy for check_beta_field.py).
# Certificates are re-verified in exact arithmetic against data/c_W.tsv; nothing here recomputes c(W) itself
# (for that: verify_data.sh, which reruns lines/L16/hs.c on a W range and diffs against the table).
set -e
cd "$(dirname "$0")"
for s in check_beta_field.py check_k1k2k4k8.py check_k3.py "check_k5.py 1 200" check_k6.py "check_k6.py 1 3" check_k7_1d.py check_k7_2d.py "k9.py check"; do
  echo "=== $s"; python3 $s
done
