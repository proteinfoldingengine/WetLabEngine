"""Targetless capacity: reconstruct the pinned stopped instrument and check
full-interchange symmetry, fixed finite accessible domain and sharp controls.
No inherited caller, autonomous coupling or physical access law is claimed.
"""
import itertools, json, math
import numpy as np
from scipy.linalg import expm
rng = np.random.default_rng(20261213)
checks = 0
max_error = 0.

def ck(x,y,tol=3e-10):
    global checks,max_error
    err=float(np.max(np.abs(np.asarray(x)-np.asarray(y))))
    checks+=1;max_error=max(max_error,err)
    assert err<tol,(checks,err)

def dag(a):return a.conj().T
def pr(v):return np.outer(v,v.conj())
def powk(a,n):
    out=np.ones((1,1))
    for _ in range(n):out=np.kron(out,a)
    return out
z,x,u=np.eye(3); I=np.eye(3)
# Reconstructed equations of predictive_consumer.py at 33710b92..., blob
# 9ecbd92ccde7c8e60b245d5939551ed02e384ae0, and PR365 stopped receiver.
n0=z;n1=(z+x)/np.sqrt(2);n2=(z+x+u)/np.sqrt(3)
P0,P1,P2=[I-pr(v) for v in (n0,n1,n2)]
K=[I-P0,(I-P1)@P0,(I-P2)@P1@P0,(I-P0)@P2@P1@P0,P0@P2@P1@P0]
ck(sum(dag(k)@k for k in K),I);ck(dag(K[2])@K[2],pr(u)/3)
# all-L tag order 1,3,4; targetless test uses all logical x's.
J=np.stack([K[j]@x for j in (1,3,4)])
a=np.array([1,-1,0])/2;b=np.array([1,0,1])/2
ck(J,np.column_stack([a,b,np.zeros(3)]));ck(K[0]@x,0);ck(K[2]@x,0)
R=J.T@J.conj();ck(R,[[.5,.25,0],[.25,.5,0],[0,0,0]])
# A fixed local carrier rotation sends the higher-weight eigenvector to z.
L=np.array([[1,1,0],[-1,1,0],[0,0,np.sqrt(2)]])/np.sqrt(2)
ck(L@R@dag(L),np.diag([.75,.25,0]));ck(dag(L)@L,I)

def indices(m):return np.array(list(itertools.product(range(3),repeat=m)))
def perm_matrices(m):
    B=np.eye(3**m).reshape(*([3]*m),3**m)
    return [B.transpose(*p,m).reshape(3**m,3**m) for p in itertools.permutations(range(m))]
def measure(Y,words):
    # record rows, carrier columns, probabilities computed without resolution
    prob=np.sum(abs(Y)**2,axis=0)
    return np.array([np.dot(prob,(words!=0).sum(1)/words.shape[1]),np.dot(prob,(words==2).sum(1)/words.shape[1]),prob[0]])
def rotation(v,w,theta):
    c,s=np.cos(theta),np.sin(theta)
    return np.eye(len(v))+(c-1)*(pr(v)+pr(w))+s*(np.outer(w,v.conj())-np.outer(v,w.conj()))

