"""Same-family weak-event reversal; deterministic independent exploratory replay."""
import hashlib, json
from pathlib import Path
import numpy as np
import weak_ray as w

SOURCE = Path(w.__file__).read_bytes()
assert hashlib.sha1(b'blob '+str(len(SOURCE)).encode()+b'\0'+SOURCE).hexdigest() == '1fb8d150a2e1373a094346dcceb8886e7b37ae65'
rng=np.random.default_rng(20261213)
res={"seed":20261213,"source_blob":"1fb8d150a2e1373a094346dcceb8886e7b37ae65","single_event_cases":0,"reference_cases":0,"multi_event_cases":0,"short_word_controls":0,"near_return_cases":0,"max_residual":0.0,"max_near_return_ratio_to_bound":0.0}
def check(x,y,tol=2e-10):
    e=float(np.max(np.abs(x-y))); res['max_residual']=max(res['max_residual'],e); assert e<tol,(e,tol)
def unitary(d):
    x=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)); return np.linalg.qr(x)[0]
def rho(d):
    x=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)); m=x@x.conj().T; return m/np.trace(m)
def prod(ps,eta):
    A=np.eye(ps[0].shape[0],dtype=complex)
    for p in ps: A=w.kraus(p,eta)@A
    return A
def td(x,y):return float(np.sum(np.abs(np.linalg.eigvalsh(x-y)))/2)
for d in range(2,9):
    for eta in [.05,.2,.5,.8,.95]:
        a=np.sqrt(1+(d-1)*eta); b=np.sqrt(1-eta); c=a*b**(d-1)
        for _ in range(12):
            U=unitary(d); ps=[w.projector(U[:,j]) for j in range(d)]; R=rho(d)
            A=prod(ps,eta); check(A/c,np.eye(d)); density,out=w.sequential_update(R,ps,eta); check(out,R); check(density/c**2,1); res['single_event_cases']+=1
            # Restores an arbitrary pure entangled carrier/reference state.
            v=rng.normal(size=d*d)+1j*rng.normal(size=d*d); v/=np.linalg.norm(v); y=np.kron(A,np.eye(d))@v; y/=np.linalg.norm(y); check(np.outer(y,y.conj()),np.outer(v,v.conj())); res['reference_cases']+=1
            # Fewer than d total rays leave a common untouched orthogonal direction.
            N=int(rng.integers(1,d)); V=unitary(d); short=[w.projector(V[:,j]) for j in range(N)]; B=prod(short,eta); eig_scalar=np.linalg.det(B)**(1/d); assert abs(eig_scalar-b**N)>1e-10; check(B@V[:,N],b**N*V[:,N]); res['short_word_controls']+=1
            # Perturb each complementary ray in a cap; bound follows by telescoping.
            eps=1e-3; pert=[ps[0]]
            for j in range(1,d):
                z=U[:,(j+1)%d]; pert.append(w.projector(np.sqrt(1-eps**2)*U[:,j]+eps*z))
            B=prod(pert,eta); err=(d-1)*a**(d-1)*(a-b)*eps; _,out=w.sequential_update(R,pert,eta); bound=min(1.,2*err/c); dist=td(out,R); assert dist<=bound+1e-10; res['max_near_return_ratio_to_bound']=max(res['max_near_return_ratio_to_bound'],dist/bound); res['near_return_cases']+=1
        for _ in range(4):
            bases=[unitary(d) for j in range(3)]; frames=[[w.projector(U[:,j]) for j in range(d)] for U in bases]; seq=[f[0] for f in frames]+[p for f in frames[::-1] for p in f[1:]]; R=rho(d); A=prod(seq,eta); check(A/c**3,np.eye(d)); den,out=w.sequential_update(R,seq,eta); check(out,R); check(den/c**6,1); res['multi_event_cases']+=1
# Exact qutrit PR355/365 prior and target.
z,x,u=np.eye(3); q=(x+z)/np.sqrt(2); qc=(x-z)/np.sqrt(2); P=[w.projector(j) for j in [q,qc,u]]
S=np.column_stack([x,u]); L=np.eye(3)-np.outer(x,x); R=S@np.array([[9,-np.sqrt(12)],[-np.sqrt(12),5]])@S.T/14
ranks=[int(np.linalg.matrix_rank(L@S,tol=1e-10))]; distances=[0.0]; densities=[]; B=np.eye(3); cur=R
for p in P:
    B=w.kraus(p,.5)@B; den,cur=w.branch_update(cur,p,.5); densities.append(den); ranks.append(int(np.linalg.matrix_rank(L@B@S,tol=1e-10))); distances.append(td(R,cur))
assert ranks==[1,2,1,1]; check(cur,R); check(densities[0],55/56); check(np.prod(densities),.5)
res['qutrit']={'restricted_ranks':ranks,'trace_distances_to_prior':distances,'conditional_haar_densities':densities,'joint_haar_density':float(np.prod(densities)),'final_density_error':float(np.max(abs(cur-R))),'exact_continuous_word_probability':0,'note':'All exact rays have Haar measure zero; neighborhoods have positive probability. Rank itself is discontinuous.'}
print(json.dumps(res,indent=2,sort_keys=True))
