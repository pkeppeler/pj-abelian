#!/usr/bin/env python3
"""measure.py CMD ARGS...: run a command, then print wall time, CPU time and peak RSS of the child to stderr."""
import resource, subprocess, sys, time
t = time.time()
rc = subprocess.call(sys.argv[1:])
r = resource.getrusage(resource.RUSAGE_CHILDREN)
print(f"[measure] rc={rc} wall={time.time() - t:.1f}s user={r.ru_utime:.1f}s sys={r.ru_stime:.1f}s peak_rss={r.ru_maxrss / 1024:.1f}MiB", file=sys.stderr)
sys.exit(rc)
