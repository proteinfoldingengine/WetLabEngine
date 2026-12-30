"""F16: exact author checks; no sampling. Python 3 / SymPy 1.14.0."""
from collections import Counter
import itertools
import sympy as s

if not __debug__:
    raise RuntimeError('Assertions required')
Q=s.Rational; sq=s.sqrt; I=s.I
counts=Counter()
def simp(x):
    if isinstance(x,s.MatrixBase): return x.applyfunc(lambda z:s.simplify(s.expand(z)))
    return s.simplify(s.expand(x))
def ck(label,a,b):
    d=simp(a-b)
    assert d==(s.zeros(*d.shape) if isinstance(d,s.MatrixBase) else 0),(label,d)
    counts[label]+=1
def pr(v): return v*v.H
def kron(a,b): return s.kronecker_product(a,b)
def trace(a): return s.trace(a)
def old(a): return s.Matrix(3,3,lambda i,j:sum(a[3*k+i,3*k+j] for k in range(3)))
def pointer(a): return s.Matrix(3,3,lambda i,j:sum(a[3*i+k,3*j+k] for k in range(3)))
def matrix_sum(items,dim): return sum(items,s.zeros(dim))

eye=s.eye(3); z,x,u=[eye[:,i] for i in range(3)]; n1=(z+x)/sq(2); n2=(z+x+u)/sq(3)
P0,P1,P2=[eye-pr(v) for v in [z,n1,n2]]
L=P0*P2*P1*P0
O=L.H*L
V=s.Matrix.hstack(x,u)
rows=s.Matrix.vstack(n1.H*(eye-P1)*V,n2.H*(eye-P2)*P1*V,z.H*(eye-P0)*P2*P1*V)
projector=simp(rows*(rows.H*rows).inv()*rows.H)
chi=s.Matrix([sq(3),sq(2),sq(6)])/sq(11)
ck('source',projector,eye-pr(chi))
B0=simp(projector[1:,1:]/trace(projector[1:,1:]))
B1=s.Matrix([[9,-6],[-6,5]])/14
ck('source',B0,s.Matrix([[9,-sq(12)],[-sq(12),5]])/14)
ck('source',B1.multiply_elementwise(s.Matrix([[1,1/sq(3)],[1/sq(3),1]])),s.Matrix([[9,-sq(12)],[-sq(12),5]])/14)
ck('source',trace(B0),1); ck('source',trace(B1),1)
assert B0.det()>0 and B1.det()>0
a,b=Q(9,14),Q(5,14)
F=a*pr(n2)+b*pr(z)
Y0=trace(P0*F); C0=trace(O*F)
ck('source',Y0,Q(3,7)); ck('source',C0,Q(17,168))
ck('source',trace(O*pr(n2)),Q(17,108))
T=s.Matrix.hstack(z,(x+u)/sq(2)); ck('source',T.H*O*T,Q(17,72)*T.H*P0*T)

cols=s.Matrix.hstack(kron(x,n2),kron(u,z)); settled=s.Matrix.hstack(kron(x,z),kron(u,z))
ck('source',cols.H*cols,s.eye(2))
states=[simp(cols*B0*cols.H),simp(cols*B1*cols.H),simp(settled*B0*settled.H)]
for R in states[:2]: ck('source',old(R),F)
ck('source',old(states[2]),pr(z))
qset=[z,x,u,(z+x)/sq(2),(z+u)/sq(2),(x+u)/sq(2),(x+I*u)/sq(2),z/sq(2)+(x+I*u)/2,z/sq(2)+(x+u)/2]

Hs=[]; hs=[]
for R in states[:2]:
    H=simp(Q(3,2)*(pointer(kron(eye,P0)*R)-Y0*pointer(R)))
    c=pointer(R)[1,2]
    ck('contrast-operator',H,s.Matrix([[0,0,0],[0,a*b,-a*c],[0,-a*s.conjugate(c),-a*b]]))
    h=simp(sq(trace(H*H)/2)); Hs.append(H); hs.append(h)
