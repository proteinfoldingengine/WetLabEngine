"""Direct anchor write: two stock complementary completions and actual stock branch read."""
from pathlib import Path
from itertools import product
import hashlib, json
import numpy as np
import defect_handoff as D
import branch_order as B
PINS={'defect_handoff.py':'c29f3de8ad63371c5e7f3616d2cfabc00993a9ad','branch_order.py':'6f089b7ff2e64a78abed41bf78af42c6307a8f82'}
for n,sha in PINS.items():
    raw=Path(__file__).with_name(n).read_bytes()
    assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==sha
TOL=1e-10
maxerr=0.
def close(a,b):
    global maxerr
    err=float(np.linalg.norm(np.asarray(a)-np.asarray(b)));maxerr=max(maxerr,err);assert err<TOL,err

def trace(a):return float(np.trace(a).real)
def dist(a,b):return float(np.sum(np.abs(np.linalg.eigvalsh(a-b)))/2)
def active(r):return r[1:,1:]
def state(v):return np.outer(v,v.conj())
def norm_active(r):
    a=active(r);return a/trace(a)

def main():
    m=D.closure_contraction();n=D.common_transport_complement(m)
    close(D.common_transport_complement(n),m)
    v,h=D.polar_factors(m);eigs,U=np.linalg.eigh(m.conj().T@m)
    close(eigs,(29+np.array([-1,1])*np.sqrt(265))/72)
    I=np.eye(3);P=tuple(I-B.projector(w) for w in ((1,0,0),(1,1,0),(1,1,1)))
    # Only archived writer functions; parameter N gives M as complementary active block.
    cm=D.defect_handoff_channel_kraus(n);cn=D.defect_handoff_channel_kraus(m)
    close(cm[0][1:,1:],m);close(cn[0][1:,1:],n)
    for c in (cm,cn):
        close(sum(k.conj().T@k for k in c),I);assert D.kraus_linear_rank(c)==3
    rng=np.random.default_rng(326)
    counts=dict(matched_pairs=0,quiet_pairs=0,arbitrary_input_pairs=0,stock_primitive_calls=0,stock_closure_calls=0,common_suffix_calls=0,active_output_equality_iff_checks=0)
    focus=[]
    for f in range(12):
        W=np.eye(2) if f==0 else np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
        T=np.eye(3,dtype=complex);T[1:,1:]=W
        # Transport same relational frame: not a claim stock code generates it.
        A=tuple(T@k@T.conj().T for k in cm);C=tuple(T@k@T.conj().T for k in cn)
        R=tuple(T@p@T.conj().T for p in P)
        for j,lam in enumerate(eigs):
            r=W@state(U[:,j])@W.conj().T
            for mass in (0,.25,.5,.75,1):
                initial=D.canonical_qutrit_lift(mass*r)
                x=D.apply_channel(A,initial);y=D.apply_channel(C,initial)
                close(x[0,0],1-mass*lam);close(y[0,0],1-mass*(1-lam))
                if mass==0:
                    close(x,initial);close(y,initial);counts['quiet_pairs']+=1
                    for z in (x,y):
                        try:B.branch_update(z,[R[0]])
                        except ValueError:pass
                        else:raise AssertionError('anchor-only P0 must have zero weight')
                    continue
                close(norm_active(x),norm_active(y));close(dist(x,y),mass*abs(2*lam-1))
                counts['matched_pairs']+=1
                reads=[]
                for k,p in enumerate(R):
                    w1,s1=B.branch_update(x,[p]);w2,s2=B.branch_update(y,[p]);counts['stock_primitive_calls']+=2
                    close(w1,trace(p@x));close(w2,trace(p@y))
                    if k==0:
                        close(w1,mass*lam);close(w2,mass*(1-lam));close(s1,s2)
                        for word in ((1,),(2,),(1,2,0),(2,1,0)):
                            a,b=B.branch_update(s1,[R[i] for i in word]);c,d=B.branch_update(s2,[R[i] for i in word]);close(a,c);close(b,d);counts['common_suffix_calls']+=2
                    reads.append(dict(projector=k,weights=[w1,w2],conditional_distance=dist(s1,s2)))
                w1,s1=B.branch_update(x,[R[i] for i in (0,1,2,0)]);w2,s2=B.branch_update(y,[R[i] for i in (0,1,2,0)])
                counts['stock_closure_calls']+=2;close(s1,s2);close(w1/w2,lam/(1-lam))
                if f==0 and mass==1:focus.append(dict(eigenvalue=float(lam),anchor_weights=[trace(x[:1,:1]),trace(y[:1,:1])],active_trace_distance=dist(norm_active(x),norm_active(y)),full_trace_distance=dist(x,y),primitive_reads=reads,closure_weights=[w1,w2]))
        # Any arbitrary input has forced complementary anchor masses; equality of normalized active outputs iff one eigenray is occupied.
        for _ in range(32):
            z=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2));t=z@z.conj().T;t/=trace(t)
            t=W@t@W.conj().T;mass=float(rng.uniform(.01,1));initial=D.canonical_qutrit_lift(mass*t)
            x=D.apply_channel(A,initial);y=D.apply_channel(C,initial)
            p=trace(W@(m.conj().T@m)@W.conj().T@t)*mass
            close(x[0,0],1-p);close(y[0,0],1-mass+p);counts['arbitrary_input_pairs']+=1
            assert dist(norm_active(x),norm_active(y))>1e-9;counts['active_output_equality_iff_checks']+=1
    # Mixed eigenpopulation controls: positivity makes normalized equality impossible except the two eigenrays.
    for p in np.linspace(0,1,101):
        rho=U@np.diag([p,1-p])@U.conj().T;initial=D.canonical_qutrit_lift(rho)
        x=D.apply_channel(cm,initial);y=D.apply_channel(cn,initial)
        assert (dist(norm_active(x),norm_active(y))<TOL)==(p in (0,1));counts['active_output_equality_iff_checks']+=1
    return dict(pins=PINS,eigenvalues=eigs.tolist(),counts=counts,focus=focus,max_residual=maxerr,scope='Both stock modules imported unchanged. Complementary channel calls with M and derived N, same input and fixed P0 anchor supplied; open-system CPTP completions are alternative supplied operations, NOT two selected outcomes of one native event. Stock branch reader supplied same selected suffix, not an inherited live caller. No distinct receiver, original fixed quiet pass, event-derived channel selection or recurrence.',native_bridge_status='NOT_DERIVED',gemini_called=False)
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
