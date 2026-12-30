"""Independent high precision check only. The logical proof does not use these values."""
import mpmath as m
from itertools import product

# Solve the seven interior node equations starting from approximate nodes.
m.mp.dps=115
def orbit(i,j):
 return {(sx*x%7,sy*y%7) for sx,sy in product([-1,1],repeat=2) for x,y in ((i,j),(j,i))}
keys=[[(3,3)],[(0,3)],[(2,2)],[(2,3)],[(1,3)],[(0,1)],[(1,1),(0,2)],[(1,2)],[(0,0)]]
S=[set.union(*(orbit(*k) for k in ks)) for ks in keys]
V=list(product(range(7),repeat=2))
assert len(set.union(*S))==sum(map(len,S))==49
K=[[m.fsum(m.cospi(2*m.mpf(u*a+v*b)/7) for a,b in s)/49 for s in S] for u,v in V]
W=K[V.index((3,3))]
def f(*a):
 t=[m.mpf(0),*a,m.mpf(1)]
 return [m.fsum(w*x**j for w,x in zip(W,t)) for j in range(1,8)]
nodes=[0,*m.findroot(f,[.08166,.17446,.27649,.64225,.76834,.88324,.93979],tol=m.mpf('1e-107')),1]
# Verify all four corners by periodic convolution directly in displacement space.
def convolve(x,y):
 return [m.fsum(x[a*7+b]*y[((i-a)%7)*7+(j-b)%7] for a,b in V) for i,j in V]
for eps in (m.mpf(1),m.mpf('0.1')):
 kernel=[m.fsum(w*((1-eps)+eps*x) for w,x in zip(k,nodes)) for k in K]
 assert min(kernel)<0 and abs(m.fsum(kernel)-1)<1e-108
 p=[1]+[0]*48
 for j in range(1,9):
  p=convolve(p,kernel)
  target=eps**8*m.fprod(1-t for t in nodes[:-1])/49 if j==8 else 0
  assert max(abs(p[7*u+v]-target) for u,v in orbit(3,3))<1e-106
 print('epsilon, min shift, eighth coefficient',*[m.nstr(q,14) for q in (eps,min(kernel),target)])
print('Nine multipliers',*[m.nstr(i,11) for i in nodes])
