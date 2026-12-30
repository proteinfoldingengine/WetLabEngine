"""Deterministic exact controls for ref251. No sampling or physical replay."""
import sympy as s
R=s.Rational
D=9
# Output order: record, pointer (z,x,u), old (z,x,u).
def ket(r,p,o):
    a=s.zeros(81,1); a[9*r+3*p+o]=1; return a
def bra(i):
    return s.eye(2)[i,:]
def Eij(i,j,n):
    m=s.zeros(n);m[i,j]=1;return m
def prod(A,B):
    return (A*B).applyfunc(s.simplify)
def equal(A,B):
    return (A-B).applyfunc(s.simplify)==s.zeros(*A.shape)
def scalar(x):
    return s.simplify(x)
N=0
def check(x):
    global N
    assert x
    N+=1
P=[Eij(i,i,3) for i in range(3)]
L=s.Matrix([[0,0,0],[0,R(1,2),-R(1,3)],[0,0,R(2,3)]])
F=L.H*L
E=s.kronecker_product(P[0],F)
Swap=s.Matrix([[0,1,0],[1,0,0],[0,0,1]])
S=s.kronecker_product(s.eye(9),Swap,s.eye(3))
# Explicit positive-mass fixture using inherited z-axis token, not an all-54 fit.
Vp=R(1,10)*ket(0,0,1)*bra(0)
Vm=R(1,2)*ket(1,0,1)*bra(0)
U=ket(2,2,1)*bra(0)+ket(2,2,2)*bra(1)
C=s.diag(s.sqrt(R(37,50)),1)
A=Vp+S*Vm+U*C
B=Vm+S*Vp+U*C
check(E.rank()==2)
check(S.H*S==s.eye(81))
check(Vp.H*Vm==s.zeros(2))
check(Vp.H*S*Vm==s.zeros(2))
check(U.H*Vp==s.zeros(2))
check(U.H*S*Vm==s.zeros(2))
check(U.H*U==s.eye(2))
check(C*C+Vp.H*Vp+Vm.H*Vm==s.eye(2))
check(A.H*A==s.eye(2))
check(B.H*B==s.eye(2))
check(B==S*A)
def blocks(W,r,p):
    return W[9*r+3*p:9*r+3*p+3,:]
# Equality of every record block of the record+old output, for every
# logical matrix unit. Thus equality for all record operators and arbitrary
# input, including reference systems by linear extension.
for r in range(9):
    for t in range(9):
        for i in range(2):
            for j in range(2):
                X=Eij(i,j,2)
                a=sum((blocks(A,r,p)*X*blocks(A,t,p).H for p in range(3)),s.zeros(3))
                b=sum((blocks(B,r,p)*X*blocks(B,t,p).H for p in range(3)),s.zeros(3))
                check(equal(a,b))
rho=s.eye(2)/2
def selected(W,v):
    K=sum((s.conjugate(v[r])*W[9*r:9*r+9,:] for r in range(9)),s.zeros(9,2))
    return prod(K*rho,K.H)
def mass(W,v,e=E):
    return scalar(s.trace(e*selected(W,v)))
def J(W,e=E):
    return scalar(s.trace(s.kronecker_product(s.eye(9),e)*W*rho*W.H))
def old(M):
    return sum((M[3*p:3*p+3,3*p:3*p+3] for p in range(3)),s.zeros(3))
def vaxis(i):
    return s.Matrix([(5 if j==i else -1)/(3*s.sqrt(3)) if j<3 else 0 for j in range(9)])
v=vaxis(0); vx=vaxis(1)
check(scalar(v.H.dot(v))==1)
check(mass(A,v)==mass(B,v)==R(1,864))
check(J(A)==R(1,800) and J(B)==R(1,32))
check(mass(A,vx)!=mass(B,vx))
check(equal(old(selected(A,v)),old(selected(B,v))))
check(scalar(s.trace(selected(A,v)-selected(B,v)))==0)
check(not equal(selected(A,v),selected(B,v)))
# Swapping the pointer while relabeling its selected effect preserves mass;
# compare with an invariant effect that cannot distinguish the two outputs.
inv=s.kronecker_product(s.eye(3),F)
swap9=s.kronecker_product(Swap,s.eye(3))
check(mass(A,v)==mass(B,v,swap9*E*swap9.H))
check(J(A)==J(B,swap9*E*swap9.H))
check(J(A,inv)==J(B,inv))
check(mass(A,vx,inv)==mass(B,vx,inv))
check(J(U)==0 and mass(U,v)==0)
# Positive control: pointer-resolved output can separate at another record ray.
check(scalar(s.trace(s.kronecker_product(P[0],s.eye(3))*selected(A,vx)))!=scalar(s.trace(s.kronecker_product(P[0],s.eye(3))*selected(B,vx))))
print("SymPy",s.__version__)
print("Exact normalized 81x2 isometries; matrix-unit marginal equality 324 blocks")
print("Matched z-axis E mass", mass(A,v),mass(B,v))
print("Unread J",J(A),J(B),"difference",J(B)-J(A))
print("x-axis rejecting control",mass(A,vx),mass(B,vx))
print("Invariant E total",J(A,inv),J(B,inv))
print("Silent E-kernel control",J(U))
print("PASS",N,"exact assertions")
