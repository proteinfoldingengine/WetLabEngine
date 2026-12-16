"""One-use comparison. Python 3.12, NumPy 2.3.5, assertions enabled."""
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
from hashlib import sha1
import runpy
import numpy as np

if not __debug__:
    raise RuntimeError("Run without -O")
root = Path(__file__).resolve().parents[1]
pins = [
  [
    "kl_leaf_access/stock/atomic.py",
    "c10ac57f988a439144e21898bd2b33ece0838a9b"
  ],
  [
    "kl_correction_reference_reuse/stock/reversible.py",
    "79ef0ac81a8f1704e8feaa88007b6d9ff34e7dd6"
  ],
  [
    "kl_correction_reference_reuse/response.py",
    "fc3623572f5104356d576b67b9bae53bce85b728"
  ],
  [
    "kl_correction_reference_reuse/pins.json",
    "6c95f56692f907d87a9663000e1771e8a032b291"
  ],
  [
    "kl_reciprocal_influence/leaves.py",
    "7e4ecbe51642c286898b55d20886b236dfec53be"
  ],
  [
    "kl_reciprocal_influence/receipts.py",
    "076ce0b684e15b968d332b2ea2c1a715619e9c84"
  ],
  [
    "kl_reciprocal_influence/receipts.txt",
    "00df5ab0c7fe38e76b91a1ed8eaefbb90ffceda8"
  ]
]
for file, digest in pins:
    content = (root / file).read_bytes()
    assert sha1(b'blob '+str(len(content)).encode()+b'\0'+content).hexdigest()==digest
buf = StringIO()
with redirect_stdout(buf):
    src = runpy.run_path(str(root / "kl_reciprocal_influence/receipts.py"))
assert buf.getvalue().encode() == (root / pins[-1][0]).read_bytes()
print("Seven source hashes and previous receipt replay verified.")
S, lift, legal, stock, same, pairs = [src[x] for x in ("S","lift","legal","stock","same","pairs")]
T = stock["T"]
one = [s for s in S if s.count(3)==1]
both = (3,3)
e = np.eye(9)
def ket(s):
    return e[S.index(s)]
def dag(x):
    return x.conj().T
def outer(x):
    return np.outer(x,x.conj())
def td(x,y):
    return np.linalg.norm(x-y,ord="nuc")/2
s = sum(map(ket,one))/2
d = ket(both)
pm = np.stack([(s+d)/np.sqrt(2),(s-d)/np.sqrt(2)])
cover = {q:stock["a"].h((-1,0,0),stock["rows"](q)) for q in T}
assert list(cover.values())==[1,2,2,1]
diag = np.array([int(cover.get(q)==1) for q in S])
reference = lift(2**-.5,-2**-.5).reshape(9,3,9)
table = (abs(reference)**2).sum(1)
def effect(M,values):
    return np.einsum("ati,a,atj->ij",M.conj(),values,M)
def channel(M):
    return np.einsum("ati,btj->abij",M,M.conj())
def reduced(M,z,chart=True):
    A = np.einsum("ati,i->at",M,z)
    return A@dag(A) if chart else A.T@A.conj()
def validate(M):
    same(effect(M,np.ones(9)),np.eye(9))
    same((abs(M)**2).sum(1),table)
    for j,q in enumerate(S):
        for i,t in enumerate(S):
            if t not in legal[q]:
                same(M[i,:,j],0)
    K = effect(M,diag)
    P = np.real(np.diag(pm@K@pm.T))
    C = abs(P[0]-P[1])
    gaps = []
    for u in one:
        pos = u.index(3)
        label = u[1-pos]
        read = effect(M,np.array([int(t[pos]==label) for t in S]))
        i = S.index(u)
        same(read[i,-1],K[i,-1])
        z = np.stack([(ket(u)+d)/np.sqrt(2),(ket(u)-d)/np.sqrt(2)])
        gaps.append(float(np.diff(np.diag(z@read@z.T).real)[0]))
    same(abs(sum(gaps))/2,C)
    return C,np.array(gaps)

def family(lam):
    # Only the doubly duplicated column changes. The new direction is w.
    M = np.pad(reference,((0,0),(0,1),(0,0)))
    M[:,:3,-1] *= lam
    M[:,3,-1] = np.array([int(t in T) for t in S])*np.sqrt(1-lam**2)/2
    return M

