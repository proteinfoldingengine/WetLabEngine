"""Exact R27 carrier checks. Run alongside the pinned one_phase.py."""
from sympy import Matrix, sqrt, I, Rational as R, diag, simplify, im, re, N, zeros
from contextlib import redirect_stdout
from io import StringIO
with redirect_stdout(StringIO()):
    from one_phase import G,T,z,h,j,gap,bound,a,b,r
s=sqrt(1-b*b)
distance=simplify(2*a*r*bound/s)
loss=simplify(a*b*r*gap**2/(4*(h*h+j*j)))
assert distance>R(16396,10**8) and loss>R(3468,10**12)
print('distance lower bound',N(distance,14),'determinant deficit lower bound',N(loss,14))
def record(X,Y):
    v=Matrix([1,X,Y])
    M=G.row_join(T*v).col_join((T*v).H.row_join(Matrix([[1]])))
    assert simplify(M.det())>0
    records=[]
    for k in (1,2):
        c=Matrix([M[0,k],(M[3,k]-b*M[0,k])/s])
        C=(c*c.H).applyfunc(simplify)
        records.append(C)
        assert simplify((C*Matrix([b,s]))[0]-M[0,k]*M[k,3])==0
    detsum=sum(M.extract(ids,ids).det() for ids in [(0,1,3),(0,2,3)])
    d=simplify(2*(1-r*r-a*a-b*b+2*r*a*b)-detsum)
    assert simplify(d-2*b*(2*a*r-((records[0]+records[1])*Matrix([b,s]))[0].as_real_imag()[0]))==0
    assert simplify(d)>loss
    return records,d
L,d1=record(1,z.conjugate())
Rr,d2=record(z,1)
assert simplify(d1-d2)==0
K,d3=record(z,z.conjugate())
assert simplify(d3-2*d1)==0
S=K[0]+K[1]
assert (S-S.conjugate()).applyfunc(simplify)==zeros(2)
assert all(im(C[0,1])!=0 for C in K)
print('sole-carrier deficit',N(d1,13),'equal-sum sign cancellation deficit',N(d3,13))
print('compressed sum exact conjugation match, constituents differ')
