"""Old chart cover, blank correction and an optional reversible cover reader.
Use Python 3.12 with NumPy and assertions enabled.
"""
from contextlib import redirect_stdout
from hashlib import sha1
from io import StringIO
from pathlib import Path
import runpy
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[1] / "kl_correction_reference_reuse"
for name, blob in [("response.py","fc3623572f5104356d576b67b9bae53bce85b728"),
                   ("pins.json","6c95f56692f907d87a9663000e1771e8a032b291")]:
    data = (root / name).read_bytes()
    assert sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest() == blob
with redirect_stdout(StringIO()):
    base = runpy.run_path(str(root / 'response.py'))
stock, S, G, ready, lift, same = (base[x] for x in ("stock","S","G","ready","lift","same"))
k = np.kron
def adj(x):
    return x.conj().T
def pure(x):
    return np.outer(x,x.conj())
def td(a,b):
    return np.linalg.norm(a-b,ord="nuc")/2
def chart(i,j):
    return np.eye(9)[:,S.index((i,j))]

# Actual cover function on every OLD and terminal chart.
h = [stock["a"].h((-1,0,0),stock["rows"](c)) for c in S]
assert h == [1,2,1,2,1,1,1,1,1]
P = np.diag([int(x==1) for x in h])
Q = np.eye(9)-P
D = np.diag([int(3 in c) for c in S])
B = (chart(1,1)+chart(2,2))/np.sqrt(2)
T = (chart(1,2)+chart(2,1))/np.sqrt(2)
s = sum(chart(*c) for c in S if c.count(3)==1)/2
d = chart(3,3)
blank,x,y = np.eye(3)
plus=(x+y)/np.sqrt(2)
I=np.eye(27)

# Optional reader R of g(C)=1[h(C)=1] on a separate bit.
zero,one=np.eye(2)
X=np.array([[0,1],[1,0]])
R=k(k(P,np.eye(3)),X)+k(k(Q,np.eye(3)),np.eye(2))
same(R@R,np.eye(54))
J=R@k(I,zero[:,None])
same(adj(J)@J,I)
# J is an isometry into the subspace with an accurate pointer.
for u,v in [(0,1),(1,0),(.6,.8),(.8,.6),(2**-.5,2**-.5),(2**-.5,-2**-.5)]:
    V=lift(u,v)
    U=I-(ready-V)@adj(ready-V)
    W=R@k(U,np.eye(2))@R
    same(U@ready,V)
    same(adj(U)@U,I)
    same(W@W,np.eye(54))
    same(adj(W)@W,np.eye(54))
    same(W@J,J@U)
    q=u*s-v*d
    same(P@q,q)
    same(P@T,0)
    # All columns of a two-dimensional quantum code, including relative phases.
    inp=np.column_stack([k(q,blank),k(T,blank)])
    out=np.column_stack([-k(T,plus),k(T,blank)])
    same(adj(inp)@inp,np.eye(2))
    same(U@inp,out)
    same(J@inp,np.column_stack([k(inp[:,0],one),k(inp[:,1],zero)]))
    same(W@J@inp,k(out,zero[:,None]))
    for g in G:
        same(g@inp,inp)
        same(U@g,g@U)
        same(W@k(g,np.eye(2)),k(g,np.eye(2))@W)
    # Exact worst-case effect loss on blank chart inputs.
    A=adj(V)@k(P,np.eye(3))@V
    same(P-A,pure(q)+(u*u)*(D-pure(s)-pure(d)))
    same(np.linalg.eigvalsh(P-A)[-1],1)
    if u==1:
        originals=np.column_stack([chart(2,1),chart(3,1),chart(2,3)])
        same(V@originals,k(chart(2,1)[:,None],np.column_stack([blank,-x,-y])))