def flags(M):
    C, gaps = validate(M)
    # Orthogonal nonterminal blank inputs and nonblank images give a unitary completion.
    k = M.shape[1]
    ready = np.kron(np.eye(9),np.eye(k)[:,:1])
    delta = ready-M.reshape(9*k,9)
    U = np.eye(9*k)-delta@dag(delta)
    same(dag(U)@U,np.eye(9*k))
    same(U@ready,M.reshape(9*k,9))
    for swap in (True,False):
        ids = [S.index(t[::-1] if swap else tuple({1:2,2:1,3:3}[v] for v in t)) for t in S]
        tag = [0,2,1,3] if swap else list(range(4))
        G = np.kron(np.eye(9)[ids],np.eye(k)[tag])
        same(U@G,G@U)
    same(gaps,np.ones(4)*C/2)
    for t in T:
        labels = {n:q for q,r,n in pairs if r==t}
        v = np.stack([M[S.index(t),:,S.index(labels[j])] for j in range(4)])
        v /= np.linalg.norm(v,axis=1)[:,None]
        blank,a,b,z = v
        same(v[:3]@dag(v[:3]),np.eye(3))
        x = (a+b)/np.sqrt(2)
        D = td(outer(x),outer(z))
        mixed = td((outer(a)+outer(b))/2,outer(z))
        same(C*C+D*D,1)
        same(mixed,(1+np.sqrt(9-8*C*C))/4)
        rank = np.linalg.matrix_rank(v,tol=1e-10)
        assert rank == (3 if C>1-1e-12 else 4)
    V = td(*[reduced(M,w) for w in pm])
    same(V,C)
    return C,float(gaps[0]),D,(1+mixed)/2,V,rank

same(channel(family(1)),channel(reference))
# At zero the entire chart channel equals the prior independent implementation.
same(channel(family(0)),channel(src["L"].reshape(9,4,9)))
print("All 81 basis probabilities agree. At zero all 81 chart matrix units match independent flags.")
print("Cover gap | local gap | resolved D(s,d) | P(binary) | chart D(+,-) | rank")
for lam in [1,.99,.8,.6,0]:
    C,gap,D,P,V,r = flags(family(lam))
    print(f"{C:9.5f}   {gap:9.5f}      {D:9.5f}        {P:9.5f}        {V:9.5f}      {r}")
for v in (2**-.5,-2**-.5):
    C,gaps = validate(lift(2**-.5,v).reshape(9,3,9))
    same(C,1)
    same(abs(gaps),.5)

# General asymmetric legal isometries with the same table.
# x_j and y_i use disjoint tag subspaces. Residual double components
# complete the unit vector independently at every terminal.
rng = np.random.default_rng(20261215)
for _ in range(256):
    M = np.zeros((9,9,9),complex)
    params = rng.uniform(0,1,2)*np.exp(2j*np.pi*rng.random(2))
    scale = np.sqrt(1-np.linalg.norm(params)**2/2)
    for i,(u,v) in enumerate(T):
        j=S.index((u,v))
        M[j,0,j]=1
        M[j,v,S.index((3,v))]=2**-.5
        M[j,2+u,S.index((u,3))]=2**-.5
        M[j,[v,2+u],-1] = (1 if u==v else -1)*params/(2*np.sqrt(2))
        M[j,5+i,-1] = scale/2
    # A Haar-like basis change on the nonblank record can hide its logical labels.
    R = np.linalg.qr(rng.normal(size=(8,8))+1j*rng.normal(size=(8,8)))[0]
    M[:,1:,:] = np.einsum("ab,tbi->tai",R,M[:,1:,:])
    C,gaps = validate(M)
    assert max(abs(gaps)) >= C/2-1.e-12
    D = binary = 0
    for t in T:
        Z = M[S.index(t)]
        x,z = 2*Z@s,2*Z@d
        a,b = [np.sqrt(2)*Z@ket(q) for q in one if t in legal[q]]
        D += td(outer(x),outer(z))/4
        binary += td((outer(a)+outer(b))/2,outer(z))/4
    assert D*D+C*C <= 1+1.e-12
    assert binary <= (1+np.sqrt(9-8*C*C))/4+1.e-12
print("256 complex controls without imposed exchange covariance passed.")

