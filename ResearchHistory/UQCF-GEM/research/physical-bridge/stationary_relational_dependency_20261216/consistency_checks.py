"""Finite checks for CONSISTENCY.md. Numerical tests support, but do not prove, strict inequalities."""
import os
for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "1"
from itertools import combinations, product
from math import sqrt
from functools import lru_cache
import numpy as np

seed, tol = 16122703, 1e-10
rng = np.random.default_rng(seed)
I = np.eye(2)
X = np.array([[0.,1],[1,0.]])
Y = np.array([[0.,-1j],[1j,0.]])
Z = np.diag([1.,-1.])
sigma = [X,Y,Z]
basis = np.array([np.kron(i,j) for i in sigma for j in sigma])
errors = []
a, b = 8/67, 59/67
u = a*b
weights = np.arange(1.,34)**2/12529


def need(label, ok):
    if not ok:
        raise AssertionError(label)


def check(label, x, y=0.):
    e = np.max(abs(np.asarray(x)-y))
    need((label, e), np.isfinite(e) and e < tol)
    errors.append(e)


def diag(p):
    return np.diag([1-p, p])


def outer(v):
    return np.outer(v, np.conj(v))


def tensor(*args):
    out = np.eye(1)
    for m in args:
        out = np.kron(out, m)
    return out


def keep(r, inds):
    n = r.shape[0].bit_length()-1
    idx = list(inds)+[i for i in range(n) if i not in inds]
    x = r.reshape([2]*2*n).transpose(idx+[i+n for i in idx])
    d = 2**len(inds)
    m = 2**(n-len(inds))
    return np.trace(x.reshape(d,m,d,m), axis1=1, axis2=3)


def H(r):
    p = np.linalg.eigvalsh(r)
    need("positive", p[0] > -tol)
    p = p[p > 1e-14]
    return -p @ np.log2(p)


def cmi(r, i, j, cond):
    K = list(cond)
    return H(keep(r,[i]+K))+H(keep(r,[j]+K))-H(keep(r,K))-H(keep(r,[i,j]+K))


def embed(w):
    n = len(w)
    m = np.zeros((2**n, 2))
    m[0, 0] = 1.
    for i,val in enumerate(w):
        m[2**(n-i-1),1] = sqrt(val/sum(w))
    return m


def red(r, g,k):
    def factors(x):
        return np.diag([1.,sqrt(x)]), np.array([[0.,sqrt(max(0,1-x))],[0.,0.]])
    out = np.zeros((4,4),complex)
    for A,B in product(factors(g),factors(k)):
        M = np.kron(A,B)
        out += M @ r @ M.T
    return out


def states(A,B):
    t = A*B
    pi = tensor(diag(A),diag(B))
    yield "product",pi
    yield "diagonal",pi+min(A*A,B*B)/3*tensor(Z,Z)
    yield "coherent",pi+t/4*(tensor(X,X)+tensor(Y,Y))
    yield "pure",outer([0,sqrt(B),1j*sqrt(A),0])
    inv = np.diag(np.diag(pi)**(-.5))
    for j in range(8):
        m = np.einsum("i,ijk->jk", rng.normal(size=9), basis)
        r = pi-.65*m/np.linalg.eigvalsh(inv @ m @ inv)[0]
        yield "complex"+str(j),r


def small():
    w = np.arange(1.,6)**2/55
    A,B = sum(w[:2]), sum(w[2:])
    V = np.kron(embed(w[:2]),embed(w[2:]))
    num = 0
    for tag,r in states(A,B):
        full = V @ r @ V.T.conj()
        ent = {}
        for mask in range(32):
            sites = [i for i in range(5) if (1<<i)&mask]
            g = sum(w[i] for i in sites if i<2)/A
            k = sum(w[i] for i in sites if i>=2)/B
            ent[mask] = H(keep(full,sites))
            check("direct entropy", ent[mask],H(red(r,g,k)))
        for i,j in combinations(range(5),2):
            m,n = 1<<i,1<<j
            for K in range(32):
                if K&(m|n):
                    continue
                value = ent[m|K]+ent[n|K]-ent[K]-ent[m|n|K]
                if i<2<=j and tag=="product":
                    check("independent",value)
                else:
                    need((tag,i,j,K,value),value>1e-12)
                num += 1
    print("Direct five-site states 12, conditional comparisons", num)


