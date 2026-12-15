"""Pinned weak writer: phase-independent support witness. NumPy + SymPy.
Reconstructed source matrices, not an unchanged caller import.
"""
import numpy as np
import sympy as sp
from math import sqrt, factorial
from collections import Counter
I=np.eye(3,dtype=complex); z,x,u=I
P=lambda v:np.outer(v,v.conj()); dg=lambda a:a.conj().T
F=[I/sqrt(3),np.diag([1,-1,0])/sqrt(2),np.diag([1,1,-2])/sqrt(6)]
for i,j in ((0,1),(0,2),(1,2)):
    H=np.outer(I[i],I[j]);F.extend([(H+dg(H))/sqrt(2),1j*(H-dg(H))/sqrt(2)])
F=np.array(F)
M=np.array([sqrt(3*(1-3/24)+1/24)*F[0],*[f/sqrt(24) for f in F[1:]]])
V=np.vstack(M); Q=np.eye(27)-V@dg(V)
# The complement of the support after independent record-slot phases.
# Each listed pair (a,l) is a zero output row of M_a.
zeros=[(a,l) for a,m in enumerate(M) for l in range(3) if np.linalg.norm(m[l,:])<1e-12]
Z=np.diag([float((a,l) in zeros) for a in range(9) for l in range(3)])
counts=Counter();err=0.
def ck(label,a,b):
    global err
    e=float(np.max(np.abs(np.asarray(a)-np.asarray(b))));assert e<2e-11,(label,e,a,b)
    err=max(err,e);counts[label]+=1
ck('writer isometry',dg(V)@V,I);ck('support rank',np.trace(Z),7);ck('dark support',Z@V,0)
ck('subeffect of coherent range complement',Q@Z,Z)
# Span of the record-pinched writer range, independently check every row support.
blocks=np.zeros((27,27),complex)
for a,m in enumerate(M):blocks[3*a:3*a+3,3*a:3*a+3]=m@dg(m)
ck('twirled support rank',np.linalg.matrix_rank(blocks,tol=1e-12),20)
ck('twirled support',Z@blocks,0)
# Haar average diagonal support effect on the input. p=(|q_i|^2), uniform simplex.
p=sp.symbols('p0:3',real=True)
weights=[sp.Rational(8,3)*p[1]*p[2],sp.Rational(8,3)*p[0]*p[2],sp.Rational(8,3)*p[0]*p[1]+sp.Rational(2,3)*(p[0]-p[1])**2]
def avg(poly):
    return sum(coef*sp.Rational(2*np.prod([factorial(k) for k in powers],dtype=int).item(),factorial(sum(powers)+2)) for powers,coef in sp.Poly(sp.expand(poly),p).terms())
exact=[avg(sum(w*sp.Rational(1,2)*((1+2*p[l])*int(l==j)+p[l]*p[j]) for l,w in enumerate(weights))) for j in range(3)]
print('forbidden record/carrier pairs',zeros,'exact Haar effect diagonal',exact)
E=np.diag([float(t) for t in exact]);
# Independent deterministic integration: simplex Gauss quadrature + 4 phases.
# Degree <=4 in simplex probabilities; fourth roots integrate cross harmonics.
# use 8 phases to avoid aliasing any fourth-order harmonics.
node,weight=np.polynomial.legendre.leggauss(6);acc=np.zeros((3,3),complex);norm=np.zeros((3,3),complex)
comp=np.zeros((3,3),complex)
def token(q):
    A=sqrt(4/3)*(P(q)-I/3)+I/(3*sqrt(3))
    return np.einsum('aij,ij->a',F.conj(),A)
def kraus(q):return (I+P(q))/sqrt(2)
for s,ws in zip((node+1)/2,weight/2):
 for t,wt in zip((node+1)/2,weight/2):
  for b in range(8):
   for c in range(8):
    q=np.sqrt([s,(1-s)*t,(1-s)*(1-t)])*np.exp(2j*np.pi*np.array([0,b,c])/8)
    v=token(q);K=kraus(q);w=2*(1-s)*ws*wt/64
    ck('token norm',np.vdot(v,v),1)
    ck('pinned token identity',3*np.kron(v.conj()[None,:],I)@V,K)
    # effect pulled back from normalized token-product branch, with all outcomes counted.
    lift=np.kron(v[:,None],K);acc+=w*dg(lift)@Z@lift;comp+=w*dg(lift)@Q@lift;norm+=w*dg(K)@K
ck('Haar normalization',norm,I);ck('Haar diagonal support effect',acc,E);ck('full coherent complement effect',comp,5*I/6)
# Frame robustness on the same identified record slots and carrier rays.
rng=np.random.default_rng(20261214)
for _ in range(32):
    T=np.kron(np.diag(np.exp(2j*np.pi*rng.random(9))),np.diag(np.exp(2j*np.pi*rng.random(3))))
    ck('independent slot/ray phase invariance',dg(T)@Z@T,Z)
    ck('dark even after independent rephasing',Z@T@V,0)
    q=rng.normal(size=3)+1j*rng.normal(size=3);q/=np.linalg.norm(q)
    v=token(q);K=kraus(q);L=np.kron(v[:,None],K)
    ck('resolved contrast phase invariant',dg(T@L)@Z@(T@L),dg(L)@Z@L)
# Quiet exception: resolved coordinate u has no weight on any forbidden record slot.
Lu=np.kron(token(u)[:,None],kraus(u));ck('resolved u quiet exception',Z@Lu,0)
# Focus q=(z+x)/sqrt2 for the original loss pointer input, plus guard carrier z.
rho=np.array([[0,0,0],[0,9/14,-sqrt(12)/14],[0,-sqrt(12)/14,5/14]],complex)
q=(z+x)/sqrt(2);K=kraus(q);L=np.kron(token(q)[:,None],K)
for label,r in [('loss_pointer',rho),('guard_z',P(z))]:
    dens=np.trace(K@r@dg(K)).real
    hit=np.trace(Z@L@r@dg(L)).real/dens
    print(label,'Haar hit',np.trace(E@r).real,'focus density',dens,'conditional focus hit',hit)
print('Haar eigenvalues',np.linalg.eigvalsh(E),'checks',sum(counts.values()),'max residual',err)
print(dict(counts))
