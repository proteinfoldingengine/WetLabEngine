"""Exact reconstruction of all 48 named PR365 first_hit_history inputs; no samples."""
import json, hashlib, sys
from pathlib import Path
from collections import Counter
import sympy as s
R=s.Rational
I=s.eye(3)
z,x,u=(I[:,j] for j in range(3))
P=lambda v:v*v.H
sim=lambda m:m.applyfunc(s.simplify) if isinstance(m,s.MatrixBase) else s.simplify(m)
tr=lambda E,r:sim(s.trace(E*r))
n1=(z+x)/s.sqrt(2)
n2=(z+x+u)/s.sqrt(3)
d=(x+u)/s.sqrt(2)
p0=I-P(z);p1=I-P(n1);p2=I-P(n2)
legs=[I-p0,(I-p1)*p0,(I-p2)*p1*p0,(I-p0)*p2*p1*p0,p0*p2*p1*p0]
G=legs[2].H*legs[2];C=legs[4].H*legs[4]
N=tuple(k for j,k in enumerate(legs) if j!=2)
M=tuple(legs)
def apply(K,r):return sim(sum((k*r*k.H for k in K),s.zeros(3)))
def dual(K,E):return sim(sum((k.H*E*k for k in K),s.zeros(3)))
def history(K):return (C,dual(K,C),dual(K,dual(K,C)))
E=history(N);F=history(M)
n=0
def eq(a,b):
 global n
 e=sim(a-b)
 assert (e==s.zeros(*e.shape) if isinstance(e,s.MatrixBase) else e==0),(a,b,e)
 n+=1
def yes(a):
 global n
 assert bool(a),a
 n+=1
def trans(a,b):
 c=(a.H*b)[0];w=sim((b-c*a)/s.sqrt(1-c*c))
 A=sim(I+(c-1)*(P(a)+P(w))+s.sqrt(1-c*c)*(w*a.H-a*w.H))
 eq(A.H*A,I);eq(A*a,b)
 return A
routes=dict(archived=(trans(n1,z),trans(n2,z),I),
            partial=(I,trans(d,x),trans(d,x)),
            optimal=(trans(d,u),trans(d,x),trans(d,x)),
            idle=(trans(d,x),)*3)
rays=dict(focus=(x+z)/s.sqrt(2),quiet_inside=d,quiet_perp=(z+u)/s.sqrt(2))
pair=[x,u]
T=s.Matrix([[9,-s.sqrt(12)],[-s.sqrt(12),5]])/14
Talt=s.Matrix([[9,-6],[-6,5]])/14
cases=dict(original=(T,(n2,z)),adjusted=(Talt,(n2,z)),settled=(T,(z,z)))
# Method 1: carrier blocks, pointer contractions. Method 2: dense bipartite matrix.
def partial(r):
 return sim(sum((r[j*3:j*3+3,j*3:j*3+3] for j in range(3)),s.zeros(3)))
def joint(t,rs):
 return sim(sum((t[a,b]*s.kronecker_product(pair[a]*pair[b].H,rs[a]*rs[b].H)
                 for a in range(2) for b in range(2)),s.zeros(9)))
def block_out(t,rs,Us,K):
 norm=sim(sum(t[a,b]*(K*pair[b]).dot(K*pair[a])*(rs[b].H*rs[a])[0] for a in range(2) for b in range(2)))
 # input vectors and named selected rays are real
 return sim(sum((t[a,b]*K[i,a+1]*K[i,b+1]*(Us[i]*rs[a])*(Us[i]*rs[b]).H
                 for i in range(3) for a in range(2) for b in range(2)),s.zeros(3))/norm)
def unread_out(t,rs,Us):
 prior=sim(sum((t[a,a]*rs[a]*rs[a].H for a in range(2)),s.zeros(3)))
 return sim(R(7,8)*sum((t[a,a]*P(Us[a+1]*rs[a]) for a in range(2)),s.zeros(3))+
            R(1,24)*sum((U*prior*U.H for U in Us),s.zeros(3)))
def coordinates(e): return s.Matrix([e[1,1],2*e[1,2],e[2,2]])
def reconstruction(H):
 A=s.Matrix.hstack(*(coordinates(e) for e in H))
 coeff=sim(A.inv()*coordinates(G))
 eq(sum((coeff[j]*H[j] for j in range(3)),s.zeros(3)),G)
 return A.det(),list(coeff)
eq(sum((k.H*k for k in M),s.zeros(3)),I)
eq(dual(N,I),I-G)
eq(dual(M,I),I)
eq(G,P(u)/3)
eq(F[1]-E[1],tr(C,P(n2))*G)
eq(tr(C,P(n2)),R(17,108))
detN,coN=reconstruction(E);detM,coM=reconstruction(F)
eq(coN[0],R(162,41))
# First two do not span G in either history: x and cross coefficients force both coefficients zero.
for H in (E,F):
 eq(H[0][1,1]*H[1][1,2]-H[1][1,1]*H[0][1,2],-R(1,288))
 for v in (z,x,(z+x)/s.sqrt(2),(z+s.I*x)/s.sqrt(2)):
  eq(tr(G,P(v)),0);eq(tr(H[1]-H[0]/2,P(v)),0)
 # remove repeated map: identity leaves C unchanged and need not imply response.
 eq(tr(C,P(x)),R(1,4))
