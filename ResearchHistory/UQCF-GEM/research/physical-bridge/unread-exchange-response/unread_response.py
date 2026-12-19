"""Exact unread R27 statistical test. Python 3, SymPy, assertions enabled."""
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
def red(r,d):return sum((r[j::d,j::d] for j in range(d)),zeros(r.rows//d))
def tail(r,d):return sum((r[j:j+d,j:j+d] for j in range(0,r.rows,d)),zeros(d))
def apply(r,phase=-1,shift=0):
 # phase acts on antisymmetric difference; zero phase amplitude not used
 x,u,z=[(l+shift)%3 for l in (1,2,0)]
 i,j=idx(u,x,z,0),idx(z,x,u,0)
 U=eye(81)
 for k in range(3):
  v=eye(81)[:,i+k]-eye(81)[:,j+k]
  U+=(phase-1)*v*v.H/2
 return (U*r*U.H).applyfunc(lambda x:x.expand())
bell=eye(3).reshape(9,1)
S=Matrix(9,9,lambda i,j:int(i==3*(j%3)+j//3))
def stats(r):
 pair=tail(r,9)
 return [trace(r), (bell.T*pair*bell)[0]/3,trace(S*pair),red(pair,3)==zeros(3),pair==zeros(9)]

# Replay R25 writer in the orthonormal Hermitian operator slots.
# Optional argument: path to the pinned four_arm.py for source cross-check.
import sys,runpy
F=[eye(3)/sqrt(3),Matrix.diag(1,-1,0)/sqrt(2),Matrix.diag(1,1,-2)/sqrt(6)]
for i,j in [(0,1),(0,2),(1,2)]:
 E=eye(3)[:,i]*eye(3)[j,:]
 F.extend([(E+E.T)/sqrt(2),I*(E-E.T)/sqrt(2)])
V=Matrix.vstack(sqrt(Q(8,3))*F[0],*(f/sqrt(24) for f in F[1:]))
assert V.H*V==eye(3)
As=Matrix.diag(*[eye(3) if f.T==-f else zeros(3) for f in F])
Sc=Matrix.diag(eye(3),zeros(24))
Bs=eye(27)-Sc-As
if len(sys.argv)>1:
 assert runpy.run_path(sys.argv[1])['make_writer']()==(V,Sc,As,Bs)
 print('Pinned make_writer matched.')
# Build the joint read of relay.run by applying its reshape to all nine columns.
P=V*V.H
cols=[]
for j in range(9):
 y=V*eye(9)[:,j].reshape(3,3)
 m=Matrix(27,3,lambda r,k:y[3*(r//3)+k,r%3])
 cols.append((P*m).reshape(81,1))
L=Matrix.hstack(*cols)
effect=L.H*L
assert effect==Q(221,288)*eye(9)+Q(7,96)*S
# Direct compression of the old token slots to every monomial coefficient.
change=Matrix.hstack(*(f.reshape(9,1) for f in F))
assert change.H*change==eye(9)
for a,b in product([1,I],[I,-I]):
 stack=(Sc+a*As+b*Bs)*V
 blocks=change*stack.reshape(9,9)
 W=zeros(81,36)
 for i,j,k,l in product(range(3),repeat=4):
  # 3 |token><token| tensor I, with a normalized Bell spectator.
  for s in range(9):
   entry=blocks[s,3*k+l]
   if entry==0:continue
   t1=[(i,j,6)]+([(t,t,-1) for t in range(3)] if i==j else [])
   h,g=divmod(s,3)
   t2=[(g,h,6)]+([(t,t,-1) for t in range(3)] if h==g else [])
   for u,v,c in t1:
    for r,t,d in t2:
     W[idx(i,j,k,l),n(u,v,r,t)]+=c*d*entry*sqrt(5832)/(9*sqrt(3))
 assert (W-coefficients(a,b)).applyfunc(lambda z:z.expand())==zeros(81,36)
print('All four raw token contractions agree with Haar polynomial coefficients.')
# A nonidentity controlled phase on the scalar token sector (comparison only).
s=eye(3).reshape(9,1)
quiet=eye(81)-2*kron(s*s.H/3,eye(3)[:,0]*eye(3)[0,:],eye(3))
assert quiet.H*quiet==eye(81)
for a in (1,I):
 X,Y=state(a,I),state(a,-I)
 D=X-Y
 assert red(D,9)==zeros(9) and tail(D,9)==zeros(9)
 assert red(D,3)!=zeros(27)
 assert stats(X)[1]==stats(Y)[1]==Q(8,9)
 assert tail(quiet*D*quiet.H,9)==zeros(9)
 assert quiet*X*quiet.H!=X
 # Product of matched marginals is the same source for either sign.
 assert kron(red(X,9),tail(X,9))==kron(red(Y,9),tail(Y,9))
 averages={}
 for phase in (1,I,-1,-I):
  pair=tail(apply(D,phase),9)
  assert red(pair,3)==zeros(3) and tail(pair,3)==zeros(3)
  assert red(tail(apply(X,phase),9),3)==eye(3)/3
  assert pair[0,4]==(I*(1-phase)/135).expand()
  gap=(bell.T*pair*bell)[0]/3
  joint=trace(effect*pair)
  sine={1:0,I:1,-1:0,-I:-1}[phase]
  assert gap==Q(28,1215)*sine
  assert joint==(-Q(7,38880)*sine if a==1 else 0)
  rotated=[tail(apply(D,phase,h),9) for h in range(3)]
  assert all(trace(effect*r)==joint and (bell.T*r*bell)[0]/3==gap for r in rotated)
  averages[phase]=sum(rotated,zeros(9))/3
  assert (pair==zeros(9))==(phase==1)
  print('a',a,'phase',phase,'Bell',gap,'second writer joint',joint,'00,11',pair[0,4])
 assert averages[-1]==zeros(9) and averages[I]==-averages[-I]!=zeros(9)
 print('Cyclic frame average and balanced phase controls passed')
print('PASS')
