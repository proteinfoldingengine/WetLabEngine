"""Overlapping R27 dependencies. Exact arithmetic. Python 3 + SymPy, assertions on."""
from sympy import simplify
from sympy import Poly
from sympy import I,eye,zeros,Matrix,Rational as Q,kronecker_product as kron,sqrt,trace
from itertools import product
from math import factorial
# token matrix units (ij), pointer and spectator (k,l)
def idx(i,j,k,l):return 27*i+9*j+3*k+l
M=zeros(36)
pairs=[(i,j) for i in range(3) for j in range(i,3)]
def n(i,j,k,l):return 6*pairs.index(tuple(sorted([i,k])))+pairs.index(tuple(sorted([j,l])))
for i,j,k,l in product(range(3),repeat=4):
 for a,b,c,d in product(range(3),repeat=4):
  L=[i,k,b,d];R=[j,l,a,c]
  if sorted(L)==sorted(R):
   num=1
   for t in range(3):num*=factorial(L.count(t))
   M[n(i,j,k,l),n(a,b,c,d)]=Q(num,360)
def coefficients(a,b):
 W=zeros(81,36)
 for i,j,k,l in product(range(3),repeat=4):
  for m,f in [(n(i,j,k,l),3*(a+b)),(n(i,j,l,k),3*(b-a))]:
   W[idx(i,j,k,l),m]+=6*f
  for s in range(3):
   if k==l:W[idx(i,j,k,l),n(i,j,s,s)]+=6*(8-2*b)
   if i==j:
    W[idx(i,j,k,l),n(s,s,k,l)]-=3*(a+b)
    W[idx(i,j,k,l),n(s,s,l,k)]-=3*(b-a)
    if k==l:
     for t in range(3):W[idx(i,j,k,l),n(s,s,t,t)]-=8-2*b
 return W
def state(a,b):
 W=coefficients(a,b)
 rho=(W*M*W.H/5832).applyfunc(lambda x:x.expand())
 assert trace(rho)==1
 return rho
from sympy import QQ_I, symbols, simplify, expand, factor, conjugate
from itertools import combinations
def dm(m):return m.to_DM().convert_to(QQ_I)
def adj(m):return dm(m.to_Matrix().H)
# Check affine structure and normalization on the entire two-phase domain.
a,b=symbols('a b')
U=coefficients(0,0)
V=coefficients(1,0)-U
W=coefficients(0,1)-U
assert coefficients(a,b)==U+a*V+b*W
J=[dm(g) for g in [U,V,W]]
assert dm(M).rank()==36
def inner(g,h):
 t=g*dm(M)*adj(h)
 return QQ_I.to_sympy(sum((t[i,i].element for i in range(81)),QQ_I(0)))
gram=Matrix(3,3,lambda i,j:inner(J[i],J[j]))
assert gram.is_diagonal() and trace(gram)==5832
print('Amplitude traces',gram.diagonal(),'sum 5832')
G=J[0].hstack(*J[1:])
K=G.nullspace(divide_last=True)
assert K.shape==(43,108)
parts=[K.extract(list(range(43)),list(range(j,j+36))) for j in (0,36,72)]
D=parts[0].vstack(*parts[1:])
h=D.nullspace(divide_last=True)
assert h.shape==(3,36) and h.rank()==3
assert all((t*h.transpose()).is_zero_matrix for t in parts)
assert (h*dm(M)*adj(h)).rank()==3
print('Combined rank',G.rank(),'common amplitude dimension',h.shape[0])
# Derive the exact profile patterns from affine rank.
def row(p):return [1,*p]
def rank(ps):return Matrix([row(p) for p in ps]).rank() if ps else 0
def patterns(ps):
 out=[]
 for bits in product([0,1],repeat=len(ps)):
  if not any(bits):continue
  silent=[p for p,c in zip(ps,bits) if not c]
  if all(rank(silent+[p])>rank(silent) for p,c in zip(ps,bits) if c):
   out.append(bits)
 return out
def counts(ls):return {s:sum(sum(p)==s for p in ls) for s in sorted(set(map(sum,ls)))}
from functools import lru_cache
def profile(points,alpha,beta,gamma):
 return [simplify(abs(alpha+beta*a+gamma*b)**2) for a,b in points]
