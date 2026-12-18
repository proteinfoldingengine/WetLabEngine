"""Symbolic coefficient and inequality checks for LOCAL_FLOOR.md."""
import sympy as S
r=62
a,b=S.sqrt(4770),S.sqrt(3490)
K=72*r*a*b
A,B,C=a*a*b*b,r*r*b*b,r*r*a*a
x,y,z=S.symbols('x y z',nonzero=True)
G=S.Matrix([[72,r,a,b],[r,72,b*x,a*y],[a,b/x,72,r/z],[b,a/y,r*z,72]])
# Here z = exp(-i theta023).
def co(t):return (t+1/t)/2
D=G.subs({x:1,y:1,z:1}).det()
expected=D-2*K*sum(1-co(t) for t in [x,y,1/z,x/(z*y)])
expected+=2*(A*(1-co(x/y))+B*(1-co(x/z))+C*(1-co(y*z)))
assert S.expand(G.det(method='berkowitz')-expected)==0
M=S.Matrix([[8,8,8,8],[S.sqrt(3)*j for j in (1,1,S.I,S.I)],[S.sqrt(5)*j for j in (1,-1,1,-1)]])
H=M.H*M
assert H.rank()==3
for i,j,k,sign in [(0,1,2,1),(0,1,3,-1),(0,2,3,-1),(1,2,3,1)]:
    assert S.expand(H[i,j]*H[j,k]*H[k,i])==1860*(136+sign*S.I)
for i,j in [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]:
    assert S.expand(H[i,j]*H[j,i])==G[i,j]*G[j,i]
assert S.expand(D-8*K*(1-136/S.sqrt(18497))+4*A/18497)==0
R=S.Rational
t0=R(735,100000);t1=R(8,1000);h=R(3,1000)
p=R(1,136)
assert t0<p-p**3/3<p<t1
assert 2*r*a*b*(h-h**3/6)*(1-t1**2/2)>1500
alpha=(K-A)*(1-t1**2/6)
beta=K-B*(1-t1**2/3)
gamma=C*(1-t1**2/3)-K
assert K>A and alpha>0 and beta>0 and gamma>0
assert alpha*(2*t0-h)>beta*h
print('alpha beta gamma',*[float(x) for x in (alpha,beta,gamma)])
print('strict margin',float(alpha*(2*t0-h)-beta*h))
print('minimum radians',S.N(S.atan(p),16))
