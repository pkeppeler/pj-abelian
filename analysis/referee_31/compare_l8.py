"""Sec. 15.4 / 15.3: compare re-proved L8 declarations in L33 against L8, by name and statement.

Usage: python3 compare_l8.py   (run from the repo root; reads files via `git show REF:path`)
A declaration's statement is its text from the keyword up to the first top-level ':=' (or 'where'),
whitespace-normalised. Names are compared after stripping the namespace.
"""
import re, subprocess, sys

REF = "979ca23"
PAIRS = [
    ("lines/L33/L33Topology/ContactY.lean", "lines/L8/SandpileL8/ContactY.lean"),
    ("lines/L33/L33Topology/WallG3.lean", "lines/L8/SandpileL8/Wall.lean"),
    ("lines/L33/L33Topology/Lambda.lean", "lines/L8/SandpileL8/Lambda.lean"),
    # corner constants re-proved inside Lambda.lean, from L8 Algebra / SeamCurve / Seam
    ("lines/L33/L33Topology/Lambda.lean", "lines/L8/SandpileL8/Algebra.lean"),
    ("lines/L33/L33Topology/Lambda.lean", "lines/L8/SandpileL8/SeamCurve.lean"),
    ("lines/L33/L33Topology/Lambda.lean", "lines/L8/SandpileL8/Seam.lean"),
]
OLD = "c83abe7"
KW = r"(?:noncomputable\s+)?(?:private\s+)?(theorem|lemma|def|abbrev|structure)\s+([A-Za-z_][\w.'₀-₉]*)"

def show(path):
    ref = REF
    if path.startswith("OLD:"):
        ref, path = OLD, path[4:]
    return subprocess.run(["git", "show", f"{ref}:{path}"], capture_output=True, text=True, check=True).stdout

def decls(src):
    src = re.sub(r"/-.*?-/", "", src, flags=re.S)
    src = re.sub(r"--[^\n]*", "", src)
    out = {}
    ms = list(re.finditer(KW, src))
    for i, m in enumerate(ms):
        end = ms[i + 1].start() if i + 1 < len(ms) else len(src)
        body = src[m.start():end]
        cut = re.search(r":=|\bwhere\b", body)
        stmt = body[:cut.start()] if cut else body
        out[m.group(2).split(".")[-1]] = " ".join(stmt.split())
    return out

total_bad = 0
for a, b in PAIRS:
    A, B = decls(show(a)), decls(show(b))
    same = [n for n in A if n in B and A[n] == B[n]]
    diff = [n for n in A if n in B and A[n] != B[n]]
    new = [n for n in A if n not in B]
    print(f"{a} vs {b}: first decls {len(A)}, second decls {len(B)}, same {len(same)}, different {len(diff)}, first-only {len(new)}")
    for n in diff:
        print("  DIFF", n); print("    L33:", A[n]); print("    L8 :", B[n])
    print("  first-only:", ", ".join(new) if new else "-")
    missing = [n for n in B if n not in A]
    print("  second-only:", ", ".join(missing) if missing else "-")
    total_bad += len(diff)
print("ALL SAME-NAME STATEMENTS IDENTICAL" if total_bad == 0 else f"{total_bad} STATEMENT DIFFERENCES")
