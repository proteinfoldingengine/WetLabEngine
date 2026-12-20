"""PR365 independent matrix reconstruction; conditional calibration-silence frontier.
Run with OPENBLAS_NUM_THREADS=1 python3 receiver_calibration_threshold.py.
No new physical driver, no claim of new laboratory evidence.
Numerical checks only; exact certificates: exact_receiver_certificate.py.
"""
import json
import numpy as np
from numpy.linalg import eigh, eigvalsh, norm
I=np.eye(3,dtype=complex); z,x,u=I
P=lambda v: np.outer(v,v.conj())
n1=(z+x)/np.sqrt(2); n2=(z+x+u)/np.sqrt(3); n0=z
C=np.column_stack([np.kron(a,b) for a,b in zip(I,(n1,n2,n0))])
v=np.sqrt([3,2,6])/np.sqrt(11)
pre=C@(np.eye(3)-P(v))@C.conj().T/2
S=P(x)+P(u); prep=np.kron(S,I)
raw=prep@pre@prep
assert abs(np.trace(raw)-7/11)<1e-13
raw/=np.trace(raw)
def select(q):
    K=np.kron((I+P(q))/np.sqrt(2),I)
    s=K@raw@K.conj().T
    return s/np.trace(s)
qs=[select(q) for q in (x,(x+u)/np.sqrt(2),(u+z)/np.sqrt(2))]
M=pre+sum(qs)
d=(x+u)/np.sqrt(2); T=P(z)+P(d); D=P(z)+P(x)
R=np.eye(9)-np.kron(S,T)-np.kron(P(z),D)
e=eigvalsh(M)
assert norm(M@R)<1e-13 and sum(e>1e-10)==6
focus=select((x+z)/np.sqrt(2))
old=np.einsum('aiaj->ij',raw.reshape(3,3,3,3))
unread=7*raw/8+np.kron(I/3,old)/8
assert abs(np.trace(R@focus).real/3-1/110)<1e-13
assert abs(np.trace(R@unread).real/3-1/336)<1e-13
bright=np.kron(I,P(u))
def cost(F): return np.trace(F@M).real/3
def hit(F,w): return np.trace(F@w).real/3
def zero_threshold(w):
    ev,B=eigh(w); N=B[:,ev<1e-10]
    assert N.shape[1]>=3
    ev2,U=eigh(N.conj().T@M@N)
    A=N@U[:,:3]; F=A@A.conj().T
    assert abs(np.trace(F)-3)<1e-12 and norm(F@w)<1e-12
    # Realize optimizer as U^* bright U, with complete unitary, not only effect relaxation.
    _,G=eigh(F); _,H=eigh(bright)
    W=H@G.conj().T
    assert norm(W.conj().T@W-np.eye(9))<1e-12
    assert norm(W.conj().T@bright@W-F)<1e-12
    assert abs(cost(F)-sum(ev2[:3])/3)<1e-12
    rates=[hit(F,s) for s in [*qs,pre]]
    return F, dict(rank=int(sum(ev>1e-10)),ideal=hit(R,w),
                   compressed_eigenvalues=ev2.tolist(),zero_response_cost=cost(F),
                   minimum_silencing_control_rates=rates,actual_response=hit(F,w))
Ff, rf=zero_threshold(focus)
Fu, ru=zero_threshold(unread)
assert abs(cost(Fu)-1/33)<1e-12
assert norm(Fu-np.kron(I,I-T))<1e-12
assert all(abs(hit(Fu,s))<1e-12 for s in qs)
assert abs(hit(Fu,pre)-1/33)<1e-12
# Nonunital trace-deficit frontier for suppression of the unread writer.
# These effects can all be implemented by a fixed measure-and-prepare CPTP channel.
shift=np.kron(P(z),P((x-u)/np.sqrt(2)))
assert abs(cost(shift)-1/33)<1e-12
for t in np.linspace(0,3,31):
    F=min(t/2,1)*(Fu-shift)+max(0,t-2)*shift
    assert abs(np.trace(F)-t)<1e-12 and norm(F@unread)<1e-12
    assert eigvalsh(F).min()>-1e-12 and eigvalsh(F).max()<1+1e-12
    assert abs(cost(F)-max(0,t-2)/33)<1e-12
# Exact spectral inequality: for all multipliers a>=0,
# hit >= sum_three_smallest(w+a M)/3 - a*cost.
# Test arbitrary rank-three projection effects and explicit mixtures, plus threshold optimizers.
rng=np.random.default_rng(20261220)
projs=[R,Ff,Fu]
for _ in range(150):
    Q,_=np.linalg.qr(rng.normal(size=(9,3))+1j*rng.normal(size=(9,3)))
    projs.append(Q@Q.conj().T)
for _ in range(80):
    w=rng.random(2); w/=sum(w)
    i,j=rng.integers(len(projs),size=2)
    projs.append(w[0]*projs[i]+w[1]*projs[j])
def bound(w,C,a): return sum(eigvalsh(w+a*M)[:3])/3-a*C
checks=0
for F in projs:
    Cg=cost(F)
    for w in (focus,unread):
        for a in (0,.001,.01,.1,1,10,100,1000):
            assert hit(F,w)+1e-11>=bound(w,Cg,a)
            checks+=1
        delta=max(0,3*Cg/e[3]); b=3*hit(R,w)
        low=max(0,np.sqrt(max(0,1-delta)*b)-np.sqrt(delta*(1-b)))**2/3
        assert hit(F,w)+1e-11>=low
        checks+=1
# Show all generic selected post-event states lie in same six-dimensional support as unread.
A=np.kron(I,T)
for _ in range(100):
    q=rng.normal(size=3)+1j*rng.normal(size=3); q/=norm(q)
    w=select(q)
    assert norm((np.eye(9)-A)@w)<1e-12
    assert abs(hit(Fu,w))<1e-12
    checks+=2
# Compute illustrative numerical lower-bound estimates, not a parameter fitting or a physical rate.
grid=np.r_[0,np.logspace(-5,5,501)]
for w,res in [(focus,rf),(unread,ru)]:
    cstar=res['zero_response_cost']
    res['four_control_sum_vs_numerical_response_lower_bound']=[
        [float(c),float(max(0,max(bound(w,c,a) for a in grid)))]
        for c in [0,.1*cstar,.5*cstar,.9*cstar,cstar]]
print(json.dumps(dict(calibration_positive_eigenvalues=e[3:].tolist(),focus=rf,unread=ru,
                      checks=checks,trace_deficit_attainment_checks=31,scope='conditional finite-dimensional, author verification only',
                      thresholds_are_sum_of_four_K2_probabilities_not_average=True),
                 indent=2,sort_keys=True))
