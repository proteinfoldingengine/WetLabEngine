"""Mixed auxiliary witnesses. Python 3 + SymPy. No other dependencies."""
import sympy as sp
if not __debug__:
    raise RuntimeError('Enable assertions')
s, r, kron = sp.sqrt, sp.Rational, sp.kronecker_product
def eq(A,B):
    M=A-B
    if isinstance(M,sp.MatrixBase):
        assert all(sp.simplify(x)==0 for x in M),M
    else:
        assert sp.simplify(M)==0,M
def ket(n,i): return sp.eye(n)[:,i]
def P(v):return v*v.H
def reduce(R,n):
    A=sp.Matrix(2,2,lambda i,j:sp.trace(R[n*i:n*i+n,n*j:n*j+n]))
    return A,R[:n,:n]+R[n:,n:]
u=s(2)-1
v=s(1-u**2)
eq((1+u*u)/(2*(1+u)),u)
eq(1/u,1+s(2))
I=sp.eye(2)
Z=sp.diag(1,-1)
X=sp.Matrix([[0,1],[1,0]])
Y=sp.I*X*Z
e,f=ket(2,0),ket(2,1)
a,b,g,d,h,j=[ket(6,i) for i in range(6)]
l=v*h+u*g
U=sp.Matrix.hstack((a+l)/s(2),(d-j)/s(2),b,(a-l)/s(2),(d+j)/s(2),u*h-v*g)
eq(U.H*U,sp.eye(6))
flag=kron(U,P(e))+kron(U*kron(Z,sp.eye(3)),P(f))
eq(flag.H*flag,sp.eye(12))
blank=kron(sp.diag(1,u,0)/(1+u),I/2)
def channel(M): return flag*kron(M,blank)*flag.H
out0,out1=channel(P(e)),channel(P(f))
eq(out0*out1,sp.zeros(12))
for M in [P(e),P(f),X,Y]:
    A,B=reduce(channel(M),6)
    eq(A,sp.trace(M)*sp.diag(u,1-u))
    if M in [P(e),P(f)]:
        eq(B,kron(sp.diag(r(1,2),(1-u)/2,u/2),I/2))
print('Boundary: exact unitary, orthogonal joint outputs, constant retained qubit and identical binary records at sqrt(2)-1.')
# Second receiver sector transfers the input.
T=kron(X,I)*sp.eye(4).extract([0,2,1,3],range(4))
eq(T.H*T,sp.eye(4))
for M in [P(e),P(f),X,Y]:eq(T*kron(M,P(e))*T.H,kron(P(f),M))
L=sp.eye(8)[:,:6]
R=sp.eye(8)[:,6:]
K,N=kron(I,L),kron(I,R)
D=K*flag*K.H+N*T*N.H
eq(D.H*D,sp.eye(16))
for c in [0,r(1,3),u]:
    w=sp.simplify(c/u)
    assert 0<=w<=1
    beta=sp.diag(w*blank,(1-w)*P(e))
    eq(sp.trace(beta),1)
    rec=[]
    for M in [P(e),P(f),X,Y]:
        A,B=reduce(D*kron(M,beta)*D.H,8)
        eq(A,sp.trace(M)*sp.diag(c,1-c))
        rec.append(B)
    eq(rec[0]-rec[1],sp.diag(sp.zeros(6),(1-w)*Z))
    print('c =',c,'binary distance =',sp.simplify(1-w))
x,z=sp.symbols('x z',real=True,nonnegative=True)
eq(2*x*x-(z+s(x*x-z*z))**2,(z-s(x*x-z*z))**2)
eq(1-(1+s(2))/3,(2-s(2))/3)
print('Exact mixed-auxiliary checks passed.')
