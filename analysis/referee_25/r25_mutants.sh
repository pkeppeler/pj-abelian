#!/bin/bash
# R24 (referee_25): mutants of pchain_check.py and of a cited input, on a clean archive. Usage: bash r25_mutants.sh K [REV]
K=${1:-600}; REV=${2:-HEAD}; R=$(cd "$(dirname "$0")" && pwd); W=$(mktemp -d); cd "$R/../.." && git archive $REV lines | tar -x -C "$W"
export PYTHONDONTWRITEBYTECODE=1
run() { # name file sed-expr
  rm -rf "$W/m"; cp -r "$W/lines" "$W/m"; sed -i "$3" "$W/m/$2"
  if cmp -s "$W/lines/$2" "$W/m/$2"; then echo "== $1: SED DID NOT APPLY"; return; fi
  (cd "$W/m/L27" && python3 pchain_check.py $K > "$W/$1.log" 2>&1); rc=$?
  echo "== $1: pchain_check exit $rc; diff lines vs unmutated: $(diff "$W/base.log" "$W/$1.log" | grep -c '^[<>]')"
  grep -E "^RESULT|signs same|row types used|UNMATCHED|terminal'|NOT REACHED|Traceback|Error" "$W/$1.log" | head -6
  python3 "$R/r25_gate.py" "$W/$1.log" | tail -3
}
(cd "$W/lines/L27" && python3 pchain_check.py $K > "$W/base.log" 2>&1); echo "== base exit $?"; python3 "$R/r25_gate.py" "$W/base.log" | tail -1
# M1 sign relabel: the two pieces' sign labels compared after flipping one ('+' <-> '-')
run M1_sign_relabel L27/pchain_check.py 's/labs_\[hold\[0\]\]\[1\] == labs_\[hold\[1\]\]\[1\]/labs_[hold[0]][1] != labs_[hold[1]][1]/'
# M2 parity rule flipped in the row classifier
run M2_parity_flip L27/pchain_check.py 's/"T4 odd s" if s_ % 2 else "T4 even s"/"T4 odd s" if (s_ + 1) % 2 else "T4 even s"/'
# M3 cited input: instance rotation s shifted by one in L23's annals_succ.instance (breaks DT2 parity input)
run M3_instance_s_shift L23/annals_succ.py 's/return ("T4", perm\[0\], D0, s_)/return ("T4", perm[0], D0, (s_ + 1) % 4)/'
# M4 cited input: successor matcher loses the lattice test (canonical (R2) matcher broken)
run M4_no_lattice_test L27/pchain_check.py 's/if not inL(lam): continue/pass/'
# M5 (for 40e0d2c+): Diamond-centred Ford A_n sign test inverted
run M5_dia_sign L27/pchain_check.py 's/same = (labs_\[hold\[0\]\]\[1\] == labs_\[hold\[1\]\]\[1\]) if len(hold) == 2 else None/same = (labs_[hold[0]][1] != labs_[hold[1]][1]) if len(hold) == 2 else None/'
rm -rf "$W"
