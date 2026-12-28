from itertools import product
import sympy as s
b=list(product(range(2),repeat=4))
v=s.zeros(16,1)
for k in [(0,0,0,0),(0,1,1,0)]:
    v[b.index(k)]=s.Rational(1,2)
for k,sgn in [((1,0,0,0),1),((1,0,1,1),1),((1,1,0,1),-1),((1,1,1,0),1)]:
    v[b.index(k)]=sgn*s.sqrt(2)/4
rho=v*v.H
def red(keep):
    rest=[i for i in range(4) if i not in keep]
    rows=list(product(range(2),repeat=len(keep)))
    cols=list(product(range(2),repeat=len(rest)))
    def entry(r,c):
        d=dict(zip(keep,r)); d.update(zip(rest,c))
        return v[b.index(tuple(d[i] for i in range(4)))]
    m=s.Matrix([[entry(r,c) for c in cols] for r in rows])
    return (m*m.H).applyfunc(s.simplify)
assert rho.trace()==1 and rho*rho==rho
w=red([0])
assert w==s.Matrix([[s.Rational(1,2),s.sqrt(2)/4],[s.sqrt(2)/4,s.Rational(1,2)]])
for j in (1,2):
    assert red([j])==s.eye(2)/2
    assert red([0,j])==s.kronecker_product(w,s.eye(2)/2)
assert red([0,3])!=s.kronecker_product(w,red([3]))
r=red([0,1,2])
assert [4*r[2*x:2*x+2,2*x:2*x+2] for x in (0,1)]==[s.diag(1,0),s.diag(0,1)]
assert [4*r[4+2*x:6+2*x,4+2*x:6+2*x] for x in (0,1)]==[s.eye(2)/2,s.eye(2)/2]
print("dim E=2 coherent W: exact D0=1, D1=0; full WX and WA products")
print("W coherence sqrt(2)/4; WE nonproduct")
