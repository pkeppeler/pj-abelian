"""Two-cusp determination test: the rule and its scoring.

Rule R2 (stated before testing): given a sub-patch's Hessian A, its coset (beta mod M_A, M_A = Z^2 + A Z^2; L15's
coset law), the two parent formulas (A_i, beta_i, gamma_i), (A_j, beta_j, gamma_j) at the two cusps it touches, the gap
values g*(A, A_i), g*(A, A_j) (L15's gap law: a function of the Hessian pair) and the continuum cusp positions, the
admissible (beta', gamma') are those with
  (1) contact point with parent i in (1/2 Z)^2,  (2) contact with parent j in (1/2 Z)^2,
  (3) both gaps equal to the gap-law values (gamma' fixed by contact i, then contact j must agree),
  (4) both contact points within R cells (sup norm) of L x (continuum cusp).
Pinned = exactly one admissible candidate (then it is the true one or the rule is contradicted); ambiguous = several,
the truth among them; contradicted = the truth is not admissible.
Gap-law values g* are taken from OTHER widths only (out of sample): for each Hessian pair, the set of gaps seen at the
other widths; if that set has more than one value the cusp is reported as 'gap law broken'.
Usage: python3 twocusp_rule.py   (reads tc2_*.json in L18_WORK, else data/tc2_records.json.xz; writes L18_WORK/twocusp_summary_full.json and the compact data/twocusp_summary.json)"""
import os, sys, json, glob
from fractions import Fraction as Fr
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from lattice import int_basis  # noqa
from twocusp import contact  # noqa
from math import gcd
import numpy as np

work = os.environ.get("L18_WORK", ".")


def lcm(a, b): return a * b // gcd(a, b)


def MA_basis(H):
    A, B, C = H; d = 1
    for x in H: d = lcm(d, x.denominator)
    g = [[d, 0], [0, d], [int(A * d), int(C * d)], [int(C * d), int(B * d)]]
    (p, q), (_, s) = int_basis(g)
    return (Fr(p, d), Fr(q, d)), (Fr(0), Fr(s, d))


def half_int(z): return all((2 * x).denominator == 1 for x in z)


def F(v): return Fr(v)


def load_tc2():
    """tc2 records: from L18_WORK/tc2_*.json if present (fresh twocusp.py runs), else the committed data/tc2_records.json.xz."""
    recs = []
    for f in sorted(glob.glob(os.path.join(work, "tc2_*.json"))):
        recs += json.load(open(f))
    if not recs:
        import lzma
        with lzma.open(os.path.join(HERE, "data", "tc2_records.json.xz"), "rt") as f: recs = json.load(f)
    return recs


def compact(out):
    c = json.loads(json.dumps(out))
    for k, v in c["results"].items():
        if k in ("R2_R8", "R2_R32"):
            v["detail"] = [[d["W"], d["gap"][0], d["gap"][1], d["side"], d["gen"], d["bend"], d["kind"], d["n_adm"]] for d in v["detail"]]
            v["detail_fields"] = ["W", "a", "b", "side", "gen", "bend", "kind", "n_adm"]
        else: v.pop("detail")
    return c


