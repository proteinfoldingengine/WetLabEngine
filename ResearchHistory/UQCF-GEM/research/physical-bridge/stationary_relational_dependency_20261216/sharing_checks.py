"""SHARING.md. NumPy only. All information quantities in bits."""
import numpy as np
from itertools import product

TOL = 2e-10
I = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])
kron = np.kron


def require(test, msg):
    if not test:
        raise AssertionError(msg)


def matrix(H, f):
    w, V = np.linalg.eigh(H)
    return (V*f(w)) @ V.conj().T


def entropy(H):
    w = np.linalg.eigvalsh(H)
    require(w.min() >= -TOL and abs(w.sum()-1) < TOL, 'density')
    w = w[w>1e-14]
    return -w @ np.log2(w)


def reduce(H, dims, keep):
    rest = [i for i in range(3) if i not in keep]
    perm = list(keep)+rest
    d = int(np.prod([dims[i] for i in keep]))
    T = H.reshape((*dims, *dims)).transpose(perm+[i+3 for i in perm])
    return T.reshape(d, len(H)//d, d, len(H)//d).trace(axis1=1, axis2=3)


def test(H, b=2):
    dims = (2,b,2)
    A,B,C,AB,BC,AC = [reduce(H, dims, k) for k in ((0,), (1,), (2,), (0,1), (1,2), (0,2))]
    mutual = entropy(A)+entropy(C)-entropy(AC)
    cond = entropy(AB)+entropy(BC)-entropy(B)-entropy(H)
    def logpart(M):
        return matrix(M, lambda x: np.log(np.where(x>1e-12, x, 1.)))
    def kernel(M):
        return matrix(M, lambda x: (x < 1e-12).astype(float))
    E = kron(kernel(AB), I)+kron(I,kernel(BC))
    w, U = np.linalg.eigh(E)
    U = U[:, w<1e-10]
    K = kron(logpart(AB),I)+kron(I,logpart(BC))-kron(kron(I, logpart(B)),I)
    G = U @ matrix(U.conj().T@K@U, np.exp) @ U.conj().T
    mass = np.trace(G).real
    require(0 < mass <= 1+TOL, 'G trace')
    delta = np.linalg.eigvalsh(reduce(G/mass,dims,(0,2))-kron(A,C))
    bound = -np.log2(mass)+np.sum(abs(delta))**2/(4*np.log(2))
    require(-TOL < bound <= mutual+cond+TOL, 'lower bound')
    require(abs(cond+entropy(H)+np.trace(H@logpart(G)).real/np.log(2))<TOL,'log identity')
    return np.array([mutual,cond,bound])


def classical(u,v,w):
    return np.diag([(1+u*a*b+v*b*c+w*a*c)/8 for a,b,c in product([1,-1], repeat=3)])


def main():
    print('I(A:C), I(A:C|B), lower bound in bits')
    u,v = .4,.3
    for name,w in [('independent outer',0.), ('conditionally independent',u*v)]:
        out = test(classical(u,v,w))
        require(out[2]>0 and abs(out[int(w!=0)])<TOL,'classical')
        print(name, np.round(out,10))
    for t in np.linspace(-.29,.89,119):
        out = test(classical(u,v,t))
        require(abs(out[2]-(u*v)**2/(4*np.log(2)))<TOL, 'same fixed marginals')
    print('119 classical completions: PASS')
    H = (np.eye(8)+u*kron(kron(Z,X),I)+v*kron(kron(I,Z),Z))/8
    out = test(H)
    require(abs(out[0])<TOL and out[2]>0,'quantum')
    print('noncommuting middle',np.round(out,10))
    trit = np.diag([(1+.4*a*x)*(1+.25*c*y)/12 for a in [1,-1]
                   for x,y in [(-1,1),(0,-2),(1,1)] for c in [1,-1]])
    require(np.max(abs(test(trit,3)))<TOL, 'trit')
    print('three-valued middle: both zero, PASS')
    copy = np.diag([.5,0,0,0,0,0,0,.5])
    require(test(copy)[2]>0,'support')
    rng = np.random.default_rng(2026121714)
    for i in range(120):
        b = 2+i%3
        shape = (4*b, 4*b if i%2 else b-1)
        M = rng.normal(size=shape)+1j*rng.normal(size=shape)
        H = M@M.conj().T
        test(H/H.trace(), b)
    print('120 complex states, including 60 low-rank states: PASS')
    a = 8/67
    P = np.diag([a*(1-a),(1-a)**2,a*a,a*(1-a)])
    for eps in [0.,1e-3,1e-4,1e-5]:
        R = P+eps*np.diag([1.,-1.,-1.,1.])
        info = entropy(P)-entropy(R)
        require(0 <= info <= eps**2/(np.log(2)*a*a*(1-a)**2)+TOL,'weak limit')
        print(f'33-site logical groups eps={eps:g}, I={info:.10g}')
    print('PASS')


if __name__ == '__main__':
    main()
