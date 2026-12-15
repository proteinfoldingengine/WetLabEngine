"""Exact Taylor coefficients in a six-qutrit model using integer sparse matrices."""
from itertools import combinations,product
from math import factorial
from fractions import Fraction as F
import numpy as np
from scipy.sparse import csr_matrix
if not __debug__:raise RuntimeError('Enable assertions')
n=3**6
labels=np.arange(n).reshape([3]*6)
def swap(i,j):
    return csr_matrix((np.ones(n,dtype=np.int64),(np.arange(n),labels.swapaxes(i,j).ravel())),shape=(n,n))
def cross(t):
    a,b,c=t
    return np.outer(np.eye(27,dtype=np.int64)[9*b+3*c+a],np.eye(27,dtype=np.int64)[9*c+3*a+b])
r=(0,1,2); t=(1,0,2)
x=cross(r)-cross(t)
# Y+ minus Y- = (x+x.T)/3 and fresh mixed registers supply another 1/27.
initial=csr_matrix(np.kron(x+x.T,np.eye(27,dtype=np.int64)))
for coupling in [0,1,2]:
    H=sum(swap(i,j) for i,j in combinations(range(3),2))+coupling*sum(swap(i,i+3) for i in range(3))
    A=initial
    for m in range(1,5):
        A=H@A-A@H
        diag=A.diagonal().reshape([3]*6)
        values=[F(int(diag.take(0,axis=i).sum())*(-1)**(m//2),81*factorial(m)) for i in range(6)]
        if coupling==1:print(m,*values)
        if m<4:assert not any(values[3:])
        if m==4:print('coupling',coupling,'receiver order 4',*values[3:])
        if m==2:assert values[:3]==[1,-1,0]
        if m==4:
            v=F(5*coupling**2,18)
            assert values[3:]==[v,-v,0]
print('PASS')
