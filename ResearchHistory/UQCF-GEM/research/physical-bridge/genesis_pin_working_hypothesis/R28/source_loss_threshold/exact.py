"""Exact source-loss controls. Python 3.12 and SymPy 1.14. Run without -O."""
from itertools import permutations, product
import sympy as s
if not __debug__:
    raise RuntimeError("Enable assertions")
K = s.kronecker_product
I, X, Y, Z = s.eye(2), s.Matrix([[0,1],[1,0]]), s.Matrix([[0,-s.I],[s.I,0]]), s.diag(1,-1)
L = [I,X,Y,Z]
E = s.eye(8)
norm = lambda h: s.simplify(sum(abs(a)*m for a,m in h.eigenvals().items())/2)
def spin(h,n):
    w=K(*([Y]*n))
    return w*h.T*w
def even(h,n):
    return (h+spin(h,n))/2
def marg(h,omit):
    # Qubit MSB first. Build the marginal using trace-dual Pauli coefficients.
    out=s.zeros(4)
    for a,b in product(L,repeat=2):
        p=[a,b]
        p.insert(omit,I)
        out+=K(a,b)*s.trace(h*K(*p))/4
    return out
def lift(t,omit):
    def ins(j,u):
        p=[j//2,j%2]
        p.insert(omit,u)
        return 4*p[0]+2*p[1]+p[2]
    w=s.zeros(8)
    for a,b,j in product(range(4),range(4),range(2)):
        w[ins(a,j),ins(b,j)]=t[a,b]/2
    return w
def distances(h):
    return tuple(norm(marg(h,j)) for j in (2,1,0))
def perm(p):
    def ix(x):
        v=[(x>>i)&1 for i in [2,1,0]]
        return sum(v[i]*2**(2-j) for j,i in enumerate(p))
    return s.Matrix.hstack(*(E[:,ix(x)] for x in range(8)))
def inspect(h):
    ms=[even(marg(h,j),2) for j in range(3)]
    assert sum((lift(t,j) for j,t in enumerate(ms)),s.zeros(8))==even(h,3)
    assert norm(even(h,3))>=s.Rational(2,3)
    a,b,c=distances(h)
    assert all(x+s.sqrt(y*y+y*z+z*z)>=s.Rational(2,3) for x,y,z in permutations([a,b,c]))
    tw=sum((K(I,I,u)*h*K(I,I,u).H for u in L),s.zeros(8))/4
    assert tw==lift(marg(h,2),2)
    assert norm(h-tw)>=1-a
    return (a,b,c)
T=sum((K(j,j,I) for j in L[1:]),s.zeros(8))
h=T/6
assert norm(h)==1 and inspect(h)==(1,0,0)
Q=(E-T)/4
assert Q==Q.H and Q*Q==Q and Q.rank()==2 and h==E/6-2*Q/3
# Exact controlled rotations. Rational cosine suffices.
for c in [s.S(1),s.Rational(4,5),s.Rational(1,2),s.Rational(3,10),s.S(0)]:
    r=c*I+s.I*s.sqrt(1-c*c)*X
    u=s.diag(s.eye(4),K(I,r))
    assert u.H*u==E
    f=s.simplify(u*h*u.H)
    a,b,d=inspect(f)
    assert (a,b,d)==((s.S(1)+max(1,2*c))/3,0,0)
    assert marg(f,2)==(K(Z,Z)+c*(K(X,X)+K(Y,Y)))/3
    assert K(I,I,X)*f*K(I,I,X)==f
    print("controlled cos",c,"AB AC BC",a,b,d)
for p in permutations(range(3)):
    v=perm(p)
    assert sorted(inspect(v*h*v.H))==[0,0,1]
    assert sorted(inspect(v*f*v.H))==[0,0,s.Rational(2,3)]
assert norm(f-lift(marg(f,2),2))>0
# Bell supports on AC and BC, with an independent rational unitary on C.
phi=s.Matrix([1,0,0,1])/s.sqrt(2)
def bell(a):
    v=K(I,a)*phi
    return v*v.H
n=0
for u in (I,(3*I+4*s.I*X)/5):
    for a,b in product(L,repeat=2):
        ac,bc=bell(a),bell(u*b)
        assert spin(ac,2)==ac and spin(bc,2)==bc
        P,N=2*lift(ac,1),2*lift(bc,0)
        assert P*P==P and N*N==N and P*N*P==P/4
        # Rank-two lifts; norm() uses HALF trace norm.
        x,y=s.Rational(2,7),s.Rational(3,8)
        assert s.simplify(2*norm((x*P-y*N)/2)-s.sqrt(x*x+x*y+y*y))==0
        n+=1
print("Bell support and opposite-sign norm checks",n)
# Three independent violations of hypotheses.
hide=s.diag(s.eye(4),K(I,X))
paired=K(X,X,I)/4
assert norm(paired)==1 and distances(hide*paired*hide.H)==(0,0,0)
assert distances(s.zeros(8))==(0,0,0) # replacing both states by I/8
assert norm(f)==1 and distances(f)[0]<1 # single-axis symmetry insufficient
assert K(I,I,Z)*f*K(I,I,Z)!=f
print("six permutations, twirl, paired spectrum, erasure and one-axis controls passed")

# Product example after the stronger AC/BC assertion failed in first_stress.
v=s.Matrix([0,1,-1,0])/s.sqrt(2)
z=s.eye(4)[:,0]
w=s.eye(4)-(v-z)*(v-z).H
assert w.H*w==s.eye(4) and w*v==z
f=K(w,I)*h*K(w,I).H
assert distances(f)==(1,s.Rational(2,3),s.Rational(2,3))
assert f==lift(marg(f,2),2) and even(marg(f,1),2)==even(marg(f,0),2)==s.zeros(4)
print("AB-only countercontrol:",distances(f),"both C pair-even parts zero")
