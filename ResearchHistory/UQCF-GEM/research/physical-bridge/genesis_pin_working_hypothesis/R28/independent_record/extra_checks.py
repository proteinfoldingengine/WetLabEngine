"""Supplementary numerical regression checks. Run with numpy and assertions."""
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")

rng = np.random.default_rng(584)
def isometry(d,m):
    z = rng.normal(size=(d,m))+1j*rng.normal(size=(d,m))
    return np.linalg.qr(z)[0]


def op(x,y):
    return np.outer(x,y.conj())


def D(T):
    return np.abs(np.linalg.eigvalsh(T)).sum()/2


def sides(T,a,b):
    T = T.reshape(a,b,a,b)
    return np.array([D(T.trace(axis1=1,axis2=3)),D(T.trace(axis1=0,axis2=2))])


count = forced = cases = 0
for m in range(3,7):
    n = m-1
    h = np.sqrt(2*(n-1))
    K = 1+h*h
    for a,b in ((m,2),(2,m),(m,m)):
        for _ in range(40):
            basis = isometry(a*b,m)
            u = basis@(np.ones((m,m))-np.eye(m))/np.sqrt(n)
            for i in range(m):
                t = basis[:,i]
                x = u[:,i]
                X = op(x,t)+op(t,x)
                Y = 1j*(op(t,x)-op(x,t))
                Z = op(x,x)-op(t,t)
                ds = np.array([sides(T,a,b) for T in (X,Y,Z)])
                for k in (0,1,2):
                    rem = ds.sum(axis=0)-ds[k]
                    assert min(ds[k]+rem[::-1]) >= 1-1e-10
                    cases += 2
                for j in range(i):
                    r = u[:,j]
                    s = basis[:,j]
                    d = sides(op(x,x)-op(r,r),a,b)
                    z = n*d
                    assert max(z)<=np.sqrt(K)+1e-10
                    lower = h/np.sqrt(n)*np.maximum(0,(h*z-np.sqrt(np.maximum(0,K-z*z)))/K)
                    both = ds[0]+sides(op(r,s)+op(s,r),a,b)
                    assert min(both-lower)>=-1e-10
                    forced += int(np.count_nonzero(lower>1e-9))
                    count += 2
print("Pair restrictions",count,"positive lower bounds",forced)
print("Complementary inequalities",cases)
