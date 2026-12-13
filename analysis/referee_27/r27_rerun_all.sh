#!/bin/bash
# reruns of L21's JC 2.52-cited scripts from a clean git archive; never with --log
S=/tmp/claude-0/s/662770351727/scratchpad; cd $S/clean/lines/L21
run(){ name=$1; shift; TIMEFORMAT="%R s"; { time timeout 7200 nice python3 -B "$@" > $S/runs/$name.out 2> $S/runs/$name.err; } 2> $S/runs/$name.time; echo "$name exit=$?" >> $S/runs/exits.txt; }
run c4z3 c4z3.py
run c4z_derive c4z_derive.py
run ef_sym ef_sym.py
run c4z_layout_600 c4z_layout.py 600
run jc_check_300 jc_check.py 300
run f1_ef4_300 f1_ef4.py 300
run trace_rows_300 trace_rows.py 300
run trace_rows_600 trace_rows.py 600
run f1_ef4_600 f1_ef4.py 600
run trace_rows_1500 trace_rows.py 1500
echo DONE >> $S/runs/exits.txt
