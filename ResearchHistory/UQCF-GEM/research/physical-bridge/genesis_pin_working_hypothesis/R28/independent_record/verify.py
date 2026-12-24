"""Exact checks for independent records. Python 3 with SymPy, assertions enabled."""
from itertools import combinations, permutations
from sympy import (Matrix, I, Rational as R, diag, eye, kronecker_product as tp,
                   simplify as s, sqrt, trace as tr, zeros)

if not __debug__:
    raise RuntimeError("Enable assertions")


def eq(x,y):
    z = x-y
    if hasattr(z,'rows'):
        assert z.applyfunc(s) == zeros(*z.shape), z
    else:
        assert s(z) == 0, z


def pr(x):
    return x*x.H


def cross(x,y):
    return x*y.H+y*x.H


def dist(delta):
    return s(sum(abs(k)*n for k,n in delta.eigenvals().items())/2)


def diagonals(x):
    return diag(*list(x.diagonal()))


def sum_mat(xs):
    return sum(xs,zeros(xs[0].rows))


def family(vectors,w):
    P = [pr(x) for x in vectors]
    eq(sum(w),1)
    assert min(w)>=0
    M = sum_mat([t*p for t,p in zip(w,P)])
    p = s(tr(M*M))
    F,B = [],[]
    for x,q,t in zip(vectors,P,w):
        eq(tr(q),1)
        a = s(tr(M*q))
        assert a>=p and (not t or a==p)
        delta = M*x-a*x
        v = s((delta.H*delta)[0])
        b = q*M+M*q-2*q*M*q
        eq(b,cross(x,delta))
        B.append(b)
        F.append((b/sqrt(v)).applyfunc(s) if v else zeros(q.rows))
    return P,M,p,B,F


def span(xs):
    return Matrix.hstack(*(x.reshape(x.rows**2,1) for x in xs)).rank()


def qubits():
    u = [Matrix([sqrt(3),z])/2 for z in (1,-1)]
    u.extend([Matrix([2,I])/sqrt(5),Matrix([1,0])])
    w = [R(1,2)]*2+[0,0]
    P,M,p,B,F = family(u,w)
    eq(p,R(5,8))
    eq((B[0]+B[1])/2,2*(1-p)*(M-eye(2)/2))
    for x,b in zip(P,B):
        a = tr(M*x)
        eq(b,M-eye(2)/2-(2*a-1)*(x-eye(2)/2))
    eq(B[0]-B[1],-(2*p-1)*(P[0]-P[1]))
    assert span(F+[x-P[0] for x in P])==span(F)
    assert span(F[:2])==2 and span(F)==3
    print("Qubit: real active pair, complex inactive ray and inactive eigenray. Span inclusion passed.")


def repeat_reduction(x,N,keep):
    # Compute the actual partial trace by grouping terms with equal discarded strings.
    m = len(x)
    groups = {}
    for j in range(m):
        ix = tuple(j for k in range(N) if k not in keep)
        row = sum(j*m**k for k in range(len(keep)))
        groups.setdefault(ix,zeros(m**len(keep),1))[row] = x[j]
    return sum_mat([pr(v) for v in groups.values()])


def repetition(u,e):
    count = 0
    for N in (2,3,4):
        for r in range(1,N):
            for keep in combinations(range(N),r):
                count += 1
                out = [repeat_reduction(x,N,keep) for x in u]
                for i,j in combinations(range(3),2):
                    eq(dist(out[i]-out[j]),R(1,2))
                for x,y in zip(u,e):
                    eq(repeat_reduction((x+y)/sqrt(2),N,keep),
                       repeat_reduction((x-y)/sqrt(2),N,keep))
    print("H: all",count,"nonempty proper subsets for N=2,3,4. All label distances 1/2, all split distances zero.")


