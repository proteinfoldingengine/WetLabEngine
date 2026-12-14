"""Conditional reconstruction of pinned stopped writer. Python 3, NumPy, SymPy.
No stock runtime import. Same-history reference tests; no derived contact.
"""
import itertools, math
import numpy as np
import sympy as s
from collections import Counter
I=np.eye(3); z,x,u=I
P=lambda v: np.outer(v,v.conj()); dag=lambda a:a.conj().T
p0,p1,p2=[I-P(v/np.linalg.norm(v)) for v in (z,z+x,z+x+u)]
K=[I-p0,(I-p1)@p0,(I-p2)@p1@p0,(I-p0)@p2@p1@p0,p0@p2@p1@p0]
L=[np.kron(I,k) for k in K]
act=lambda a,r:a@r@dag(a)
old=lambda r:np.einsum('aiaj->ij',r.reshape(3,3,3,3))
counts=Counter(); maxerr=0.
def ck(name,a,b):
    global maxerr
    e=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
    assert e<2e-12,(name,e)
    counts[name]+=1;maxerr=max(maxerr,e)
ck('complete',sum(dag(k)@k for k in K),I)
for j in range(1,5): ck('vacuum absorbing',K[j]@K[0],0)
# Exact rational proof of the source-block structure and absorbing-word identity.
Is=s.eye(3); zs,xs,us=Is.columnspace(); Ps=lambda v:v*v.T/(v.T*v)[0]
q0,q1,q2=[Is-Ps(v) for v in (zs,zs+xs,zs+xs+us)]
ks=[Is-q0,(Is-q1)*q0,(Is-q2)*q1*q0,(Is-q0)*q2*q1*q0,q0*q2*q1*q0]
assert all(ks[j]*ks[0]==s.zeros(3) for j in range(1,5))
assert ks[0]==Ps(zs) and all(ks[j]*zs==s.zeros(3,1) for j in range(1,5))
# Actual source raw -> unread weak event -> idle rotation -> surviving read.
n2=(z+x+u)/math.sqrt(3); d=(x+u)/math.sqrt(2)
v=np.array([math.sqrt(3),math.sqrt(2),math.sqrt(6)])
B0=np.vstack([np.zeros((3,3)),np.outer(n2,x),np.outer(z,u)])
raw=act(B0,I-P(v)/11);raw/=np.trace(raw)
rot=P(z)+np.outer(x,d)+np.outer(u,(u-x)/math.sqrt(2))
r0=act(np.kron(I,rot),7*raw/8+np.kron(I/24,old(raw)))
r=sum(act(L[j],r0) for j in (0,1,3,4))
deph=lambda a:sum(act(np.kron(I,P(v)),a) for v in I)
delta=r-deph(r)
B=delta.reshape(3,3,3,3)[:,0,:,1]
ck('source old-pointer diagonal',B.diagonal(),[1/224,11/112,1/224])
ck('source pooled coherence',np.trace(B),3/28)
ck('source contrast only zx',delta,np.kron(B,np.outer(z,x))+np.kron(dag(B),np.outer(x,z)))
# Stock history words, no contact. Stop tag2 (zero on reached plane).
# A nonzero word must be nonzero tags followed by zeros. Tag3 also resets z.
# Enumerate all distinct same-count admissible word pairs, verify each dephase
# contrast vanishes for n<=4, at EVERY boundary k (including k=0).
# Extend with one random correlated O,C preparation on D.
rng=np.random.default_rng(20261214)
Q=np.kron(I,I[:,:2]);a=rng.normal(size=(6,6))+1j*rng.normal(size=(6,6)); rr=act(Q,a@dag(a));rr/=np.trace(rr)
for n in range(1,5):
    words=[]
    for w in itertools.product((0,1,3,4),repeat=n):
        ops=[np.eye(9)]
        for j in w:ops.append(L[j]@ops[-1])
        if np.linalg.norm(ops[-1]@Q)<1e-13:continue
        assert all(j==0 for j in w[w.index(0):]) if 0 in w else True
        suf=[np.eye(9)]*(n+1)
        for k in range(n-1,-1,-1):suf[k]=suf[k+1]@L[w[k]]
        words.append((w,ops,suf))
    for k in range(n):
        for w,p,sp in words:
            for ww,pp,spp in words:
                if w.count(0)!=ww.count(0):continue
                assert (w[k]==0)==(ww[k]==0)
                for state in (r,rr):
                    mid=p[k]@state@dag(pp[k]); diff=mid-deph(mid)
                    ck('common phase fixed-count contrast',sp[k]@diff@dag(spp[k]),0)
