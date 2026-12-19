"""Closed-box existence checks for near-boundary examples. Python, mpmath."""
from mpmath import iv,mp
from itertools import combinations
mp.dps=iv.dps=50
R=iv.mpf
cases=[
(3844, 3929, [-1.624681604261438, 1.9520150720992158, -0.05459825272016605, -1.1802328567582125, -1.5700833515412735, 3.132247928857449]),
(4770, 3583, [0.6710863794532598, 1.06239622315616, 2.4779617125590923, -1.5140628994621845, -1.806875333105832, 2.5764591226183446]),
(4770, 4853, [0.002037682961545162, 1.1788298860049409, 1.5750327589287343, -1.9839307381648916, 1.5732999372226777, -3.0242972797031658]),
(3490, 3414, [-1.5711718419514913, 3.0436701981800933, -1.7597541133961165, 1.867874180144172, 0.027773632002404014, -1.177250493127472]),
(3490, 4673, [1.6286722217377463, -2.836516136406204, 1.2374426725669574, 2.2996676871868784, 0.39122954917077735, 1.147001483586508]),
]
def system(z,target):
    f=[];J=[]
    t=[R(0),R(0)]+list(z)
    for (i,j),L in zip(combinations(range(4),2),target):
        x,y=[t[2*j+h]-t[2*i+h] for h in [0,1]]
        f.append(4130+384*iv.cos(x)+640*iv.cos(y)+30*iv.cos(x-y)-L)
        a=-384*iv.sin(x)-30*iv.sin(x-y)
        b=-640*iv.sin(y)+30*iv.sin(x-y)
        J.append([(int(k==j)-int(k==i))*s for k in [1,2,3] for s in (a,b)])
    return iv.matrix(f),iv.matrix(J)
assert len(cases)==5
for l,m,seed in cases:
    a,b=[n for n in [3844,4770,3490] if n!=l]
    target=[l,a,b,b,a,m]
    z=[R(str(x)) for x in seed]
    f,J=system(z,target)
    A=iv.matrix((mp.matrix([[mp.mpf(v.mid) for v in row] for row in J.tolist()])**-1).tolist())
    r=R('1e-9')
    _,H=system([x+R([-1,1])*r for x in z],target)
    E=iv.eye(6)-A*H
    bound=max(abs(t).b for t in A*f)/r+max(sum(abs(E[i,j]) for j in range(6)).b for i in range(6))
    assert bound<1
    print(l,m,float(bound.b))
# Exact case 3136, phase pairs (1,1),(1,-1),(i,1),(-i,-1)
P=[(1,1),(1,-1),(1j,1),(-1j,-1)]
def link(a,b):
    z=64+3*a[0].conjugate()*b[0]+5*a[1].conjugate()*b[1]
    return z.real**2+z.imag**2
assert [link(a,b) for a,b in combinations(P,2)]==[3844,4770,3490,3490,4770,3136]
