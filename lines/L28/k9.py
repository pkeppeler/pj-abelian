"""K9 (PREREG_K9.md): Myhill-Nerode lower bounds for k-synchronized automata reading msd-first (W, c(W)) digit pairs.
usage: python3 k9.py gen [Wmax]   -> writes certs/k9.json (searching q, both bases) for the given Wmax (default 3800)
       python3 k9.py check        -> verifies certs/k9.json exactly (integers only) against data/c_W.tsv"""
import sys, json, os, itertools
from common import load_c, HERE
c_all = load_c()
CERT = os.path.join(HERE, 'certs', 'k9.json')


def accepted(c, Wmax, k, q, u, v):
    """None if undecided, else bool. u = (Wu, Cu) prefix, v = (Wv, Cv) suffix of length q."""
    W = u[0] * k ** q + v[0]; C = u[1] * k ** q + v[1]
    if not (1 <= W <= Wmax): return None
    return c[W] == C


def gen(Wmax):
    c = {w: x for w, x in c_all.items() if w <= Wmax}
    assert all(w in c for w in range(1, Wmax + 1))
    out = {'Wmax': Wmax, 'convention': 'msd-first digit pairs, leading (0,0) allowed, decided iff 1 <= W <= Wmax'}
    for k in (2, 3):
        best = None
        q = 1
        while k ** q <= Wmax // 2:
            rows = {}
            Wu = 1
            while (Wu + 1) * k ** q - 1 <= Wmax:
                Cus = {c[Wu * k ** q + Wv] // k ** q for Wv in range(k ** q)} | {0}
                for Cu in Cus:
                    row = frozenset((Wv, c[Wu * k ** q + Wv] - Cu * k ** q) for Wv in range(k ** q)
                                    if 0 <= c[Wu * k ** q + Wv] - Cu * k ** q < k ** q)
                    rows.setdefault(row, (Wu, Cu))
                Wu += 1
            if best is None or len(rows) > len(best[1]): best = (q, rows)
            q += 1
        q, rows = best
        U = list(rows.items())
        pairs = []
        for (r1, u1), (r2, u2) in itertools.combinations(U, 2):
            d = sorted(r1 ^ r2)[0]               # (Wv, Cv) in exactly one row
            pairs.append([list(u1), list(u2), list(d)])
        out['base%d' % k] = {'q': q, 'prefixes': [list(u) for _, u in U], 'separators': pairs}
        print('base %d, Wmax %d: best q = %d, N = %d separated prefixes' % (k, Wmax, q, len(U)), flush=True)
    return out


def check(cert):
    Wmax = cert['Wmax']; c = c_all; bad = 0
    for k in (2, 3):
        b = cert['base%d' % k]; q = b['q']
        U = [tuple(u) for u in b['prefixes']]
        need = {frozenset([a, bb]) for a, bb in itertools.combinations(U, 2)}
        got = set()
        for u1, u2, v in b['separators']:
            u1, u2, v = tuple(u1), tuple(u2), tuple(v)
            assert 0 <= v[0] < k ** q and 0 <= v[1] < k ** q
            a1, a2 = accepted(c, Wmax, k, q, u1, v), accepted(c, Wmax, k, q, u2, v)
            if a1 is None or a2 is None or a1 == a2: bad += 1; continue
            got.add(frozenset([u1, u2]))
        ok = need <= got
        bad += not ok
        print('base %d (q = %d, Wmax = %d): %d prefixes, %d/%d pairs separated by a decided suffix -> %s'
              % (k, q, Wmax, len(U), len(got & need), len(need), 'any K9 DFA has >= %d states' % len(U) if ok else 'FAIL'))
    print('RESULT:', 'ALL CERTIFICATES VERIFIED' if not bad else '%d FAILURES' % bad)
    return bad


if __name__ == '__main__':
    if sys.argv[1] == 'gen':
        Wmax = int(sys.argv[2]) if len(sys.argv) > 2 else 3800
        res = gen(Wmax)
        if Wmax == max(c_all):
            json.dump(res, open(CERT, 'w'))
            print('wrote', CERT)
    else:
        sys.exit(1 if check(json.load(open(CERT))) else 0)