ck('contrast-operator',hs[0],9*sq(29)/196); ck('contrast-operator',hs[1],9*sq(37)/196)
actual=[]
for R in states:
    row=[]; before=old(R)
    for q in qset:
        ck('rays',q.H*q,s.ones(1))
        k=(eye+pr(q))/sq(2); e=simp(k.H*k)
        ck('rays',e,(eye+3*pr(q))/2)
        out=simp(kron(k,eye)*R*kron(k.H,eye)); p=simp(trace(out)); f=simp(old(out))
        ck('rays',p,trace(e*pointer(R)))
        dy=simp(trace(P0*f)-p*trace(P0*before)); dc=simp(trace(O*f)-p*trace(O*before))
        j=simp(trace(kron(pr(z),O)*out)); tx,tu,tz=[simp((v.H*q)[0]*s.conjugate((v.H*q)[0])) for v in [x,u,z]]
        if R==states[2]:
            ck('settled',dy,0); ck('settled',dc,0); ck('settled',j,0); ck('settled',f,p*before)
        else:
            ck('raw-dy',dy,(q.H*Hs[0 if R==states[0] else 1]*q)[0]); ck('raw-dc',dc,Q(17,72)*dy); ck('raw-j',j,Q(17,336)*tx*tz)
            coeff=simp((s.Matrix.hstack(n2,z).H*s.Matrix.hstack(n2,z)).inv()*s.Matrix.hstack(n2,z).H)
            H=simp(coeff*(f-p*before)*coeff.H)
            B=B0 if R==states[0] else B1
            ck('full-carrier',H,B.multiply_elementwise(simp(V.H*e*V).T-p*s.eye(2)))
            if q==z: ck('full-carrier',f,p*before)
            else: assert H!=s.zeros(2)
        row.append((p,dy,j,f))
    actual.append(row)
for row in actual[:2]:
    p,dy,j,f=row[3]; ck('focus',p,Q(55,56)); ck('focus',dy/p,Q(9,77)); ck('focus',j/p,Q(17,1320))
    ck('contrast-not-opening',row[1][2],0); assert row[1][1]>0
    ck('opening-not-contrast',row[7][1],0); assert row[7][2]>0

# Independent integration of the Haar simplex, using t=x+u and r=x/t.
t,r=s.symbols('t r', nonnegative=True)
tx=t*r;tu=t*(1-r);tz=1-t
def integ(poly,start=0,end=1):return simp(s.integrate(s.integrate(s.expand(2*t*poly),(r,start,end)),(t,0,1)))
ck('moments',integ(1),1)
ck('moments',integ(tx),Q(1,3)); ck('moments',integ(tu),Q(1,3)); ck('moments',integ(tz),Q(1,3))
ck('moments',integ(tx*tz),Q(1,12)); ck('moments',integ((tx-tu)**2),Q(1,6))
for R,H,h,expected in zip(states[:2],Hs,hs,[Q(1,2)+3/(28*sq(29)),Q(1,2)-1/(28*sq(37))]):
    delta=simp(trace(pointer(R)*H)/h); dp=(1+delta)/2; dm=(1-delta)/2
    phase_avg_p=(1+3*(dp*tx+dm*tu))/2
    ck('moments',integ(phase_avg_p),1)
    ck('moments',integ(phase_avg_p,Q(1,2),1),expected)
    ck('moments',integ(phase_avg_p,0,Q(1,2)),1-expected)
    ck('moments',h*(integ(tx-tu,Q(1,2),1)-integ(tx-tu,0,Q(1,2))),h/3)
    ck('moments',h*integ(tx-tu),0)
ck('moments',Q(17,336)*integ(tx*tz),Q(17,4032))

# Finite exact design: the three coordinate rays and three quadratic-phase bases.
w=(-1+I*sq(3))/2; ck('design',w**3,1)
rays=[z,x,u]
for h,k in itertools.product(range(3),repeat=2):
    rays.append(simp(s.Matrix([w**((h*i*i+k*i)%3) for i in range(3)])/sq(3)))
for q in rays: ck('design',q.H*q,s.ones(1))
Ps=list(map(pr,rays)); Ks=[(eye+P)/sq(2) for P in Ps]
ck('design',matrix_sum(Ps,3)/12,eye/3); ck('design',matrix_sum([k.H*k for k in Ks],3)/12,eye)
for i,j in itertools.product(range(3),repeat=2):
    A=eye[:,i]*eye[:,j].H
    # Direct channel rather than a moment-identity substitution.
    ck('design-channel',matrix_sum([k*A*k.H for k in Ks],3)/12,Q(7,8)*A+trace(A)*eye/24)
    ck('design-moment',matrix_sum([P*A*P for P in Ps],3)/12,(A+trace(A)*eye)/12)
