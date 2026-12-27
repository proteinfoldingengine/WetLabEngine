"""Independent construction. Compare majorization with every trace-norm breakpoint."""
import numpy as np
from itertools import combinations,product
if not __debug__: raise RuntimeError("Enable assertions")
rng=np.random.default_rng(2026122707)
tol=1e-9
def ck(a): assert np.max(np.abs(a))<tol
def U(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def adj(a):return a.conj().T
def gram(a):return a@adj(a)
k=np.kron
I=np.eye(2)
Y=np.array([[0,-1j],[1j,0]])
F=k(k(Y,Y),Y)
def view(A,s):
    t=list(s)+[j for j in range(3) if j not in s]
    d=2**len(s)
    return np.trace(A.reshape((2,)*6).transpose(t+[3+i for i in t]).reshape(d,8//d,d,8//d),axis1=1,axis2=3)
views=["".join(c) for j in (1,2,3) for c in combinations("ABC",j)]
def check(a,fixed):
    ck(a@a-a/2)
    ck(np.trace(a)-1)
    b=(np.eye(8)-2*a)/6
    p={}; norms={}; mass={}
    for name in views:
        s=tuple("ABC".index(i) for i in name)
        u,v=view(a,s),view(b,s)
        d=8//len(u)
        ck(2*u+6*v-d*np.eye(len(u)))
        ck(u@v-v@u)
        p[name]=np.repeat(np.linalg.eigvalsh(u)[::-1]/d,d)
        norms[name]=(u,v)
        mass[name]=np.trace(u@u).real/d
    one={s:8*mass[s]-1 for s in "ABC"}
    two={s:8*mass[s]-1-sum(one[i] for i in s) for s in ["AB","BC","AC"]}
    ck(sum(two.values())-1-4*np.trace(a@F@a.conj()@F))
    assert max(two.values())>=1/3-tol
    assert max(min(mass[s]-mass[j] for j in s) for s in two)>=1/24-tol
    # t=6z/(1-2z) translates each finite hinge. Multiply norm by 1-2z.
    z=np.clip(np.r_[0,0.5,np.concatenate(list(p.values()))],0,0.5)
    gain={}
    for s,(u,v) in norms.items():
        Z=z[:,None,None]
        gain[s]=np.linalg.svd((1-2*Z)*u-6*Z*v,compute_uv=False).sum(1)
        ck(gain[s]-np.abs(p[s][None,:]-Z[:,:,0]).sum(1))
    def maj(s,t): return np.min(np.cumsum(p[s]-p[t]))>=-tol
    for s,t in product(views,repeat=2):
        assert maj(s,t)==(np.min(gain[s]-gain[t])>=-tol)
        if set(t)<=set(s):assert maj(s,t)
    assert any(maj("ABC",s) and not maj(s,"ABC") and all(maj(s,i) and not maj(i,s) for i in s) for s in two)
    if fixed:
        order=dict(ABC=0,AB=1,AC=2,BC=2,C=3,A=4,B=4)
        for s,t in product(views,repeat=2):assert maj(s,t)==(order[s]<=order[t])
for _ in range(240):
    check(gram(U(8)[:,:2])/2,False)
P=np.array([[1,1],[0,0],[0,0],[1,-1]])/np.sqrt(2)
for _ in range(120):
    Q=gram(U(4)[:,:2])
    B=np.trace(Q.reshape(2,2,2,2),axis1=1,axis2=3)
    d,T=np.linalg.eigh(B)
    assert 1<d[-1]<2
    V=k(k(U(2),U(2)),U(2))@k(P@adj(T[:,::-1]),I)
    check(V@Q@adj(V)/2,True)
print("seed 2026122707 | 240 general + 120 fixed-AB family | tolerance 1e-9")
print("17640 ordered comparisons | all breakpoints | all purity and chain checks passed")
