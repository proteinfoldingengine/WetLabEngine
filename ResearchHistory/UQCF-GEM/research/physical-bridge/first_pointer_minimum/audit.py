"""Inherited first-outcome pointer on a finite weak-ray instrument; no native handoff claim."""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
from collections import Counter
import hashlib, json
import numpy as np
import weak_ray as W
import record_dilation as D
PINS={'weak_ray.py':'1fb8d150a2e1373a094346dcceb8886e7b37ae65','record_dilation.py':'2b722dc944b0c36361265fcdc6e37bc2d841067b'}
for n,sha in PINS.items():
    raw=Path(__file__).with_name(n).read_bytes()
    assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==sha
TOL=1e-10

def close(a,b):
    err=float(np.linalg.norm(np.asarray(a)-np.asarray(b)))
    assert err<TOL,err
    return err

def reduced(joint,d):
    t=joint.reshape(d,d,d,d)
    return np.einsum('aibi->ab',t),np.einsum('aiaj->ij',t)

def tail(d,eta,alpha):
    return F(d-1,d)**(d-1)*(1+eta*(alpha-F(1,d)))

def rank_exact(A):
    a=[list(r) for r in A]; rank=0
    for j in range(len(a[0])):
        pivot=next((i for i in range(rank,len(a)) if a[i][j]),None)
        if pivot is None:continue
        a[rank],a[pivot]=a[pivot],a[rank];q=a[rank][j];a[rank]=[x/q for x in a[rank]]
        for i in range(len(a)):
            if i!=rank:
                q=a[i][j];a[i]=[x-q*y for x,y in zip(a[i],a[rank])]
        rank+=1
        if rank==len(a):break
    return rank

