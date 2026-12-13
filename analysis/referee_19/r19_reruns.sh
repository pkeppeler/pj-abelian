#!/usr/bin/env bash
# Referee 19: rerun every script REPORT 9.6 / 9.7 cite (plus 10.1's stability script, which closes 9.7's [cert]
# completeness) from a clean `git archive HEAD`, and compare with the committed logs.
# Usage: bash r19_reruns.sh SCRATCH_DIR   (needs sympy, numpy)
set -u
S="$1"; REPO="$(git rev-parse --show-toplevel)"
rm -rf "$S/clean" "$S/out"; mkdir -p "$S/clean" "$S/out"
(cd "$REPO" && git archive HEAD) | tar -x -C "$S/clean"
L="$S/clean/lines/L23"; O="$S/out"
echo "archive of $(cd "$REPO" && git rev-parse HEAD)"
run() {  # name log args...
  local name="$1" log="$2"; shift 2
  (cd "$L" && python3 "$name" "$@" > "$O/$log" 2>&1); local rc=$?
  if cmp -s "$O/$log" "$L/$log"; then echo "IDENTICAL  $name $* (exit $rc)";
  elif diff <(cat "$O/$log") <(grep -v -E '^(real|user|sys)[[:space:]]' "$L/$log" | sed -e '${/^$/d}') > /dev/null; then
    echo "IDENTICAL (content; committed log also has time(1) output appended)  $name $* (exit $rc)";
  else echo "DIFFERENT  $name $* (exit $rc)"; diff "$O/$log" "$L/$log" | head -20; fi
}
run annals_fordid_sym.py annals_fordid_sym.log
run annals_diamondid_sym.py annals_diamondid_sym.log
run annals_diamond_sym.py annals_diamond_sym_60.log 60
run annals_diamond_stab.py annals_diamond_stab.log 60
run annals_fd.py annals_fd_1500.log 38 26 1500
