#!/usr/bin/env python3
"""
Mutation check of the test suite: each mutant is verify.c with one line changed to a plausible bug.
The test suite (quick mode) must fail on every mutant.

    python3 mutants.py SCRATCH_DIR

Prints one line per mutant: CAUGHT (tests failed) or SURVIVED (tests passed: a hole in the tests).
"""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCR = sys.argv[1]
SRC = open(os.path.join(HERE, "verify.c")).read()
MUTANTS = [
    ("even W: right neighbour of the seam cell taken as its left neighbour", "else if (W % 2 == 0) r = cur[x];", "else if (W % 2 == 0) r = l;"),
    ("odd W: right neighbour of the axis cell taken as sink", "else r = l;", "else r = 0;"),
    ("even H: lower neighbour of the seam cell taken as its upper neighbour", "else if (H % 2 == 0) d = cur[x];", "else if (H % 2 == 0) d = u;"),
    ("odd H: lower neighbour of the axis cell taken as sink", "else d = u;", "else d = 0;"),
    ("Lap with -3 V", "- 4 * cur[x];", "- 3 * cur[x];"),
    ("burn: axis multiplicity 1 in x", "(wodd && x + 2 == Wq) ? 2 : 1", "1"),
    ("burn: axis multiplicity 1 in y", "(hodd && y + 2 == Hq) ? 2 : 1", "1"),
    ("burn: W = 1 right sink slot not counted", "(x == W - 1)", "0"),
    ("burn: H = 1 lower sink slot not counted", "(y == H - 1)", "0"),
    ("burn: no sink slots counted", "((4u - beta) << 2)", "(4u << 2)"),
    ("burn: threshold off by one in relax", "if (!(s & BURNT) && c <= E_OF(s)) {", "if (!(s & BURNT) && c <= E_OF(s) + 1) {"),
    ("burn: threshold off by one in the scan", "CNT_OF(s) > E_OF(s)) continue;", "CNT_OF(s) > E_OF(s) + 1) continue;"),
    ("burn: threshold too strict in the scan", "CNT_OF(s) > E_OF(s)) continue;", "CNT_OF(s) >= E_OF(s)) continue;"),
    ("burn: full frontier not rescanned", "} while (overflow);", "} while (0);"),
    ("no range check on V", "#define VLIM ((int64_t)((1ll << 60) - 1))", "#define VLIM INT64_MAX"),
    ("over-long E accepted", "if (got != need || extra) {", "if (got != need) {"),
    ("over-long V stream accepted", "if (r > 0) {\n            sha_update(&shaV, &one, 1);", "if (0) {\n            sha_update(&shaV, &one, 1);"),
    ("V size from fstat not checked", "if (S_ISREG(sb.st_mode) && (uint64_t)sb.st_size != N * 8)", "if (0)"),
    ("padding bits not checked", "else if (b & 3) padbad = 1;", ";"),
    ("check 1 skipped", "if (b > 3 && *bad == N) {", "if (0) {"),
    ("xz exit status ignored", "if (!WIFEXITED(ws) || WEXITSTATUS(ws) != 0) {", "if (0) {"),
    ("2-bit cells unpacked from the high end", "for (int j = 0; j < 4; j++, b >>= 2) {\n                    if (c + j < N) st[c + j] = b & 3;", "for (int j = 0; j < 4; j++, b >>= 2) {\n                    if (c + 3 - j < N) st[c + 3 - j] = b & 3;"),
    ("check 3 result ignored", "    if (nb != N) {", "    if (0) {"),
    ("check 2 compares only the first column", "for (uint64_t x = 0; x < Wq; x++)\n            if (out[x] != (int64_t)e[x])", "for (uint64_t x = 0; x < 1; x++)\n            if (out[x] != (int64_t)e[x])"),
    ("last row of V not checked", "for (uint64_t y = 0; y < Hq; y++) {\n        if (y + 1 < Hq) {\n            if (!next_row(down, y + 1)) goto short_file;\n        }\n        lap_row(up, cur, y + 1 < Hq ? down : 0, out);",
     "for (uint64_t y = 0; y < Hq; y++) {\n        if (y + 1 < Hq) {\n            if (!next_row(down, y + 1)) goto short_file;\n        }\n        lap_row(up, cur, y + 1 < Hq ? down : 0, out);\n        if (y + 1 == Hq && Hq > 1) break;"),
]
survived = 0
for i, (name, old, new) in enumerate(MUTANTS):
    assert SRC.count(old) == 1, (name, SRC.count(old))
    d = os.path.join(SCR, f"m{i}")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "verify.c"), "w").write(SRC.replace(old, new))
    for out, flag in (("verify", []), ("verify_lapdump", ["-DLAP_DUMP"]), ("verify_burn", ["-DBURN_ONLY"])):
        subprocess.run(["gcc", "-O2", "-w"] + flag + ["-o", os.path.join(d, out), os.path.join(d, "verify.c")], check=True)
    subprocess.run(["gcc", "-O2", "-w", "-o", os.path.join(d, "fullgrid_ref"), os.path.join(HERE, "fullgrid_ref.c")], check=True)
    r = subprocess.run([sys.executable, os.path.join(HERE, "test_verifier.py"), d, os.path.join(d, "t"), "--quick"], capture_output=True)
    lines = r.stdout.decode().splitlines()
    groups = [l.split(":")[0][5:] for l in lines if l.startswith("FAIL")]
    ok = r.returncode != 0 and any("TOTAL" in l for l in lines)
    survived += not ok
    print(f"{'CAUGHT  ' if ok else 'SURVIVED'} {name}  [failing groups: {', '.join(g.split('.')[0] for g in groups)}]", flush=True)
print(f"{len(MUTANTS) - survived} of {len(MUTANTS)} mutants caught")
sys.exit(1 if survived else 0)
