"""Uniform certificate for the complex near-aligned sector. Exact rational intervals."""
import sympy as s
from functools import lru_cache
import root as rr
if not __debug__: raise RuntimeError('Enable assertions')
Q=s.Rational
x,y,j,w,h,d,q,l,c,B,al,u,r,L,m,n,tau=s.symbols(rr.names,real=True)
a,b=rr.a,rr.b
A,Z,Y,k,dl,dm,dn=[Q(i,1000) for i in (325,11,38,21,222,460,394)]
T=Q(1,5)
D,E=s.symbols('D E',real=True)
# Eliminate the constant and conjugate-phase coefficients on the two plane kernels.
C0=Y*y*(-Q(19,2)*x-78*j)-(x+j)*A*h-(x+3*j)*Z*d
C1=Y*(c*h+3*l*d)-(x+j)*Z*h-(x+3*j)*A*d
P0=7*y*l/2
P1=y*c/2
ivals={k:rr.intervals[str(k)] for k in (x,y,j,w,h,d,q,l,c,B,al,u,r,L,m,n,tau)}
@lru_cache(None)
def en(v):
    if v.is_Rational:return rr.I(v)
    if v in ivals:return ivals[v]
    if v.is_Add:return sum(en(z) for z in v.args)
    if v.is_Mul:
        f=rr.I(1)
        for z in v.args:f*=en(z)
        return f
    if v.is_Pow and v.exp.is_Integer:
        if v.exp<0:return 1/en(v.base)**(-v.exp)
        return en(v.base)**v.exp
    raise ValueError(v)
assert en(P0-P1).lo>0 and en(P0+P1).lo>0
ivals[D]=en((P1*C1-P0*C0)/(P0**2-P1**2))
ivals[E]=en((P1*C0-P0*C1)/(P0**2-P1**2))
assert en(r*k-Y**2).lo>0 and en(r).lo>0
def absup(v):
    g=en(v)
    return max(abs(g.lo),abs(g.hi))
base=al+L*a+m*b/3+24*a*r
g0=2*tau-base
g4=-(dl*a+dm*b/3+24*k*a)
diag=absup(A-D)+absup(Z-E)+2*(1+en(B).hi)
off=absup(A-D-Z+E)+absup(Z-E-B)+absup(A-D-1)
assert en(g0).lo>0
for sign in [-1,1]:
    g2=2*tau*(A-D+sign*(Z-E-B))-(base-24*(a-b)*r+dl*a+dm*b/3+24*(k*b-2*Y*(a-b)))
    margin=g2+min(0,en(g4).lo)*T**2-g0*(2*(1-B)*off+off**2*T**2+diag**2)/(2*(1-B)**2)
    assert en(margin).lo>Q(1,50)
# Rigidity of K11 and rank at equality.
assert en(((x+j)*h)**2-((x+3*j)*d)**2).lo>0
assert en(Q(3,2)*x+j).lo>0 and en(Q(9,2)*j+x).lo>0
def forms(t,o):
    G=s.Matrix([[r,Y*t],[Y*t,k*t*t]])
    G1=s.Matrix([[r+al,Y*t*o],[Y*t*s.conjugate(o),k*t*t+al]])
    # U,Z in the h,p columns carry phases exp(-i phi), exp(i phi).
    # H1 is used conjugated for C^* U. H2 is used directly for Z^* (R+3F).
    H1=s.Matrix([[t*(A+o*Z),B],[1,t*(s.conjugate(o)*D+E)]])
    H2=s.Matrix([[t*(o*A+Z),B],[1,t*(D+s.conjugate(o)*E)]])
    I=s.eye(7)
    R=I[[0,4],:]; F=I[[1,4],:]; F[1,4]=-Q(3,2)
    U=I[[5,2],:]; V=I[[6,3],:]
    M=(L+t*t*dl)*R.T*R+(m+t*t*dm)*F.T*F+(n+t*t*dn)*(R.T*F+F.T*R)
    M+=22*R.T*G*R+66*F.T*G*F+21*(R.T*G*F+F.T*G*R)
    M+=U.T*G1*U+3*V.T*G1*V+u*(U.T*V+V.T*U)
    lin=-(R+F).T*H1.conjugate()*U-V.T*H2*(R+3*F)
    M+=lin+lin.H
    O=s.Matrix.vstack((66*G+(m+t*t*dm)*s.eye(2)).row_join(-3*H2.H),(-3*H2).row_join(3*G1))
    return M,O
def positive(M):
    # Round each real and imaginary part on a 1e-7 grid. A row-sum error
    # under 1e-5, then exact leading minors after subtracting that margin.
    def rnd(v):
        a=en(v)
        z=s.floor(a.lo*10**7)
        assert a.hi*10**7-z<2
        return z
    def pair(v):
        a,b=v.as_real_imag()
        return rnd(a)+s.I*rnd(b)
    assert M.rows<=7
    assert all(s.expand(v)==0 for v in M-M.H)
    H=s.zeros(M.rows)
    for i in range(M.rows):
        for j0 in range(i+1):
            v=pair(s.expand(M[i,j0]))
            H[i,j0]=v
            H[j0,i]=s.conjugate(v)
    assert H==H.H
    H-=100*s.eye(M.rows)
    for k0 in range(1,M.rows+1):
        assert H[:k0,:k0].det(method='domain-ge')>0
V1=s.Matrix([[x,j,c,l,0,0,0],[0,0,0,0,y,h,d]])
V2=s.Matrix([[0,w,q,0]])
for o in (1+s.I,-1+s.I):
    for m0,mp,mm,v,idx in zip(forms(0,o),forms(1,o),forms(-1,o),(V1,V2),([0,4],[1])):
        m1=(mp-mm)/2
        m2=(mp+mm)/2-m0
        # m0 kernel equations appear explicitly in root.py.
        test0=(v*m0).xreplace(dict(zip((x,y,j,w,h,d,q,l,c,B,al,u,r,L,m,n,tau),rr.vs)))
        for item in test0:
            assert not s.expand(item) or any(s.expand(item*scale-eq)==0 for scale in [1,2,4,Q(1,3)] for eq in rr.f[7:16])
        vc=v*m1*v.T
        assert all(s.expand(z)==0 for z in vc.diagonal())
        if v.rows==2:
            assert s.expand(vc[0,1]-(C0+P0*D+P1*E)-s.conjugate(o)*(C1+P1*D+P0*E))==0
        e=s.eye(m0.rows)[[i for i in range(m0.rows) if i not in idx],:]
        def scaled(t):
            H=e*(m0+t*m1+t*t*m2)*e.T
            J=e*(m1+t*m2)*v.T
            return H.row_join(J).col_join(J.H.row_join(v*m2*v.T))
        p0,p2=scaled(0),scaled(T)
        for mat in (p0,2*scaled(T/2)-(p0+p2)/2,p2):positive(mat)
print('Near sector: both kernel cancellations, 12 exact positive Bernstein matrices and conjugate corners.')
print('For 0 < t <= 1/5, strict comparison margin > t^2/50 in the scaled support inequality.')
