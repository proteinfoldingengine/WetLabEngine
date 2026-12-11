import sympy as s
from itertools import permutations, product
I=s.eye(3); I9=s.eye(9); Z=s.zeros(9); K=s.kronecker_product
V=s.Matrix(9,3,lambda x,j:int(x%3==j and x//3!=j))/s.sqrt(2)
Q=s.diag(*[int(i!=j) for i,j in product(range(3),repeat=2)])
S=V*V.H
A=[(I-I[:,i]*I[:,i].H)/s.sqrt(2) for i in range(3)]
B={(i,j):K(A[i],A[j]) for i,j in product(range(3),repeat=2)}
pc=lambda X:s.Matrix(3,3,lambda j,k:sum(X[3*i+j,3*i+k] for i in range(3)))
pr=lambda X:s.Matrix(3,3,lambda i,k:sum(X[3*i+j,3*k+j] for j in range(3)))
G=lambda P,X:P*X*P+(I9-P)*X*(I9-P)
F=[4*B[j,j].H*B[j,j]*Q for j in range(3)]
Wmatch=sum((K(F[j],I[:,j]) for j in range(3)),s.zeros(27,9))
count=0
def check(x):
 global count
 assert x
 count+=1
def eq(a,b):return s.simplify(a-b)==s.zeros(*a.shape)
def scalar(a,b):return s.simplify(a-b)==0
check(eq(Wmatch.H*Wmatch,Q))
for a,b,c in permutations(range(3)):
 L=s.zeros(3);L[a,b]=L[b,a]=1
 D0=s.zeros(9);D0[3*a+b,3*b+a]=D0[3*b+a,3*a+b]=1
 p=(I[:,a]+I[:,b])/s.sqrt(2)
 for e in [-1,0,1]:
  H=I/3+e*L/6; Y=V*H*V.H
  X=Q/6+e*D0/12
  base={ij:A0*Y*A0.H for ij,A0 in B.items()}
  for phase in [1,-1,s.I,-s.I]:
   d=I.copy();d[a,a]=phase; R=K(d,I); W=R*V; P=W*W.H; h=d*H*d.H; y=W*h*W.H
   check(eq(W.H*W,I));check(eq(Q*y*Q,y));check(eq(P*y*P,y));check(h.is_positive_definite);check(scalar(s.trace(y),1))
   branches={ij:A0*y*A0.H for ij,A0 in B.items()}
   for ij in B:check(scalar(s.trace(branches[ij]),s.trace(base[ij])))
   for j in range(3):check(eq(branches[j,j],base[j,j]));check(scalar(s.trace(branches[j,j]),s.Rational(1,12)))
   x=4*sum((branches[j,j] for j in range(3)),Z)
   check(eq(x,X));check(eq(pc(x),I/3));check(eq(pr(x),I/3));check(scalar(s.trace((Q-P)*x),s.Rational(1,2)))
   # target carrier jk offdiag gets phase conjugate for R-fixed gauge
   target=I/3;target[a,b]=e*phase/24;target[b,a]=e*s.conjugate(phase)/24
   out=G(P,x)
   if not eq(pc(out),target):
    print('actual',pc(out),'expected',target,'phase',phase,'a,b',a,b);raise AssertionError()
   check(eq(pc(out),target));check(scalar((p.H*pc(out)*p)[0],s.Rational(1,3)+e*s.re(phase)/24))
   z=12*branches[c,c];check(eq(z,12*base[c,c]));target2=(I[:,a]*I[:,a].H+I[:,b]*I[:,b].H)/2;target2[a,b]=e*phase/8;target2[b,a]=e*s.conjugate(phase)/8
   check(eq(pc(G(P,z)),target2));check(scalar((p.H*pc(G(P,z))*p)[0],s.Rational(1,2)+e*s.re(phase)/8))
   if e==0:check(not eq(G(P,z),z))
   # phase of writer not erased in *all* state branches; at least one unmatched branch differs for nontrivial phase
   if phase!=1:check(any(not eq(branches[ij],base[ij]) for ij in B if ij[0]!=ij[1]))
   # Keep the matched label register coherent, rather than read/discard it.
   live=Wmatch*y*Wmatch.H; live0=Wmatch*Y*Wmatch.H
   check(eq(Wmatch.H*live*Wmatch,y));check(scalar(s.trace(live),1))
   probe=s.Matrix(3,3,lambda j,k:sum(live[3*i+j,3*i+k] for i in range(9)))
   reduced=s.Matrix(9,9,lambda i,k:sum(live[3*i+j,3*k+j] for j in range(3)))
   check(eq(probe,I/3));check(eq(reduced,X))
   check(eq(live,live0)==eq(y,Y))
   if phase!=1:check(not eq(live,live0))
print('PASS',count,'exact assertions; 72 arms; all nine event probabilities and each matched live state equal; coarse readout phase dependence; individual event phase dependence')