def omitted(m):
    n = m-1
    h = sqrt(2*(n-1))
    K = 1+h*h
    e = [eye(m)[:,i] for i in range(m)]
    u = [(sum(e,zeros(m,1))-x)/sqrt(n) for x in e]
    P,M,p,B,F = family(u,[R(1,m)]*m)
    for i in range(m):
        eq(M*u[i]-p*u[i],(n-1)/(m*sqrt(n))*e[i])
        eq(F[i],cross(u[i],e[i]))
        eq(diagonals(F[i]),zeros(m))
    assert span(F+[q-P[0] for q in P])>span(F)
    for i,j in permutations(range(m),2):
        eq(tr(P[j]*F[i]),2*(n-1)/(n*sqrt(n)))
        eq(dist(diagonals(P[i]-P[j])),R(1,n))
        eq(P[i]-P[j]-(F[j]-F[i])/sqrt(n),(pr(e[j])-pr(e[i]))/n)
    a,b = (e[1]-e[0])/sqrt(2),(e[0]+e[1])/sqrt(2)
    t = sum(e[2:],zeros(m,1))/sqrt(n-1)
    G = P[0]-P[1]
    eq(G,(cross(a,b)+h*cross(a,t))/n)
    eq(F[1]-F[0],h*cross(a,t)/sqrt(n))
    eq(dist(G),sqrt(K)/n)
    for y in (0,R(5,13),R(3,5),h/sqrt(K)):
        x = sqrt(1-y*y)
        C = cross(a,x*b+y*t)
        eq(C**3,C)
        gap = lambda A: s(abs(tr(C*A))/2)
        z = s(n*gap(G))
        eq(z,x+h*y)
        eq(gap(F[0]),h*y/(2*sqrt(n)))
        eq(gap(F[1]),gap(F[0]))
        for f in F[2:]:
            eq(gap(f),0)
        eq(K-z**2,(h*x-y)**2)
        assert s(h*x-y)>=0
        eq(h*(h*z-(h*x-y))/(K*sqrt(n)),gap(F[0])+gap(F[1]))
        if m==3:
            # Dilate the binary record into two flags and a coherent residual.
            J = zeros(4*m,m)
            for i,r in enumerate((1,-1)):
                root = (C*C+r*C)/2+(eye(m)-C*C)/sqrt(2)
                eq(root.H*root,(eye(m)+r*C)/2)
                J += tp(eye(2)[:,i],eye(2)[:,i],root)
            eq(J.H*J,eye(m))
            for A in [G]+F:
                L = J*A*J.H
                out = Matrix(2,2,lambda i,j:tr(L[i*2*m:(i+1)*2*m,j*2*m:(j+1)*2*m]))
                eq(dist(out),gap(A))
    if m==3:
        repetition(u,e)
        return u,e
    return None


def local_pair(W,T,d):
    z = W*T*W.H
    A = Matrix(d,d,lambda i,j:sum(z[i*d+k,j*d+k] for k in range(d)))
    B = Matrix(d,d,lambda i,j:sum(z[k*d+i,k*d+j] for k in range(d)))
    return dist(A),dist(B)


def axes(u,e):
    X,Y,Z = Matrix([[0,1],[1,0]]),Matrix([[0,-I],[I,0]]),diag(1,-1)
    phi = Matrix([1,0,0,1])/sqrt(2)
    W = Matrix.hstack(*(tp(A,eye(2))*phi for A in (eye(2),I*X,I*Z)))
    eq(W.H*W,eye(3))
    # Copy and real masking in locally orthogonal flagged blocks.
    J = zeros(25,3)
    for a in range(3):
        J[a*5+a,a] = 1/sqrt(2)
    for i in range(2):
        for j in range(2):
            J[(3+i)*5+3+j,:] = W[i*2+j,:]/sqrt(2)
    eq(J.H*J,eye(3))
    for x,y in zip(u,e):
        ops = [cross(x,y),I*(y*x.H-x*y.H),pr(x)-pr(y)]
        for T,g in zip(ops,(0,1,0)):
            assert local_pair(W,T,2)==(g,g)
        for T,g in zip(ops,(0,R(1,2),R(1,2))):
            assert local_pair(J,T,5)==(g,g)
        for T,g in zip(ops,(0,0,1)):
            eq(dist(diagonals(T)),g)
    for x,y in combinations(u,2):
        assert local_pair(W,pr(x)-pr(y),2)==(0,0)
    V = zeros(36,2)
    for i,T in enumerate((X,Y,Z)):
        for j,r in enumerate((1,-1)):
            col = ((eye(2)+r*T)/2).columnspace()[0]
            vec = col/sqrt((col.H*col)[0])
            v = eye(6)[:,2*i+j]
            V += tp(v,v)*vec.H/sqrt(3)
    eq(V.H*V,eye(2))
    for T in (X,Y,Z):
        assert local_pair(V,T,6)==(R(1,3),R(1,3))
    print("Complete bipartition: real masking gives (0,1,0), copying gives (0,0,1) on both sides.")
    print("Flagged combination: both sides have (0,1/2,1/2) for each of the three references.")
    print("Six flags: all six distances equal 1/3. The two-dimensional isometry is exact.")


if __name__ == '__main__':
    qubits()
    u,e = omitted(3)
    for m in (4,5,6):
        omitted(m)
    print("m=3,4,5,6: all-pair silence thresholds and four sharp tradeoff points each passed.")
    axes(u,e)
    print("All exact checks passed.")
