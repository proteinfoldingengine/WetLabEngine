"""Exact checks for shared R27 edges. Run with SymPy and assertions enabled."""
import contextlib
import io
import sympy as s
if not __debug__:
    raise RuntimeError("Enable assertions")
with contextlib.redirect_stdout(io.StringIO()):
    from overlap_geometry import W, G, M, t
I=s.I
def zero(A):
    return all(s.simplify(q)==0 for q in A)
C=M.inv()*s.eye(3).row_join(-s.ones(3,1))
assert 2*C==s.Matrix([[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])
assert zero(C.T*W*C-G)
for j in range(1,4):
    print('0'+str(j),'squared edge magnitude',s.expand(abs(G[0,j])**2))
R=s.sqrt(s.Rational(3,131))
for i,j in [(1,2),(2,1)]:
    residual=s.factor(W[j,j]-abs(W[i,j])**2/W[i,i])
    assert s.simplify(residual-W[j,j]*(1-(t*R)**2))==0
    print('Shared w'+str(i+4),'lambda',s.factor(20/(20+residual)))
# Real angular parametrization. c=cos(beta-alpha) >= 0, p=cos(alpha+beta).
r,l,c,p=s.symbols('r l c p',real=True)
u=1-r**2
qr=((1+r**2)*c-u*p)/2
imag2=r**2*(1-c**2)
Q=(1+r**2+u*c)/2
assert s.factor(Q**2-(qr**2+imag2)-u*(p+1)*(2*c*(1+r**2)+u*(1-p))/4)==0
m=(2*r-l*(1+3*r))/(2-l*(1-r))
cs=l*(1+m)/(2*(1-l))
gap=(c-l*qr.subs(p,-1))**2+(1-l)**2*imag2-(l*Q+m)**2
assert s.factor(gap-u*(1-l)*(c-cs)**2)==0
assert s.factor(cs.subs(l,2*r/(1+3*r))-r/(1+r))==0
crit=2*r/(1+3*r)
assert s.factor((c-l*qr.subs(p,-1))**2+(1-l)**2*imag2-(l*Q)**2-
                ((1-l)*u*c**2-l*u*c+(1-2*l)*r**2))==0
assert s.factor(((1-l)*u*c**2-l*u*c+(1-2*l)*r**2).subs({c:r/(1+r),l:crit}))==0
print('Sharp square identity and threshold PASS')
ls=20/(20+262*u)
assert s.factor((2*r-ls*(1+3*r))*(20+262*u)-4*(1+r)*(131*r*(1-r)-5))==0
r0=(1-s.sqrt(s.Rational(111,131)))/2
print('Strong edge t threshold',s.N(r0/R,13))
L=s.Rational(5,69)
assert ls.subs(r,R)==L
floor=s.radsimp(m.subs({r:R,l:L}))
print('Archive sharp minimum',floor,s.N(floor,13))
print('Archive angle for opposite residuals',s.N(180*s.acos(1-L*(1+R))/s.pi,13))
# Unmarked reversal on 02. Columns are twice the original pair.
F=s.Matrix([[(1+I*t)*s.sqrt(6),(1-I*t)*s.sqrt(6)],
            [s.sqrt(282-6*t**2),-s.sqrt(282-6*t**2)]])
assert zero(F.T.subs(I,-I)*F-4*G.extract([0,2],[0,2]))
F=F.subs(t,1)
g=(F.H*F)[0,1].expand()
U=s.simplify(F*s.Matrix([[0,g],[g.conjugate(),0]])*F.inv()/abs(g))
assert zero(U.H*U-s.eye(2)) and zero(U-U.H)
assert U[1,0]!=0
k=s.symbols('k',real=True)
a=s.Matrix([1,(k+I*s.sqrt(6))/s.sqrt(276)])
assert s.simplify((a.H*U*a)[0]-s.sqrt(530)*(11*k**2-3246)/73140)==0
assert s.simplify((a.H*U*a)[0].subs(k,s.sqrt(35706)/11))==0
print('Swapped strong pair permits zero PASS')
for lam in (s.Integer(1),20/(20+6*(1-R**2))):
    rho=-(1-lam)/lam
    assert abs(rho)<=1 and 1-lam+lam*rho==0
    print('Other edge zero at residual overlap',rho)
# Equality witness. Use c=cos(beta-alpha), cos(alpha+beta)=-1.
cc=cs.subs({r:R,l:L})
assert 0<cc<1
X=s.sqrt((1-cc)/2)
Y=s.sqrt((1+cc)/2)
v1=Y+I*R*X
v2=Y-I*R*X
central=-(1-R**2)*X**2+(1-L)*v1.conjugate()*v2
tail=L*v1.conjugate()*v2
phase=-central/abs(central)*tail.conjugate()/abs(tail)
assert abs(abs(complex(phase.evalf(24)))-1) < 1.e-13
assert abs(abs(complex((central+phase*tail).evalf(24)))-float(floor))<1.e-13
print("Archive equality witness numerical cross-check PASS")
print("PASS")
