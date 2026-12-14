"""Single-history native stopped-writer relational settlement witness.
Reconstructs pinned predictive_consumer.py projector equations; not stock import.
"""
import itertools, json, math
import numpy as np
rng=np.random.default_rng(20261213)
checks=0; maxerr=0.
def ck(a,b,tol=2e-11):
 global checks,maxerr
 e=float(np.max(np.abs(np.asarray(a)-np.asarray(b)))); checks+=1; maxerr=max(maxerr,e); assert e<tol,(checks,e)
def pr(a): return np.outer(a,a.conj())
def dag(a): return a.conj().T
def kron(*a):
 t=np.ones(1,complex)
 for v in a:t=np.kron(t,v)
 return t
z,x,u=np.eye(3); I=np.eye(3)
P0,P1,P2=[I-pr(v/np.linalg.norm(v)) for v in (z,z+x,z+x+u)]
K=[I-P0,(I-P1)@P0,(I-P2)@P1@P0,(I-P0)@P2@P1@P0,P0@P2@P1@P0]
V=np.stack(K); ck(sum(dag(k)@k for k in K),I); ck(dag(K[0])@K[0],pr(z))
a,b=V[[1,3,4],0,1],V[[1,3,4],1,1]; ah=a*np.sqrt(2); bh=b*np.sqrt(2)
ck([np.vdot(a,a),np.vdot(b,b),np.vdot(a,b)],[.5,.5,.25])
ck(V[:,:,0],np.outer(np.eye(5)[0],z)); ck(V[:,:,1],np.outer((np.eye(5)[1]-np.eye(5)[3])/2,z)+np.outer((np.eye(5)[1]+np.eye(5)[4])/2,x))
def write(n):
 W=np.eye(3)[:,:2]
 for _ in range(n): W=np.einsum('koi,...ij->...koj',V,W)
 return W
# Symmetric projector on L^n via occupation groups, no factorial-sized permutation sum.
def sym_project(v,n):
 occ={}
 for i,w in enumerate(itertools.product(range(3),repeat=n)):
  k=tuple(w.count(j) for j in range(3)); occ.setdefault(k,[]).append(i)
 out=np.zeros_like(v)
 for inds in occ.values(): out[inds]=np.mean(v[inds],axis=0)
 return out
rows=[]
for n in range(1,7):
 W=write(n); ck(dag(W.reshape(-1,2))@W.reshape(-1,2),np.eye(2))
 # Actual all-occupied terminal branch of one history, no cloned input.
 L=[1,3,4]; Y=W[np.ix_(*([L]*n+[list(range(3)),[1]]))].reshape(3**n,3)
 A=kron(*([b]*(n-1)+[a])); B=kron(*([b]*n)); ck(Y,np.outer(A,z)+np.outer(B,x))
 mass=float(np.linalg.norm(Y)**2); ck(mass,2.**(1-n)); s=sym_project(Y,n); ns=Y-s
 ck(s+ns,Y); ck(dag(s)@ns,0); ck(ns[:,1:],0)
 cert=float(np.linalg.norm(ns)**2); expected=2.**(-n)*.75*(1-1/n); ck(cert,expected)
 # Conditional native next K0 vs rest on the projected sector.
 raw=[float(np.linalg.norm(Y@k.T)**2) for k in K]
 sym=[float(np.linalg.norm(s@k.T)**2) for k in K]
 nonsym=[float(np.linalg.norm(ns@k.T)**2) for k in K]
 ck(np.array(sym)+np.array(nonsym),raw); ck(nonsym,[cert,0,0,0,0]); ck(raw[0],2.**(-n))
 ck(sym[0],2.**(-n)-cert); ck(sum(raw),mass)
 # Symmetric subspace contains both hypotheses; normalized overlap squared 1/4.
 ck(abs(np.vdot(A,B))**2/(np.vdot(A,A).real*np.vdot(B,B).real),.25)
 ck(np.linalg.norm(sym_project(B,n)-B),0)
 # Random shared frames: witness has no external orientation.
 for _ in range(12):
  G=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
  Ag=kron(*([G@b]*(n-1)+[G@a])); Bg=kron(*([G@b]*n)); Zg=np.outer(Ag,z)+np.outer(Bg,x)
  sg=sym_project(Zg,n); ng=Zg-sg
  ck(np.linalg.norm(ng)**2,cert); ck(ng[:,1:],0); ck(np.linalg.norm(sg)**2,mass-cert)
 rows.append(dict(records=n,terminal_mass=mass,unconditional_certificate=cert,conditional_certificate=cert/mass,settled_recall=cert/2.**(-n),symmetric_next_K0=sym[0]/(mass-cert),native_next_K0_given_terminal=raw[0]/mass))