# Make a new readable record of whether any withdrawal occurred.
# The old chart channel is identical even on arbitrary superpositions.
M = np.zeros((9,3,2,9))
M[:,0,0,:]=reference[:,0,:]
M[:,1:,1,:]=reference[:,1:,:]
same(channel(M.reshape(9,6,9)),channel(reference))
env = np.einsum("atfi,atgj->fgij",M,M)
same(env[1,1],np.diag([float(3 in q) for q in S]))
same(env[0,1],0)
# Coherence of the old tag can change when access to the new flag is excluded.
old_tag = np.einsum("ati,auj->tuij",reference,reference)
new_tag = np.einsum("atfi,aufj->tuij",M,M)
assert np.max(abs(old_tag-new_tag)) > .5
print("A copied any-removal bit leaves every old chart matrix unit unchanged. Old tag coherence changes.")

# Remove the assumption that ordinary transition probabilities are preserved.
# Different probabilities per single duplicate and a fresh double-only component.
def general(M):
    same(effect(M,np.ones(9)),np.eye(9))
    K=effect(M,diag)
    C=abs(2*np.real(s@K@d))
    W=np.einsum("ati,i->at",M,s)
    Z=np.einsum("ati,i->at",M,d)
    D=sum(td(outer(u),outer(v)) for u,v in zip(W,Z))
    assert C*C+D*D<=1+1e-12
    gs=[]
    overlap=0
    coeff=[]
    leak=0
    for q in one:
        i=q.index(3)
        read=effect(M,np.array([int(t[i]==q[1-i]) for t in S]))
        j=S.index(q)
        same(read[j,-1],K[j,-1])
        alpha=2*K[j,-1]
        coeff.append(alpha)
        gs.append(alpha.real)
        p=K[j,j].real
        if 1.e-13<p<1-1.e-13:
            overlap+=abs(alpha)**2/(4*p*(1-p))
        else:
            assert abs(alpha)<1.e-10
        probes=[(ket(q)+sign*1j*d)/np.sqrt(2) for sign in (1,-1)]
        vals=[v.conj()@read@v for v in probes]
        same(vals[1]-vals[0],alpha.imag)
    same(abs(sum(gs))/2,C)
    for t in T:
        i=S.index(t)
        X=np.column_stack([M[i,:,S.index(q)] for q in one if t in legal[q]])
        # Columns are orthogonal. Treat roundoff near sin(pi) as zero.
        Q=X[:,np.linalg.norm(X,axis=0)>1.e-10]
        residual=Z[i]-Q@np.linalg.pinv(Q)@Z[i]
        leak+=np.linalg.norm(residual)**2
    same(overlap+leak,1.)
    assert np.linalg.norm(coeff)**2<=overlap+1e-12
    assert leak<=1-C*C+1e-12
    assert np.dot(gs,gs)<=1+1e-12
    assert max(abs(np.array(gs)-np.mean(gs)))**2<=.75*(1-C*C)+1e-12
    return C,D
for _ in range(256):
    M=np.zeros((9,9,9),complex)
    pars=rng.random(4)
    w=rng.normal(size=5)+1j*rng.normal(size=5)
    w=w/np.linalg.norm(w)
    for j,t in enumerate(T):
        i=S.index(t)
        M[i,0,i]=1
        M[i,5+j,-1]=w[-1]/2
        for b,q in enumerate(one):
            if t not in legal[q]:
                continue
            p=pars[b] if t[0]==t[1] else 1-pars[b]
            sign=1 if t[0]==t[1] else -1
            M[i,1+b,S.index(q)]=np.sqrt(p)
            M[i,1+b,-1]=sign*np.sqrt(1-p)*w[b]
    general(M)
for lam in (0,.3,1):
    M=family(lam).astype(complex)
    M[:,:,-1]*=1j
    C,D=general(M)
    same(C,0)
    same(D,np.sqrt(1-lam**2))
print("Phase controls passed. The real contrast can vanish despite imaginary influence.")
for theta in np.linspace(0,2*np.pi,101):
    M=lift(np.cos(theta),np.sin(theta)).reshape(9,3,9)
    C,D=general(M)
    same(C,abs(np.sin(2*theta)))
    same(C*C+D*D,1)
print("No balance premise: 256 unequal-weight controls and 101 real lifts passed.")
print("PASS")
