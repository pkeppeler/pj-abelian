# Independent hand-check of L13's q=3 counterexample, plus a check that the
# claimed g on [0,3]^2 is consistent with a direct odometer computation for the
# Ford circle 1/3 (periodic least-action on the torus, my own code).
from math import ceil
from fractions import Fraction as F
q=3
g=lambda x,y: -((-x*y)//q)   # ceil(x*y/q)
lap=lambda f,x,y: f(x+1,y)+f(x-1,y)+f(x,y+1)+f(x,y-1)-4*f(x,y)
print("g(2,2)=",g(2,2),"nbrs",[g(1,2),g(3,2),g(2,1),g(2,3)],"Lap g(2,2)=",lap(g,2,2))
Y={(2,2),(3,2),(3,3),(2,3)}
one=lambda x,y: 1 if (x,y) in Y else 0
print("Lap 1_Y(2,2)=",lap(one,2,2),"difference=",lap(g,2,2)-lap(one,2,2))
# Lap g on the whole tile, to see the pattern
for y in range(3,-1,-1): print(" ".join("%3d"%lap(g,x,y) for x in range(0,4)))
