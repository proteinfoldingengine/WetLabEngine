import sympy as s
from itertools import product
I=s.eye(2); X=s.Matrix([[0,1],[1,0]]); Y=s.Matrix([[0,-s.I],[s.I,0]]); Z=s.diag(1,-1)
pa=[X,Y,Z]; K=s.kronecker_product; E=s.eye(8)
A=K(X,X,X); B=K(Z,X,Z); C=K(Z,Z,X); F=K(X,Z,Z)
S=s.zeros(8)
for i,j,k in product(range(2),repeat=3): S[4*i+2*k+j,4*i+2*j+k]=1
H=(X+Z)/s.sqrt(2); V=K(I,H,H)*S
assert S*S.T==E and V*V.H==E
assert S*A*S.H==A and S*B*S.H==C
assert V*B*V.H==B and V*A*V.H==F
for W in [B-C,A-F]:
    assert W**3==4*W and s.trace(W**2)==16 and s.trace(W)==0
# The odd witness uses unnormalized v,u; squared normalization is exact.
axes=[(1,0,0),(0,1,0),(0,0,1),(s.Rational(3,5),s.Rational(4,5),0),(s.Rational(4,5),0,s.Rational(3,5)),(s.Rational(2,3),s.Rational(2,3),s.Rational(1,3)),(s.Rational(-2,3),s.Rational(1,3),s.Rational(2,3))]
coef=[(s.Rational(a,8),s.Rational(b,8)) for a,b in product(range(-8,9),repeat=2) if abs(a)+abs(b)<=8]
def p(v): return sum((v[i]*pa[i] for i in range(3)),s.zeros(2))
checks=0; witnesses=0
for a,b in coef:
    rho=(E+a*A+b*B)/8
    assert s.trace(rho)==1 and min(1+a+b,1+a-b,1-a+b,1-a-b)>=0
    U=S if abs(a)>=abs(b) else V
    delta=8*(rho-U*rho*U.H)
    q=min(abs(a),abs(b))
    assert s.simplify(s.trace(delta**2)-16*q*q)==0 and delta**3==4*q*q*delta
    checks+=1
    for n in axes:
        assert sum(t*t for t in n)==1
        v=(n[2],0,-n[0]) if n[0] or n[2] else (1,0,0)
        u=(a*v[0],0,b*v[2]); vv=sum(t*t for t in v); uu=sum(t*t for t in u)
        W=K(p(u),X,p(v)); J=K(I,I,p(n))
        assert (J*W*J+W).applyfunc(s.expand)==s.zeros(8) and (W*W-uu*vv*E).applyfunc(s.expand)==s.zeros(8)
        assert s.expand(s.trace(rho*W))==uu and uu>=q*q*vv
        # Dephasing is an algebraic control, not a proposed physical operation.
        sigma=(rho+J*rho*J)/2
        assert (J*sigma*J-sigma).applyfunc(s.expand)==s.zeros(8) and s.expand(s.trace(sigma*W))==0
        witnesses+=1
for U in [S,V,E]:
    for i,j in product(range(8),repeat=2):
        M=s.zeros(8); M[i,j]=1
        assert U.H*(U*M*U.H)*U==M
print(f'coefficient_cases={checks}; exact_witness_cases={witnesses}; matrix_unit_recoveries=192; swap_gap=abs_min/2')