# Coherent guard feedback lift of archived ready/skip rule, following one
# supplied contact. Only U_i z is needed on tags 0,3. Use exact pinned rays
# and not any fitted Hamiltonian. Other tags remain unchanged (stop 2).
# Sector x z-ray is derived by the archived n2->z rotation then d->x.
c=np.array([1/math.sqrt(2),1/math.sqrt(3),1.]); b=np.array([-1/math.sqrt(2),-math.sqrt(2/3),0.])
# Build complete U consistent with archived canonical rotations, not just
# a planar completion. Direct rotation for real unit rays a->b:
def move(a,b):
    c0=float(a@b)
    if np.linalg.norm(a-b)<1e-13:return I
    sn=math.sqrt(1-c0*c0);w=(b-c0*a)/sn
    return I+(c0-1)*(P(a)+P(w))+sn*(np.outer(w,a)-np.outer(a,w))
n1=(z+x)/math.sqrt(2)
Ublocks=[move(n1,z),move(d,x)@move(n2,z),move(d,x)]
# calibration third block d->x (fixes z), not a planar rotation on x,u.
for i,block in enumerate(Ublocks): ck('pinned contact on z',block@z,c[i]*z+b[i]*x)
U=sum(np.kron(P(I[i]),block) for i,block in enumerate(Ublocks))
ck('contact unitary',dag(U)@U,np.eye(9))
# T_ij=K_j U_i K_i with U_i=U for A={0,3}, otherwise identity.
# Surviving after second write (no hit on initial plane), final 2 included.
# For pair 0,3 and 3,0, both final carrier z, record antisym projector.
def pair_prob(state,contact):
    T03=L[3]@contact@L[0]; T30=L[0]@contact@L[3]
    plus=(T03+T30)/math.sqrt(2);minus=(T03-T30)/math.sqrt(2)
    return np.array([np.trace(act(plus,state)).real,np.trace(act(minus,state)).real])
for contact in (np.eye(9),U):
    T03=L[3]@contact@L[0];T30=L[0]@contact@L[3]
    off=T03@delta@dag(T30)
    p=pair_prob(r,contact);pd=pair_prob(deph(r),contact)
    # Full (not conditioned) binary complement is 1-Pminus per initial input.
    # Both diagonal probabilities unchanged.
    ck('matched resolved pair probabilities',np.trace(act(T03,delta)),0)
    ck('matched resolved pair probabilities',np.trace(act(T30,delta)),0)
    ck('antisym contrast',p[1]-pd[1],-np.trace(off).real)
    if contact is U:
        expected=1/1792+11*math.sqrt(2)/1344
        ck('source antisym exact',p[1]-pd[1],expected)
        print('feedback pair [symmetric,antisymmetric] intact:',p)
        print('feedback pair [symmetric,antisymmetric] dephased:',pd)
        print('feedback antisymmetric contrast:',p[1]-pd[1])
        # Common U(2) on both guard records: antisymmetric projector invariant.
        antisym=np.array([0,1,-1,0],complex)/math.sqrt(2);F=P(antisym)
        for _ in range(32):
            V=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
            V2=np.kron(V,V);ck('common record frame invariance',act(V2,F),F)
        # Independent record phase randomization erases only the interference.
        ck('independent record dephase erases witness',(p.sum()-pd.sum())/2,0)
        # All outcomes of unchanged resolved continuation still blind.
        for i in (0,1,3,4):
            ci=U if i in (0,3) else np.eye(9)
            for j in range(5):ck('all fine history outputs blind',act(L[j]@ci@L[i],delta),0)
        # Quiet/idleness: same valid event, omit feedback; no contrast. Also
        # pointer-u sector has U_u z=z, so its contribution is exactly zero.
        pu=np.kron(P(u),I);ck('quiet pointer u',pair_prob(act(pu,r),U),pair_prob(act(pu,deph(r)),U))
    else:
        ck('idle no antisymmetric contrast',p,pd)
        print('idle antisymmetric contrast:',p[1]-pd[1])
print('checks',sum(counts.values()),'maximum residual',maxerr)
print(dict(counts))
