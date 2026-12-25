import sympy as s
from itertools import product

def simp(x): return x.applyfunc(s.simplify)
def eq(x,y): assert simp(x-y).is_zero_matrix

def state(d,x,y,z,w):
    v=s.eye(d)[:,0]; u=x*v+y*z*w
    return simp((s.eye(d)-u*u.H)/(d-1))

def step(r,Q,t):
    d=r.rows; a=s.sqrt(t*(1-t))/(d-1)
    J=simp((Q*r-r*Q)/a); S=simp(J.H*J); U=simp(s.eye(d)-S+J)
    eq(U.H*U,s.eye(d)); eq(J*J,-S)
    return simp(U*r*U.H),U

pairs=[(s.Rational(3,5),s.Rational(4,5)),(s.Rational(4,5),s.Rational(3,5)),(s.sqrt(2)/2,s.sqrt(2)/2)]
count=expand=contract=balanced=endpoints=0
for d in (3,4,9):
    I=s.eye(d); v,w,h=[I[:,j] for j in range(3)]; Q=v*v.H
    G=I.copy(); G[:2,:2]=s.Matrix([[0,1],[1,0]])
    for x,y in pairs:
        t=x*x
        for z in (1,-1,s.I,-s.I):
            r=state(d,x,y,z,w); out,U=step(r,Q,t)
            eq(out,state(d,y,x,-z,w))
            back,V=step(out,Q,1-t); eq(back,r); eq(V,U.H)
            assert s.simplify(s.trace(Q*(out-r))-(2*t-1)/(d-1))==0
            eq(step(G*r*G.H,G*Q*G.H,t)[0],G*out*G.H)
            eq(I*r*I,r)
            other=state(d,x,y,z,h); newother,_=step(other,Q,t)
            # rank-two trace distance squared equals Tr(delta^2)/2
            before=s.simplify(s.trace((r-other)**2)/2)
            after=s.simplify(s.trace((out-newother)**2)/2)
            assert before==(1-t*t)/(d-1)**2 and after==(1-(1-t)**2)/(d-1)**2
            if t>s.Rational(1,2): assert after>before; expand+=1
            elif t<s.Rational(1,2): assert after<before; contract+=1
            else: assert after==before; balanced+=1
            count+=1
    for x,y in [(1,0),(0,1)]:
        r=state(d,x,y,1,w); eq(Q*r-r*Q,s.zeros(d)); endpoints+=1
print(f'{count} exact cases: involution, unitary, covariance, invariant, identity, distance; {expand} expansions, {contract} contractions, {balanced} balanced; {endpoints} zero-commutator endpoints.')
