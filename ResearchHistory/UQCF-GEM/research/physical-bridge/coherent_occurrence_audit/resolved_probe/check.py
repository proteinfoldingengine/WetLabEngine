"""Exact fixed-frame first-resolved-event bound; original Kraus formulas."""
import sympy as s
from itertools import permutations, product
I=s.eye(3); e=[I[:,j] for j in range(3)]
r=[sum((e[k] for k in range(3) if k!=j),s.zeros(3,1))/s.sqrt(2) for j in range(3)]
v=[sum(((-1 if k==j else 1)*e[k] for k in range(3)),s.zeros(3,1)) for j in range(3)]
K=[(I-x*x.H)/s.sqrt(2) for x in e]
N=0
def check(ok):
 global N
 assert ok
 N+=1
check(sum((k.H*k for k in K),s.zeros(3))==I)
for j,k in product(range(3),repeat=2):
 check((v[j].H*r[k])[0]==s.sqrt(2)*int(j==k))
# Desired no-reject effects of the coherent dual-ray proposal.
for j,k,l in permutations(range(3)):
 E=[v[j]*v[j].H/4,v[k]*v[k].H/4]; E.append(I-E[0]-E[1])
 check(sum(E,s.zeros(3))==I)
 check(E[2].eigenvals()=={s.Integer(0):1,s.Rational(1,2):1,s.Integer(1):1})
 for target,eff in zip((j,k),E[:2]):
  check(eff.rank()==1)
  for u in range(3):check((r[u].H*eff*r[u])[0]==s.Rational(int(target==u),2))
# Every first outcome loses a nonzero coordinate of every desired dual ray.
# Branchwise wrong-program sum >= half true-program operator; the factor is sharp.
for i,j in product(range(3),repeat=2):
 true=K[i]*r[j]*r[j].H*K[i].H
 wrong=sum((K[i]*r[k]*r[k].H*K[i].H for k in range(3) if k!=j),s.zeros(3))
 gap=wrong-true/2
 check(all(x.is_nonnegative is True for x in gap.eigenvals()))
 check(gap.rank()==1)
 check((v[j].H*e[i])[0]!=0)
 # Equality achievable by a positive effect on the first surviving plane.
 plane=[a for a in range(3) if a!=i]
 G=gap.extract(plane,plane); u=G.nullspace()[0]; B=s.zeros(3,1)
 for idx,a in enumerate(plane):B[a]=u[idx]
 effect=B*B.H/(B.H*B)[0]
 check(s.trace(effect*true)>0)
 check(s.trace(effect*wrong)==s.trace(effect*true)/2)
 check(effect.rank()==1 and effect*effect==effect)
print('PASS',N,'exact assertions; 9 first-branch inequalities; equality witness in each surviving plane')

