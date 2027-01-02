"""Exact polynomial enumeration of anonymous repetitions. No floating arithmetic."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
import numpy as np
L=range(4)
S=[v for v in product([1,-1],repeat=3) if np.prod(v)==1]
I=np.eye(3,dtype=object)
B=[I]+[np.roll(np.roll(np.array([[0,0,0],[0,0,1],[0,1,0]],dtype=object),j,0),j,1) for j in range(3)]
H=np.array([[16,5,5,5],[5,4,2,2],[5,2,4,2],[5,2,2,4]],dtype=object)
D=np.diag([0,1,-1,0]).astype(object)
E=np.zeros((4,4),dtype=object)
E[1,2]=1
E[2,1]=-1
def sup(A):
    return sum(A[j,k]*np.kron(B[j],B[k]) for j,k in product(L,repeat=2))
ops=[]
for s in S:
    J=np.diag([1,*s]).astype(object)
    ops.append((sup(J@H@J),s[2]*sup(D),s[2]*sup(E)))
def step(i,x,y):
    A,F,G=ops[i]
    m=np.zeros((len(x)+1,9),dtype=object)
    n=m.copy()
    m[:-1]=x@A.T
    n[:-1]=y@A.T
    m[1:]+=x@F.T-y@G.T
    n[1:]+=y@F.T+x@G.T
    return m,n
def group(w):
    return tuple(w.index(j) for j in w)
nodes={(): (I.reshape(1,9),np.zeros((1,9),dtype=object))}
for depth in range(1,6):
    nodes={w+(i,):step(i,x,y) for w,(x,y) in nodes.items() for i in L}
    p=defaultdict(lambda:np.zeros(depth+1,dtype=object))
    den=3*96**depth
    for w,(x,y) in nodes.items():
        assert not y[:,::4].sum(axis=1).any()
        a=x[:,::4].sum(axis=1)
        p[group(w)]+=a
        if w==(0,0,1):
            assert [Fraction(q,den) for q in a]==[Fraction(79,4608),Fraction(5,18432),0,0]
    assert list(sum(p.values()))==[den]+[0]*depth
    changes={w:[Fraction(q,den) for q in v] for w,v in p.items() if v[1:].any()}
    assert len(p)==[1,2,5,15,51][depth-1]
    assert len(changes)==(51 if depth==5 else 0)
    print("Consecutive positions",depth,"patterns",len(p),"varying",len(changes))
assert all(not any(a[j] for j in [1,3,4,5]) for a in changes.values())
key=(0,1,2,1,0)
assert changes[key][:3]==[Fraction(2897,221184),0,Fraction(95,21233664)]
assert max(abs(a[2]) for a in changes.values())==changes[key][2]
tv=sum(abs(a[2]) for a in changes.values())/2
assert tv==Fraction(211,5308416)
print("ABCBA with A,B,C distinct: 2897/221184 + (95/21233664)t^2. Total variation from zero:",tv,"times t^2")
