import sympy as s

I, sqrt, R = s.I, s.sqrt, s.Rational
w = (-1 + I*sqrt(3))/2
S = lambda x: s.simplify(s.expand_complex(x))
M = lambda x: x.applyfunc(S)
E = lambda d,i: s.eye(d)[:,i]
abs2 = lambda x: S(x*s.conjugate(x))
inner = lambda x,y: S((x.H*y)[0])

def gram(xs):
    return s.Matrix([[inner(x,y) for y in xs] for x in xs])

def triangle(g):
    return S(g[0,1]*g[1,2]*g[2,0])

def fidelity(ks, x, y):
    return S(sum(abs2(inner(y,k*x)) for k in ks))

def check_channel(ks, xs, ys, expected):
    d = xs[0].rows
    assert M(sum((k.H*k for k in ks),s.zeros(d))) == s.eye(d)
    assert [fidelity(ks,x,y) for x,y in zip(xs,ys)] == [expected]*3
    # Independent density calculation and complete isometric dilation.
    vals = []
    for x,y in zip(xs,ys):
        rho = M(sum((k*x*x.H*k.H for k in ks),s.zeros(y.rows)))
        assert S(s.trace(rho)) == 1
        vals.append(S((y.H*rho*y)[0]))
    assert vals == [expected]*3
    v = s.Matrix.vstack(*ks)
    assert M(v.H*v) == s.eye(d)
    assert gram([v*x for x in xs]) == gram(xs)
    # Reject a scaled non-TP control.
    assert M(sum((k.H*k for k in [ks[0]/2]+ks[1:]),s.zeros(d))) != s.eye(d)
    # Joint relabeling and output-coordinate change leave fidelity unchanged.
    p = s.eye(ys[0].rows)[::-1,:]
    assert [fidelity([p*k for k in ks],xs[j],p*ys[j]) for j in [2,0,1]] == [expected]*3
    return vals

n = [M(s.Matrix([1,w**j])/sqrt(2)) for j in range(3)]
a = [sqrt(R(2,3)),sqrt(R(1,6)),sqrt(R(1,6))]
p = [M(s.Matrix([a[m]*w**(m*j) for m in range(3)])) for j in range(3)]
gn,gp = gram(n),gram(p)
assert S(gn.det()) == 0 and S(gp.det()) == R(1,2)
assert triangle(gn) == -R(1,8) and triangle(gp) == R(1,8)
assert all(abs2(g[i,j]) == (1 if i==j else R(1,4)) for g in [gn,gp] for i in range(3) for j in range(3))
N = [s.Matrix.vstack(x,s.zeros(2,1)) for x in n]+[(E(4,0)+E(4,2))/sqrt(2),(E(4,0)+E(4,3))/sqrt(2)]
eta = (-3+4*I)/5
P = [s.Matrix.vstack(x,s.zeros(1,1)) for x in p]+[sqrt(R(3,8))*E(4,0)+sqrt(R(5,8))*E(4,3),sqrt(R(3,8))*E(4,0)+sqrt(R(5,8))*eta*E(4,3)]
assert all(abs2(g[i,j]) == (1 if i==j else R(1,4)) for g in [gram(N),gram(P)] for i in range(5) for j in range(5))
assert all(S(gram(P).extract(ids,ids).det()) > 0 for ids in __import__('itertools').combinations(range(5),3))
# Discrete Fourier orthogonality and direct vs grouped amplitudes for a complex test matrix.
F=s.Matrix([[w**(j*r) for r in range(3)] for j in range(3)])
assert M(F.H*F) == 3*s.eye(3)
K=s.Matrix([[1+I,2],[3,-I],[2-I,1+2*I]])
D=S(sum(abs2(inner(y,K*x)) for x,y in zip(n,p))/3)
C=S(sum(abs2(a[r]*K[r,0]+a[(r+1)%3]*K[(r+1)%3,1]) for r in range(3))/2)
assert D==C
L=K.H
D2=S(sum(abs2(inner(y,L*x)) for x,y in zip(p,n))/3)
C2=S(sum(abs2(a[r]*L[0,r]+a[(r+1)%3]*L[1,(r+1)%3]) for r in range(3))/2)
assert D2==C2
# Forward upper bound: each coefficient pair has sum of squares <= 5/6.
assert [S(a[r]**2+a[(r+1)%3]**2) for r in range(3)]==[R(5,6),R(1,3),R(5,6)]
K0=s.Matrix([[2,0],[0,1],[0,0]])/sqrt(5)
K2=s.Matrix([[0,2],[0,0],[1,0]])/sqrt(5)
f=R(5,6)
check_channel([K0,K2],n,p,f)
# Reverse upper bound: diagonal dual majorizes each Fourier pair quadratic.
lam=[R(1,3)+sqrt(2)/6,R(1,12)+sqrt(2)/12,R(1,12)+sqrt(2)/12]
for r in range(3):
    t=(r+1)%3
    v=s.Matrix([a[r],a[t]])
    q=M(s.diag(lam[r],lam[t])-v*v.T/2)
    assert q[0,0]>=0 and q[1,1]>=0 and S(q.det())>=0
h=R(1,2)+sqrt(2)/3
assert S(sum(lam))==h and h<1
L0=s.Matrix([[1/sqrt(2),0,0],[0,1,0]])
L2=s.Matrix([[0,0,1],[1/sqrt(2),0,0]])
check_channel([L0,L2],p,n,h)
# Idle control in each original input space, and reset controls.
assert [fidelity([s.eye(2)],x,x) for x in n]==[1]*3
assert [fidelity([s.eye(3)],x,x) for x in p]==[1]*3
for xs,ys in [(n,p),(p,n)]:
    reset=[ys[0]*E(xs[0].rows,i).H for i in range(xs[0].rows)]
    assert M(sum((k.H*k for k in reset),s.zeros(xs[0].rows)))==s.eye(xs[0].rows)
    assert S(sum(fidelity(reset,x,y) for x,y in zip(xs,ys))/3)==R(1,2)
print('five-ray probability tables: identical (off-diagonal 1/4)')
print('matched triple determinants: 0, 1/2; triangles: -1/8, +1/8')
print('forward exact maximum:',f,'; reverse exact maximum:',h)
print('each attained uniformly; TP, direct density, DFT, reverse PSD, isometry, Gram, relabel, identity, reset and non-TP rejection passed')
