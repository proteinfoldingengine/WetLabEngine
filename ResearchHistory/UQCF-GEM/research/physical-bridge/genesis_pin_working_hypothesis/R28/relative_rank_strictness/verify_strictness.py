"""Exact strictness witness for relative anchor rank; no random search.
Uses the byte-identical inherited 27D comparison model. Assertions required."""
from inherited import *
d=q(10,63); kr=3*rt(a)/(2*eta*rt(b))
p=rt(d/(1+kr**2)); r=rt(q(8,63)); t=-rt(q(25,126))
eq(r*t,-d);eq(r*r+d,q(2,7));eq(t*t+d,b)
A=z*sp.Matrix([[r,t]])+(x-kr*u)*sp.Matrix([[p,p]])
A3=z*rt(b)*ex
candidate=(A,*identity[1:3],A3,*identity[4:])
N=check(candidate,True,False,False,True)
assert A.rank()==2 and N.rank()==1 and N!=sp.zeros(2)
eq(N,3*rt(a)*p/2*sp.Matrix([[1,1],[-1,-1]]))
eq(A.H*A,sp.diag(q(2,7),b));eq(A3.H*A3,sp.diag(b,0))
v=sp.Matrix([1,-1])/rt(2);eq(N*v,sp.zeros(2,1))
beta2=fro2(A*v);eq(beta2,q(9,28));assert beta2>q(1,4)
for M,val in [(A.H*A,a),(candidate[1].H*candidate[1],a),(A3.H*A3,b),(candidate[5].H*candidate[5],b),(candidate[1].H*candidate[5]+candidate[5].H*candidate[1],0),(candidate[2].H*candidate[2]+candidate[4].H*candidate[4],1),(candidate[2].H*candidate[4]+candidate[4].H*candidate[2],0)]:
    eq(tr(M),val);eq(tr(X*M))
stack=sp.Matrix.vstack(*(sp.Matrix(1,6,list(ar)) for ar in candidate))
assert stack.rank()==6
js=[J(candidate,B,z) for B in priors]
assert all(j>0 for j in js)
diff=sp.simplify(js[1]-js[0]);assert diff>0
s2=suff_leak(candidate,z);eq(s2,q(41,126))
for B,j in zip(priors,js):
    eq(j,q(17,2592)*tr(B*Wi*A.H*h(z)*A*Wi))
    assert j>q(17,233280000000)
print('A0 Gram',A.H*A,'A3 Gram',A3.H*A3)
print('ranks A0, N, stacked rows:',A.rank(),N.rank(),stack.rank(),'beta^2:',beta2,'s^2:',s2)
print('J0:',js[0],'J1:',js[1],'J1-J0:',diff)
# Same A0 with no compensating A3: 30 comparisons, K and second null persist, Gram fails.
check((A,*identity[1:3],identity[3],*identity[4:]),False,False,False,True)
# Identity has equal positive J; calibrated silent witness has rank equality.
eq(J(identity,priors[0],z),J(identity,priors[1],z))
assert ((3*identity[1]/2+eta*identity[5]).H*identity[0]).rank()==0
assert rows[0].rank()==((3*rows[1]/2+eta*rows[5]).H*rows[0]).rank()==2
for B in priors:eq(J(rows,B,z),0)
# Common pointer transformation must carry the diagnostic normal.
rot=tuple(P*ar for ar in candidate)
eq(pull(gram,rot),pull(gram,candidate))
for E in effects:eq(pull(E,rot),pull(E,candidate))
for B in priors:eq(J(rot,B,P*z),J(candidate,B,z))
eq((3*rot[1]/2+eta*rot[5]).H*rot[0],N)
print('All seven stocks; exact full Gram/K, all 30 comparisons and second null; relative rank loss strict; both J positive and different. Compensation removal, identity, silent rank equality and pointer covariance checked.')
