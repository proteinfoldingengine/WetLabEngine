"""Exact checks. Python 3 and SymPy. Run with assertions enabled."""
from itertools import combinations
from sympy import I, Matrix, eye, Poly, symbols, Rational as Q, oo, re, im
edges=list(combinations(range(4),2))
H=0*eye(4)
for (i,j),w in zip(edges,[502,505,508,511,-514,517]):
    H[i,j]=w*I
    H[j,i]=-w*I
x=symbols("x",real=True)
S=1557699
f=Poly(x**4-S*x**2+606361230864,x)
assert (x*eye(4)-H).det().expand()==f.as_expr()
assert f.count_roots(891,892)==1 and f.count_roots(892,oo)==0 and f.discriminant()!=0
# Weighted Gram matrix times a positive denominator at the largest root d
B=((x*eye(4)-H)*(H**2-(S-x**2)*eye(4))).T.multiply_elementwise(x*eye(4)+H)
def nz(z):
    return f.gcd(Poly(z.expand(),x)).count_roots(891,892)==0
assert all(nz(re(B[i,j])) and nz(im(B[i,j])) for i,j in edges)
print('All six weighted overlaps have both parts nonzero at the inherited point.')
lo,hi=f.refine_root(891,892,eps=Q('1e-20'))
assert 2*lo**2>S
p=[]
for b in (H**2).diagonal():
    low=(b-S+lo**2)/(2*(2*hi**2-S))
    high=(b-S+hi**2)/(2*(2*lo**2-S))
    assert 0<low<high<1 and high-low<Q('1e-15')
    p.append((low,high))
assert all(p[i][1]<p[i+1][0] for i in range(3))
print('Distinct inherited shares:', [float(l) for l,h in p])
def cycle(i,j,k):
    U=0*eye(4)
    for a,b in [(i,j),(j,k),(k,i)]:
        U[a,b]=I
        U[b,a]=-I
    assert U.H==U and U*Matrix.ones(4,1)==Matrix.zeros(4,1)
    assert all(U[a,a]==0 and sum(abs(z) for z in U.row(a))==2*(a in [i,j,k]) for a in range(4))
    return U
def vec(U):return Matrix([im(U[a,b]) for a,b in edges])
def absmax(l,h):return max(abs(l),abs(h))
found=[]
for i,j in edges:
    k,l=[a for a in range(4) if a not in (i,j)]
    a,b=p[i]; c,d=p[j]; e,g=p[k]; h,m=p[l]
    s0,s1=a+c,b+d
    test=4*e*h-absmax(2*s0-1,2*s1-1)**2
    if test<=0:continue
    assert a*c*test/(4*s1)>Q('.001')
    U,V,W=cycle(i,k,l),cycle(j,k,l),cycle(i,j,k)
    assert U[i,j]==V[i,j]==0
    assert Matrix.hstack(*map(vec,[U,V,W])).rank()==3
    assert 6*Q('.0001')<Q('.001')
    found.append(str(i+1)+str(j+1))
assert found==['12','13','14','23']
print('Antipodal half-circle possible with any one edge held at zero:',found)
print('PASS')
