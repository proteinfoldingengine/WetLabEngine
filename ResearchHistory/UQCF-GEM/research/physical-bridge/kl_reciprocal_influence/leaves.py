"""One blank input, two leaf records. No inverse or reapplication.
Python 3.12 / NumPy 2.3.5, run with assertions.
"""
from contextlib import redirect_stdout
from hashlib import sha1
from io import StringIO
from pathlib import Path
import runpy
import numpy as np

if not __debug__:
    raise RuntimeError("Run without -O")
src = Path(__file__).resolve().parents[1] / 'kl_correction_reference_reuse' / 'response.py'
raw = src.read_bytes()
assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest() == 'fc3623572f5104356d576b67b9bae53bce85b728'
with redirect_stdout(StringIO()):
    base = runpy.run_path(str(src))
lift, S, G, ready, I, same, ket = (base[k] for k in ('lift','S','G','ready','I','same','ket'))
legal = base['stock']['legal']
root = np.sqrt(2.)
a, b, c = np.eye(3)
h, f = (a+b)/root, (a-b)/root
blank, x, y = np.eye(3)
plus, minus = (x+y)/root, (x-y)/root
k = np.kron
def proj(z):
    return np.outer(z, z.conj())
def mixed(p):
    return (1-p)*proj(h) + p*proj(c)
def pair(i,j):
    return np.eye(9)[:,S.index((i,j))]
hh, ff, cc = k(h,h), k(f,f), k(c,c)
symmetric = (k(h,c)+k(c,h))/root
antisymmetric = (k(c,h)-k(h,c))/root
testing = np.column_stack([hh, k(h,c), k(c,h), cc])
def T(z):
    return z.conj().T

def legal_family(m,n,eta=1,xi=1,phase=1):
    """Each parameter choice gives a witness. No classification assumption."""
    left = m*(plus+eta*minus)/root
    right = n*(plus+xi*minus)/root
    first = k(pair(1,1),left)+k(pair(2,1),right)
    out = ready.astype(complex)
    for i,j,op in [(3,1,I),(3,2,G[1]),(1,3,G[0]),(2,3,G[1]@G[0])]:
        out[:, S.index((i,j))] = op@first
    even = (pair(1,1)+pair(2,2))/root
    split = (pair(1,2)+pair(2,1))/root
    out[:, S.index((3,3))] = phase*k(-np.conj(n)*even+np.conj(m)*split,plus)
    return out

def reduced(M,z):
    w = (M@z).reshape(9,-1)
    return w@T(w)
def negativity(rho):
    pt = rho.reshape(3,3,3,3).transpose(0,3,2,1).reshape(9,9)
    return -np.minimum(np.linalg.eigvalsh(pt),0).sum()

def check(M):
    same(T(M)@M,np.eye(9))
    for j,s in enumerate(S):
        for (t,e),amp in zip(base['D'],M[:,j]):
            if t not in legal[s]:
                same(amp,0)
        if 3 not in s:
            same(M[:,j],ready[:,j])
    delta = ready-M
    V = I - delta@T(delta)
    same(T(V)@V,I)
    same(V@ready,M)
    for g in G:
        same(V@g,g@V)
    t = abs(k(ff,plus)@M@symmetric)**2
    r = abs(k(ff,minus)@M@antisymmetric)**2
    A,B = (t+r)/2, 1-t
    odd = proj(f)
    for order,read in enumerate((k(np.eye(3),odd),k(odd,np.eye(3)))):
        effect = T(M)@k(read,np.eye(3))@M
        same(np.diag(T(testing)@effect@testing),[0,A,A,B])
        same(np.trace(effect@k(mixed(.5),mixed(.5))),(1+r)/4)
        inputs = [proj(c)-proj(h),mixed(.25)]
        if order:
            inputs.reverse()
        same(np.trace(effect@k(*inputs)), (1+r)/4)
        signals = [k(h,c),cc] if not order else [k(c,h),cc]
        J = np.column_stack(signals)
        E = T(J)@effect@J
        g = np.ptp(np.linalg.eigvalsh(E))
        same(g*g,(B-A)**2+2*t*B)
        assert g >= .5 - 1.e-12
        contrasts = [E[0,0]-E[1,1],2*E[0,1].real,2*E[0,1].imag]
        same(np.linalg.norm(contrasts),g)
        # One ordinary singleton or a duplicated sender. Tune receiver on h,c.
        def sender(u):
            cols = [k(u,v) if not order else k(v,u) for v in (h,c)]
            Q = np.column_stack(cols)
            return T(Q)@effect@Q
        for old in [h,a,b]:
            delta = sender(c)-sender(old)
            same(np.diag(delta),[A,B-A])
            same(abs(delta[0,1])**2,t*B/2)
            same(np.trace(delta@np.diag([.75,.25])),(1+r)/4)
            assert np.linalg.eigvalsh(delta)[-1] >= .5 - 1.e-12
    joint_odd = T(M)@k(proj(ff),np.eye(3))@M
    same(np.trace(joint_odd@k(mixed(.5),mixed(.5))),(1+r)/4)
    rho = reduced(M,cc)
    same(np.trace(rho@rho),1)
    same(negativity(rho)**2,B*t)
    assert min(t,B)+2*abs(B-A)/3 >= 1/3 - 1e-12
    # Same independent state on both leaves. Choose the phase aligning
    # the hh amplitudes from the two distinct nonblank columns in quadrature.
    L1 = k(hh,plus)@M@symmetric
    L2 = k(hh,plus)@M@cc
    phase = 1j*np.exp(-1j*np.angle(np.conj(L1)*L2))
    w = (h+np.sqrt(3)*phase*c)/2
    rho_pair = reduced(M,k(w,w))
    same(hh@rho_pair@hh, (1+6*(1-t)+9*t)/16)
    same(ff@rho_pair@ff, (6*t+9*(1-t))/16)
    assert negativity(rho_pair) >= 3*np.sqrt(6)/16 - 1e-12
    return t,r,A,B

