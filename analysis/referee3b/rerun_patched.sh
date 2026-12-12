#!/bin/bash
# Referee 3b: rerun every certify.py-based certificate with the interior-zero flag fixed (certify_flag_fix.patch,
# plus a trace line that records any numerator interior zero), in a sandbox copy; compare logs with the committed ones.
# Usage: bash rerun_patched.sh <empty sandbox dir>     Output: patched_rerun.log (next to this script)
set -u
HERE=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$HERE/../.." && pwd); SBX=$1
mkdir -p "$SBX" && cp -r "$REPO/lines/L10" "$REPO/lines/L11" "$SBX/"
HITS="$SBX/iz_hits.txt"; rm -f "$HITS"
python3 - "$SBX/L11/certify.py" "$HITS" <<'PY'
import sys
p, hits = sys.argv[1], sys.argv[2]
src = open(p).read()
old = '''        if a == 0: return True, "0 (exact)"
        b = self.poly_sign(den, lo, hi)
        ok = a is not None and b is not None and b != 0 and a * b == 1 and not self.interior_zero'''
new = '''        if a == 0: return True, "0 (exact)"
        iz_num = self.interior_zero
        b = self.poly_sign(den, lo, hi)
        ok = a is not None and b is not None and b != 0 and a * b == 1 and not self.interior_zero and not iz_num
        if iz_num: open(%r, "a").write("%%s on [%%s,%%s]\\n" %% (num, lo, hi))''' % hits
assert old in src
open(p, "w").write(src.replace(old, new))
PY
OUT="$HERE/patched_rerun.log"; : > "$OUT"
cd "$SBX/L11"
for f in wall_hex_proof pside_hex_proof topwall_beta3 alpha_proof alphaP_proof crosscontacts yside2_parts yunit_contacts yside_hex_proof ystrict_proof; do
  python3 $f.py > /dev/null 2>&1; ec=$?
  if diff -q <(sed 's/\[[0-9]*s\]//g' $f.log) <(sed 's/\[[0-9]*s\]//g' "$REPO/lines/L11/$f.log") > /dev/null; then same=identical; else same=DIFFERENT; fi
  echo "$f: exit $ec, log $same to the committed one (timings ignored)" | tee -a "$OUT"
done
if [ -s "$HITS" ]; then echo "numerator interior zeros hit:" | tee -a "$OUT"; cat "$HITS" | tee -a "$OUT"; else echo "numerator interior-zero flag never raised in any run" | tee -a "$OUT"; fi
