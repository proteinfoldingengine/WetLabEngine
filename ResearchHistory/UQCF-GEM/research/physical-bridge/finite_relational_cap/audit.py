"""Finite-measure relational cap diagnostic, no native gate or invocation asserted."""
import hashlib,json
from collections import Counter
from itertools import product
from pathlib import Path
import numpy as np
import sympy as sy
from numpy.polynomial.legendre import leggauss
import weak_ray as W

raw=Path(__file__).with_name('weak_ray.py').read_bytes()
assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()=='1fb8d150a2e1373a094346dcceb8886e7b37ae65'
counts=Counter(); maxerr=0.
def close(a,b):
    global maxerr
    err=float(np.linalg.norm(np.asarray(a)-np.asarray(b))); maxerr=max(err,maxerr); assert err<1e-10,err

def trd(a,b): return np.abs(np.linalg.eigvalsh(a-b)).sum()/2

def exact():
    t,s=sy.symbols('t s',real=True); d=3; alpha=sy.Rational(16,33); bc=c2=sy.Rational(1,2)
    h=2*bc*alpha*(t-(1-t)/(d-1))+c2*(alpha*t*t+(1-2*alpha)*t*(1-t)/(d-1)-(1-t)**2/(d*(d-1)))
    g=2*(1-t); z=sy.Rational(1,2)+sy.Rational(3,2)*(alpha*t+(1-alpha)*(1-t)/2)
    C=sy.factor(sy.integrate(g*h,(t,s,1))); p=sy.factor(sy.integrate(g*z,(t,s,1)))
    assert sy.expand(C-s*(1-s)**2*(5*s+43)/66)==0
    assert sy.expand(p-(1-s)**2*(5*s+22)/22)==0
    root=(-119+sy.sqrt(17601))/40; assert sy.simplify(h.subs(t,root))==0 and 0<root<1
    assert sy.simplify(sy.diff(C,s).subs(s,root))==0
    assert C.subs(s,sy.Rational(1,2))==sy.Rational(91,1056)
    assert p.subs(s,sy.Rational(1,2))==sy.Rational(49,176)
    assert sy.simplify((C/p).subs(s,sy.Rational(1,2)))==sy.Rational(13,42)
    return {'p':'(1-s)^2*(5*s+22)/22','C':'s*(1-s)^2*(5*s+43)/66','delta':'s*(5*s+43)/(3*(5*s+22))','half_p':'49/176','half_C':'91/1056','half_delta':'13/42','optimal_s':float(root),'optimal_C':float(C.subs(s,root)),'optimal_p':float(p.subs(s,root)),'optimal_delta':float((C/p).subs(s,root))}

# Positive quadrature for all projective moments up to Q tensor Q: the basis
# ensemble with mass 1/(n+1) plus independent fourth-root flat phases with
# mass n/(n+1). The relative phase to R is integrated by the same fourth roots.
def complement_design(n):
    for j in range(n):
        for p in (1,1j,-1,-1j):
            v=np.zeros(n,complex); v[j]=p
            yield v,1/(4*n*(n+1))
    for phases in product((1,1j,-1,-1j),repeat=n):
        yield np.array(phases,complex)/np.sqrt(n),n/((n+1)*4**n)

def quadrature(rho,U,i,eta,lo,hi):
    d=U.shape[0]; n=d-1; V=np.delete(U,i,axis=1); r=U[:,i]; out=np.zeros((d,d),complex)
    xs,ws=leggauss(d+1)
    for x,w in zip(xs,ws):
        t=lo+(x+1)*(hi-lo)/2; weight=w*(hi-lo)/2*n*(1-t)**(n-1)
        for v,wv in complement_design(n):
            Q=W.projector(np.sqrt(t)*r+np.sqrt(1-t)*(V@v)); density,sigma=W.branch_update(rho,Q,eta)
            counts['stock_quadrature_calls']+=1
            out+=weight*wv*density*sigma
    return out

def formulas(d,alpha,eta,s):
    A=1+(d-1)*eta; B=1-eta; b=np.sqrt(B); c=np.sqrt(A)-b
    p=(1-s)**(d-1)*(1+eta*(d*alpha-1)*s)
    C=s*(1-s)**(d-1)*(2*b*c*alpha+c*c/d+c*c*(alpha-1/d)*s)
    return p,C,c

def main():
    focus=exact(); rng=np.random.default_rng(335)
    for d in (2,3,4):
      for frame in range(2):
        U=np.eye(d,dtype=complex) if frame==0 else np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
        I=np.eye(d); R=[W.projector(U[:,j]) for j in range(d)]
        for m in range(2,d+1):
          for eta in (0,.5,.8):
            for k in (1,2):
              A=1+(d-1)*eta; B=1-eta; u=(A/B)**k; alpha=u/(m*u+d-m); beta=1/(m*u+d-m)
              rho=alpha*sum(R[:m])+beta*(I-sum(R[:m]))
              # Generate the matched states with unchanged source from balanced words.
              for i in (0,1):
                word=[j for j in range(m) for _ in range(k)];word.remove(i);word.append(i)
                z=I/d
                for j in word:
                    _,z=W.branch_update(z,R[j],eta); counts['stock_history_calls']+=1
                close(z,rho);counts['matched_history_controls']+=1
              for s in (.25,.5,.75):
                p,C,c=formulas(d,alpha,eta,s)
                dep=(1-c*c/(d+1))*rho+c*c/(d*(d+1))*I
                j0=quadrature(rho,U,0,eta,s,1);j1=quadrature(rho,U,1,eta,s,1)
                l0=quadrature(rho,U,0,eta,0,s);l1=quadrature(rho,U,1,eta,0,s)
                close(np.trace(j0),p); close(np.trace(j1),p)
                close(j0-j1,C*(R[0]-R[1]));close(l0-l1,-C*(R[0]-R[1]))
                close(j0+l0,dep);close(j1+l1,dep)
                close(trd(j0/p,j1/p),C/p); close(trd(l0/(1-p),l1/(1-p)),C/(1-p))
                # Classical-quantum binary flag retained: compare trace distances of both blocks.
                close(trd(j0,j1)+trd(l0,l1),2*C)
                counts['cap_complement_pairs']+=1
                if eta==0:counts['zero_strength_controls']+=1
    print(json.dumps(dict(focus=focus,counts=counts,max_residual=maxerr,source_blob='1fb8d150a2e1373a094346dcceb8886e7b37ae65',scope='Analytic cap and complementary grouping of supplied Haar outcomes. Original weak branch_update unchanged; no occurrence-owned read, gate, callback, or physical activation derived.'),indent=2,sort_keys=True))
if __name__=='__main__': main()
