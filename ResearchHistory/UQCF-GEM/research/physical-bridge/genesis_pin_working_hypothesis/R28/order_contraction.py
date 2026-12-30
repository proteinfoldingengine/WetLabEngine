"""F16, reconstruction adapted from [212] 3f340b44. Exact controls, Python 3 + SymPy."""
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

X=P(x); D=P(d); U=P(u); C=L2
A=p1-p2
w=(z+x-2*u)/s.sqrt(6)
eq(U-A,P(w))
eq(3*F-k(Z,A),k(Z,P(w)))
assert tr(A,P(n2))==R(1,3) and tr(A,P(n1))==-R(1,3)
for q in (prec,raw,focus):
    print('marginal A, joint A, joint response:',tr(A,old(q)),tr(k(Z,A),q),tr(F,q))
assert tr(k(Z,A),focus)==3*tr(F,focus)==R(3,110)
assert tr(A,old(raw))>0 and tr(F,raw)==0
assert tr(A,X)==-R(1,6) and tr(A,D)==R(5,12)
# Single injective replacement mixture, on the old carrier only
e=s.symbols('e',positive=True)
B=P((z-x)/s.sqrt(2))
assert tr(A,B)==tr(U,B)==0
mix=lambda M:e*M+(1-e)*B*s.trace(M)
eq(mix(X)-mix(D),e*(X-D))
for O in (p0,p1,p2,A,C,U):
    assert sc(tr(O,mix(X)-mix(D))-e*tr(O,X-D))==0
assert tr(A,mix(X))==-e/6 and tr(A,mix(D))==5*e/12
assert tr(U,mix(D))/3==e/6
print('strict within-state signs and all same-effect pair orders survive contraction PASS')
# Pinching in the three closure eigenspaces
gap=s.sqrt(265)/36
lo=(29-s.sqrt(265))/72
H=clean((C-lo*S)/gap)
Q=[Z,H,S-H]
for i,M in enumerate(Q):
    eq(M.H,M); eq(M*M,M); assert tr(I,M)==1
    for N in Q[:i]: eq(M*N,s.zeros(3))
def dephase(M):
    return clean(sum((h*M*h for h in Q),s.zeros(3)))
for O in (I,S,C,*Q): eq(dephase(O),O)
eq(dephase(X-D),(2*H-S)/(2*s.sqrt(265)))
assert sc(tr(C,X-D))==R(1,72)
# gap is sqrt(265)/36, so (1/72)/gap=1/(2sqrt(265)).
assert R(1,1060)<R(1,18)
print('P0 and closure fixed universally, sharp distance 1/(2sqrt(265)) PASS')
assert tr(p1,D-X)==R(1,4) and tr(p2,X-D)==R(1,3)
assert R(1,16)>R(1,18)
print('individual projectors, exact conditional gaps 1/4 and 1/3 PASS')