# Dense and block independent input realization, positivity and exact history comparison.
out={};counts=Counter();ratios=[]
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()=="1db3ad38dbe9ee719c78a9ec899bf2f3f6754aac"
archive=json.loads(raw)
assert archive["counts"]["first_hit_total"]==48
for name,(t,rs) in cases.items():
 J=joint(t,rs);eq(s.trace(J),1);yes(t.det()>0)
 for label,q in (*rays.items(),("unread",None)):
  if q is None:
   post=sim(R(7,8)*J+R(1,24)*s.kronecker_product(I,partial(J)))
  else:
   K=sim((I+P(q))/s.sqrt(2))
   op=s.kronecker_product(K,I)
   post=sim(op*J*op.H);post=sim(post/s.trace(post))
  for route,Us in routes.items():
   U=sum((s.kronecker_product(P(I[:,i]),Us[i]) for i in range(3)),s.zeros(9))
   rho=partial(sim(U*post*U.H))
   alternate=unread_out(t,rs,Us) if q is None else block_out(t,rs,Us,K)
   eq(rho,alternate);eq(s.trace(rho),1);eq(rho,rho.H)
   import itertools
   for j in (1,2,3):
    for ix in itertools.combinations(range(3),j):yes(sim(rho.extract(ix,ix).det())>=0)
   g=tr(G,rho)
   yes(abs(float(g)-archive["results"][name][label][route])<1e-12)
   if name!='settled':
    w=t[0,0]
    if q is None: expected=dict(optimal=w/108,partial=w/216,idle=0,archived=(w+1)/216)[route]
    else:
     den=sim(s.trace(s.kronecker_product(K,I)*J*s.kronecker_product(K,I)))
     a,b,c=(q[j]**2 for j in range(3))
     iso=w*a*b/(3*den)
     expected=dict(optimal=iso/3,partial=iso/6,idle=0,archived=(w*b*a+b*c)/(18*den))[route]
    eq(g,expected)
   hN=[tr(e,rho) for e in E];hM=[tr(e,rho) for e in F]
   for Ks,H,coef,h in ((N,E,coN,hN),(M,F,coM,hM)):
    rr=rho
    for j in range(3):
     eq(tr(C,rr),h[j]);rr=apply(Ks,rr)
    eq(sum(coef[j]*h[j] for j in range(3)),g)
   deltaN=sim(hN[1]-hN[0]/2);deltaM=sim(hM[1]-hM[0]/2)
   eq(deltaM-deltaN,R(17,108)*g)
   if g>0:
    yes(deltaN>0);yes(deltaM>0);ratios.append(sim(deltaN/g))
   else:
    eq(deltaN,0);eq(deltaM,0)
   yes(hN[1]<=R(1,8));yes(hM[1]<=R(1,8))
   counts['inputs']+=1
   for tag,val in [('positive_g',g),('contrast_N',deltaN),('contrast_M',deltaM),('absolute_N',hN[1]-R(1,8)),('absolute_M',hM[1]-R(1,8))]:
    if tag.startswith('absolute_'): flag=bool(val>0)
    else:flag=val!=0
    counts[tag]+=flag
    if flag:yes(g>0)
   out['/'.join((name,label,route))]=dict(g=str(g),N=[str(a) for a in hN],M=[str(a) for a in hM],deltaN=str(deltaN),deltaM=str(deltaM))
eq(min(ratios),R(7,54));eq(max(ratios),R(23,108))
# Counterexample: a positive state with first contrast zero; choose pure x,u ratio so cross cancels.
# D_N active block entries [-1/72 off, 23/324 u] -> choose x/u=23/9? computed from operator.
for H in (E,F):
 D=sim(H[1]-H[0]/2)
 eq(D[1,1],0)
 rat=sim(-D[2,2]/(2*D[1,2]))
 v=sim((rat*x+u)/s.sqrt(rat**2+1))
 eq(tr(D,P(v)),0);yes(tr(G,P(v))>0)
 eq(tr(D,P((x+s.I*u)/s.sqrt(2))),D[2,2]/2)
 # covariance, not new alignment
 V=s.Matrix([[0,0,s.I],[1,0,0],[0,1,0]])
 eq(tr(V*D*V.H,V*P(v)*V.H),0)
 eq(tr(V*G*V.H,V*P(v)*V.H),tr(G,P(v)))
print(json.dumps(dict(counts=dict(counts),checks=n,ratio_N=[str(min(ratios)),str(max(ratios))],det_N=str(detN),det_M=str(detM),coeff_N=list(map(str,coN)),coeff_M=list(map(str,coM)),E=[str(a) for a in E],F=[str(a) for a in F],rows=out,sympy=s.__version__),sort_keys=True,indent=2))
