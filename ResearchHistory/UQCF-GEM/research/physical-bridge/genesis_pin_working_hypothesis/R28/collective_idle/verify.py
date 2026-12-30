"""Exact witnesses for the collective compatibility result. Python 3 + SymPy."""
import sympy as sp
from itertools import combinations
if not __debug__:
    raise RuntimeError("Enable assertions")
r=sp.Rational
sqrt=sp.sqrt
I=sp.eye(2)
X=sp.Matrix([[0,1],[1,0]])
Y=sp.Matrix([[0,-sp.I],[sp.I,0]])
Z=sp.diag(1,-1)
def clean(A): return A.applyfunc(lambda x:sp.expand(x))
def eq(x,y):
    d=x-y
    if isinstance(d,sp.MatrixBase): assert clean(d)==sp.zeros(*d.shape),d
    else: assert sp.simplify(d)==0,d
def tr(A): return sp.simplify(sp.trace(A))
def ket(n,j):return sp.eye(n)[:,j]
def proj(v):return v*v.H
def product(*ms):return sp.kronecker_product(*ms)
def reduce(R,a,b):
    A=sp.Matrix(a,a,lambda i,j:sum(R[b*i+k,b*j+k] for k in range(b)))
    B=sum((R[i*b:i*b+b,i*b:i*b+b] for i in range(a)),sp.zeros(b))
    return clean(A),clean(B)
