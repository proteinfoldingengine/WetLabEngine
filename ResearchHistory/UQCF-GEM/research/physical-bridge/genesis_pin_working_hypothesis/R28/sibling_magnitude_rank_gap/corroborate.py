import sympy as s
from itertools import product,combinations
Q=s.Rational
W=s.ones(5)*Q(1,3)
for i in range(5): W[i,i]=1
for i,j,w in [(0,1,Q(4,5)),(0,2,Q(1,2)),(1,2,Q(2,5)),(3,4,Q(1,9))]: W[i,j]=W[j,i]=w
B=2*W-s.ones(5)
mins=[B.extract(c,c).det() for c in combinations(range(5),4)]
assert mins==[Q(32,75),Q(32,75),-Q(128,2025),-Q(32,81),-Q(128,225)]
print("Bloch four-minors:",mins)
# Exact real geometry branch proof independently by signed projections, no PSD numeric tolerance.
edges=list(combinations(range(1,5),2)); counts=[0,0,0,0,0]
valid=[]
for signs in product([1,-1],repeat=6):
 e=dict(zip(edges,signs))
 if e[1,2]!=1: continue
 counts[0]+=1
 def proj(j):
  u=e[1,j]*s.sqrt(5)-2; v=e[2,j]*s.sqrt(2)-1
  return s.expand((1+u*u+v*v)/3)
 p,q=proj(3),proj(4)
 b=bool(p<=1);z=bool(q<=1)
 counts[1]+=int(b);counts[2]+=int(z)
 if not(b and z):continue
 counts[3]+=1
 assert s.simplify(p-q)==0
 residual=e[3,4]*Q(1,3)-p
 if abs(residual)<=1-p:
  valid.append(signs);counts[4]+=1
assert counts==[32,8,8,2,1] and valid==[(1,)*6]
print("Anchor valid, b-valid, z-valid, both, total PSD:",counts)
n=s.expand((1+(s.sqrt(5)-2)**2+(s.sqrt(2)-1)**2)/3)
# Construct matrices directly from normalized vector columns.
I=s.I
V=s.Matrix([[1,2/s.sqrt(5),1/s.sqrt(2),1/s.sqrt(3),1/s.sqrt(3)],[0,1/s.sqrt(5),0,I/s.sqrt(3),-I/s.sqrt(3)],[0,0,1/s.sqrt(2),I/s.sqrt(3),I/s.sqrt(3)]])
G=s.simplify(V.H*V);V[2,4]=-I/s.sqrt(3);M=s.simplify(V.H*V)
assert all(s.simplify(x*s.conjugate(x)-y)==0 for A in (G,M) for x,y in zip(A,W))
p=[0,1,2,4,3];assert M.extract(p,p)==M.conjugate()
g,m=[s.simplify(s.trace(A**3)) for A in (G,M)]
assert (g,m)==(Q(194,5),Q(184,5))
print("Exact Tr(G^3):",g,m)
# Distinct rank-4 counterexample replacing only mutual weight (antiparallel residuals).
R=W.applyfunc(s.sqrt);R[3,4]=R[4,3]=2*n-1
assert s.simplify(R[3,4]**2-Q(1,9))!=0
A=R[:3,:3];S=s.simplify(R[3:,3:]-R[3:,:3]*A.inv()*R[:3,3:])
assert S.rank()==1 and s.simplify(S[0,0]+S[0,1])==0 and S[0,0]>0
print("Changed mutual edge allows exact real rank 4 with distinct siblings.")
