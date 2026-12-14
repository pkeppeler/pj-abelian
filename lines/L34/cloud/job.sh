#!/bin/bash
# Phase-1 cloud job (line L34): for each width W (H = 3W/2) build the seed, solve with qid34, check the result with the
# referee's independent verifier, pack and hash it, and copy everything to a bucket if one is given.
#
# usage: job.sh WORKDIR W [W ...]
# env:   BUCKET=s3://bucket/prefix   copy results and a status file there (needs the aws CLI); empty = local only
#        BPC=12                      planned solver memory, bytes per quarter cell (measured peak 10.4 to 11.7)
#        RESERVE_GIB=4               memory left for the system; solves start largest first while the plan fits
#        VERIFY_SRC=path/verify.c    default lines/L34/verifier/verify.c
#        CKPT_SEC                    checkpoint interval override (default grows with the size)
# Every step leaves a marker, so a restart (reboot, spend-limit pause, kill) continues where it stopped; the solver
# resumes from its checkpoint. Exit 0 only if every width has a result record with a verifier PASS.
set -u
[ $# -ge 2 ] || { echo "usage: job.sh WORKDIR W [W ...]"; exit 1; }
REPO="$(cd "$(dirname "$0")/../../.." && pwd)"; L34="$REPO/lines/L34"
WD="$(mkdir -p "$1" && cd "$1" && pwd)"; shift
WIDTHS=$(printf '%s\n' "$@" | sort -rn | tr '\n' ' ')
BUCKET="${BUCKET:-}"; BPC="${BPC:-12}"; RESERVE_GIB="${RESERVE_GIB:-4}"
VERIFY_SRC="${VERIFY_SRC:-$L34/verifier/verify.c}"
mkdir -p "$WD/bin" "$WD/seedcache"
now() { date -u +%FT%TZ; }
say() { echo "$(now) $*" | tee -a "$WD/job.log"; }
up()  { [ -z "$BUCKET" ] || aws s3 cp --only-show-errors "$1" "$BUCKET/$2" || say "upload failed: $2"; }

[ -x "$WD/bin/qid34" ]  || gcc -O3 -march=native -o "$WD/bin/qid34" "$L34/qid34.c" || exit 1
[ -x "$WD/bin/verify" ] || gcc -O2 -o "$WD/bin/verify" "$VERIFY_SRC" || exit 1
COMMIT=$(git -C "$REPO" rev-parse HEAD 2>/dev/null || echo unknown)
say "job start: widths $WIDTHS commit $COMMIT cpus $(nproc) mem $(awk '/MemTotal/{printf "%.1f GiB", $2/1048576}' /proc/meminfo)"

status() {   # one short text file a person can read; no identifiers beyond sizes and times
  { echo "status at $(now)   commit $COMMIT"
    for W in $WIDTHS; do
      d="$WD/w$W"; s="waiting"
      [ -f "$d/seed.done" ] && s="seed built"
      [ -f "$d/solve.started" ] && s="solving since $(cat "$d/solve.started")"
      [ -f "$d/solve.done" ] && s="solved"
      [ -f "$d/verify.done" ] && s="verified"
      [ -f "$d/result.json" ] && s="DONE"
      [ -f "$d/FAILED" ] && s="FAILED: $(cat "$d/FAILED")"
      echo "W=$W: $s"; [ -f "$d/solve.err" ] && tail -c 300 "$d/solve.err" | tr '\r' '\n' | tail -2 | sed 's/^/    /'
    done
    echo "disk: $(df -h "$WD" | awk 'NR==2{print $3" used, "$4" free"}')   mem: $(free -g | awk 'NR==2{print $3" GiB used of "$2}')"
    tail -5 "$WD/job.log"; } > "$WD/status.txt" 2>/dev/null
  up "$WD/status.txt" status.txt
}
( while :; do status; sleep "${STATUS_SEC:-300}"; done ) & STATUS_PID=$!
trap 'kill $STATUS_PID 2>/dev/null' EXIT

cells() { echo $(( (($1 + 1) / 2) * ((3 * $1 / 2 + 1) / 2) )); }
need_gib() { echo $(( ($(cells $1) * BPC + (1 << 30) - 1) >> 30 )); }

# ---- phase A: seeds, one at a time (the builder uses a 4-process pool for the fills)
for W in $WIDTHS; do
  d="$WD/w$W"; mkdir -p "$d"
  [ $((W % 2)) -eq 0 ] || { echo "W must be even" > "$d/FAILED"; continue; }
  if [ ! -f "$d/seed.done" ] && [ ! -f "$d/solve.done" ]; then
    say "W=$W seed build"
    if L14_SCRATCH="$WD/seedcache" python3 "$L34/mkseed_strips.py" "$W" "$d/U0.int64" > "$d/seed.log" 2>&1; then
      tail -1 "$d/seed.log" > "$d/seed.done"; say "W=$W $(cat "$d/seed.done")"
    else echo "seed builder failed" > "$d/FAILED"; say "W=$W seed builder FAILED"; fi
    up "$d/seed.log" "w$W/seed.log"
  fi
done

# ---- phase B: one width from seed to result record
one() {
  local W=$1 H=$((3 * $1 / 2)) d="$WD/w$1" rc
  local base="w${W}_h${H}"
  rm -f "$d/FAILED"
  if [ ! -f "$d/solve.done" ]; then
    [ -f "$d/solve.started" ] || now > "$d/solve.started"
    local ck=${CKPT_SEC:-$(( 600 + $(cells $W) / 500000 ))}       # about 2 h at W = 94,200
    QID_CKPT="$d/ckpt" QID_CKPT_SEC=$ck QID_PEEL=${QID_PEEL:-1000} \
      "$WD/bin/qid34" "$W" "$H" "$d/U0.int64" "$d/e.raw" "$d/V.int64" >> "$d/solve.out" 2>> "$d/solve.err"; rc=$?
    if [ $rc -ne 0 ]; then echo "solver exit $rc" > "$d/FAILED"; up "$d/solve.err" "w$W/solve.err"; return 1; fi
    tail -1 "$d/solve.out" > "$d/solve.done"; rm -f "$d/ckpt" "$d/ckpt.tmp" "$d/U0.int64"
    say "W=$W solved: $(cut -c1-300 "$d/solve.done")"
  fi
  if [ ! -f "$d/verify.done" ]; then
    "$WD/bin/verify" "$W" "$H" "$d/V.int64" "$d/e.raw" > "$d/verify.out" 2> "$d/verify.err"; rc=$?
    if [ $rc -ne 0 ] || ! grep -q '^PASS' "$d/verify.out"; then
      echo "verifier exit $rc: $(head -c 300 "$d/verify.out")" > "$d/FAILED"; say "W=$W VERIFIER DID NOT PASS"; return 1; fi
    cp "$d/verify.out" "$d/verify.done"; say "W=$W verifier: $(cut -c1-200 "$d/verify.done")"
  fi
  if [ ! -f "$d/result.json" ]; then
    python3 "$L34/cloud/record.py" "$W" "$H" "$d/e.raw" "$d/$base.q.2bit" > "$d/record.json" || { echo "record failed" > "$d/FAILED"; return 1; }
    xz -T0 -6 -f "$d/$base.q.2bit" || { echo "xz failed" > "$d/FAILED"; return 1; }
    local shaV; shaV=$(sha256sum "$d/V.int64" | cut -d' ' -f1)
    xz -T0 -2 -f -k "$d/V.int64" && mv "$d/V.int64.xz" "$d/$base.V.int64.xz" || { echo "xz V failed" > "$d/FAILED"; return 1; }
    python3 - "$d" "$base" "$COMMIT" "$shaV" > "$d/result.tmp" <<'PY' || { echo "result record failed" > "$d/FAILED"; return 1; }
import hashlib, json, os, sys
d, base, commit, shaV = sys.argv[1:5]
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 24), b""): h.update(b)
    return h.hexdigest()
