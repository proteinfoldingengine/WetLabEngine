from itertools import permutations, product
import sympy as s
R=s.Rational
h,u,z=[s.eye(3)[:,i] for i in range(3)]
P=lambda x:x*x.H
J=lambda A,B:(A*B+B*A)/2
v=R(3,5)*u+R(4,5)*z
A=h*u.H+u*h.H
B=h*v.H+v*h.H
rays=[P(h),P(R(3,5)*h+R(4,5)*u),P(R(3,5)*h-R(4,5)*u),P(R(4,5)*h+R(3,5)*v),P(R(4,5)*h-R(3,5)*v)]
profile=lambda S,i:tuple(sorted(s.trace(S[i]*S[j]) for j in range(5) if j!=i))
anchor=profile(rays,0)
assert sum(profile(rays,i)==anchor for i in range(5))==1
assert all(profile(rays,i)!=anchor for i in range(1,5))
K=J(A,B)
for perm in permutations(range(5)):
    S=[rays[i] for i in perm]
    i=next(i for i in range(5) if profile(S,i)==anchor)
    H=S[i]
    pairs=[[T for T in S if s.trace(H*T)==w] for w in [R(9,25),R(16,25)]]
    assert [len(x) for x in pairs]==[2,2]
    D,E=[(pair[0]-pair[1])*R(25,24) for pair in pairs]
    for e,f in product([-1,1],repeat=2):
        X,Y=e*D,f*E
        assert s.sign(s.trace(X*Y))*J(X,Y)==K
print('120 permutations x 4 sign choices pass; unique anchor',anchor)
print('relative spectrum',sorted(K.eigenvals()))
assert sorted(K.eigenvals())==[R(-1,5),R(3,5),R(4,5)]
wplus=(u+v)/s.sqrt((u+v).dot(u+v))
wminus=(u-v)/s.sqrt((u-v).dot(u-v))
assert wplus.dot(wminus)==0
assert K*wplus==R(4,5)*wplus and K*wminus==R(-1,5)*wminus
F=s.diag(1,-1,-1)
assert F*K*F==K and F*A*F==-A and F*B*F==-B
rho=[P((h+wplus)/s.sqrt(2)),P((h-wplus)/s.sqrt(2))]
mix=(rho[0]+rho[1])/2
assert s.trace(rho[0]*rho[1])==0 and s.trace(mix**2)==R(1,2)
assert (rho[0]+F*rho[0]*F)/2==mix==(rho[1]+F*rho[1]*F)/2
assert sorted((rho[0]-mix).eigenvals())==[R(-1,2),0,R(1,2)]
assert all(s.trace(rho[0]*P(w))==s.trace(rho[1]*P(w))==s.trace(mix*P(w)) for w in [h,wplus,wminus])
print('relative content orthogonal; anchor phase globally orthogonal, invariant contrast 0; classical mixture distance 1/2')
B0=h*z.H+z*h.H
G=s.diag(1,-1,1)
assert s.trace(A*B0)==0 and G*A*G==-A and G*B0*G==B0
assert G*J(A,B0)*G==-J(A,B0)
print('orthogonal independent-flip control passes; trace alignment undefined')
assert all(s.eye(3)*M*s.eye(3)==M for M in rays+rho+[mix,K])
print('identity preserves all geometry and candidate comparisons; no physical occurrence tested')
