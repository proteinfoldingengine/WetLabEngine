"""Relational phase memory for the original stopped writer.
Reconstructed pinned projector equations, not a stock runtime import.
"""
import itertools
import json
import math
import numpy as np

rng = np.random.default_rng(20261213)
checks = 0
residual = 0.0

def ck(a, b, tol=2e-11):
    global checks, residual
    v = float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
    checks += 1
    residual = max(residual, v)
    assert v < tol, (checks, v)

def pr(v):
    return np.outer(v, v.conj())

# predictive_consumer.py, pin 33710b92f7d89e6bdc73c31d49f0fe50c6010c38,
# blob 9ecbd92ccde7c8e60b245d5939551ed02e384ae0. Five stopped legs.
z, x, u = np.eye(3)
I = np.eye(3)
P0, P1, P2 = [I-pr(q/np.linalg.norm(q)) for q in (z,z+x,z+x+u)]
K = [I-P0, (I-P1)@P0, (I-P2)@P1@P0, (I-P0)@P2@P1@P0, P0@P2@P1@P0]
V = np.stack(K)
ck(sum(k.conj().T@k for k in K), I)
ck(K[0].conj().T@K[0], pr(z))
ck(K[2].conj().T@K[2], pr(u)/3)
e0 = np.eye(5)[0]
a = (np.eye(5)[1]-np.eye(5)[3])/2
b = (np.eye(5)[1]+np.eye(5)[4])/2
ck(V[:,:,0],np.outer(e0,z)); ck(V[:,:,1],np.outer(a,z)+np.outer(b,x))
ck([a@a,b@b,a@b],[.5,.5,.25])
L = [1,3,4]

def tensor(*vs):
    t = np.ones(1)
    for v in vs:
        t = np.kron(t,v)
    return t

def writer(n):
    W=np.eye(3)[:,:2]
    for _ in range(n):
        W=np.einsum('koi,...ij->...koj',V,W)
    return W

def vac_contraction(W, keep, carrier):
    # Partial trace of |W x><W z|: inaccessible factors are contracted
    # against the pure vacuum column. Return the retained ket factor.
    n=W.ndim-2
    idx=[slice(None) if j in keep else 0 for j in range(n)]
    idx += [slice(None) if carrier else 0,1]
    return W[tuple(idx)].reshape(-1)

def degree_components(f, nr, carrier=False):
    shape=[5]*nr+([3] if carrier else [])
    T=f.reshape(shape)
    comps=[]
    for j in range(nr+1):
        # Only prefix-occupied patterns survive, all later accessible labels vacuum.
        idx=[L if i<j else [0] for i in range(nr)]+([list(range(3))] if carrier else [])
        if idx:
            comps.append(T[np.ix_(*idx)].reshape(-1))
        else:
            comps.append(T.reshape(-1))
    ck(sum(np.vdot(t,t).real for t in comps), np.vdot(f,f).real)
    return comps

# All access masks, with/without carrier, checked by the actual finite tensor.
W={n:writer(n) for n in range(1,6)}
access_cases=0
for n,A in W.items():
    ck(A.reshape(-1,2).conj().T@A.reshape(-1,2),np.eye(2))
    for mask in range(2**n):
        keep=[j for j in range(n) if mask>>j&1]
        k=next((j for j in range(n) if j not in keep),n)
        for c in (False,True):
            f=vac_contraction(A,keep,c)
            parts=degree_components(f,len(keep),c)
            weights=[np.vdot(p,p).real for p in parts]
            expected=[0.]+[2.**(-j) if j<=k else 0. for j in range(1,len(keep)+1)]
            if c and k==n:
                expected[-1]+=2.**(-n)
            ck(weights,expected)
            ck(np.vdot(f,f).real,1. if c and k==n else 1-2.**(-k))
            access_cases+=1

# Record-only two-path phase contrast. A common central U(1) twirl retains
# only j=j' cross blocks. Full U(3) twirl has same norm because the
# common-frame matched-pattern swap is an invariant optimal witness.
# Verify explicit block norms and the invariant swap witness in random frames.
frames=24
pair_cases=0
for _ in range(frames):
    G=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
    for k,l in [(0,3),(1,1),(1,4),(2,3),(3,3),(4,5)]:
        n,m=max(k,1),max(l,1)
        f=vac_contraction(W[n],list(range(k)),False)
        g=vac_contraction(W[m],list(range(l)),False)
        fs=degree_components(f,k); gs=degree_components(g,l)
        # compare source component shapes and explicit common rotated vector overlaps
        d=0.
        for j in range(1,min(k,l)+1):
            R=G
            for _j in range(j-1): R=np.kron(R,G)
            A=R@fs[j]; B=R@gs[j]
            # rank-one cross-block trace norm = product of vector norms.
            weight=np.linalg.norm(A)*np.linalg.norm(B)
            # Matching pattern-exchange trace reaches same weight for common G.
            ck(np.vdot(B,A),weight)
            ck(weight,2.**(-j))
            d+=weight
        ck(d,1-2.**(-min(k,l)))
        ck(np.linalg.norm(f)*np.linalg.norm(g),math.sqrt((1-2.**(-k))*(1-2.**(-l))))
        pair_cases+=1

