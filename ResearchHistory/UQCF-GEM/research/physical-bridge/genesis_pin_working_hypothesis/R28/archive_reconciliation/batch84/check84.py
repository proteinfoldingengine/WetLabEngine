"""Uniform-mixture comparison. Numerical checks, Python 3, assertions enabled."""
from math import log2,comb,isclose
def h(x):
    return -sum(t*log2(t) for t in (x,1-x) if t)
print("n q H disagreement 2n*disagreement")
for n in (3,4,8,16,64,256,1024,4096):
    a=1-2.**(1-n)
    def entropy(q):
        p=a*q
        return h(p)+1-p+p*(n+log2(a))
    lo,hi=0.,1.
    for _ in range(80):
        q=(lo+hi)/2
        if entropy(q)<2: lo=q
        else: hi=q
    assert abs(entropy(q)-2)<1e-12 and q*(n-1)<=1 and 1-1e-12<=q*(n-1)+h(q)
    if n<=16:
        P=[q/2**n+(1-q)/2*(i in (0,2**n-1)) for i in range(2**n)]
        assert isclose(-sum(x*log2(x) for x in P),2)
        assert isclose(sum(x for i,x in enumerate(P) if i%4 in (1,2)),q/2)
    print(n, *(f'{x:.10g}' for x in (q,entropy(q),q/2,n*q)))
    for j in range(1,n//2+1):
        assert log2(comb(n,j))+1e-9>= (4*j if 16*j<=n else 4*j*(n-j)/n-log2(n+1))
