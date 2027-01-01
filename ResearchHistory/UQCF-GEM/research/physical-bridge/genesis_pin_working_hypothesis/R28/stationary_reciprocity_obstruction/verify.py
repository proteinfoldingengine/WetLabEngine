from fractions import Fraction as F
from itertools import product, permutations, combinations
from sympy import Matrix, Rational as R, I, eye, diag, zeros, expand, kronecker_product as K

def n2(M):
    return expand((M.H*M).trace())
def f(r,A,B):
    return n2(r*A-B*r)
def pair(x,y,a,b):
    return (x*a-y*b)**2+(y*a-x*b)**2

counts=dict(spectra=0,least_squares=0,phase=0,relabel=0,matrix=0,inverse=0,controls=0)
for w in product(range(5),repeat=3):
    if not sum(w): continue
    l=[F(x,sum(w)) for x in w]; counts['spectra']+=1
    for i,j in combinations(range(3),2):
        x,y=l[i],l[j]; s=x*x+y*y
        c=2*x*y/s if s else F(1)
        for a,b in product(range(-3,4),repeat=2):
            floor=(x*x-y*y)**2*a*a/s if s else 0
            assert pair(x,y,a,b)==floor+s*(b-c*a)**2
            counts['least_squares']+=1
        for ar,ai in product(range(-2,3),repeat=2):
            for br,bi in [(ar,ai),(-ar,-ai),(-ai,ar),(ai,-ar)]:
                lhs=pair(x,y,ar,br)+pair(x,y,ai,bi)
                rhs=2*(x-y)**2*(ar*ar+ai*ai)+2*x*y*((br-ar)**2+(bi-ai)**2)
                assert lhs==rhs; counts['phase']+=1
        assert pair(x,y,2,3)==pair(y,x,2,3); counts['relabel']+=1
A=Matrix([[2,1+I,2-I],[1-I,-1,3*I],[2+I,-3*I,0]])
C=Matrix([[1,2-I,I],[2+I,3,1],[-I,1,-2]])
for l in [[R(1,2),R(1,3),R(1,6)],[R(1,2),R(1,2),R(0)],[R(0),R(0),R(1)],[R(1,3)]*3]:
    r=diag(*l); G=Matrix(3,3,lambda i,j:2*l[i]*l[j]/(l[i]**2+l[j]**2) if l[i]**2+l[j]**2 else 1); B=G.multiply_elementwise(A)
    for d in [-1,0,1]:
        D=B+d*C; assert expand(f(r,A,D)-f(r,A,B)-n2((D-B)*r))==0; counts['matrix']+=1
    for p in permutations(range(3)):
        P=eye(3)[:,list(p)]; assert f(P*r*P.T,P*A*P.T,P*B*P.T)==f(r,A,B); counts['relabel']+=1
    for k in range(1,4):
        for idx in combinations(range(3),k):
            assert G.extract(idx,idx).det()>=0; counts['controls']+=1
    U=diag(1,I,-1)
    if l[0]==l[1]: U=Matrix([[R(3,5),R(4,5),0],[-R(4,5),R(3,5),0],[0,0,1]])
    D=U*A*U.H; assert U*r*U.H==r
    assert expand(f(r,A,D)-f(r,A,A)-(r*(D-A)*r*(D-A)).trace())==0; counts['matrix']+=1
    for i,j in product(range(3),repeat=2):
        M=zeros(3); M[i,j]=1; assert U.H*(U*M*U.H)*U==M; counts['inverse']+=1
    if all(l):
        E=r*A*r.inv(); assert E*r==r*A; assert (E==E.H)==(r*A==A*r); counts['controls']+=1
X=Matrix([[0,1],[1,0]]); Z=diag(1,-1); e=eye(2); P=K(X,X,X); Q=K(Z,X,Z); A8=K(Z,e,e)
a,b=R(1,3),R(1,5); r=(eye(8)+a*P+b*Q)/8; B8=zeros(8)
for q in [-1,1]:
    lp=(1+a+b*q)/8; lm=(1-a+b*q)/8
    B8+=2*lp*lm/(lp**2+lm**2)*A8*(eye(8)+q*Q)/2
assert f(r,A8,A8)==a*a/2
assert f(r,A8,B8)<f(r,A8,A8)
assert f(r,A8,B8)==sum(2*((1+a+b*q)**2-(1-a+b*q)**2)**2/(64*((1+a+b*q)**2+(1-a+b*q)**2)) for q in [-1,1]); counts['controls']+=3
print('; '.join(f'{k}={v}' for k,v in counts.items()))
print('three-qubit identity residual=',f(r,A8,A8),'Hermitian floor=',f(r,A8,B8))
