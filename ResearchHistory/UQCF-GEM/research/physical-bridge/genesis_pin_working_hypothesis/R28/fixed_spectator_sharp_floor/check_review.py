"""Coordinator corroboration of exact Grok review 8033244572; no random search."""
from inherited import *
k=3*rt(a)/(2*eta*rt(b))
dmax=b*(a-b)/a
def make(d,eps):
    r2=a-d*(1+a/(a-b)); t2=b*d/(a-b)
    r=rt(r2); t=(-eps*d+I*rt(r2*t2-d*d))/r
    p=rt(d/(1+k*k))
    A=z*sp.Matrix([[r,t]])+(x-eps*k*u)*sp.Matrix([[p,eps*p]])
    Q=(D-A.H*A).applyfunc(sp.simplify)
    C=z*sp.Matrix([[rt(Q[0,0]),Q[0,1]/rt(Q[0,0])]])
    eq(C.H*C,Q)
    return A,C
def audit(label,A,C,expected):
    rr=(A,*identity[1:3],C,*identity[4:])
    A,R,U,C,V,S=rr
    N=((3*R/2+eta*S).H*A).applyfunc(sp.simplify)
    N2=((3*S/2+eta*R).H*C).applyfunc(sp.simplify)
    Mlist=[(A.H*A,a),(R.H*R,a),(C.H*C,b),(S.H*S,b),(R.H*S+S.H*R,0),(U.H*U+V.H*V,1),(U.H*V+V.H*U,0)]
    nstocks=sum(sp.simplify(tr(M)-v)==0 and sp.simplify(tr(X*M))==0 for M,v in Mlist)
    prob=sum(sp.simplify(tr(B*(pull(E,tuple(r*Wi for r in rr))-pull(E,base))))==0 for E in effects for B in priors)
    g=(24*pull(gram,rr)-24*D).applyfunc(sp.simplify)==sp.zeros(2)
    K=((R+eta*S).H*U+V.H*(S+eta*R)).applyfunc(sp.simplify)==target
    n1=N==sp.zeros(2); n2=N2==sp.zeros(2)
    v=sp.Matrix(N.nullspace()[0]);v=v/rt(fro2(v)); beta=sp.simplify(fro2(A*v))
    values=(prob,nstocks,g,K,n1,n2,A.rank(),N.rank(),beta,suff_leak(rr,z))
    assert values==expected,(values,expected)
    print(label,values,tuple(J(rr,B,z) for B in priors))
    return rr
for eps in (-1,1):
    for d in (dmax/2,dmax):
        A,C=make(d,eps)
        audit(f"eps={eps} d={d}",A,C,(30,7,True,True,False,True,2,1,a/2,a-2*d))
A,C=make(dmax,-1)
audit('uncompensated',A,identity[3],(30,7,False,True,False,True,2,1,a/2,q(41,126)))
Ai=A.copy();Ai[0,1]*=I
audit('phase t',Ai,C,(22,6,False,True,False,True,2,1,q(41,252),q(41,126)))
Co=rt(b)*(z+x)*ex/rt(2)
audit('off z',A,Co,(26,7,True,True,False,False,2,1,a/2,q(41,126)))
d=dmax+q(1,1000)
r2=a-d*(1+a/(a-b));t2=b*d/(a-b)
eq(r2*t2-d*d,-q(90567,112000000))
lo=[q(17,2592)*(a-2*dmax-2*c*dmax/rt(a*b)) for c in (rt(3)/7,q(3,7))]
hi=[q(17,2592)*(a-2*dmax+2*c*dmax/rt(a*b)) for c in (rt(3)/7,q(3,7))]
chain=[q(17,233280000000),q(1,4000),lo[1],q(1,2000),lo[0],q(1,500),hi[0],q(7,2000),hi[1],q(1,240),q(17,4032)]
assert all(sp.simplify(y-x)>0 for x,y in zip(chain,chain[1:]))
eq(D-sp.diag(a/2,a/2),sp.diag(q(9,28),q(1,28)))
print('Exact endpoint chain and author beyond-bound necessary inequality corroborated; relaxed PSD only, not full-domain sharpness.')
# Independent exact linear-in-first-anchor comparison span: 12 real variables.
v=sp.symbols('v0:12',real=True)
A=sp.Matrix(3,2,[v[2*i]+I*v[2*i+1] for i in range(6)])
N=((3*identity[1]/2+eta*identity[5]).H*A)
# Extract linear-in-A coefficients by contrasting A and -A, normalizing by 2.
def linear(col):
    rr=(A,*identity[1:]);neg=(-A,*identity[1:])
    return [sp.expand(sp.re(tr(B*(pull(E,tuple(r*Wi for r in rr))-pull(E,tuple(r*Wi for r in neg))))/2)) for E in effects for B in priors]
M=sp.Matrix([[sp.simplify(f.coeff(t)) for t in v] for f in linear(v)])
Nvec=[sp.expand(sp.re(tr(N))),sp.expand(sp.im(tr(N))),sp.expand(sp.re(tr(X*N))),sp.expand(sp.im(tr(X*N)))]
L=sp.Matrix([[sp.simplify(f.coeff(t)) for t in v] for f in Nvec])
assert M.rank()==L.rank()==M.col_join(L).rank()==4
print('linear first-anchor comparison span rank 4, all four real null trace components.')