print("Old cover by chart order 11,12,13,21,22,23,31,32,33:", h)
print("Six archived lifts: old cover contrast 1, final chart contrast 0, final tag contrast 1.")
print("A full qubit transfers under each stock reflection, and a qutrit at (1,0).")
print("Optional reader: W J = J U on all 27 columns, both swaps and unitarity verified.")

# Symmetric constructions with four tags, independent of the stock coefficients.
def four(p):
    a,b=np.sqrt(p),np.sqrt(1-p)
    tags=np.eye(4)
    init=k(np.eye(9),tags[:,0:1])
    V=init.copy()
    for j,c in enumerate(S):
        if c==(3,3):
            V[:,j]=k(a*B+b*T,tags[:,3])
        elif 3 in c:
            idx=c.index(3)
            val=c[1-idx]
            swap=list(c)
            swap[idx]=3-val
            V[:,j]=k(a*chart(val,val)+b*chart(*swap),tags[:,idx+1])
        for t,row in zip(S,V[:,j].reshape(9,4)):
            if t not in stock["legal"][c]:
                same(row,0)
    U=np.eye(36)-(init-V)@adj(init-V)
    same(adj(U)@U,np.eye(36))
    same(U@init,V)
    for choose in [0,1]:
        tr=[S.index(c[::-1] if choose else tuple(3-i if i!=3 else i for i in c)) for c in S]
        tg=[0,2,1,3] if choose else [0,1,2,3]
        g=k(np.eye(9)[tr],np.eye(4)[tg])
        same(U@g,g@U)
    return V

def N(out):
    z=out.reshape(3,3,3,3).transpose(0,3,2,1).reshape(9,9)
    return -np.minimum(np.linalg.eigvalsh(z),0).sum()

def channel(V,rho):
    return np.trace((V@rho@adj(V)).reshape(9,4,9,4),axis1=1,axis2=3)
def local(V,rho,sigma,reverse):
    z=channel(V,k(sigma,rho) if reverse else k(rho,sigma)).reshape(3,3,3,3)
    if reverse:
        return np.trace(z,axis1=0,axis2=2)
    return np.trace(z,axis1=1,axis2=3)

def predicted(rho,sigma,p):
    # Linear extension to all matrix units on the receiving and sending inputs.
    t=2*np.sqrt(p*(1-p))
    block=rho[:2,:2]
    m=sigma[0,0]+sigma[1,1]
    z=m*block+sigma[2,2]*(block*np.array([[1,t],[t,1]]))
    z+=rho[2,2]*(np.trace(sigma)*np.array([[1,t],[t,1]]) +
                  (sigma[0,0]-sigma[1,1])*(2*p-1)*np.diag([1,-1]))/2
    return np.pad(z,((0,1),(0,1)))

rng=np.random.default_rng(20261215)
def random_pure():
    x=rng.normal(size=3)+1j*rng.normal(size=3)
    return pure(x/np.linalg.norm(x))
print("p      worst cover loss    local gap    N(33)")
for p in (0,.25,.5,.625,.75,.875,1):
    V=four(p)
    E=adj(V)@k(P,np.eye(4))@V
    same(P-E,(1-p)*D)
    for reverse in (False,True):
        for a in np.eye(9).reshape(9,3,3):
            for b in np.eye(9).reshape(9,3,3):
                same(local(V,a,b,reverse),predicted(a,b,p))
        r=[local(V,pure(y),pure(j),reverse) for j in [blank,x]]
        gap=td(*r)
        same(gap,abs(2*p-1))
    n=N(channel(V,pure(d)))
    same(n,abs(p-.5))
    for _ in range(100):
        a,b,c=[random_pure() for _ in range(3)]
        assert td(local(V,a,b,False),local(V,a,c,False)) <= abs(2*p-1)+1e-12
        assert N(channel(V,k(a,b))) <= abs(p-.5)+1e-12
    print(f"{p:.3f}       {1-p:.3f}           {gap:.3f}       {n:.3f}")
print("All 81 matrix units per receiving channel and 700 complex product probes checked.")
print("PASS")
