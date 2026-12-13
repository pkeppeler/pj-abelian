"""Score prereg_v1.tsv against cW.tsv. P1: c_pred == c. P2: delta in [-1.35, 0.15]. P3: increments in {0,1}.
usage: python3 score_prereg.py prereg_v1.tsv cW.tsv
"""
import sys
h = 0.68139706993323
def load(f):
    d = {}
    for line in open(f):
        if line.startswith('#') or line.startswith('W'): continue
        a, b = line.split()[:2]; d[int(a)] = int(b)
    return d
pred, c = load(sys.argv[1]), load(sys.argv[2])
for name, lo, hi in [('window 1600..3000', 1600, 3000), ('window 4779..4830', 4779, 4830)]:
    Ws = [W for W in sorted(pred) if lo <= W <= hi and W in c]
    miss = [(W, pred[W], c[W]) for W in Ws if pred[W] != c[W]]
    d = [c[W] - h * (W + 1) for W in Ws]
    p2 = [W for W, x in zip(Ws, d) if not -1.35 <= x <= 0.15]
    p3 = [W for W in Ws if W - 1 in c and c[W] - c[W - 1] not in (0, 1)]
    print(f'{name}: scored {len(Ws)}/{sum(lo <= W <= hi for W in pred)}; P1 hits {len(Ws) - len(miss)} '
          f'({100 * (1 - len(miss) / max(len(Ws), 1)):.1f}%); P2 violations {p2}; P3 violations {p3}')
    if Ws: print(f'   delta range [{min(d):.3f}, {max(d):.3f}]')
    for W, p, a in miss: print(f'   miss W={W} pred={p} actual={a} parity={W % 2} delta={a - h * (W + 1):.3f}')
