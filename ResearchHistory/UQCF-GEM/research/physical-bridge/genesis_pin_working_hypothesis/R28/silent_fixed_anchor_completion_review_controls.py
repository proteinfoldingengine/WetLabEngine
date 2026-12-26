import sympy as s
I=s.eye(3); z,x,u=[I[:,i] for i in range(3)]
eta=1/s.sqrt(3); Q=s.Rational
B0=s.Matrix([[Q(9,14),-s.sqrt(3)/7],[-s.sqrt(3)/7,Q(5,14)]])
B1=s.Matrix([[Q(9,14),-Q(3,7)],[-Q(3,7),Q(5,14)]])
priors=[B0,B1]
K=2*eta*s.Matrix([[0,0],[1,0]])
C=s.Matrix.hstack(z,eta*x); E=s.Matrix.hstack(eta*x,z)
A=C.H*C; B=E.H*E; H=s.eye(2)
def simplify(m):return m.applyfunc(s.simplify)
def req(a,b):
    d=a-b
    assert (simplify(d)==s.zeros(*d.shape) if isinstance(d,s.MatrixBase) else s.simplify(d)==0)
t=s.symbols('a:4',real=True); v=s.symbols('b:4',real=True)
D=s.Matrix(2,2,[t[i]+s.I*v[i] for i in range(4)])
T=K/2+D; Z=K-T
S=H-T.H*A.inv()*T-Z*B.inv()*Z.H
req(s.trace(S),-sum(k*(a*a+b*b) for k,a,b in zip([4,2,6,4],t,v)))
T=K/2;Z=K-T
X=simplify(C*A.inv()*T); Y=simplify(E*B.inv()*Z.H)
req(X.H*X+Y.H*Y,H);req(C.H*X+Y.H*E,K)
req(X.H*Y+Y.H*X,s.Matrix([[0,1],[1,0]]))
means=[s.simplify(s.trace(P*(X.H*Y+Y.H*X))) for P in priors]
assert means==[-2*s.sqrt(3)/7,-Q(6,7)]
for P in priors:req(s.trace(P*H),1)
print('Fresh reviewer abstract trace saturation: exact expansion, unique reduced solution; cross means',means)
C=s.Matrix.hstack(z,x); E=s.Matrix.hstack(z,u); X=s.Matrix.hstack(x,z); n=x
vrow=s.Matrix([[1,s.I]])
for row,target,norm in [(s.Matrix([[Q(4,5),-Q(27,25)]]),s.Matrix([Q(3,5),Q(4,5)]),1),(s.Matrix([[1,-Q(9,5)]]),s.Matrix([1,1]),2)]:
    Y0=z*row
    zp=[s.trace(P*X.H*n*vrow) for P in priors]
    L=s.Matrix([[s.re(a),-s.im(a)] for a in zp])
    d=s.Matrix([-s.re(s.trace(P*X.H*Y0)) for P in priors])
    req(L.inv()*d,target);req((target.T*target)[0],norm)
    if norm==1:
        Y=Y0+n*vrow*(target[0]+s.I*target[1])
        for P in priors:req(s.trace(P*(X.H*Y+Y.H*X)),0)
print('Reviewer affine-circle full-rank examples: norm 1 accepted, norm 2 rejected; direct cross means zero at accepted phase.')
print('Both abstract tests, not calibrated inherited anchors; no physical occurrence.')
