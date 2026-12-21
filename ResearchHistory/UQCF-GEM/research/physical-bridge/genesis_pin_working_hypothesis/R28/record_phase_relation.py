"""Exact source-specific invariant comparison of PR365 complementary records.
SymPy 1.14.0; no draws or probabilistic simulation. Frozen §5.5 script imported
only for two matched specimens; all channel and calculation here reconstructed.
"""
import contextlib, io
import sympy as s
from sympy import Matrix, eye, zeros, I, Rational as Q, sqrt, kronecker_product as kron
assert __debug__
def eq(a,b):
    assert (a-b).applyfunc(s.simplify)==zeros(*a.shape), (a,b)
def tr(a): return s.simplify(s.trace(a))
def p(v): return v*v.H
z,x,u=[eye(3)[:,j] for j in range(3)]
P0,P1,P2=[eye(3)-p(q)/(q.H*q)[0] for q in (z,z+x,z+x+u)]
K=[eye(3)-P0,(eye(3)-P1)*P0,(eye(3)-P2)*P1*P0,(eye(3)-P0)*P2*P1*P0,P0*P2*P1*P0]
V=Matrix.vstack(*K)
eq(V.H*V,eye(3))
f=eye(5)[:,0]; F=p(f); G=eye(5)-F
def comp(B):
    A=V*B*V.H
    return Matrix(5,5,lambda i,j:tr(A[3*i:3*i+3,3*j:3*j+3]))
def unread(B): return sum((k*B*k.H for k in K),zeros(3))
eq(comp(p(z)),F)
eq(F*comp(P0),zeros(5))
R=Matrix.vstack(*(k[0,1:] for k in K[1:]))
assert R.H*R==Matrix([[Q(1,2),Q(1,6)],[Q(1,6),Q(2,9)]])
# Source and record phase actions: fourth roots suffice to test charge 0,±1,±2.
phases=(1,I,-1,-I)
for a in phases:
    U=p(z)+a*P0; D=F+a*G
    eq(V*U,kron(D,eye(3))*V)
    for j in range(3):
        for k in range(3):
            X=eye(3)[:,j]*eye(3)[:,k].H
            eq(unread(U*X*U.H),unread(X))
            eq(comp(U*X*U.H),D*comp(X)*D.H)
