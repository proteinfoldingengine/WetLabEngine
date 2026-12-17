"""PREFERENCES.md. Python 3 + NumPy. Integer certificate after floating proposal."""
from itertools import combinations
from fractions import Fraction
import numpy as np

def require(test, label):
    if not test:
        raise AssertionError(label)


def inertia(H):
    # Exact symmetric elimination using fraction-free leading minors.
    A = H.astype(object)
    prev, pos, neg = 1, 0, 0
    while len(A):
        pivot = A[0,0]
        if pivot == 0:
            nz = [j for j in range(len(A)) if A[j,j]]
            require(nz, 'no diagonal pivot')
            order = list(range(len(A)))
            order[0], order[nz[0]] = nz[0], 0
            A = A[np.ix_(order,order)]
            pivot = A[0,0]
        pos += int(pivot*prev > 0)
        neg += int(pivot*prev < 0)
        rest = pivot*A[1:,1:]-np.outer(A[1:,0],A[0,1:])
        require(np.all(rest % prev == 0), 'integer division')
        A = rest//prev
        prev = pivot
    return pos, neg


def swap_dot(i,j):
    idx = np.arange(64)
    bit = ((idx>>i)^(idx>>j)) & 1
    I = np.eye(64,dtype=int)
    return 2*I[idx^(bit*((1<<i)+(1<<j)))]-I


def six():
    edges = list(combinations(range(6),2))
    G = {e:swap_dot(*e) for e in edges}
    terms = [(1,'012435'),(1,'021435'),(2,'021534'),
             (1,'031245'),(2,'041325'),(2,'041523')]
    H = np.zeros((64,64),dtype=int)
    for coeff, digits in terms:
        a,b,c,d,e,f = map(int,digits)
        H += coeff*G[a,b]@G[c,d]@G[e,f]
    require(np.array_equal(H,H.T) and H.trace()==0,'Hermitian, traceless')
    for site in range(6):
        i = 5-site
        require(not H.reshape([2]*12).trace(axis1=i,axis2=i+6).any(),'proper trace')
    for shift in [-3,0,3]:
        require(inertia(H+shift*np.eye(64,dtype=int))==(31,33),'inertia')
    print('Six zero one-site partial traces, inertia (31,33) at shifts -3,0,3: PASS')
    vals,V = np.linalg.eigh(H)
    raw = (V*np.abs(vals))@V.T
    scale = 10**8
    B = np.rint(scale*(raw+raw.T)/2).astype(np.int64).astype(object)
    require(inertia(B)==(64,0),'positive proposal')
    E = B@B-scale**2*(H@H).astype(object)
    require(sum(z*z for z in E.flat)*10**6 < scale**4,'squared matrix error')
    scores = [int((B*G[e]).sum()) for e in edges]
    require(min(abs(s) for s in scores)>scale,'nonzero scores')
    require(min(abs(abs(u)-abs(v)) for u,v in combinations(scores,2))>2*scale,
            'absolute scores separated')
    print('Exact certificate: positive proposal, square residual < 0.001 in Frobenius norm')
    print('15 nonzero pair scores with distinct absolute values, unnormalized gap > 1.98: PASS')
    print('Pair scores in lexicographic order, rounded:',
          ' '.join(f'{(raw*G[e]).sum()/raw.trace():.6f}' for e in edges))
    A,C = [(raw+s*H)/raw.trace() for s in [1,-1]]
    require(np.linalg.norm(A@C)<1e-12,'orthogonal')
    require(abs(np.abs(np.linalg.eigvalsh(A-C)).sum()/2-1)<1e-12,'distance')
    for R in (A,C):
        for site in range(6):
            m=5-site
            order=[m]+[x for x in range(6) if x!=m]
            F=R.reshape([2]*12).transpose(order+[6+j for j in order])
            require(np.linalg.norm(F.reshape(2,32,2,32).trace(axis1=1,axis2=3)-np.eye(2)/2)
                    <1e-12,'unbiased site')
    print('Numerical orthogonality, distance one and 12 maximally mixed singles: PASS')


def tree():
    edges=set()
    center=0
    k=0
    for length in [1,2,29]:
        last=center
        for _ in range(length):
            k+=1
            edges.add((last,k))
            last=k
    colors=[0]*33
    for _ in range(33):
        keys=[(colors[i],tuple(sorted(colors[v if i==u else u]
                    for u,v in edges if i in (u,v)))) for i in range(33)]
        colors=[sorted(set(keys)).index(key) for key in keys]
    require(len(set(colors))==33 and len(edges)==32,'unique vertex roles')
    print('33-site equal-weight tree, 33 distinct roles: PASS')


def bounds():
    for m in [16,17]:
        n = [Fraction(1,m)]*m
        require(sum(abs(1-2*p) for p in n)==m-2,'sharp mean')
    H=np.zeros((8,8))
    for i in range(8):
        for a,b in [(0,1),(1,2)]:
            if ((i>>a)^(i>>b))&1:
                H[i,i^(1<<a)^(1<<b)]=1
    require(np.array_equal(H@H@H,2*H),'three-site path polynomial')
    p=np.zeros(8)
    p[[1,2,4]]=[.5,1/np.sqrt(2),.5]
    q=p[::-1]
    R=(np.outer(p,p)+np.outer(q,q))/2
    for i in range(3):
        require(abs(sum(R[j,j] for j in range(8) if j&(1<<i))-.5)<1e-12,'half weights')
    for i in (0,1):
        require(abs(sum(R[j,j^(3<<i)] for j in range(8)
                        if (j>>i)&3 in (1,2))-1/np.sqrt(2))<1e-12,'attainment')
    print('Exact group bounds 14/16 and 15/17, path polynomial and threshold example: PASS')


if __name__=='__main__':
    tree()
    six()
    bounds()
    print('PASS')
