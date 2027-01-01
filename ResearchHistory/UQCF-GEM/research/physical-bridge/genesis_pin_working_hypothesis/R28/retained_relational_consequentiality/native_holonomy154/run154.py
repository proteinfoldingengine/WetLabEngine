import hashlib, importlib.util, itertools, json, math
from fractions import Fraction as F
from pathlib import Path
import numpy as np
ROOT=Path(__file__).parent
expected={'closure_descent':'b9d4f093c7bf84e2c6f94d9694972adeca1fa070','subspace_holonomy':'b98ed71c7faa01a501c6de62b269d4b5ff2645c5','predictive_consumer':'9ecbd92ccde7c8e60b245d5939551ed02e384ae0','branch_order':'6f089b7ff2e64a78abed41bf78af42c6307a8f82'}
def load(name):
 p=ROOT/(name+'.py');b=p.read_bytes()
 assert hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==expected[name]
 s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
cd=load('closure_descent');sh=load('subspace_holonomy');pc=load('predictive_consumer');bo=load('branch_order')
P=((0,0,0,0,6,0,0,0,6),(3,-3,0,-3,3,0,0,0,6),(4,-2,-2,-2,4,-2,-2,-2,4))
O=pc.active_event_projectors()
for p,o in zip(P,O):assert np.linalg.norm(np.array(p,float).reshape(3,3)/6-o)<1e-14
def mul(a,b):
 return tuple(sum(a[i*3+k]*b[k*3+j] for k in range(3)) for i in range(3) for j in range(3))
def trans(a): return tuple(a[j*3+i] for i in range(3) for j in range(3))
def key(a):
 g=math.gcd(*a)
 return tuple(x//g for x in a)
def resid(w):
 winding=sum(1 if b==(a+1)%3 else -1 for a,b in zip(w,w[1:]))
 assert winding%3==0
 return winding//3%24
def dim(r):return 9 if r==0 else 5 if r==12 else 3
states=[((0,),P[0])]; rows=[]; candidates=[]
for depth in range(1,15):
 states=[(w+(i,),mul(P[i],M)) for w,M in states for i in range(3) if i!=w[-1]]
 if depth<2:continue
 data={}; counts={'depth':depth,'closed':0,'collisions':0,'new_residue_collisions':0,'new_commutant_collisions':0}
 for w,M in states:
  if w[-1]!=0:continue
  counts['closed']+=1
  G=mul(M,trans(M));k=key(G);r=resid(w)
  if k not in data: data[k]={r:(w,M,G)};continue
  counts['collisions']+=1
  prev=data[k]
  if r not in prev:
   counts['new_residue_collisions']+=1
   if dim(r) not in {dim(q) for q in prev}:
    counts['new_commutant_collisions']+=1
    if depth==10:
     rr=next(q for q in prev if dim(q)!=dim(r));w0,M0,G0=prev[rr]
     candidates.append((w0,M0,G0,w,M,G))
   prev[r]=(w,M,G)
 counts['keys']=len(data);rows.append(counts)
assert len(candidates)==2 and all(r['new_commutant_collisions']==0 for r in rows if r['depth']<10)
def hol(w):
 return cd.loop_holonomy([O[j] for j in w])
def direct_chain(w):
 rho=O[w[0]]/2
 for a,b in zip(w,w[1:]):
  U=cd.direct_rotation(O[a],O[b]);rho=U@rho@U.conj().T
 return rho
A=(0,1,0,1,0,1,0);B=(0,1,2,0,1,2,0)
assert np.linalg.norm(direct_chain(A)-direct_chain(B))<1e-12
assert cd.commutant_dimension(hol(A))==9 and cd.commutant_dimension(hol(B))==3
def fr(x): return str(x)
def trace(a):return a[0]+a[4]+a[8]
wit=[]
for w0,M0,G0,w,M,G in candidates:
 assert M0==M and G0==G
 denom=6**len(w)
 X=np.array(M,float).reshape(3,3)/denom
 for word in (w0,w):
  assert np.linalg.norm(sh.branch_product([O[j] for j in word])-X)<1e-12
 p0,r0=bo.branch_update(np.eye(3)/3,[O[j] for j in w0])
 p1,r1=bo.branch_update(np.eye(3)/3,[O[j] for j in w])
 assert abs(p0-p1)<1e-12 and np.linalg.norm(r0-r1)<1e-12
 U0,U1=hol(w0),hol(w)
 d0,d1=cd.commutant_dimension(U0),cd.commutant_dimension(U1)
 assert {d0,d1}=={3,9}
 assert cd.holonomy_noncentrality(U0,O[0])<1e-12
 assert abs(cd.holonomy_noncentrality(U1,O[0])-math.sqrt(2)*.5)<1e-10
 probe=np.diag([0.,1.,0.])
 Q0,Q1=cd.spectral_pinching(U0,probe),cd.spectral_pinching(U1,probe)
 assert np.linalg.norm(Q0-probe)<1e-12 and np.linalg.norm(Q1-O[0]/2)<1e-12
 # The actual accumulated contraction has the same polar part in both paths.
 u0,s0=sh.polar_split(sh.branch_product([O[j] for j in w0]),O[0])
 u1,s1=sh.polar_split(sh.branch_product([O[j] for j in w]),O[0])
 assert np.linalg.norm(u0-u1)<1e-12 and np.linalg.norm(s0-s1)<1e-12
 wit.append(dict(words=[list(w0),list(w)],winding_residues=[resid(w0),resid(w)],commutant_dimensions=[d0,d1],
     common_amplitude=[fr(F(x,denom)) for x in M],common_density=[fr(F(x,trace(G))) for x in G],
     common_success_weight=fr(F(trace(G),3*denom**2)),branch_probability_error=abs(p0-p1),branch_density_error=float(np.linalg.norm(r0-r1)),
     noncentrality=[cd.holonomy_noncentrality(U0,O[0]),cd.holonomy_noncentrality(U1,O[0])],pinched_probe_gap=float(np.linalg.norm(Q0-Q1)),
     polar_unitary_gap=float(np.linalg.norm(u0-u1))))
print(json.dumps(dict(source_blobs=expected,scan=rows,witnesses=wit,direct_control={'paths':[A,B],'commutant_dims':[9,3]},scope='matched supplied histories; equal selected CP maps; Kato loop and conditional commutant are computed from words, no availability or invocation derived'),indent=2,sort_keys=True))