def large():
    def pair_at(r, i, j):
        return red(r,i*i/1496,j*j/11033)
    q = 2113/12529
    v0,v1 = a*(q-a)/((1-q)*(b-a)), a*(b-q)/(q*(b-a))
    r0,r1 = b-q*a/2,b+(1-q)*a/2
    A0,A1 = outer([sqrt(1-v0),-sqrt(v0)]), outer([sqrt(1-v1),sqrt(v1)])
    rho = (1-q)*tensor(A0,diag(r0))+q*tensor(A1,diag(r1))
    check("single left",keep(rho,[0]),diag(a))
    check("single right",keep(rho,[1]),diag(b))
    f = 1-q/b
    M = np.kron(I,embed([b-q,q]))
    old = M @ rho @ M.T
    alt = (1-q)*tensor(A0,diag(f*r0),diag(0))+q*tensor(A1,diag(f*r1),diag(1))
    check("same rest",keep(old,[0,1]),keep(alt,[0,1]))
    check("same K",keep(old,[2]),keep(alt,[2]))
    for r in old,alt:
        need("rank",np.linalg.matrix_rank(r,tol=1e-12)==4)
    original = cmi(old,0,1,[2])
    alternative = cmi(alt,0,1,[2])
    need("strict original",original>1e-8)
    check("screened",alternative)
    print(f"Matched rank-four comparison, I(L:R'|K) bits {original:.12f} vs {abs(alternative):.12f}")
    # Compare all 240 individual pairs on the first 31 sites, still conditioning on K.
    def reduced_three(r, g, k):
        def factors(t):
            return np.diag([1.,sqrt(t)]), np.array([[0.,sqrt(1-t)],[0.,0.]])
        out = np.zeros((8,8))
        for A,B in product(factors(g),factors(k)):
            N = tensor(A,B,I)
            out += N @ r @ N.T
        return out
    values = []
    for i in range(1,17):
        for j in range(17,32):
            A,B = [reduced_three(r,i*i/1496,j*j/(11033-2113)) for r in (old, alt)]
            check("identical endpoints", keep(A,[0,1]),keep(B,[0,1]))
            check("screened site pair", cmi(B,0,1,[2]))
            values.append(cmi(A,0,1,[2]))
    need("all old terms positive",min(values)>0)
    print(f"Matched endpoint pairs {len(values)}, least original term {min(values):.5g} bits")
    cases = list(states(a,b))[:4]+[("matched",rho)]
    for tag,z in (("parent",.05),("purities",.085)):
        m = np.diag([.119,b-.119,a-.119,.119])
        m[0,3]=m[3,0]=z
        cases.append((tag,m))
    for tag,r in cases:
        @lru_cache(maxsize=None)
        def h(G,K):
            return H(red(r,G/1496,K/11033))
        group = h(1496,0)+h(0,11033)-h(1496,11033)
        least = float("inf")
        for trial in range(5):
            left = np.arange(1,17)**2
            right = np.arange(17,34)**2
            if trial:
                rng.shuffle(left)
                rng.shuffle(right)
            total = 0.
            L = 0
            for i in left:
                R = 0
                for j in right:
                    val = h(L+i,R)+h(L,R+j)-h(L,R)-h(L+i,R+j)
                    if tag=="product":
                        check("product term",val)
                    else:
                        need((tag,val),val>0)
                    least=min(least,val)
                    total += val
                    R += j
                L += i
            check("chain", total,group)
        if tag=="coherent":
            check("product populations",np.diag(r),np.diag(tensor(diag(a),diag(b))))
        if tag=="purities":
            for i,j,p in [(10,17,.9398801286936495),(16,18,.9118033610443026)]:
                pair = pair_at(r,i,j)
                check("pair purity",np.trace(pair @ pair),p)
            for i in range(1,17):
                if i in (10,16):
                    continue
                sub = red(r,i*i/1496,1-613/11033)
                pt = sub.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
                need("minimal entangled subset",np.linalg.eigvalsh(pt)[0]<0)
        print(f"{tag:10s} I(L:R) bits {group:.10f}, least sampled term {max(0,least):.4g}")
    print("33-site reductions, 7 states x 5 orders x 272 terms")


if __name__=="__main__":
    print(f"seed={seed} tolerance={tol:g}")
    small()
    large()
    print(f"Maximum absolute identity residual {max(errors):.3g}")
    print("PASS")
