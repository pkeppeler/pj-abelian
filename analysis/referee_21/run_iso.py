"""R21 runner: run a script from a clean `git archive` copy under `python3 -I` (no env vars, no user site, no cwd on
sys.path), with only the script's own directory put on sys.path so that its sibling imports resolve.
Usage: python3 -I run_iso.py /path/to/script.py [args...]"""
import sys, os, runpy
path = os.path.abspath(sys.argv[1])
sys.path.insert(0, os.path.dirname(path))
sys.argv = [path] + sys.argv[2:]
runpy.run_path(path, run_name="__main__")
