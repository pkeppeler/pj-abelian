#!/bin/bash
D=${1:?outdir}; IDENT=${2:?path to compiled ident}
for W in $(seq 2 2 160) 200 240 280 300 400 500 600 700 800; do
  [ -f $D/e$W.bin ] || $IDENT $W $D/e$W.bin $D/U$W.bin
done
echo DONE