def main():
    rng=np.random.default_rng(324);C=Counter();results=[];err=0.
    for d in (2,3,4):
        I=np.eye(d,dtype=complex); records=D.record_projectors(d)
        for frame in range(4):
            U=I if frame==0 else np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
            Q=[W.projector(U[:,i]) for i in range(d)]
            for eta in (F(1,8),F(1,2),F(7,8)):
                # Finite orthogonal ensemble with equal weights 1/d. This is a normalized
                # diagnostic discretization, not the original continuous Haar sampling law.
                K=tuple(W.kraus(q,float(eta))/np.sqrt(d) for q in Q)
                V=D.isometry_from_kraus(K)
                err=max(err,close(V.conj().T@V,I));assert D.kraus_span_rank(K)==d
                C['isometries']+=1
                h=F(d-1,d)**(d-1)
                p=tail(d,eta,F(1,d)+eta*F(d-1,d));q=tail(d,eta,F(1,d)-eta/F(d))
                B=[[p if i==j else q for j in range(d)] for i in range(d)]
                assert p-q==eta**2*h and rank_exact(B)==d
                C['exact_probability_rank_checks']+=1
                if frame==0:results.append(dict(d=d,eta=str(eta),same_tail=str(p),different_tail=str(q),gap=str(p-q),classical_rank=rank_exact(B),quantum_dimension_lower_bound=int(np.ceil(np.sqrt(d)))))
                for rho in (I/d,U@np.diag(np.arange(1,d+1)/sum(range(1,d+1)))@U.conj().T):
                    joint=V@rho@V.conj().T
                    ptr,sys=reduced(joint,d)
                    err=max(err,close(ptr,D.pointer_state(K,rho)),close(sys,D.instrument_channel(K,rho)))
                    C['first_writer_checks']+=1
                    for word in permutations(range(d)):
                        i=word[0]
                        A=np.kron(records[i],I)
                        selected=A@joint@A
                        p0=float(np.trace(selected).real);assert p0>0
                        # The selected first branch label is a supplied actualization.
                        # Retain only its existing pointer; subsequent selected operations
                        # act on system alone. No later outcome registers are appended.
                        for k in word[1:]:
                            op=np.kron(I,K[k]);selected=op@selected@op.conj().T
                        # All orthogonal permutations restore the current state; test each
                        # possible common final reference, not just a nominated final ray.
                        for j in range(d):
                            op=np.kron(I,K[j]);out=op@selected@op.conj().T
                            weight=float(np.trace(out).real);assert weight>0
                            ptr,sys=reduced(out/weight,d)
                            wd,rd=W.sequential_update(rho,[Q[k] for k in word+(j,)],float(eta))
                            err=max(err,close(weight,wd/d**(d+1)),close(sys,rd),close(ptr,records[i]))
                            prob=D.pointer_probabilities(ptr,I)
                            err=max(err,close(prob,np.eye(d)[i]))
                            assert abs(prob[j]-float(i==j))<TOL
                            C['selected_histories']+=1;C['exact_first_pointer_reads']+=1
                            C['same_relation']+=int(i==j);C['different_relation']+=int(i!=j)
                            # All comparisons are against an independent fresh current-state
                            # call on the same final ray, without a retained first pointer.
                            _,fresh=W.branch_update(rho,Q[j],float(eta))
                            err=max(err,close(sys,fresh));C['current_state_controls']+=1
                    # Unresolved first pointer plus a selected suffix: cannot read an actual
                    # single first outcome. For full-rank rho and invertible weak K every
                    # diagonal is strictly positive, even after the common suffix.
                    op=np.kron(I,K[0]);un=op@joint@op.conj().T
                    up,_=reduced(un/np.trace(un).real,d);probs=D.pointer_probabilities(up,I)
                    assert np.all(probs>0) and np.max(probs)<1-TOL
                    C['unresolved_first_controls']+=1
    # A mathematical compression control, NOT an inherited writer or reader:
    # a regular simplex of Bloch vectors achieves the binary-tail matrix on a
    # qubit for d<=4. It is not an exact first-label record. The same density
    # construction works at small strength, but fails positivity at high
    # strength for d>2; do not infer a universal full-law compression.
    from itertools import product
    pauli=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
    I2=np.eye(2,dtype=complex);compression=[]
    for d in (2,3,4):
        rays={2:[[0,0,1],[0,0,-1]],3:[[1,0,0],[-.5,np.sqrt(3)/2,0],[-.5,-np.sqrt(3)/2,0]],4:[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]]}[d]
        v=np.array(rays,float);v/=np.linalg.norm(v,axis=1)[:,None]
        R=[sum(x*p for x,p in zip(r,pauli)) for r in v]
        rho=[(I2+r)/2 for r in R]
        for eta in (F(1,8),F(1,2),F(7,8)):
            h=F(d-1,d)**(d-1);gap=eta**2*h;s=gap*F(d-1,d)
            Es=[float(h)*I2+float(s)*r for r in R]
            assert all(np.linalg.eigvalsh(e).min()>-TOL and np.linalg.eigvalsh(I2-e).min()>-TOL for e in Es)
            expected=[[float(h+s) if i==j else float(h-gap/F(d)) for j in range(d)] for i in range(d)]
            actual=[[float(np.trace(r@e).real) for e in Es] for r in rho];err=max(err,close(actual,expected))
            assert all(abs(np.trace(rho[i]@rho[j]).real-(1-1/(d-1))/2)<TOL for i in range(d) for j in range(i+1,d))
            # Effect density = Haar marginal times [I+eta^2(dt-1) R_j].
            # Positivity for all t iff eta^2(d-1)<=1, for this construction.
            full_law_positive=eta**2*(d-1)<=1
            for t in (F(0),F(1,4),F(1,2),F(3,4),F(1)):
                e=I2+float(eta**2*(d*t-1))*R[0]
                assert (np.linalg.eigvalsh(e).min()>=-TOL)==(abs(eta**2*(d*t-1))<=1)
            C['qubit_binary_tail_compression_cases']+=1
            compression.append(dict(d=d,eta=str(eta),binary_tail_exact=True,full_law_this_construction_positive=full_law_positive,distinct_code_overlap=str(F(d-2,2*(d-1)))))
    # Focused PR324 collision at d=3, eta=1/2, I/3. Verify equality relation
    # using the same selected first pointer and different supplied suffixes.
    I=np.eye(3,dtype=complex);Q=[W.projector(I[:,i]) for i in range(3)]
    K=tuple(W.kraus(q,.5)/np.sqrt(3) for q in Q);V=D.isometry_from_kraus(K);j0=V@(I/3)@V.conj().T
    rows=[]
    for word in ((0,1,2,0),(1,0,2,0)):
        r=np.kron(D.record_projectors(3)[word[0]],I);j=r@j0@r
        for k in word[1:]:
            op=np.kron(I,K[k]);j=op@j@op.conj().T
        weight=float(np.trace(j).real);ptr,sys=reduced(j/weight,3)
        close(weight,1/162);close(sys,np.diag([2/3,1/6,1/6]));close(ptr,np.diag(np.eye(3)[word[0]]))
        rows.append(dict(word=word,finite_probability='1/162',current_diagonal=['2/3','1/6','1/6'],pointer_probabilities=D.pointer_probabilities(ptr,I).tolist(),same_first_last=bool(word[0]==word[-1]),overlap_tail=str(tail(3,F(1,2),F(2,3) if word[0]==word[-1] else F(1,6)))))
    # Deterministic coarsening: enumerate ALL assignments of d labels into d-1
    # classical values. A colliding pair requires incompatible later equality answers.
    from itertools import product
    collisions={}
    for d in (2,3,4,5,6):
        n=0
        for code in product(range(d-1),repeat=d):
            i,j=next((i,j) for i in range(d) for j in range(i+1,d) if code[i]==code[j]);assert (i==i)!=(j==i);n+=1
        collisions[str(d)]=n
    return dict(pins=PINS,counts=dict(C),max_numerical_residual=err,tail_matrix_cases=results,qubit_diagnostic_compression=compression,focus=rows,deterministic_coarsenings_rejected=collisions,scope='Original weak_ray and record_dilation source executed unchanged. Finite orthogonal weak instrument, first outcome selection and subsequent system-only branch adapter supplied. Single retained first pointer is conditionally sufficient, not derived native reference custody or a receiver. Exact classical probability rank and deterministic equality bounds, no universal d-dimensional quantum lower bound for statistical reproduction. No original fixed quiet pass.',native_bridge_status='NOT_DERIVED',gemini_called=False)
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
