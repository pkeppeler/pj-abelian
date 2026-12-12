"""Collect lines/L1/results/*.json into a table (markdown + CSV)."""
import json, glob, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
rows = []
for f in glob.glob(os.path.join(HERE, 'results', 'w*_h*.json')):
    m = json.load(open(f)); W = m['W']; L = W + 1
    r = m.get('run'); sec = r['seconds'] if isinstance(r, dict) else None
    b = m.get('beta_crease')
    rows.append(dict(W=W, H=m['H'], cap=m['cap'], cap_over_W=m['cap'] / W, beta=b,
                     h_from_beta=math.sqrt(0.5 - b * b) if b else None, y0_fit=m.get('y0_fit'),
                     contact0_gap=m.get('gap_lattice(0)'),
                     S1x=(m.get('S(-1)') or [None, None])[0], S1y=(m.get('S(-1)') or [None, None])[1], gap1=m.get('gap_lattice(-1)'),
                     S2x=(m.get('S(-2)') or [None, None])[0], S2y=(m.get('S(-2)') or [None, None])[1], gap2=m.get('gap_lattice(-2)'),
                     seconds=sec, margin=r['margin'] if isinstance(r, dict) else None, coarse=m.get('coarse')))
rows.sort(key=lambda d: d['W'])
def fmt(v, p=6):
    if v is None: return ''
    if isinstance(v, float): return f'{v:.{p}f}' if abs(v) < 10 else f'{v:.0f}'
    return str(v)
keys = ['W', 'H', 'cap', 'cap_over_W', 'beta', 'h_from_beta', 'y0_fit', 'contact0_gap', 'S1x', 'S1y', 'gap1', 'S2x', 'S2y', 'gap2', 'seconds', 'margin', 'coarse']
with open(os.path.join(HERE, 'table.csv'), 'w') as fo:
    fo.write(','.join(keys) + '\n')
    for d in rows: fo.write(','.join(fmt(d[k]).replace(',', ';') if not isinstance(d[k], list) else 'x'.join(map(str, d[k])) for k in keys) + '\n')
print('| ' + ' | '.join(keys) + ' |'); print('|' + '---|' * len(keys))
for d in rows: print('| ' + ' | '.join(fmt(d[k]) if not isinstance(d[k], list) else 'x'.join(map(str, d[k])) for k in keys) + ' |')
