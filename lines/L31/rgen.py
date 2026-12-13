"""L31: generate candidate versions of a piece from the exact local laws (RECURSION.md sec. 2.7), for L29's
"R-generated versions" mode. Convention = L29's (lines/L29/data/README.md):
    U = a X^2/2 + c X Y + b Y^2/2 + beta.(X,Y) + gamma + p,   A = (a, b, c) = (U_XX, U_YY, U_XY),  p periodic, mean 0.
Envelope:  E = a X^2/2 + c X Y + b Y^2/2 + beta.(X,Y) + gamma + o,  o = envelope offset of the piece's Hessian family
           (o = 0 for exact quadratics; o = min p for the Ford-type families; o = min p + a family constant otherwise,
            e.g. +1/24 for trace 1/12: see w600_contacts.py section R2-fam, measured at W = 600 and 4800).
Laws:  (R2') two touching versions have zero saddle of E_i - E_j (value of E_i - E_j at its critical point = 0);
       (R1') a version touching the side wall X = 0 has min over Y of E(0, Y) = -1/8; touching the top wall Y = 0,
             min over X of E(X, 0) = -1/8 (U* = 0 on row 0 and column 0).
generate_versions(child_A, parents, child_o=0, walls=()) solves for (beta_x, beta_y, gamma) from exactly three conditions
(len(parents) + len(walls) == 3) and returns all rational solutions, with gamma in L29's convention (envelope constant
minus child_o). The system is two quadratic equations after eliminating gamma, so up to 4 solutions. The realised one is
picked by a geometric rule (wall contact between the parents' wall contacts, parent contacts inside the domain) plus
integrality; see branch_rule() and RECURSION.md 2.7. Cost: about 1 s per call (sympy, exact).
Self-test: python3 lines/L31/rgen.py [path to w600_pieces.json] reproduces L29's record #11 at W = 600."""
import sympy as sp
from fractions import Fraction
_x,_y=sp.symbols('x y'); _b1,_b2,_g=sp.symbols('b1 b2 g')
R=lambda t: sp.Rational(str(t))
def _env(A,beta,gamma,o):
    a,b,c=map(R,A); bx,by=map(R,beta)
    return a*_x**2/2+c*_x*_y+b*_y**2/2+bx*_x+by*_y+R(gamma)+R(o)
def _saddle(E1,E2):
    D=sp.expand(E1-E2); s=sp.solve([sp.diff(D,_x),sp.diff(D,_y)],[_x,_y],dict=True)
    if not s: raise ValueError('singular Hessian difference: no saddle contact')
    return sp.expand(D.subs(s[0])), (s[0][_x],s[0][_y])
def _wall(E,which):
    if which=='side':
        e=sp.expand(E.subs(_x,0)); t=sp.solve(sp.diff(e,_y),_y)[0]
    elif which=='top':
        e=sp.expand(E.subs(_y,0)); t=sp.solve(sp.diff(e,_x),_x)[0]
    else: raise ValueError(which)
    return sp.expand(e.subs(_y if which=='side' else _x,t)+sp.Rational(1,8)), t
def generate_versions(child_A, parents, child_o=0, walls=()):
    """child_A: (a, b, c) of the new piece (strings, ints or Fractions).
    parents: list of dicts {'A': (a,b,c), 'beta': (bx,by), 'gamma': g, 'o': offset} (L29 record fields plus 'o').
    child_o: envelope offset of the new piece's family. walls: subset of ('side', 'top').
    Returns a list of dicts {'beta': (Fraction, Fraction), 'gamma': Fraction, 'wall_contact': {...}, 'parent_contacts': [...]},
    one per rational solution."""
    assert len(parents)+len(walls)==3, 'need exactly three conditions'
    a,b,c=map(R,child_A)
    E=a*_x**2/2+c*_x*_y+b*_y**2/2+_b1*_x+_b2*_y+_g
    Ps=[_env(p['A'],p['beta'],p['gamma'],p.get('o',0)) for p in parents]
    eqs=[_saddle(E,P)[0] for P in Ps]+[_wall(E,w)[0] for w in walls]
    out=[]
    for s in sp.solve(eqs,[_b1,_b2,_g],dict=True):
        if not all(v.is_rational for v in s.values()): continue
        Es=E.subs(s)
        out.append({'beta':(Fraction(str(s[_b1])),Fraction(str(s[_b2]))),'gamma':Fraction(str(s[_g]))-Fraction(str(child_o)),
                    'wall_contact':{w:Fraction(str(_wall(Es,w)[1])) for w in walls},
                    'parent_contacts':[tuple(Fraction(str(t)) for t in _saddle(Es,P)[1]) for P in Ps]})
    return out
def branch_rule(cands, parents, walls=('side',), max_den=(2,4)):
    """Geometric branch rule of RECURSION.md 2.7 (tested at W = 600 and 1000 for side-wall Q(1/2) pieces): keep the
    candidates whose wall contact lies strictly between the parents' wall contacts, whose parent contacts have positive
    coordinates (inside the quarter), and whose beta denominators are at most max_den."""
    keep=[]
    for cnd in cands:
        ok=all(t[0]>0 and t[1]>0 for t in cnd['parent_contacts'])
        for w in walls:
            pw=[Fraction(str(_wall(_env(p['A'],p['beta'],p['gamma'],p.get('o',0)),w)[1])) for p in parents]
            ok&= min(pw)<cnd['wall_contact'][w]<max(pw)
        ok&= cnd['beta'][0].denominator<=max_den[0] and cnd['beta'][1].denominator<=max_den[1]
        if ok: keep.append(cnd)
    return keep
if __name__=='__main__':
    import json, sys, os
    path=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'../L29/data/w600_pieces.json')
    P=json.load(open(path))['pieces']
    rec=lambda i: {'A':P[i]['A'],'beta':P[i]['beta'],'gamma':P[i]['gamma'],'o':min(Fraction(v) for v in P[i]['p'].values())}
    parents=[rec(0),rec(3)]
    cands=generate_versions(('2','1/4','-1/2'),parents,child_o=Fraction(-3,16),walls=('side',))
    for cnd in cands: print('candidate beta',tuple(map(str,cnd['beta'])),'gamma',cnd['gamma'],'wall contact',cnd['wall_contact'])
    pick=branch_rule(cands,parents)
    print('branch rule keeps:',[(tuple(map(str,k['beta'])),str(k['gamma'])) for k in pick],
          '| L29 record #11:',P[11]['beta'],P[11]['gamma'])
