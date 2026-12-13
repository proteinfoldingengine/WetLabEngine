"""Unresolved first pointer: source-only conditioning cannot actualize its label."""
from pathlib import Path
from collections import Counter
from itertools import product
import hashlib, json
import numpy as np
import weak_ray as W
import record_dilation as D
PINS={'weak_ray.py':'1fb8d150a2e1373a094346dcceb8886e7b37ae65','record_dilation.py':'2b722dc944b0c36361265fcdc6e37bc2d841067b'}
for n,sha in PINS.items():
    raw=Path(__file__).with_name(n).read_bytes();assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==sha
TOL=1e-10

def close(a,b):
    err=float(np.linalg.norm(np.asarray(a)-np.asarray(b)));assert err<TOL,err
    return err

def reduced(joint,d):
    t=joint.reshape(d,d,d,d)
    return np.einsum('aibi->ab',t),np.einsum('aiaj->ij',t)

def posterior(joint,L,d):
    op=np.kron(np.eye(d),L); out=op@joint@op.conj().T
    weight=float(np.trace(out).real);assert weight>0
    ptr,sys=reduced(out/weight,d)
    return weight,ptr,sys

def main():
    rng=np.random.default_rng(325); C=Counter(); err=0.; focus=[]
    for d in (2,3,4,5,6):
        I=np.eye(d,dtype=complex)
        for frame in range(4):
            U=I if frame==0 else np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
            Q=tuple(W.projector(U[:,i]) for i in range(d))
            for eta in (.125,.5,.875):
                K=tuple(W.kraus(q,eta)/np.sqrt(d) for q in Q)
                V=D.isometry_from_kraus(K);rho=I/d;J=V@rho@V.conj().T
                err=max(err,close(V.conj().T@V,I)); C['isometries']+=1
                a=np.sqrt(1+(d-1)*eta);b=np.sqrt(1-eta)
                vs=[(b*np.ones(d)+(a-b)*I[:,j])/np.sqrt(d) for j in range(d)]
                ptrs=[W.projector(v) for v in vs]
                err=max(err,close(J,sum(np.kron(v,q) for v,q in zip(ptrs,Q))/d))
                err=max(err,close(reduced(J,d)[0],D.pointer_state(K,rho)))
                lo=(1-eta)/d;hi=lo+eta
                def check(L):
                    nonlocal err
                    weight,ptr,sys=posterior(J,L,d);E=L.conj().T@L;z=float(np.trace(E).real)
                    p=np.array([np.trace(q@E).real/z for q in Q]); pred=lo+eta*p
                    actual=D.pointer_probabilities(ptr,I)
                    err=max(err,close(weight,z/d),close(actual,pred),close(ptr,sum(w*v for w,v in zip(p,ptrs))))
                    assert np.min(actual)>=lo-TOL and np.max(actual)<=hi+TOL and hi<1
                    C['conditional_effect_checks']+=1
                    return ptr,actual
                # A sharp filter can purify the coherent pointer, but never make it a single original label.
                for j,q in enumerate(Q):
                    ptr,prob=check(q);err=max(err,close(ptr,ptrs[j]),close(np.trace(ptr@ptr).real,1),close(prob[j],hi))
                    C['sharp_bound_attainments']+=1
                # Arbitrary positive effects, both full and rank-deficient, including complex off-diagonal inputs.
                for rank in range(1,d+1):
                    for _ in range(4):
                        L=np.zeros((d,d),complex);L[:rank]=rng.normal(size=(rank,d))+1j*rng.normal(size=(rank,d));L/=np.linalg.norm(L,ord=2)
                        check(L);C['arbitrary_filter_checks']+=1
                # Actual stock weak Kraus words, with all three outcomes of a fixed subalphabet and noncommuting extra ray.
                extra=W.kraus(W.projector(U@np.ones(d)),eta)/np.sqrt(d)
                ops=(K[0],K[1],extra)
                for n in range(1,5):
                    for word in product(range(3),repeat=n):
                        L=I.copy()
                        for j in word:L=ops[j]@L
                        _,prob=check(L);assert max(prob)<hi
                        C['selected_weak_word_checks']+=1
                # Every unselected subsequent operation is invisible to pointer marginal.
                Jout=sum(np.kron(I,k)@J@np.kron(I,k).conj().T for k in K)
                err=max(err,close(reduced(Jout,d)[0],reduced(J,d)[0]));C['nonselective_no_signalling_checks']+=1
                # Stronger: repeated selected outcome 0 tends toward max posterior but never reaches certainty.
                if frame==0 and d==3 and eta==.5:
                    for n in (0,1,2,4,8,16):
                        L=np.linalg.matrix_power(K[0],n);L/=np.linalg.norm(L,ord=2)
                        ptr,prob=check(L);expect=lo+eta*(a**(2*n)/(a**(2*n)+(d-1)*b**(2*n)))
                        err=max(err,close(prob[0],expect));focus.append(dict(repetitions=n,original_pointer_label0_probability=float(prob[0]),pointer_purity=float(np.trace(ptr@ptr).real)))
                    ptr,prob=check(Q[0]);focus.append(dict(repetitions='sharp limit',original_pointer_label0_probability=float(prob[0]),pointer_purity=float(np.trace(ptr@ptr).real),fourier_probabilities=D.pointer_probabilities(ptr,D.fourier_matrix(d)).tolist()))
    return dict(pins=PINS,counts=dict(C),max_residual=err,focus=focus,scope='Original weak-ray Kraus and record-dilation isometry/pointer readers executed. Finite orthogonal instrument and coherent pointer supplied, first pointer NOT selected. Arbitrary system-only CP success represented by positive effect; diagnostic filters and selected weak words supplied, no derived physical recurrence or receiver. Posterior concerns hypothetical original-basis pointer read, not prior actual first outcome.',native_bridge_status='NOT_DERIVED',gemini_called=False)
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
