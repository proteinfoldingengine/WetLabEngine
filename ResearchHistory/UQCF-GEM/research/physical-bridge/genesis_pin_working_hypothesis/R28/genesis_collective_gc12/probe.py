from sympy import Rational as R, Matrix, sqrt, eye, symbols, factor
e=R(1,100)
h=R(1,2)
r=sqrt(1-h*h)
A=Matrix([1,1,0])/sqrt(2)
B=Matrix([-1,1,0])/sqrt(2)
N=Matrix([0,0,1])
x=r*A+h*N
def det(a,b,c):
    return 1+2*a*b*c-a*a-b*b-c*c
for lo,hi,miss in [(-e,0,e),(0,e,-e),(-e,e,0)]:
    c=(lo+hi)/2
    k=(hi-lo)/(2*h)
    y=c/r*A+sqrt(1-k*k-(c/r)**2)*B+k*N
    assert y.dot(y).simplify()==1
    assert (x.dot(y)-hi).simplify()==0 and (x.dot(y-2*k*N)-lo).simplify()==0
    for j in range(2):
        # one intact triangle with the new base, or both if central deleted
        assert det(x[j],y[j],miss)>R(1,10)
    print(lo,hi,'replacement',miss,'passed')
# third diamond, lift y with t=u/(1+u), adjust underlying Bloch row
u=symbols('u')
yp=(1+u)*y[:2,:]+u*Matrix([1,1])
yz=(u-x[:2,:].dot(yp))/h
assert (x.dot(yp.col_join(Matrix([yz])))-u).simplify()==0
f=factor(yp.dot(yp)+yz**2-1)
print(f)
assert f.subs(u,0)<0<f.subs(u,R(1,1000))
