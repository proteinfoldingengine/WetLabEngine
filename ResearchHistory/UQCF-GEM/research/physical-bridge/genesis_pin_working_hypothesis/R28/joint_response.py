"""Adapted source reconstruction from [211] 0cc44f2. Exact controls, Python 3 + SymPy."""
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
# Direct independent matrix-unit expectations and conditional reference contractions.
frame=[k(a,b) for a,b in [(z,z),(z,x),(z,u),(x,z),(x,d),(u,z),(u,d)]]
for a in frame:
    for b in frame:
        m=a*b.H
        assert tr(F,m)==tr(W2,m)-(tr(Y0,m)-tr(J0,m))/6
eq(k(I,T)*(F-J0/6)*k(I,T),s.zeros(9))
# Actual source reconstruction from normalized encoding row frame, not supplied outputs.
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
cases={}
for name,r in dict(precursor=prec,no_writer=raw,focus=focus,quiet_inside=quiet1,quiet_perp=quiet2,complex=selected((z+s.I*x+u)/s.sqrt(3)),unread=unread).items():
    eq(E*r,r)
    a,b,c,h=map(lambda O:tr(O,r),(J0,Y0,W2,F))
    assert h==c-(b-a)/6
    cases[name]=[str(q) for q in (a,b,c,h)]
assert cases['focus'][-1]=='1/110' and cases['unread'][-1]=='1/336'
assert cases['precursor'][-1]=='0' and cases['precursor'][0]=='2/11'
assert tr(JL,prec)==R(1,22)
assert 0<tr(J0,prec)<1 and 0<tr(JL,prec)<1 and 0<tr(W2,prec)<1
assert tr(JL,focus)==R(17,1320) and tr(J0,focus)==R(3,55)
b=s.Matrix.hstack(k(z,x),k(z,u))
def block(r): return clean(b.H*r*b)
def read(m):
    return tuple(tr(b.H*O*b,m) for O in (J0,JL,F))
for name,r in dict(precursor=prec,no_writer=raw,focus=focus,quiet_inside=quiet1,quiet_perp=quiet2,complex=selected((z+s.I*x+u)/s.sqrt(3)),unread=unread).items():
    j,l,g=read(block(r))
    assert (j,l,g)==tuple(tr(O,r) for O in (J0,JL,F))
    assert name=='precursor' or (l==R(17,72)*j and g==j/6)
    print(name,j,l,g)
j=R(3,55)
X=P(s.eye(2)[:,0]); U=s.eye(2)-X; D=P(s.ones(2,1)/s.sqrt(2))
eq(block(focus),j*D); eq(block(prec),R(2,11)*X)
# Full 9x9 coefficient identity, including the off-envelope directions.
C=clean(b.H*JL*b)
eq(C,s.Matrix([[R(1,4),-R(1,6)],[-R(1,6),R(5,9)]]))
for O,Q in [(J0,s.eye(2)),(JL,C),(F,U/3)]:
    eq(O,b*Q*b.H)
t,r,y=s.symbols('t r y',real=True)
m=s.Matrix([[1-t,r+s.I*y],[r-s.I*y,t]])
eqn=72*(tr(C,m)-R(17,72))
assert s.expand(eqn)==1+22*t-24*r
assert s.expand(576*m.det().subs(r,(1+22*t)/24)-(1-2*t)*(530*t-1)+576*y*y)==0
small=P(s.Matrix([23,1])/s.sqrt(530))
for sigma,answer in [(small,R(1,29150)),(D,R(1,110))]:
    density=clean(j*b*sigma*b.H+(1-j)*k(Z,Z))
    assert s.trace(density)==1 and (J0*density).trace()==j
    eq(E*density,density)
    assert tuple(tr(O,density) for O in (J0,JL,F))==(j,R(17,1320),answer)
    assert read(sigma)[2]==answer/j
assert read(X)==(1,R(1,4),0)
assert read(m.subs({t:R(1,2),r:R(11,24),y:0}))[1:]==(R(1,4),R(1,6))
print('focus conditional t endpoints 1/530 and 1/2, joint G 1/29150 and 1/110 PASS')
# Repeatable qubit channels: conditional x unchanged, d sent to either endpoint.
def channel(K,q):
    return clean(sum((act(h,q) for h in K),s.zeros(K[0].rows)))
# Construct directly by isometry d -> (23,1)/sqrt(530) times env (sqrt(265)/23,sqrt(264)/23).
Klo=[s.diag(1,R(1,23)),s.Matrix([[0,1],[0,R(1,23)]])*s.sqrt(R(264,265))]
Kdark=[X,s.Matrix([[0,1],[0,0]])]
Kleak=[x*s.Matrix([[1,0]]),s.sqrt(R(8,9))*x*s.Matrix([[0,1]]),z*s.Matrix([[0,R(1,3)]])]
for K in [Klo,Kdark,Kleak]:
    eq(sum((h.H*h for h in K),s.zeros(2)),s.eye(2))
eq(channel(Klo,X),X); eq(channel(Klo,D),small)
eq(channel(Kdark,D),X); assert read(channel(Kdark,D))[1]==R(1,4)
for q in [X,D]:
    out=channel(Kleak,q)
    assert tr(L2,out)==tr(C,q) and tr(K2.H*K2,out)==0
assert tr(p0,channel(Kleak,D))==R(17,18)
print('repeatable lower instrument, repeatable reset and nonrepeatable leakage PASS')
# Equal marginals, equal spectra, different same-pair answers.
pad=(1-2*j)*k(P(u),Z)
plus=pad+j*(k(Z,P(d))+k(P(x),Z))
minus=pad+j*(k(Z,Z)+k(P(x),P(d)))
eq(ptr(plus),ptr(minus)); eq(old(plus),old(minus))
assert poly(plus)==poly(minus)
for q in (plus,minus):
    eq(E*q,q); assert s.trace(q)==1
assert read(block(plus))==(j,R(17,1320),R(1,110))
assert read(block(minus))==(0,0,0)
print('matched complete marginals and global spectra, joint G 1/110 vs 0 PASS')
# Rephasing and relabeling preserve all three readings on every matrix unit.
W=k(s.Matrix.hstack(x,s.I*u,z),s.Matrix.hstack(s.I*u,z,x))
eq(W.H*W,s.eye(9))
for O in (F,J0,JL):
    eq(W.H*act(W,O)*W,O)
print('joint relabeling and complex covariance PASS')

# Classical three-outcome refinement: the effects, not the output states, fix the record.
for C0 in [C,s.eye(2)-C]:
    positive(C0)
eq(JL+(J0-JL)+(s.eye(9)-J0),s.eye(9))
for m0 in [block(prec),block(focus),block(unread)]:
    mass,closure,_=read(m0)
    weights=[closure,mass-closure,1-mass]
    assert min(weights)>=0 and sum(weights)==1
    for target,expected in [(X,0),(U,mass/3)]:
        assert read((weights[0]+weights[1])*target)[2]==expected
print('same three outcome masses, prepared continuation 0 vs J0/3 PASS')
# General retained weight h: silence means t=0 and real cross term=0.
h=s.symbols('h',real=True)
mleak=s.Matrix([[h-t,r+s.I*y],[r-s.I*y,t]])
assert s.expand(72*(tr(C,mleak)-R(17,72)))==18*h+22*t-24*r-17
assert s.solve(18*h-17,h)==[R(17,18)]
print('conditional leakage necessary for silent focus with preserved closure 1/18 PASS')
