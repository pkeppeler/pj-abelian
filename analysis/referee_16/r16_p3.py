"""R16: independent check of L23 11.7 P3 from the 12 face orbits printed in annals_77graph.log (offsets in L-coordinates).
Checks on the L-periodic lift (window of offsets): every edge in exactly 2 faces; every vertex link one cycle;
no loops / multi-edges (simplicial); lift connected (edge offsets generate Z^2); quotient orientable (coherent face
orientations). With chi = 0, connected + orientable + Z^2 deck group => the lift is the universal cover of a torus,
i.e. a planar triangulation; a simplicial triangulation of the plane is 3-connected.
Usage: python3 -I r16_p3.py annals_77graph.log"""
import sys, re, itertools
faces = []
for line in open(sys.argv[1]):
    m = re.match(r"\s*FACE (\S+)@\((-?\d+), (-?\d+)\) (\S+)@\((-?\d+), (-?\d+)\) (\S+)@\((-?\d+), (-?\d+)\)", line)
    if m:
        g = m.groups(); faces.append(tuple((g[3*i], (int(g[3*i+1]), int(g[3*i+2]))) for i in range(3)))
print("face orbits:", len(faces))
R = 4
def sh(v, o): return (v[0], (v[1][0] + o[0], v[1][1] + o[1]))
lift = set()
for f in faces:
    for o in itertools.product(range(-R, R + 1), repeat=2):
        lift.add(frozenset(sh(v, o) for v in f))
inner = lambda v: abs(v[1][0]) <= R - 2 and abs(v[1][1]) <= R - 2
edges = {}
for f in lift:
    for a, b in itertools.combinations(f, 2): edges.setdefault(frozenset((a, b)), []).append(f)
bad = []
for e, fs in edges.items():
    a, b = tuple(e)
    if all(inner(v) for v in e) and len(fs) != 2: bad.append(("edge not in 2 faces", e, len(fs)))
    if a[0] == b[0] and a[1] == b[1]: bad.append(("loop", e))
for f in lift:
    if len(f) != 3: bad.append(("degenerate face", f))
# links
verts = {v for f in lift for v in f}
for v in verts:
    if not (abs(v[1][0]) <= R - 2 and abs(v[1][1]) <= R - 2): continue
    nb = {}
    for f in lift:
        if v in f:
            a, b = [u for u in f if u != v]
            nb.setdefault(a, set()).add(b); nb.setdefault(b, set()).add(a)
    if any(len(s) != 2 for s in nb.values()): bad.append(("link not 2-regular", v)); continue
    start = next(iter(nb)); seen = {start}; cur = start; prev = None
    while True:
        nxt = [u for u in nb[cur] if u != prev][0]
        if nxt == start: break
        prev, cur = cur, nxt; seen.add(cur)
    if len(seen) != len(nb): bad.append(("link not one cycle", v))
# connectivity: offsets reachable from (T1+, 0) along edges generate Z^2
import collections
adj = collections.defaultdict(set)
for e in edges:
    a, b = tuple(e); adj[a].add(b); adj[b].add(a)
start = ("T1+", (0, 0)); comp = {start}; dq = [start]
while dq:
    u = dq.pop()
    for w in adj[u]:
        if w not in comp: comp.add(w); dq.append(w)
offs_T1 = {v[1] for v in comp if v[0] == "T1+"}
gen = (1, 0) in offs_T1 and (0, 1) in offs_T1
# orientability: orient each face orbit by a sign so that every edge is traversed oppositely by its two faces
import itertools as it
def oriented_edges(f, s):
    f = list(f); f = f if s == 1 else f[::-1]
    return [(f[i], f[(i + 1) % 3]) for i in range(3)]
orbit_faces = [list(f) for f in faces]
ok_orient = None
for signs in it.product((1, -1), repeat=len(faces)):
    dirs = collections.Counter()
    for f, s in zip(orbit_faces, signs):
        for o in it.product(range(-2, 3), repeat=2):
            g = [sh(v, o) for v in f]
            for a, b in oriented_edges(g, s): dirs[(a, b)] += 1
    if all(dirs[(a, b)] == 0 or dirs[(b, a)] == 0 for (a, b) in dirs if inner(a) and inner(b)):
        ok_orient = signs; break
print("lift: edges in 2 faces, links cycles, no loops:", "OK" if not bad else bad[:5])
print("lift connected, T1+ offsets reach (1,0) and (0,1):", gen)
print("orientable (coherent orientation of the 12 face orbits exists):", ok_orient is not None)
print("RESULT", "PASS" if not bad and gen and ok_orient is not None else "FAIL")
def canon(e):
    a, b = sorted(e)
    return (a[0], b[0], (b[1][0] - a[1][0], b[1][1] - a[1][1]))
orbits = {canon(e) for e in edges}
print("distinct edge orbits in the lift:", len(orbits), "(18 = no multi-edges among the 18 quotient edges)")
