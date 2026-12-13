"""R23 (referee_24 sec. 12): dynamic leakage audit of lines/L29/idfree.py.
Runs idfree.py unchanged under a sys.addaudithook that records every file open and every subprocess, and wraps
common29.load_identity / brute_full / prep.segmentation so their first call is marked. Everything before the first
load_identity call is the solve phase. Prints the solve-phase opens that are not Python/library imports, and flags
any identity-like path (brute_*, seg_*, patches_*, *.2bit.xz, lines/L1/data, lines/L14/data) in that phase.
usage (cwd lines/L29, L29_SCRATCH set): python3 idfree_audit.py W ANNALS_ODO_PY
"""
import sys, os, runpy, json, re
events = []; phase = ["solve"]
def hook(ev, args):
    if ev == "open" and args and isinstance(args[0], (str, bytes, os.PathLike)):
        events.append((phase[0], "open", os.fsdecode(args[0]), str(args[1]) if len(args) > 1 else ""))
    elif ev in ("subprocess.Popen", "os.exec", "os.system", "os.posix_spawn"):
        events.append((phase[0], ev, str(args[0] if args else ""), ""))
sys.path.insert(0, os.getcwd())
import common29, prep
orig_li = common29.load_identity; orig_bf = common29.brute_full; orig_seg = prep.segmentation
def li(*a, **k):
    if phase[0] == "solve": phase[0] = "compare"; events.append(("compare", "MARK", "load_identity called", ""))
    return orig_li(*a, **k)
def bf(*a, **k):
    events.append((phase[0], "CALL", "brute_full", "")); return orig_bf(*a, **k)
def sg(*a, **k):
    events.append((phase[0], "CALL", "prep.segmentation", "")); return orig_seg(*a, **k)
common29.load_identity = li; common29.brute_full = bf; prep.segmentation = sg
sys.addaudithook(hook)
script = os.path.join(os.getcwd(), "idfree.py")
sys.argv = [script] + sys.argv[1:]
runpy.run_path(script, run_name="__main__")
bad = re.compile(r"brute_|seg_\d|patches_|\.2bit|lines/L1/data|lines/L14/data|identity")
lib = re.compile(r"(site-packages|/usr/lib|/usr/local/lib|__pycache__|\.pyc$|\.so$|/proc/|/dev/)")
solve = [e for e in events if e[0] == "solve"]
nonlib = [e for e in solve if not lib.search(e[2]) and not e[2].endswith(".py")]
flag = [e for e in solve if bad.search(e[2]) or e[1] == "CALL"]
print("AUDIT", json.dumps(dict(events=len(events), solve_phase_events=len(solve),
      solve_phase_nonlib_opens=sorted({(e[1], e[2]) for e in nonlib}),
      solve_phase_identity_like=[list(e) for e in flag],
      compare_phase_first=[list(e) for e in events if e[0] == "compare"][:8])))
