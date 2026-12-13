set -x
ulimit -v 4000000
export L29_SCRATCH=/tmp/claude-0/s/863578555023/scratchpad/l29scr
cd /tmp/claude-0/s/863578555023/scratchpad/clean/lines/L29
nice python3 exp_cont.py 600 --K 2 --deltas 3 --solve 3 --kernel lsys3
nice python3 exp_cont.py 600 --K 2 --deltas 3 --solve 3 --kernel lsys3 --start V
nice python3 exp_cont.py 600 --K 2 --deltas 3 --solve 3 --kernel lsys
