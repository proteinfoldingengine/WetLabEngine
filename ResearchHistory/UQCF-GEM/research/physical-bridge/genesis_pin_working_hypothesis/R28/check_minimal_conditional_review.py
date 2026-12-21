import sympy as s
k=s.kronecker_product
I=s.eye(3); E=s.eye(5); z,x,u=I.columnspace(); f=E.columnspace()
def pr(a):return a*a.H/(a.H*a)[0]
Z=z*f[0].T
X=(z*(f[1]-f[3]).T+x*(f[1]+f[4]).T)/2
Y=(z*(f[2]-f[3]).T+x*(f[2]-f[4]).T+u*(f[2]+2*f[4]).T)/3
M=6*Y*X.H
assert M==s.Matrix([[1,0,0],[0,-1,0],[0,2,0]])
V=s.Matrix([[3,4*s.I,0],[4*s.I,3,0],[0,0,5]])/5
assert V.H*V==I
assert s.simplify((z.H*V.H*V*M*V.H*V*z)[0])==1
D=s.Matrix.vstack(s.eye(5),s.zeros(2,5))
assert D.H*D==E
assert 6*(Y*D.T)*(X*D.T).H==M
def best(A):
    cols=[]
    for a in A.columnspace():
        cols.extend([(a.H*Z).T,(a.H*X).T])
    B=s.Matrix.hstack(*cols)
    B=s.Matrix.hstack(*B.columnspace()) if B.rank() else s.zeros(5,0)
    return E-B*(B.H*B).inv()*B.H if B.cols else E
def prob(A):
    y=Y.reshape(15,1)
    return s.simplify((y.H*(k(A,best(A))+k(I-A,best(I-A)))*y)[0])
print("review half plus=",prob(pr(z+x)/2))
print("frozen soft plus=",prob((I+pr(z+x))/2))
print("record-embedding invariance and reviewer unitary verified")
