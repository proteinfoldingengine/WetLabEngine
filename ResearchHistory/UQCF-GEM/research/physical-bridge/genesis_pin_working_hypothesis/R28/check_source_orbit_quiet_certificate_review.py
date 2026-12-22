"""Independent algebraic review checks, no random draws or empirical claim."""
import sympy as s
q=s.Rational
n=0
def ck(x):
 global n
 assert bool(s.simplify(x))
 n+=1
h=q(17,108)
# F applied directly to n and z; independently use symbolic depolarization.
F=s.Matrix([[0,0,0],[0,q(1,4),-q(1,6)],[0,-q(1,6),q(5,9)]])
z,x,u=s.eye(3).columnspace()
tag=s.ones(3,1)/s.sqrt(3)
ck((tag.T*F*tag)[0]==h);ck(F*z==s.zeros(3,1))
a,t=s.symbols('a t', nonnegative=True)
d=q(1,2)+q(3,4)*(1-a)
J=a*h*(q(1,24)+q(7,8)*t)
p=a*h*t/(2*d)
ck(s.simplify(J-a*h/24-q(7,4)*d*p)==0)
ck(J.subs(t,0)==a*h/24);ck(J.subs(t,1)==11*a*h/12)
# Explicit record contraction values for all three author inputs, including real -3/7,
# on the fixed raw basis with mutually orthogonal pointer axes.
g=(z+u)/s.sqrt(2); Kg=(s.eye(3)+g*g.T)/s.sqrt(2)
ck(Kg*x==x/s.sqrt(2))
# Independent direct small output matrices (after selecting g).
for B in [s.Matrix([[q(9,14),-s.sqrt(3)/7],[-s.sqrt(3)/7,q(5,14)]]),s.Matrix([[q(9,14),-q(3,7)],[-q(3,7),q(5,14)]]),s.Matrix([[q(1,3),s.I/5],[-s.I/5,q(2,3)]])]:
 A=s.Matrix.hstack(s.kronecker_product(x,tag),s.kronecker_product(u,z))
 for U in [s.eye(3),s.Matrix([[0,0,1],[0,1,0],[1,0,0]]),s.Matrix([[0,1,0],[1,0,0],[0,0,1]]),s.Matrix([[q(3,5),s.I*q(4,5),0],[s.I*q(4,5),q(3,5),0],[0,0,1]])]:
  Z=s.kronecker_product(U*Kg,s.eye(3))*A
  post=Z*B*Z.H
  dd=s.simplify(s.trace(post));pp=s.simplify(s.trace(s.kronecker_product(z*z.T,F)*post)/dd)
  tt=s.simplify(abs((z.T*U*x)[0])**2)
  ck(dd==d.subs(a,B[0,0]));ck(pp==p.subs({a:B[0,0],t:tt}))
  # Evaluate unread trace by directly applying depolarizing channel to pointer blocks.
  rho=A*B*A.H
  old=sum((rho[3*i:3*i+3,3*i:3*i+3] for i in range(3)),s.zeros(3))
  out=s.kronecker_product(U,s.eye(3))*(q(7,8)*rho+s.kronecker_product(s.eye(3),old)/24)*s.kronecker_product(U.H,s.eye(3))
  JJ=s.simplify(s.trace(s.kronecker_product(z*z.T,F)*out))
  ck(JJ==J.subs({a:B[0,0],t:tt}));ck(s.simplify(JJ-B[0,0]*h/24-q(7,4)*dd*pp)==0)
print('PASS',n,'exact independent reduced-matrix assertions; all three inputs, four unitaries each')

