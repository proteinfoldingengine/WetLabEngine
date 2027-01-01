import hashlib, importlib.util, itertools, json, math
from fractions import Fraction as F
from pathlib import Path
import numpy as np
p=Path(__file__).parent/'history_algebra.py'
data=p.read_bytes()
assert hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()=='44dfe458bfb620ca219c2351f4d4c5fc1d133613'
spec=importlib.util.spec_from_file_location('history_algebra',p);orig=importlib.util.module_from_spec(spec);spec.loader.exec_module(orig)
I=np.array([[F(int(i==j)) for j in range(3)] for i in range(3)])
normals=[np.array([F(x) for x in row]) for row in [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]]
P=[I-np.outer(v,v)*F(1,3) for v in normals]
w=F(3,8); O=orig.tetrahedral_projectors()
assert orig.tetrahedral_weight()==float(w)
assert np.array_equal(w*sum(P),I)
rho0=I/3
assert np.array_equal(w*sum(p@rho0@p for p in P),rho0)
tr=lambda a: sum(a[i,i] for i in range(3))
def rank2(r):return any(r[i,i]*r[j,j]-r[i,j]*r[j,i]>0 for i in range(3) for j in range(i+1,3))
def exact(word):
 rho=rho0.copy();p=F(1)
 for x in word:
  r=P[x]@rho@P[x];s=tr(r);assert s>0
  rho=r/s;p*=w*s
 return rho,p
def probs(rho): return [w*tr(p@rho) for p in P]
matches=[]; maxerr=0.
for a,b in itertools.permutations(range(4),2):
 rho,p=exact((a,b))
 ps=probs(rho)
 assert p==F(5,96) and tr(rho@rho)==F(41,50)
 assert ps[b]==F(3,8) and ps[a]==F(41,120)
 assert all(ps[k]==F(17,120) for k in range(4) if k not in (a,b))
 assert ps[a]/(1-ps[b])==F(41,75)
 matches.append(dict(word=[a,b],probability=str(p),spectrum=['0','1/10','9/10'],next_probs=[str(x) for x in ps]))
rows=[]; total=0
for n in range(1,7):
 by_switch=[F(0)]*n;totalp=F(0)
 for word in itertools.product(range(4),repeat=n):
  rho,p=exact(word)
  assert rank2(rho) and np.array_equal(P[word[-1]]@rho@P[word[-1]],rho)
  ps=probs(rho)
  assert sum(ps)==1 and ps[word[-1]]==F(3,8)
  assert all(F(1,24)<ps[j]<F(3,8) for j in range(4) if j!=word[-1])
  assert np.array_equal(P[word[-1]]@rho@P[word[-1]],rho)
  nump=orig.branch_probability(np.eye(3)/3,O,word,float(w))
  numrho=orig.branch_state(np.eye(3)/3,O,word,float(w))
  maxerr=max(maxerr,abs(float(p)-nump),float(np.linalg.norm(np.array(rho,float)-numrho)))
  count=sum(a!=b for a,b in zip(word,word[1:]))
  by_switch[count]+=p;totalp+=p;total+=1
 assert totalp==1
 assert by_switch==[F(math.comb(n-1,k))*F(5,8)**k*F(3,8)**(n-1-k) for k in range(n)]
 rows.append(dict(length=n,histories=4**n,switch_count_masses=[str(v) for v in by_switch]))
assert maxerr<1e-10
pa=probs(exact((1,0))[0]);pb=probs(exact((2,0))[0])
assert sum(abs(a-b) for a,b in zip(pa,pb))/2==F(1,5)
print(json.dumps(dict(source_blob='44dfe458bfb620ca219c2351f4d4c5fc1d133613',histories=total,rows=rows,matched_histories=matches,
    matched_pair_tv='1/5',conditional_switch_tv='8/25',repeat_probability='3/8',switch_probability='5/8',expected_further_calls_to_switch='8/5',unread_stationary=True,source_max_residual=maxerr,
    scope='actual normalized inherited instrument, hypothetical invocation; no forced occurrence or extra register'),indent=2,sort_keys=True))
