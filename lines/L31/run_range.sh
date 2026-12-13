#!/bin/bash
# L31: certified v_inf scan W1..W2 with lines/L16/hs.c, plus per-W feature extraction (extract.py), dumps deleted after use.
# usage: lines/L31/run_range.sh W1 W2 WORKDIR      (from the repo root; needs gcc, python3, numpy, scipy)
# W1 > 200: the scan is seeded by hs.c's own `scale` mode from a certified W=1000 solution (computed first if missing).
# Output: WORKDIR/scan.tsv (hs.c certified rows), WORKDIR/seam.tsv (centre column), WORKDIR/feats.jsonl (extract.py).
set -e
W1=$1; W2=$2; WD=$3; HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$WD"; gcc -O3 -march=native -o "$WD/hs" "$HERE/../L16/hs.c" -lm
cd "$WD"
if [ "$W1" -gt 200 ]; then
  if [ ! -f "$WD/../seed1000/v1000.bin" ]; then
    mkdir -p "$WD/../seed1000"; HS_DUMP=1000 ./hs scan 1 1000 0.75 "$WD/../seed1000/scan.tsv" "$WD/../seed1000" >/dev/null
  fi
  ./hs scale 1000 "$WD/../seed1000/v1000.bin" $((W1-1)) 0.75 40 0.002 seed.tsv . >/dev/null
fi
HS_DUMP=all HS_SEAM=seam.tsv ./hs scan $W1 $W2 0.75 scan.tsv . >/dev/null 2>err.txt &
pid=$!
python3 - "$WD" $W1 $W2 $pid "$HERE" <<'PY'
import sys, os, time, json
d,W1,W2,pid,here=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
sys.path.insert(0,here); from extract import feats
out=open(d+'/feats.jsonl','a'); W=W1
def alive():
    try: st=open(f'/proc/{pid}/stat').read().split(')')[-1].split()[0]
    except OSError: return False
    return st!='Z'
while W<=W2:
    f=f'{d}/v{W}.bin'; nxt=f'{d}/v{W+1}.bin'
    if os.path.exists(f) and (os.path.exists(nxt) or (W==W2 and not alive())):
        out.write(json.dumps(feats(W,f))+'\n'); out.flush(); os.remove(f); W+=1
    elif not alive() and not os.path.exists(f): print('hs stopped at',W); sys.exit(1)
    else: time.sleep(0.2)
print('done',W1,W2)
PY
