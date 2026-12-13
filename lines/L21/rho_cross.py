"""L21 rho_cross.py (JC.md sec. 2.30): cross-check of L21's junction / centre points against L23's common vertices
(lines/L23/annals_rho_600.log, "RHO c0 w0 | face | source | 2x - D0", read as data). For every generic C0 <= K, every
k = 3 junction x of T0 (L27/L24 builders, read-only) gives (face = the three level-1 subtile labels, normalised by
parent role: C1 = parent whose parents contain the other two, C3 = parent of both; 2x - D0). Compare with the
T-only RHO faces of the same circle: same face label set and same 2x - D0?
Usage: python3 rho_cross.py K [--log]"""
import sys, os, re
_h = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_h, "..", "L27")); sys.path.insert(0, os.path.join(_h, "..", "L24"))
from boundary_check import *

def main():
    K = int(sys.argv[1])
    rho = defaultdict(dict)
    for ln in open(os.path.join(_h, "..", "L23", "annals_rho_600.log")):
        m = re.match(r"RHO (\d+) \((-?\d+), (-?\d+)\) \| (.*?) \| (.*?) \| \((-?\d+), (-?\d+)\)", ln)
        if not m: continue
        c, w1, w2, face, src, a, b = m.groups()
        labs = [t.split("@")[0] for t in face.split()]
        if any("@(" in t for t in face.split()): continue          # only faces with all members at offset 0 (T-only)
        rho[(int(c), (int(w1), int(w2)))][frozenset(labs)] = (int(a), int(b))
    quads, units, globs, laps, fd, get = build_all(K)
    st = Counter(); ex = []
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        if fd[q.C]: continue
        if q.C not in rho: st["circle not in RHO log (c > 600 or absent)"] += 1; continue
        P = list(q.P)
        def parents(c_): return set(quads[c_].P) if c_ in quads else set()
        role = {}
        for c_ in P:
            npar = sum(o in parents(c_) for o in P if o != c_)
            role[c_] = {2: 1, 1: 2, 0: 3}[npar]
        W = full_world(q, (0, 0), (0, 0), 0)
        subs = [i for i, p in enumerate(W) if p["pid"] == 0]
        for x in verts_of(q.sq):
            sq4 = sqs_at(x)
            if not all(s in q.sq for s in sq4): continue
            owners = {s: [i for i in subs if s in W[i]["sq"]] for s in sq4}
            if any(len(o) != 1 for o in owners.values()): continue
            ids = set(o[0] for o in owners.values())
            if len(ids) != 3: continue
            face = frozenset("T%d%s" % (role[W[i]["C"]], W[i]["lab"][1]) for i in ids)
            d = (2 * x[0] - q.D[0], 2 * x[1] - q.D[1])
            r = rho[q.C].get(face)
            if r is None: st[("face not among RHO T-only faces", tuple(sorted(face)))] += 1; ex.append((q.C, tuple(sorted(face)), d)); continue
            st[("same face, 2x - D0 agrees", r == d)] += 1
            if r != d and len(ex) < 6: ex.append((q.C, tuple(sorted(face)), d, r))
    out = ["rho_cross.py: K = %d" % K] + ["  %s %s" % (k, v) for k, v in sorted(st.items(), key=str)] + ["  note: %s" % (e,) for e in ex[:6]]
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(_h, "rho_cross_%d.log" % K), "w").write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()
