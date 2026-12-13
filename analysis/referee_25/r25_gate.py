"""R24 (referee_25): non-vacuity / consistency gate over a pchain_check.py log (pchain_check itself has no gate).
Usage: python3 r25_gate.py LOG ; prints RESULT PASS/FAIL and exits 1 on FAIL."""
import sys, ast
st = {}
for line in open(sys.argv[1]):
    line = line.strip()
    if not line.startswith("(") and not line.startswith("'"): continue
    k, _, v = line.rpartition(" ")
    try: st[ast.literal_eval(k)] = int(v)
    except Exception: pass
def S(pred): return sum(v for k, v in st.items() if isinstance(k, tuple) and pred(k))
bad = []
started = S(lambda k: k[0] == "A kind")
ended = S(lambda k: k[0] == "terminal")
used = S(lambda k: k[0].startswith("row types used"))
if started == 0: bad.append("no chains")
if not (started == ended == used): bad.append("chains started %d, terminal %d, row-typed %d" % (started, ended, used))
for k in st:
    if isinstance(k, str): bad.append("flag %s %d" % (k, st[k]))          # UNMATCHED, Y_D NOT REACHED
for tag in ("N1", "N2", "N3", "N4", "A_j is a tower piece"):
    if S(lambda k: k[0].startswith(tag) and k[-1] is False): bad.append(tag + " False")
    if S(lambda k: k[0].startswith(tag) and k[-1] is True) == 0: bad.append(tag + " never witnessed")
if S(lambda k: k[0].startswith("row types used") and (k[1] or k[2])): bad.append("even-s T4 or overlap row used")
ford = st.get(("terminal", "Ford"), 0); dia = st.get(("terminal", "Diamond"), 0)
if ford == 0 or dia == 0: bad.append("terminal kind not witnessed")
if st.get(("FORD split signs same", True), 0) != ford: bad.append("Ford same-sign %d != Ford terminals %d" % (st.get(("FORD split signs same", True), 0), ford))
if S(lambda k: k[0] == "FORD terminal: A_n kind" and k[-1] != "two pieces (split)"): bad.append("Ford terminal without split")
for r in ("T4 odd s", "T5", "T4 odd s [terminal]", "T5 [terminal]"):
    if st.get(("row", r), 0) == 0: bad.append("row %s not witnessed" % r)
if S(lambda k: k[0] == "row" and k[1] not in ("T4 odd s", "T5", "T4 odd s [terminal]", "T5 [terminal]")): bad.append("other row type")
ex = [k for k in st if isinstance(k, tuple) and k[0] == "Y_D exit"]
if any("SPLIT" in str(k[-1]) for k in ex): bad.append("Y_D split exit")
if not any("E1" in str(k[-1]) for k in ex) or not any("pole" in str(k[-1]) for k in ex): bad.append("E1/E2 not witnessed")
if S(lambda k: k[0] == "Y_D exit") != S(lambda k: k[0] == "Y_D parent kind"): bad.append("Y_D exits != Y_D rows")
# R25 detail lines, if present
if any(isinstance(k, tuple) and k[0] == "R25 TOWER BOTTOM" for k in st):
    if S(lambda k: k[0] == "R25 TOWER BOTTOM") != started: bad.append("tower-bottom count")
    if S(lambda k: k[0] == "R25 TOWER BOTTOM" and not (k[2] == "F" and k[5] == 2 and k[6] == "same-sign")): bad.append("tower bottom not a same-sign Ford split")
    if S(lambda k: k[0] == "R25 TERMINAL" and k[1] == "Diamond" and k[5] == "F" and k[12] != "same"): bad.append("Diamond terminal, Ford A_n not same-sign split")
print("chains", started, "Ford", ford, "Diamond", dia)
for b in bad: print("FAIL:", b)
print("RESULT", "FAIL" if bad else "PASS"); sys.exit(1 if bad else 0)
