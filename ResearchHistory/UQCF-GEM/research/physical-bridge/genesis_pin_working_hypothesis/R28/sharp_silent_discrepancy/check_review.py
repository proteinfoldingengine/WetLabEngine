"""Independent coordinator checks of the complex row forms and exact effect constants."""
import sys
from pathlib import Path
import sympy as s
if not __debug__:raise RuntimeError('enable assertions')
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'intrinsic_relative_rank'))
from inherited import effects,eta,eq
for index,entries in [(3,[(0,1,s.Rational(3,2)),(0,5,eta)]),(7,[(1,3,eta),(3,5,s.Rational(3,2))])]:
 for imaginary in [False,True]:
    H=s.zeros(6)
    for a,b,c in entries:
        val=c*(s.I if a in [0,3] else -s.I) if imaginary else c
        H[a,b]=val
        H[b,a]=s.conjugate(val)
    ix=index+2*int(imaginary)
    eq(effects[ix]-effects[ix+1],H)
print('Four direct 27D effect differences match the two complex null comparisons.')
from near import forms,A,Z,Y,k,D,E,B,al,u,L,m,n,r,dl,dm,dn
# Independently reconstruct both full matrices in their untransformed variables.
# Use an arbitrary rational phase chart, then clear denominators entry by entry.
s0,t=s.symbols('s0 t',real=True)
p=(1+s.I*s0)/(1-s.I*s0)
Q=s.diag(s.conjugate(p),p)
H=s.conjugate(p)*s.Matrix([[t*(A+Z*p**2),B*p**2],[1,t*(D+E*p**2)]])
G=s.Matrix([[r,Y*t],[Y*t,k*t*t]])
for i,expected in enumerate(forms(t,p*p)):
   e=s.eye(expected.rows)
   if i:
     R=U=s.zeros(2,4)
     F=e[:2,:]; V=Q*e[2:,:]
   else:
     R=e[[0,4],:]
     F=e[[1,4],:]; F[1,4]=-s.Rational(3,2)
     U=Q*e[[5,2],:]; V=Q*e[[6,3],:]
   def pair(a,b):return a.H*b+b.H*a
   M=(L+dl*t*t)*R.H*R+(m+dm*t*t)*F.H*F+(n+dn*t*t)*pair(R,F)
   M+=22*R.H*G*R+66*F.H*G*F+21*pair(R,G*F)
   M+=U.H*(G+al*s.eye(2))*U+3*V.H*(G+al*s.eye(2))*V+u*pair(U,V)
   M-=pair(R+F,H.conjugate()*U)+pair(V,H.conjugate()*(R+3*F))
   diff=(M-expected).applyfunc(s.cancel)
   assert diff==s.zeros(M.rows)
   print('All entries verified symbolically for complex phases in dimension',M.rows)
print('Phase chart misses only p=-1, included by continuity.')

# The review's rational separators and independent floating-point controls.
from fractions import Fraction as f
assert 0<f(4,25)<f(9,50)<f(1,5) and f(1,25)<f(3,13)<f(1,4)
assert (f(7,500)<f(1428,10**5)<f('.014280793882093905663343718312')
        <f('.014280793882093905663343718313')<f(14280793882095,10**15)
        <f('.0142807938820961')<f('.0142807938820962')<f(142809,10**7)<f(14281,10**6))
print('Rational threshold and angle separators verified.')
import crosscheck as cp
import numpy as np
from numpy.linalg import norm,matrix_rank
a,b=cp.a,cp.b
D=np.diag([a,b]);X=np.array([[0,1],[1,0]])
W=np.sqrt(D);Wi=np.linalg.inv(W)
def compare(rows):
    A,R,U,B,V,S=rows
    stocks=[(A.T.conj()@A,a),(R.T.conj()@R,a),(B.T.conj()@B,b),(S.T.conj()@S,b),
      (R.T.conj()@S+S.T.conj()@R,0),(U.T.conj()@U+V.T.conj()@V,1),(U.T.conj()@V+V.T.conj()@U,0)]
    count=sum(max(abs(np.trace(v)-t0),abs(np.trace(X@v)))<1e-11 for v,t0 in stocks)
    M=(rows@Wi)[:,[2,0,1],:].transpose(0,2,1).reshape(6,6)
    probs=sum(abs(np.trace((D+t0*X)@(cp.pull(M,E)-cp.pull(np.eye(6),E))))<1e-11
             for E in cp.H for t0 in [-np.sqrt(3)/7,-3/7])
    gram=norm(cp.pull(M,cp.G)-np.eye(2))
    N1=norm((1.5*R+cp.eta*S).T.conj()@A)
    N2=norm((1.5*S+cp.eta*R).T.conj()@B)
    assert matrix_rank(M)==6 and norm(rows[:3,2,:])==0
    out=(int(probs),int(count),bool(gram<1e-11),bool(N1<1e-11),bool(N2<1e-11))
    print('Rank 6 silent (probabilities, stocks, Gram, first and second nulls)',out)
    return out
p0=cp.rows@W
assert compare(p0)==(30,7,True,True,True)
p1=p0.copy();p1[2,1,0]*=-1
assert compare(p1)==(22,6,True,True,True)
p2=p0.copy();p2[3]=np.outer(cp.b3,[0,np.sqrt(b)])
assert compare(p2)==(26,7,False,True,False)
p3=p0.copy();p3[3]=np.outer(cp.b3,cp.v3.conj())
assert compare(p3)==(22,7,True,True,False)
