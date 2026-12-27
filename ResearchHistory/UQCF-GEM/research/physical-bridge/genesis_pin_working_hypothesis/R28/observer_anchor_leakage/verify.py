import itertools as it
import sympy as S

def eq(A,B):
    return all(S.simplify(x)==0 for x in A-B)

def pt(M,keep):
    if keep=="R":
        return S.Matrix(2,2,lambda i,j:sum(M[2*k+i,2*k+j] for k in range(3))).applyfunc(S.simplify)
    return S.Matrix(3,3,lambda i,j:sum(M[2*i+k,2*j+k] for k in range(2))).applyfunc(S.simplify)

def rho(v):
    return v*v.H

e=[S.eye(6)[:,i] for i in range(6)]
vals=[S.Integer(0),S.Rational(3,5),S.Rational(5,13),1/S.sqrt(2),S.Integer(1)]
phases=[1,-1,S.I,-S.I]
ws=[e[2],e[5],(e[2]+S.I*e[5])/S.sqrt(2)]
count=0
for a,c,z,w in it.product(vals,vals,phases,ws):
    b=S.sqrt(1-a*a)
    v=c*z*e[1]+S.sqrt(1-c*c)*w
    V=S.Matrix.hstack(e[0],v)
    assert eq(V.H*V,S.eye(2))
    plus,minus=a*e[0]+b*v,a*e[0]-b*v
    D=(rho(plus)-rho(minus)).applyfunc(S.simplify)
    R=pt(D,"R")
    expected=2*a*b*c*S.Matrix([[0,S.conjugate(z)],[z,0]])
    assert eq(R,expected)
    assert S.simplify(R.det()+4*a*a*b*b*c*c)==0
    assert S.simplify(S.trace(D*D)-8*a*a*b*b)==0
    for x in (plus,minus):
        assert S.simplify(pt(rho(x),"A")[0,0]-a*a-b*b*c*c)==0
    assert eq(pt(rho(e[0]),"A"),S.diag(1,0,0))
    # Opposite relative phases; a change of basis gauge preserves the physical rays.
    assert eq(rho(a*e[0]+b*S.conjugate(z)*(z*v)),rho(plus))
    count+=1
assert count==300
assert not eq(S.Matrix.hstack(e[0],e[0]).H*S.Matrix.hstack(e[0],e[0]),S.eye(2))
assert not eq(pt(rho((e[0]+e[3])/S.sqrt(2)),"A"),S.diag(1,0,0))
assert eq(pt(rho((e[0]+e[2])/S.sqrt(2))-rho((e[0]-e[2])/S.sqrt(2)),"R"),S.zeros(2))
assert eq(pt(rho((e[0]+e[1])/S.sqrt(2))-rho((e[0]-e[1])/S.sqrt(2)),"R"),S.Matrix([[0,1],[1,0]]))
print("300 exact cases passed; global contrast, population, receiver block, phase gauge, anchor and isometry verified.")
print("4 explicit adverse/endpoint controls passed; stationary identity survives.")
