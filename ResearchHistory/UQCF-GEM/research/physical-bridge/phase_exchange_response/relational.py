"""Run with OPENBLAS_NUM_THREADS=1 python relational.py [pinned joint_opening_continuation folder]."""
import contextlib, hashlib, io, json, sys
from pathlib import Path
import numpy as np
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent/'stock'
src=(root/'paired.py').read_bytes()
assert hashlib.sha1(f'blob {len(src)}\0'.encode()+src).hexdigest()=='22344bc87078f992bade8ed5ead9e297a0d144b9'
sys.path.insert(0,str(root))
with contextlib.redirect_stdout(io.StringIO()) as stream:
    import paired as p
original=json.loads(stream.getvalue())
print('archived max residual',original['max_residual'])
rng=np.random.default_rng(1591)
z,x,u=np.eye(3,dtype=complex)
V=p.writer(.5)
from itertools import permutations
k=np.kron
I=p.I
n=p.unit(z+x+u)
G=[p.pr(p.exchanged(I[i],I[(i+1)%3],I[(i+2)%3])[2]) for i in range(3)]
H=sum(k(G[i],I-p.pr(I[i])) for i in range(3))
R=np.eye(81)-2*H
err=[]
def check(a,b):
    v=np.linalg.norm(a-b)
    assert v<1e-11,v
    err.append(v)
check(H@H,H)
check(H@k(V,I),0)
check(R@R,np.eye(81))
print('fixed projector rank',np.linalg.matrix_rank(H))
def write(q):
    return k(3*k(p.pr(p.token(q)),I)@V,I)
def axes(d,i,j):
    return np.column_stack([k(I[i],n),k(I[j],I[d])])
def tr_old(state):
    return np.einsum('aibi->ab',state.reshape(27,3,27,3))
def tr_pair(state):
    return np.einsum('aiaj->ij',state.reshape(27,3,27,3))
def dist(a,b):
    return np.linalg.norm(a-b,ord='nuc')/2
def act(op,r):
    return op@r@op.conj().T
# Original raw history. The alternate upstream prior uses -6 instead of -sqrt(12).
chi=np.sqrt([3,2,6])/np.sqrt(11)
M=(I-p.pr(chi))[1:,1:]
M=M/np.trace(M)
check(M,np.array([[9,-np.sqrt(12)],[-np.sqrt(12),5]])/14)
A=axes(0,1,2)
check(np.einsum('aibi->ab',act(A,M).reshape(3,3,3,3))[1:,1:],np.array([[9,-2],[-2,5]])/14)
for d,i,j in permutations(range(3)):
    A=axes(d,i,j)
    target=np.eye(81)-2*k(G[i],I)
    for t in np.linspace(0,np.pi/2,9):
        for phase in [0,.61,1.83,3.4]:
            q=np.cos(t)*I[i]+np.exp(1j*phase)*np.sin(t)*I[d]
            F=write(q)@A
            check(R@F,target@F)
            check(np.linalg.norm(H@F)**2,np.cos(t)**2*np.sin(t)**2/3)
            quiet=write(np.cos(t)*I[i]+np.exp(1j*phase)*np.sin(t)*I[j])@A
            check(H@quiet,0)
            check(H@(write(I[d])@A),0)
    F=write(p.unit(I[i]+I[d]))@A
    state=act(F,M);check(p.tr(state),55/56)
    state/=p.tr(state)
    pair=tr_old(state);old=tr_pair(state)
    target_state=act(target,state)
    check(act(R,state),target_state)
    check(p.expect(p.red(tr_old(target_state)-pair),I[d]),2/33)
    check(tr_pair(target_state),old)
    product=k(pair,old)
    check(tr_pair(product),old);check(tr_old(product),pair)
    if (d,i,j)==(0,1,2):
        print('focus active weight',p.tr(H@state))
        print('matched product pair error',dist(tr_old(act(R,product)),tr_old(target_state)))
        print('matched product carrier gain',np.diag(p.red(tr_old(act(R,product))-pair)).real)
        broad=write(n)@A
        print('three-axis amplitude error, unnormalized',np.linalg.norm((R-target)@broad,2))
        assert np.linalg.norm((R-target)@broad,2)>.1
        for alpha in [0,.1,.5,1]:
            pulse=np.eye(81)+(np.exp(-1j*np.pi*alpha)-1)*H
            gain=p.expect(p.red(tr_old(act(pulse,state))-pair),z)
            check(gain,2/33*np.sin(np.pi*alpha/2)**2)
            print('phase/pi, z gain',alpha,gain)
print('PASS',len(err),'maximum residual',max(err))
# Six focused histories fix a lower bound on rank(U-I), and saturate it.
F6=[];Y6=[]
for d,i,j in permutations(range(3)):
    f=(write(p.unit(I[i]+I[d]))@axes(d,i,j))[:,1]
    F6.append(f);Y6.append((np.eye(81)-2*k(G[i],I))@f)
F6=np.column_stack(F6);Y6=np.column_stack(Y6)
B=Y6-F6
check(B.conj().T@B,np.eye(6)/3)
check(3*B@B.conj().T,H)
check(R@F6,Y6)
print('rank of required differences',np.linalg.matrix_rank(B))
print('full test count',len(err),'largest residual',max(err))
