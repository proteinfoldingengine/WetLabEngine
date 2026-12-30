import itertools
import sympy as s
I=s.eye(4)
P=s.diag(1,1,0,0)
E=[s.zeros(4) for _ in range(8)]
for A,(i,j) in zip(E,[(i,j) for i in range(4) for j in range(4) if i//2==j//2]):
    A[i,j]=1

def columns(mats):
    return s.Matrix.hstack(*(m.reshape(16,1) for m in mats))

def dims(V, basis=E, proj=P):
    Q=V.H*proj*V
    return (8-columns([A*Q-Q*A for A in basis]).rank(),
            8-columns([V.H*A*V-A for A in basis]).rank())

def rotation(c,d):
    return s.Matrix([[c,-d],[d,c]])

def lift(U,T):
    V=s.zeros(4)
    for block,ix in [(U,[0,3]),(T,[1,2])]:
        for a,b in itertools.product(range(2),repeat=2):
            V[ix[a],ix[b]]=block[a,b]
    return V

angles=[(1,0),(0,1),(s.Rational(3,5),s.Rational(4,5)),(s.Rational(5,13),s.Rational(12,13))]
R=[rotation(*x) for x in angles]
rho=s.diag(3,1,1,3)/8
rho_u=s.diag(7,1,3,5)/16
X=s.Matrix([[0,1],[1,0]])
rho_x=(I+s.diag(X,-X)/2)/4
counts={}
for a,b in itertools.product(range(4),repeat=2):
    V=lift(R[a],R[b]); assert V.H*V==I and V*rho*V.H==rho
    mult={}; endpoints={}
    for k in (a,b):
        if k<2:
            for ab in ((0,0),(1,1)) if k==0 else ((0,1),(1,0)):
                endpoints[ab]=endpoints.get(ab,0)+1
        else: mult[k]=mult.get(k,0)+1
    expected=sum(x*x for x in endpoints.values())+sum(x*x for x in mult.values())
    c,f=dims(V); assert c==expected and f<=c
    counts[c]=counts.get(c,0)+1
print('16 angle strata; common-algebra dimension counts:',sorted(counts.items()))
V=lift(R[2],R[2]); L=s.diag(1,-1,-1,1); W=L*V
assert L*P==P*L and V.H*P*V==W.H*P*W
assert columns([V.H*A*V for A in E]+[W.H*A*W for A in E]).rank()==8
assert dims(V)==(4,4) and dims(W)==(4,2)
A=s.diag(X,X)
assert V.H*A*V==A and W.H*A*W==-A
assert V*rho*V.H==rho and W*rho*W.H==rho
assert V*rho_x*V.H!=rho_x and W*rho_x*W.H!=rho_x
assert s.trace(rho*A*V.H*A*V)==1 and s.trace(rho*A*W.H*A*W)==-1
print('Same compared algebra: common dimension 4; fixed dimensions 4 vs 2; cross moment +1 vs -1')
for perm in itertools.permutations(range(4)):
    H=I[:,list(perm)]
    for T,expected in [(V,(4,4)),(W,(4,2))]:
        assert dims(H*T*H.H,[H*B*H.H for B in E],H*P*H.H)==expected
H=s.Matrix([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]])/2
for T,expected in [(V,(4,4)),(W,(4,2))]:
    assert dims(H*T*H.H,[H*B*H.H for B in E],H*P*H.H)==expected
print('24 permutations and dense common conjugation passed')
assert dims(I)==(8,8) and dims(s.diag(1,1,-1,-1))==(8,8)
assert dims(L)==(8,4) and L*rho_u*L.H==rho_u
assert V*rho_u*V.H!=rho_u
S=I[:,[1,0,2,3]]; assert S*rho*S.H!=rho
assert (S*rho*S.H).charpoly().as_expr()==rho.charpoly().as_expr()
print('Identity, native-silent sector phase, unequal diagonal and isospectral nonstationary controls passed')
