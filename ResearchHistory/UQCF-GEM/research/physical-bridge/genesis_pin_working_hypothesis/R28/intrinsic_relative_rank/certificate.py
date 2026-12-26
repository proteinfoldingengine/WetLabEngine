"""Exact lower certificate for the D-weighted relative signed discrepancy.
Run with Python 3 and SymPy. No floating point in the certificate.
See README.md for the reduction, the complex phases and the inequalities.
"""
from math import comb
import sympy as s
if not __debug__:
    raise RuntimeError("Enable assertions")
Q=s.Rational
a,b=Q(9,14),Q(5,14)
tau2=Q(15,49)
tau_lo=Q(55328333517,10**11)
assert tau_lo**2 < tau2 < (tau_lo+Q(1,10**11))**2
eps=Q(14,1000)
# Each interval is in thousandths, all other entries in units of 1e-8.
# [lo, hi], row-major H, l, m, n, L00, L01, L11, alpha.
certificates=[
(0,16,1481443,2925,555062329,-75516,-1099494886,13978,-436683046,65782573,68737,969,300000000),
(16,32,4841654,-62860,555102975,1338258,-1100464985,294243,-436858102,65830316,505950,4155,300000000),
(32,65,8344293,-55320,556066870,2041010,-1104646139,831707,-438158693,66076871,827428,10472,300000000),
(65,160,19039762,-621637,559219887,5340722,-1120595211,4669258,-442051936,67000511,2041527,62317,300000000),
(160,500,44607661,-3936321,579119316,11719658,-1225026452,27347059,-469131563,73012704,5121842,359407,300000000)]
# For one plane coordinate the variables are (R_h,S_h/sqrt(3),R_p).
# For a perpendicular coordinate they are the two entries of S/sqrt(3).
R=s.Matrix([[1,0,0],[0,0,1]])
F=s.Matrix([[0,1,0],[0,0,-Q(3,2)]])
C=R+F
E=R+3*F
t=s.Symbol('t',real=True)
x=s.Matrix([1,-t])
u=s.Matrix([t,1])
den=1+t*t
def positive_matrix(M):
    assert M==M.T
    for n in range(1,M.rows+1):
        assert M[:n,:n].det()>0
def positive_poly(f,lo,hi):
    # Bernstein coefficients on the whole interval, with rational subdivision
    # if needed. Every point is covered, including segment boundaries.
    p=s.Poly(s.expand(f),t,domain=s.QQ)
    n=p.degree()
    assert 0<=n<=4
    for i in range(8):
        q=s.Poly(p.as_expr().subs(t,lo+(hi-lo)*(i+t)/8),t,domain=s.QQ)
        for j in range(n+1):
            assert sum(q.nth(k)*Q(comb(j,k),comb(n,k)) for k in range(j+1))>0
assert 2*a/(24*(a-b))==Q(3,16) and Q(3,13)<Q(1,4)
end=0
for left,right,*data in certificates:
    assert left==end<right
    end=right
    lo,hi=Q(left,1000),Q(right,1000)
    A,B,J,D,l,m,n,r,y,w,alpha=[Q(v,10**8) for v in data]
    H=s.Matrix([[A,B],[J,D]])
    L=s.Matrix([[r,y],[y,w]])
    positive_matrix(L)
    assert alpha>0
    Z=(alpha*s.eye(2)+L).inv()
    P=H*Z*H.T
    G=H.T*Z*H
    plane=l*R.T*R+m*F.T*F+n*(R.T*F+F.T*R)
    plane+=22*R.T*L*R+66*F.T*L*F+21*(R.T*L*F+F.T*L*R)
    positive_matrix(plane-C.T*P*C-E.T*G*E/3)
    positive_matrix(m*s.eye(2)+66*L-3*G)
    target=u.dot(H*x)
    positive_poly(target,lo,hi)
    gap=2*tau_lo*target-(alpha+l*a+m*b/3)*den-24*(a*x.dot(L*x)+b*u.dot(L*u))
    positive_poly(gap,lo,hi)
    rot=s.Matrix([[1,-t],[t,1]])
    M=rot*H*rot.T
    for sg in (1,-1):
        proj2=(M[0,0]-M[1,1])**2+(M[1,0]+sg*M[0,1])**2
        positive_poly(gap**2-2*tau2*eps**2*proj2,lo,hi)
    print('Interval',lo,hi,'passed all matrix and polynomial inequalities.')
assert end==500
print('Certified relative Frobenius discrepancy >',eps)