# Even mixing uses no phase relation between h and c. The next probe does.
def real_probe(M):
    z = (h+1j*root*c)/np.sqrt(3)
    W = np.column_stack([hh,ff])
    rho = reduced(M,k(z,z))
    same(rho, W@np.array([[5,4j],[-4j,4]])@W.T/9)
    same(negativity(rho),4/9)
    # Separating the components before applying the channel gives a separable output.
    A = (M@k(mixed(2/3),mixed(2/3))@T(M)).reshape(9,3,9,3)
    same(np.trace(A,axis1=1,axis2=3), W@np.diag([5,4])@W.T/9)
    w = (h+1j*np.sqrt(3)*c)/2
    assert negativity(reduced(M,k(w,w))) >= 3*np.sqrt(6)/16 - 1e-12

print("Each direction, fixed receiver mixture.  t  r  P(hc)  P(cc)  gap")
for u,v in [(0,1),(1,0),(.6,.8),(.8,.6),(1/root,1/root),(1/root,-1/root)]:
    M = lift(u,v)
    same(M,legal_family(v,-u))
    t,r,A,B = check(M)
    real_probe(M)
    same(r,t)
    same(A/3+B/3,1/3)
    for order in (0,1):
        rhos = []
        for i in (a,b,c):
            z = k(i,c) if not order else k(c,i)
            axes = (0,2) if not order else (1,3)
            rhos.append(np.trace(reduced(M,z).reshape(3,3,3,3),axis1=axes[0],axis2=axes[1]))
        first = a@(rhos[0]-rhos[1])@a
        parity = f@(rhos[0]-rhos[2])@f
        same(first**2 + parity**2,1)
    print("stock % .6f % .6f"% (u,v),*(f"{q:.6f}" for q in (t,r,A,B,(1+r)/4)))
    if u==v:
        # Ordinary chart preparations and diagonal local readouts.
        probs=(abs(M.reshape(3,3,3,3,3))**2).sum(axis=2)
        for local in [probs.sum(axis=0),probs.sum(axis=1).swapaxes(1,2)]:
            for i in (1,2):
                same(local[:,0,:],local[:,i,:])
for ang in np.arange(101)*2*np.pi/101:
    real_probe(lift(np.cos(ang),np.sin(ang)))
print("Real family: N=4/9, dephased N=0. Separable-input guaranteed optimum N=3 sqrt(6)/16.")
print("Real family: basis-sender gap squares sum to 1. Mixed receiver gap at p=1/3 is 1/3.")
print("Balanced stock with basis inputs and diagonal local tests has zero signal.")
sharp = legal_family(1/root,1j/root,1,-1j)
blind = legal_family(1/root,1j/root,1,-1)
for label,M,expected in [('sharp',sharp,[.5,0,.25,.5]),('classical inputs blind',blind,[.5,.5,.5,.5])]:
    t,r,A,B = check(M)
    same(np.array([t,r,A,B]),expected)
    print(label,*(f"{q:.6f}" for q in (t,r,A,B,(1+r)/4)))
