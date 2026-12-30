from sympy import Matrix, I, Rational as Q, eye, zeros, simplify
from itertools import permutations
def gram(cols):
 V=Matrix.hstack(*[Matrix(x) for x in cols]);return V.H*V
def weights(G):
 return Matrix(G.rows,G.cols,lambda i,j:simplify(G[i,j]*G[j,i]/(G[i,i]*G[j,j])))
def tri(G,i,j):return simplify(G[0,i]*G[i,j]*G[j,0]/(G[0,0]*G[i,i]*G[j,j]))
def autom(W):return [p for p in permutations(range(5)) if W.extract(p,p)==W]
p=(0,1,2,4,3); ident=tuple(range(5))
G=gram([(1,0,0),(2,1,0),(1,0,1),(1,I,I),(1,-I,I)])
assert G.rank()==3 and autom(weights(G))==[ident,p]
assert [tri(G,i,j) for i,j in [(1,3),(1,4),(2,3),(2,4)]]==[(4+2*I)/15,(4-2*I)/15,(1+I)/6,(1+I)/6]
assert simplify((tri(G,1,3).as_real_imag()[1])*(tri(G,2,3).as_real_imag()[1]))==Q(1,45)
assert simplify((tri(G,1,4).as_real_imag()[1])*(tri(G,2,4).as_real_imag()[1]))==-Q(1,45)
print("phase rank3 weights, permutation, four phases and even product verified")
G=gram([(1,0,0),(2,1,0),(1,0,1),(0,1,I),(0,1,-I)])
assert G.rank()==3 and autom(weights(G))==[ident,p]
assert G[0,3]==G[0,4]==G[3,4]==0 and G[1,3]==G[1,4]!=0 and G[2,3]==-G[2,4]!=0
assert G.extract(p,p)==G.conjugate()
# A fixed root and a,y force a,y phases equal; edges a-b and a-z enforce
# sibling phases too. Then opposite nonzero y-sibling edges forbid unitary.
assert all(tri(G,i,j)==tri(G,p[i],p[j]) for i in range(1,5) for j in range(1,5))
print("zero-root rejecting control: rooted test passes, actual unitary swap impossible (a connects siblings), antiunitary holds")
def project(V):return V*(V.H*V).inv()*V.H
V=Matrix([[1,0],[0,1],[1,0],[0,I]])
P=project(V);Z=P[2:4,0:2]
assert Z==Matrix.diag(Q(1,2),I/2)
E=Matrix.vstack(Matrix.hstack(zeros(2),Matrix.diag(1,-I)),Matrix.hstack(zeros(2),eye(2)))
assert E*E==E and E*V==V and E.rank()==2 and E[2:4,0:2]==zeros(2) and E!=E.H
S=Matrix([[1,-1],[0,0]]);T=eye(2)-S
L=Matrix([0,1]);P=project(L)
assert (S*L).rank()==(T*L).rank()==1 and (T*P*S).rank()==0
L=Matrix([1,1]);P=project(L)
assert (S*L).rank()==0 and (T*L).rank()==1 and (T*P*S).rank()==1
print("support: orthogonal graph and non-Hermitian projector, two oblique cut rejecting controls verified")
V=Matrix([[1,0],[0,0],[1,0],[0,1]]);P=project(V)
assert P[2:4,0:2]==Matrix.diag(Q(1,2),0)
F=Matrix([[1,0,0,0],[0,1,0,0],[1,0,1,0],[0,1,0,1]])
assert F.rank()==4 and (F*F.H)[2:4,0:2]==eye(2)
print("support: deficient polar and full-span/frame difference verified")
