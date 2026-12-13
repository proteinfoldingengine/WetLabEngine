"""Conditional recontact and finite exact observability certificate; not native initiation."""
import hashlib, json
from pathlib import Path
import numpy as np
import weak_ray as w
import event_geometry as g

for mod, sha in [(w,'1fb8d150a2e1373a094346dcceb8886e7b37ae65'),(g,'c1dd465dcf8e7cb9f4dacc4c3e7a798ae870185f')]:
    raw=Path(mod.__file__).read_bytes()
    assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==sha
I=np.eye(3); z,x,u=I; d=(x+u)/np.sqrt(2); n1=(z+x)/np.sqrt(2); n2=(z+x+u)/np.sqrt(3)
p=w.projector; B=p(u); F=np.kron(I,B)/3
move=lambda a,b:g.canonical_transport(p(a),p(b))
controlled=lambda bs:sum(np.kron(p(e),b) for e,b in zip(I,bs))
old=[move(n1,z),move(n2,z),I]; cal=[old[0],move(d,x)@old[1],move(d,x)]
rays=[*I]+[(I[i]+v*I[j])/np.sqrt(2) for i in range(3) for j in range(i+1,3) for v in (1,1j)]
weak=[np.kron(w.kraus(p(q),.5),I) for q in rays]
# Each K=(I+Q)/sqrt(2). Omit nonzero scalar for rank calculation.
# Reduce Q(sqrt(2),sqrt(3),i) modulo a prime that splits all generators.
P=1009; inv=lambda k:pow(int(k),-1,P); rt=lambda n:next(k for k in range(P) if k*k%P==n%P)
s2,s3,ii=map(rt,(2,3,-1)); h=inv(2); r2=inv(s2); r3=inv(s3); E=np.eye(3,dtype=np.int64)
Az=np.array([[r2,r2,0],[-r2,r2,0],[0,0,1]],dtype=np.int64)%P
Ax=np.array([[r3,r3,r3],[-r3,(1+r3)*h,(r3-1)*h],[-r3,(r3-1)*h,(1+r3)*h]],dtype=np.int64)%P
Au=np.array([[1,0,0],[0,r2,r2],[0,-r2,r2]],dtype=np.int64)%P
mold=[Az,Ax,E]; mcal=[Az,Au@Ax%P,Au]
mweak=[]
for j in range(3):
    Q=np.zeros((3,3),dtype=np.int64); Q[j,j]=1; mweak.append(np.kron(E+Q,E)%P)
for j in range(3):
    for k in range(j+1,3):
        for v in (1,ii):
            Q=np.zeros((3,3),dtype=np.int64); Q[j,j]=Q[k,k]=h; Q[k,j]=h*v; Q[j,k]=h*(1 if v==1 else -v)
            mweak.append(np.kron(E+Q,E)%P)

def certify(blocks):
    U=sum(np.kron(np.diag(E[j]),a) for j,a in enumerate(blocks))%P
    assert np.array_equal(U.T@U%P,np.eye(9,dtype=np.int64))
    ops=[(a,a) for a in mweak]+[(U,U.T)]
    # Echelon uses real words, not linear-combination proxies, for propagation.
    piv={}; frontier=[]; accepted=[]
    def add(A,word):
        v=A.flatten().copy()%P
        for j in sorted(piv): v=(v-v[j]*piv[j])%P
        nz=np.flatnonzero(v)
        if len(nz):
            j=int(nz[0]); piv[j]=v*inv(v[j])%P; frontier.append((A,word)); accepted.append(word)
    add(np.kron(E,np.diag(E[2])),[]); profile=[len(piv)]
    while frontier and len(piv)<81:
        prev=frontier; frontier=[]
        for A,word in prev:
            for i,(op,adj) in enumerate(ops): add(adj@A@op%P,[i]+word)
        profile.append(len(piv))
    assert len(piv)==81,profile
    return profile,accepted

def numerical(ops,words):
    vals=[]
    for word in words:
        A=F.copy()
        for j in word[::-1]:A=ops[j].conj().T@A@ops[j]
        vals.append(A)
    # Exact modular certification does not depend on numerical singular values.
    M=np.array([a.flatten() for a in vals]); s=np.linalg.svd(M,compute_uv=False)
    return vals,float(s[-1]),float(s[0])

def depol_pointer(rho):
    oldrho=np.einsum('aiaj->ij',rho.reshape(3,3,3,3))
    return 7*rho/8+np.kron(I/3,oldrho)/8

def check_case(name,blocks,mblocks):
    U=controlled(blocks); assert np.allclose(U.conj().T@U,np.eye(9)); profile,words=certify(mblocks)
    vals,small,large=numerical(weak+[U],words)
    # Equal marginals, opposite relative phase: a joint coherence distinction.
    v1=(np.kron(z,z)+1j*np.kron(x,x))/np.sqrt(2); v2=(np.kron(z,z)-1j*np.kron(x,x))/np.sqrt(2)
    delta=p(v1)-p(v2); gaps=[float(np.trace(A@delta).real) for A in vals]; k=int(np.argmax(np.abs(gaps))); assert abs(gaps[k])>1e-6
    T=lambda A:sum(a.conj().T@A@a for a in blocks)/3
    A=T(B); A2=T(A); ev=np.linalg.eigvalsh(A2); assert ev[0]>0
    lb=ev[0]/192 # 1/8 squared times 1/3
    # Include a previously dark old state and 200 arbitrary joint mixed/pure states.
    rng=np.random.default_rng(20261213); min_seen=1.; checks=0
    cases=[p(np.kron(z,z)),p(np.kron(x,x)),p(np.kron(u,z))]
    for _ in range(200):
        V=rng.normal(size=(9,3))+1j*rng.normal(size=(9,3)); rho=V@V.conj().T; cases.append(rho/np.trace(rho))
    for rho in cases:
        out=rho
        for _ in range(2):out=U@depol_pointer(out)@U.conj().T
        hit=float(np.trace(F@out).real); assert hit>=lb-1e-12; min_seen=min(min_seen,hit); checks+=1
    # Dark invariance if and only if no earlier transport is admitted in this control.
    P0,P1,P2=[I-p(q) for q in (z,n1,n2)]
    legs=[I-P0,(I-P1)@P0,(I-P2)@P1@P0,(I-P0)@P2@P1@P0,P0@P2@P1@P0]
    D=I-B; assert all(np.linalg.norm(B@l@D)<1e-12 for l in legs); assert np.allclose(legs[2].conj().T@legs[2],B/3)
    return dict(modular_rank_profile=profile,rank_certificate_words=words,numerical_smallest_singular_value=small,numerical_largest_singular_value=large,phase_witness_word=words[k],phase_witness_signed_density_gap=gaps[k],one_round_effect_eigenvalues=np.linalg.eigvalsh(A).tolist(),two_round_effect_eigenvalues=ev.tolist(),uniform_two_round_probability_lower_bound=float(lb),tested_states=checks,minimum_observed_probability=min_seen)
res=dict(prime=P,roots={'sqrt2':s2,'sqrt3':s3,'i':ii},operation_indices={'0..8':'inherited selected weak rays in order defined in source','9':'controlled transport'},original=check_case('original',old,mold),calibrated=check_case('calibrated',cal,mcal))
print(json.dumps(res,indent=2,sort_keys=True))
