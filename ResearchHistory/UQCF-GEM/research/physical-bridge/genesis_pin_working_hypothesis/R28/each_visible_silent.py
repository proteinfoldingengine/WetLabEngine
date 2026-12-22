import sympy as s
from sympy import Matrix, Rational as R, sqrt, eye, zeros, kronecker_product as K
n=0
def eq(a,b):
    global n
    z=a-b
    assert (all(s.simplify(v)==0 for v in z) if isinstance(z,s.MatrixBase) else s.simplify(z)==0), (a,b)
    n+=1
def check(test):
    global n
    assert test
    n+=1
def ket(i,d): return eye(d)[:,i]
x,u,z=[ket(i,3) for i in range(3)]
a,b=R(9,14),R(5,14)
h=R(17,108)
G=Matrix.vstack(Matrix.hstack(eye(3)/24+R(7,8)*x*x.T, R(7,8)/sqrt(3)*x*u.T),Matrix.hstack(R(7,8)/sqrt(3)*u*x.T,eye(3)/24+R(7,8)*u*u.T))
Q=Matrix.hstack(K(ket(1,2),z),K(ket(1,2),x))
def pt(A):
    return Matrix(2,2,lambda i,j:s.trace(A[3*i:3*i+3,3*j:3*j+3]))
for c,lam,delta,lower in [(-sqrt(3)/7,R(11,14),R(11,42),R(167,180)),(-R(3,7),R(1,2)+sqrt(10)/7,R(1,14),R(19,20))]:
    B=Matrix([[a,c],[c,b]])
    L=Matrix([[sqrt(a),0],[c/sqrt(a),sqrt(delta)]])
    A=K(L,eye(3)); H=(A.T*G*A).applyfunc(s.simplify)
    eq(L*L.T,B);eq(pt(G),eye(2));eq(s.trace(H),1)
    eq(s.det(B-lam*eye(2)),0);check(bool(lam>=R(1,2)));check(bool(delta>0))
    sigma=delta/24;eq(Q.T*H*Q,sigma*eye(2));eq(Q.T*Q,eye(2))
    eq(A[:3,:]*Q,zeros(3,2))
    J0=h*a/24;eq(J0,R(17,4032))
    v=K(L.T*ket(0,2)/sqrt(a),x);w=K(L.T*ket(1,2)/sqrt(b),u)
    E=Matrix.hstack(v,w);eq(E.T*E,eye(2));eq(Q.T*E,zeros(2,2))
    eq(s.trace(E.T*H*E),lower);check(bool(lower+sigma>lam))
    # Covariance and silence before testing isometry: map z slots to Q;
    # any orthonormal complement is legitimate for a unitary.
    N=A*Q*Q.T*A.T
    eq(N[:3,:],zeros(3,6));eq(s.trace(N),2*delta)
    # Selector permutation covariance of the same certificate
    P=Matrix([[0,0,1],[0,1,0],[1,0,0]])
    S=K(eye(2),P);eq((S*Q).T*(S*H*S.T)*(S*Q),sigma*eye(2))
    print("c=",c,"lambda=",lam,"sigma=",sigma,"Ky Fan lower=",lower)
# Abstract spectral-compression allocation: ordered complement eigenvalues,
# rotate two disjoint eigenvector pairs. Offdiagonal pointer traces vanish.
m1,m2,m3,m4,q,t=s.symbols("m1 m2 m3 m4 q t",real=True)
co,si=s.symbols("co si",real=True)
D=s.diag(m1,m2,m3,m4,q,q)
e=[ket(i,6) for i in range(6)]
U=Matrix.hstack(co*e[0]+si*e[3],co*e[1]+si*e[2],e[4],-si*e[1]+co*e[2],-si*e[0]+co*e[3],e[5])
eq((U.T*U).subs(si**2,1-co**2),eye(6))
T=pt(U.T*D*U)
eq(T[0,1],0);eq(T[1,0],0)
eq(T[0,0],q+co**2*(m1+m2)+si**2*(m3+m4))
eq(T[1,1],q+si**2*(m1+m2)+co**2*(m3+m4))
print("Exact symbolic assertions:",n)
