"""Relational phase access: reconstructed stopped writer; no native invocation claim."""
import itertools, math, json
import numpy as np
rng=np.random.default_rng(20261213)
checks=0; maxerr=0.
def ck(a,b,tol=3e-11):
    global checks,maxerr
    e=float(np.max(np.abs(np.asarray(a)-np.asarray(b)))); checks+=1; maxerr=max(maxerr,e); assert e<tol,(checks,e)
def dag(a): return a.conj().T
def pr(v): return np.outer(v,v.conj())
def td(A): return float(np.sum(np.abs(np.linalg.eigvalsh((A+dag(A))/2)))/2)
# From predictive_consumer.py, pinned 33710b92..., blob 9ecbd92... .
z,x,u=np.eye(3); I=np.eye(3); P0,P1,P2=[I-pr(v/np.linalg.norm(v)) for v in (z,z+x,z+x+u)]
K=[I-P0,(I-P1)@P0,(I-P2)@P1@P0,(I-P0)@P2@P1@P0,P0@P2@P1@P0]; V=np.stack(K)
ck(sum(dag(k)@k for k in K),I); ck(dag(K[2])@K[2],pr(u)/3)
a=(np.eye(5)[1]-np.eye(5)[3])/2; b=(np.eye(5)[1]+np.eye(5)[4])/2; zero=np.eye(5)[0]
ck(V[:,:,0],np.outer(zero,z)); ck(V[:,:,1],np.outer(a,z)+np.outer(b,x)); ck([a@a,b@b,a@b],[.5,.5,.25])
v0=V[:,:,0].ravel(); vx=V[:,:,1].ravel(); ck(np.vdot(v0,vx),0); ck(np.linalg.norm(vx),1)
# Logical patterns: exact central U(1) twirl (pinch by total L occupancy).
def logical_density(n,p,theta):
    ref=np.array([np.sqrt(1-p),np.sqrt(p)],complex); target=np.array([1,np.exp(1j*theta)])/np.sqrt(2)
    psi=target
    for _ in range(n): psi=np.kron(psi,ref)
    q=np.array([j.bit_count() for j in range(2**(n+1))]); return pr(psi)*(q[:,None]==q[None,:])
def formula(n,p):
    w=[math.comb(n,j)*p**j*(1-p)**(n-j) for j in range(n+1)]
    return sum(np.sqrt(w[j]*w[j-1]) for j in range(1,n+1))
for n in range(7):
    for p in (0.,.1,.25,.5,.8,1.):
        for th in (.31,np.pi,1.7):
            D=td(logical_density(n,p,0)-logical_density(n,p,th)); ck(D,formula(n,p)*abs(np.sin(th/2)))
# Explicit invariant optimum for n=1 with physical pair outputs; reduce to
# accessible target/ref record/carrier subsets by tracing their own carriers.
# U(3) Haar on one occupied L record: twirl |i><j| -> delta_ij I_L/3.
# After central pinch only total-degree-one target/ref cross terms survive.
# Compute joint contrast by finite Weyl twirl (exact on fundamental rep),
# using physical vacuum/occupied basis; central U(1) pinching already done.
Lidx=[1,3,4]; omega=np.exp(2j*np.pi/3); shift=np.roll(np.eye(3),1,axis=0); clock=np.diag([1,omega,omega**2]);
def phase_pair_cross(G):
    W=np.eye(5,dtype=complex); W[np.ix_(Lidx,Lidx)]=G
    w=np.kron(W,I)@vx
    return .5*(pr_cross(np.kron(v0,w),np.kron(w,v0)))
def pr_cross(l,r): return np.outer(l,r.conj())+np.outer(r,l.conj())
def reduce_pair(A,keep):
    dims=[5,3,5,3]; trace=[j for j in range(4) if j not in keep]; order=list(keep)+trace
    da=math.prod(dims[j] for j in keep); db=math.prod(dims[j] for j in trace)
    B=A.reshape(dims+dims).transpose(order+[j+4 for j in order]).reshape(da,db,da,db)
    return np.einsum('aibi->ab',B)
