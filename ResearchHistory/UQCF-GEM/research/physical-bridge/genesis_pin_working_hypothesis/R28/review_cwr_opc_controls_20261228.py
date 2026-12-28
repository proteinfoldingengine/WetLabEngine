import sympy as S
from itertools import product
r=S.Rational; I=S.I
# Independent coordinate check of CWR's signed review.
b=S.Matrix([r(4,5),r(3,5),0]); z=S.Matrix([r(3,5),r(4,5),0])
P=S.diag(1,0,0); M=S.diag(0,1,0); Q=S.diag(0,0,1); E=P+Q/2; U=M+Q/2
C=S.zeros(3); C[0,2]=C[2,0]=r(1,8)
J=[E/2+C,E/2-C,U/2,U/2]; assert all(a.is_positive_semidefinite for a in J)
assert J[0]+J[1]==E and J[2]+J[3]==U and E*(J[0]+J[2])!=(J[0]+J[2])*E
assert [ (b.H*a*b)[0] for a in J ]==[r(8,25),r(8,25),r(9,50),r(9,50)]
assert [ (z.H*a*z)[0] for a in J ]==[r(9,50),r(9,50),r(8,25),r(8,25)]
# Independent tensor product matrix at theta=pi/4, p=1/2.
a=S.sqrt(2+S.sqrt(2))/2; f=S.sqrt(2-S.sqrt(2))/2
x=S.eye(2); y=S.eye(3); u=[S.kronecker_product(x[:,j],y[:,2]) for j in range(2)]
v=[S.kronecker_product(S.Matrix([a,-f]),y[:,0]), S.kronecker_product(S.Matrix([f,a]),y[:,1])]
s=S.sqrt(2)/2
w=[s*(v[0]+v[1]),s*(-v[0]+v[1])]
def whole(V):
  # factor X W A E for this independent representation
  return sum((S.kronecker_product(x[:,j],x[:,0],u[j])+S.kronecker_product(x[:,j],x[:,1],V[j]) for j in range(2)),S.zeros(24,1))/2
dims=(2,2,2,3); coords=list(product(*[range(n) for n in dims]))
def reduced(psi,keep):
  ks=list(product(*[range(dims[k]) for k in keep]))
  ix=lambda c: ks.index(tuple(c[i] for i in keep))
  T=S.zeros(len(ks))
  for j,c in enumerate(coords):
    for l,d in enumerate(coords):
      if all(c[i]==d[i] for i in range(4) if i not in keep): T[ix(c),ix(d)]+=psi[j]*S.conjugate(psi[l])
  return T.applyfunc(S.simplify)
def eq(A,B):return all(S.simplify(a)==0 for a in A-B)
p0,p1=whole(v),whole(w)
for keep in ((1,2),(1,3),(2,3)): assert eq(reduced(p0,keep),reduced(p1,keep))
full0=reduced(p0,(1,2,3)); full1=reduced(p1,(1,2,3)); assert not eq(full0,full1)
assert eq(full0[:6,:6],full1[:6,:6]) and eq(full0[6:,6:],full1[6:,6:])
for psi,desired in ((p0,1),(p1,0)):
  A=reduced(psi,(0,1,2)); d=(A[2:4,2:4]-A[6:8,6:8])*4
  assert S.simplify(S.trace(d*d)/2)==desired
C0=sum((S.kronecker_product(x[:,1],v[j])*S.kronecker_product(x[:,0],u[j]).H for j in range(2)),S.zeros(12))
F=(S.eye(12)+C0+C0.H)/2
assert S.simplify(S.trace(F*full0))==1
assert S.simplify(S.trace(F*full1)-(1+s)/2)==0
print('CWR independent positive atoms: noncommutation, exact 8/25,9/50 and exchange')
print('OPC independent XWAE tensor partial trace: pairwise equality, block-diagonal equality; triple separates')
print('OPC D1² 1 vs 0; coherent triple effect 1 vs (1+sqrt(2)/2)/2')
