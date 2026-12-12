"""Conditional all-outcome transport composition; no inherited caller is asserted."""
import hashlib, json, math
from collections import Counter
from itertools import product
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
import weak_ray as W
import event_geometry as G

pins={'weak_ray.py':'1fb8d150a2e1373a094346dcceb8886e7b37ae65','event_geometry.py':'c1dd465dcf8e7cb9f4dacc4c3e7a798ae870185f'}
for name,sha in pins.items():
    raw=Path(__file__).with_name(name).read_bytes()
    assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==sha
counts=Counter(); errors=Counter()
def close(name,x,y,tol=2e-10):
    err=float(np.linalg.norm(np.asarray(x)-np.asarray(y)))
    errors[name]=max(errors[name],err); counts[name]+=1
    assert err<tol,(name,err,x,y)
def trd(a,b): return float(np.abs(np.linalg.eigvalsh(a-b)).sum()/2)

def design(n):
    # Haar second/fourth moments for v in C^n, plus independent relative phase.
    for j in range(n):
        for p in (1,1j,-1,-1j):
            v=np.zeros(n,complex);v[j]=p
            yield v,1/(4*n*(n+1))
    for phases in product((1,1j,-1,-1j),repeat=n):
        yield np.array(phases,complex)/np.sqrt(n),n/((n+1)*4**n)

def integrate(rho,U,i,eta):
    d=len(rho);n=d-1;R=W.projector(U[:,i]); V=np.delete(U,i,axis=1)
    raw=np.zeros_like(rho); align=np.zeros_like(rho); forward=np.zeros_like(rho)
    # t=x^2 makes the phase-averaged integrand a polynomial in x.
    xs,ws=leggauss(d+5)
    for x,w in zip((xs+1)/2,ws/2):
        t=x*x; wt=w*2*x*n*(1-t)**(n-1)
        for v,wv in design(n):
            Q=W.projector(x*U[:,i]+np.sqrt(1-t)*(V@v))
            z,sigma=W.branch_update(rho,Q,eta); counts['quadrature_branch_calls']+=1
            u=G.canonical_transport(R,Q); v0=G.canonical_transport(Q,R);counts['transport_calls']+=2
            close('transport_forward_mapping',u@R@u.conj().T,Q)
            close('transport_inverse_mapping',v0@Q@v0.conj().T,R)
            close('orientation_inverse',u.conj().T,v0)
            close('unitarity',u.conj().T@u,np.eye(d))
            # These compositions are deliberately assembled by the audit.
            X=wt*wv*z*sigma
            raw+=X;align+=v0@X@v0.conj().T;forward+=u@X@u.conj().T
    return raw,align,forward

def main():
    rng=np.random.default_rng(338);focus={}
    for d in range(2,5):
      I=np.eye(d,dtype=complex); n=d-1
      h=1+1/d-2*math.gamma(1.5)*math.gamma(d)/math.gamma(d+.5)
      for frame in range(2):
        U=I if frame==0 else np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
        R=[W.projector(U[:,j]) for j in range(d)]
        for m in sorted({2,d}):
          for eta in (0.,.25,.5,.8):
            A=1+(d-1)*eta; B=1-eta; c=np.sqrt(A)-np.sqrt(B);u=(A/B)**2
            alpha=u/(m*u+d-m);beta=1/(m*u+d-m);P=sum(R[:m]);rho=alpha*P+beta*(I-P)
            rec=[]; words=[]
            for i in (0,1):
                word=[j for j in range(m) for _ in range(2)];word.remove(i);word.append(i);words.append(word)
                z,last,x=1.,None,I/d
                for j in word:
                    last,x=W.branch_update(x,R[j],eta);z*=last;counts['history_branch_calls']+=1
                z2,x2=W.sequential_update(I/d,[R[j] for j in word],eta);counts['stock_sequential_calls']+=1
                close('stock_sequential_replay',x,x2); close('stock_sequential_mass',z,z2)
                close('matched_history_state',x,rho);rec.append((z,last,x))
            close('matched_history_weight',rec[0][0],rec[1][0]);close('matched_last_density',rec[0][1],rec[1][1])
            for i in range(2):
                raw,align,fwd=integrate(rec[i][2],U,i,eta)
                rec[i]=rec[i]+(raw,align,fwd)
                for output in (raw,align,fwd):
                    close('normalized_integral',np.trace(output),1)
                dep=(1-c*c/(d+1))*rho+c*c*I/(d*(d+1))
                close('unread_channel',raw,dep)
                close('aligned_own_population',np.trace(R[i]@align),A/d)
                close('aligned_other_population',np.trace(R[1-i]@align),B*(alpha+h*(1/d-alpha)/n))
                if m==d:
                    close('isotropic_inverse',align,B*I/d+eta*R[i])
                    zeta=eta*(d-3)/(d+1)
                    close('isotropic_forward',fwd,I/d+zeta*(R[i]-I/d))
            raw0,ali0,fwd0=rec[0][3:];raw1,ali1,fwd1=rec[1][3:]
            gap=A/d-B*(alpha+h*(1/d-alpha)/n)
            close('unread_cancellation',raw0,raw1)
            close('aligned_difference',ali0-ali1,gap*(R[0]-R[1]))
            close('aligned_trace_distance',trd(ali0,ali1),abs(gap))
            counts['matched_pairs']+=1
            if m==d: close('isotropic_forward_difference',fwd0-fwd1,eta*(d-3)/(d+1)*(R[0]-R[1]))
            if eta==0:
                close('zero_strength_inverse',ali0,ali1);close('zero_strength_forward',fwd0,fwd1)
            if d==3 and frame==0 and eta==.5:
                focus[str(m)]={'words':words,'common_state':rho.diagonal().real.tolist(),'total_density':rec[0][0], 'last_density':rec[0][1], 'unread':raw0.diagonal().real.tolist(),'inverse_outputs':[ali0.diagonal().real.tolist(),ali1.diagonal().real.tolist()],'forward_outputs':[fwd0.diagonal().real.tolist(),fwd1.diagonal().real.tolist()],'inverse_distance':trd(ali0,ali1),'forward_distance':trd(fwd0,fwd1),'unread_distance':trd(raw0,raw1),'h':h}
    print(json.dumps({'counts':dict(counts),'max_errors':dict(errors),'focus':focus,'pins':pins,'scope':'Unchanged modules executed; relational alignment or forward transport supplied by the audit; no live occurrence-to-transport caller or physical gate established.'},indent=2,sort_keys=True))
if __name__=='__main__':main()
