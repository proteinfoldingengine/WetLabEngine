"""Shared capacity test. Python 3, NumPy and SymPy. Run with assertions enabled."""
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
r0=Q(3,5)+I*Q(4,5)
points=list(product([1,I,r0],[I,-I]))
left=[0,1,2,3];right=[0,1,4,5]
fs=[dm((state(*pt)*87480).expand()) for pt in points]
def add(indices):return sum((fs[j] for j in indices),fs[0]*QQ_I(0))
S=add([0,1]); L=add(left); R=add(right); T=add(range(6))
def ker(m):return m.nullspace(divide_last=True).transpose()
def proj(m):return m* (adj(m)*m).inv()*adj(m)
def col(m,j):return m.extract(list(range(m.shape[0])),[j])
def tr(m):return QQ_I.to_sympy(sum((m[i,i].element for i in range(81)),QQ_I(0)))
def zero(m):return m.is_zero_matrix
Id=dm(eye(81))
assert [x.rank() for x in [S,S+fs[2],S+fs[4],L,R,T]]==[62,65,65,65,65,65]
for j in [0,1]:
 A=fs[2+j]-fs[j]; B=fs[4+j]-fs[j]
 assert A.rank()==B.rank()==42
 assert zero(B*B*QQ_I(5)-A*A*QQ_I(2))
 print('Sign',j,'difference rank 42, squared differences ratio 2/5')
# u in joint support but perpendicular to shared support, w outside joint support.
N=ker(S); W0=ker(T)
v=next(col(N,i) for i in range(N.shape[1]) if not zero(T*col(N,i)))
u=v-proj(W0)*v
w=col(W0,0)
assert not zero(u) and zero(S*u) and zero(adj(W0)*u) and zero(T*w)
H=proj(u)
# E fixed by shared densities and supported in the shared span.
e=ker((fs[0]-Id*QQ_I(216)).vstack(fs[1]))
E=proj(e)
assert e.shape==(81,12) and zero(E*H) and zero(E*W0)
assert all(zero(E*f-f*E) for f in fs[:2])
print('Shared phase projector rank 12, movable projector rank 1')
def terms(A,B):
 assert zero(E*A*H) and zero(E*B*H)
 return (tr(A*H*B),tr(A*H*B*H),tr(A*E*B),tr(A*E*B*E))
rows=[terms(fs[i],fs[j]) for i,j in product((2,3),(4,5))]
from sympy import re,im
p,q,r,s=rows[0]
b0=rows[1][0]
m=(p+b0)/2
# Pick a point on the circle cancelling the mean change across the two signs.
k=Q(31,10)
d=simplify(2*(re(m)+k*im(m))/(q*(1+k*k)))
alpha=d*(-1+I*k)
loss=simplify(1-abs(1+alpha)**2)
delta=simplify((2*re(alpha*p)+abs(alpha)**2*q)/(2*(r-s)))
assert 0<loss<1 and 0<delta<2
print('Plane compression',1+alpha,'lost squared modulus',loss)
print('Correction 1-cos(phi)',delta)
for p0,q0,r0,s0 in rows:
 assert im(r0)==0 and im(s0)==0
 assert simplify(2*re(alpha*p0)+abs(alpha)**2*q0-2*delta*(r0-s0))==0
print('All four cross-overlap changes exactly zero.')
# Independent floating-point replay. Analytic rank argument in report.
import numpy as np
def array(g):return np.array(g.to_Matrix().tolist(),dtype=complex)
u0,w0=[array(g)/np.linalg.norm(array(g)) for g in [u,w]]
t=complex(1+alpha); b=np.sqrt(float(loss))
z=complex(1-delta+I*sqrt(delta*(2-delta)))
unitary=(np.eye(81)+(t-1)*array(H)+(t.conjugate()-1)*(w0@w0.conj().T)
   +b*(w0@u0.conj().T-u0@w0.conj().T)+(z-1)*array(E))
assert np.linalg.norm(unitary.conj().T@unitary-np.eye(81))<1e-12
D=np.array([array(f) for f in fs])/87480
alt=D.copy()
alt[4:]=unitary@D[4:]@unitary.conj().T
assert np.linalg.norm(D[:2]-unitary@D[:2]@unitary.conj().T)<1e-12
def gram(A):return np.einsum('ijk,lkj->il',A,A)
def ranks(A):
 return [int(np.linalg.matrix_rank(A[xs].sum(axis=0),tol=1e-10)) for xs in (left,right,list(range(6)))]
def alignment(A):
 x,y=[(A[j]-A[0])@(A[j]-A[0]) for j in [2,4]]
 return np.vdot(x,y).real/(np.linalg.norm(x)*np.linalg.norm(y))
assert np.max(np.abs(gram(D)-gram(alt)))<1e-12
assert ranks(D)==[65,65,65] and ranks(alt)==[65,65,66]
assert alignment(alt)<1-1e-10
print('Numerical replay: all 15 overlaps agree to 1e-12.')
print('Ranks',ranks(D),'->',ranks(alt))
print('Three-state alignment %.12f -> %.12f'%(alignment(D),alignment(alt)))
for i in [2,3]:
 for j in [4,5]:
  def dist(A):return np.abs(np.linalg.eigvalsh(A[i]-A[j])).sum()/2
  print('Trace distance %d,%d %.12f -> %.12f'%(i,j,dist(D),dist(alt)))
print('PASS')
