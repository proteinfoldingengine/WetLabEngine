"""Exact rational controls of a symbolic conditional proof; no simulation."""
import sympy as S
from sympy import Matrix, eye, zeros, Rational as R, sqrt
assert __debug__
I=eye(2); X=Matrix([[0,1],[1,0]]); Z=S.diag(1,-1)
def pin(M): return S.diag(M,0)
A=pin(X)/16; B=pin(Z)/16
rho=eye(3)/3
def trnorm(H): return S.simplify(sum(abs(v)*n for v,n in H.eigenvals().items()))
def d(H): return trnorm(H)/2
def zero(M): return M.applyfunc(S.simplify)==zeros(*M.shape)
def marg(H, ds, dr, source):
    if source:
        return Matrix(ds,ds,lambda a,b:sum(H[a*dr+i,b*dr+i] for i in range(dr)))
    return Matrix(dr,dr,lambda a,b:sum(H[i*dr+a,i*dr+b] for i in range(ds)))
def flag(flags):
    ds=len(flags); W=zeros(ds*2,ds)
    for i,v in enumerate(flags): W[i*2:i*2+2,i]=v
    assert zero(W.H*W-eye(ds))
    return W
def outs(W,D):
    H=W*D*W.H; ds=D.rows
    return marg(H,ds,2,True),marg(H,ds,2,False)
def centered(H):return H-eye(H.rows)*S.trace(H)/H.rows
for r in [rho,rho+A,rho+B]:
    assert S.trace(r)==1 and all(x>=0 for x in r.eigenvals())
base=centered(A*A); assert base!=zeros(3)
assert centered(B*B)==base and centered((A-B)**2)==2*base
assert zero(A*B+B*A) and d(A)==d(B)==R(1,16)
print("Density, nonzero centered-square line, rank-two + rank-zero geometry PASS")
for h in [R(0),R(1,31),R(1,3),R(1)]:
    s=(1-h*h)/(1+h*h); t=2*h/(1+h*h)
    W=flag([Matrix([1,0]),Matrix([s,t]),Matrix([1,0])])
    na,ma=outs(W,A);nb,mb=outs(W,B)
    delta=d(A)-d(na); rec=d(mb)/d(B)
    assert na==s*A and nb==B and ma==zeros(2)
    assert rec==t and S.simplify(rec**2+(1-delta/d(A))**2)==1
    if h: assert S.simplify(t*t/(delta/d(A))-2/(1+h*h))==0
    # input relabeling; preserve physical isometry by conjugating the input.
    P=Matrix([[0,0,1],[1,0,0],[0,1,0]])
    na2,ma2=outs(W*P.H,P*A*P.H);nb2,mb2=outs(W*P.H,P*B*P.H)
    assert na2==na and ma2==ma and nb2==nb and mb2==mb
    print("h",h,"loss fraction",delta/d(A),"perpendicular receiver fraction",rec,"saturation PASS")
# Two distinct scalar-square blocks: different strengths and independent flag errors.
A2=S.diag(X/16,X/32); B2=S.diag(Z/16,Z/32)
rho2=eye(4)/4
assert all(x>=0 for r in [rho2+ A2,rho2+B2] for x in r.eigenvals())
assert centered(A2*A2)!=zeros(4) and centered(B2*B2)==centered(A2*A2) and centered((A2-B2)**2)==2*centered(A2*A2)
W=flag([Matrix([1,0]),Matrix([R(4,5),R(3,5)]),Matrix([1,0]),Matrix([R(12,13),R(5,13)])])
na,ma=outs(W,A2); all_loss=d(A2)-d(na)
for az,bz in [(S.diag(X/16,zeros(2)),S.diag(Z/16,zeros(2))),(S.diag(zeros(2),X/32),S.diag(zeros(2),Z/32))]:
    n,m=outs(W,az); _,rb=outs(W,bz)
    loss=d(az)-d(n); lower=max(S.Integer(0),1-all_loss/d(az))
    assert 0<=loss<=all_loss and S.simplify(d(rb)**2-d(bz)**2*(1-lower**2))<=0
print("Two-block whole-source loss bounds each local loss:",all_loss,"PASS")
# Decompose a general contrast using two nonorthogonal tested directions.
u=X; v=(3*X+4*Z)/5; C=7*X-2*Z
polar=lambda U,V:S.trace(U*V)/2
gamma=polar(u,v); Y=polar(u,C)*(u-gamma*v)/(1-gamma**2); V0=C-Y
assert zero(Y+V0-C) and polar(u,V0)==polar(v,Y)==0
print("Nonorthogonal spanning decomposition PASS")
# Global-only isometry to a 1D source and unchanged 3D receiver.
swap=eye(3)
assert zero(swap.H*swap-eye(3))
assert marg(swap*A*swap.H,1,3,True)==zeros(1)
assert marg(swap*B*swap.H,1,3,False)==B
print("Stationary and nonspanning endpoints; global-only routing counterexample PASS")
print("PASS")
