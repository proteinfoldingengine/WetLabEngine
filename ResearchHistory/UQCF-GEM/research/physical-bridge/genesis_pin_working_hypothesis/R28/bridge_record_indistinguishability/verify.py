import sympy as s
from itertools import product
I=s.I
Id=s.eye(4)
P=s.diag(1,0,1,0)
rho=s.diag(3,3,1,1)/8

def proj(v):
    v=s.Matrix(v); return v*v.H/(v.H*v)[0]
def block(a,b): return s.diag(a,b)
def zero(M): return all(s.expand(x)==0 for x in M)
def norm2(v): return s.expand((v.H*v)[0])
def choi(A):
    v=s.Matrix(list(A)); return v*v.H

def units(n):
    for i,j in product(range(n),repeat=2):
        e=s.zeros(n); e[i,j]=1; yield e

rays=[(1,0),(0,1),(1,1),(1,-1),(1,I),(1,-I),(3,4)]
qs=[proj(v) for v in rays]
# Arbitrary input vectors here are mathematical probes, not physical additions.
probes=[s.eye(4)[:,i] for i in range(4)]+[s.Matrix([1,0,1,0])/s.sqrt(2),s.Matrix([1,I,1,-I])/2]
counts=dict(orthogonal=0,matrix_units=0,choi=0,near=0,pure_bound=0,conjugation=0)
R=Id-P
for q0,q1 in product(qs,repeat=2):
    Q=block(q0,q1); A=R*Q*P; B=R*(Id-Q)*P
    assert zero(A+B); counts['orthogonal']+=1
    for E in units(4):
        assert zero(A*E*A.H-B*E*B.H); counts['matrix_units']+=1
    assert zero(choi(A)-choi(B)); counts['choi']+=1
    for U in [block(s.diag(1,I),s.eye(2)),block(s.Matrix([[0,1],[1,0]]),s.diag(1,-I))]:
        pp,qq,rr=[U*M*U.H for M in (P,Q,R)]
        aa=rr*qq*pp; bb=rr*(Id-qq)*pp
        assert zero(aa+bb) and zero(U*rho*U.H-rho); counts['conjugation']+=1
for r in [(0,1),(3,4),(4,3),(1,0)]:
    R=block(proj(r),proj(r))
    for q0,q1 in product(qs,repeat=2):
        Q=block(q0,q1); A=R*Q*P; B=R*(Id-Q)*P; D=R*P
        assert zero(A+B-D); counts['near']+=1
        for v in probes:
            a,b=A*v,B*v; x,y=norm2(a),norm2(b); d=norm2(D*v)
            c=s.expand((a.H*b)[0]); real=s.re(c); imag=s.im(c)
            assert s.expand(d-x-y-2*real)==0
            if x*y==0: continue
            t=s.simplify(1-c*s.conjugate(c)/(x*y))
            assert s.simplify(t-(1-(d-x-y)**2/(4*x*y)))<=0
            assert s.simplify(t-d/max(x,y))<=0
            assert s.expand((x+y)**2-4*c*s.conjugate(c)-(2*(x+y)*d-d*d-4*imag*imag))==0
            counts['pure_bound']+=1
# Exact positive bridge, then nonorthogonal rejecting control.
Q=block(proj((1,1)),proj((1,-1)))
R=Id-P; A=R*Q*P; B=R*(Id-Q)*P
assert s.trace(A*rho*A.H)==s.Rational(1,8) and zero(choi(A)-choi(B))
R=block(proj((3,4)),proj((3,4))); A=R*Q*P; B=R*(Id-Q)*P
X=A*rho*A.H; Y=B*rho*B.H
assert s.trace(X)==s.Rational(37,200) and s.trace(Y)==s.Rational(13,200)
assert not zero(choi(A)-choi(B))
Z=s.diag(1,1,0,0)
contrast=s.trace(Z*X)/s.trace(X)-s.trace(Z*Y)/s.trace(Y)
assert contrast==s.Rational(450,481)
print(counts)
print('positive bridge mass=1/8; identical complete maps; nonorthogonal masses=37/200,13/200; sector contrast=450/481')
