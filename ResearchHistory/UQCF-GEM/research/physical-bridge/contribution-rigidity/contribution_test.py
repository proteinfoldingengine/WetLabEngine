"""Exact certificate. Python 3, SymPy, assertions enabled. No numerical solvers."""
from itertools import combinations
from sympy import I, Matrix, Rational as Q, eye, symbols, Poly, oo, conjugate, re, im
def nums(s): return Matrix([Q(q) for q in s.split()])
edges=list(combinations(range(4),2))
def herm(diag,upper):
    M=Matrix.diag(*diag)
    for (i,j),x in zip(edges,upper):
        M[i,j]=x
        M[j,i]=conjugate(x)
    return M
H=herm([0]*4,[w*I*(-1 if k==4 else 1) for k,w in enumerate(range(502,518,3))])
x=symbols('x',real=True)
S=1557699
f=Poly(H.charpoly(x).as_expr().subs(H.charpoly(x).gen,x),x,domain='QQ')
assert f.as_expr()==x**4-S*x*x+606361230864
assert f.count_roots(891,892)==1 and f.count_roots(892,oo)==0
assert f.discriminant()!=0
lo,hi=f.refine_root(891,892,eps=Q('1e-32'))
m=(lo+hi)/2
# Bound a real rational function at d by a rational midpoint and derivative estimates.
def approx(expr):
    a,b=expr.cancel().as_numer_denom()
    a,b=Poly(a,x,domain='QQ'),Poly(b,x,domain='QQ')
    def err(p):
        return (hi-lo)*sum(abs(c)*892**j for (j,),c in p.diff().terms())
    r=a.eval(m)/b.eval(m)
    y=Q(round(r*10**16),10**16)
    assert abs(a.eval(m)-y*b.eval(m))+err(a)+abs(y)*err(b)<Q('1e-15')*(abs(b.eval(m))-err(b))
    return y
P=(x*eye(4)-H)*(H**2-(S-x**2)*eye(4))/(2*x*(2*x**2-S))
K=P.T.multiply_elementwise(eye(4)+H/x)
p=[approx(K[i,i]) for i in range(4)]
X=Matrix([approx(re(K[i,j]))+I*approx(im(K[i,j])) for i,j in edges])
assert len(set(p))==4 and min(p)>Q('.03')
print('Shares',list(map(float,p)))
T=Matrix([[1,0,I,0,0],[0,1,0,I,0],[-1,-1,-I,-I,0],[-1,-1,0,0,I],[0,1,I,0,-I],[1,0,0,I,I]])
assert T.applyfunc(re).col_join(T.applyfunc(im)).rank()==5
for j in range(5):
    assert herm([0]*4,T[:,j])*Matrix.ones(4,1)==Matrix.zeros(4,1)
centers=[nums(s) for s in ['0 0 0 0 0 1',
'.0235392615476114 .0156062883409857 .0753785564481319 -.148735229053902 -.1006945053658707 2.7769224678950715',
'-.1147999965229757 .0423394583520662 .0463276475228522 .0346128173804785 -.149149701313389 2.8933738013081998']]
def sq(z):return re(z)**2+im(z)**2
r=Q('1e-8')
for n,c in enumerate(centers):
    Y=X+T*c[:5,:]
    L=c[5]
    assert max(sq(y) for y in Y)<1 and max(sq(y) for y in X)<1 and 0<L<3
    F=Matrix([sq(y)-L*sq(z) for y,z in zip(Y,X)])
    J=Matrix(6,6,lambda j,k:2*re(conjugate(Y[j])*T[j,k]) if k<5 else -sq(X[j]))
    inv=J.inv().norm(oo)
    assert inv<1000 and F.norm(oo)<Q('1e-13')
    assert 1000*40*r<Q('.001') and 1000*Q('2e-13')+Q('.001')*r<r
    A=herm(p,Y)[:3,:3]-Q('1e-6')*eye(3)
    assert all(A[:k,:k].det().expand()>0 for k in range(1,4))
    if n:
        assert min(abs(im(conjugate(a)*b)) for a,b in zip(X,Y))>Q('1e-5')
        assert (L-r)*502**2>Q(9,10)**2*892**2
    print('Center',n,'inverse norm',float(inv),'squared scale',float(L),
          'approximate overlaps',[round(float(L)**.5*w/float(m),6) for w in range(502,518,3)])
print('PASS')
