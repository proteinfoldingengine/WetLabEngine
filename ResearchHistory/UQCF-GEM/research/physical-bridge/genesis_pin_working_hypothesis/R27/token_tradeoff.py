"""Exact constants, fixed-writer marginal map, and removal control."""
import sys
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
from sympy import (I, Matrix, Rational as R, diag, eye, simplify, sqrt, zeros,
                   expand, N, trace)
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'R25'))
from four_arm import make_writer, check
with redirect_stdout(StringIO()):
    from one_phase import a,b,r,h,j,gap
u,v,w=R(8,9),R(1,24),R(5,72)
c,s=23/sqrt(530),1/sqrt(530)
check('phase',a*(c+I*s),u+w+I*v)
B0=simplify((a-b)**2/(4*w))
A0=simplify((b*b+r*r-2*b*r*c)/(2*v))
K=b*r*s/v
dB=simplify(a*b/(4*w)*(gap/(2*h))**2)
dA=simplify(K*gap/(2*j))
assert dB>R(1505,10**10) and dA>R(554,10**7)
print('B0 A0 dB dA',*[N(x,14) for x in (B0,A0,dB,dA)])
V,S,A,B=make_writer()
F=[M*V/sqrt(p) for M,p in zip((S,A,B),(u,v,w))]
for i,X in enumerate(F):
    for k,Y in enumerate(F):
        check('Gram',X.H*Y,int(i==k)*eye(3))
        check('pointer',sum((X[m:m+3,:]*Y[m:m+3,:].H for m in range(0,27,3)),zeros(3)),int(i==k)*eye(3))
        token=X.reshape(9,9)*Y.reshape(9,9).H/3
        check('token',token,int(i==k)*(S,A,B)[i][::3,::3]/(1,3,5)[i])
# Endpoints with either angle zero are realized at rank three by continuity.
# At (0,-t) and (t,0), q<1. When the nonzero angle reaches pi
# the corresponding principal triple is indefinite, hence q>1.
from one_phase import G,T,z
for X,Y,ok in [(1,z.conjugate(),True),(z,1,True),(1,-1,False),(-1,1,False)]:
    v3=T*Matrix([1,X,Y])
    assert bool(simplify((v3.H*G.inv()*v3)[0]-1)<0)==ok
# Remove only the 23 constraint. Fix both local populations at their targets.
L=(a+b)/2
M=u*(1-A0-B0)
J=v*A0
cosine=simplify((L*L+J-M)/(2*L*sqrt(J)))
assert -1<cosine<1
# Choose sqrt(v)*d_A=sqrt(J)*exp(i theta), sqrt(u)*d_S=L-sqrt(v)*d_A,
# sqrt(w)*d_B=i*(b-a)/2. First two inner products are b and a.
check('scalar square',L**2+J-2*L*sqrt(J)*cosine,M)
check('norm',M/u+J/v+(b-a)**2/(4*w),1)
check('03',L+(b-a)/2,b)
check('13',L-(b-a)/2,a)
print('removal cosine',N(cosine,13),'fixed-writer block checks passed')