rows=[];spectrum_checks=0;joint_controls=0
for m in range(1,6):
    words=indices(m);n=3**m;Y=powk(J,m);Y0=Y@powk(L,m).T
    ck(np.linalg.norm(Y)**2,1);ck(measure(Y,words),[.5,0,2**(-m)]);ck(measure(Y0,words),[.25,0,(3/4)**m])
    # exact count of quiet energy levels and spectrum (Gibbs/rearrangement).
    occ=np.arange(m+1);eig=np.array([(.75)**(m-i)*(.25)**i for i in occ]);mult=np.array([math.comb(m,i) for i in occ]);
    ck(sum(mult*eig),1);ck(sum(mult*eig*occ),m/4);spectrum_checks+=2
    # Full carrier spectrum preserved by allowed operations; energy sorting is
    # a universal lower bound for this spectrum, independent of block details.
    e=(words!=0).sum(1)+(m-1)*(words==2).sum(1)
    rr=np.linalg.eigvalsh(Y.T@Y.conj())[::-1]
    ck(np.dot(rr,np.sort(e)),m/4)
    ck(rr[0],(.75)**m)
    # Sharp near-boundary construction in the fully symmetric sector: mix
    # |x>^m and symmetric one-u, all other carriers z.
    xx=np.zeros(n);xx[np.flatnonzero(np.all(words==1,axis=1))[0]]=1
    su=((words==2).sum(1)==1)&((words==0).sum(1)==m-1);w=su.astype(float)/np.sqrt(m)
    ck(np.linalg.norm(w),1);ck(np.vdot(xx,w),0)
    max_bright=(.25)**m/m
    frontier=[]
    for theta in np.linspace(0,np.pi/2,9):
        U=rotation(xx,w,theta);out=Y0@U.T
        d,bri,allz=measure(out,words)
        expected=max_bright*np.sin(theta)**2
        ck([d,bri],[.25-(m-1)*expected,expected]);ck(allz,(.75)**m);ck(d+(m-1)*bri,.25)
        ck(dag(U)@U,np.eye(n));frontier.append([float(d),float(bri)])
        # Equality construction is permutation invariant; adjacent swaps suffice.
        for k in range(m-1):
            p=list(range(m));p[k],p[k+1]=p[k+1],p[k]
            perm=np.eye(n).reshape(*([3]*m),n).transpose(*p,m).reshape(n,n)
            ck(U@perm,perm@U)
    # Independent random commuting-unitary controls on carrier for small m.
    # This tests examples, not the general representation theorem.
    if m<=3:
        Ps=perm_matrices(m)
        for _ in range(12):
            H=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));H=(H+dag(H))/2
            H=sum(p@H@p.T for p in Ps)/len(Ps);U=expm(1j*H/max(1,np.linalg.norm(H,2)))
            for p in Ps:ck(U@p,p@U)
            out=Y@U.T;ck(np.linalg.eigvalsh(out.T@out.conj())[::-1],rr)
            d,bri,allz=measure(out,words);assert d+(m-1)*bri>=.25-1e-10 and allz<=(.75)**m+1e-10
    # Record-irrep-controlled joint unitaries commuting with common G and
    # full pair exchange. On symmetric input their action equals a carrier-only
    # permutation-invariant unitary. Explicit two- and three-pair controls.
    if m in (2,3):
        perms=list(itertools.permutations(range(m)));Ps=perm_matrices(m)
        signs=[(-1)**sum(p[i]>p[j] for i in range(m) for j in range(i+1,m)) for p in perms]
        sym=sum(Ps)/len(Ps);anti=sum(s*p for s,p in zip(signs,Ps))/len(Ps)
        sectors=[sym,anti] if m==2 else [sym,anti,np.eye(n)-sym-anti]
        ck(sum(sectors),np.eye(n))
        for _ in range(8):
            us=[]
            for q in sectors:
                h=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));h=(h+dag(h))/2
                h=sum(p@h@p.T for p in Ps)/len(Ps)
                us.append(expm(1j*h/max(1,np.linalg.norm(h,2))))
            out=sum(q@Y@v.T for q,v in zip(sectors,us))
            ue=sum(v@q for q,v in zip(sectors,us))
            ck(dag(ue)@ue,np.eye(n));ck(out,Y@ue.T)
            ck(np.linalg.eigvalsh(out.T@out.conj())[::-1],rr)
            for p in Ps:ck(ue@p,p@ue)
            d,bri,allz=measure(out,words);assert d+(m-1)*bri>=.25-1e-10 and allz<=(.75)**m+1e-10
            joint_controls+=1
    rows.append({'participants':m,'identity_nonanchor_per_participant':.5,'quiet_optimal_nonanchor_per_participant':.25,'max_all_anchor':(.75)**m,'sharp_frontier_max_bright_per_participant':max_bright,'sharp_frontier_min_nonanchor_at_endpoint':.25-(m-1)*max_bright,'frontier':frontier})
# Remove full exchange symmetry, retain common record U(3) covariance, m=2.
Y=powk(J,2)@powk(L,2).T;words=indices(2);swap=perm_matrices(2)[1];S=(np.eye(9)+swap)/2;A=(np.eye(9)-swap)/2
zz=np.kron(z,z);xx=np.kron(x,x);anti=(np.kron(z,x)-np.kron(x,z))/np.sqrt(2)
Us=rotation(xx,anti,np.pi/2);Ua=rotation(anti,zz,np.pi/2)
out=S@Y@Us.T+A@Y@Ua.T
ck(measure(out,words),[.125,0,.75]);ck(np.linalg.norm(out)**2,1)
# The constructed U is a fixed joint record/carrier unitary, covariant under
# any common record-frame G but NOT under simultaneous participant exchange.
full=np.kron(S,Us)+np.kron(A,Ua);ck(dag(full)@full,np.eye(81));exchange=np.kron(swap,swap)
exchange_res=float(np.linalg.norm(full@exchange-exchange@full));assert exchange_res>1
for _ in range(16):
    Z=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));G=np.linalg.qr(Z)[0];g=np.kron(powk(G,2),np.eye(9));ck(full@g,g@full)
# Original single local stopped channel, if one grants NEW records, can
# settle further without K2: this is outside fixed-domain unitary premise.
rho=R.copy();quiet_decay=[]
for _ in range(6):
    rho=sum(k@rho@dag(k) for k in K);quiet_decay.append(float(rho[1,1].real));ck(rho[2,2],0)
ck(quiet_decay,[.25,.125,.0625,.03125,.015625,.0078125])
print(json.dumps({'source':'PR365/predictive_consumer stopped Kraus equations reconstructed, not stock import','checks':checks,'max_residual':max_error,'m_values':rows,'exchange_broken_control':{'nonanchor_per_participant':.125,'bright':0,'all_anchor_probability':.75,'exchange_commutator_frobenius':exchange_res},'fresh_record_outside_scope':quiet_decay,'random_symmetric_unitary_controls':36,'joint_sector_unitary_controls':joint_controls,'common_frame_covariance_controls':16},indent=2,sort_keys=True))
