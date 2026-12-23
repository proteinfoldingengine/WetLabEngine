from sympy import Matrix, eye, ones
def green(n,edges):
    L=eye(n)*0
    for i,j in edges:
        v=eye(n)[:,i]-eye(n)[:,j]
        L+=v*v.T
    J=ones(n)/n
    return (L+J).inv()-J
edges=[(0,1),(0,2),(1,3),(1,4)]
S=eye(5)[:3,:]
P=Matrix([[1,0,0,0,0],[0,1,0,1,1],[0,0,1,0,0]])
G=green(5,edges)
H=green(3,edges[:2])
C=eye(3)-ones(3)/3
F=eye(5)-ones(5)/5
v=Matrix([0,0,0,1,-1])
assert C*S*G==H*P*F and H*P*ones(5,1)!=ones(3,1)*0
assert P*v==C*S*G*v and P*v==ones(3,1)*0 and G*v==v
assert C*S*green(5,edges+[(3,2)])!=H*P*F
print("Exact retained response. Raw constant fails. Interior contrast lost. Cross-edge breaks identity.")

from itertools import product,combinations
for total in range(7):
    for leaves in product(range(total+1),repeat=3):
        for size in (2,3):
            for subset in combinations(leaves,size):
                candidates=[x for x in product(range(total+1),repeat=size+1)
                            if sum(x)==total and x[1:]==subset]
                expected=(total-sum(subset),*subset)
                assert candidates==([expected] if expected[0]>=0 else [])
assert 2-2*1==0 and 2-3*1==-1
print("All two- and three-leaf star completions for integer totals 0 through 6 agree.")
