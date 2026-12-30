"""F16/Q02-R28-THIRD-STATE. Exact checks. Run with Python 3 + SymPy, assertions on."""
import sympy as s
if not __debug__:
    raise RuntimeError("Enable assertions")
Q, I, eye, Mat = s.Rational, s.I, s.eye(3), s.Matrix
rho = [Mat([[0,0,0],[0,3,-1],[0,-1,1]])/4,
       Mat([[2,0,-1],[0,0,0],[-1,0,1]])/3,
       Mat([[2,-2,0],[-2,3,0],[0,0,0]])/5]
M = Mat([[8,-2,-3],[-2,9,-2],[-3,-2,5]])/22
D = I*Mat([[0,-2,1],[2,0,-1],[-1,1,0]])/s.sqrt(11)
assert (8*rho[0]+9*rho[1]+5*rho[2])/22 == M
rho += [M+D/2, M-D/2]
def tr(X):
    return s.simplify(X.trace().expand())
def adj(X):
    return X.adjugate().applyfunc(s.expand)
def K(B,i,j):
    return tr(B*rho[i]*B*rho[j])
def P(B,i):
    return K(B,i,i)
def effect(B):
    from itertools import combinations
    assert (B-B.H).applyfunc(s.simplify)==s.zeros(3)
    for C in (B,eye-B):
        for n in range(1,4):
            for ind in combinations(range(3),n):
                assert s.simplify(C.extract(ind,ind).det()) >= 0
def cert(W,c):
    W = W.applyfunc(s.expand)
    assert W.is_hermitian and tr(W)>-c
    T = W+c*eye
    m = tuple(s.expand(T[:j,:j].det()) for j in (1,2,3))
    assert all(x>0 for x in m)
    return (tr(W),m)
def pol(i,k):
    return adj(rho[i]+rho[k])-A[i]-A[k]
A = list(map(adj,rho))
a = [Q(1,8),Q(1,9),Q(2,25)]
assert A[:3] == [s.diag(*[a[i] if i==j else 0 for j in range(3)]) for i in range(3)]
V = -adj(D)
assert V == Mat([1,1,2])*Mat([[1,1,2]])/11
b0 = Q(64485,100000)**2
c0 = Q(7,50)
assert b0/4-Q(1,12)>Q(206,10000) and b0/2-c0>Q(679,10000)
assert b0/4-Q(1,10)>Q(39,10000)
pairs = [(0,1,Q(1,10)),(1,0,Q(1,10)),(2,1,c0)]
for y in (3,4):
    J = A[y]
    assert rho[y].is_hermitian and rho[y].is_positive_definite
    assert -adj(2*(rho[y]-M))==V
    cert(J-sum(A[:3],s.zeros(3))/3-V/8,Q(1,24))
    fixed = cert(2*J-A[0]-A[2]-V/4,Q(1,10))
    if y==3: print('fixed third state',fixed)
    for i,k,c in pairs:
        T = pol(i,k)-pol(y,k)
        record = cert(T-V/2,c)
        assert T == A[i]-J-adj(rho[i]-rho[k])+adj(rho[y]-rho[k])
        mu = s.sqrt(s.simplify(rho[y].det()/rho[y][i,i]))
        assert 0<mu<s.sqrt(a[i]) and s.simplify(mu**2*J.inv()[i,i])==1
        assert b0/2-c-s.sqrt(a[k])*(s.sqrt(a[i])-mu)>Q(26,1000)
        if y==3: print('pair',i,k,'shift',c,'certificate',record)
    for k,d,det,u in [(0,Q(303,968),Q(41,5324),Q(5714,10000)),
                      (1,Q(356,1089),Q(15,2662),Q(5802,10000))]:
        X = rho[y]-rho[k]
        assert tr(X**2)/2==d and abs(s.expand(X.det()))==det
        assert u**3-d*u-det>0
        for C,r in ((Q(2,75),Q(114,10000)),(Q(782,10000),Q(54,1000))):
            assert d+C>(u+r)**2
        if k==1:
            assert d+Q(679,10000)>(u+Q(48,1000))**2
    print('endpoint',y,'spectral, overlap, trace distance and fidelity certificates passed')
# Direct checks of the formulas, including rank three and a nonprojector.
h = Mat([1,-1,0])+(1+I*s.sqrt(7))*Mat([1,1,2])/2
H = (h*h.H).applyfunc(s.expand)
assert H.rank()==1 and tr(H)==14 and all(tr(H*x)==2 for x in rho)
for B in [eye,eye-H/28,eye-H/14,eye-H/28-H.conjugate()/22]:
    effect(B)
    assert len(set(tr(B*x) for x in rho))==1
    Z = adj(B)
    b2 = tr(B*D*B*D)/2
    assert b2==tr(Z*V)>b0
    p = [P(B,i) for i in range(5)]
    assert max(p[:3])-max(p[3:])>Q(206,10000)
    assert max(p[0],p[2])-max(p[3:])>Q(39,10000)
    for y in (3,4):
        for i,k,c in pairs:
            g = K(B,y,k)-K(B,i,k)
            assert g==tr(Z*(pol(i,k)-pol(y,k))) and g>b2/2-c
            dist = tr((B*(rho[i]-rho[k]))**2-(B*(rho[y]-rho[k]))**2)/2
            assert s.simplify(dist-g-(p[i]-p[y])/2)==0
    print('example rank',B.rank(),'mass',tr(B*M),'maximizer',p.index(max(p[:3])))
assert K(eye,3,1)-K(eye,2,1)==Q(47,330)
assert K(eye,3,0)-K(eye,2,0)==-Q(9,220)
# A different third member can tie in overlap even on this family.
t = 21/(33+2*s.sqrt(77))
assert 0<t<1
B = eye-t*H/14
assert s.simplify(K(B,3,2)-K(B,0,2))==0 and P(B,0)-P(B,3)>Q(1,20)
N = Mat([[8,2-4*I,7-4*I],[2+4*I,4,3+4*I],[7+4*I,3-4*I,10]])/20
effect(N)
assert N.rank()==2 and all(tr(N*x)==Q(1,5) for x in rho)
assert tr((N*D)**2)/2==Q(3,275)
assert all(P(N,2)>P(N,i) for i in [0,1,3,4])
assert K(N,3,1)-K(N,2,1)==-Q(3,1760)
assert tr((N*(rho[2]-rho[1]))**2)/2 == Q(89,15000) < tr((N*(rho[3]-rho[1]))**2)/2
print('identity reversal at state 0, exact tie and low-contrast reversal passed')
# Four affinely independent qutrits outside the archived family.
X = s.diag(12,7,1)/20
Y = s.diag(12,4,4)/20
U = s.diag(4,8,8)/20
W = Mat([[2,0,0],[0,9,I],[0,-I,9]])/20
assert all(x.is_positive_definite and tr(x)==1 for x in (X,Y,U,W))
assert Mat.hstack(*[(x-Y).reshape(9,1) for x in (X,U,W)]).rank()==3
assert X*W!=W*X and tr(X**2-Y**2)==Q(9,200)
assert tr(X**2)>max(tr(x**2) for x in (Y,U,W))
for L,overlap,distance in [(U,Q(7,25),Q(2,5)),(W,Q(6,25),Q(1,2))]:
    for x in (X,Y):
        assert tr(x*L)==overlap
        assert (x-L)[0,0]==distance and (L-x)[1:,1:].is_positive_definite
print('outside family: spectral gap 9/200, overlaps 7/25 and 6/25, trace distances 2/5 and 1/2 tied')
