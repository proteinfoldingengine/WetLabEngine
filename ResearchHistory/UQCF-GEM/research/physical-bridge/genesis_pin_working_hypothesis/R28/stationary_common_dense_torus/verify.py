import sympy as S
from itertools import permutations
I=S.I
simpl=S.simplify

def M(t,v):
    r=S.sqrt(t*(1-t))
    return S.Matrix([[t*v+1-t,r*(v-1)],[r*(v-1),(1-t)*v+t]])

def cross(A,B,C,D,i,j):
    return simpl(A[i,j]*D[i,j]-B[i,j]*C[i,j])

t,s,x,y,z,v=S.symbols('t s x y z v')
a=lambda t,v: 1+t*(v-1)
b=lambda t,x,y,z: a(t,y)*z*(x-1)+(y-1)*((1-t)*x+t)
assert S.expand(b(t,x,y,z)-b(s,x,y,z)-(t-s)*(x-1)*(y-1)*(z-1))==0
assert S.expand(a(t,x)*a(s,v)-a(s,x)*a(t,v)-(t-s)*(x-v))==0
print('Two symbolic cross-product identities: PASS')
t,s=S.Rational(7,8),S.Rational(5,6)
x,y=I,(-3-4*I)/5; w=simpl(x*y); bad=S.conjugate(w)
A=lambda t:S.Matrix([[S.sqrt(t),-S.sqrt(1-t)],[S.sqrt(1-t),S.sqrt(t)]])
D=lambda z:S.diag(z,1)
for k in (t,s):
    for q in (x,y,w,bad):
        U=M(k,q)
        assert simpl(U*U.H-S.eye(2))==S.zeros(2)
        assert all(simpl(e)!=0 for e in U)
        assert simpl(U-A(k)*D(q)*A(k).H)==S.zeros(2)
    assert all(e!=0 for e in A(k))
    assert simpl(M(k,y)*M(k,x)-M(k,w))==S.zeros(2)
    assert all(simpl(e*S.conjugate(e)-f*S.conjugate(f))==0 for e,f in zip(M(k,w),M(k,bad)))
    assert simpl(M(k,w).det()-M(k,bad).det())!=0
assert simpl(M(t,w).det()/M(s,w).det())==1
assert simpl(M(t,bad).det()/M(s,bad).det())==1
print('Dense good/bad: both block moduli and determinant ratios match; lifts exact')
# Two modulus candidates survive both rank-one equations before membership.
u,h=S.symbols('u h',real=True)
F=lambda k,z:M(k,y)*D(z)*M(k,x)
rows=[]
for k in (t,s):
    f=F(k,u+I*h)[0,0];target=M(k,bad)[0,0]
    eq=S.expand(f*S.conjugate(f)-target*S.conjugate(target)).subs(u*u,1-h*h).expand()
    rows.append(eq)
assert simpl(rows[0]*S.Rational(34,81)-rows[1]*S.Rational(119,320))==0
solutions=S.solve([rows[0],u*u+h*h-1],[u,h]); assert set(solutions)=={(1,0),(S.Rational(253,325),S.Rational(204,325))}
for re,im in sorted(solutions):
    q=re+I*im
    assert all(simpl(e.subs({u:re,h:im}))==0 for e in rows)
    assert any(cross(F(t,q),F(s,q),M(t,bad),M(s,bad),i,j)!=0 for i in range(2) for j in range(2))
print('Rank-one local test: two exact modulus candidates, neither complete-class compatible')
# Invariance: shared left/right phases multiply both sides of each cross product equally.
for q in (1,(253+204*I)/325):
    P,Q=F(t,q),F(s,q); C,E=M(t,bad),M(s,bad)
    for L,R in [(D(I),D(-I)),(D(x),D(y))]:
        for i in range(2):
            for j in range(2):
                assert simpl(cross(L*P*R,L*Q*R,C,E,i,j)-L[i,i]*R[j,j]*cross(P,Q,C,E,i,j))==0
# Relabel the four roles; use transported anchor; triangle phase products invariant in truth value.
for good in (True,False):
    ratios={(1,2):x,(2,3):y,(1,3):w if good else bad}
    def phase(i,j):
        return ratios[i,j] if i<j else S.conjugate(ratios[j,i])
    for p in permutations(range(4)):
        a,b,c=[j for j in p if j!=0]
        assert (simpl(phase(a,b)*phase(b,c)*phase(c,a)-1)==0)==good
print('Shared gauge controls and 48 transported relabelings: PASS')
# Static operator realization on same carrier. All stationary lifts preserve the entire selected density.
rho=S.diag(S.Rational(1,3),S.Rational(1,3),S.Rational(1,6),S.Rational(1,6))
block=lambda a,b:S.diag(a,b)
lifts=[S.eye(4)]+[block(A(t)*D(q),A(s)*D(q)) for q in (1,x,w)]
for U in lifts:
    assert simpl(U*rho*U.H-rho)==S.zeros(4)
    assert simpl(U*U.H-S.eye(4))==S.zeros(4)
E=S.diag(1,0,1,0); P=[simpl(U.H*E*U) for U in lifts]
assert P[0]!=P[1]
H=block(D(I),D(I)); assert H.H*E*H==E and H*rho*H.H==rho
assert simpl(M(t,1)-S.eye(2))==S.zeros(2)
print('Exact density preservation, nonidentical permanent operator images, identity and silent controls: PASS')
