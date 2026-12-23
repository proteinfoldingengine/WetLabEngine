"""Exact deterministic controls for the remaining fixed-split orientation.
Synthetic kernels use inherited K and priors, not calibrated anchor data."""
import sympy as s
I=s.I; rt=s.sqrt; a=s.Rational(9,14); b=s.Rational(5,14); eta=1/rt(3)
D=s.diag(a,b); sx=s.Matrix([[0,1],[1,0]])
priors=[D-sqrt*sx for sqrt in [rt(3)/7,s.Rational(3,7)]]
Q=[s.eye(2),I*sx,s.Matrix([[0,1],[-1,0]]),I*s.diag(1,-1)]
q=s.symbols('q0:4', real=True)
n=0
def eq(x,y=0):
    global n
    if isinstance(x,s.MatrixBase):
        for v in x-y: eq(v)
    else:
        assert s.simplify(s.expand_complex(x-y))==0,(x,y)
        n+=1
def ck(x):
    global n
    assert x
    n+=1
def tr(x): return s.trace(x)
def real(x): return s.simplify(s.re(x))
def quat(z): return sum((t*A for t,A in zip(z,Q)),s.zeros(2))
R=quat(q); N=sum(t*t for t in q)
eq(R.H*R,N*s.eye(2));eq(R.det(),N)
# general 2x2 circle image criterion, including singular cases
m=s.Matrix(2,2,s.symbols('m0:4',real=True)); d=s.Matrix(s.symbols('d0:2',real=True))
L=m*m.T; G=L-d*d.T
eq(G.det(),L.det()-(d.T*L.adjugate()*d)[0])
def screen(M,d):
    G=s.simplify(M*M.T-d*d.T)
    v=s.simplify(tr(G)); w=s.simplify(G.det())
    return bool(v>=0 and w==0)
for M,d,want in [
 (s.eye(2),s.Matrix([1,0]),True),
 (s.eye(2),s.Matrix([0,0]),False), # disk interior cannot fill a circle for invertible M
 (s.eye(2),s.Matrix([2,0]),False),
 (s.diag(1,0),s.Matrix([s.Rational(1,2),0]),True),
 (s.diag(1,0),s.Matrix([2,0]),False), # determinant zero alone fails
 (s.diag(1,0),s.Matrix([0,1]),False),
 (s.zeros(2),s.zeros(2,1),True),
 (s.zeros(2),s.Matrix([0,1]),False)]:
    ck(screen(M,d)==want)
    if want:
        x=M.pinv()*d; gap=s.simplify(1-(x.T*x)[0])
        if gap:
            v=M.nullspace()[0];x=x+s.sqrt(gap/(v.T*v)[0])*v
        eq(M*x,d);eq((x.T*x)[0],1)
e0,e1,e2=[s.eye(3)[:,i] for i in range(3)]
C=s.Matrix.hstack(e0,e0); E=s.Matrix.hstack((e0+e1)/rt(2),(e0-e1+2*e2)/rt(6))
U=e1; V=(e0-e1-e2)/rt(3); K=s.Matrix([[0,0],[2*eta,0]])
eq(E.H*E,s.eye(2));eq(E.H*V,s.zeros(2,1));eq(V.H*V,s.ones(1));eq(C.H*U,s.zeros(2,1));ck(C.rank()==1 and E.rank()==2)
def split(T,F):
    A=C.H*C; B=E.H*E; Z=K-T
    X0=s.simplify(C*A.pinv()*T); Y0=s.simplify(E*B.pinv()*Z.H)
    eq(C.H*X0,T);eq(Y0.H*E,Z)
    H=X0.H*X0+Y0.H*Y0+F.H*F
    return X0,Y0,H
def coeff(X0,Y0,F,z):
    Dxy=quat(z)*F; x=Dxy[0,:]; y=Dxy[1,:]
    v=[];t=[]
    for B in priors:
        Z=tr(B*X0.H*V*y)+s.conjugate(tr(B*x.H*U.H*Y0))
        v.append([real(Z),-s.simplify(s.im(Z))])
        t.append(-real(tr(B*(X0.H*Y0+x.H*U.H*V*y))))
    return s.Matrix(v),s.Matrix(t)
def direct(X0,Y0,F,z,phase):
    Dxy=phase*quat(z)*F
    X=X0+U*Dxy[0,:];Y=Y0+V*Dxy[1,:]
    return X,Y
z=[1/rt(2),0,0,1/rt(2)];p=(1+I)/rt(2)
for F in [s.eye(2),s.diag(1,0),s.zeros(2)]:
    X0,Y0,H=split(s.zeros(2),F)
    M,d=coeff(X0,Y0,F,z)
    v=s.Matrix([real(p),s.im(p)])
    ck(screen(M,d));eq(M*v,d)
    X,Y=direct(X0,Y0,F,z,p)
    eq(C.H*X+Y.H*E,K);eq(X.H*X+Y.H*Y,H)
    for B in priors: eq(real(tr(B*X.H*Y)))
# Both linear and quadratic terms present for a nontrivial split.
T=s.Matrix([[1,0],[1,0]]); F=s.eye(2)/100
X0,Y0,H=split(T,F)
eq(H-X0.H*X0-Y0.H*Y0,F.H*F)
eq(real(tr(D*X0.H*Y0)),-a/rt(2))
ck(s.simplify(tr(Y0.H*Y0))<4)
ck(s.Rational(3,100)+s.Rational(1,10000)<1/rt(2))
# Cauchy-Schwarz: all W rows have norm 1/100. Total correction
# is bounded by a*(1/100 + 2/100 + 1/10000), less than a/sqrt(2).
M,d=coeff(X0,Y0,F,q)
ck(any(x!=0 for x in M));ck(any(s.Poly(x,*q).total_degree()==2 for x in d))
L=M*M.T;G=L-d*d.T
trace=s.expand(tr(G))
det=s.expand(L.det()-(d.T*L.adjugate()*d)[0])
ck(s.Poly(trace,*q).total_degree()<=4)
ck(s.Poly(det,*q).total_degree()<=6)
# Contrast direct multiplication with eliminated phase equations,
# arbitrary nonspecial exact quaternion and multiple noncardinal phases.
for z0 in [[1,0,0,0],[s.Rational(1,2)]*4,[0,1/rt(2),1/rt(2),0]]:
    M,d=coeff(X0,Y0,F,z0)
    for phase in [1,I,(3+4*I)/5]:
        X,Y=direct(X0,Y0,F,z0,phase)
        eq(C.H*X+Y.H*E,K);eq(X.H*X+Y.H*Y,H)
        vals=s.Matrix([real(tr(B*X.H*Y)) for B in priors])
        eq(vals,M*s.Matrix([real(phase),s.im(phase)])-d)
        ck(not screen(M,d))
        # Common complex pointer coordinate change preserves comparisons.
        P=s.Matrix([[0,1,0],[I,0,0],[0,0,1]])
        eq(P.H*P,s.eye(3))
        for B in priors:
            eq(real(tr(B*(P*X).H*(P*Y))),real(tr(B*X.H*Y)))
print('rank-(1,2) fixed-split phase elimination: exact deterministic assertions',n)
print('Full, rank-one, zero residual positive lifts / both faithful priors: PASS')
print('Rank 0/1/2 circle maps and wrong range/norm: PASS')
print('Coupled symbolic degrees, direct phase comparisons, all-phase small-Gram rejection: PASS')
print('Synthetic kernels only; actual calibrated anchor/T existence remains open.')
