"""Referee 3b, degenerate-fan audit (orchestrator question after L8 7b0c992), part (a): at REAL nodes, does any fan
triangle of a fan actually chosen by ystrict_proof.py (per real piece) or yside_hex_proof.py (per band) degenerate?

Fan = centre v and the other vertices V_0..V_m in CCW order (octagon, or heptagon on ystrict's j = -3, -2, -1 pieces).
Measured per fan, normalised by the node scale dX + dY:
  dmin   = min |V_i - v|                                  (vertex at the centre: ray undefined)
  amin   = min over fan triangles of |orient(v, V_i, V_(i+1))| / scale^2   (0: collinear or coincident)
  kind of the degenerate triangle: 'coincident' (V_i = V_(i+1)), 'same ray' (angle 0), 'opposite' (angle 180),
  extmin = orient(v, V_m, V_0)/scale^2 (exterior wedge), and the largest single fan angle / the exterior angle in deg.
Fan centres are those printed in the committed logs at b1cd802 (lines/L11/ystrict_proof.log, yside_hex_proof.log).
yside_hex bands are located by evaluating the script's own band curves (prefix exec'd from a SANDBOX copy).
Usage: python degenerate_fans.py <sandbox copy of lines/L11 at b1cd802>      Log: degenerate_fans.log
"""
import os, sys, re, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.environ.setdefault("MODEL_DPS", "80")
from model import *
SBX = os.path.abspath(sys.argv[1])
LOG = open(os.path.join(HERE, "degenerate_fans.log"), "w")
def log(*a):
    s = " ".join(str(x) for x in a); print(s); LOG.write(s + "\n"); LOG.flush()
T0 = time.time()
NAMES = {"P": ["Sa", "A", "ca", "Z", "cb", "B", "Sb", "Ap"], "L": ["Sa", "AL", "caL", "ZL", "cbL", "BL", "Sm", "ApL"],
         "R": ["Sm", "AR", "caR", "ZR", "cbR", "BR", "Sb", "ApR"]}
# ---------------- chosen fans from the committed logs
ylog = open(os.path.join(SBX, "ystrict_proof.log")).read()
YS = {}
for m in re.finditer(r"\[(.*?) (\d+)\] ([PLR]): fan from (\S+) valid", ylog):
    kind = m.group(1); key = m.group(3)
    jlab = "j<=-4" if kind.startswith("2D region j < -3") else ("j>=4" if kind.startswith("2D region j >= 4") else "j=" + kind.split("= ")[1])
    YS.setdefault(jlab, {})[key] = m.group(4)
hlog = open(os.path.join(SBX, "yside_hex_proof.log")).read()
YH = {}
for m in re.finditer(r"band (\d+) ([PLR]): fan from (\S+) valid", hlog):
    YH.setdefault(int(m.group(1)), {})[m.group(2)] = m.group(3)
log("ystrict fans per real piece:", YS)
log("yside_hex fans per band:", YH)
DROP = {"j=-3": ("R", "BR"), "j=-2": ("P", "B"), "j=-1": ("L", "BL")}

# ---------------- yside_hex band curves (the script's own), numerically
src = open(os.path.join(SBX, "yside_hex_proof.py")).read()
pre = src[:src.index("NB = len(BOUND) - 1")]
g = {"__file__": os.path.join(SBX, "yside_hex_proof.py"), "__name__": "prefix"}
cwd = os.getcwd(); os.chdir(SBX); sys.path.insert(0, SBX)
exec(compile(pre, "yside_hex_prefix", "exec"), g)
os.chdir(cwd)
BOUND = g["BOUND"]
def ev_ts(p, sv):
    return sum(mp.mpf(int(c.p)) / int(c.q) * TAU**int(mo[0]) * sv**int(mo[1]) for mo, c in zip(p.monoms(), p.coeffs()))
def gk(k, sv):
    c0, c1 = BOUND[k]
    return -ev_ts(c0, sv) / ev_ts(c1, sv)
log(f"yside_hex: {len(BOUND) - 1} bands, curves loaded [{time.time() - T0:.0f}s]")
def bands_of(sv, qv, tol):
    gs = [gk(k, sv) for k in range(len(BOUND))]
    out = [k for k in range(len(BOUND) - 1) if gs[k] - tol <= qv <= gs[k + 1] + tol]
    return out

