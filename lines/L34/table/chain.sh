#!/bin/bash
# Certified c(W) for W1..W2 with the unmodified lines/L16/hs.c (monotone scan, each width certified).
# usage: chain.sh W1 W2 WORKDIR SRC_W SRC_BIN
#   SRC_BIN: a certified dump v<SRC_W>.bin (from hs with HS_DUMP), used once by `hs scale` to solve W1-1.
# Resumable: every 25th width is dumped; a restart continues from the newest dump in WORKDIR.
# Output: WORKDIR/scan.tsv and WORKDIR/seam.tsv (inputs of lines/L28/build_table.py). WORKDIR must be outside the repo.
set -e
W1=$1; W2=$2; WD=$3; SRCW=$4; SRC=$5
HERE="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$WD"; cd "$WD"
[ -x ./hs ] || gcc -O3 -march=native -o hs "$HERE/../../L16/hs.c" -lm
last=$(ls v*.bin 2>/dev/null | sed 's/^v\([0-9]*\)\.bin$/\1/' | sort -n | tail -1)
if [ -z "$last" ]; then
  last=$((W1 - 1))
  HS_DUMP=$last ./hs scale $SRCW "$SRC" $last 0.75 40 0.002 seed.tsv . 2>>err.txt
fi
dumps=$W2; for ((w = last + 25; w < W2; w += 25)); do dumps="$dumps,$w"; done
if [ "$last" -lt "$W2" ]; then
  HS_DUMP=$dumps HS_SEAM=seam.tsv ./hs scan $((last + 1)) $W2 0.75 scan.tsv . 2>>err.txt
fi
echo "done $W1 $W2 $(date -u +%FT%TZ)" > done.txt
