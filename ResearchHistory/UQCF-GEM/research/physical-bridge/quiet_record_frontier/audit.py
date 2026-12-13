"""Quiet-code record frontier. Reconstruct five stopped Kraus maps from PR365.
No original-source runtime or native access restriction claimed.
"""
import itertools, json
import numpy as np
I = np.eye(3); z,x,u = I
P = lambda v: np.outer(v,v.conj()) / np.vdot(v,v)
p0,p1,p2 = [I-P(v) for v in (z,z+x,z+x+u)]
legs = [I-p0,(I-p1)@p0,(I-p2)@p1@p0,(I-p0)@p2@p1@p0,p0@p2@p1@p0]
# Independent explicit matrices in stopped_record_correction/README.md.
explicit = [P(z), np.outer(z+x,x)/2,np.outer(z+x+u,u)/3,-np.outer(z,x/2+u/3),np.outer(x,x/2-u/3)+2*P(u)/3]
checks=0; max_res=0.
def ck(a,b,tol=2e-11):
    global checks,max_res
    v=float(np.max(np.abs(np.asarray(a)-np.asarray(b)))); max_res=max(max_res,v); checks+=1
    assert v<tol,(checks,v,a,b)
ck(legs,explicit); ck(sum(k.T@k for k in legs),I)
# All five maps preserve quiet plane D and K2 never clicks there.
ck(np.stack(legs)[:,2,:2],0)
V=np.stack(legs); Vflat=V.reshape(15,3); ck(Vflat.T@Vflat,I)
zero=np.eye(5)[0]; a=(np.eye(5)[1]-np.eye(5)[3])/2; b=(np.eye(5)[1]+np.eye(5)[4])/2
ck(V[:,:,0],np.outer(zero,z)); ck(V[:,:,1],np.outer(a,z)+np.outer(b,x)); ck([a@a,b@b,a@b],[.5,.5,.25])
def channel(r): return sum(k@r@k.T for k in legs)
# A finite set of accessible record factors, with optional final carrier.
# Z maps to |0...0>, so only the all-zero hidden-coordinate Kraus
# can contribute a full-rank success map. All others have rank <=1.
def analyse(state,n,keep,carrier):
    dims=[5]*n+[3]; vis=list(keep)+([n] if carrier else []); hid=[j for j in range(n+1) if j not in vis]
    da=int(np.prod([dims[j] for j in vis])); db=int(np.prod([dims[j] for j in hid]))
    m=state.transpose(vis+hid+[n+1]).reshape(da,db,2)
    ck(np.linalg.norm(m[:,0,0]),1); ck(m[:,1:,0],0) if db>1 else None
    Z=m[:,0,0]; X=m[:,0,1]; bad=m[:,1:,1]
    # Column span of inaccessible branches; exact universal reversal must kill it.
    if bad.size:
        U,s,_=np.linalg.svd(bad,full_matrices=False); U=U[:,s>1e-12]
    else: U=np.zeros((da,0))
    J=np.stack([Z,X],axis=1); Jp=J-U@(U.conj().T@J)
    eig=np.linalg.eigvalsh(Jp.conj().T@Jp); p=max(0.,float(eig[0])); ck(np.vdot(Z,X),0)
    td=float(np.linalg.norm(X))
    if p>1e-12:
        F=np.sqrt(p)*np.linalg.pinv(Jp) # row space perpendicular to bad
        ck(F@J,np.sqrt(p)*np.eye(2)); ck(F@bad,0) if bad.size else None
        assert np.linalg.norm(F,2)<=1+2e-11
        # Applies to an untouched reference because success channel is p identity.
        ck((F@J).conj().T@(F@J),p*np.eye(2))
    return p,td
state=np.eye(3)[:,:2]; table=[]; partitions=0; carrier_rho=P(x)
for n in range(1,6):
    # tensor of ordered records, final carrier, input logical coordinate
    state=np.einsum('koi,...ij->...koj',V,state)
    ck(state.reshape(-1,2).T@state.reshape(-1,2),np.eye(2))
    carrier_rho=channel(carrier_rho); q=2.**(-n)
    ck(carrier_rho, np.array([[1-q,q/2,0],[q/2,q,0],[0,0,0]]))
    # all accessibility masks, with or without final carrier.
    for mask in range(2**n):
        keep=[j for j in range(n) if mask>>j&1]; k=next((j for j in range(n) if j not in keep),n)
        for carrier in (False,True):
            p,td=analyse(state,n,keep,carrier)
            if k==n and carrier: expect,dist=1.,1.
            else: expect=max(0.,1-1.25*2.**(-k)); dist=np.sqrt(1-2.**(-k))
            ck(p,expect); ck(td,dist); partitions+=1
            if k==n and not carrier: table.append(dict(n=n,exact_heralded=p,phase_trace_distance=td,carrier_population_x=q))
print(json.dumps(dict(checks=checks,partitions=partitions,max_residual=max_res,record_only=table,source='PR365 stopped Kraus equations independently reconstructed; no original runtime claim'),indent=2,sort_keys=True))
