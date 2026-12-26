from sympy import Matrix, Rational as R, I, sqrt, expand
a=R(4,5)
def G(c, u=a, v=a):
    return Matrix([[1,u,c],[u.conjugate(),1,v],[c.conjugate(),v.conjugate(),1]])
assert G(R(7,25)).rank()==G(R(1)).rank()==2
assert G(R(7,25)).is_positive_semidefinite and G(R(1)).is_positive_semidefinite
assert G(R(6,25)).det()==-R(19,625)
one=G(R(3,5)+I*R(4,5),R(1),R(3,5)+I*R(4,5))
assert (one**2-3*one).applyfunc(expand)==Matrix.zeros(3) and one.trace()==3
x,y=G(R(16,25)+I/5),G(R(16,25)-I/5)
assert x.det()==y.det()==R(56,625) and x.is_positive_definite and y.is_positive_definite
assert ((x-y)/3).eigenvals()=={-R(2,15):1, R(2,15):1, 0:1}
m=R(16,25); r=6*sqrt(2)/25; z=a+I/5; imag=I*R(4,25)
for s in [-1,1]:
    assert expand(G(m+s*r+imag,z,a).det())==0
    assert expand(G(m+s*(r+R(1,100))+imag,z,a).det())==-3*sqrt(2)/625-R(1,10000)
assert R(7,25)<m-r<m+r<1
print("PASS exact interval endpoints, single saturation, hidden phase and fixed adjacent imaginary control")
