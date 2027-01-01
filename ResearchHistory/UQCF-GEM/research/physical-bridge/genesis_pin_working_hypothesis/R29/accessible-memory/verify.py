"""Supplement E. Python 3.12, NumPy 2.3, SymPy 1.14. No network or random data."""
from itertools import combinations, product
import numpy as np
import sympy as sp

if not __debug__:
    raise RuntimeError("Enable assertions")
I = np.eye(4, dtype=complex)
U = np.eye(16)
def e(i,j): return np.outer(I[i], I[j])
def adj(x): return x.conj().T
def close(x,y): np.testing.assert_allclose(x,y,rtol=0,atol=2e-11)
def d(x): return abs(np.linalg.eigvalsh(x)).sum()/2
def rank(x):
    s = np.linalg.svd(x,compute_uv=False)
    assert not np.any((s>1e-10)&(s<1e-6))
    return int(sum(s>=1e-6))
def units(z):
    a = [e(0,1),e(1,2),e(2,3),z*e(3,0)]
    return [h+adj(h) for h in a]
def probes(H): return [(I+s*h)/4 for h in H for s in [1,-1]]
def involutions(H): return [H[j]+s*H[j+2] for j in [0,1] for s in [1,-1]]
def support_constraints(delta):
    # Necessary equations P+ M P- = P- M P+ = 0 in column-vector convention.
    w,V = np.linalg.eigh(delta)
    p,n = V[:,w>1e-10],V[:,w< -1e-10]
    return np.vstack([np.kron(n.T,adj(p)),np.kron(p.T,adj(n))])

def check_channel(K,H,z,t,leaks,full):
    def phi(x): return sum(k@x@adj(k) for k in K)
    def comp(x): return np.array([[np.trace(k@x@adj(l)) for l in K] for k in K])
    close(sum(adj(k)@k for k in K),I)
    close(phi(I),I)
    assert rank(np.stack([k.ravel() for k in K]))==len(K)
    for h in H:
        close(phi(h),t*h)
        assert (np.linalg.norm(comp(h))>1e-8)==leaks
    W = e(1,0)+e(2,1)+e(3,2)+np.conj(z)*e(0,3)
    R = e(1,0)+e(0,1)+z*e(3,2)+z*e(2,3)
    close([R@h@adj(R) for h in H],[H[0],H[3],H[2],z*z*H[1]])
    # Choi invariance on a generating set.
    V = np.stack([k.ravel() for k in K],axis=1)
    for g in [W,R]+[I-2*e(j,j) for j in range(4)]:
        w = np.kron(g,g.conj())@V
        assert (np.linalg.norm(w@adj(w)-V@adj(V))<1e-9)==(g is not R or full)

def thresholds(H,t,z):
    Z = np.diag([1,-1,1,-1])
    check_channel([np.sqrt(t)*I]+[np.sqrt(1-t)*e((j+1)%4,j) for j in range(4)],H,z,t,True,False)
    q = (1-t)/3
    check_channel([np.sqrt(t)*I,np.sqrt(q)*Z]+[np.sqrt(q)*h for h in H],H,z,t,True,True)
    check_channel([np.sqrt((1+t)/2)*I,np.sqrt((1-t)/2)*Z],H,z,t,False,True)
    for a in [2*t-1,(1+t*t)/2]:
        C = np.array([[1,t,a,t],[t,1,t,a],[a,t,1,t],[t,a,t,1]])
        w,V = np.linalg.eigh(C)
        K = [np.diag(x*np.sqrt(v)) for v,x in zip(w,V.T) if v>1e-10]
        assert len(K)==(3 if a==2*t-1 else 4)
        check_channel(K,H,z,t,False,True)
    active = []
    for omega,eps in product([1,-1],repeat=2):
        u = (t-eps/2)/(omega-eps/2)
        if not 0<u<1: continue
        edges = [e(0,1),e(1,2),e(2,3),z*e(3,0)]
        K = [np.sqrt(u)*(I if omega==1 else Z)]
        K += [np.sqrt((1-u)/2)*(h+eps*adj(h)) for h in edges]
        check_channel(K,H,z,t,omega==eps,True)
        if omega==eps: active.append((omega,eps))
    assert active==([(1,1)] if t>0.5 else [])

