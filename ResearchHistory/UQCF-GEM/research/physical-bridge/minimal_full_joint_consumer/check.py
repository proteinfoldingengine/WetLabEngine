import sympy as s
from itertools import product,permutations
from pathlib import Path
import json
w=(-1+s.sqrt(3)*s.I)/2
z=[s.Integer(1),w,s.conjugate(w)]
I=s.eye(3); Q=s.diag(*[int(i!=j) for i,j in product(range(3),repeat=2)])
coords=[(i,j) for i,j in product(range(3),repeat=2) if i!=j]
F=[s.diag(*[int(i!=j and 3-i-j==k) for i,j in product(range(3),repeat=2)]) for k in range(3)]
R=[s.kronecker_product(I[:,i]*I[:,i].H,I)*Q for i in range(3)]
P=[]
for t in range(3):
 u=s.Matrix([z[t*k%3] for k in range(3)])/s.sqrt(3)
 P.append(s.simplify(u*u.H))
M=[(I+P[0])/2,P[1]/2,P[2]/2]
Z=[s.diag(*[z[-t*j%3] for j in range(3)]) for t in range(3)]
N=0
def check(x):
 global N
 assert x
 N+=1
check(s.simplify(sum(M,s.zeros(3)))==I)
for t in range(3):
 check(all(v.is_nonnegative is True for v in M[t].eigenvals()))
 check(s.simplify(Z[t].H*Z[t])==I)
check(M[0].eigenvals()=={s.Integer(1):1,s.Rational(1,2):2})
for t in [1,2]:check(M[t].eigenvals()=={s.Rational(1,2):1,s.Integer(0):2})
# Schur action on all units, transported labels and exact postmix phases.
for perm in permutations(range(3)):
 for i,j in coords:
  for k,l in coords:
   p,q=3-i-j,3-k-l
   pp,qq=perm[p],perm[q]; jj,ll=perm[j],perm[l]
   v=s.simplify(sum(M[t][qq,pp]*Z[t][jj,jj]*s.conjugate(Z[t][ll,ll]) for t in range(3)))
   expected=s.Rational(int(p==q)+int(i==k),2)
   check(s.simplify(v-expected)==0)
   # Actual branch weights on computational basis.
   if (i,j)==(k,l):
    check([s.simplify(m[pp,pp]) for m in M]==[s.Rational(2,3),s.Rational(1,6),s.Rational(1,6)])
# For two outcome POVM, same-record pair demands M[q,p]!=0;
# same tag pair comparison with crossed pair forces equal corrections
# on every ordered carrier pair. Build explicit witnesses for all six.
witness=[]
for j,l in permutations(range(3),2):
 r=3-j-l
 # same record r: target half; tags l,j
 a,b=(r,j),(r,l)
 # distinct records, carriers j,l: choose record l for first, r for second
 # tags r,j, distinct; target zero, forces c+(j,l)==c-(j,l).
 c,d=(l,j),(r,l)
 p,q=3-c[0]-c[1],3-d[0]-d[1]
 check(p!=q and c[0]!=d[0] and c[1]!=d[1])
 check(a[0]==b[0] and a[1]!=b[1])
 check(3-a[0]-a[1]!=3-b[0]-b[1])
 witness.append({'carrier_pair':[j,l],'zero_unit':[list(c),list(d)],'nonzero_unit':[list(a),list(b)]})
# Original stock plane outcomes have zero probability on one basis state
# and 1/2 on each other one; no such selected branch is a unitary channel.
for t in range(3):
 K=(I-I[:,t]*I[:,t].H)/s.sqrt(2)
 check(K.rank()==2)
 for j in range(3):check((I[:,j].H*K.H*K*I[:,j])[0]==s.Rational(int(j!=t),2))
 # Full stock instrument is not any Z_t: offdiagonal attenuation 1/2.
 for j,l in permutations(range(3),2):
  X=I[:,j]*I[:,l].H
  out=sum(((I-I[:,a]*I[:,a].H)*X*(I-I[:,a]*I[:,a].H)/2 for a in range(3)),s.zeros(3))
  check(out==X/2)
result={'checks':N,'full_joint_units':216,'label_permutations':6,'pointer_outcomes':3,'outcome_probabilities':['2/3','1/6','1/6'],'effects_spectra':[['1','1/2','1/2'],['1/2','0','0'],['1/2','0','0']],'binary_obstruction_witnesses':witness,'native_binding':'NOT_DERIVED'}
Path(__file__).with_name('RESULT.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
