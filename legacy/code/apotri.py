import json, numpy as np
def side(p1, p2, c, depth=10):
    pts = [p1, p2]
    def rec(a, b, cc, d):
        if d == 0: return
        s = (a + b + cc)/3; pts.append(s)
        rec(a, s, a + (cc - a)/3, d-1); rec(s, b, b + (cc - b)/3, d-1)
    rec(p1, p2, c, depth); return np.array(pts)
def boundary(v1, v2, v3):
    G = (v1 + v2 + v3)/3
    return {"12": side(v1, v2, G), "23": side(v2, v3, G), "31": side(v3, v1, G)}
