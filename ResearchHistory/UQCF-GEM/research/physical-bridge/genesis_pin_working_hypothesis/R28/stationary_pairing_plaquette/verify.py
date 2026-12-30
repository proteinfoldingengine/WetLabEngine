from itertools import product, permutations
import sympy as s
I=s.I
X=s.Matrix([[0,1],[1,0]])
Y=s.Matrix([[0,-I],[I,0]])
Z=s.diag(1,-1)
Id=s.eye(4)
D=s.diag(1,1,-1,-1)
P=(Id+D)/2; Q=(Id-D)/2
S=[s.diag(m,-m) for m in (X,Y,Z)]
assert -I*S[0]*S[1]*S[2]==D
units=[(i,j,s.Integer(1)) for i,j in product(range(4),repeat=2) if i//2==j//2]
def E(i,j):
    M=s.zeros(4); M[i,j]=1; return M
for i,j,c in units:
    block=P if i<2 else Q
    j0=i//2*2
    # matrix units from native sign, central sector and Pauli products
    x=block*S[0]*(1 if i<2 else -1)
    z=block*S[2]*(1 if i<2 else -1)
    diag=(block+z*(1 if i==j0 else -1))/2
    assert E(i,j)==(diag if i==j else diag*x)
perm=(0,2,1,3)
U=sum((E(perm[j],j) for j in range(4)),s.zeros(4))
def alpha(u,t):
    i,j,c=u
    a,b=perm[i],perm[j]
    return (a,b,c*(s.conjugate(t) if a==0 else 1)*(t if b==0 else 1))
def mat(u):
    i,j,c=u; return c*E(i,j)
def moment(word,weights):
    for x,y in zip(word,word[1:]):
        if x[1]!=y[0]: return s.Integer(0)
    if word[-1][1]!=word[0][0]: return s.Integer(0)
    return weights[word[0][0]]*s.prod(x[2] for x in word)
# intrinsic unordered relabeling: uniquely identify hub and each leaf by Gram overlap
h=-(2*S[0]+3*S[1]+6*S[2])/7
F=S+[h]
for order in permutations(range(4)):
    f=[F[k] for k in order]
    hub=next(k for k in range(4) if all(s.trace(f[k]*f[j])!=0 for j in range(4) if j!=k))
    leaves=sorted((j for j in range(4) if j!=hub),key=lambda j:abs(s.trace(f[hub]*f[j])))
    assert [f[j] for j in leaves]==S
print('native matrix units reconstructed; 24/24 unordered relabelings')
for p,q in [(s.Rational(1,2),s.Rational(1,2)),(s.Rational(3,4),s.Rational(3,4)),(s.Rational(3,4),s.Rational(1,4)),(s.Rational(4,5),s.Rational(3,5))]:
    rho=(Id+s.diag(p*Z,-q*Z))/4
    weights=list(rho.diagonal()); assert min(weights)>0
    assert (U*rho*U.H==rho)==(p==q)
    for t in (1,-1,I,-I):
        V=U*s.diag(t,1,1,1)
        assert V.H*V==Id
        for u in units: assert V.H*mat(u)*V==mat(alpha(u,t))
    if p!=q:
        assert len(set(weights))==4
        print(f'unequal {p},{q}: four distinct weights; swap rejected')
        continue
    original=units+[alpha(u,1) for u in units]
    for t in (-1,I,-I):
        V=U*s.diag(t,1,1,1)
        assert V*rho*V.H==rho
        altered=units+[alpha(u,t) for u in units]
        count=0
        for k in (1,2,3):
            for idx in product(range(16),repeat=k):
                assert moment([original[j] for j in idx],weights)==moment([altered[j] for j in idx],weights)
                count+=1
        assert count==4368
        # Hermitian edges in native algebra, with two transported questions.
        A=E(0,1)+E(1,0); B=E(2,3)+E(3,2)
        W=A*(V.H*B*V)*B*(V.H*A*V)
        assert W==t*E(0,0)
        assert s.trace(rho*W)==t*weights[0]
        # exact identity and active silent comparison on all native units
        K=s.diag(1,1,I,I)
        assert K*rho*K.H==rho and K!=Id
        assert all(K.H*mat(u)*K==mat(u) for u in units)
        assert A*B*B*A==s.zeros(4)
        # A simultaneous basis permutation is a passive coordinate change.
        R=sum((E((j+1)%4,j) for j in range(4)),s.zeros(4))
        assert s.trace((R*rho*R.H)*(R*W*R.H))==t*weights[0]
        assert s.trace(rho*W)!=weights[0]  # rejecting 4-factor control
    print(f'balance {p}: 3 x 4368 matched moments through length 3; four-cycle={weights[0]}*phase; identity/silent/covariance controls pass')
print('all exact checks passed')
