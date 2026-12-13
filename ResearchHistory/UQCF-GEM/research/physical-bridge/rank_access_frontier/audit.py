"""Weak-event opening of fixed linear-operation domains; stock helpers, supplied calls."""
import hashlib,json
from collections import Counter
from pathlib import Path
import numpy as np
pins={'weak_ray.py':'1fb8d150a2e1373a094346dcceb8886e7b37ae65','subspace_holonomy.py':'b98ed71c7faa01a501c6de62b269d4b5ff2645c5'}
for name,sha in pins.items():
    data=Path(__file__).with_name(name).read_bytes()
    assert hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()==sha
import weak_ray as W
import subspace_holonomy as G
rng=np.random.default_rng(353355)
counts=Counter(); errors={}; min_positive=1.
def adj(x):return x.conj().T
def tr(x):return float(np.trace(x).real)
def rank(x):return int(np.linalg.matrix_rank(x,tol=1e-10))
def basis(x):return np.linalg.qr(x)[0][:,:x.shape[1]]
def ck(name,x,y,tol=2e-8):
    e=float(np.linalg.norm(np.asarray(x)-np.asarray(y)));counts[name]+=1;errors[name]=max(errors.get(name,0),e)
    assert e<tol,(name,e)
def rotate(s,t,allowed):
    counts['stock_rotation_calls']+=1
    try:u=G.direct_rotation(s,t)
    except ValueError:
        assert not allowed
        counts['rotation_rejections']+=1;return False
    assert allowed
    ck('rotation_unitarity',adj(u)@u,np.eye(len(s)));ck('rotation_intertwining',u@s@adj(u),t)
    counts['rotation_admissions']+=1;return True
def step(rho,E,q,eta):
    p=W.projector(q);z,x=W.branch_update(rho,p,eta);counts['stock_weak_calls']+=1
    k=W.kraus(p,eta);counts['explicit_stock_kraus_calls']+=1
    ck('weak_state',z*x,k@rho@adj(k));E=basis(k@E);S=E@adj(E)
    ck('density_support',S@x@S,x);assert rank(x)==E.shape[1]
    return x,E,z
# For every feasible initial rank, test actual no-reset density paths with fixed targets.
# Random rays sample Haar BASE measure; the analytic zero-set proof transfers to Born weighting.
for d in range(3,8):
  for r in range(1,min(4,d-1)+1):
    for m in range(1,d):
      for k0 in range(max(0,r+m-d),min(r,m)+1):
        for eta in (.25,.5,.75):
          U=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
          T=U[:,:m]@adj(U[:,:m]);ids=list(range(k0))+list(range(m,m+r-k0));E=U[:,ids]
          rho=E@np.diag(np.arange(1,r+1)/sum(range(1,r+1)))@adj(E)
          # Nonprojective fixed operator, with the same kernel as T.
          L=np.diag(np.linspace(.5,1.5,m))@adj(U[:,:m]);cap=min(r,m)
          assert rank(L@E)==rank(T@E)==k0;counts['initial_rank_cases']+=1
          # Explicit no-motion and one-rank opening witnesses; no implication every ray opens.
          _,kept,_=step(rho,E,E[:,0],eta)
          assert rank(L@kept)==k0;counts['no_motion_controls']+=1
          if k0<cap:
              q=(U[:,m]+U[:,k0])/np.sqrt(2)
              _,opened,_=step(rho,E,q,eta)
              assert rank(L@opened)==k0+1;counts['constructive_openings']+=1
          for n in range(5):
              want=min(cap,k0+n);actual=rank(T@E);assert actual==rank(L@E)==want
              counts['rank_frontier_checks']+=1
              # Rank of the *actual selected sharp output* for full-rank current density.
              y=T@rho@T;p=tr(y);assert rank(y)==want
              if want==0:ck('forbidden_branch_weight',p,0.)
              else:
                  assert p>0;min_positive=min(min_positive,p)
                  z,ys=G.sequential_projection(rho,[T]);counts['stock_projection_calls']+=1
                  ck('sharp_branch_weight',z,p);ck('sharp_output',ys,y/p)
              if r==m:
                  metric=np.eye(d)-(E@adj(E)-T)@(E@adj(E)-T)
                  smallest=float(np.linalg.eigvalsh(metric).min())
                  if want<r or smallest>1e-7:rotate(E@adj(E),T,want==r)
                  else:counts['near_singular_rotation_not_called']+=1
              if n==4:break
              q=rng.normal(size=d)+1j*rng.normal(size=d)
              rho,E,_=step(rho,E,q,eta)
          counts['random_paths']+=1