def outputs(V,M):
    return reduce(V*M*V.H,2,V.rows//2)
def qubit_D(R,S):
    H=clean(R-S)
    eq(tr(H),0)
    return sp.simplify(sqrt(-H.det()))
def iso(f0,f1):
    V=sp.Matrix([[sqrt(f0),0],[0,sqrt(f1)],[0,sqrt(1-f1)],[sqrt(1-f0),0]])
    eq(V.H*V,I)
    W=sp.Matrix([[sqrt(1-f0),0],[0,sqrt(1-f1)],[0,-sqrt(f1)],[-sqrt(f0),0]])
    U=sp.Matrix.hstack(V[:,0],W[:,0],V[:,1],W[:,1])
    eq(U.H*U,sp.eye(4))
    eq(U*product(I,ket(2,0)),V)
    return V
# Regular tetrahedron rotated so its first input is |0>.
e0,e1=(ket(2,j) for j in range(2))
phase=(-1+sp.I*sqrt(3))/2
rays=[e0]+[sp.Matrix([1,sqrt(2)*phase**j])/sqrt(3) for j in range(3)]
T=[clean(proj(v)) for v in rays]
eq(sum(T,sp.zeros(2)),2*I)
for j,P in enumerate(T):
    eq(P**2,P);eq(tr(P),1)
    for k,Q in enumerate(T):eq(tr(P*Q),1 if j==k else r(1,3))
tested=0
for n in range(1,4):
    for sub in combinations(range(4),n):
        q=T[next(j for j in range(4) if j not in sub)]
        for j in sub:eq(tr(q*T[j]),r(1,3))
        tested+=1
assert tested==14
# Each triple averages to (2I-P_missing)/3 whose least eigenvalue is 1/3.
for P in T:
    eq(((2*I-P)/3-r(1,3)*I).det(),0)
    eq(tr((2*I-P)/3),1)
print('Tetrahedron: 14 proper nonempty subsets pass idle. Triple optimum 1/3, full optimum 1/2.')
# Sharp value for every comparison separately, at 3 levels, including no positive bound at 1/2.
for c in (r(1,3),r(5,12),r(1,2)):
    V=iso(c,c)
    for P in T:
        A,B=outputs(V,P)
        eq(A[0,0],c)
    # For this V, the complement is c*rho+(1-c)*X*rho*X.
    for M in [I,X,Y,Z]:
        eq(outputs(V,M)[1],c*M+(1-c)*X*M*X)
    A0,B0=outputs(V,T[0]); A1,B1=outputs(V,proj(e1))
    eq(qubit_D(B0,B1),1-2*c)
    for i,j in combinations(range(4),2):
        H=T[i]-T[j]
        # Use an axis perpendicular to H to obtain the equality case for that pair.
        axis=clean((T[i]+T[j]-I)*sqrt(3))
        eq(axis**2,I);eq(axis*H*axis,-H)
        Vpair=sp.Matrix.vstack(sqrt(c)*I,sqrt(1-c)*axis)
        eq(Vpair.H*Vpair,I)
        for P in T:eq(outputs(Vpair,P)[0][0,0],c)
        eq(outputs(Vpair,H)[1],(2*c-1)*H)
        eq(qubit_D(outputs(Vpair,T[i])[1],outputs(Vpair,T[j])[1]),(1-2*c)*sqrt(r(2,3)))
    print('c =',c,'minimum ratio',1-2*c,'all six edges attained separately. Fixed V checks pass.')
# Noncentered exact control with b=1/4, c=1/8. A single non-pure input suffices for b.
M=sp.diag(r(1,4),r(3,4))
V=iso(r(1,2),0)
eq(outputs(V,M)[0][0,0],r(1,8))
eq(qubit_D(outputs(V,T[0])[1],outputs(V,proj(e1))[1]),r(1,2))
print('Noncentered case: b=1/4 c=1/8, sharp ratio 1/2.')
# General identities for reduced Gram blocks.
f,k,u,v=sp.symbols('f k u v',real=True)
F=sp.Matrix([[f,u+sp.I*v],[u-sp.I*v,k]])
sq=lambda M:tr(Z*M)**2+4*M.det()
eq(sq(F),(f+k)**2-4*(u*u+v*v))
eq(sq(I-F)-sq(F),4*(1-tr(F)))
print('Complex Gram trace-norm identities pass.')
# A source-only rotation can change a state while leaving the entire complement unchanged.
rotation=product(X,e0)
for P in T:
    A,B=outputs(rotation,P)
    eq(A,X*P*X);eq(B,proj(e0))
assert X*T[0]*X!=T[0]
# An enlarged source with an unused third level makes every test vanish at idle.
embed=sp.Matrix([[1,0],[0,1],[0,0]])
for P in T:eq(tr(proj(ket(3,2))*embed*P*embed.H),0)
print('Local-unitary and unused-level controls pass.')
# A mixed receiver blank can hide the binary pair, even with a globally reversible unitary.
def joint(i,j):return ket(6,3*i+j)
a=joint(0,0); b=(4*joint(1,1)+3*joint(0,2))/5
c=joint(1,0); d=joint(1,2)
U=sp.Matrix.hstack((a+b)/sqrt(2),(c-d)/sqrt(2),joint(0,1),
                   (a-b)/sqrt(2),(c+d)/sqrt(2),(3*joint(1,1)-4*joint(0,2))/5)
eq(U.H*U,sp.eye(6))
blank=sp.diag(r(5,8),r(3,8),0)
# A uniformly mixed flag in the receiver controls input sign Z. Factor order A,B,flag.
Uf=product(U,proj(e0))+product(U*product(Z,sp.eye(3)),proj(e1))
eq(Uf.H*Uf,sp.eye(12))
def mixed(M):return reduce(Uf*product(M,blank,I/2)*Uf.H,2,6)
for P in T+[proj(e1)]:eq(mixed(P)[0],sp.diag(r(17,40),r(23,40)))
for P in (proj(e0),proj(e1)):
    eq(mixed(P)[1],product(sp.diag(r(1,2),r(1,5),r(3,10)),I/2))
eq(mixed(X)[0],sp.zeros(2));eq(mixed(Y)[0],sp.zeros(2));eq(mixed(Z)[0],sp.zeros(2))
print('Mixed blank: joint unitary, all four source overlaps 17/40, binary receiver distance 0.')
print('All exact checks passed.')
