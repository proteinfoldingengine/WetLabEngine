"""Reference erasure in the inherited weak-ray instrument; diagnostic selected words."""
from pathlib import Path
from itertools import permutations, product
from fractions import Fraction as F
import hashlib, json, math
import numpy as np
import weak_ray as W
PIN='1fb8d150a2e1373a094346dcceb8886e7b37ae65'
raw=Path(W.__file__).read_bytes()
assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==PIN
TOL=1e-10

def close(a,b):
    assert np.linalg.norm(np.asarray(a)-np.asarray(b))<TOL

def amplitude(qs,eta):
    a=np.eye(len(qs[0]),dtype=complex)
    for q in qs:a=W.kraus(q,eta)@a
    return a

def distance(a,b):return float(sum(abs(np.linalg.eigvalsh(a-b)))/2)

def main():
    rng=np.random.default_rng(322);counts=dict(permutation_histories=0,common_suffix_calls=0,frame_strength_inputs=0,distinct_first_state_checks=0)
    for d in (2,3,4):
        I=np.eye(d,dtype=complex)
        for frame in range(4):
            U=I if frame==0 else np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
            qs=[W.projector(U[:,j]) for j in range(d)]
            extra=W.projector(U@np.ones(d))
            for eta in (.125,.5,.875):
                scale=math.sqrt(1+eta*(d-1))*(math.sqrt(1-eta)**(d-1))
                for rho in (I/d, U@np.diag(np.arange(1,d+1)/sum(range(1,d+1)))@U.conj().T):
                    w0,r0=W.branch_update(rho,qs[0],eta)
                    counts['frame_strength_inputs']+=1
                    for order in permutations(range(d)):
                        seq=[qs[j] for j in order]
                        close(amplitude(seq,eta),scale*I)
                        wt,st=W.sequential_update(rho,seq,eta);close(wt,scale**2);close(st,rho)
                        weight,out=W.sequential_update(rho,seq+[qs[0]],eta)
                        close(weight,scale**2*w0);close(out,r0)
                        close(amplitude(seq+[qs[0]],eta),scale*W.kraus(qs[0],eta))
                        counts['permutation_histories']+=1
                        # Reuse the actual normalized output, not a supplied first ray.
                        for q in (qs[0],qs[1],extra):
                            p,s=W.branch_update(out,q,eta);p0,s0=W.branch_update(r0,q,eta)
                            close(p,p0);close(s,s0);counts['common_suffix_calls']+=1
                # The first event on a symmetric pin really does retain its directional distinction.
                _,a=W.branch_update(I/d,qs[0],eta);_,b=W.branch_update(I/d,qs[1],eta)
                close(distance(a,b),eta);counts['distinct_first_state_checks']+=1
    # Focused d=3 witness: the same permutation inventory, final actual event and branch density.
    I=np.eye(3,dtype=complex);qs=[W.projector(I[:,j]) for j in range(3)];eta=.5
    words=((0,1,2,0),(1,0,2,0));pairs=[W.sequential_update(I/3,[qs[j] for j in w],eta) for w in words]
    for weight,r in pairs:close(weight,.5);close(r,np.diag([2/3,1/6,1/6]))
    close(amplitude([qs[j] for j in words[0]],eta),amplitude([qs[j] for j in words[1]],eta))
    # Earlier reference differs (first actual event), although current state and next instrument do not.
    # For alpha=Tr(R rho), f_alpha(t)=2(1-t)[1-eta+3eta(alpha*t+(1-alpha)*(1-t)/2)].
    # Sign of the difference flips at t=1/3. Check normalization and upper tail by exact integration.
    def moments(alpha):
        a=F(1,2)+F(3,4)*(1-alpha);b=F(3,4)*(3*alpha-1)
        coeff=(2*a,2*(b-a),-2*b)
        cdf=lambda t:sum(v*t**(j+1)/F(j+1) for j,v in enumerate(coeff))
        assert cdf(F(1))==1
        return 1-cdf(F(1,3))
    alphas=[F(2,3),F(1,6)];tails=[moments(a) for a in alphas];assert tails[0]-tails[1]==F(1,9)
    x,w=np.polynomial.legendre.leggauss(4);quad_calls=0;quad=[]
    for j,(_,rho) in enumerate(pairs):
        R=qs[words[j][0]];U=I[:,[words[j][0]]+[i for i in range(3) if i!=words[j][0]]]
        total=tail=0.
        for lo,hi in ((0.,1/3),(1/3,1.)):
            for t,tw in zip(lo+(x+1)*(hi-lo)/2,w*(hi-lo)/2):
                for u,uw in zip((x+1)/2,w/2):
                    for k,l in product(range(4),repeat=2):
                        n=U@np.array([math.sqrt(t),math.sqrt((1-t)*u)*1j**k,math.sqrt((1-t)*(1-u))*1j**l])
                        q=W.projector(n);close(np.trace(R@q).real,t)
                        prob,out=W.branch_update(rho,q,eta);quad_calls+=1
                        close(prob,np.trace(W.effect(q,eta)@rho).real);close(np.trace(out),1)
                        mass=tw*uw*2*(1-t)/16*prob;total+=mass;tail+=mass*int(t>1/3)
        close(total,1);close(tail,float(tails[j]));quad.append([total,tail])
    return dict(source_blob=PIN,counts=counts,focus=dict(words=words,branch_density='1/2',state_diagonal=['2/3','1/6','1/6'],first_state_trace_distance='1/2',first_reference_expectations=list(map(str,alphas)),upper_tail=list(map(str,tails)),reference_overlap_tv='1/9',quadrature_calls=quad_calls,quadrature=quad),scope='Unchanged weak_ray.py hash-verified and executed. Orthogonal event blocks and strengths are supplied selected diagnostic histories, not sampled physics or proven recurrence. No earlier ray remains in current state, cumulative Kraus amplitude or branch density. Reference-conditioned statistic needs actual reference custody. Not a universal no-memory theorem or fixed quiet pass.',native_bridge_status='NOT_DERIVED',gemini_called=False)
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
