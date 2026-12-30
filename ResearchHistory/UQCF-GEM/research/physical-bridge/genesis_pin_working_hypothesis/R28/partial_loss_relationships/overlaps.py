"""Two ordinary scalar overlaps force partial loss in a fully calibrated sector.
Run python3 -B overlaps.py. Uses SymPy and the sibling 27D comparison verifier.
"""
from itertools import combinations
from pathlib import Path
import sys
if not __debug__: raise RuntimeError('Enable assertions')
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'intrinsic_relative_rank'))
from inherited import (a,b,D,eta,k,k2,x,u,z,ex,eu,rt,I,sp,q,eq,tr,X,gram,pull,
                       target,identity,effects,priors,Wi,base,fro2,J)
g=a-b
L=b+g*k2
M=g+b*k2
v=g*b/(L+M)
eq(v,g*b/(a*(1+k2)))
R,U,V,S=identity[1],identity[2],identity[4],identity[5]
C=rt(b)*z*ex
def audit(p,t,rank,case,r0,t0,ep=0):
    B=sp.Matrix([[p,t],[-k*t,-k*p]])
    Q=(sp.diag(g,b)-B.H*B).applyfunc(sp.simplify)
    eq(Q.det())
    assert Q[0,0]>0 and Q[1,1]>0
    A=x*B[0,:]+u*B[1,:]+z*sp.Matrix([[rt(Q[0,0]),Q[0,1]/rt(Q[0,0])]])
    rows=(A,R,U,C,V,S)
    N=((3*R/2+eta*S).H*A).applyfunc(sp.simplify)
    eq(tr(N));eq(tr(X*N))
    eq((3*S/2+eta*R).H*C,sp.zeros(2))
    eq((R+eta*S).H*U+V.H*(S+eta*R),target)
    eq(24*pull(gram,rows),24*D)
    for T,T0 in zip((A.H*A,R.H*R,C.H*C,S.H*S,R.H*S+S.H*R,U.H*U+V.H*V,U.H*V+V.H*U),
                    (sp.diag(g,b),sp.diag(a,0),sp.diag(b,0),sp.diag(0,b),sp.zeros(2),D,sp.zeros(2))):
        eq(T,T0)
    rr=tuple(r*Wi for r in rows)
    for E in effects:
        m=pull(E,rr)-pull(E,base)
        for B0 in priors:eq(tr(B0*m))
    stack=sp.Matrix.vstack(*(sp.Matrix(1,6,list(ar)) for ar in rows))
    assert (A.rank(),N.rank(),stack.rank())==(2,rank,6)
    def prob(B):
        f=tr(B.H*A)
        return sp.simplify(f*sp.conjugate(f)/a)
    r=prob(R); s=prob(U)
    eq(r,r0); eq(s,k2*t0)
    cost=sp.factor(L*r+M*s/k2-g*b)
    det=sp.simplify(B.det())
    eq(cost,det*det.conjugate())
    assert (cost==0)==(rank==1)
    eq(a*prob(V)/b,t0)
    eq(a*prob(S)/b,k2*r0)
    eq(a*prob(C)/b,g-r0-k2*t0)
    vals=[J(rows,B0,z) for B0 in priors]
    assert min(vals)>0
    if ep: assert sp.simplify(ep*(vals[1]-vals[0]))>0
    def absolute(P,Q):
        val=tr(P.H*Q)
        return sp.simplify(val*val.conjugate())
    print(case,'R,U normalized overlaps',r,s,'surplus',cost,'ranks A,N,stack',2,rank,6)
    return [absolute(P,Q) for P,Q in combinations(rows,2)]
plus=audit(rt(v),rt(v),1,'Loss +',v,v,1)
minus=audit(rt(v),-rt(v),1,'Loss -',v,v,-1)
assert len(plus)==15 and plus==minus
print('Both loss cases have identical 15 pairwise squared overlaps and opposite orderings of J.')
inc=q(1,10000)
for name,W in [('R fixed',M),('U fixed',L)]:
    delta=(W*inc/k2-inc**2)/(4*v)
    assert 0<delta<v+inc
    t=rt(v+inc-delta)+I*rt(delta)
    if name=='R fixed':audit(rt(v),t,2,name,v,v+inc)
    else:audit(t,rt(v),2,name,v+inc,v)
rp=v+inc; tp=v-inc/k2
delta=((L-M/k2)*inc/k2-(rp-tp)**2)/(4*rp)
assert 0<delta<tp
eq(rp+k2*tp,v+k2*v)
audit(rt(rp),rt(tp-delta)+I*rt(delta),2,'A3 fixed',rp,tp)
print('All five pass 30 prior comparisons, 7 full stocks, exact Gram, signed target and second null.')
