"""Independent feasibility test using the Gram matrix of environment vectors.
All entries of the target Gram matrix are nonzero. Factorization is necessary
by purity, and sufficient since matching Gram matrices give an isometry on
the input span. A Hermitian matrix is PSD iff all principal minors are >= 0.
"""
from itertools import product, combinations
from sympy import I, Matrix
idx=range(4)
labels=list(product((1,I),(I,-I)))
G=Matrix(4,4,lambda i,j: 64+3*labels[i][0].conjugate()*labels[j][0]+5*labels[i][1].conjugate()*labels[j][1])
passed=[]
for f in product(idx,repeat=4):
    E=Matrix(4,4,lambda i,j:(G[i,j]/G[f[i],f[j]]).expand())
    assert E==E.H and all(E[j,j]==1 for j in idx)
    if all(E.extract(t,t).det().expand()>=0 for n in (2,3,4) for t in combinations(idx,n)):
        passed.append((f,E.rank()))
print(passed)
assert len(passed)==6
assert sorted(r for _,r in passed)==[1,1,3,3,3,3]
