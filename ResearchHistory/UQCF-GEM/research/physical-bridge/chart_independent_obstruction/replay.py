"""Exact two-chart obstruction and independent dense trace-distance replay."""
import sympy as s
import numpy as np
r,t,I=s.sqrt(2),s.sqrt(3),s.I
E=s.eye(3); i,d,j=[E[:,k] for k in range(3)]
P=lambda a:a*a.conjugate().T
op=lambda M:s.Matrix(9,1,list(M))
k=s.kronecker_product
simp=lambda M:M.applyfunc(s.simplify)
checks=0
def ck(a,b):
    global checks
    assert simp(a-b)==s.zeros(*a.shape) if isinstance(a,s.MatrixBase) else s.simplify(a-b)==0,(a,b)
    checks+=1
q=(i+d)/r; n=(i+d+j)/t; K=(E+P(q))/r
v=op((2*P(q)-E/3)/t)
U=s.Matrix([[1,I,0],[-I,-1,0],[0,0,r]])/r
W=k(U,U.conjugate(),U); Z=k(W,U)
ck(U*U,E);ck(U.conjugate().T,U)
ck((q.conjugate().T*U*q)[0],0)
f=k(v,j)
gD=(k(op(d*i.T),j)-k(op(j*i.T),d))/r
gM=(k(op(i*d.T),j)-k(op(j*d.T),i))/r
a=k(v,K*i,n)*(2/s.sqrt(5)); b=k(f,d)
C=s.Matrix([[s.Rational(9,11),-s.sqrt(24/s.Integer(605))],[-s.sqrt(24/s.Integer(605)),s.Rational(2,11)]])
Craw=s.Matrix([[9,-s.sqrt(12)],[-s.sqrt(12),5]])/14
Braw=s.Matrix.hstack(k(v,K*i,n),k(v,K*j,d))
raw=Braw*Craw*Braw.conjugate().T
V=s.Matrix.hstack(a,b)
ck(V.conjugate().T*V,s.eye(2))
ck(s.trace(raw),s.Rational(55,56))
ck(raw*56/55,V*C*V.conjugate().T)
def arr(M):return np.array(M.evalf(),dtype=complex)
def td(A,B):return np.abs(np.linalg.eigvalsh(A-B)).sum()/2
Znum=arr(Z)
exact=[]
for name,g in [('input',None),('D',gD),('M',gM)]:
    if g is not None:
        ck((g.conjugate().T*g)[0],1)
        ck((g.conjugate().T*k(v,K*i))[0],0)
    y=f if g is None else simp(f-2*g*(g.conjugate().T*f)[0])
    ck((y.conjugate().T*y)[0],1)
    overlap=s.simplify((y.conjugate().T*W*y)[0])
    ck(overlap,-s.Rational(1,3) if g is None else 0)
    B=s.Matrix.hstack(a,k(y,d))
    ck(B.conjugate().T*B,s.eye(2))
    O=simp(B.conjugate().T*Z*B)
    ck(O,s.diag(-2*r/45,r/6 if g is None else 0))
    Ap=(s.eye(2)+O)/2; Am=(s.eye(2)-O)/2
    tr=s.simplify(s.trace(C*Am*C*Ap))
    det=s.simplify(C.det()**2*Am.det()*Ap.det())
    dist2=s.simplify(4*(tr+2*s.sqrt(det)))
    expected=2*s.sqrt(68578)/2475+s.Rational(471,605) if g is None else 4*s.sqrt(2017)/825+s.Rational(2357,3025)
    ck(dist2,expected)
    Bnum=arr(B); rho=Bnum@arr(C)@Bnum.conj().T
    dense=td(rho,Znum@rho@Znum.conj().T)
    assert abs(dense-float(s.sqrt(dist2)))<2e-12
    checks+=1
    exact.append(dist2)
    print(name,'TB overlap',overlap,'Gram',O,'D^2',dist2,'D',dense)
# Prove strict gap with rational radical bounds (no floating point).
# sqrt(68578) < 262; sqrt(2017) > 44.
assert 262**2>68578 and 44**2<2017
upper=2*s.Rational(262,2475)+s.Rational(471,605)
lower=4*s.Rational(44,825)+s.Rational(2357,3025)
assert lower>upper
checks+=3
print('pure input D',float(s.sqrt(s.Rational(17,18))),'pure output D',1)
print('pure worst-case error lower bound',float((1-s.sqrt(s.Rational(17,18)))/2))
print('raw worst-case error lower bound',float((s.sqrt(exact[1])-s.sqrt(exact[0]))/2))
print('equal heralded success upper bound',float(1-1/s.sqrt(18)))
print('checks',checks)
