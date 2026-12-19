"""Exact checks for normalized mixture loss, finite tests and scaled comparisons."""
import sympy as s
from itertools import combinations,product
if not __debug__:
    raise RuntimeError("Assertions required")
R=s.Rational
a,b,d=[s.sqrt(v)/72 for v in (1340,414,1694)]
m=a+b-d
h=R(1,5)
assert 0<h<m<b<a<d and a+b+h<1
U=s.Matrix([[1,-1,1,-1]])
V=s.Matrix([[1,1,-1,-1]])
W=s.Matrix([[1,-1,-1,1]])
one=s.ones(1,4)
# Positive rows and unit column sums.
rows=[]
for g,e,f in product((1,-1),repeat=3):
    rows.append(((2*m+h)*one+e*m*(U+g*V)+f*h*W)/8)
for t,C in [(a-m,U),(b-m,V)]:
    for e in (1,-1):
        rows.append(t*(one+e*C)/2)
rows.append((1-a-b-h)*one)
A=s.Matrix.vstack(*rows)
B=s.Matrix.vstack(*[rows[i]+rows[i+1] for i in range(0,8,2)],*rows[8:])
def check(A):
    assert all(v>=0 for v in A)
    assert (s.ones(1,A.rows)*A-one).applyfunc(s.expand)==s.zeros(1,4)
def tv(z):
    return s.expand(sum(abs(s.expand(t)) for t in z)/2)
def matches(A):
    check(A)
    for i,j in combinations(range(4),2):
        assert s.expand(tv(A[:,i]-A[:,j])-[0,a,b,d][i^j])==0
for T in (A,B):matches(T)
assert tv(A*W.T/2)==h and tv(B*W.T/2)==0
assert A.rank()==4 and B.rank()==3
print("Six exact distances unchanged. Column ranks",A.rank(),B.rank())
print("Midpoint distances",tv(A*W.T/2),tv(B*W.T/2))
# Concrete instance of the finite-list construction, including weighted tests.
f=s.Matrix([[1,2,4,8]])/1000
orbit=[s.Matrix([[f[i^j] for i in range(4)]]) for j in range(4)]
O=s.Matrix.vstack(*orbit)
x,y,z=[s.expand(v-tv(O[:,0]-O[:,j])) for j,v in enumerate([0,a,b,d]) if j]
out=list(orbit)
for t,C in [((x+z-y)/2,U),((y+z-x)/2,V),((x+y-z)/2,W)]:
    out.extend([t*(one+e*C)/2 for e in (1,-1)])
out.append((1-sum(f)-(x+y+z)/2)*one)
delta=R(1,10**7)
e0=s.Matrix([[1,0,0,0]])
P=s.Matrix.vstack(f/2+delta*e0,f/2-delta*e0,*out[1:])
Q=s.Matrix.vstack(*out)
for T in (P,Q):matches(T)
for c in product(range(-2,3),repeat=4):
    v=s.Matrix(c)
    if (f*v)[0]!=0:
        assert abs((f*v)[0])/2>abs(delta*c[0])
    elif c[0]!=0:continue
    assert abs((P[0,:]*v)[0])+abs((P[1,:]*v)[0])==abs((Q[0,:]*v)[0])
v=s.Matrix([2,-3,1,0])/3
assert s.expand(tv(P*v)-tv(Q*v))==2*delta/3
print("Finite-list example. Unchecked contrast loses",2*delta/3)
# Prior mixed quartet. The bias is a strict contraction of the Bloch vector.
r=s.Matrix([s.sqrt(n)/72 for n in (384,1310,30)])
C=s.Matrix([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])*s.diag(*r)
L=s.Matrix([0,1/(16*r[1]),1/(16*r[2])])
assert C*L==s.Matrix([1,-1,0,0])/8 and L.dot(L)<1
t=R(3,10)
w=C[0,:]-t*C[1,:]
assert (1-t-(1+t)/8)**2<w.dot(w)<(1-t)**2
print("All normalized mixtures. Squared bias norm",L.dot(L),"< 1. Scaled obstruction verified.")
