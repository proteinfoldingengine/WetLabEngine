"""Frozen exact verifier: Gram-tolerance dual inequalities.
The five certificate matrices are copied from the reviewed f43f967d... lower.py.
No optimization/sampling. Quadratic minima checked at endpoints and (if inside)
the vertex, instead of the original Bernstein certificate implementation.
"""
import sympy as s
if not __debug__:
    raise RuntimeError("Assertions required")
Q=s.Rational
a,b=Q(9,14),Q(5,14)
tau2=Q(15,49)
tau_lo=Q(55328333517,10**11)
assert 0<tau_lo and tau_lo**2<tau2
gamma=Q(37,400)
# If T <=24D+gamma I, anchor inequality gives this bound on sin^2(theta).
sin2=(2*a+gamma)/(24*(a-b))
end=Q(51,100)
assert 0<sin2<end**2/(1+end**2)<1
data=[
(0,16,1481443,2925,555062329,-75516,-1099494886,13978,-436683046,65782573,68737,969,300000000),
(16,32,4841654,-62860,555102975,1338258,-1100464985,294243,-436858102,65830316,505950,4155,300000000),
(32,65,8344293,-55320,556066870,2041010,-1104646139,831707,-438158693,66076871,827428,10472,300000000),
(65,160,19039762,-621637,559219887,5340722,-1120595211,4669258,-442051936,67000511,2041527,62317,300000000),
(160,510,44607661,-3936321,579119316,11719658,-1225026452,27347059,-469131563,73012704,5121842,359407,300000000)]
R=s.Matrix([[1,0,0],[0,0,1]])
F=s.Matrix([[0,1,0],[0,0,-Q(3,2)]])
def pd(A):
    assert A==A.T
    for k in range(1,A.rows+1):
        assert A[:k,:k].det()>0
def minquad(f,t,l,h):
    p=s.Poly(f,t,domain=s.QQ)
    assert p.degree()<=2
    a,b,c=p.nth(2),p.nth(1),p.nth(0)
    y=[p.eval(l),p.eval(h)]
    if a>0 and l<-b/(2*a)<h:
        y.append(c-b*b/(4*a))
    return min(y)
t=s.Symbol("t",real=True)
x,u=s.Matrix([1,-t]),s.Matrix([t,1])
N=1+t*t
prev=0
for left,right,*z in data:
    assert left==prev<right
    prev=right
    l,h=Q(left,1000),Q(right,1000)
    A,B,J,D,ell,m,n,r,y,w,alpha=[Q(v,10**8) for v in z]
    H=s.Matrix([[A,B],[J,D]])
    L=s.Matrix([[r,y],[y,w]])
    pd(L)
    assert alpha>0
    Z=(alpha*s.eye(2)+L).inv()
    P1=H*Z*H.T
    P2=H.T*Z*H
    X=ell*R.T*R+m*F.T*F+n*(R.T*F+F.T*R)
    X+=22*R.T*L*R+66*F.T*L*F+21*(R.T*L*F+F.T*L*R)
    pd(X-(R+F).T*P1*(R+F)-(R+3*F).T*P2*(R+3*F)/3)
    pd(m*s.eye(2)+66*L-3*P2)
    goal=u.dot(H*x)
    assert minquad(goal,t,l,h)>0
    gap=2*tau_lo*goal-(alpha+ell*a+m*b/3+gamma*s.trace(L))*N-24*(a*x.dot(L*x)+b*u.dot(L*u))
    assert minquad(gap,t,l,h)>0
    # Negative control: making the test RHS too large destroys the certificate.
    assert minquad(gap-2*N*s.trace(L),t,l,h)<0
    print("Exact positive matrix and quadratic gap on",l,h)
assert Q(prev,1000)==end
# Controls: no finite-angle cutoff if Gram excess is unbounded; a wrong
# strict gap at the original 0.5 cutoff is not used.
assert (2*a+24)/(24*(a-b))>1
assert (2*a+gamma)/(24*(a-b))>Q(1,5) # original t<=.5 insufficient
print("All complex silent, exact-K candidates require Gram operator defect >",gamma)

