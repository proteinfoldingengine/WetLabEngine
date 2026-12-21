"""Exact bounded author controls; see frozen CLOSURE_TERMINAL_CARRIER_SCOPE.md."""
import itertools,json,sympy as s
R=s.Rational
I=s.eye(3)
z,x,u=[I[:,j] for j in range(3)]
P=lambda v:v*v.H
Z,X,U=map(P,(z,x,u))
Q=I-Z; S=I-U; t=z+x
p0=Q; p1=I-P(t)/2; p2=I-P(t+u)/3
K=(I-p0,(I-p1)*p0,(I-p2)*p1*p0,(I-p0)*p2*p1*p0,p0*p2*p1*p0)
classes=(K[:4],K[4:])
G=K[2].H*K[2]; C=K[4].H*K[4]
ap=lambda ks,r:sum((k*r*k.H for k in ks),s.zeros(3))
du=lambda ks,e:sum((k.H*e*k for k in ks),s.zeros(3))
count=0
def eq(a,b):
 global count
 d=a-b
 assert (d==s.zeros(*d.shape) if isinstance(d,s.MatrixBase) else s.simplify(d)==0),(a,b)
 count+=1
def yes(a):
 global count
 assert bool(a),a
 count+=1
eq(du(K,I),I);eq(G,U/3)
eq(K[1]*x,t/2);eq(K[1]*t,t/2)
eq(K[3]*x,-z/2);eq(K[3]*t,-z/2)
eq(K[4]*x,x/2);eq(K[4]*t,x/2)
eq(K[4]*z,s.zeros(3,1));eq(K[2]*x,s.zeros(3,1))
eq(du(classes[0],U),U/9);eq(du(classes[1],U),4*U/9)
for k in K: eq(U*k*S,s.zeros(3))
for k in classes[1]: eq(Z*k,s.zeros(3))
# Named silent input class: exact diagonal mixed control as well as a
# coherent representative with the same x population (not a claim about
# which of these states original software actually prepared).
quiet_named=R(5,11)*Z+R(6,11)*X
quiet_coherent=P(s.sqrt(R(5,11))*z+s.I*s.sqrt(R(6,11))*x)
for rho in [quiet_named,quiet_coherent]:
 eq(s.trace(G*rho),0);eq(s.trace(C*rho),R(3,22))
# complex valid input contrasts; direct linear basis test below covers all.
states=[P(z),P(x),P(u),I/3,P((x+s.I*u)/s.sqrt(2)),P((z+u)/s.sqrt(2)),quiet_named,quiet_coherent]
units=[I[:,j]*I[:,k].H for j in range(3) for k in range(3)]
front={():[X,quiet_named,quiet_coherent,I,*units]}
weights={}; effects={}
rows=[]
for n in range(1,7):
 new={}
 for w,matrices in front.items():
  for b in (0,1): new[w+(b,)]=[ap(classes[b],m) for m in matrices]
 front=new
 total=s.zeros(3)
 for w,(sx,sn,sc,out,*unit_out) in front.items():
  silent=X if w[-1] else S
  allowed=Q if w[-1] else I
  eq(silent*sx*silent,sx);eq(sx.rank(),silent.rank())
  for v in (sn,sc): eq(silent*v*silent,v);eq(v.rank(),silent.rank())
  eq(allowed*out*allowed,out)
  # Projection derived as accessible output support minus silent support.
  eq(allowed-silent,U)
  F=U
  for b in reversed(w): F=du(classes[b],F)
  weight=R(1,9)**w.count(0)*R(4,9)**w.count(1)
  eq(F,weight*U)
  for m,mo in zip(units,unit_out):
   eq(s.trace(U*mo),s.trace(F*m))
  for rho in states:
   # directly form output for each valid density; compare terminal projection
   out_r=rho
   for b in w: out_r=ap(classes[b],out_r)
   eq(s.trace(U*out_r),weight*s.trace(U*rho))
  weights[w]=weight;effects[w]=F
  total+=F
 eq(total,R(5,9)**n*U)
 # ignoring history is the same bound via full channel
 f=U
 for _ in range(n): f=du(K,f)
 eq(f,total)
 rows.append(dict(depth=n,words=len(front),max_effect_factor=str(total[2,2]),relative_to_G=str(3*total[2,2])))
# Every deterministic prefix-free terminal policy through depth 3 (stop,
# discard, or recurse; no terminal at root) and corresponding weighted bound.
def policies(w):
 if len(w)==3:return [frozenset(),frozenset((w,))]
 return [frozenset((w,))]+[a|b for a in policies(w+(0,)) for b in policies(w+(1,))]
pols=[a|b for a in policies((0,)) for b in policies((1,))]
yes(len(set(pols))==len(pols))
mx=0
for pol in pols:
 assert all(not (a!=b and b[:len(a)]==a) for a in pol for b in pol)
 count+=1
 f=sum((effects[w] for w in pol),s.zeros(3))
 wgt=sum((weights[w] for w in pol),R(0))
 eq(f,wgt*U);yes(0<=wgt<=R(5,9));mx=max(mx,wgt)
eq(mx,R(5,9))
# n=1 reproduction and depth-2 impossibility; existing G as terminal probe.
eq(du(K,R(3,5)*U),G)
yes(R(5,9)**2<R(1,3));eq(du(K,G),R(5,27)*U)
# G-silent z by itself is insufficient: a closure-only first click is silent on
# z but responds to x; x is the useful quiet support witness.
eq(s.trace(C*Z),0);eq(s.trace(C*X),R(1,4))
# Fine G retained at the first use preserves original positive event probability.
eq(du((K[2],),I),G)
# Identity leaves U unchanged; a supplied swap destroys fixed quiet invariance.
eq(du((I,),U),U)
swap=Z+x*u.H+u*x.H
eq(swap.H*swap,I);eq(s.trace(du(tuple(k*swap for k in K),U)*X),R(5,9))
# joint unitary coordinate covariance (including complex rephasing)
V=s.Matrix([[0,0,s.I],[1,0,0],[0,1,0]])
eq(V.H*V,I)
for j,ks in enumerate(classes):
 eq(du(tuple(V*k*V.H for k in ks),V*U*V.H),R(4 if j else 1,9)*V*U*V.H)
# Relabel the two symbols, maintaining associations, and check weights.
for w,a in weights.items():eq(a,R(1,9)**w.count(0)*R(4,9)**w.count(1))
print(json.dumps(dict(checks=count,levels=rows,terminal_policies_depth_3=len(pols),policy_max=str(mx),named_silent_x_mass="6/11",one_step_G_rescale="3/5",fine_G="1/3",identity="1",changed_instrument_quiet_false_response="5/9",unitary_covariance=True),indent=2,sort_keys=True))
