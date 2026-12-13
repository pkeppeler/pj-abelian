"""L31: exact minimal polynomials of the scaling constants (sympy, exact resultants + factorisation over Q).
tau = real root of 2t^3 - t^2 - 3t - 2, K = tau^2 + tau + 1, lambda = tau^2/K, mu = 1/K.
Prints each minimal polynomial (primitive integer coefficients), its leading coefficient, and the moduli of all roots.
A number is an algebraic integer iff its primitive minimal polynomial is monic; a beta-numeration with base beta has a
finite-automaton normalisation only if beta is a Pisot number, which requires beta to be an algebraic integer."""
import sympy as sp
t,x=sp.symbols('t x')
p=2*t**3-t**2-3*t-2
assert sp.Poly(p,t).is_irreducible
t0=sp.nsolve(p,t,1.7,prec=50)
K=t**2+t+1
for name,expr in [('tau',t),('2tau',2*t),('lambda',t**2/K),('1/lambda',K/t**2),('mu',1/K),('1/mu',K),
                  ('lambda/mu = tau^2',t**2),('h',(t**2+2*t-1)/(2*(t**2+1)))]:
    num,den=sp.fraction(sp.together(expr))
    r=sp.resultant(p,x*den-num,t)
    val=sp.N(expr.subs(t,t0),40)
    for fac,_ in sp.factor_list(r)[1]:
        P=sp.Poly(fac,x)
        if P.degree()<1: continue
        if abs(P.eval(val))<sp.Float('1e-30'):
            P=P.primitive()[1]
            if P.LC()<0: P=-P
            rts=[abs(complex(z)) for z in P.nroots(n=30)]
            print(f'{name:18s} = {float(val):.12f}  minpoly {P.as_expr()}  LC={P.LC()}  '
                  f'{"algebraic integer" if P.LC()==1 else "NOT an algebraic integer"}  |roots| = {sorted(round(z,6) for z in rts)}')
