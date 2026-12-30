"""Adapted source reconstruction from [214] b3c3204. Exact controls, Python 3 + SymPy."""
import json
import sympy as s
R=s.Rational
I=s.eye(3); z,x,u=[I[:,i] for i in range(3)]
P=lambda a:a*a.H
k=s.kronecker_product
def clean(A): return A.applyfunc(s.simplify)
def eq(A,B): assert clean(A-B)==s.zeros(*A.shape), (A,B)
def sc(v): return s.simplify(v)
def tr(A,r): return sc(s.trace(A*r))
def act(A,r): return clean(A*r*A.H)
def old(r): return s.Matrix(3,3,lambda a,b:sc(sum(r[3*i+a,3*i+b] for i in range(3))))
def ptr(r): return s.Matrix(3,3,lambda a,b:sc(sum(r[3*a+i,3*b+i] for i in range(3))))
def poly(A): return [sc(v) for v in A.charpoly().all_coeffs()]
def positive(A):
    eq(A,A.H)
    assert all(sc(A[:i,:i].det())>0 for i in range(1,A.rows+1))
d=(x+u)/s.sqrt(2); n1=(z+x)/s.sqrt(2); n2=(z+x+u)/s.sqrt(3)
Z=P(z); S=I-Z; T=Z+P(d); E=k(S,T)+k(Z,I)
p0=S; p1=I-P(n1); p2=I-P(n2)
K2=clean((I-p2)*p1*p0); L=clean(p0*p2*p1*p0); L2=clean(L.H*L)
eq(K2,n2*u.H/s.sqrt(3))
eq(L2,s.Matrix([[0,0,0],[0,R(1,4),-R(1,6)],[0,-R(1,6),R(5,9)]]))
F=k(Z,K2.H*K2); J0=k(Z,p0); JL=k(Z,L2)
Y0=k(I,p0); W2=k(I,K2.H*K2)
eq(E*(F-W2+(Y0-J0)/6)*E,s.zeros(9))
v=s.Matrix([s.sqrt(3),s.sqrt(2),s.sqrt(6)])/s.sqrt(11)
enc=s.Matrix.hstack(k(z,n1),k(x,n2),k(u,z))
prec=act(enc,(I-P(v))/2)
raw0=act(k(S,I),prec); assert sc(s.trace(raw0))==R(7,11)
raw=raw0/R(7,11)
rho0=old(raw)
eq(rho0,R(9,14)*P(n2)+R(5,14)*Z)
def selected(q):
    a=act(k((I+P(q))/s.sqrt(2),I),raw)
    return clean(a/s.trace(a))
focus=selected((z+x)/s.sqrt(2)); quiet1=selected((x+u)/s.sqrt(2)); quiet2=selected((z+u)/s.sqrt(2))
unread=clean(R(7,8)*raw+k(I/3,rho0)/8)

A=p1-p2

f=(s.sqrt(265)*z+23*x+u)/s.sqrt(795)
control=R(9,110)*k(Z,P(f))+R(101,110)*k(P(x),Z)
eq(E*control,control)
for O in (k(Z,I),J0,JL):
    assert tr(O,focus)==tr(O,control)
assert tr(k(Z,A),control)<0 and tr(F,control)==R(1,29150)

def dist(M):
    return sc(sum(abs(v)*m for v,m in M.eigenvals().items())/2)
M=old(focus)
eq(M,R(9,11)*P(n2)+R(2,11)*Z)
H=p0-p2
g=s.sqrt(R(2,3))
eq(H*H,g**2*T)
eq(M-rho0,R(27,154)*H)
shift=9*s.sqrt(6)/154
assert dist(M-rho0)==shift
assert tr(H,M-rho0)==2*g*shift
assert (tr(p0,M),tr(p2,M),tr(p0,rho0),tr(p2,rho0))==(R(6,11),R(4,33),R(3,7),R(5,21))
assert tr(p0,old(control))!=tr(p0,M)
print('three-mass counterexample and old shift saturation PASS')
V=s.Matrix.hstack(z,d)
eq(12*V.H*A*V,s.Matrix([[-2,s.sqrt(2)],[s.sqrt(2),5]]))
eq(V.H*K2.H*K2*V,s.diag(0,R(1,6)))
j=R(3,55)
for sign,delta in [(1,R(3,110)),(-1,R(1,110))]:
    B=j*P(z/s.sqrt(2)+sign*d)
    N=clean(V.H*(M-B)*V)
    positive(N)
    pair=k(Z,B)+k(P(x),M-B)
    eq(old(pair),M)
    assert tr(k(Z,I),pair)==R(9,110)
    assert tr(J0,pair)==j and tr(JL,pair)==R(17,1320)
    assert tr(k(Z,A),pair)==delta and tr(F,pair)==R(1,110)
print('sharp joint difference [1/110,3/110], response always 1/110 PASS')
assert 3>2*s.sqrt(2)
# A filter with no z from u leaves only n2 under z.
eq(k(Z,I)*focus*k(Z,I),R(9,110)*k(Z,P(n2)))
eq(k(Z,I)*quiet2*k(Z,I),tr(k(Z,I),quiet2)*k(Z,Z))
assert tr(k(Z,A),quiet2)<0 and tr(F,quiet2)==0
print('same raw input, focus and quiet selections have opposite orders PASS')
# Geometry changes with independent nonorthogonal rays.
b=(3*z+x+u)/s.sqrt(11)
K=P(b)*p1*p0
Ab=P(b)-P(n1)
assert s.Matrix.hstack(z,n1,b).det()!=0
assert all((r.H*t)[0]>0 for r,t in [(z,n1),(z,b),(n1,b)])
assert tr(Ab,P(b))==R(3,11) and tr(K.H*K,P(b))==0
assert tr(K.H*K,I)>0
# Generic independent triples: if c has an external component and c.v != 0,
# cancel h.b using an external component while retaining positive A.
a=n1
for b0 in [b,(2*z+x+2*u)/3]:
    v0=(I-P(a))*b0
    h=p0*v0
    outside=a.cross(b0)
    assert (outside.H*h)[0]!=0
    r=b0-outside*(h.H*b0)[0]/(h.H*outside)[0]
    assert (h.H*r)[0].simplify()==0 and tr(P(b0)-P(a),P(r))>0
print('independent rays, positive order with zero response, cancellation PASS')
