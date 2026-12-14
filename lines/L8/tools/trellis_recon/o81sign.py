import sys; sys.path.insert(0, sys.argv[1])
from annals_96sym import v, a, pl, vadd, vneg, vscale, HALF, I, gq
from annals_strings_sym import endpoints
rot = {1: (2, 3), 2: (3, 1), 3: (1, 2)}
for i in (1,2,3):
    j,k = rot[i]
    Rm, Rp = endpoints("T0", i); Tm = (pl["T%d-"%i][1], pl["T%d-"%i][2])
    d1 = vadd(Rp[0], vneg(Tm[0])); d2 = vadd(Tm[0], vneg(Rm[0]))
    s1 = d1[1] if False else None
    print(i, "R+-T- == +v_ki:", d1==v[(k,i)], " == -v_ki:", d1==vneg(v[(k,i)]),
          " == i*v_ik (Trellis):", d1==vscale(I, v[(i,k)]),
          "| T- - R- == v_ji (Trellis):", d2==v[(j,i)],
          "| slope R+-T- == i? a:", vadd(Rp[1],vneg(Tm[1]))==vscale(gq(0,-1), a[(i,k)]) )
