"""Universal terminal observables. Single-use isometries, no repetitions."""
from contextlib import redirect_stdout
from hashlib import sha1
from io import StringIO
from pathlib import Path
import runpy
from itertools import permutations, product
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
root = Path(__file__).resolve().parents[1]
archive = root / 'kl_correction_reference_reuse'
for path, digest in [
    (archive/'response.py','fc3623572f5104356d576b67b9bae53bce85b728'),
    (archive/'pins.json','6c95f56692f907d87a9663000e1771e8a032b291'),
    (archive/'stock/reversible.py','79ef0ac81a8f1704e8feaa88007b6d9ff34e7dd6'),
    (root/'kl_leaf_access/stock/atomic.py','c10ac57f988a439144e21898bd2b33ece0838a9b'),
]:
    raw = path.read_bytes()
    assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest() == digest
with redirect_stdout(StringIO()):
    src = runpy.run_path(str(archive/'response.py'))
S, G, ready, same, lift = [src[x] for x in ('S','G','ready','same','lift')]
T, legal = [src['stock'][x] for x in ('T','legal')]
ix = [S.index(s) for s in T]
flip = ready.T@G[1]@ready
leaf = ready.T@G[0]@ready
F = flip[np.ix_(ix,ix)]
q = np.sqrt(.5)
a,b = np.eye(2)
h,f = q*(a+b),q*(a-b)
def adj(A):
    return A.conj().T

def prob(V):
    return (abs(V)**2).sum(axis=1)
def read(V,O):
    return np.einsum("ati,ab,btj->ij", V.conj(),O,V)
def validate(V,H,L):
    k = len(H)
    same(read(V,np.eye(4)),np.eye(9))
    for i,s in enumerate(S):
        for j,t in enumerate(T):
            if t not in legal[s]:
                same(V[j,:,i],0)
        if s in T:
            same(V[:,:,i],np.outer(np.eye(4)[T.index(s)],np.eye(k)[0]))
    # Extend by swapping the orthogonal damaged sources and images.
    W = np.zeros((9,k,9),complex)
    W[ix] = V
    blank = np.kron(np.eye(9),np.eye(k)[:,:1])
    delta = blank-W.reshape(9*k,9)
    U = np.eye(9*k)-delta@adj(delta)
    same(adj(U)@U,np.eye(9*k))
    same(U@blank,W.reshape(9*k,9))
    for g in [np.kron(flip,H),np.kron(leaf,L)]:
        same(U@g,g@U)
    same(adj(U@blank)@np.kron(flip,H)@(U@blank),flip)

def inert(m,n):
    # Single columns use m for same and n for split. The cc column
    # is orthogonal to all four of them, also for complex m,n.
    same(abs(m)**2+abs(n)**2,1)
    V = (m*lift(0,1)-n*lift(1,0)).astype(complex).reshape(9,3,9)[ix]
    V[:,:,ix] = np.eye(12).reshape(4,3,12)[:,:,::3]
    V[:,:,-1] = V[:,:,-1].conj()
    validate(V,np.eye(3),np.eye(3)[[0,2,1]])
    same(read(V,F),flip)
    return V

def signed():
    # The nonblank tags now carry the holder-odd character.
    V = np.zeros((4,3,9),complex)
    V[:,0,ix] = np.eye(4)
    for i,state in [(1,a),(2,b)]:
        sign = 1 if i==1 else -1
        V[:,1,S.index((3,i))] = sign*np.kron(h,state)
        V[:,2,S.index((i,3))] = sign*np.kron(state,h)
    V[:,1,-1] = q*np.kron(f,h)
    V[:,2,-1] = q*np.kron(h,f)
    validate(V,np.diag([1,-1,-1]),np.eye(3)[[0,2,1]])
    same(read(V,F)[-1,-1],-1)
    return V

