#!/bin/bash
# usage: batch.sh SRC_DIR OUT_DIR Wc W H1 H2 ...  (coarse = Wc x H/2 from SRC_DIR, fine = W x H)
cd "$(dirname "$0")/../.."
SRC=$1; OUT=$2; Wc=$3; W=$4; shift 4
for H in "$@"; do
  Hc=$((H/2))
  python -m sandpile.identity from-coarse $SRC/w${Wc}_h${Hc}.raw $Wc $Hc $W $H $OUT/w${W}_h${H}.raw > $OUT/log_${W}_${H}.txt 2>&1
done
