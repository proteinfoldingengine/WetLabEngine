"""Exact local checks. Run with assertions enabled and SymPy installed."""
from sympy import Matrix, Rational as rat, expand, symbols, factor
s,t=symbols('s t')
for sign in [-1,1]:
 for z in [rat(0),sign*rat(3,64)]:
    c=(1-z*z)/(1+z*z)
    h=2*z/(1+z*z)
    assert 640*c+30*sign*h==640
    a=Matrix([sign*(-384-30*c),-640*h+30*sign*c])
    b=Matrix([sign*(-384+30*c),640*h-30*sign*c])
    assert Matrix.hstack(a,b).det()!=0
    m,n=-a[1]/a[0],-b[1]/b[0]
    x=(m*(s-t)+n*(s+t))/2
    w=(m*(t-s)+n*(s+t))/2
    def form(x,y):return expand(-354*x*x-60*x*y+670*y*y)
    f,g=form(x,s),form(w,t)
    C=Matrix([[p.coeff(s,i).coeff(t,3-i) for i in range(4)]
              for p in map(expand,[s*f,t*f,s*g,t*g])])
    assert C.det()!=0
    U,V=[(f+g).subs({s:1,t:k}) for k in [-1,1]]
    assert min(U,V)>0
    d=f.coeff(s,2)-g.coeff(s,2)
    assert d!=0 and expand(f-g-d*(s*s-t*t))==0
    print(sign,z,'slopes',m,n,'sum at diagonals',U,V,'difference',d)

# Break the equality of the four shares by moving both phases of ray 1 near the equal example.
from sympy import I, conjugate, simplify
u=symbols('u',real=True)
X=(1+I*u)/(1-I*u)
M=Matrix([[1,1,1,1],[1,X,I,I],[1,-(1+2*I*u)/(1-2*I*u),1,-1]])
D=[]
for j in range(4):
    v=M.copy()
    v.col_del(j)
    d=v.det()
    D.append(simplify(d*conjugate(d)).cancel())
print('squared minors after common row rescaling',D)
print('shares',[factor(d/sum(D)) for d in D])
slopes=[simplify((d/sum(D)).diff(u).subs(u,0)) for d in D]
print('share derivatives',slopes)
assert slopes==[rat(-1,4),rat(1,4)]*2
for i,j in [(0,2),(1,3)]:
    delta=factor((D[i]-D[j])/sum(D))
    assert delta!=0
    print(i,j,delta)
