"""Python 3 + SymPy, exact rational and algebraic checks. Run with assertions on."""
from itertools import combinations
from sympy import I, Matrix, eye, Poly, symbols, Rational as Q, oo, sqrt
edges=list(combinations(range(4),2))
H=0*eye(4)
weights=[502,505,508,511,514,517]
for (i,j),w in zip(edges,[502,505,508,511,-514,517]):
    H[i,j]=w*I
    H[j,i]=-w*I
x=symbols("x",real=True)
S=1557699
f=Poly(x**4-S*x**2+606361230864,x)
assert (x*eye(4)-H).det().expand()==f.as_expr()
assert f.count_roots(891,892)==1 and f.count_roots(892,oo)==0 and f.discriminant()!=0
lo,hi=f.refine_root(891,892,eps=Q('1e-20'))
assert 2*lo**2>S
p=[]
for b in (H**2).diagonal():
    low=(b-S+lo**2)/(2*(2*hi**2-S))
    high=(b-S+hi**2)/(2*(2*lo**2-S))
    assert 0<low<high<1 and high-low<Q('1e-15')
    p.append((low,high))
assert all(p[i][1]<p[i+1][0] for i in range(3))
print('Shares', [float(l) for l,h in p])
# Endpoint with the very same distances but no dependence
R=891*eye(4)+H.applyfunc(abs)
assert all(R[:k,:k].det()>0 for k in range(1,5))
# Weighted edge bounds
L=[p[i][0]*p[j][0] for i,j in edges]
U=[p[i][1]*p[j][1] for i,j in edges]
assert Q(511,892)>Q('.534')
assert U[0]<Q('.083')**2
assert p[1][1]<Q('.22561')
assert L[3]>Q('.2700')**2 and L[4]>Q('.3081')**2
assert Q('.534')*Q('.5781')>Q('.22561')+Q('.083')
assert Q('.534')*Q('.2700')>Q('.144')
assert Q('.144')**2-Q('.083')**2>Q('.117')**2
assert Q('.144')+Q('.117')>2*Q('.083')
assert sqrt(U[2])+Q(1,2)-p[1][0]-p[2][0]<Q('.065')
assert sqrt(U[1])+Q(1,2)-p[1][0]-p[3][0]<0
print('Opposite imaginary signs forced above pair threshold 0.534')
# Three real matrices parameterized by weighted AB and AC entries
# bound p by rational midpoints with error below 1e-15
a,b,c,d=[(l+h)/2 for l,h in p]
delta=Q('1e-13')
below=set()
above=set()
for x0,y0 in [('.043','-.020'),('.047','.031'),('-.050','-.065')]:
    r,s=Q(x0),Q(y0)
    entries=[r,s,-a-r-s,d-Q(1,2)-r-s,Q(1,2)-b-d+s,Q(1,2)-c-d+r]
    M=Matrix.diag(a,b,c,d)
    for (i,j),z in zip(edges,entries): M[i,j]=M[j,i]=z
    A=M[:3,:3]-delta*eye(3)
    assert all(A[:k,:k].det()>0 for k in (1,2,3))
    for k,z in enumerate(entries):
        assert abs(z)>delta
        if (abs(z)+delta)**2*hi**2<L[k]*weights[k]**2:below.add(k)
        if (abs(z)-delta)**2*lo**2>U[k]*weights[k]**2:above.add(k)
    if x0=='.043':assert len(below)==6
    print('Real control',x0,y0,[round(float(abs(v)/sqrt(L[k])),6) for k,v in enumerate(entries)])
assert len(above)==len(below)==6
print('Every single exact pair distance is compatible with reality at fixed shares.')
# Six-overlap open margin with any dependence
assert 1-Q('.6')-3*Q('.07')>0
assert Q(502,892)>Q('.53') and Q(517,891)<Q('.67')
print('PASS')
