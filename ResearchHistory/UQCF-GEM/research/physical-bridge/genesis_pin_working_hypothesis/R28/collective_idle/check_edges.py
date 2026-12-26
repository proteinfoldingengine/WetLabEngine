"""Integration check of the reviewer's three-edge observation."""
from mixed import *
# Rotate |0> to the +X eigenstate. The other three rays have X component -1/3.
V=(X+Z)/s(2)
eq(V.H*V,I)
phase=(-1+s(3)*sp.I)/2
p=[P(e)]+[P(sp.Matrix([1,s(2)*phase**a])/s(3)) for a in range(3)]
BX=reduce(channel(X),6)[1]
eq(reduce(channel(Y),6)[1],sp.zeros(6))
eq(reduce(channel(Z),6)[1],sp.zeros(6))
eq(BX,kron(sp.diag(1,u-1,-u),Z/2))
eq(sum(abs(t) for t in BX.diagonal()),2)
# By linearity only the X component contributes to differences in B.
for i,M in enumerate(p):
    eq(sp.trace(M),1)
    eq(sp.trace(X*V*M*V.H),1 if i==0 else -r(1,3))
eq((1+r(1,3))*2/4,r(2,3))
print('At sqrt(2)-1 the three base edges are zero. The three other distances are each 2/3.')
