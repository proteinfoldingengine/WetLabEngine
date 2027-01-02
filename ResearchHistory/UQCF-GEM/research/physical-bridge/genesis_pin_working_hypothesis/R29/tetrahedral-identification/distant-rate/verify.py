"""Exact verification by interpolation of the original complex trace contraction.

Standard library only. Run with assertions enabled. All operations are on
integers. Complex quantities use pairs of integer matrices, without floats.
"""
from itertools import combinations
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

NATIVE = (1,0,1,1,-1,0,0,-1,-1,1,0,0,0,0,0,0)
SIZES = (63,60,9,6,9,6,9,6,9,6)
K = (((0,0),(1,1),(2,2)), ((1,2),(2,1)), ((2,0),(0,2)), ((0,1),(1,0)))

def zero(n):
    return [[0]*n for _ in range(n)]

def dot(x,y):
    assert len(x)==len(y)
    return sum(a*b for a,b in zip(x,y))

def positive(G):
    """Symmetric fraction-free elimination. Each pivot is a leading minor."""
    A=[row[:] for row in G]
    prev=1
    for k in range(len(A)):
        pivot=A[k][k]
        assert pivot>0
        for i in range(k+1,len(A)):
            for j in range(i,len(A)):
                q,r=divmod(pivot*A[i][j]-A[i][k]*A[k][j],prev)
                assert r==0
                A[i][j]=A[j][i]=q
        prev=pivot

def read(path):
    rows=iter(Path(path).read_text().splitlines())
    D=int(next(rows))
    assert D>0
    matrices=[]
    for n in SIZES:
        G=zero(n)
        for i in range(n):
            row=list(map(int,next(rows).split()))
            assert len(row)==n-i
            for j,y in enumerate(row,i):
                G[i][j]=G[j][i]=y
        positive(G)
        matrices.append(G)
    lam=int(next(rows))
    p,q=[list(map(int,next(rows).split())) for _ in range(2)]
    assert len(p)==len(q)==10 and lam>=0 and not list(rows)
    return D,matrices,lam,p,q

def pencil(x):
    """Return twice W, the coefficient matrix in the unscaled basis K."""
    L,b=x[:2]
    R,I=zero(4),zero(4)
    R[0][0]=8*L+4*b
    d=(x[5],x[6],-x[5]-x[6])
    for i in range(3):
        a,j,k=i+1,1+(i+1)%3,1+(i+2)%3
        R[0][a]=R[a][0]=3*x[2+i]-x[7+i]
        I[0][a]=-2*x[13+i]
        I[a][0]=-I[0][a]
        R[a][a]=2*(L-b-d[i])
        R[j][k]=R[k][j]=2*x[7+i]
        I[j][k]=-2*x[10+i]
        I[k][j]=-I[j][k]
    return R,I

def actual(R,I,L):
    """Eight times tr(F^T A(F))-1458 L^3, with A=24 Psi, F=A(identity)."""
    def act(U,V):
        A,B=zero(3),zero(3)
        for i,si in enumerate(K):
            for j,sj in enumerate(K):
                a,b=R[i][j],I[i][j]
                for r,u in si:
                    for v,c in sj:
                        A[r][c]+=a*U[u][v]-b*V[u][v]
                        B[r][c]+=a*V[u][v]+b*U[u][v]
        return A,B
    F,G=act([[1,0,0],[0,1,0],[0,0,1]],zero(3))
    P,Q=act(F,G)
    return sum(dot(a,b)-dot(c,d) for a,b,c,d in zip(F,P,G,Q))-8*1458*L**3

def joint(R,I,x):
    """16 times the other-label inequality, via (2P)(2H)."""
    H=((0,0,2,2),(0,0,1,1),(2,1,0,0),(2,1,0,0))
    L=x[0]
    J,V=zero(4),zero(4)
    for i,w in enumerate((16,4,4,4)):
        for j in range(4):
            J[i][j]=2*w*L*H[i][j]-dot(R[i],H[j])
            V[i][j]=-dot(I[i],H[j])
    tr=sum(J[i][j]*J[j][i]-V[i][j]*V[j][i] for i in range(4) for j in range(4))
    return tr+16*(9*(x[3]+x[4])**2-72*L**2)

def gram_terms(A,C,x,R,I):
    """Eight times the two matrix-weighted sums, before division by D."""
    L=x[0]
    # Lifts of the two triangular blocks back to 64 coordinates.
    v=[b*a for b in NATIVE for a in (1,1,1,-1)]
    a=[-dot(v[1:],row) for row in A]
    aa=-dot(v[1:],a)
    def first(i,j):
        if i and j:return A[i-1][j-1]
        return aa if i==j else a[i+j-1]
    u=(1,2,2,2)
    # x is the input and y its centered version.
    y=[s-L*t for s,t in zip(x,NATIVE)]
    T=0
    nz=[i for i in range(16) if x[i] or y[i]]
    for i in nz:
        for j in nz:
            for l in range(4):
                for m in range(4):
                    if i<10<=j:B=-I[l][m]
                    elif j<10<=i:B=I[l][m]
                    else:B=R[l][m]
                    B*=u[l]*u[m]
                    Abar=32*L*int(l==m and (i<10)==(j<10))-B
                    if x[i] and x[j]:
                        T+=x[i]*x[j]*B*first(4*i+l,4*j+m)
                    if y[i] and y[j]:
                        T+=y[i]*y[j]*Abar*C[4*(i-1)+l][4*(j-1)+m]
    return T

def quad(G,x):
    return sum(z*dot(row,x) for row,z in zip(G,x))

def residual(certificate,c8,x):
    D,G,lam,p,q=certificate
    L=x[0]
    a,b,c=x[2:5]
    delta=6*L-2*(a+b-c)
    R,I=pencil(x)
    g=gram_terms(G[0],G[1],x,R,I)
    y=[s-L*t for s,t in zip(x[1:10],NATIVE[1:10])]
    v=x[10:]
    r=sum(w*(quad(A,y)+quad(C,v)) for w,A,C in
          zip((L,a-b,b-c,b+c),G[2::2],G[3::2]))
    d=(x[5],x[6],-x[5]-x[6])
    eq=dot(p,x[:10])*(a*a+b*b+c*c-3*L*L)
    eq+=dot(q,x[:10])*(dot(d,d)-2*dot(x[10:13],x[10:13]))
    return (2*D*(actual(R,I,L)-c8*L*L*delta)
            -2*g-16*(r+eq)-lam*delta*joint(R,I,x))

def verify(name,c8):
    cert=read(Path(__file__).with_name(name))
    assert (cert[2]==0)==(c8==1)
    # A homogeneous cubic in 16 variables has 816 coefficients. At each
    # support size the smaller supports have already vanished. For a pair
    # use both signs to separate x_i^2 x_j and x_i x_j^2.
    count=0
    for d in range(1,4):
        for indices in combinations(range(16),d):
            for sign in ((1,-1) if d==2 else (1,)):
                x=[0]*16
                for i in indices:x[i]=1
                x[indices[-1]]=sign
                assert residual(cert,c8,x)==0,(name,indices,sign)
                count+=1
    assert count==816 and residual(cert,c8,NATIVE)==0
    # Adverse control. A unit error in the first equality multiplier must fail.
    cert[3][0]+=1
    assert residual(cert,c8,[1]+[0]*15)!=0
    print(name,'denominator',cert[0],'/ 10 positive definite blocks /',sum(SIZES),
          'positive pivots /',count,'exact cubic tests / altered multiplier rejected')

if __name__=='__main__':
    verify('single.txt',1)
    verify('joint.txt',40)