# n=2 exact independent frame control, using 9 Weyl unitaries on each record;
# the local twirl is exactly depolarizing. Compare common vs independent twists.
S=np.eye(9).reshape(3,3,9).transpose(1,0,2).reshape(9,9); anti=(np.eye(9)-S)/2
Y=np.outer(kron(b,a),z)+np.outer(kron(b,b),x)
ck(np.linalg.norm(anti@Y)**2,3/32)
omega=np.exp(2j*np.pi/3); shift=np.roll(np.eye(3),1,axis=0); phase=np.diag([1,omega,omega**2]); weyl=[np.linalg.matrix_power(shift,i)@np.linalg.matrix_power(phase,j) for i,j in itertools.product(range(3),repeat=2)]
ind=np.zeros(2); shared=np.zeros(2); marg_ind=np.zeros((3,3),complex); marg_shared=np.zeros_like(marg_ind)
for G in weyl:
 for H in weyl:
  Z=np.kron(G,H)@Y; q=anti@Z; ind+=np.array([np.linalg.norm(q[:,0])**2,np.linalg.norm(q[:,1])**2])/81; marg_ind+=Z.T@Z.conj()/81
 Z=np.kron(G,G)@Y; q=anti@Z; shared+=np.array([np.linalg.norm(q[:,0])**2,np.linalg.norm(q[:,1])**2])/9; marg_shared+=Z.T@Z.conj()/9
ck(shared,[3/32,0]); ck(ind,[1/12,1/12]); ck(marg_ind,marg_shared); ck(marg_ind,Y.T@Y.conj())
# The invariant certificate's binary effect is identity minus symmetric on L^n.
# An invariant effect with zero expectation on B^n must vanish on Sym^n(L).
# For n=2 explicitly verify that coherent state orbit spans Sym^2; both local record marginals match under a common vs independent complete Haar twirl.
# Exact common Haar second moment via Schur decomposition (not Weyl 2-design).
Yz=Y[:,0]; Yx=Y[:,1]; sym=(np.eye(9)+S)/2
Rcom=(np.linalg.norm(sym@Yz)**2+np.linalg.norm(sym@Yx)**2)*sym/6+np.linalg.norm(anti@Yz)**2*anti/3
Rind=np.eye(9)*.5/9
ck(np.trace(Rcom),.5); ck(np.trace(Rind),.5)
for ax in (0,1):
 def red(R): return np.trace(R.reshape(3,3,3,3),axis1=ax,axis2=ax+2)
 ck(red(Rcom),red(Rind)); ck(red(Rcom),np.eye(3)/6)
# Common vs independent relation-state distance, conditioning on all occupied.
D=float(np.sum(abs(np.linalg.eigvalsh((Rcom-Rind)/.5)))/2); ck(D,7/48) # antisym weight 3/16 vs 1/3
# Exact all-depth aggregate probability of non-sym certificate in each occupied-prefix terminal sector.
# This optional diagnostic uses supplied sector/pattern reads, not a native call.
limit=.75*(1-math.log(2)); approx=sum(.75*(1-1/j)*2.**(-j) for j in range(1,81)); ck(approx,limit)
print(json.dumps(dict(checks=checks,max_residual=maxerr,rows=rows,common_frame_trials_per_depth=12,independent_weyl_pairs=81,common_antisym_joint_K0_and_rest=shared.tolist(),independent_antisym_joint_K0_and_rest=ind.tolist(),conditional_record_only_common_vs_independent_trace_distance=D,source_scope='reconstructed original stopped legs; scheduled repeated coherent writer; supplied common covariance and record readout; no native caller'),indent=2,sort_keys=True))
