"""Independent coordinator corroborations of signed Grok 8036192643.
Exact frozen inherited direct 27D effects; no random search."""
from inherited import *
C0=z*sp.Matrix([[rt(3)/4,0]])+x*sp.Matrix([[rt(q(15,112)),0]])-u*sp.Matrix([[0,rt(q(4,15))*rt(q(15,112))]])
def anchor(d,eps,r,t):
    p=rt(d/(1+k*k))
    return z*sp.Matrix([[r,t]])+(x-eps*k*u)*sp.Matrix([[p,eps*p]])
def audit(label,A,C):
    rr=(A,*identity[1:3],C,*identity[4:])
    A,R,U,C,V,S=rr
    N=((3*R/2+eta*S).H*A).applyfunc(sp.simplify)
    N2=((3*S/2+eta*R).H*C).applyfunc(sp.simplify)
    ms=[(A.H*A,a),(R.H*R,a),(C.H*C,b),(S.H*S,b),(R.H*S+S.H*R,0),(U.H*U+V.H*V,1),(U.H*V+V.H*U,0)]
    ns=sum(sp.simplify(tr(M)-t)==0 and sp.simplify(tr(X*M))==0 for M,t in ms)
    prob=sum(sp.simplify(tr(B*(pull(E,tuple(r*Wi for r in rr))-pull(E,base))))==0 for E in effects for B in priors)
    K=((R+eta*S).H*U+V.H*(S+eta*R)).applyfunc(sp.simplify)
    G=(24*pull(gram,rr)-24*D).applyfunc(sp.simplify)==sp.zeros(2)
    rank=sp.Matrix.vstack(*(sp.Matrix(1,6,list(r)) for r in rr)).rank()
    traces=sum(sp.simplify(t)==0 for t in (tr(N),tr(X*N),tr(N2),tr(X*N2)))
    vals=(prob,ns,G,K==target,A.rank(),N.rank(),N2.rank(),traces,rank,suff_leak(rr,z))
    print(label,vals,tuple(J(rr,B,z) for B in priors))
    return vals
d=a/4;A=anchor(d,-1,rt(d),rt(d))
basevals=audit('endpoint',A,C0)
assert basevals==(30,7,True,True,2,1,2,4,6,a/2)
assert audit('phase flips',I*A,I*C0)==basevals
v=audit('logical column swap',A*X,C0*X)
assert v==(30,7,False,True,2,1,2,4,6,a/2)
d=q(161,1008);r2=(a-2*d+rt((a-2*d)**2-4*d*d))/2;t2=a-2*d-r2
r,t=rt(r2),rt(t2);eq(r*t,d);Ai=anchor(d,-1,r,t);Q=(D-Ai.H*Ai).applyfunc(sp.simplify)
ell=rt(q(4,15));w2=sp.simplify(Q[1,1]/ell**2);s2=sp.simplify(Q[0,0]-w2);assert w2>0 and s2>0
Ci=z*sp.Matrix([[rt(s2),0]])+x*sp.Matrix([[rt(w2),0]])-u*sp.Matrix([[0,ell*rt(w2)]])
eq(Ci.H*Ci,Q)
assert audit('interior',Ai,Ci)==(30,7,True,True,2,1,2,4,6,q(163,504))
Cflip=z*sp.Matrix([[rt(3)/4,0]])+x*sp.Matrix([[rt(q(15,112)),0]])+u*sp.Matrix([[0,rt(q(4,15))*rt(q(15,112))]])
assert audit('N2 trace flip',A,Cflip)==(26,7,True,True,2,1,2,3,6,a/2)
assert audit('removed A3',A,sp.zeros(3,2))==(22,6,False,True,2,1,0,4,5,a/2)
print('Independent coordinator finite exact controls; no random campaign.')
