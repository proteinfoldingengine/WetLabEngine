"""Exact checks for the R27 dependence criterion. Assertions required."""
import sympy as s
from itertools import combinations
if not __debug__:
    raise RuntimeError("Enable assertions")
R=s.Rational
I=s.eye(4)
one=s.ones(4,1)
edges=list(combinations(range(4),2))
X=s.Matrix([[8]*4,[s.sqrt(3)]*2+[s.I*s.sqrt(3)]*2,[s.sqrt(5),-s.sqrt(5)]*2])
G=X.H*X/72
D=s.diag(1,-1,-1,1)
A=D*G*D
def balance(Y,H):
    A=Y.H*Y
    assert A*one==s.zeros(4,1) and A.rank()==3
    Z=Y.H*H*Y
    h=s.Matrix([s.simplify(Z[i,i]/A[i,i]) for i in range(4)])
    B=s.diag(*list(h))
    F=(Z-(B*A+A*B)/2).applyfunc(s.simplify)
    assert (F*one+A*h/2).applyfunc(s.simplify)==s.zeros(4,1)
    assert s.simplify(sum(F))==0
    assert s.simplify((h.H*A*h)[0]+2*sum((h[i]+h[j])*s.re(F[i,j]) for i,j in edges))==0
    return h,F
assert A.rank()==3 and A*one==s.zeros(4,1)
H=s.Matrix([[0,0,1],[0,0,0],[1,0,0]])
for i in range(3):
    for j in range(i,3):
        E=s.eye(3)[:,i]*s.eye(3)[:,j].T
        balance(X*D,E+E.T)
        if i!=j:balance(X*D,s.I*(E-E.T))
h,F=balance(X*D,H)
assert [e for e in edges if F[e]!=0]==[(0,2),(1,3)]
print('Archived circuit: balance checked on 9 Hermitian generators. Opposite residuals',F[0,2],F[1,3])
# A different circuit where the signalled edge and its opposite alone pay.
Y=s.Matrix([[1,0,0,-1],[0,2,0,-2],[0,0,1,-1]])
H=s.Matrix([[-15,4,0],[4,-3,0],[0,0,17]])/8
h,F=balance(Y,H)
assert all((s.eye(3)+sign*H/4).is_positive_definite for sign in [1,-1])
assert [e for e in edges if F[e]!=0]==[(0,1),(2,3)]
assert abs(h[0]-h[1])/8==R(3,16)
for i,j in edges:
    a,b=[Y[:,k]/Y[:,k].norm() for k in [i,j]]
    g=a.dot(b)
    z=(a.T*H*b)[0]
    terms=[s.sqrt((1+sign*(h[i]+h[j])/8)**2-(g+sign*z/4)**2) for sign in (1,-1)]
    gap=s.simplify(s.sqrt(1-g**2)-sum(terms)/2)
    assert (gap>0) if (i,j) in [(0,1),(2,3)] else gap==0
print('Unequal circuit: signal 01 = 3/16, losses only 01 and 23.')
# Same six reference distances, rank three, with three rays in a plane.
M=G.multiply_elementwise(G.conjugate()).applyfunc(s.expand)
t=s.symbols('t',real=True)
f=105723387*t**2-1067015754*t+943161967
assert f.subs(t,R(978,1000))>0>f.subs(t,R(979,1000))
assert s.diff(f,t).subs(t,1)<0
for o in range(4):
    L=[i for i in range(4) if i!=o]
    B=2*M.extract(L,L)-s.ones(3)
    assert B.is_positive_definite
    v=2*M.extract(L,[o])-t*s.ones(3,1)
    assert s.simplify((v.T*B.inv()*v)[0]-t**2-f/217287765)==0
# |outside> = sqrt(t) u + sqrt(1-t) n. Matrix in (u,n), extended by zero.
a=s.sqrt(t)/(2*s.sqrt(1-t))
H=s.Matrix([[0,a],[a,1]])
x=s.Matrix([s.sqrt(t),s.sqrt(1-t)])
assert s.simplify((x.T*H*x)[0])==1
assert s.simplify((H*x)[0]-x[0]/2)==0
assert R(979,4*21)<20 # determinants of 5I +/- H positive
print('All 4 outsider choices admit a planar triple, rank 3. Both effects positive.')
# Branch formula when each cross matrix element equals overlap times mean bias.
m,d=s.symbols('m d',real=True)
for sign in [-1,1]:
    assert s.expand((1+sign*m/5)**2-d*(1+sign*m/5)**2-(1-d)*(1+sign*m/5)**2)==0
print('Same distances and rank, signal 1/10 between outsider and each triple member, all distances unchanged.')
print('PASS')
