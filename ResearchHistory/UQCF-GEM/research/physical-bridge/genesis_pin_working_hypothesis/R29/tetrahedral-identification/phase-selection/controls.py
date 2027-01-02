"""Direct qutrit propagation from the pinned projectors. Run with assertions on."""
from itertools import product, permutations
from hashlib import sha256
from pathlib import Path
from types import ModuleType
import sys
import numpy as np

assert __debug__
data = Path(sys.argv[1]).read_bytes()
assert sha256(data).hexdigest()=='176feab6e5b6865043636de7802848b7159ace42aee866bbc063c3ff19aaf1fe'
src = ModuleType('archived')
exec(compile(data,'history_algebra.py','exec'),src.__dict__)
I = np.eye(3)
S = range(4)
P = np.array(src.tetrahedral_projectors())
k = src.tetrahedral_weight()
N = I-P
J = np.ones((4,4))/4
native = np.sqrt(k)*P
def near(x,y):
    assert np.max(np.abs(np.asarray(x)-y))<1.e-12
def act(A,X):
    return sum(B@X@B.conj().T for B in A)
def phase(z):
    D = J+z*(np.eye(4)-J)
    for p in permutations(S):
        near(D[np.ix_(p,p)],D)
    return np.einsum('ij,jab->iab',D,native)[:,None,:,:]
def phi(X):
    return act(native,X)
def inertia(H):
    near(H,H.T)
    vals = np.linalg.eigvalsh(H)
    return (int(sum(vals>1.e-11)),int(sum(vals< -1.e-11)))
def run(tag,model,q,full,positive):
    for X in np.eye(9).reshape(9,3,3):
        near(sum(act(A,X) for A in model),phi(X))
    for i,A in enumerate(model):
        X = act(A,I/3)
        for lag in range(1,13):
            for j,B in enumerate(model):
                near(np.trace(act(B,X)),1/16+(5/6)**(lag-1)*(3 if i==j else -1)/96)
            X = phi(X)
    words = {():I/3}
    for n in range(1,7):
        words = {u+(i,):act(A,X) for u,X in words.items() for i,A in enumerate(model)}
        p = {w:np.trace(X).real for w,X in words.items()}
        near(sum(p.values()),1)
        assert min(p.values())>0
        near([p[u]-p[u[::-1]] for u in p],0)
        if full:
            assert min(np.linalg.eigvalsh(np.stack(list(words.values()))).ravel())>1.e-13
        if n==3:
            near(sum(x for w,x in p.items() if len(set(w))==2),q)
            half = words.copy()
        if n==6:
            H = np.array([[p[u+v[::-1]] for v in half] for u in half])
            near(H,[[np.trace(X@Y.T)*3 for Y in half.values()] for X in half.values()])
            pos,neg = inertia(H)
            assert (neg==0)==positive
            if tag=='native':
                orig = src.history_distribution(I/3,list(P),6,k)
                near([p[w]-orig[w] for w in p],0)
            print(tag,"q %.10f"%q,"reflected matrix positive,negative",pos,neg)
    return np.array(list(p.values()))
print("archive SHA-256 matched. Direct 6-position propagation, 4096 words per model")
run('native',phase(1),131/192,False,True)
z = np.exp(2j*np.pi/3)
a = run('omega',phase(z),113/192,True,False)
b = run('conjugate',phase(z.conjugate()),113/192,True,False)
near(a,b)
real = [[I/np.sqrt(8),np.sqrt(k)*n] for n in N]
f = run('real mixture',real,113/192,True,True)
assert np.max(np.abs(a-f))>1.e-6
# An additional numerical stress test outside the scalar-phase family.
# This test is not used in the proof or an exact existence claim.
u = (65+4*np.sqrt(58))/1099
c = -np.sqrt(u)
d = c*(23*u-5)/(38*u-2)
theta = np.arccos((5*u-1)/(4*c))/3
R = np.ones((3,3))/3
Z = np.array([[0,-1,1],[1,0,-1],[-1,1,0]])/np.sqrt(3)
U = np.exp(-1j*np.pi/3)*R+np.exp(1j*np.arccos(d))*(np.cos(theta)*(I-R)+np.sin(theta)*Z)
near(U@U.conj().T,I)
def matrix(s):
    a,b,c = U@s
    return (2*I+np.array([[0,c,b],[c,0,a],[b,a,0]]))/np.sqrt(24)
extra = [[matrix(s)] for s in product([1,-1],repeat=3) if np.prod(s)==1]
assert max(np.linalg.norm(A@A.conj().T-A.conj().T@A) for A, in extra)>0.01
run('nonnormal numerical control',extra,0.5995481347437455,True,False)
print("five direct checks of channel, lag 1 to 12 pairs, reversal and reflected form passed")
