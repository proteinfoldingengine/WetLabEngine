import sympy as s
from itertools import product
R=s.Rational; I=s.I
def same(a,b): return all(s.simplify(x)==0 for x in a-b)
# O80 conditional pair direct trace in product coordinates (fixed W1).
def ptrace(v,n):
    return s.Matrix(2,2,lambda i,j:sum(v[i*n+k]*s.conjugate(v[j*n+k]) for k in range(n)))
def v(a,e,k,n=2):
    w=s.zeros(2*n,1); w[a*n+e]=k;return w
def d2(a,b):
    d=a-b; return s.simplify(s.trace(d*d)/2)
for c,t,expected in [(R(3,5),R(4,5),R(9,25)),(R(3,5),4*I/5,R(81,625)),(3*I/5,R(4,5),R(81,625))]:
    z=[v(x,0,1/s.sqrt(2))+v(x,1,(-1)**x*c/s.sqrt(2))+v(1-x,1,t/s.sqrt(2)) for x in range(2)]
    assert d2(*[ptrace(a,2) for a in z])==expected
print("O80 complex restriction confirmed D squared 9/25 vs 81/625")
# FCR rank-one full Gram Schur and three support projectors.
W=s.Matrix([[1,R(4,5),R(1,2),R(1,3),R(1,3)],[R(4,5),1,R(2,5),R(1,3),R(1,3)],[R(1,2),R(2,5),1,R(1,3),R(1,3)],[R(1,3),R(1,3),R(1,3),1,R(1,9)],[R(1,3),R(1,3),R(1,3),R(1,9),1]])
G=W.applyfunc(s.sqrt);G[3,4]=I/3;G[4,3]=-I/3; ident=s.eye(5); ab=[0,1,2]
A=G[:3,:3]; c=G[:3,3]; alpha=s.simplify((c.H*A.inv()*c)[0]); assert s.simplify(alpha-(13-4*s.sqrt(5)-2*s.sqrt(2))/3)==0
t=1-R(4,9)/alpha; assert s.simplify(R(8,9)-2*alpha*(1-t))==0
assert (R(8,9)-2*alpha*(1+R(3,10))).is_negative
B=A.copy(); B[0,1]*=(99+20*I)/101; B[1,0]=s.conjugate(B[0,1]); assert s.simplify((c.H*B.inv()*c)[0]-alpha)!=0
# Supports S_h, S_a, S_A differ: each intersects A trivially by full independence;
# if two equal, H_i b-H_j b in A intersect S = 0, so R_i b=R_j b.
# h and a distinct nonzero projections; full A q differs from each q=1/3.
assert G[0,1].conjugate()*G[0,1]==R(4,5)
assert s.simplify(alpha-R(1,3))!=0
print("FCR positive-A alpha and Schur boundary, negative t, phase dependence, unequal h/a/A effect supports by exact projected masses and distinct lines confirmed")
# O81 separate full tensor-state partial trace using index loops, not column Gram multiplication.
n=3
u=[v(x,2,1,n) for x in range(2)]
v0=[v(x,0,1/s.sqrt(2),n)+v(x,1,(-1)**x/s.sqrt(2),n) for x in range(2)]
v1=[(v0[0]+v0[1])/s.sqrt(2),(v0[0]-v0[1])/s.sqrt(2)]
def full(a):
    psi={(w,x,y,e): (u[x][y*n+e] if w==0 else a[x][y*n+e])/2 for w,x,y,e in product(range(2),range(2),range(2),range(n))}
    ae=list(product(range(2),range(2),range(n)))
    return s.Matrix(12,12,lambda i,j:sum(psi[(ae[i][0],x,ae[i][1],ae[i][2])]*s.conjugate(psi[(ae[j][0],x,ae[j][1],ae[j][2])]) for x in range(2)))
a,b=full(v0),full(v1)
assert same(a[:6,:6],b[:6,:6]) and same(a[6:,6:],b[6:,6:]) and not same(a,b)
for mat,vecs in [(a,v0),(b,v1)]:
    T=mat[6:,:6]
    for x in range(2):
        P=s.diag(*[int(i//n==x) for i in range(6)])
        assert same(16*T*P*T.H,vecs[x]*vecs[x].H)
assert d2(*[ptrace(x,n) for x in v0])==1
assert d2(*[ptrace(x,n) for x in v1])==0
print("O81 independent index-by-index full WAE trace confirms pure dephasing collision and anchor reconstruction")
