#!/bin/bash
# usage: queue.sh "W1 W2 ..." coarse_file Wc Hc   (H = round(1.5 W)); runs sequentially
cd "$(dirname "$0")/../.."
for W in $1; do
  H=$(python3 -c "print(round(1.5*$W))")
  [ -f lines/L1/results/w${W}_h${H}.json ] && grep -q '"run": {' lines/L1/results/w${W}_h${H}.json && continue
  python lines/L1/run.py $W $H $2 $3 $4 --save
done