for R,H,h in zip(states[:2],Hs,hs):
    # Diagonalize H by a transported real basis on x,u.
    cp=sq((h+a*b)/(2*h)); sp=sq((h-a*b)/(2*h))
    U=s.Matrix.hstack(z,cp*x+sp*u,-sp*x+cp*u)
    ck('sharp',U.H*U,eye); ck('sharp',U.H*H*U,s.diag(0,h,-h))
    # Channel covariance plus independently checked coordinate channel certifies the rotated design.
    abschange=0; pmass=0; nonzero=0
    D=simp(U.H*pointer(R)*U)
    for P in Ps:
        dy=simp(trace(s.diag(0,h,-h)*P)); p=simp(trace((eye+3*P)*D)/2)
        abschange+=abs(dy)/12; pmass+=p/12
        if dy!=0: nonzero+=p/12
    ck('sharp',abschange,h/6);ck('sharp',pmass,1);ck('sharp',nonzero,Q(5,24))
    # Direct same-channel computation of the unconditional joint closure and old marginal.
    def N(A):return Q(7,8)*A+trace(A)*eye/24
    unread_joint=s.zeros(9)
    for i,j in itertools.product(range(3),repeat=2):
        unread_joint+=kron(N(eye[:,i]*eye[:,j].H),R[i*3:i*3+3,j*3:j*3+3])
    ck('sharp',trace(kron(pr(z),O)*unread_joint),Q(17,4032))
    ck('sharp',old(unread_joint),F)

# A normalized first-moment-only law with neither recorded scalar consequence.
null=[z,(x+I*u)/sq(2),(x-I*u)/sq(2)]
nk=[(eye+pr(q))/sq(2) for q in null]
ck('null',matrix_sum([v.H*v for v in nk],3)/3,eye)
for R in states[:2]:
    unread=s.zeros(3)
    for k in nk:
        joint=simp(kron(k,eye)*R*kron(k.H,eye));p=simp(trace(joint));f=simp(old(joint));unread+=f/3
        ck('null',trace(P0*(f-p*F)),0);ck('null',trace(kron(pr(z),O)*joint),0)
    ck('null',unread,F)
A=pr(z); assert simp(matrix_sum([v*A*v.H for v in nk],3)/3-(Q(7,8)*A+eye/24))!=s.zeros(3)
for R in states[:2]:
    ck('identity',old(R),F);ck('identity',trace(kron(pr(z),O)*R),0)

# Same completely positive unread channel, but a different Kraus family:
# Weyl averaging is fully depolarizing. Each unitary branch leaves the old state fixed.
Shift=s.Matrix([[0,0,1],[1,0,0],[0,1,0]]); Phase=s.diag(1,w,w**2)
units=[simp(Shift**i*Phase**j) for i,j in itertools.product(range(3),repeat=2)]
weights=[Q(8,9)]+[Q(1,72)]*8
ck('unitary-family',sum(weights),1)
for U in units: ck('unitary-family',U.H*U,eye)
for i,j in itertools.product(range(3),repeat=2):
    A=eye[:,i]*eye[:,j].H
    ck('unitary-family',matrix_sum([v*U*A*U.H for v,U in zip(weights,units)],3),Q(7,8)*A+trace(A)*eye/24)
for R in states[:2]:
    jmass=0
    for v,U in zip(weights,units):
        out=simp(kron(U,eye)*R*kron(U.H,eye)); ck('unitary-family',old(out),F)
        jmass+=v*trace(kron(pr(z),O)*out)
    ck('unitary-family',jmass,Q(17,4032))

# Simultaneous complex re-expression, not a new physical coupling.
Up=s.Matrix([[0,0,I],[1,0,0],[0,-I,0]]); Uc=s.Matrix([[0,1,0],[I,0,0],[0,0,-I]])
ck('covariance',Up.H*Up,eye);ck('covariance',Uc.H*Uc,eye)
for R in states[:2]:
    q=qset[7];k=(eye+pr(q))/sq(2);out=simp(kron(k,eye)*R*kron(k.H,eye));U=kron(Up,Uc)
    Rt=simp(U*R*U.H); kt=(eye+pr(Up*q))/sq(2); outt=simp(kron(kt,eye)*Rt*kron(kt.H,eye))
    ck('covariance',outt,U*out*U.H);ck('covariance',old(outt),Uc*old(out)*Uc.H)
    ck('covariance',trace(kron(pr(Up*z),Uc*O*Uc.H)*outt),trace(kron(pr(z),O)*out))

print('Haar: original increase 1/2+3/(28 sqrt(29)), altered increase 1/2-1/(28 sqrt(37)); signed 0; mean absolute old P0',*[simp(h/3) for h in hs],'; mean absolute closure',*[simp(Q(17,216)*h) for h in hs],'; joint closure 17/4032')
print('Same unread channel in ray family: sharp minimum mean absolute old P0',*[simp(h/6) for h in hs],'; joint closure 17/4032; finite design shift mass 5/24')
print('First moment only: both scalar contrasts zero; different pointer unread channel. Same channel with unitary Kraus family: old stationary each branch, integrated joint closure 17/4032. Settled product and identity controls zero.')
print('Exact assertions by group:',dict(sorted(counts.items())),'total',sum(counts.values()))
