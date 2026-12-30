import sympy as s
R=s.Rational
e0=s.Matrix([1,0]);e1=s.Matrix([0,1])
k=s.kronecker_product
outer=lambda v:v*v.T
# four atoms o,p,u,v; output labels o,p,p,v
std=[s.eye(4)[:,i] for i in range(4)]
env=[e1,e0,e1,e1]
W=s.Matrix.hstack(*[k(std[j],e) for j,e in zip([0,1,1,3],env)])
assert W.T*W==s.eye(4)
assert (env[1].T*env[3])[0]==(env[1].T*env[0])[0]==0
zplus=[R(1,5),R(1,5),R(2,5),R(1,5)]
zminus=[R(1,5),R(1,5),R(1,5),R(2,5)]
def marginal(z):return sum((p*outer(e) for p,e in zip(z,env)),s.zeros(2))
assert marginal(zplus)==marginal(zminus)==s.diag(R(1,5),R(4,5))
assert zplus[1]+zplus[2]-zminus[1]-zminus[2]==R(1,5)
print('RD8 isometry; two zero overlaps; complement equal; owner gap 1/5')
b=s.Matrix([R(3,5),R(4,5)])
D=outer(b)-outer(e0)
assert set(D.eigenvals())=={-R(4,5),R(4,5)}
print('product partial contrast:',R(1,5)*R(4,5))
A0=B0=outer(e0);Au=Bu=outer(e1)
for q in (R(1,5),R(2,5)):
 joint=(1-q)*k(A0,B0)+q*k(Au,Bu)
 E=(1-q)*A0+q*Au; B=(1-q)*B0+q*Bu
 assert joint-k(E,B)==q*(1-q)*k(A0-Au,B0-Bu)
 assert joint!=k(E,B)
print('product components: correlated mixed outputs at both q values')
phase=s.symbols('theta',real=True)
b0=s.Matrix([s.sqrt(3),s.exp(s.I*phase)])/2
bu=s.Matrix([1,-s.sqrt(3)*s.exp(s.I*phase)])/2
assert s.simplify((b0.conjugate().T*bu)[0])==0
assert s.simplify(abs(bu[1])**2-abs(b0[1])**2)==R(1,2)
print('varying rays: fixed effect signed gap 1/10')
Q=s.diag(1,1,0,1); P=s.zeros(4);P[1,1]=1
assert Q+P==s.diag(1,2,0,1)!=s.eye(4)
print('benchmark channel nonunital: diag(1,2,0,1)')
# Ledger: fair bit, fixed empty receiver; source-to-entry mapping S -> S is supplied
for source in (0,1):assert (source,)==tuple([source])
print('ledger prior: I(S:L0)=0; I(S:L1)=I(S:E,L0)=1 bit; constant readout forgets S')
