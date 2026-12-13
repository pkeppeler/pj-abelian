import math
# Orchestrator check of L16 exact rule (442d38d) with its own v_inf (analysis/check_t4_switch.py). Run from repo root.
src = open("analysis/check_t4_switch.py").read().split("fails = 0")[0]
g = {"__file__": "analysis/check_t4_switch.py"}; exec(compile(src, "t4", "exec"), g)
T = lambda k: k*(k+1)//2
ok = 0; bad = []
for W in list(range(20, 161)):
    v, c = g['vinf'](W, int(0.75*W)+10)
    xc = (W+1)//2                     # 1-based column; for even W the two centre columns are equal by symmetry
    col = [xc*(W+1-xc)] + [int(v[j-1, xc-1]) for j in range(1, v.shape[0]+1)]   # col[0] = top data g(xc)
    n = {j: col[j-1] - 2*col[j] + col[j+1] for j in range(1, len(col)-1)}
    assert all(n[j] in (0,1,2) for j in n if j <= c+1), (W, sorted(set(n.values())))
    R = col[0] - sum(j for j in n if n[j] == 2)
    rule = math.ceil(math.sqrt(2*R + 0.25) - 0.5) - 1
    (ok := ok + 1) if rule == c else bad.append((W, c, rule, R))
print("checked", ok + len(bad), "widths; rule matches", ok, "; mismatches", bad[:10])
