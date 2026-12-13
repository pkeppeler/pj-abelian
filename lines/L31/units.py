"""L31: arithmetic of Q(tau) with PARI/GP (pip install cypari2). sigma = 2 tau is a root of x^3 - x^2 - 6x - 8.
Prints: field discriminant, class number, fundamental unit (bnfcertify makes the class group and units unconditional,
no GRH), and the prime-ideal factorisations of tau, lambda, mu, K = tau^2 + tau + 1 and h.
Consequence [proved, standard]: if lambda M is contained in M for a nonzero finitely generated Z-module M in Q(tau), then
lambda is an algebraic integer (determinant trick). lambda = p_c^2 q_7^-1 has a pole at q_7, so it is not, and neither
is 1/lambda (pole at p_c). So no lattice in Q(tau) is mapped into itself by lambda or 1/lambda. Any exact discrete
lambda-renormalisation must carry rounding data: the denominators 7 and the 2-adic part.
The smallest Pisot unit > 1 of the field is the fundamental unit, about 470.9."""
import cypari2
pari=cypari2.Pari()
pari('K=bnfinit(x^3 - x^2 - 6*x - 8,1)')
print('field disc', pari('K.disc'), ' class number', pari('K.no'), ' bnfcertify', pari('bnfcertify(K)'))
print('fundamental unit (in sigma = x):', pari('lift(K.fu[1])'), '=', pari('subst(lift(K.fu[1]),x,polroots(K.pol)[1])'),
      ' inverse', pari('lift(1/K.fu[1])'), '=', pari('subst(lift(1/K.fu[1]),x,real(polroots(K.pol)[1]))'))
print('  minpoly of the unit > 1:', pari('my(e=1/K.fu[1]); if(abs(subst(lift(e),x,real(polroots(K.pol)[1])))<1,e=K.fu[1]); minpoly(e)'),
      ' |conjugates|:', pari('my(e=1/K.fu[1]); if(abs(subst(lift(e),x,real(polroots(K.pol)[1])))<1,e=K.fu[1]); abs(polroots(minpoly(e)))'))
P=pari('idealprimedec(K,2)'); print('primes over 2 (generator second component):', pari('[P.gen[2]~ | P<-idealprimedec(K,2)]'))
for name,e in [('tau','x/2'),('lambda','(x/2)^2/((x/2)^2+x/2+1)'),('mu','1/((x/2)^2+x/2+1)'),
               ('tau^2+tau+1','(x/2)^2+x/2+1'),('h','((x/2)^2+x-1)/(2*((x/2)^2+1))')]:
    print(f'{name:12s} = prod p^e over [p, f, e, generator]:', pari(f'my(F=idealfactor(K,Mod({e},K.pol))); vector(#F~,i,[F[i,1].p, F[i,1].f, F[i,2], F[i,1].gen[2]~])'))
