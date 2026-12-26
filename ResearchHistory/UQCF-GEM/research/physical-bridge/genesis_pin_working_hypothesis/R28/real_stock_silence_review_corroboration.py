"""Targeted independent-review corroboration of 265-N1 with separate 6x6 formula."""
import sympy as S
from itertools import combinations
Q=S.Rational
I=S.eye(3); E=S.eye(6); z,x,u=[I[:,j] for j in range(3)]
eta=1/S.sqrt(3); gp=(1+S.I*S.sqrt(2))/S.sqrt(3); gm=S.conjugate(gp)
G=S.diag(1,22,1,1,1,22)/24; G[1,5]=G[5,1]=7/(8*S.sqrt(3))
def pt(F):return S.Matrix(2,2,lambda i,j:S.simplify(S.trace(F[3*i:3*i+3,3*j:3*j+3])))
def h(q):
    F=I+q*q.H; v=[F[p,i] for i in (1,2) for p in range(3)]
    return S.Matrix(6,6,lambda i,j:S.simplify(S.conjugate(v[i])*v[j]*(1 if i//3==j//3 else eta)))
def val(M,H,B):return S.simplify(S.trace(H*M*S.kronecker_product(B,I)*M.H))
rays=[z,x,u]+[(a+b*c)/S.sqrt(2) for a,c in combinations((z,x,u),2) for b in (1,-1,S.I,-S.I)]
P=E[:,[4,1,0,5,2,3]]
M=P*S.diag(1,gp,gm,1,1,1)
assert pt(M.H*G*M)==S.eye(2)
assert M[:3,[0,3]]==S.zeros(3,2)
a,b=Q(9,14),Q(5,14)
for B,expected in [(S.Matrix([[a,-S.sqrt(3)/7],[-S.sqrt(3)/7,b]]),[(3-3*S.sqrt(3))/14,(-3+3*S.sqrt(3))/14,-3*S.sqrt(2)/14,3*S.sqrt(2)/14]),(S.Matrix([[a,-Q(3,7)],[-Q(3,7),b]]),[(3*S.sqrt(3)-9)/14,(9-3*S.sqrt(3))/14,-3*S.sqrt(6)/14,3*S.sqrt(6)/14])]:
    ds=[S.simplify(val(M,h(q),B)-val(E,h(q),B)) for q in rays]
    assert ds[:11]==[0]*11
    assert all(S.simplify(a-b)==0 for a,b in zip(ds[11:],expected)),(ds,expected)
    print("265-N1 wrong-placement stock differences (alternate-reference):", ds[11:])
B=S.eye(2)/2+S.Matrix([[0,S.I],[-S.I,0]])/3
M=P*S.diag(1,1,1,gp,gm,1)
H=h(rays[13])-h(rays[14])
a,b=val(E,H,B),val(M,H,B)
assert S.simplify(a+2*S.sqrt(3)/3)==0 and S.simplify(b-2*S.sqrt(3)/3)==0
print("Second faithful imaginary probe:",a,b)
print("PASS targeted corroboration; no claim of all phase-placement uniqueness.")

