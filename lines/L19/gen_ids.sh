#!/bin/bash
# L19: verified square identities for the Kaiser checks (files stay outside the repo).
# usage: bash gen_ids.sh OUTDIR   (run from the repo root)
set -e
D=$1; mkdir -p $D
for W in $(seq 2 2 160) 161 163 165 200 240 280 299 300 301; do
  [ -f $D/w${W}_h${W}.raw ] || ./solver/brute $W $W $D/w${W}_h${W}.raw >/dev/null
done
python -m sandpile.identity from-coarse $D/w300_h300.raw 300 300 600 600 $D/w600_h600.raw
python -m sandpile.identity from-coarse $D/w600_h600.raw 600 600 1200 1200 $D/w1200_h1200.raw --corr $D/w600_h600.d.npy
python -m sandpile.identity from-coarse $D/w1200_h1200.raw 1200 1200 2400 2400 $D/w2400_h2400.raw --corr $D/w1200_h1200.d.npy
python -m sandpile.identity from-coarse $D/w2400_h2400.raw 2400 2400 4800 4800 $D/w4800_h4800.raw --corr $D/w2400_h2400.d.npy
