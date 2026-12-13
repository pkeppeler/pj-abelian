"""helpers for Route A round 2 (imports repair_checks' machinery without running its tests)."""
import os, sys, importlib.util, io, contextlib
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'repair_checks.py')).read()
head = src.split("results = {}")[0]
ns = {'__file__': os.path.join(HERE, 'repair_checks.py'), '__name__': 'ra2'}
_argv = sys.argv; sys.argv = ['x', '24']
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(head, 'repair_checks_head', 'exec'), ns)
sys.argv = _argv
globals().update({k: v for k, v in ns.items() if not k.startswith('__')})