def compression(H,t):
    omega = I.ravel()/2
    a,b = np.sqrt((1-t)/4),np.sqrt((1+15*t)/4)
    c = np.sqrt((a*a+b*b)/2)
    A = a*U+(b-a)*np.outer(omega,omega)
    # Check both partial traces of a single isometry on every matrix unit.
    V = A.reshape(16,4,4).transpose(2,0,1).reshape(64,4)
    close(adj(V)@V,I)
    def comp(x): return A@np.kron(x,I)@A
    for j,k in product(range(4),repeat=2):
        x = e(j,k)
        y = (V@x@adj(V)).reshape(4,16,4,16)
        close(np.trace(y,axis1=0,axis2=2),comp(x))
        close(np.trace(y,axis1=1,axis2=3),t*x+(1-t)*np.trace(x)*I/4)
    S = list(map(comp,probes(H)))
    assert rank(A)==16 and min(np.linalg.eigvalsh(S).ravel())>=-1e-10
    D = [(3*a*a+a*c)/2,(3*a*a+a*c)/(2*np.sqrt(2)),(7*a*a+a*b)/4]
    count = [0,0,0]
    for j,k in combinations(range(8),2):
        l=abs(j//2-k//2)
        l=min(l,4-l)
        close(d(S[j]-S[k]),D[l])
        count[l]+=1
    assert count==[4,16,8]
    if t==0.5: close(D,[3/8,3/(8*np.sqrt(2)),(7+np.sqrt(17))/32])
    big = [comp(x)/4 for x in involutions(H)]
    for x,L in zip(big,involutions(H)):
        w,B = np.linalg.eigh(x)
        close((B*np.sign(w))@adj(B),np.kron(L,I))
        close(min(abs(w)),(1-t)/16)
    C = np.vstack([support_constraints(x) for x in big])
    F = np.vstack([C]+[support_constraints(comp(h)/2) for h in H])
    close(F@U.ravel(),0)
    assert rank(C)==240 and rank(F)==(255 if t else 240)
    # A concrete qutrit encoder with a classical flag for the omitted vertex.
    # First trace out the second factor. Each retained coordinate occurs 3 times.
    P = [np.delete(I,j,axis=0)/np.sqrt(3) for j in range(4)]
    close(sum(adj(p)@p for p in P),I)
    loss,corr = [],[]
    for x,L in zip(big,involutions(H)):
        y = np.trace(x.reshape(4,4,4,4),axis1=1,axis2=3)
        blocks = [p@y@adj(p) for p in P]
        B = []
        for v in blocks:
            val,Q = np.linalg.eigh(v)
            B.append((Q*np.sign(val))@adj(Q))
        loss.append(d(x)-sum(d(v) for v in blocks))
        corr.append(sum(np.trace(b@p@L@adj(p)).real for p,b in zip(P,B))/4)
    assert min(np.array(loss)-(1-t)*(1-np.array(corr))/2)>-1e-10
    assert np.mean(corr)<=np.sqrt(7/8)+1e-10
    assert np.mean(loss)>=(1-t)*(1-np.sqrt(7/8))/2-1e-10
    return 256-rank(F)

def exact_checks(z):
    # Independent reduced commutator equations on the second factor.
    HH = []
    for j,phase in enumerate([1,1,1,z]):
        h = sp.zeros(4)
        h[j,(j+1)%4] = phase
        HH.append(h+h.H)
    k = sp.kronecker_product
    N = sp.eye(4)
    assert sp.Matrix.vstack(*[k(h.T,N)-k(N,h) for h in HH]).rank()==15
    T = sum((k(h.T,h) for h in HH),sp.zeros(16))/2
    assert T.eigenvals()=={1:1,-1:1,0:6,sp.Rational(1,2):4,sp.Rational(-1,2):4}
    bound = (1-sp.sqrt(sp.Rational(7,8)))/8
    assert sp.Rational(807,100000)<bound<sp.Rational(808,100000)

for z in [1j,-1]:
    H = units(z)
    exact_checks(sp.I if z==1j else -1)
    assert compression(H,0)==16
    for t in [0.25,0.5,0.75]:
        thresholds(H,t,z)
        n = compression(H,t)
        print("z",z,"t",t,"28 distances, Kraus and symmetry checks PASS. Nullities",16,n)
print("Exact reduced commutant rank 15, averaging gap 1/2. t=0 control nullity 16. PASS")

# Publication checks that supplement the frozen replay. Test the endpoints,
# the nonzero mixing used in the same-edge argument, and the delayed test.
def additional(z):
    H = units(z)
    f = I.ravel()/2
    F = np.outer(f,f.conj())
    for rho in probes(H):
        close(4*F@np.kron(rho,I)@F,F)  # t=1
        close(np.trace((np.kron(rho,I)/4).reshape(4,4,4,4),axis1=1,axis2=3),rho)
    for t in (0.01,0.25,0.5,0.75,0.99):
        a,b = np.sqrt((1-t)/4),np.sqrt((1+15*t)/4)
        c = np.sqrt((a*a+b*b)/2)
        A = a*U+(b-a)*F
        for h in H:
            val,Q = np.linalg.eigh(h)
            u,v = Q[:,-1],Q[:,0]
            p,n = np.kron(u,u.conj()),np.kron(v,v.conj())
            s,w = (p+n)/np.sqrt(2),(p-n)/np.sqrt(2)
            delta = A@np.kron(h,I)@A
            for sign,opposite in [(1,n),(-1,p)]:
                y = (A@s/c+sign*w)/np.sqrt(2)
                close(np.vdot(y,y),1)
                close(delta@y,sign*a*c*y)
                mix = np.vdot(opposite,y)
                close(mix,((a+b)/(2*c)-1)/2)
                assert abs(mix)>1e-8
    # Average optimal guessing benchmark for the four opposite-edge comparisons at t=1/2.
    base = (39+np.sqrt(17))/64
    cap = base-(1-np.sqrt(7/8))/8
    benchA = np.sqrt(1/8)*U+(np.sqrt(17/8)-np.sqrt(1/8))*F
    close([(1+d(benchA@np.kron(L,I)@benchA/4))/2 for L in involutions(H)],base)
    assert 0.673798<base<0.673799 and 0.665725<cap<0.665726

    # Pure Choi components with Schmidt rank 1, 2 or 3 in complex bases.
    # Optimise each of the four binary observables by spectral sign.
    basis = np.array([[1j**(i*j) for i in range(4)] for j in range(4)])/2
    close(adj(basis)@basis,I)
    cases = 0
    for r in (1,2,3):
        for columns in combinations(range(4),r):
            for weights in ([np.ones(r)] if r==1 else [np.ones(r),np.arange(1,r+1)]):
                cases += 1
                Q = basis[:,columns]
                state = Q@np.diag(np.sqrt(weights/sum(weights)))
                X = state@adj(Q)
                close(np.trace(X@X),1)
                overlaps,upper = [],[]
                for L in involutions(H):
                    Ht = L.T
                    B = adj(state)@Ht@state
                    corr = abs(np.linalg.eigvalsh(B)).sum()
                    top = np.trace(X@Ht@X@Ht).real
                    assert corr**2<=top+1e-10
                    overlaps.append(corr)
                    upper.append(top)
                assert np.mean(upper)<=0.5+r/8+1e-10
                assert np.mean(overlaps)<=np.sqrt(7/8)+1e-10
    return cases,base,cap
total = 0
for z in [1j,-1]:
    cases,base,cap = additional(z)
    total += cases
assert total==48
print("Endpoint, edge mixing and",total,"pure-component tests PASS")
print(f"Half attenuation: full success {base:.6%}, three-level upper bound {cap:.6%} (rounded)")

# Review follow-up. Symbolic spectral and rank-k checks plus tests near t=1/2.
def spectral():
    a,b = sp.symbols('a b',positive=True)
    c = sp.sqrt((a*a+b*b)/2)
    f = sp.eye(4).reshape(16,1)/2
    A = a*sp.eye(16)+(b-a)*f*f.T
    def zero(M): assert all(sp.simplify(x)==0 for x in M)
    for z in [sp.I,-1]:
        HH = []
        for j,phase in enumerate([1,1,1,z]):
            x = sp.zeros(4)
            x[j,(j+1)%4] = phase
            HH.append(x+x.H)
        for j,sgn in product(range(2),(1,-1)):
            W = sp.kronecker_product(HH[j]+sgn*HH[j+2],sp.eye(4))
            g = W*f
            assert W*W==sp.eye(16) and (f.H*g)[0]==0
            zero(A*W*A-a*a*W-(a*b-a*a)*(f*g.H+g*f.H))
        for j in range(4):
            h = HH[j]
            H = sp.kronecker_product(h,sp.eye(4))
            p,n = [(h*h+sign*h).reshape(16,1)/2 for sign in (1,-1)]
            s,w = (p+n)/sp.sqrt(2),(p-n)/sp.sqrt(2)
            zero(A*w-a*w)
            assert sp.simplify((s.H*A*A*s)[0]-c*c)==0
            vec = (A*s/c-w)/sp.sqrt(2)
            zero(A*H*A*vec+a*c*vec)
            assert sp.simplify((p.H*vec)[0]-((a+b)/(2*c)-1)/2)==0
    assert sp.simplify(c**2-((a+b)/2)**2-(b-a)**2/4)==0
spectral()
for z in [1j,-1]:
    for t in (0.49,0.51):
        thresholds(units(z),t,z)
        assert compression(units(z),t)==1
factors = [sp.Rational(1,2)+sp.Rational(k,8) for k in range(1,5)]
assert factors==[sp.Rational(5,8),sp.Rational(3,4),sp.Rational(7,8),1]
print("Symbolic eigenvector checks and t=0.49, 0.51 tests PASS")
print("Half-attenuation lower bounds in percentage points for k=1..4:",
      [round(float(100*(1-sp.sqrt(f))/8),6) for f in factors])
