"""[cert, PARI] Arithmetic of Q(tau) = Q(2 tau), 2 tau = real root of x^3 - x^2 - 6x - 8 (needs cypari2).
Prints field discriminant, index of Z[2tau], class number, fundamental unit and its real embedding."""
import cypari2
pari = cypari2.Pari()
f = 'x^3 - x^2 - 6*x - 8'
b = pari('bnfinit(%s, 1)' % f)
print('poly disc', pari('poldisc(%s)' % f), ' field disc', pari('nfdisc(%s)' % f), ' integral basis', pari('nfbasis(%s)' % f))
print('class number', pari('bnfinit(%s,1).no' % f), ' unit rank', len(b.bnf_get_fu()) if hasattr(b, 'bnf_get_fu') else 1)
fu = pari('lift(bnfinit(%s,1).fu[1])' % f)
r = pari('real(polroots(%s)[1])' % f)
v = pari('subst(%s, x, %s)' % (fu, r))
print('fundamental unit u =', fu, ' real embedding', v, ' eps = max(|u|,1/|u|) =', pari('max(abs(%s), 1/abs(%s))' % (v, v)))
print('bnfcertify (unconditional, GRH-free):', pari('bnfcertify(bnfinit(%s,1))' % f))