for i in np.eye(3):
    for z,axes in [(k(i,c),(0,2)),(k(c,i),(1,3))]:
        rho = reduced(blind,z).reshape(3,3,3,3)
        same(np.trace(rho,axis1=axes[0],axis2=axes[1]),np.diag([.5,.5,0.]))
same(negativity(reduced(blind,cc)),.5)
rng = np.random.default_rng(20261215)
for _ in range(256):
    q = rng.normal(size=2)+1j*rng.normal(size=2)
    m,n = q/np.linalg.norm(q)
    check(legal_family(m,n,*np.exp(2j*np.pi*rng.random(3))))
print("Tuned identical independent inputs: negativity at least 3 sqrt(6)/16 for each three-tag test.")
print("256 complex legal examples checked. Sharp gap 1/4. Two half mixtures give perfect parity agreement.")
same(np.array(check(legal_family(1/root,-1/root,1,-1))),[1,0,.5,0])
print("Tuned receiver with ordinary sender gap at least 1/2. Extremal t=1,r=0 checked.")
print("Tuned sender gap with receiver c at least 1/2, verified via three fixed contrasts.")
# Drop exchange symmetries. Output leaf 2 is local, leaf 1 changes.
directed = ready.copy()
for i,j in [(1,a),(2,b)]:
    directed[:,S.index((3,i))] = k(k(h,j),x)
    directed[:,S.index((i,3))] = k(k(j,h),y)
directed[:,S.index((3,3))] = k(k(f,h),x)
same(directed.T@directed,np.eye(9))
for idx,s in enumerate(S):
    for (t,e),amp in zip(base['D'],directed[:,idx]):
        if t not in legal[s]:
            same(amp,0)
V = I-(ready-directed)@(ready-directed).T
same(V.T@V,I)
same(V@ready,directed)
assert np.linalg.norm(V@G[0]-G[0]@V) > 1
Z = directed.reshape(3,3,3,3,3)
# Reduced leaf 2 depends only on its own input, checked on all matrix units.
J = np.stack([np.diag([1.,1.,0.]),np.outer(h,c)])
same(np.einsum("abtij,adtkl->bdijkl",Z,Z),
     np.einsum("sbj,sdl,ik->bdijkl",J,J,np.eye(3)))
same(reduced(directed,k(c,h)),proj(hh))
same(reduced(directed,cc),proj(k(f,h)))
print("Without exchange symmetries, legal three-tag isometry can signal in just one direction.")
# Four tags as independent binary flags. Compare the full isometry, both marginals
# on all matrix units and the 36-dimensional unitary extension.
e0,e1 = np.eye(2)
d = k(c,e0)-k(h,e1)
one = np.eye(6)-proj(d)
same(one.T@one,np.eye(6))
W = k(one,one).reshape(3,2,3,2,3,2,3,2).transpose(0,2,1,3,4,6,5,7).reshape(36,36)
same(W.T@W,np.eye(36))
L = W[:,::4]
same(T(L)@L,np.eye(9))
F = np.eye(36).reshape(3,3,2,2,36).transpose(1,0,3,2,4).reshape(36,36)
H = k(k(np.eye(3)[[1,0,2]],np.eye(3)[[1,0,2]]),np.eye(4))
for g in [F,H]:
    same(W@g,g@W)
for j,s in enumerate(S):
    for t,row in zip(S,L[:,j].reshape(9,4)):
        if t not in legal[s]:
            same(row,0)
    if 3 not in s:
        same(L[:,j],np.eye(36)[:,4*j])
X = L.reshape(3,3,4,3,3)
Y = one[:,::2].reshape(3,2,3)
local = np.einsum('ati,btk->abik',Y,Y)
same(np.einsum('abtij,cbtkl->acijkl',X,X),np.einsum('acik,jl->acijkl',local,np.eye(3)))
same(np.einsum('abtij,adtkl->bdijkl',X,X),np.einsum('bdjl,ik->bdijkl',local,np.eye(3)))
print("Four tags: product unitary, both swaps, all 81 input matrix units, zero cross influence.")
for v in (1/root,-1/root):
    same((abs(L.reshape(9,4,9))**2).sum(axis=1),
         (abs(lift(1/root,v).reshape(9,3,9))**2).sum(axis=1))
print("All 81 basis chart probabilities equal those of both balanced stock corrections.")
print("PASS")
