from sympy import Matrix, I, eye, zeros, sqrt, simplify, re, im, Rational
h=Matrix([1,0,0])
a=Matrix([2,1,0])
y=Matrix([1,0,1])
b=Matrix([1,I,I])
z=Matrix([1,-I,I])
zm=Matrix([1,-I,-I])
def proj(v):
    return simplify(v*v.H/(v.H*v)[0])
def realify(v):
    return Matrix([re(v[1]),re(v[2]),im(v[1]),im(v[2])])
def geometry(rays):
    ps=list(map(proj,rays))
    W=Matrix(5,5,lambda i,j:simplify((ps[i]*ps[j]).trace()))
    signatures=[sorted(list(W.row(i))) for i in range(5)]
    assert signatures.count(signatures[0])==1
    Q=eye(3)-ps[0]
    ws=[Q*p*h for p in ps[1:]]
    T=Matrix.hstack(*map(realify,ws))
    effects=[p/4 for p in ps[1:]]
    effects.append(eye(3)-sum(effects,zeros(3)))
    assert sum(effects,zeros(3))==eye(3)
    for E in effects:
        assert E==E.H and E.is_positive_semidefinite
    assert Matrix.hstack(*rays).rank()==3
    return W,T,effects
W,T,E=geometry([h,a,y,b,z])
Wm,Tm,Em=geometry([h,a,y,b,zm])
assert W==Wm
assert T.rank()==4 and Tm.rank()==3
assert T*T.T==Matrix.diag(Rational(4,25),Rational(1,4),Rational(2,9),Rational(2,9))
u=Matrix([0,I,-I])/sqrt(2)
assert Tm.T*realify(u)==zeros(4,1)
def contrast(effects,u):
    plus=(h+u)/sqrt(2)
    minus=(h-u)/sqrt(2)
    D=proj(plus)-proj(minus)
    return simplify(sum(abs(simplify((e*D).trace())) for e in effects)/2)
assert contrast(Em,u)==0
assert contrast(E,u)>0
for rays,expected in [([h,a,y,b,z],4),([h,a,y,b,zm],3)]:
    for order in [(0,4,2,1,3),(0,2,3,4,1)]:
        _,t,_=geometry([rays[i]*[I,-1,1,-I,1][i] for i in order])
        assert t.rank()==expected
for i in range(4):
    assert T[:,[j for j in range(4) if j!=i]].rank()==3
assert Matrix.hstack(realify(a),realify(y)).rank()==2
assert eye(3)*proj(h)*eye(3)==proj(h)
print("equal W, unique anchor, occupied rank 3; real tangent ranks",T.rank(),Tm.rank())
print("original tangent Gram",T*T.T)
print("mirror witness D_class",contrast(Em,u),"original",contrast(E,u))
print("4 deletion, 4 rephase/permutation, positivity/completeness, stationary controls passed")
