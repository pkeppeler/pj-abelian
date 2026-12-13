# Clean-copy rerun used by referee_24 sec. 7. Usage: bash run600.sh <scratch dir>
# (clean copy: git archive HEAD | tar -x -C <scratch>/clean; empty <scratch>/l29scr)
set -x
S=${1:?scratch dir}
ulimit -v 4000000
export L29_SCRATCH=$S/l29scr
cd $S/clean/lines/L29
nice python3 exp_cont.py 600 --K 2 --deltas 3 --solve 3 --kernel lsys3 --start uR
nice python3 exp_cont.py 600 --K 2 --deltas 3 --solve 3 --kernel lsys3 --start V
nice python3 exp_cont.py 600 --K 2 --deltas 3 --solve 3 --kernel lsys
for st in uR V; do for d in 0 1; do nice python3 exp_cont.py 600 --K 2 --deltas $d --solve $d --kernel lsys3 --start $st; done; done