def main():
    recs = load_tc2()
    # gap-law table: per Hessian pair and width, a Counter of gaps over all parent candidates
    from collections import Counter
    table = defaultdict(lambda: defaultdict(Counter))
    for r in recs:
        for c in r["cusps"]:
            for cd in c["cands"]:
                table[(tuple(r["hess"]), tuple(c["parent_hess"]))][r["W"]][cd["gap"]] += 1
    def gstar(pair, W):
        cnt = Counter()
        for W_, cc in table[pair].items():
            if W_ != W: cnt.update(cc)
        if not cnt: return None
        (g, n), = cnt.most_common(1)
        return Fr(g) if n >= 2 else None
    # proper contacts: parent candidate with gap == out-of-sample law value (nearest contact if several)
    nc = 0; nproper = 0; nhalf = 0; nlaw_missing = 0
    for r in recs:
        for c in r["cusps"]:
            nc += 1
            g = gstar((tuple(r["hess"]), tuple(c["parent_hess"])), r["W"])
            c["gstar"] = g
            if g is None: nlaw_missing += 1; c["proper"] = None; continue
            ok = [cd for cd in c["cands"] if Fr(cd["gap"]) == g]
            nhalf += sum(half_int([F(x) for x in cd["z"]]) for cd in c["cands"])
            if ok:
                c["proper"] = min(ok, key=lambda cd: max(abs(x) for x in cd["z_minus_cont"])); nproper += 1
            else: c["proper"] = None
    out = dict(n_subpatches=len(recs), n_cusps=nc, cusps_with_law_value=nc - nlaw_missing, proper_contacts=nproper, results={})
    print({k: v for k, v in out.items() if k != "results"}, flush=True)
    for rule in ("R2", "R2-nogap"):
        for R in (8, 16, 32):
            stats = defaultdict(int); detail = []
            for r in recs:
                cs = [c for c in r["cusps"] if c.get("proper")]
                if len(cs) < 2: stats["fewer_than_2_proper_cusps"] += 1; continue
                cs = cs[:2]
                H = tuple(F(x) for x in r["hess"]); bS = (F(r["beta"][0]), F(r["beta"][1])); gS = F(r["gamma"])
                par = [(tuple(F(x) for x in c["parent_hess"]), (F(c["proper"]["parent_beta"][0]), F(c["proper"]["parent_beta"][1])),
                        F(c["proper"]["parent_gamma"]), c["cusp_cont"], c["gstar"]) for c in cs]
                b1, b2 = MA_basis(H)
                N = 2 * R + 30
                n1g, n2g = np.meshgrid(np.arange(-N, N + 1), np.arange(-N, N + 1), indexing="ij")
                n1g = n1g.ravel(); n2g = n2g.ravel()
                okv = np.ones(n1g.shape, bool); gv = []
                for (Hi, bi, gi, cc, gs) in par:
                    # z(n) = z0 + M n, exactly affine in n; float prefilter on window and half-integrality
                    z0, g0 = contact(H, bS, Fr(0), Hi, bi, gi)
                    zA, _ = contact(H, (bS[0] + b1[0], bS[1] + b1[1]), Fr(0), Hi, bi, gi)
                    zB, _ = contact(H, (bS[0] + b2[0], bS[1] + b2[1]), Fr(0), Hi, bi, gi)
                    zx = float(z0[0]) + (float(zA[0]) - float(z0[0])) * n1g + (float(zB[0]) - float(z0[0])) * n2g
                    zy = float(z0[1]) + (float(zA[1]) - float(z0[1])) * n1g + (float(zB[1]) - float(z0[1])) * n2g
                    okv &= (np.abs(zx - cc[0]) <= R) & (np.abs(zy - cc[1]) <= R)
                    okv &= (np.abs(2 * zx - np.round(2 * zx)) < 1e-6) & (np.abs(2 * zy - np.round(2 * zy)) < 1e-6)
                adm = []
                for n1, n2 in zip(n1g[okv].tolist(), n2g[okv].tolist()):
                    bp = (bS[0] + n1 * b1[0] + n2 * b2[0], bS[1] + n1 * b1[1] + n2 * b2[1])
                    ok = True; gam = None
                    for (Hi, bi, gi, cc, gs) in par:
                        (zx_, zy_), gp0 = contact(H, bp, Fr(0), Hi, bi, gi)
                        if not half_int((zx_, zy_)) or abs(float(zx_) - cc[0]) > R or abs(float(zy_) - cc[1]) > R: ok = False; break
                        if rule == "R2":
                            gneed = gs - gp0
                            if gam is None: gam = gneed
                            elif gam != gneed: ok = False; break
                    if ok: adm.append(((n1, n2), gam))
                truth = [a for a in adm if a[0] == (0, 0) and (rule != "R2" or a[1] == gS)]
                kind = "contradicted" if not truth else ("pinned" if len(adm) == 1 else "ambiguous")
                stats[kind] += 1
                detail.append(dict(W=r["W"], gap=r["gap"], side=r["side"], G=r["G"], beta=r["beta"], gen=r["gen"], bend=r["bend"], kind=kind,
                                   n_adm=len(adm), adm=[[a[0][0], a[0][1]] for a in adm[:16]]))
            out["results"][f"{rule}_R{R}"] = dict(stats=dict(stats), detail=detail)
            print(rule, "R =", R, dict(stats), flush=True)
    json.dump(out, open(os.path.join(work, "twocusp_summary_full.json"), "w"))          # full, read by twocusp_step.py
    json.dump(compact(out), open(os.path.join(HERE, "data", "twocusp_summary.json"), "w"), separators=(",", ":"))


if __name__ == "__main__":
    main()