def test(points,left,right):
 # Local lists include zero. Compare to the common-profile condition.
 possible=set(patterns(points))
 def allowed(indices):
  return set(patterns([points[i] for i in indices]))|{(0,)*len(indices)}
 l=allowed(left);r=allowed(right)
 local={t for t in product([0,1],repeat=len(points)) if any(t)
        and tuple(t[j] for j in left) in l and tuple(t[j] for j in right) in r}
 assert possible<=local
 print('Local vs joint nonempty',len(local),len(possible),'joint counts',counts(possible))
 return possible,local
# S+, S-, L+, L-, R+, R-
r0=Q(3,5)+I*Q(4,5)
points=list(product([1,I,r0],[I,-I]))
left=[0,1,2,3];right=[0,1,4,5]
joint,local=test(points,left,right)
assert (0,0,1,1,0,0) in local-joint
assert (1,1,1,1,0,0) in joint
assert all(sum(t[:4])>=2 and sum(t[:2]+t[4:])>=2 for t in joint)
assert all(t[4:]==(1,1) for t in joint if t[:2]==(0,0))
assert len(local-joint)==19 and counts(joint)=={3:2,4:9,5:6,6:1}
assert profile(points,-1,1,0)==[0,0,2,2,Q(4,5),Q(4,5)]
assert profile(points,-r0,1,0)[4:]==[0,0]
# Common zero implies proportional vector amplitudes, for both signs.
for sign in [I,-I]:
 assert (coefficients(r0,sign)-coefficients(1,sign)
         -(r0-1)/(I-1)*(coefficients(I,sign)-coefficients(1,sign))).expand()==zeros(81,36)
assert all((coefficients(a,I)-coefficients(a,-I)-2*I*W).expand()==zeros(81,36) for a in (1,I,r0))
print('Shared silence profile ratio',profile(points,-1,1,0))
# Direct check via ranges of the six full densities.
fs=[dm((state(*pt)*87480).expand()) for pt in points]
@lru_cache(None)
def support(mask):
 return sum((f for j,f in enumerate(fs) if mask[j]==0),fs[0]*QQ_I(0)).rank()
for mask in product([0,1],repeat=6):
 if not any(mask): continue
 ok=all(support(mask[:j]+(0,)+mask[j+1:])>support(mask) for j in range(6) if mask[j])
 assert ok==(mask in joint)
print('All 63 nonempty patterns match the full density test.')
# Two three-point minimal dependencies can overlap without requiring activity.
cross=[(1,1),(I,1),(-I,1),(1,I),(1,-I)]
C,_=test(cross,[0,1,2],[0,3,4])
assert profile(cross,-1,1,0)==[0,2,2,0,0] and (0,1,1,0,0) in C
for tri in [cross[:3],cross[:1]+cross[3:]]:
 assert rank(tri)==2 and all(rank(s)==2 for s in combinations(tri,2))
print('Crossed triples: right entirely silent, left two active.')
# Rotate only the right quartet, fixing both shared states pointwise.
# F are scaled by 87480. Work exactly over Gaussian rationals.
def add(indices):return sum((fs[j] for j in indices),fs[0]*QQ_I(0))
S=add([0,1]); L=add(left); R=add(right); T=add(range(6))
assert [z.rank() for z in (S,L,R,T)]==[62,65,65,65]
def col(m,k):return m.extract(list(range(m.shape[0])),[k])
null=S.nullspace(divide_last=True).transpose()
v=next(col(null,i) for i in range(null.shape[1]) if not (T*col(null,i)).is_zero_matrix)
w=col(T.nullspace(divide_last=True).transpose(),0)
v=v-w*(adj(w)*v)*(adj(w)*w).inv()
assert (S*v).is_zero_matrix and (adj(w)*v).is_zero_matrix
assert all(not (m*v).is_zero_matrix for m in fs[2:])
K=w*adj(v)-v*adj(w)
D=(adj(w)*w)*(adj(v)*v)
Id=dm(eye(81))
U=Id+(K+K*K)*(QQ_I(2)/(QQ_I(1)+D[0,0].element))
assert (adj(U)*U-Id).is_zero_matrix
assert all((U*m-m).is_zero_matrix for m in fs[:2])
rr=[U*m*adj(U) for m in fs[4:]]
witness=U*w
assert all((m*witness).is_zero_matrix for m in fs[:2]+rr)
assert all(not (m*witness).is_zero_matrix for m in fs[2:4])
assert (S+rr[0]+rr[1]).rank()==65
assert (L+rr[0]+rr[1]).rank()==66
print('Support ranks shared, left, right, union: 62 65 65 65 -> 62 65 65 66')
print('Right rotated. Both shared matrices fixed. Left-only profile verified.')
print('PASS')
