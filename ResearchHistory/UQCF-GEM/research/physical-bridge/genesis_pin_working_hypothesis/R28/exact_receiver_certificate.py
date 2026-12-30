"""Exact algebraic certificate for PR365 receiver thresholds, standard finite QM.
Python 3 + SymPy (tested 1.14.0); no sampled inputs or physical driver.
"""
import sympy as s
from sympy import Matrix, eye, zeros, sqrt, Rational as Q, simplify
k=s.kronecker_product
I=eye(3); z,x,u=[I[:,i] for i in range(3)]
P=lambda a: a*a.T
S=P(x)+P(u)
a=(z+x)/sqrt(2); b=(z+x+u)/sqrt(3); d=(x+u)/sqrt(2); h=(x-u)/sqrt(2)
C=Matrix.hstack(k(z,a),k(x,b),k(u,z))
v=Matrix([sqrt(3),sqrt(2),sqrt(6)])/sqrt(11)
simp=lambda M: M.applyfunc(simplify)
def eq(A,B):
    assert simp(A-B)==zeros(*A.shape) if isinstance(A, s.MatrixBase) else simplify(A-B)==0
pre=simp(C*(I-P(v))*C.T/2)
raw=simp(k(S,I)*pre*k(S,I))
eq(s.trace(raw),Q(7,11))
omega=simp(raw/s.trace(raw))
def select(q):
    K=k((I+P(q))/sqrt(2),I)
    post=simp(K*omega*K.T)
    return simp(post/s.trace(post))
qs=[select(q) for q in (x,d,(u+z)/sqrt(2))]
M=simp(pre+sum(qs,zeros(9)))
focus=select(a)
rho=simp(sum((omega[3*i:3*i+3,3*i:3*i+3] for i in range(3)),zeros(3)))
eq(rho,(9*P(b)+5*P(z))/14)
W=simp(7*omega/8+k(I,rho)/24)
T=P(z)+P(d); D=P(z)+P(x)
R=eye(9)-k(S,T)-k(P(z),D)
eq(R*R,R); eq(M*R,zeros(9)); eq(s.trace(R),3)
assert M.rank()==6 and W.rank()==6 and focus.rank()==2
p=lambda F,w:simplify(s.trace(F*w)/3)
eq(p(R,focus),Q(1,110)); eq(p(R,W),Q(1,336))
N=k(I,h); eq(W*N,zeros(9,3)); eq(N.T*N,I)
eq(N.T*M*N,s.diag(Q(1,11),0,0))
eq(p(N*N.T,pre),Q(1,33))
for w in qs: eq(p(N*N.T,w),0)
# Selected focus exact compressed characteristic polynomial, independent of kernel basis.
# Kernel dimension 7. Two zero eigenvalues follow from rank(M) and exact polynomial.
B=Matrix.hstack(*focus.nullspace())
eq(focus*B,zeros(9,7))
G=simp(B.T*B); A=simp(B.T*M*B)
lambda_=s.Symbol('lambda')
H=simp(G.inv()*A)
pol=s.Poly(H.charpoly(lambda_).as_expr(),lambda_)
print('selected kernel dimension:',B.cols)
print('selected compression characteristic polynomial:',s.factor(pol.as_expr()))
quintic=s.Poly(673256696640*lambda_**5-531873911648*lambda_**4+
               68685280240*lambda_**3-3184689764*lambda_**2+
               60893608*lambda_-403381,lambda_,domain=s.QQ)
eq(pol.as_expr(),lambda_**2*quintic.as_expr()/673256696640)
lo=Q(508383095779,10**14); hi=Q(508383095781,10**14)
# Prove lambda_min^+/3 lies in (lo,hi) using exact Sturm root counts.
assert quintic.count_roots(-s.oo,0)==0
assert quintic.count_roots(0,3*lo)==0
assert quintic.count_roots(3*lo,3*hi)==1
assert quintic.count_roots(3*hi,s.oo)==4
assert quintic.eval(3*lo)<0<quintic.eval(3*hi)
# Reject disjoint interval immediately below the claimed bracket.
assert quintic.count_roots(3*(lo-(hi-lo)),3*lo)==0
print('selected trace-three silencing threshold in (0.00508383095779,0.00508383095781), exact Sturm root counts 0/1/4')
# A basis change of the same kernel must not affect the compression spectrum.
J=eye(7); J[0,1]=2; J[4,6]=-1
B2=B*J
H2=simp((B2.T*B2).inv()*(B2.T*M*B2))
eq(H2,J.inv()*H*J)
print('kernel basis invariance verified exactly')
# §5.3: block compression and explicit unitary preimage.
N3=Matrix.hstack(k(z,(z-x)/sqrt(2)),k(z,u),k(x,(z-x)/sqrt(2)),k(x,(z+x-2*u)/sqrt(6)),k(u,x),k(u,u))
eq(C.T*N3,zeros(3,6)); eq(N3.T*N3,eye(6))
H3=simp(24*N3.T*W*N3)
assert H3.eigenvals()=={0:2,Q(5,28):1,Q(3,14):1,Q(5,21):1,Q(3,7):1}
L=Matrix.hstack(k(x,h),k(u,h),k(z,(z-x)/sqrt(2)))
eq(L.T*L,I); eq(C.T*L,zeros(3)); F=L*L.T
for w in (pre,omega,focus): eq(p(F,w),0)
eq(p(F,W),Q(5,2016))
F2=L[:,:2]*L[:,:2].T
eq(p(F2,W),0); eq(s.trace(F2),2); eq(C.T*F2,zeros(3,9))
g=(2*sqrt(3)*k(z,h)+sqrt(2)*k(x,b)+sqrt(6)*k(u,z))/sqrt(20)
eq(g.T*g,eye(1)); eq(L[:,:2].T*g,zeros(2,1)); eq((I-P(v))*C.T*g,zeros(3,1))
Fg=F2+P(g); eq(Fg*Fg,Fg); eq(p(Fg,omega),Q(1,35)); eq(p(Fg,omega)-p(Fg,W),Q(1,7560))
print('exact rational controls: 1/110, 1/336, 1/33, 5/2016, 1/35, 1/7560; trace-two silence')
