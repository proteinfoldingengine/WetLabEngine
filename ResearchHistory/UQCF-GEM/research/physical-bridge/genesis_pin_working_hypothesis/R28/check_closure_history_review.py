"""Coordinator rational cross-check of Grok ref222 clarifications; not separate external review."""
from fractions import Fraction as F
from itertools import product
import json
I=((F(1),F(0),F(0)),(F(0),F(1),F(0)),(F(0),F(0),F(1)))
zero=tuple(tuple(F(0) for _ in range(3)) for _ in range(3))
def add(A,B): return tuple(tuple(a+b for a,b in zip(ar,br)) for ar,br in zip(A,B))
def scale(c,A): return tuple(tuple(c*a for a in ar) for ar in A)
def minus(A,B): return add(A,scale(-1,B))
def mm(A,B): return tuple(tuple(sum(a*b for a,b in zip(ar,bc)) for bc in zip(*B)) for ar in A)
def T(A): return tuple(zip(*A))
def outer(v): return tuple(tuple(a*b for b in v) for a in v)
def trace(A): return sum(A[i][i] for i in range(3))
z,x,u=I
P0=minus(I,outer(z));P1=minus(I,scale(F(1,2),outer((1,1,0))));P2=minus(I,scale(F(1,3),outer((1,1,1))))
K=(minus(I,P0),mm(minus(I,P1),P0),mm(minus(I,P2),mm(P1,P0)),mm(minus(I,P0),mm(P2,mm(P1,P0))),mm(P0,mm(P2,mm(P1,P0))))
def apply(ks,A):
 out=zero
 for k in ks: out=add(out,mm(mm(k,A),T(k)))
 return out
def dual(ks,A): return apply(tuple(T(k) for k in ks),A)
assert dual(K,I)==I
C=dual((K[4],),I);G=dual((K[2],),I);assert G==scale(F(1,3),outer(u))
A=dual(K,P0);B=minus(scale(F(7,8),P0),A)
det=lambda A:A[1][1]*A[2][2]-A[1][2]*A[2][1]
assert det(B)==F(5,576) and B[1][1]==F(3,8)
assert det(C)==F(1,9) and det(minus(P0,C))==F(11,36)
M=(K[:4],K[4:])
sharp=[];scores={};pos=F(0);neg=F(0)
for n in range(1,9):
 count=0;total=F(0)
 for w in product((0,1),repeat=n):
  a=outer(x)
  for b in w: a=apply(M[b],a)
  p=trace(a);total+=p
  assert p>=F(1,4**n)
  if w[-1]==1: assert p==F(1,4**n)
  else: assert p>F(1,4**n)
  count+=p==F(1,4**n)
  if n==3:
   s=F(162,89)*(w[0]-5*w[1]+6*w[2])
   scores[''.join(map(str,w))]=[str(p),str(s)]
   if s>0:pos+=p*s
   if s<0:neg-=p*s
 assert total==1 and count==2**(n-1)
 sharp.append(count)
assert pos==neg==F(2187,2848)
swap=((0,1,0),(1,0,0),(0,0,1))
Cmod=mm(T(swap),mm(C,swap)); assert Cmod[1][1]==0 and Cmod[2][2]==F(5,9)
print(json.dumps(dict(sharp_words_ending_1=sharp,signed_scores=scores,positive_part_expectation=str(pos),negative_part_expectation=str(neg),rational_contraction_det=str(det(B)),C_det=str(det(C)),Q_minus_C_det=str(det(minus(P0,C))),modified_closure_on_x=str(Cmod[1][1]),modified_closure_on_u=str(Cmod[2][2])),indent=2,sort_keys=True))
