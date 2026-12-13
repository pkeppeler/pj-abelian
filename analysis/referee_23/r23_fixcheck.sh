#!/bin/bash
# R22 fix check of L27 87185d1 (merged f7c553e): clean archive, sinst_check 300, built-in SM3/SM4 flags, and
# independent sed mutants of the same two gates. Usage: r23_fixcheck.sh [commit]
set -u; C=${1:-f7c553e}; export PYTHONDONTWRITEBYTECODE=1; ulimit -v 4000000
W=$(mktemp -d); git -C "$(git rev-parse --show-toplevel)" archive "$C" | tar -x -C "$W"; cd "$W/lines/L27"
echo "== baseline 300"; nice python3 sinst_check.py 300 > b.log; diff -q b.log sinst_check_300.log && echo "byte-identical to committed log"; grep "GATE\|RESULT" b.log
for m in SM3 SM4; do echo "== built-in --mutant-$m"; nice python3 sinst_check.py 300 --mutant-$m > m.log; diff -q m.log sinst_check_mut${m}_300.log && echo "byte-identical to committed log"; grep "GATE\|RESULT" m.log; done
cp sinst_check.py x3.py; sed -i 's/if (tc == D0 and not MUT3) else/if False else/' x3.py
cp sinst_check.py x4.py; sed -i 's/range(1 if MUT4 else 40)/range(1)/' x4.py
for f in x3 x4; do echo "== independent sed mutant $f (sites: $(grep -c 'if False else\|range(1):' $f.py))"; nice python3 $f.py 300 | grep "GATE\|RESULT"; done
rm -rf "$W"
