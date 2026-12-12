#!/bin/bash
# usage: chain.sh FRAC coarse_file Wc Hc W1 W2 ...  (H = round(1.5 W)); each step seeds the next; margin = FRAC*W
cd "$(dirname "$0")/../.."
F=$1; C=$2; WC=$3; HC=$4; shift 4
for W in "$@"; do
  H=$(python3 -c "print(round(1.5*$W))")
  M=$(python3 -c "print(round($F*$W))")
  if ! ( [ -f lines/L1/results/w${W}_h${H}.json ] && grep -q '"run": {' lines/L1/results/w${W}_h${H}.json ); then
    python lines/L1/run.py $W $H $C $WC $HC --margin $M --save || exit 1
  fi
  C=lines/L1/data/w${W}_h${H}.q.2bit.xz; WC=$W; HC=$H
done