r = json.load(open(os.path.join(d, "record.json")))
r.update(commit=commit,
         solver_line=open(os.path.join(d, "solve.done")).read().strip(),
         verifier_line=open(os.path.join(d, "verify.done")).read().strip(),
         seed_line=open(os.path.join(d, "seed.done")).read().strip() if os.path.exists(os.path.join(d, "seed.done")) else None,
         solve_started=open(os.path.join(d, "solve.started")).read().strip(),
         files={base + ".q.2bit.xz": {"sha256": sha(os.path.join(d, base + ".q.2bit.xz")), "bytes": os.path.getsize(os.path.join(d, base + ".q.2bit.xz"))},
                base + ".V.int64.xz": {"sha256": sha(os.path.join(d, base + ".V.int64.xz")), "bytes": os.path.getsize(os.path.join(d, base + ".V.int64.xz"))}},
         sha256_V_int64=shaV,
         note="V and E fix W but not H: the same quarter files also pass as H-1 (referee RV1, F1). W and H are those of this record.")
print(json.dumps(r, indent=1))
PY
    for f in "$base.q.2bit.xz" "$base.V.int64.xz" solve.out solve.err verify.out record.json; do up "$d/$f" "w$W/$f"; done
    mv "$d/result.tmp" "$d/result.json"; up "$d/result.json" "w$W/result.json"
    rm -f "$d/V.int64" "$d/e.raw"
    say "W=$W DONE cap $(python3 -c "import json,sys; print(json.load(open(sys.argv[1]))['cap'])" "$d/result.json")"
  fi
}

# ---- scheduler: largest first, as many at once as the memory plan allows
BUDGET=$(( $(awk '/MemTotal/{print int($2/1048576)}' /proc/meminfo) - RESERVE_GIB ))
declare -A PID; USED=0; PENDING=""
for W in $WIDTHS; do [ -f "$WD/w$W/result.json" ] || [ -f "$WD/w$W/FAILED" ] || PENDING="$PENDING $W"; done
while [ -n "$PENDING" ] || [ ${#PID[@]} -gt 0 ]; do
  REST=""
  for W in $PENDING; do
    n=$(need_gib $W)
    if [ $((USED + n)) -le $BUDGET ] || [ ${#PID[@]} -eq 0 ]; then
      say "W=$W start (plan $n GiB, in use $USED of $BUDGET)"; one $W & PID[$W]=$!; USED=$((USED + n))
    else REST="$REST $W"; fi
  done
  PENDING="$REST"
  wait -n
  for W in "${!PID[@]}"; do
    if ! kill -0 "${PID[$W]}" 2>/dev/null; then unset "PID[$W]"; USED=$((USED - $(need_gib $W))); fi
  done
done
status
ok=1; for W in $WIDTHS; do [ -f "$WD/w$W/result.json" ] || ok=0; done
say "job end: $([ $ok -eq 1 ] && echo ALL DONE || echo INCOMPLETE)"; up "$WD/job.log" job.log; status
[ $ok -eq 1 ]
