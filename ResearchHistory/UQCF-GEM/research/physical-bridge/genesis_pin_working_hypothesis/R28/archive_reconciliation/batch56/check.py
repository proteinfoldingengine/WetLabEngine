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
