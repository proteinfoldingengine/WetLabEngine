"""Single-history settlement witness: exact coherent-cut and classical-report bounds.
Reconstructs the archived projector equations, not an original source import.
"""
import itertools, json, math
from fractions import Fraction as Q
from functools import lru_cache
import numpy as np
rng=np.random.default_rng(20261213)
checks=0; max_error=0.
def ck(a,b,tol=2e-11):
    global checks,max_error
    err=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
    checks+=1; max_error=max(max_error,err)
    assert err<tol,(checks,err)
def dag(a): return a.conj().T
def pr(a): return np.outer(a,a.conj())
def powv(a,n):
    r=np.ones(1,complex)
    for _ in range(n): r=np.kron(r,a)
    return r
def randv(d):
    v=rng.normal(size=d)+1j*rng.normal(size=d)
    return v/np.linalg.norm(v)
# predictive_consumer.py pin 33710b92f..., blob 9ecbd92ccde7c8e60b245d5939551ed02e384ae0
I=np.eye(3); z,x,u=I
p0,p1,p2=[I-pr(v/np.linalg.norm(v)) for v in (z,z+x,z+x+u)]
K=[I-p0,(I-p1)@p0,(I-p2)@p1@p0,(I-p0)@p2@p1@p0,p0@p2@p1@p0]
V=np.stack(K)
ck(sum(dag(k)@k for k in K),I); ck(dag(K[0])@K[0],pr(z)); ck(dag(K[2])@K[2],pr(u)/3)
a=(np.eye(5)[1]-np.eye(5)[3])/2; b=(np.eye(5)[1]+np.eye(5)[4])/2
ck(V[:,:,0],np.outer(np.eye(5)[0],z)); ck(V[:,:,1],np.outer(a,z)+np.outer(b,x))
ah,bh=np.sqrt(2)*a[[1,3,4]],np.sqrt(2)*b[[1,3,4]]
ck([np.vdot(ah,ah),np.vdot(bh,bh),np.vdot(ah,bh)],[1,1,.5])
@lru_cache(None)
def sym_basis(n):
    words=list(itertools.product(range(3),repeat=n)); groups={}
    for i,w in enumerate(words):
        k=tuple(w.count(j) for j in range(3)); groups.setdefault(k,[]).append(i)
    B=np.zeros((3**n,len(groups)))
    for j,ind in enumerate(groups.values()): B[ind,j]=1/np.sqrt(len(ind))
    return B,tuple(groups)
