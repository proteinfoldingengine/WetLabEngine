"""Exact rational certificate for the four-state example. Python 3, SymPy."""
from itertools import combinations
from sympy import I, Matrix, eye, Poly, symbols, Rational as Q, oo, sqrt
edges=list(combinations(range(4),2))
H=0*eye(4)
for (i,j),w in zip(edges,[502,505,508,511,-514,517]):
    H[i,j]=w*I
    H[j,i]=-w*I
x=symbols("x")
S=1557699
f=Poly(x**4-S*x**2+606361230864,x)
assert (x*eye(4)-H).det().expand()==f.as_expr()
assert f.count_roots(891,892)==1 and f.count_roots(892,oo)==0 and f.discriminant()!=0
lo,hi=f.refine_root(891,892,eps=Q('1e-20'))
# p_i = ((H^2)_ii - S + d^2)/(2(2d^2-S)), d largest root.
assert 2*lo**2>S
P=[]
for b in (H**2).diagonal():
    L=(b-S+lo**2)/(2*(2*hi**2-S))
    U=(b-S+hi**2)/(2*(2*lo**2-S))
    assert Q('.03')<L<U<1 and U-L<Q('1e-15')
    P.append((L,U))
assert all(P[i][1]<P[i+1][0] for i in range(3))
print('Shares', [float(l) for l,h in P])
# Real alternating four-cycle and imaginary directed triangle in local order i,j,k,l
A=Matrix([[0,1,-1,0],[1,0,0,-1],[-1,0,0,1],[0,-1,1,0]])
B=I*Matrix([[0,1,-1,0],[-1,0,1,0],[1,-1,0,0],[0,0,0,0]])
for D in A,B:
    assert D==D.H and D*Matrix.ones(4,1)==Matrix.zeros(4,1)
    assert all(D[i,i]==0 and sum(abs(z) for z in D.row(i))<=2 for i in range(4))
assert A[0,1]==1 and B[0,1]==I
found=[]
def abs_interval(l,h):
    assert l*h>0
    return min(abs(l),abs(h)), max(abs(l),abs(h))
for i,j in edges:
    k,l=[a for a in range(4) if a not in (i,j)]
    a,b=P[i]; c,d=P[j]; e,g=P[k]; h,m=P[l]
    s0,s1=a+c,b+d
    D0,D1=abs_interval(2*s0-1,2*s1-1)
    test0,test1=4*e*h-D1**2,4*g*m-D0**2
    name=str(i+1)+str(j+1)
    if test0>0:
        # determinant of the i,j,k block at the center
        assert a*c*test0/(4*s1)>Q('.001')
        # all other entries exceed .005 in modulus
        assert D0/2>Q('.005')
        for r0,r1 in [(e,g),(h,m)]:
            assert min(a,c)*abs_interval(1-2*r1,1-2*r0)[0]/(2*s1)>Q('.005')
        assert 4*Q('.0001')<Q('.001')
        found.append(name)
        print(name,'zero center and loop certified')
    else:
        assert test1<0 and D0>2*sqrt(g*m)
        L=(D0-2*sqrt(g*m))/(2*sqrt(b*d))
        U=(D1-2*sqrt(e*h))/(2*sqrt(a*c))
        target={'24':Q('.15328131'),'34':Q('.43693360')}[name]
        assert L>target-Q('.00000001') and U<target+Q('.00000001')
        print(name,'strict lower bound, rounded',float(target))
assert found==['12','13','14','23']
# Winding of oriented triples as a function of available edge windings
C=Matrix([[1,-1,0,1],[0,1,-1,0],[-1,0,1,0],[0,0,0,-1]])
assert C.rank()==3 and abs(C.extract([0,1,3],[0,1,3]).det())==1
print('PASS')
