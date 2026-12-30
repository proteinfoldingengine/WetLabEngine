from itertools import permutations, product
import sympy as S
I=S.I
Q=S.Rational
D=lambda z:S.diag(z,1)
R=lambda c,s:S.Matrix([[c,-s],[s,c]])
A=R(Q(3,5),Q(4,5)); B=R(Q(5,13),Q(12,13))
z=Q(3,5)+I*Q(4,5)
clean=lambda M:M.applyfunc(S.expand_complex).applyfunc(S.simplify)
mod2=lambda a:S.simplify(a*S.conjugate(a))
def edge(g,h,v): return tuple(clean(y*D(v)*x.H) for x,y in zip(g,h))
def coeff(g,h):
    ans=[]
    for x,y in zip(g,h):
        a=y[0,0]*S.conjugate(x[0,0]); b=y[0,1]*S.conjugate(x[0,1]); c=S.simplify(a*S.conjugate(b))
        ans.append((mod2(a)+mod2(b),S.re(c),-S.im(c)))
    return ans
def modtable(E):return tuple(mod2(m[0,0]) for m in E)
def ratio(E):return S.simplify(E[0][0,0]/E[1][0,0])
def dense(E):return all(e!=0 for m in E for e in m)
def candidates(g,h,values):
    cs=coeff(g,h); x,y=S.symbols('x y',real=True)
    sol=S.solve([2*(u*x+v*y)+k-m for (k,u,v),m in zip(cs,values)]+[x*x+y*y-1],(x,y))
    return {S.simplify(a+I*b) for a,b in sol}
g=(A,B); h=(A,B*D(I))
E=edge(g,h,z); F=edge(g,g,z); Fc=edge(g,g,S.conjugate(z))
assert all(dense(e) for e in (g,h,E,F,Fc))
assert S.Matrix([c[1:] for c in coeff(g,h)]).det()!=0
assert candidates(g,h,modtable(E))=={z}
assert S.Matrix([c[1:] for c in coeff(g,g)]).det()==0
assert modtable(F)==modtable(Fc) and ratio(F)!=ratio(Fc)
assert candidates(g,g,modtable(F))=={z,S.conjugate(z)}
for v in [z,S.conjugate(z),I,-I]:
    for g1,g2 in [(g,g),(g,h),(h,g),(h,h)]:
        assert v in candidates(g1,g2,modtable(edge(g1,g2,v)))
        assert len(candidates(g1,g2,modtable(edge(g1,g2,v))))<=2
# Shared left and right gauges preserve the phase coefficient rank and modulus tables.
for u,v in product([1,I,-1,-I],repeat=2):
    gp=tuple(D(u)*m*D(v) for m in g)
    hp=tuple(D(v)*m*D(u) for m in h)
    assert S.Matrix([c[1:] for c in coeff(gp,hp)]).rank()==2
    assert modtable(edge(gp,hp,z*v/u))==modtable(E)
# Actual stationary lifts, identity and native-silent shared phases.
rho=S.diag(Q(3,8),Q(3,8),Q(1,8),Q(1,8)); V=[S.diag(*g),S.diag(*h),S.diag(*F),S.eye(4),S.diag(*([D(I)]*2))]
for m in V:
    assert clean(m*m.H)==S.eye(4) and clean(m*rho*m.H)==rho
native=[S.diag(1,0,1,0),S.Matrix([[0,0,1,0],[0,0,0,0],[1,0,0,0],[0,0,0,0]]),S.Matrix([[0,0,0,0],[0,0,0,1],[0,0,0,0],[0,1,0,0]])]
for a in native: assert clean(V[-1].H*a*V[-1])==a
for perm in permutations(range(4)):
    P=S.eye(4)[:,list(perm)]
    assert clean((P*V[0]*P.T)*(P*rho*P.T)*(P*V[0].H*P.T))==P*rho*P.T
print('rank two determinant:',S.Matrix([c[1:] for c in coeff(g,h)]).det())
print('rank one matched modulus:',modtable(F))
print('distinct cross-block ratios:',ratio(F),ratio(Fc))
print('16 candidate checks; 16 gauge checks; 24 carrier relabelings; exact stationary and silent controls passed')
