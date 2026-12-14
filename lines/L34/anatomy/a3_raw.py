from lib import *
d = np.load('base.npz'); Ws, s, t, phi, psi, err, yd, pd, c, b, R, MY = [d[k] for k in 'Ws s t phi psi err yd pd c b R MY'.split()]
sig = b + c - (yd > 0) - (pd > 0)
L = Ws + 1
import sys
lo, hi = int(sys.argv[1]), int(sys.argv[2])
print('W par c  b   yd   pd   sig  sig-(h+b)L  phi   psi    s     t    err dR(2) ')
for i in range(lo - 200, hi - 200 + 1):
    print(f'{Ws[i]} {Ws[i]%2} {c[i]} {b[i]} {yd[i]:4d} {pd[i]:4d} {sig[i]} {sig[i]-(h+beta)*L[i]:+.3f} {phi[i]:.3f} {psi[i]:.3f} {s[i]:+.3f} {t[i]:+.3f} {err[i]:+d} {R[i]-R[i-2]} {R[i]-2*R[i-2]+R[i-4]} yd-step {yd[i]-yd[i-2]} pd-step {pd[i]-pd[i-2]}')
