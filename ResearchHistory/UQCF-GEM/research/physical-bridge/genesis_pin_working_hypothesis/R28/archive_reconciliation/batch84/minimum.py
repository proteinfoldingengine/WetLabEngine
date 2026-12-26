"""Batch 84. Entropy in bits. Deterministic numerical checks, Python 3.10+."""
from math import comb, fsum, log2, isclose
from itertools import product


def h(p):
    return -fsum(x*log2(x) for x in (p,1-p) if x)


def solve(f, lo, hi, increasing=True):
    for _ in range(96):
        x=(lo+hi)/2
        if (f(x)<0)==increasing:
            lo=x
        else:
            hi=x
    return (lo+hi)/2


def cost(n,j):
    return j*(n-j)


def gibbs(n):
    # Build the binomial coefficients by exact recurrence.
    rows=[]
    size=1
    for j in range(n+1):
        rows.append((log2(size),cost(n,j)))
        size=size*(n-j)//(j+1)
    def at(beta):
        logs=[a-beta*c for a,c in rows]
        maximum=max(logs)
        scaled=[2**(x-maximum) for x in logs]
        z=fsum(scaled)
        mean=fsum(w*c for w,(_,c) in zip(scaled,rows))/z
        return maximum+log2(z)+beta*mean,2*mean/(n*(n-1))
    lo,hi=0.,1.
    while at(hi)[0]>2:
        hi*=2
    beta=solve(lambda b:at(b)[0]-2,lo,hi,False) if n>2 else 0.
    entropy,d=at(beta)
    assert abs(entropy-2)<1e-11
    if n<=10:
        data=[(bits,2**(-beta*cost(n,sum(bits)))) for bits in product((0,1),repeat=n)]
        z=fsum(w for _,w in data)
        assert isclose(-fsum((w/z)*log2(w/z) for _,w in data),2)
        assert all(isclose(fsum(w for x,w in data if x[i])/z,.5) for i in range(n))
        assert all(isclose(fsum(w for x,w in data if x[i]!=x[j])/z,d)
                   for i in range(n) for j in range(i))
        assert all(w>0 for _,w in data)
    return beta,d


def check(n):
    beta,d=gibbs(n)
    L=log2(n)
    p=solve(lambda p:h(p)+p*L-1,0.,.5)
    # The one-minority construction uses 2n distinct words for n>=3.
    assert abs(h(p)+p*L-1)<1e-12 and d<=2*p/n+1e-13
    a=1-2.**(1-n)
    q=solve(lambda q:h(a*q)+1-a*q+a*q*(n+log2(a))-2,0.,1.)
    assert d<=q/2+1e-13
    print(n,*(f'{x:.10g}' for x in (beta,d,2*p/n,q/2,d*n*L/2,n*q)))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    assert gibbs(2)==(0.,.5)
    print('n beta d_min one_minority uniform_mixture n_log2n_d_min_over_2 2n_d_mixture')
    for n in (3,4,5,6,7,8,9,10,16,64,256,1024,4096):
        check(n)
    p=solve(lambda x:h(x)+4*x-1,0.,.5)
    assert abs(1+h(p)+4*p-2)<1e-12
    print('fixed source p',f'{p:.12g}')
    for m in range(2,11):
        # Conditional on the m-th block being active all words are uniform.
        a=p*2**(-m)
        words=list(product((0,1),repeat=m))
        mass=[a/2**m+(1-a)/2*(sum(x) in (0,m)) for x in words]
        assert min(mass)>0 and isclose(fsum(mass),1)
        assert isclose(fsum(w for x,w in zip(words,mass) if x[0]!=x[1]),a/2)
        assert -fsum(w*log2(w) for w in mass)<2
    print('fixed-source block tests 2..10 passed')