# Direct central twirl in a compact record-only two-path basis for n=m<=3.
# Each side's vacuum and degree-j occupied vector are orthogonal. This
# explicitly constructs the phase-pair difference after tracing the carriers.
dense_cases=0
for k,l in itertools.product(range(1,4), repeat=2):
    for delta in (0.,.3,math.pi/2,math.pi,1.9*math.pi):
        va=np.r_[0.,np.sqrt(2.**(-np.arange(1,k+1)))]
        vb=np.r_[0.,np.sqrt(2.**(-np.arange(1,l+1)))]
        ea=np.eye(k+1)[0]; eb=np.eye(l+1)[0]
        A=np.kron(va,eb); B=np.kron(ea,vb)
        c=(1-np.exp(-1j*delta))/2
        cross=c*np.outer(A,B.conj())
        Delta=cross+cross.conj().T
        # Degrees on both paths; average a finite exact roots-of-unity design.
        deg=(np.arange(k+1)[:,None]+np.arange(l+1)[None,:]).reshape(-1)
        q=k+l+1
        twirl=np.zeros_like(Delta)
        for r in range(q):
            ph=np.exp(2j*np.pi*r*deg/q)
            twirl+=ph[:,None]*Delta*ph.conj()[None,:]/q
        d=np.sum(abs(np.linalg.eigvalsh(twirl)))/2
        ck(d,abs(math.sin(delta/2))*(1-2.**(-min(k,l))))
        # Independently unknown path phases: averaging a relative phase kills all cross terms.
        degA=np.repeat(np.arange(k+1),l+1)
        separate=np.zeros_like(twirl)
        for r in range(q):
            ph=np.exp(2j*np.pi*r*degA/q)
            separate+=ph[:,None]*twirl*ph.conj()[None,:]/q
        ck(separate,0)
        dense_cases+=1

# Differential phase controls. For each j, gamma_j = E product of relative
# unit-modulus phases of the first j occupied slots. No iid assumption.
# Independently randomized ±1 at each slot vs the same hidden ±1 at all slots.
noise_cases=0
curves=[]
for n in range(1,9):
    strings=np.array(list(itertools.product([-1.,1.],repeat=n)))
    iid=np.cumprod(strings,axis=1).mean(axis=0)
    shared=np.cumprod(np.vstack([np.ones(n),-np.ones(n)]),axis=1).mean(axis=0)
    weights=2.**(-np.arange(1,n+1))
    ck(iid,0); ck(shared, (np.arange(1,n+1)%2==0).astype(float))
    D_echo=float(weights@abs(shared)); D_iid=float(weights@abs(iid)); D_ideal=float(sum(weights))
    ck(D_echo,(1-4.**(-math.floor(n/2)))/3)
    # Same random phase at paired slots cancels exactly for every matched degree.
    common=np.cumprod(strings*strings.conj(),axis=1).mean(axis=0)
    ck(common,1); ck(weights@abs(common),D_ideal)
    # First physical record omitted is not a phase-noise channel: cross ket vanishes.
    first_gap=vac_contraction(W[min(n,5)],list(range(1,min(n,5))),True)
    ck(first_gap,0)
    for gamma in (0.,.25,.5,.8,1.):
        # independent relative phase with prescribed real mean gamma
        signs_prob=np.prod((1+gamma*strings)/2,axis=1)
        vals=signs_prob@np.cumprod(strings,axis=1)
        ck(vals,gamma**np.arange(1,n+1))
        target=(gamma/2)*(1-(gamma/2)**n)/(1-gamma/2)
        ck(weights@abs(vals),target)
        noise_cases+=1
    curves.append(dict(records=n,ideal=D_ideal,independent_balanced_phase=D_iid,correlated_sign_echo=D_echo,first_record_inaccessible=0.))

# With both complete matched histories and both final carriers, every sector
# has identical rotated occupied-path states; sum their weights is exactly one.
full_cases=0
for n,A in W.items():
    f=vac_contraction(A,list(range(n)),True)
    parts=degree_components(f,n,True)
    ck(sum(np.linalg.norm(v)**2 for v in parts[1:]),1)
    full_cases+=1

print(json.dumps(dict(checks=checks,max_residual=residual,access_partitions=access_cases,common_frame_trials=frames,matched_pair_cases=pair_cases,dense_central_twirl_cases=dense_cases,iid_phase_strength_cases=noise_cases,complete_pair_cases=full_cases,record_depth_explicit_max=5,noise_depth_max=8,curves=curves,echo_limit=1/3,source_scope='reconstructed pinned stopped legs; prescribed writers, supplied access, common symmetry and phase-noise controls; not native invocation'),indent=2,sort_keys=True))
