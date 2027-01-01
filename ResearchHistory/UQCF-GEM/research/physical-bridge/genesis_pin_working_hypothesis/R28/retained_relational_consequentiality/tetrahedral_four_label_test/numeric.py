"""Independent amplitude-product calculation against the original source."""
from hashlib import sha1
from itertools import product
from pathlib import Path
from types import ModuleType
import sys
import numpy as np

raw=Path(sys.argv[1]).read_bytes()
assert sha1(b'blob %d\0' % len(raw)+raw).hexdigest()=='44dfe458bfb620ca219c2351f4d4c5fc1d133613'
old=ModuleType('history_algebra')
exec(compile(raw,'history_algebra.py','exec'),old.__dict__)
P=old.tetrahedral_projectors()
k=old.tetrahedral_weight()
rho=np.eye(3)/3
native=np.array(P)*np.sqrt(k)
basis=np.eye(4)
tol=1.e-11


def eq(a,b):
    assert np.max(np.abs(a-b))<tol


def mass(ops,state):
    return np.trace(ops@state@ops.conj().transpose(0,2,1),axis1=1,axis2=2).real


def matrices(W):
    eq(W@W.conj().T,basis)
    ops=np.einsum('ij,jkl->ikl',W,native)
    # Compare linear maps, including off-diagonal matrix units.
    eq(sum(np.kron(a.conj(),a) for a in ops),sum(np.kron(a.conj(),a) for a in native))
    assert np.min(np.linalg.svd(ops,compute_uv=False))>1.e-6
    return ops


def rows(pair):
    # Work in the order 0, (1+2)/sqrt(2), (1-2)/sqrt(2), 3.
    u=np.eye(4,dtype=complex)
    u[1:3,1:3]=np.array([[1,1],[1,-1]])/np.sqrt(2)
    if pair:
        first=np.eye(4)
        first[:2,:2]=np.array([[7,174*np.sqrt(2)],[174*np.sqrt(2),-7]])/np.sqrt(60601)
        second=np.eye(4,dtype=complex)
        second[np.ix_([0,3],[0,3])]=np.array([[14*np.sqrt(60601),2091],
                                             [2091,-14*np.sqrt(60601)]])/np.sqrt(16250077)
        second[2,2]=np.exp(1j*np.arccos(np.sqrt(60601)/341))
        return u@second@first@u
    e0,e1,e2,e3=basis
    v=e1-e2
    b=np.array([6,3,3,4])/np.sqrt(35)
    l=np.array([1,-1,-1,0])/np.sqrt(3)
    r=np.array([4,2,2,-9])/np.sqrt(105)
    transform=np.vstack([(v+b)/2,l,(v-b)/2,r])
    return (np.kron(np.eye(2),[[1,1],[1,-1]])/np.sqrt(2))@transform


root=np.exp(2j*np.pi/3)
dual=matrices(basis+(root-1)*np.ones((4,4))/4)
matched=matrices(rows(True))
optimal=matrices(rows(False))
priors=[old.branch_state(rho,P,w,k) for w in [(1,0),(2,0)]]
for x in priors:
    eq(mass(matched,x),mass(native,x))
    eq(mass(dual,x),0.5-mass(native,x))
gap=priors[0]-priors[1]
eig=np.linalg.eigvalsh(np.array([[np.trace(m@gap@n.conj().T) for n in native] for m in native]))
eq(np.sum(abs(mass(optimal,gap))),sum(abs(eig)))
assert np.min(abs(mass(optimal,gap)))>.1
print('pinned source, all channel equalities and both source readouts passed')
print('one-read best accuracy %.8f' % (.5+.25*sum(abs(eig))))

words=[w for n in range(5) for w in product(range(4),repeat=n)]
p={w:old.branch_probability(rho,P,w,k) for w in words}
assert len(p)==341 and min(p.values())>0
short=words[:21]
h=np.array([[3*p[u+v[::-1]] for v in short] for u in short])
assert np.linalg.matrix_rank(h,tol)==6
assert np.linalg.eigvalsh(h)[0]>-tol
for i in range(4):
    eq(h[short.index((i,i))],k*h[short.index((i,))])
    eq(sum(h[short.index((i,j))] for j in range(4)),5*h[short.index((i,))]/6+h[0]/24)
print('341 native words, rank 6, eight linear relations confirmed')
for name,ops in [('pair-table',dual),('two-source',matched),('maximum',optimal)]:
    state={():rho}
    for w in words[1:]:
        a=ops[w[-1]]
        state[w]=a@state[w[:-1]]@a.conj().T
        assert np.linalg.eigvalsh(state[w])[0]>0
        if name=='pair-table' and len(w)<=2:
            eq(state[w].trace(),p[w])
    if name=='pair-table':
        for i in range(4):
            eq(state[i,i,i].trace()-p[i,i,i],1/128)
    print(name,'340 nonempty words positive definite through depth 4')
print('tolerance 1e-11 for numerical equalities')

# Additional length-five test using the original library, independently of fifth.py.
p5={w:old.branch_probability(rho,P,w,k) for n in range(6) for w in product(range(4),repeat=n)}
assert len(p5)==1365
for middle,r in [((),6)]+[((i,),3) for i in range(4)]:
    h5=np.array([[p5[u+middle+v] for u in short] for v in short])
    assert np.linalg.matrix_rank(h5,tol)==r
print('original-source length-five ranks passed')