# Pinned Genesis loss plane, then old coordinate-plane P0 selected via stock projection.
chi=np.sqrt([3,2,6])/np.sqrt(11);raw=(np.eye(3)-np.outer(chi,chi))/2
P=[np.eye(3)-np.outer(e,e) for e in np.eye(3)];Q0=np.eye(3)-P[0]
p0,rho0=G.sequential_projection(raw,[P[0]]);counts['stock_projection_calls']+=1
ck('initial_P0_weight',p0,7/11);E=np.eye(3)[:,1:]
assert rotate(P[0],P[0],True);assert not rotate(P[0],P[1],False);assert not rotate(P[0],P[2],False)
try:G.sequential_projection(rho0,[Q0]);raise AssertionError('zero branch accepted')
except ValueError:counts['stock_zero_branch_rejections']+=1
rho1,E1,z=step(rho0,E,[1,1,0],.5);S1=E1@adj(E1)
ck('exact_qutrit_weak_density',z,55/56);assert rotate(S1,P[0],True);assert rotate(S1,P[1],True);assert not rotate(S1,P[2],False)
q0,y=G.sequential_projection(rho1,[Q0]);counts['stock_projection_calls']+=1;ck('exact_Q0_weight',q0,9/110)
p1,y1=G.sequential_projection(rho1,[P[1]]);counts['stock_projection_calls']+=1;ck('exact_P1_weight',p1,29/110);assert rank(y1)==2
svals=np.linalg.svd(P[1]@E1,compute_uv=False)**2;ck('exact_P1_squared_singular_values',svals,[1,.1]);ck('rank_one_P1_before',rank(P[1]@rho0@P[1]),1)
# Same prior, different fixed diagnostic ray opens both previously singular target constructors.
rho2,E2,_=step(rho0,E,[1,1,1],.5);S2=E2@adj(E2);assert rotate(S2,P[0],True);assert rotate(S2,P[1],True);assert rotate(S2,P[2],True)
# Orthogonal two-planes require two rank-one weak events, not one (extension beyond qutrit).
E=np.eye(4)[:,2:];T=np.diag([1,1,0,0]);rho=E@adj(E)/2
four=[]
for n in range(3):
    S=E@adj(E);rr=rank(T@E);assert rr==n;rotate(S,T,n==2)
    four.append({'weak_occurrences':n,'restricted_rank':rr,'sharp_probability':tr(T@rho),'direct_rotation_admitted':n==2})
    if n<2:rho,E,_=step(rho,E,([1,0,1,0],[0,1,0,1])[n],3/7)
ck('two_step_squared_singular_values',np.linalg.svd(T@E,compute_uv=False)**2,[.1,.1])
result={'scope':'Stock weak_ray and subspace_holonomy only. Fixed targets, prescribed weak calls, selected rays and subsequent operation invocation supplied. No endogenous selector or physical interaction claim. Random histories are base-measure tests.','pins':pins,'counts':dict(counts),'max_errors':errors,'min_positive_tested_probability':min_positive,'focus_qutrit':{'input':'PR348 raw normalized loss plane, stock selected P0','P0_probability':p0,'weak_density':z,'old_complement_before':0.,'old_complement_after':q0,'P1_rank_before':1,'P1_rank_after':2,'P1_sharp_probability_before':tr(P[1]@rho0),'P1_sharp_probability_after':p1,'P1_restricted_squared_singular_values':svals.tolist(),'direct_rotation_before':[True,False,False],'direct_rotation_after_q01':[True,True,False],'direct_rotation_after_q012':[True,True,True]},'orthogonal_four_dimensional_control':four}
print(json.dumps(result,indent=2,sort_keys=True))