def classify(label,maps,target):
    basis = [np.diag(row) for row in np.eye(4)]
    for i in range(4):
        for j in range(i):
            unit = np.outer(np.eye(4)[i],np.eye(4)[j])
            basis += [unit+unit.T,1j*(unit-unit.T)]
    def pull(V):
        return np.stack([read(V,A).ravel() for A in basis],axis=1)
    diffs = np.vstack([pull(V)-pull(maps[0]) for V in maps[1:]])
    real = np.vstack([diffs.real,diffs.imag])
    r = np.linalg.matrix_rank(real,1.e-10)
    d = np.linalg.matrix_rank(real[:,:4],1.e-10)
    assert (r,d)==target,(r,d)
    print(label, "rank", r, "nullity", 16-r, "diagonal nullity", 4-d)

all_maps = [inert(1,0),inert(0,1),inert(q,q),inert(q,1j*q)]
classify("Three tags, holder-inert",all_maps,(14,3))
B = signed()
A = all_maps[2]
same(prob(A),prob(B))
classify("Allow the sign on the two occupied tags",all_maps+[B],(15,3))

# Fix ONE permutation action. The last four tags are xA,xB,yA,yB.
# The even and odd combinations leave room for both three-state witnesses.
hold = np.eye(5)[[0,2,1,4,3]]
swap = np.eye(5)[[0,3,4,1,2]]
def embed(sign):
    z,xa,xb,ya,yb = np.eye(5)
    return np.column_stack([z,q*(xa+sign*xb),q*(ya+sign*yb)])
def include(V,sign):
    return np.einsum("kb,abj->akj",embed(sign),V)
family = []
print("Occupied odd weight / chart holder expectation / joint holder expectation for cc")
for p in [0,.25,.5,.75,1]:
    R = np.sqrt(1-p)*include(A,1)+np.sqrt(p)*include(B,-1)
    R[:,:,ix] = include(A,1)[:,:,ix]
    validate(R,hold,swap)
    same(prob(R),prob(A))
    same(read(R,F)[-1,-1],1-2*p)
    joint = np.einsum("at,ab,tu,bu->",R[:,:,-1].conj(),F,hold,R[:,:,-1])
    same(joint,1)
    print(f"{p:.2f} {1-2*p:+.2f} {joint.real:+.2f}")
    family.append(R)
included = [include(V,1) for V in all_maps]
for V in included:
    validate(V,hold,swap)
classify("Five tags, fixed permutation action",included+family,(15,3))
D = np.diag([1,-1,-1,1])@(np.eye(4)-F)/2
same(read(A,D)[-1,-1],0)
same(read(B,D)[-1,-1],0)
same(read(A,D)[S.index((3,1)),-1],0)
same(read(B,D)[S.index((3,1)),-1],.5)
balanced = [inert(q,phase*q) for phase in (1,-1,1j,-1j)]
for V in balanced:
    same(prob(V),prob(A))
    same(read(V,D),read(A,D))
    validate(include(V,1),hold,swap)
classify("Three tags, holder-inert, fixed balanced table",balanced,(13,3))
classify("Five tags, fixed permutations and balanced table",
         [include(V,1) for V in balanced]+family,(15,3))

# At a shared singleton outcome, a nonzero vector cannot be orthogonal
# to itself. Count commuting tag permutations passing this necessary test.
for k in (2,3,4,5):
    identity = np.eye(k)
    acts = [identity[[0,*perm]] for perm in permutations(range(1,k))]
    involutions = [a for a in acts if np.array_equal(a@a,identity)]
    count = 0
    for H,L in product(involutions,repeat=2):
        if np.array_equal(H,identity) or not np.array_equal(H@L,L@H):
            continue
        if not np.array_equal(L,identity) and not np.array_equal(H@L,identity):
            count+=1
    print("k =", k, "ordered permutation pairs passing the necessary test", count)
    assert bool(count)==(k==5)
print("PASS. Pinned inputs, legal support, terminal blanks, unitary extensions, both swaps and ranks verified.")
