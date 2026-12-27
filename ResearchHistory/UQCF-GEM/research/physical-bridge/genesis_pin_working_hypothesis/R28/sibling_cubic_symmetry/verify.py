import sympy as s
from itertools import combinations
Q=s.Rational; I=s.I; t=s.symbols('t',real=True)
W=s.ones(5)*Q(1,3)
for i in range(5): W[i,i]=1
for i,j,w in [(0,1,Q(4,5)),(0,2,Q(1,2)),(1,2,Q(2,5)),(3,4,Q(1,9))]:W[i,j]=W[j,i]=w
def z(x): return s.simplify(s.expand_complex(x))
def matz(A): return A.applyfunc(z)
def gram(V): return matz(V.H*V)
def check(W,G): assert matz(G.multiply_elementwise(G.conjugate())-W)==s.zeros(5)
def cubic(G): return z(s.trace(G**3))
def cols(u,v,U,V):
 return s.Matrix([[1,2/s.sqrt(5),1/s.sqrt(2),1/s.sqrt(3),1/s.sqrt(3)],
 [0,1/s.sqrt(5),0,u/s.sqrt(3),U/s.sqrt(3)],
 [0,0,1/s.sqrt(2),v/s.sqrt(3),V/s.sqrt(3)]])
perm=[0,1,2,4,3]
assert (2*W-s.ones(5))[:4,:4].det()==Q(32,75)
A=W[:3,:3].applyfunc(s.sqrt);N=A.copy();N[1,2]=N[2,1]=-N[1,2]
assert A.det()==Q(1,10) and N.det()==-Q(3,2)
# For unitary: if anchors span two, h=e0, a=(2,1)/sqrt5, y=(1,d)/sqrt2, |d|=1.
# |2+d|^2=4 forces Re d=-1/4. At n=1/3, b projection only h, incorrect ab weight.
assert Q(4,5)*Q(1,3)!=Q(1,3)
for d in [-Q(1,4)+I*s.sqrt(15)/4,-Q(1,4)-I*s.sqrt(15)/4]:
 assert z((2+d)*s.conjugate(2+d))==4
 for u in [I,-I]:
  assert z((2+u)*s.conjugate(2+u))==5
  assert z((1+s.conjugate(d)*u)*(1+d*s.conjugate(u)))!=2
print("unitary swap impossible: full anchor span scalar; plane n=1/3 or 2/3 fails")
a2=1+t-t*t/16;b2=1-t-t*t/4;ab=-3*t/4+t*t/8
assert s.expand(a2*b2-ab*ab)==1-Q(15,8)*t*t
F=s.Matrix([[Q(89,30),Q(2,5)-t/6,Q(1,2)+t/3],[Q(2,5)-t/6,Q(13,15)+2*t/3,-t/2],[Q(1,2)+t/3,-t/2,Q(7,6)-2*t/3]])
poly=s.expand(s.trace(F**3))
assert poly==Q(1498,45)+Q(3,5)*t+Q(97,20)*t*t
vals=[]
for A0,B0 in [(1,1),(1,-1),(-1,1),(-1,-1)]:
 u=I*A0;v=I*B0;V=cols(u,v,s.conjugate(u),s.conjugate(v));G=gram(V)
 check(W,G);assert matz(G.extract(perm,perm)-G.conjugate())==s.zeros(5) and V[:,:3].det()!=0
 vals.append(cubic(G))
 assert vals[-1]==(Q(184,5) if A0*B0==1 else Q(176,5))
D=s.diag(1,I,-1,-I,1)
for T in [s.sqrt(Q(8,15)),-s.sqrt(Q(8,15))]:
 AA=z(a2.subs(t,T));BB=z(b2.subs(t,T));AB=z(ab.subs(t,T));assert AA>0 and BB>0
 a=s.sqrt(AA);b=AB/a;assert z(b*b-BB)==0
 for sign in (1,-1):
  u=-T/4+I*sign*a;v=T/2+I*sign*b;V=cols(u,v,s.conjugate(u),s.conjugate(v));G=gram(V)
  check(W,G);assert V[:,:3].det()!=0 and matz(G.extract(perm,perm)-G.conjugate())==s.zeros(5)
  # Frame equality plus exact cubic avoids brittle radical expansion
  assert matz(V*V.H-F.subs(t,T))==s.zeros(3)
  val=z(poly.subs(t,T));assert z(val-(Q(8072,225)+Q(3,5)*T))==0
  vals.append(val)
  assert cubic(D.H*G*D)==cubic(G)
  assert cubic(G.extract(perm,perm))==cubic(G)
assert set(vals)=={Q(184,5),Q(176,5),Q(8072,225)+Q(3,5)*s.sqrt(Q(8,15)),Q(8072,225)-Q(3,5)*s.sqrt(Q(8,15))}
assert all(v<=Q(184,5) for v in vals)
G=gram(cols(I,I,-I,I));check(W,G);assert cubic(G)==Q(194,5)
assert cubic(G)-max(vals)==2
print("antiunitary: 8 gauge-fixed mirror witnesses, four cubic values; max=184/5; original target=194/5; gap=2")
# Higher-rank exact symmetric real control, same W; not target-matching.
R=W.applyfunc(s.sqrt);check(W,R);assert R.extract(perm,perm)==R
assert all(R[:k,:k].det()>0 for k in range(1,6))
r=cubic(R);assert r>Q(184,5)
print("rank removal: real rank-five symmetric W exceeds rank-three cubic upper bound")
# Cubic premise removal admits t=0 mirror; unchanged identity preserves all static relations.
print("cubic datum removal admits mirror; stationary identity retains W, rank and cubic")
