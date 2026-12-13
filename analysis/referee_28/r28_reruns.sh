#!/bin/sh
# R27 (referee_28): how every log in this directory was produced. S = a scratch dir outside the repo.
# Clean copy of L23's gate (item 5):
#   git archive HEAD | tar -x -C $S; cd $S/lines/L23
#   python3 annals_fdid.py 1500          -> diff against annals_fdid_1500.log: IDENTICAL (14 s)
#   python3 annals_fdid.py 300 --mutant  -> diff against annals_fdid_mut_300.log: IDENTICAL (RESULT FAIL, exit 1)
#   prediction mutants of the gate (sed on the scratch copy): r28_l23gate_mutants_300.log
# Own code (run from a directory outside the repo, python3 -I):
#   python3 -I r28_paper_checks.py                       > r28_paper_checks.log
#   python3 -I r28_transport.py                          > r28_transport.log
#   python3 -I r28_fdid_indep.py 1500 --periods -1,1     > r28_fdid_indep_1500.log   (1 min 52 s)
#   for m in H0 Htr refl wrongp noJ wrongsign unit_half paperbase swaplab; do
#     python3 -I r28_fdid_indep.py 300 --mutant $m | grep -E "# FAIL|ABORT|BUILD|RESULT"; done > r28_fdid_mutants_300.log
# sympy 1.14.0 (pip-installed in this container).
# Sec. 8 (11.27), on a git-archive of the merged head be0cc22 (contains 03ec227, 30046e6):
#   python3 annals_ef4_pdslope.py 1500 / 600 --mutant  -> IDENTICAL to the committed logs
#   cp annals_ef4_pdslope.py r28_pd_keytest.py; patch with r28_pd_keytest.diff; python3 r28_pd_keytest.py 1500
#     -> "600 keys, 600 geometries, 0 ambiguous; terminals geometric-enumerated: Q copy 944, big parent 816"
#   mutants (one sed line each): noH  S = FD.SYM[1]; H = (0, 0, 0);  sq  gS on the neighbouring square;
#     nogU  slS without "- gU"  -> r28_pd_mutants_600.log
#   python3 -I r28_pd_L1.py 60 > r28_pd_L1.log
# Sec. 10 (closing), on a git-archive of the merged head 3bee2af (contains 93635a7):
#   python3 annals_fdid.py 1500 ; 300 --mutant / --mutH0 / --mutrefl / --mutsign -> exits 0,1,1,1,1, all IDENTICAL
#   sed "s/else (0,)); Hwant = (0, 0, 0)/else (2,)); Hwant = (0, 0, 0)/" annals_fdid.py > r28_base180.py
#   python3 r28_base180.py 300 | grep -E "^# |RESULT" > r28_closing_base180_300.log   (RESULT FAIL, labels 105)
# Sec. 11 (FIX 8), on a git-archive of the merged head 1eb96d1 (contains 0e837fd):
#   python3 annals_ef4_pdslope.py 1500 (exit 0) and 600 --mutant (exit 1): IDENTICAL to logs
#   mutants by exact string replacement in scratch copies (r28_fix8_{weak,frame,xshift,enumnoT}.py):
#     weak    both keys back to (Q, kind, s, sorted member circles, U circle)  -> PASS (gate vacuous)
#     frame   tX = META[src[(ix + 1) % 3]][2]                                  -> FAIL, 0/1760 covered
#     xshift  chain-side rel(xx) + (1, 0)                                      -> FAIL, 0/1760
#     enumnoT enumerated key without translations                             -> FAIL, 0/1760
#   -> r28_fix8_mutants_1500.log
