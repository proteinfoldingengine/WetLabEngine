"""Participation in the unread R27 family. Python 3 + SymPy, assertions enabled."""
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
original=[(1,I),(1,-I),(I,I),(I,-I)]
assert counts(patterns(original))=={2:6,3:4,4:1}
# Independently use the full density supports. Check all profiles, including singletons.
Fs=[dm((state(*p)*87480).expand()) for p in original]
cache={}
for bits in product([0,1],repeat=4):
 R=sum((g for g,c in zip(Fs,bits) if not c),Fs[0]*QQ_I(0))
 cache[bits]=R.rank()
for bits in product([0,1],repeat=4):
 if not any(bits): continue
 possible=all(cache[bits[:j]+(0,)+bits[j+1:]]>cache[bits] for j,c in enumerate(bits) if c)
 assert possible==(bits in patterns(original))
print('Original active counts',counts(patterns(original)),'all 15 nonempty patterns match full densities')
for i in range(4):
 other=[j for j in range(4) if j!=i]
 A=Matrix([row(original[j]) for j in other])
 c=Matrix([row(original[i])])*A.inv()
 assert all(abs(z)==1 for z in c)
 # Affine amplitudes taking the aligned signs on the three other points.
 f=A.inv()*c.H
 values=[abs((Matrix([row(p)])*f)[0])**2 for p in original]
 assert values[i]==9 and sum(values)==12
print('Sharp ratios: largest other/target = 1/9, sum others/target = 1/3')
def circle(t):return (1+I*t)/(1-I*t)
curve=[(circle(Q(t)),circle(Q(t))**2) for t in range(6)]
assert counts(patterns(curve))=={4:15,5:6,6:1}
print('Six-point control',counts(patterns(curve)))
e=symbols('e',real=True)
pts=[(1,1),(I,1),(-1,circle(e)),(-I,-1)]
minors=[factor(Matrix([row(p) for p in trio]).det()) for trio in combinations(pts,3)]
print('Four-point control minors',minors)
for m in minors:
 num,den=m.as_numer_denom()
 assert num.subs(e,0)!=0 or num.diff(e).subs(e,0)!=0
r=simplify((1-circle(e))*(1-conjugate(circle(e)))/4)
assert r==e**2/(1+e**2)
assert (0,0,0,1) in patterns([(a,simplify(b.subs(e,0)) if hasattr(b,'subs') else b) for a,b in pts])
print('Other/target for |1-b|^2:',r,'isolated at zero')
print('PASS')
