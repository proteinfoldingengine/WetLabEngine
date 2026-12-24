"""Check conventions on complex test vectors and challenge the phase choice."""
import sympy as s
import near as ne
import root as rr
Q=s.Rational
assert max(s.Poly(z,*rr.vs).total_degree() for z in rr.f)==2
x,y,j,w,h,d,q,l,c,B,al,u,r,L,m,n,tau=[rr.interval(v) for v in rr.vs]
assert 0 < (y*y).lo and Q('.02677')<(y*y).lo<(y*y).hi<Q('.02678')
assert Q('-.12322')<h.lo<h.hi<Q('-.12320')
assert Q('.00574')<(c/h).lo<(c/h).hi<Q('.00576')
assert (3*w*l*(1+(c/h)**2)-(x+3*j+7*y*(c/h)/2)*q).lo>0
assert ((x+j)*(-h)).lo>Q('0.1') and (-(x+3*j)*d).hi<Q('.004')
print('Root lies on the selected radical branch. Rank and nonattainment checks passed.')
# Validate the phase reduction algebraically on complex rows, separately
# from the kernel positivity test. Here t and the phase are rational controls.
I=s.I
p=Q(3,5)+Q(4,5)*I
o=p*p
b0={k:v.lo for k,v in ne.ivals.items()}
def val(M):return M.xreplace(b0).expand()
def real(z):return (z+s.conjugate(z))/2
def tr(A):return s.trace(A)
t=Q(1,7)
A,Z,Y,k=ne.A,ne.Z,ne.Y,ne.k
B,D,E,al,u,r,L,m,n=ne.B,ne.D,ne.E,ne.al,ne.u,ne.r,ne.L,ne.m,ne.n
H=s.conjugate(p)*s.Matrix([[t*(A+o*Z),B*o],[1,t*(D+o*E)]])
G=s.Matrix([[r,Y*t],[Y*t,k*t*t]])
Hphys=s.diag(1,p)*s.Matrix([[1,-t],[t,1]])*H*s.Matrix([[1,t],[-t,1]])*s.diag(1,p).H
assert s.expand(Hphys[1,0]-(1+t*t*(A-D+o*(Z-E-B))))==0
assert s.expand(Hphys[0,1]-(B+t*t*((A-D-1)/o+Z-E)))==0
assert s.expand(p*(Hphys[0,0]-Hphys[1,1])-t*((1-t*t)*(A-D+o*(Z-E))-2*(1+B*o)))==0
for i,M in enumerate(ne.forms(t,o)):
    z=s.Matrix([v+I*(v**2-3) for v in range(1,M.rows+1)])
    if i==0:
        R=s.Matrix([[z[0],z[4]]]);F=s.Matrix([[z[1],-3*z[4]/2]])
        U=s.Matrix([[z[5],z[2]]]);V=s.Matrix([[z[6],z[3]]])
    else:
        R=U=s.zeros(1,2);F=s.Matrix([[z[0],z[1]]]);V=s.Matrix([[z[2],z[3]]])
    U=U*s.diag(s.conjugate(p),p);V=V*s.diag(s.conjugate(p),p)
    W=22*R.H*R+66*F.H*F+21*(R.H*F+F.H*R)
    J=U.H*U+3*V.H*V
    K=(R+F).H*U+V.H*(R+3*F)
    left=(L+ne.dl*t*t)*tr(R.H*R)+(m+ne.dm*t*t)*tr(F.H*F)+2*(n+ne.dn*t*t)*real(tr(R.H*F))
    left+=al*tr(J)+2*u*real(tr(U.H*V))+tr(G*(J+W))-2*real(tr(H.H*K))
    assert val(left-(z.H*M*z)[0])==0
    assert val(left-(z.H*ne.forms(t,s.conjugate(o))[i]*z)[0])!=0
print('Exact complex phase and factor checks passed in both coordinate blocks. Conjugated-phase controls rejected.')
