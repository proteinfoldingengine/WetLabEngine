import hashlib, importlib.util, itertools, json, sys
from fractions import Fraction as F
from pathlib import Path
import numpy as np
ROOT=Path(__file__).parent
def load(name,sha):
 p=ROOT/(name+'.py'); b=p.read_bytes()
 assert hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==sha
 s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
orig=load('predictive_consumer','9ecbd92ccde7c8e60b245d5939551ed02e384ae0')
bo=load('branch_order','6f089b7ff2e64a78abed41bf78af42c6307a8f82')
I=np.array([[F(int(i==j)) for j in range(3)] for i in range(3)])
normals=[np.array([F(x) for x in v]) for v in [(1,0,0),(1,1,0),(1,1,1)]]
P=[I-np.outer(v,v)*(1/(v@v)) for v in normals]
O=orig.active_event_projectors()
max_res=max(float(np.linalg.norm(np.array(p,float)-o)) for p,o in zip(P,O))
def tr(x): return sum(x[i,i] for i in range(3))
def rank2(r):return any(r[i,i]*r[j,j]-r[i,j]*r[j,i]>0 for i in range(3) for j in range(i+1,3))
bounds=[]
for i in range(3):
 row=[]
 for j in range(3):
  w=(normals[i]@normals[j])**2/((normals[i]@normals[i])*(normals[j]@normals[j]))
  H=P[i]@P[j]@P[i]
  assert tr(H)==1+w and tr(H@H)==1+w*w
  assert np.array_equal(H@H-(1+w)*H+w*P[i],np.zeros((3,3),int))
  if i!=j:
   v=P[i]@normals[j]; assert v@v>0
   assert (v@P[j]@v)/(v@v)==w
  row.append(w)
 bounds.append(row)
count=0; metrics=[]
for length in range(1,8):
 minimum=F(1);max_distinct=F(0);positive=0
 for word in itertools.product(range(3),repeat=length):
  rho=I*F(1,3);prob=F(1)
  for j in word:
   r=P[j]@rho@P[j];q=tr(r); assert q>0
   prob*=q;rho=r*(1/q)
  assert rank2(rho) and np.array_equal(P[word[-1]]@rho@P[word[-1]],rho)
  prob2,rho2=bo.branch_update(np.eye(3)/3,[O[i] for i in word])
  max_res=max(max_res,abs(float(prob)-prob2),float(np.linalg.norm(np.array(rho,float)-rho2)))
  for j in range(3):
   q=tr(P[j]@rho);lo=bounds[word[-1]][j]
   if j==word[-1]:
    assert q==1 and np.array_equal(P[j]@rho@P[j],rho)
   else:
    assert lo<q<1
    minimum=min(minimum,q);max_distinct=max(max_distinct,q)
    positive+=1
  count+=1
 metrics.append(dict(length=length,histories=3**length,positive_distinct_next_tests=positive,minimum_distinct_success=str(minimum),maximum_distinct_success=str(max_distinct)))
assert max_res<1e-10
out=dict(source_blobs=['9ecbd92ccde7c8e60b245d5939551ed02e384ae0','6f089b7ff2e64a78abed41bf78af42c6307a8f82'],pairwise_sharp_bounds=[[str(w) for w in row] for row in bounds],histories=count,metrics=metrics,original_max_residual=max_res,scope='selected face tests, not a three-outcome instrument; all-word theorem is analytic; finite replay is separate')
print(json.dumps(out,indent=2,sort_keys=True))
