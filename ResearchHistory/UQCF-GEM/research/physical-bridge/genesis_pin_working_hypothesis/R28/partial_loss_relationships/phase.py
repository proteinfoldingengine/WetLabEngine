"""Algebraic checks on the phase reduction and both branches of the minimum."""
if not __debug__: raise RuntimeError("Enable assertions")
import sympy as s
I=s.I
def zero(x):
    assert s.simplify(s.expand_complex(x))==0
def sq(x):return x*s.conjugate(x)
def C(a,b):return a+I*b
pr,gr=s.symbols('p g',positive=True)
ar,ai,br,bi,nr,ni,mr,mi=s.symbols('ar ai br bi nr ni mr mi',real=True)
c,d,n,m=C(ar,ai),C(br,bi),C(nr,ni),C(mr,mi)
P=pr*s.Matrix([[1,c],[c.conjugate(),1]])
G=gr*s.Matrix([[1,d],[d.conjugate(),1]])
N=s.Matrix([[0,n],[m,0]])
M=s.Matrix.vstack(P.row_join(N.H),N.row_join(G))
r2=pr*gr*(1-sq(c))*(1-sq(d))
f=sq(n)+sq(m)+2*s.re(c*d*m*n.conjugate())
zero(M.det(method="domain-ge")-pr*gr*(r2-f)-sq(n*m))
zero(s.trace(N.H*P*N*G)-pr*gr*f)
u,v=s.symbols('u v',real=True)
r=C(u,v)
# Two Hermitian directions, assuming c*d = h*r, |r|=1.
h=s.Symbol('h',real=True)
zero(((1+h)*sq(n+r*m)+(1-h)*sq(n-r*m))/2
     -sq(n)-sq(m)-2*s.re(h*r*m*n.conjugate())-(sq(r)-1)*sq(m))
zero(sq(n+m)-sq(n-m)-4*s.re(n.conjugate()*m))
zero(sq(n+I*m)-sq(n-I*m)+4*s.im(n.conjugate()*m))
print('Complex Gram determinant, adjoint product, two powers and phase quadratures passed.')
# A complex case with c=gamma=0 in the reduced geometry only.
A=s.Matrix([[0,I],[s.Rational(1,2),0],[s.sqrt(3)/2,0]])
H=s.eye(3)[:,:2]
T=H.H*A
assert A.rank()==T.rank()==H.rank()==2 and A.H*A==H.H*H==s.eye(2)
assert [s.simplify(sq(T[0,1]+j*T[1,0])) for j in (1,-1,I)]==[s.Rational(5,4),s.Rational(5,4),s.Rational(9,4)]
print('Equal power at two directions and unequal at the third with rank two in the reduced geometry.')
a,b,t=s.symbols('a b t',real=True)
f0=1-a*a-2*a*b*t+(1-b*b)*t*t
t1=a*b/(1-b*b);t2=(1-a)/(1+b)
zero(f0.subs(t,t1)-1+a*a/(1-b*b))
zero(f0.subs(t,t2)-2*t2)
zero((t1-t2)*(1-b*b)-(a+b-1))
zero(1-f0+t*t-(a+b*t)**2)
for c0,d0 in [(0,s.Rational(223,263)),(s.Rational(1,9),s.Rational(223,263)),(s.Rational(4,5),s.Rational(3,4)),(s.Rational(1,4),s.Rational(3,4))]:
    tc=min(t1.subs({a:c0,b:d0}),t2.subs({a:c0,b:d0}))
    value=f0.subs({a:c0,b:d0,t:tc})
    assert 0<=2*tc<=value<=1-c0*c0
    assert bool(value==1-c0*c0)==bool(c0*d0==0)
    print('c,d,t*,s_min =',c0,d0,tc,s.simplify(value))
