#!/usr/bin/env bash
# Usage: lean_axiom_check.sh AXIOMFILE   (run inside lines/L8 after the build)
# Elaborates AXIOMFILE (one "#print axioms <thm>" per theorem) and fails unless
#  - every listed theorem produced exactly one axiom report,
#  - no report mentions sorryAx,
#  - every reported axiom is one of propext, Classical.choice, Quot.sound
#    (native_decide would show up as Lean.ofReduceBool and fails).
# Lean may wrap long messages, so the output is joined into one line before parsing.
set -euo pipefail
f="$1"
if [ ! -f "$f" ]; then echo "$f is missing"; exit 1; fi
if ! lake env lean "$f" > axioms.txt 2>&1; then cat axioms.txt; echo "$f failed to elaborate"; exit 1; fi
cat axioms.txt
want=$(grep -cE '^[[:space:]]*#print axioms ' "$f" || true)
flat=$(tr '\n' ' ' < axioms.txt | tr -s ' ')
n=$({ grep -oE "depends on axioms|does not depend on any axioms" <<< "$flat" || true; } | wc -l)
echo "theorems listed: $want, axiom reports: $n"
if [ "$want" -eq 0 ]; then echo "$f lists no theorems"; exit 1; fi
if [ "$n" -ne "$want" ]; then echo "report count does not match the number of listed theorems"; exit 1; fi
if grep -q "sorryAx" <<< "$flat"; then echo "A theorem listed as proved depends on sorry"; exit 1; fi
lists=$({ grep -oE "depends on axioms: \[[^]]*\]" <<< "$flat" || true; } | wc -l)
none=$({ grep -oE "does not depend on any axioms" <<< "$flat" || true; } | wc -l)
if [ $((lists + none)) -ne "$n" ]; then echo "could not parse every axiom list"; exit 1; fi
bad=$({ grep -oE "depends on axioms: \[[^]]*\]" <<< "$flat" || true; } | sed -e 's/.*\[//' -e 's/\]//' | tr ',' '\n' \
      | tr -d ' ' | grep -vE '^(propext|Classical\.choice|Quot\.sound)$' | grep -v '^$' | sort -u || true)
if [ -n "$bad" ]; then echo "Unexpected axioms:"; echo "$bad"; exit 1; fi
echo "OK: all $n listed theorems use only propext, Classical.choice, Quot.sound."
