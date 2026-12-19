"""Exact R27 pair-span incidence classification. Run with assertions and SymPy."""
from itertools import permutations
import sympy as s
if not __debug__:
    raise RuntimeError("Assertions required")
k=s.Symbol('k')
weights={'S':72-8*k,'A':3*k,'B':5*k}
R=s.Rational
def sign(expr,poly,l,r):
    # The interval isolates one root of the irreducible polynomial.
    n,d=s.fraction(s.cancel(expr))
    p=s.Poly(n*d,k,domain=s.QQ)
    if p.rem(poly).is_zero:return 0
    assert p.count_roots(l,r)==0
    return s.sign(p.eval(l))
ans=[]
for i,j in permutations(weights,2):
    a,b=weights[i],weights[j]
    for f,g,h in [(414,1694,1340),(414,1340,1694),(1340,1694,414)]:
        u,v=R(f,4)/(72-a),R(g,4)/(72-b)
        t=R(f+g-h,8)-u*v
        eq=s.cancel(t**2-u*v*(a-u)*(b-v))
        for factor,_ in s.factor_list(s.fraction(eq)[0],k)[1]:
            p=s.Poly(factor,k,domain=s.QQ)
            for (l,r),_ in p.intervals(eps=R(1,10**18)):
                if r<=0 or l>6:continue
                assert l>0 and r<=6
                if min(sign(x,p,l,r) for x in (a-u,b-v))<0:continue
                if h!=1340 and sign(t,p,l,r)!=0:continue
                L=5184-(2*(f+g-8*u*v)-h) if h==1340 else s.Integer(3844)
                # Certify displayed rounded numbers by exact polynomial signs.
                def rounded(expr):
                    m=round(float(expr.subs(k,l))*10**7)
                    assert all(sign(R(1,2)+e*(10**7*expr-m),p,l,r)>0 for e in (-1,1))
                    return f"{m/10**7:.7f}"
                # Spectrum of the scaled collective projector sum.
                import numpy as np
                e2=6*5184-(3844+2*(4770+3490)+L)
                e3=64*u*v*(72-a-b)
                roots=np.roots([1,-288,float(e2.subs(k,l)),-float(e3.subs(k,l))])
                assert all(np.isreal(roots))
                centers=sorted(round(float(z)*10**5) for z in roots)
                assert min(np.diff(centers))>1
                for index,m in enumerate(centers):
                    for side in (-1,1):
                        z=R(2*m+side,2*10**5)
                        assert sign(z**3-288*z**2+e2*z-e3,p,l,r)==side*(-1)**index
                if sign(L-3844,p,l,r)==0:
                    assert p.monic().as_expr()==k-1 and i+j=='AB'
                ans.append((rounded(k),rounded(L),f"{centers[1]/10**5:.5f}",i+j,f,g,h,sign(L-3844,p,l,r)))
assert len(ans)==6 and sum(z[-1]==0 for z in ans)==1
for row in sorted(ans):print(*row)

# Reference intersections and an exact common-unitary counterexample.
a=s.sqrt(s.Rational(3,2))
x,y,z=s.Matrix([8,a,0]),s.Matrix([0,s.I*a,0]),s.Matrix([0,0,s.sqrt(5)])
M=s.Matrix.hstack(x-y+z,x-y-z,x+y+z,x+y-z)
assert M.rank()==3
for direction,pairs in [(z,[(0,1),(2,3)]),(y,[(0,2),(1,3)]),(x,[(0,3),(1,2)])]:
    for h,j in pairs:
        assert s.Matrix.hstack(M[:,h],M[:,j],direction).rank()==2
assert y.dot(z)==x.dot(z)==0 and x.dot(y)!=0
t=(4*s.sqrt(221)-24*a)/167
assert s.simplify(167*t*t+48*a*t-16)==0 and t>0
U=s.Matrix([[1,-t,0],[0,0,s.sqrt(1+t*t)],[t,1,0]])/s.sqrt(1+t*t)
assert (U.H*U-s.eye(3)).applyfunc(s.simplify)==s.zeros(3)
for idx in range(4):
    col=(U*M)[:,idx]
    assert [s.simplify(s.expand(v*s.conjugate(v))) for v in col]==[R(176,3),5,R(25,3)]
assert 8-t*a>0 and 8*t+a>0
print("Reference intersections z,y,x. Rotated quartet retains only z as a sector line.")