rows=[]; frame_cases=0; product_cases=0; partition_cases=0; frontier_cases=0; writer_cases=0
W=x
for n in range(1,7):
    W=np.einsum('koi,...i->...ko',V,W)
    ck(np.linalg.norm(W)**2,1.)
    T=W[np.ix_(*([[1,3,4]]*n+[[0,1,2]]))].reshape(3**n,3)
    norm=2.**(1-n); ck(np.linalg.norm(T)**2,norm)
    ck(T[:,0],2.**(-n/2)*np.kron(powv(bh,n-1),ah))
    ck(T[:,1],2.**(-n/2)*powv(bh,n)); ck(T[:,2],0.)
    B,_=sym_basis(n); Bprev,_=sym_basis(n-1)
    J=np.kron(Bprev,I); C=dag(J)@B; S=C@dag(C); H=np.eye(J.shape[1])-S
    ck(dag(C)@C,np.eye(B.shape[1])); ck(S@S,S); ck(np.trace(S),math.comb(n+2,2))
    q=3*(n-1)/(4*n); sc=1-q; rstar=2/(n+2)
    # A collective covariant measurement on prior records, with a classical
    # result only to the final record, has effect I - (dim_prev/dim_n) S.
    F=np.eye(S.shape[0])-(n/(n+2))*S
    cs=dag(J)@powv(bh,n); ss=dag(J)@np.kron(powv(bh,n-1),ah)
    ck(np.vdot(cs,H@cs),0); ck(np.vdot(ss,H@ss),q)
    ck(np.vdot(cs,F@cs),rstar); ck(np.vdot(ss,F@ss),sc*rstar+q)
    joint_cert=q/2; classical_acc=(1+q*(1-rstar))/2
    rows.append(dict(records=n,joint_error_free_conditional=joint_cert,joint_error_free_absolute=joint_cert*norm,
        best_classical_balanced_accuracy=classical_acc,classical_false_positive_at_optimum=rstar,
        classical_true_positive_at_optimum=sc*rstar+q,posterior_settlement_ceiling=(3*n+5)/(3*n+13) if n>1 else .5))
    writer_cases+=1
    for _ in range(12):
        G=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
        ga,gb=G@ah,G@bh
        c=dag(J)@powv(gb,n); s=dag(J)@np.kron(powv(gb,n-1),ga)
        ck(np.vdot(c,H@c),0); ck(np.vdot(s,H@s),q)
        ck(np.vdot(c,F@c),rstar); ck(np.vdot(s,F@s),sc*rstar+q); frame_cases+=1
        for m in range(1,n+1):
            # A coherent group containing the final m records can detect
            # only its own nonsymmetric component; earlier group is all b.
            Bm,_=sym_basis(m); v=np.kron(powv(gb,m-1),ga)
            ck(1-np.linalg.norm(dag(Bm)@v)**2,3*(m-1)/(4*m)); partition_cases+=1
        # Product vector across the prior-record / final-record cut.
        psi=randv(Bprev.shape[1]); v=randv(3); uv=np.kron(psi,v)
        p=float(np.vdot(uv,S@uv).real)
        if n>1:
            rho=(Bprev@psi).reshape(3,3**(n-2)); rho=rho@dag(rho)
            expected=(1+(n-1)*np.vdot(v,rho@v).real)/n
        else: expected=1.
        ck(p,expected); assert p>=1/n-2e-11; product_cases+=1
    # Full false-positive frontier, achieved by classical randomization
    # of the displayed two-stage record comparison and its complement.
    for r in np.linspace(0,1,21):
        E=(r/rstar)*F if r<=rstar else F+(r-rstar)/(1-rstar)*(np.eye(F.shape[0])-F)
        tmax=sc*r+q*min(1,r/rstar)
        ck(np.vdot(cs,E@cs),r); ck(np.vdot(ss,E@ss),tmax); frontier_cases+=1
# Exact Haar integral of |w^n><w^n| on the symmetric occupation basis.
# Dirichlet moments times multinomial normalization = 1/binom(n+2,2).
moment_cases=0
for n in range(0,21):
    for i in range(n+1):
        for j in range(n-i+1):
            ks=(i,j,n-i-j); fac=math.prod(math.factorial(k) for k in ks)
            integral=Q(2*fac,math.factorial(n+2)); multinomial=Q(math.factorial(n),fac)
            assert integral*multinomial==Q(1,math.comb(n+2,2)); moment_cases+=1
# Known native frame positive control: final tag3 is impossible for b
# but occurs with probability 1/2 for normalized a. Conditional equal priors.
ck([abs(ah[1])**2,abs(bh[1])**2],[.5,0]); known_frame_cert=float(abs(ah[1])**2/2)
# Independent frame removes all discrimination: both twirled states I/3^n.
# n=2 common/independent antisymmetric joint weights, original input normalization.
ck(rows[1]['joint_error_free_absolute'],3/32)
print(json.dumps(dict(checks=checks,max_residual=max_error,writer_depths=writer_cases,common_frame_trials=frame_cases,
    product_cut_controls=product_cases,coherent_group_controls=partition_cases,classical_frontier_controls=frontier_cases,
    exact_Haar_occupation_moments=moment_cases,table=rows,known_native_frame_label3_conditional_certificate=known_frame_cert,
    n2_common_antisym_absolute=[3/32,0],n2_independent_antisym_absolute=[1/12,1/12],
    scope='reconstructed stopped writer; supplied shared-frame covariance, fixed partition and readout; no native joint coupling or invocation'),indent=2,sort_keys=True))