# Independent charge projection via three orthogonal sector projections.
Z=eye(5)
Q0=kron(F,F); Q1=kron(F,G)+kron(G,F); Q2=kron(G,G)
S=Matrix(25,25,lambda i,j:int(i//5==j%5 and i%5==j//5))
eq(S*S,eye(25)); E=(eye(25)+S)/2; eq(E*E,E)
def common(A): return sum((Qj*A*Qj for Qj in (Q0,Q1,Q2)),zeros(25))
def finite_common(A):
    return sum((kron(F+a*G,F+a*G)*A*kron(F+a*G,F+a*G).H for a in phases),zeros(25))/4
def independently_pinched(A):
    return sum((kron(P,Qj)*A*kron(P,Qj) for P in (F,G) for Qj in (F,G)),zeros(25))
def check(B,C,expected=None):
    X,Y=comp(B),comp(C); w=X*f; v=Y*f
    eq(X,p(f)*X+X*p(f)); eq(Y,p(f)*Y+Y*p(f))
    eq(F*X*F+G*X*G,zeros(5)); eq(F*Y*F+G*Y*G,zeros(5))
    L=kron(X,Y)/2; A=common(L)
    eq(A,finite_common(L)); eq(independently_pinched(L),zeros(25))
    a=kron(w,f); b=kron(f,v)
    eq(A,(a*b.H+b*a.H)/2)
    n=s.simplify((w.H*w)[0]*(v.H*v)[0])
    eq(a.H*b,zeros(1))
    eq(A*A,(p(a)*(b.H*b)[0]+p(b)*(a.H*a)[0])/4)
    if n!=0:
        assert A.rank()==2 and tr(A)==0
        assert tr(A*A)==n/2
    else: eq(A,zeros(25))
    # Rank-two traceless Hermitian: D(A)=sqrt(n)/2, compare actual swap probability.
    gap=tr(E*A)
    assert s.simplify(gap-s.re((w.H*v)[0])/2)==0
    if expected is not None: assert s.simplify(sqrt(n)/2-expected)==0
    # Explicit residual relative phase, common phase average; independently choose sign.
    D=F+I*G
    rotated=common(kron(X,D*Y*D.H)/2)
    eq(rotated,(-I*a*b.H+I*b*a.H)/2)
    eq((A+common(kron(X,(F-G)*Y*(F-G))/2))/2,zeros(25))
    return s.simplify(sqrt(n)/2),gap
# Source parent verified separately for the two actual admissible phase completions.
with contextlib.redirect_stdout(io.StringIO()):
    import complete_receiver_phase as parent
spec=[]
for a in (1,I):
    U=eye(9)-p(parent.g)-p(parent.j)+a*parent.j*parent.g.H+s.conjugate(a)*parent.g*parent.j.H
    B=parent.old(U*parent.W*parent.D*parent.W.H*U.H)
    # actual old and record contrast; physically supplied hypothetical completion
    assert parent.dist(B)==7*sqrt(22)/44
    assert tr(comp(B)**2)/2==Q(49,176)
    d,gap=check(B,B,Q(49,352))
    assert gap==d
    spec.append(B)
    print("matched completion",a,"common phase two-record D and swap gap:",d)
d,gap=check(*spec,Q(49,352)); assert gap==0
print("two phase-twisted different completions: D =",d,"; swap gap =",gap)
# Independent normalized pure and strictly mixed specimens, zero and arbitrary directions.
for b in (x,I*x,u,I*u,(2+I)*x+(3-2*I)*u):
    b=b/sqrt((b.H*b)[0]); B=z*b.H+b*z.H
    eq(p((z+b)/sqrt(2))-p((z-b)/sqrt(2)),B)
    r1,r2=eye(3)/3+B/6,eye(3)/3-B/6
    for rho in (r1,r2):
        assert set(rho.eigenvals())=={Q(1,6),Q(1,3),Q(1,2)}
    eq(r1-r2,B/3)
    d,gap=check(B,B); assert d==gap
    assert check(B/3,B/3)[0]==d/9
# Explicit positive same/opposite density mixtures: no inference from an invalid state.
B=z*x.H+x*z.H
rp,rm=p((z+x)/sqrt(2)),p((z-x)/sqrt(2))
sp,sm=comp(rp),comp(rm)
eq((kron(sp,sp)+kron(sm,sm)-kron(sp,sm)-kron(sm,sp))/2,kron(comp(B),comp(B))/2)
# Invariant partial-correlation law, exact weights 1/2,1/4,1/4 on residual 0,pi/2,pi.
M=comp(spec[0]); w=M*f
aa,bb=kron(w,f),kron(f,w)
A0=common(kron(M,M)/2)
mixed=sum((prob*common(kron(M,(F+phase*G)*M*(F+phase*G).H)/2)
           for prob,phase in ((Q(1,2),1),(Q(1,4),I),(Q(1,4),-1))),zeros(25))
c=Q(1,4)-I/4
eq(mixed,(c*aa*bb.H+s.conjugate(c)*bb*aa.H)/2)
assert mixed.rank()==2 and tr(mixed)==0
assert s.simplify(tr(mixed*mixed)-tr(A0*A0)/8)==0
assert tr(E*mixed)==Q(49,1408)
print("partial relative phase correlation c=(1-i)/4: optimal D =",49*sqrt(2)/1408,"; swap gap =",tr(E*mixed))
check(zeros(3),spec[0],0)
# Same-channel independent phase rotations of the dilation; each marginal stays identical.
# Complex common record coordinate change and swap covariance.
T=eye(5)[:,[4,0,2,1,3]]*s.diag(I,1,-1,-I,1)
M=comp(spec[0]); A=common(kron(M,M)/2)
U=kron(T,T); eq(S*U,U*S); assert tr(E*U*A*U.H)==Q(49,352)
# Nonminimal common embedding; compare on its image without picking a flag basis.
J=Matrix.vstack(Matrix([[1/sqrt(2),0,0,0,0],[I/sqrt(2),0,0,0,0]]),eye(5)[1:,:])
eq(J.H*J,eye(5)); JJ=kron(J,J)
S6=Matrix(36,36,lambda i,j:int(i//6==j%6 and i%6==j//6))
eq(S6*JJ,JJ*S); assert tr((eye(36)+S6)/2*JJ*A*JJ.H)==Q(49,352)
# Nonzero b with identity/pinching complement: no relational distinction.
def alt(L,B): return Matrix(len(L),len(L),lambda i,j:tr(L[i]*B*L[j].H))
eq(alt([eye(3)],spec[0]),zeros(1)); eq(alt([p(z),P0],spec[0]),zeros(2))
print("single invariant effects silent; independent phase actions silent; zero/identity/pinch controls PASS")
print("common coordinate change, nonminimal embedding and charge projection vs four-root average PASS")
