"""Separate integration checks. Python 3 and SymPy, assertions enabled."""
import sympy as s
if not __debug__:raise RuntimeError("Enable assertions")
R=s.Rational
eye=s.eye
def P(x):return (x*x.H).applyfunc(s.expand)
def eq(x,y):
    z=x-y
    if isinstance(z,s.MatrixBase):assert all(s.simplify(a)==0 for a in z),z
    else:assert s.simplify(z)==0,z
def data(M):
    p=s.trace(M*M)
    return p,s.trace(M**3)-p**2
def certify(S,M,p,v):
    q,r=data(M)
    eq(q,p);eq(r,v)
    for x in S:assert s.simplify(s.trace(x*M)-p)>=0
    return [s.simplify(s.trace(x*M)-p) for x in S]
# Same fixed qubit for both lists. Three shared base states. Two possible apices.
I=eye(2); p0=s.diag(1,0); p1=I-p0
w=(-1+s.I*s.sqrt(3))/2
base=[P(s.Matrix([1,s.sqrt(2)*w**j])/s.sqrt(3)) for j in range(3)]
M=(sum(base,s.zeros(2))/3).applyfunc(s.simplify)
eq(M,s.diag(R(1,3),R(2,3)))
eq((3*M+p0)/4,I/2)
assert certify(base+[p0],I/2,R(1,2),0)==[0]*4
assert certify(base+[p1],M,R(5,9),R(2,81))==[0,0,0,R(1,9)]
for j,x in enumerate(base):
    for y in base[:j]:eq(s.trace(x*y),R(1,3))
    eq(s.trace(x*p0),R(1,3));eq(s.trace(x*p1),R(2,3))
    eq(s.trace(p1*x),R(2,3))
# p1 is a separating test. Every hull point has overlap >=2/3 and the center gives 1/2.
eq(s.trace(p1*M)-s.trace(p1*I/2),R(1,6))
eq((M-I/2)**2,I/36)
print('Same two-dimensional support: four centered states V=0, contrasting four V=2/81, minimum center distance 1/6.')
# Disconnected recovery. A three-dimensional positive-loop component plus an orthogonal ray.
a,b,c=eye(3).columnspace()
H=[P(v/s.sqrt(2)) for v in (a+b,a+c,b+c)]
X=sum(H,s.zeros(3))/3
S=[s.diag(t,0) for t in H]+[s.diag(0,0,0,1)]
def blocks(f,x,y):return s.diag(f*x,(1-f)*y)
certify(S,blocks(R(2,3),X,eye(1)),R(1,3),R(4,243))
# Attach a maximally mixed two-state flag only to the first component.
def append(A):return s.kronecker_product(A,I/2)
out=[s.diag(append(t),0) for t in H]+[s.diag(s.zeros(6),1)]
Y=blocks(R(4,5),append(X),eye(1))
certify(out,Y,R(1,5),R(8,1125))
for t,z in zip(S,out):
    back=s.diag(s.Matrix(3,3,lambda i,j: z[2*i,2*j]+z[2*i+1,2*j+1]),z[6,6])
    eq(t,back)
assert s.trace(Y**2)>R(1,7)
print('Disconnected component check: exact recovery, original minimum purity 1/3 > 1/4, encoded 1/5 > 1/7.')
# Reviewer's additional control. Confirm the role of zero and unequal weights.
for vector,weights,v,unweighted in [
    ((a+b+c)/s.sqrt(3),[1,1,1,0],R(1,18),R(1,24)),
    (a,[4,2,2,3],R(36,1331),R(15,484)),
    ((2*a+b)/s.sqrt(5),[22,16,6,15],R(9924,205379),R(3469,69620))]:
    U=H[::-1]+[P(vector)]  # ray order bc, ac, ab used in the review
    w=[R(i,sum(weights)) for i in weights]
    M=sum((p*t for p,t in zip(w,U)),s.zeros(3))
    gaps=certify(U,M,data(M)[0],v)
    assert all(g==0 or p==0 for g,p in zip(gaps,w))
    q=[M*z-z*M for z in U]
    l=[s.trace(t.H*t)/2 for t in q]
    eq(sum(p*t for p,t in zip(w,l)),v)
    eq(sum(l)/4,unweighted)
    print('Weighted and unweighted values',v,unweighted)
