import sympy as s
from itertools import product
I=s.I; q=s.Rational; rt=s.sqrt(2)
z=s.Matrix([1,0]); o=s.Matrix([0,1]); eye=s.eye(2)
k=s.kronecker_product
H=s.Matrix([[1,1],[1,-1]])/rt
X=s.Matrix([[0,1],[1,0]])
P=s.diag(1,I)
def clean(M): return M.applyfunc(s.simplify)
def equal(A,B): return clean(A-B)==s.zeros(*A.shape)
def ptrE(M): return clean(s.Matrix(2,2,lambda a,b:sum(M[2*a+e,2*b+e] for e in range(2))))
def block(U,V,p):
    B=s.sqrt(p)*U.col_join(s.zeros(4,2))+s.sqrt(1-p)*s.zeros(4,2).col_join(V)
    return clean(B*B.H/2)
def contrast2(V):
    D=ptrE(V[:,0]*V[:,0].H-V[:,1]*V[:,1].H)
    return s.simplify(s.trace(D*D)/2)
V=s.Matrix.hstack(k(z,z),k(o,o))
n=0
for (c,d),phase,p,G in product([(0,1),(q(3,5),q(4,5)),(q(4,5),q(3,5)),(1,0)],[1,I],[q(1,2),q(1,3)],[eye,X,H,P]):
    e=c*z+phase*d*o
    U=s.Matrix.hstack(k(z,z),k(o,e))
    R=block(U,V,p); Up=U*G; Vp=V*G
    assert equal(R,block(Up,Vp,p))
    assert equal(U.H*U,eye) and equal(Up.H*Up,eye)
    T=R[4:8,0:4]
    assert equal(T*Up,s.sqrt(p*(1-p))*Vp/2)
    for j in range(2):
        M=ptrE(Up[:,j]*Up[:,j].H)
        a,b=G[0,j],G[1,j]
        assert s.simplify(M.det()-abs(a*b)**2*d*d)==0
        if G==H: assert s.simplify(M.det()-q(1,4)*d*d)==0
    assert contrast2(Vp)==(0 if G==H else 1)
    n+=1
# Wrong rotation in only one context must change the full coherent evidence.
U=s.Matrix.hstack(k(z,z),k(o,z)); p=q(1,2)
R=block(U,V,p)
assert not equal(R,block(U,V*H,p))
assert equal(R,block(U*H,V*H,p))
# Classical diagonal comparison cannot separate the equal full marginals.
assert R.diagonal()==block(U*H,V*H,p).diagonal()
print(f'{n} exact fixtures; anchor determinant, full WAE, cross-block transport, recovery contrast: PASS')
print('one-context rotation rejecting control: PASS')
print('classical diagonal control: PASS')
print('parallel anchor: perfect vs blind; nonparallel anchor: mixed columns fail perfect-reference condition')
