import sympy as s
from itertools import permutations,product,combinations
I=s.eye(3);I9=s.eye(9);K=s.kronecker_product;zero=s.zeros(9)
V=s.Matrix(9,3,lambda a,j:int(a%3==j and a//3!=j))/s.sqrt(2);S=V*V.H;Q=s.diag(*[int(i!=j) for i in range(3) for j in range(3)]);T=Q-S
A=[(I-I[:,i]*I[:,i].H)/s.sqrt(2) for i in range(3)]
B={(i,j):K(A[i],A[j]) for i,j in product(range(3),repeat=2)}
E=[4*B[i,i].H*B[i,i]*Q for i in range(3)]
G=lambda X:S*X*S+(I9-S)*X*(I9-S)
F=lambda X:sum((e*X*e for e in E),zero)
match=lambda X:sum((B[i,i]*X*B[i,i].H for i in range(3)),zero)
fail=lambda X:sum((b*X*b.H for (i,j),b in B.items() if i!=j),zero)
full=lambda X:match(X)+fail(X)
pc=lambda X:s.Matrix(3,3,lambda j,k:sum(X[3*i+j,3*i+k] for i in range(3)))
pr=lambda X:s.Matrix(3,3,lambda i,k:sum(X[3*i+j,3*k+j] for j in range(3)))
count=0
def check(x):
 global count
 assert x;count+=1
check(sum((b.H*b for b in B.values()),zero)==I9)
check(sum(E,zero)==Q);check(sum((B[i,i].H*B[i,i]*Q for i in range(3)),zero)==Q/4)
for i,j in product(range(3),repeat=2):check(E[i]*E[j]==(E[i] if i==j else zero))
inds=[i for i in range(9) if Q[i,i]]
for a,b in product(inds,repeat=2):
 X=zero.copy();X[a,b]=1
 check(match(X)==F(X)/4);check(Q*full(X)*Q==full(X));check(s.trace(fail(X))==3*s.trace(X)/4)
for a,b,c in permutations(range(3)):
 L=s.zeros(3);L[a,b]=L[b,a]=1
 D=zero.copy();D[3*a+b,3*b+a]=D[3*b+a,3*a+b]=1
 p=(I[:,a]+I[:,b])/s.sqrt(2)
 for e in [-1,0,1]:
  H=I/3+e*L/6;Y=V*H*V.H;X=4*match(Y)
  check(X==Q/6+e*D/12);check(pr(X)==pc(X)==I/3);check(s.trace(T*X)==s.Rational(1,2))
  check(s.trace(match(Y))==s.Rational(1,4));check(s.trace(fail(Y))==s.Rational(3,4));check(s.trace(full(Y))==1)
  check((p.H*pc(G(X))*p)[0]==s.Rational(1,3)+e*s.Rational(1,24))
  Z=B[c,c]*Y*B[c,c].H;check(s.trace(Z)==s.Rational(1,12));Z=12*Z
  check(pc(Z)==pr(Z)==(I[:,a]*I[:,a].H+I[:,b]*I[:,b].H)/2)
  check((p.H*pc(G(Z))*p)[0]==s.Rational(1,2)+e*s.Rational(1,8))
  if e==0:check(G(Z)!=Z)
  # Unconditional outcomes must not be discarded as if matched branch were certain.
  check(full(Y)!=X)
  check(pc(full(Y))==I/3+e*L/24)
print('PASS',count,'exact assertions; 36 Q matrix units, 18 writer arms; match 1/4, reject 3/4; fixed pair event 1/12; selected readouts 3/8,1/2,5/8; individual zero-distinction arm not joint-quiet')