# ---------------- fan metrics
def fan_metrics(verts, names, centre, sc):
    i0 = names.index(centre); n = len(verts)
    v = verts[i0]; Vs = [verts[(i0 + i) % n] for i in range(1, n)]; Vn = [names[(i0 + i) % n] for i in range(1, n)]
    dmin = min(mp.norm(p - v) for p in Vs) / sc
    worst = (mp.inf, None)
    angs = []
    for i in range(len(Vs) - 1):
        a, b = Vs[i] - v, Vs[i + 1] - v
        o = abs(cross(a, b)) / sc**2
        if mp.norm(Vs[i] - Vs[i + 1]) / sc < mp.mpf(10)**-40: kd = "coincident"
        elif mp.norm(a) / sc < mp.mpf(10)**-40 or mp.norm(b) / sc < mp.mpf(10)**-40: kd = "vertex at centre"
        else: kd = "same ray" if (a.T * b)[0] > 0 else "opposite"
        if o < worst[0]: worst = (o, f"({centre},{Vn[i]},{Vn[i + 1]}) {kd}")
        if mp.norm(a) > 0 and mp.norm(b) > 0: angs.append(mp.atan2(cross(a, b), (a.T * b)[0]) * 180 / mp.pi)
    a, b = Vs[-1] - v, Vs[0] - v
    ext = cross(a, b) / sc**2
    exta = mp.atan2(cross(a, b), (a.T * b)[0]) * 180 / mp.pi if mp.norm(a) > 0 and mp.norm(b) > 0 else mp.nan
    return dmin, worst, ext, (max(angs) if angs else mp.nan), exta, (sum(angs) if angs else mp.nan)

def jval(nd): return nd.path.count("R") - nd.path.count("L") - (-nd.n - 1)
def piece(j): return "j<=-4" if j <= -4 else ("j>=4" if j >= 4 else f"j={j}")

nodes = []
for n in (-1, -2, -3, -5, -8):
    nodes += tree(unit_root(n), 9)
for n in (-1, -2):
    for p_ in range(0, 30, 4):
        for q_ in range(1, 40, 6):
            for w in ("L" * p_ + "R" * q_, "R" * p_ + "L" * q_):
                nd = unit_root(n)
                for ch in w: nd = nd.children()[0 if ch == "L" else 1]
                nodes.append(nd)
log(f"{len(nodes)} real nodes (depth 9 in 5 unit intervals, plus corner paths) [{time.time() - T0:.0f}s]")
EPS0 = mp.mpf(10)**-40
rec = {}
def upd(script, where, key, centre, met, nd):
    dmin, worst, ext, amax, exta, tot = met
    k = (script, where, key, centre)
    r = rec.setdefault(k, {"n": 0, "dmin": (mp.inf, ""), "amin": (mp.inf, ""), "ext": (mp.inf, ""), "amax": -mp.inf, "exta": mp.inf,
                           "ndeg": 0, "degkinds": set(), "ncentre": 0, "j": set()})
    r["n"] += 1; r["j"].add(jval(nd))
    lab = f"unit {nd.n} {nd.path or 'root'} j={jval(nd)} r={mp.nstr(nd.r, 3)}"
    if dmin < r["dmin"][0]: r["dmin"] = (dmin, lab)
    if worst[0] < r["amin"][0]: r["amin"] = (worst[0], lab + " " + worst[1])
    if ext < r["ext"][0]: r["ext"] = (ext, lab)
    if amax > r["amax"]: r["amax"] = amax
    if exta < r["exta"]: r["exta"] = exta
    if dmin < EPS0: r["ncentre"] += 1
    if worst[0] < EPS0: r["ndeg"] += 1; r["degkinds"].add(worst[1].split(") ")[1])
for nd in nodes:
    L, R = nd.children(); sc = nd.dX + nd.dY
    OCT = {"P": nd.octY(), "L": L.octY(), "R": R.octY()}
    j = jval(nd); pc = piece(j)
    # ystrict
    for key in "PLR":
        names = list(NAMES[key]); verts = list(OCT[key])
        if pc in DROP and DROP[pc][0] == key:
            i = names.index(DROP[pc][1]); names.pop(i); verts.pop(i)
        upd("ystrict", pc, key, YS[pc][key], fan_metrics(verts, names, YS[pc][key], sc), nd)
    # yside_hex (no vertex dropped)
    sv = mp.mpf(nd.kb) / (nd.ka + nd.kb); qv = nd.dY / sc
    for b in bands_of(sv, qv, mp.mpf(10)**-30):
        for key in "PLR":
            upd("yside_hex", f"band {b}", key, YH[b][key], fan_metrics(OCT[key], NAMES[key], YH[b][key], sc), nd)
log(f"metrics done [{time.time() - T0:.0f}s]")
log("columns: script, piece/band, container, centre: #nodes | min centre-vertex dist | min fan-triangle |orient| (where) |"
    " min exterior orient | max fan angle | min exterior angle | #nodes with a degenerate triangle (kinds) | #with a vertex at the centre")
for k in sorted(rec, key=lambda x: (x[0], x[1], x[2])):
    r = rec[k]
    log(f"{k[0]:9s} {k[1]:8s} {k[2]} {k[3]:4s}: n={r['n']:5d} | dmin {mp.nstr(r['dmin'][0], 3):>9s} | amin {mp.nstr(r['amin'][0], 3):>9s} "
        f"[{r['amin'][1]}] | ext {mp.nstr(r['ext'][0], 3):>9s} | maxang {mp.nstr(r['amax'], 5)} | minext {mp.nstr(r['exta'], 5)} | "
        f"degenerate at {r['ndeg']} {sorted(r['degkinds'])} | centre-hit {r['ncentre']}  j in {sorted(r['j'])[:3]}..{sorted(r['j'])[-1:]}")
log(f"done [{time.time() - T0:.0f}s]")
