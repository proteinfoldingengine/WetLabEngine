"""Coordinator corroboration of Grok's §5.6 additions; frozen §5.5 replay imported."""
import sympy as s
from sympy import Matrix, eye, sqrt, I, Rational as Q, zeros
from complete_receiver_phase import C,v,r,g,j,W,D,old,p,dist,eq,P0,P1,P2,z,x,u
# Work directly with the coherent isometry stacked vertically.
K=[eye(3)-P0,(eye(3)-P1)*P0,(eye(3)-P2)*P1*P0,(eye(3)-P0)*P2*P1*P0,P0*P2*P1*P0]
V=Matrix.vstack(*K)
def comp(B):
    Y=V*B*V.H
    return Matrix(5,5,lambda i,j:s.simplify(s.trace(Y[3*i:3*i+3,3*j:3*j+3])))
for phase in [1,I]:
    U=eye(9)-p(g)-p(j)+phase*j*g.H+s.conjugate(phase)*g*j.H
    B=old(U*W*D*W.H*U.H)
    assert dist(B)==7*sqrt(22)/44
    assert dist(comp(B))==7*sqrt(11)/44
    print("maximal completion", phase, "old",dist(B),"complement",dist(comp(B)))
G=Matrix([[Q(1,2),Q(1,6)],[Q(1,6),Q(2,9)]])
for lam,m,vecs in G.eigenvects():
    w=vecs[0]; w=w/sqrt((w.H*w)[0]); b=Matrix.vstack(zeros(1,1),w)
    B=z*b.H+b*z.H
    # p((z±b)/sqrt(2)) are valid pure states and their difference is B.
    eq(p((z+b)/sqrt(2))-p((z-b)/sqrt(2)),B)
    assert dist(B)==1
    assert s.simplify(dist(comp(B))**2-lam)==0
    # mixed alternatives each have eigs (1/6,1/3,1/2); difference B/3.
    for rho in [eye(3)/3+B/6,eye(3)/3-B/6]:
        assert set(rho.eigenvals())=={Q(1,6),Q(1,3),Q(1,2)}
    assert s.simplify(dist(comp(B/3))**2/dist(B/3)**2-lam)==0
    print("pure and strictly mixed attainment; squared fraction",lam)
A=I*(x*u.H-u*x.H)
assert dist(A)==1 and dist(comp(A))==sqrt(3)/3
print("active imaginary contrast outside cross block:",dist(comp(A)))
# Complex nonminimal dilation; split two coordinates independently.
T=zeros(7,5)
T[0,0]=1/sqrt(2);T[5,0]=I/sqrt(2)
T[1,1]=1/sqrt(2);T[6,1]=-I/sqrt(2)
for i in range(2,5): T[i,i]=1
eq(T.H*T,eye(5))
L=[sum((T[i,j]*K[j] for j in range(5)),zeros(3)) for i in range(7)]
for i in range(3):
    for j in range(3):
        X=eye(3)[:,i]*eye(3)[:,j].H
        eq(sum((k*X*k.H for k in K),zeros(3)),sum((l*X*l.H for l in L),zeros(3)))
        F=Matrix(7,7,lambda a,b:s.trace(L[a]*X*L[b].H))
        eq(F,T*comp(X)*T.H)
print("complex seven-leg extension: identical unread channel and embedded complement on all nine matrix units")