D=sum(phase_pair_cross(np.linalg.matrix_power(shift,j)@np.linalg.matrix_power(clock,k)) for j in range(3) for k in range(3))/9
# Check pair access: entire pair, target carrier removed, reference carrier removed, both removed.
access={}
for label,keep,expected in [('both_full_pairs',[0,1,2,3],.5),('target_record_ref_full',[0,2,3],np.sqrt(5)/8),('target_full_ref_record',[0,1,2],np.sqrt(5)/8),('records_only',[0,2],.25),('target_only',[0,1],0.),('carriers_only',[1,3],0.)]:
    actual=td(reduce_pair(D,keep)); ck(actual,expected); access[label]=actual
# Exact common U(3) invariant operator, verify 30 independent random frames.
for _ in range(30):
    G=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
    W=np.eye(5,dtype=complex); W[np.ix_(Lidx,Lidx)]=G; U=np.kron(np.kron(W,I),np.kron(W,I))
    ck(U@D@dag(U),D)
    # Twirl fixed known x reference: no cross term across total degrees.
    # Independently randomized phase references: independent charge pinch kills contrast.
# Full pair swap is invariant and the symmetric-sector effect attains 1/2 contrast.
Swap=np.eye(225).reshape(15,15,225).transpose(1,0,2).reshape(225,225)
ck(np.trace(((np.eye(225)+Swap)/2)@D),.5)
# No phase-asymmetric reference: create mutual coherence within one occupation
# sector by a supplied exchange pulse exp(i t Swap). Each pair marginal is blind.
# Stay in span{|vx,v0>,|v0,vx>}; analytic plus physical vector controls.
l=np.kron(vx,v0); r=np.kron(v0,vx); ck(Swap@l,r); ck(Swap@r,l)
for t in np.linspace(0,np.pi/2,17):
    pos=np.cos(t)*l+1j*np.sin(t)*r; neg=np.cos(t)*l-1j*np.sin(t)*r
    diff=pr(pos)-pr(neg); ck(td(diff),abs(np.sin(2*t))); ck(reduce_pair(diff,[0,1]),0); ck(reduce_pair(diff,[2,3]),0)
    # Additional same positive pi/4 pulse converts relative phase into population.
    outp=(pos+1j*Swap@pos)/np.sqrt(2); outm=(neg+1j*Swap@neg)/np.sqrt(2)
    ck(abs(np.vdot(l,outm))**2-abs(np.vdot(l,outp))**2,np.sin(2*t))
# Same forward pulse twice versus an intermediate pinching of the relational
# pattern. The original receiver K0 reads the consequence on the target carrier.
U=(np.eye(225)+1j*Swap)/np.sqrt(2)
psi=U@l; coherent=pr(psi); pooled=(pr(l)+pr(r))/2
Pocc=np.kron(np.kron(np.diag([0,1,0,1,1]),I),np.eye(15))
E0=np.kron(np.kron(np.eye(5),dag(K[0])@K[0]),np.eye(15))
pop=[float(np.trace(Pocc@U@rho@dag(U)).real) for rho in (coherent,pooled)]
read=[float(np.trace(E0@U@rho@dag(U)).real) for rho in (coherent,pooled)]
ck(pop,[0,.5]); ck(read,[1,.75]); ck(td(reduce_pair(coherent-pooled,[0,1])),0); ck(td(reduce_pair(coherent-pooled,[2,3])),0)
for _ in range(8):
    G=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
    W=np.eye(5,dtype=complex); W[np.ix_(Lidx,Lidx)]=G; W=np.kron(np.kron(W,I),np.kron(W,I))
    ck(W@U,U@W); ck(W@E0,E0@W)
    ck([np.trace(E0@U@W@rho@dag(W)@dag(U)).real for rho in (coherent,pooled)],read)
result={'exchange_native_K0':[read[0],read[1]],'exchange_target_occupancy':pop,'checks':checks,'max_residual':maxerr,'common_frame_trials':30,'binomial_formula_tests':7*6*3,'access_n1':access,'balanced_reference_curve':{str(n):float(formula(n,.5)) for n in [0,1,2,3,4,8,16,32,64]},'source_scope':'reconstructed pinned stopped projectors; supplied common frame restriction, reference preparations, coherent access and exchange diagnostic; no native caller or physical symmetry derivation'}
print(json.dumps(result,indent=2,sort_keys=True))
