"""Exact controls. Python 3.10+, assertions enabled. Matrix order is system then auxiliary."""
from fractions import Fraction as F
from itertools import product
assert __debug__
h=F(1,2)
z=((1,0),(0,0))
plus=((h,h),(h,h))
mix=((h,0),(0,h))
def reduced(rho,copy):
    joint=[[0]*4 for _ in range(4)]
    for i,j in product(range(2),repeat=2):
        joint[(2+copy)*i][(2+copy)*j]=rho[i][j]
    def trace(at):
        return tuple(tuple(sum(joint[at(i,k)][at(j,k)] for k in range(2)) for j in range(2)) for i in range(2))
    return trace(lambda i,k:2*i+k),trace(lambda i,k:2*k+i)
for r in [z,plus,mix]:assert reduced(r,0)==(r,z)
for r in [z,mix]:assert reduced(r,1)==(r,r)
assert reduced(plus,1)==(mix,mix)
# A noncommuting pure pair cannot have perfectly distinct classical names. The projective
# measurement on the positive eigenspace of z-minus-plus attains the TV bound.
# Check characteristic polynomial t^2 - 1/2 by squaring the matrix.
D=[[z[i][j]-plus[i][j] for j in range(2)] for i in range(2)]
for i,j in product(range(2),repeat=2):
    assert sum(D[i][k]*D[k][j] for k in range(2))==h*(i==j)
print('Identity, copy, disturbance and squared trace distance 1/2 verified.')
