"""Exact coordinator precision controls; not an independent third-party review."""
from sympy import Matrix, Rational as Q, sqrt, eye, zeros, simplify, I, conjugate, Abs, trace, diag
def adj(x): return x.conjugate().T
def p(x): return x*adj(x)
q=Q(1,3); g=I/3
r,h1,h2=[eye(3)[:,i] for i in range(3)]
s=(1-q)**2-Abs(g-q)**2
b=sqrt(q)*r+sqrt(1-q)*h1
z=sqrt(q)*r+(g-q)/sqrt(1-q)*h1+sqrt(s/(1-q))*h2
H=eye(3)-p(r)
v=(z-g*b)/sqrt(1-Abs(g)**2); wrong=(z-conjugate(g)*b)/sqrt(1-Abs(g)**2)
assert simplify((adj(b)*wrong)[0])==I/sqrt(2) and simplify((adj(wrong)*wrong)[0])==Q(3,2)
assert simplify((adj(b)*v)[0])==0 and simplify((adj(v)*v)[0])==1
F=(p(b)+p(v))/2+(b*adj(v)+v*adj(b))/4
def prob(x,k):
 rho=p(x); R=p(r)
 return simplify(trace(F*(R*rho*R+H*rho*H+k*R*rho*H+conjugate(k)*H*rho*R)))
assert prob(b,0)==prob(z,0)==Q(5,12)-sqrt(2)/24
assert prob(b,I)==Q(5,12)-sqrt(2)/12 and prob(z,I)==Q(5,12)
u,s,y,t=[eye(4)[:,i] for i in range(4)]
r=(u+s)/sqrt(2); a=(r+t)/sqrt(2)
L=Matrix([[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1/sqrt(2)],[0,0,0,1/sqrt(2)]])
E=diag(1,0,0,1,0); C=zeros(5)
for i,j in [(0,3),(1,4)]:
 C[i,i]=Q(1,3); C[j,j]=Q(1,2); C[i,j]=C[j,i]=1/sqrt(6)
D=L.T*C*L-p(a); J=E*L*L.T-L*L.T*E
assert simplify(adj(J)*J).eigenvals()=={0:3,Q(1,4):2}
assert D.eigenvals()=={Q(1,3):1,0:1,(-1-sqrt(61-24*sqrt(6)))/12:1,(-1+sqrt(61-24*sqrt(6)))/12:1}
assert simplify(trace(D*D))==Q(35,36)-sqrt(6)/3
v=(sqrt(2)*u-t)/sqrt(3)
assert simplify((adj(v)*a)[0])==0 and simplify((adj(v)*u)[0]**2/4)==Q(1,6)
print("NFPA corrected Gram-Schmidt and 4 probabilities; FVNT nonreducing commutator, spectrum/HS and rotated nonmaximal effect verified exactly")
