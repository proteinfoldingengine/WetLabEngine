"""Direct block inverse and quadratic Bernstein controls, independent of midpoint envelope."""
from fractions import Fraction as Q
from mpmath import iv, mp
from calibration import fixture, conj, determinant, inverse, adjoint, trace
from early_separator import POOL
iv.dps=55
M=iv.mpf

def dot(a,b):
    return (adjoint(iv,a)*b)[0].real

def block_direct(v):
    p,q,z,_,l,ya,yb,za,zb,u,*_=fixture(iv,v)
    B=iv.matrix([[1,q,l,l],[q,1,za,zb],[l,conj(iv,za),1,u],[l,conj(iv,zb),conj(iv,u),1]])
    g=iv.matrix([p,z,conj(iv,ya),conj(iv,yb)])
    return B,g

def gram(B,g):
    return iv.matrix([[B[i,j] if i<4 and j<4 else g[i] if i<4 else
                       conj(iv,g[j]) if j<4 else 1 for j in range(5)] for i in range(5)])

def coeffs(v):
    B,g=block_direct(v)
    B0,g0=block_direct(M(0))
    goal=(trace(gram(B0,g0)**3)-trace(B**3)-1)/3-dot(g,g)
    norm=dot(g[:2,0],g[:2,0])
    C=inverse(iv,B)
    anc=1-abs(B[2,3])**2-abs(g[2])**2-abs(g[3])**2
    pairs=[(-anc,-2*B[2,3]*g[3]*conj(iv,g[2]))]
    for l,m,upper in POOL:
        l,m=M(l)/100,M(m)/100
        sign=-1 if upper else 1
        J=sign*B+m*C
        H=J[:2,:2]+l*iv.eye(2)
        if not (H[0,0].real>0 and determinant(iv,H).real>0):continue
        K=J[2:,2:]-J[2:,:2]*inverse(iv,H)*J[:2,2:]
        pairs.append((K[0,0].real*abs(g[2])**2+K[1,1].real*abs(g[3])**2-l*norm-m-sign*goal,
                      2*conj(iv,g[2])*K[0,1]*g[3]))
    return [(c+z.real,-2*c-2*z.real+2*z.imag,2*c-2*z.imag) for c,z in pairs]

def covers(p,a,b):
    a=M(a.numerator)/a.denominator
    b=M(b.numerator)/b.denominator
    c,l,q=p
    return all(x>0 for x in (c+l*a+q*a*a,c+l*(a+b)/2+q*a*b,c+l*b+q*b*b))

def bernstein(a):
    p=coeffs(M(a.numerator)/a.denominator)
    todo=[(Q(0),Q(1),0)]
    n=0
    while todo:
        l,r,k=todo.pop()
        if any(covers(row,l,r) for row in p):
            n+=1
        else:
            assert k<12
            q=(l+r)/2
            todo.extend([(l,q,k+1),(q,r,k+1)])
    return n

def removal():
    B,g=block_direct(M(1)/16)
    B0,g0=block_direct(M(0))
    a=g[2:4,0]
    center=B[:,2:4]*inverse(iv,B[2:4,2:4])*a
    goal=trace(gram(B0,g0)**3)
    assert (trace(gram(B,g)**3)-goal)>0
    test=gram(B,center)
    assert trace(test**3)-goal<0
    assert all(determinant(iv,test[:k,:k]).real>0 for k in range(1,6))
    # At g the Schur slack is exactly zero because g=Bc and c*Bc=1.
    # Strict convex combinations with center are PD and retain the original phase.
    assert trace(test**2) < trace(gram(B0,g0)**2)
    return True

def switch_control():
    mp.dps=55
    v=mp.mpf(3)/4
    def full_at(v):
        p,q,z,_,l,ya,yb,za,zb,u,*_=fixture(mp,v)
        B=mp.matrix([[1,q,l,l],[q,1,za,zb],[l,za.conjugate(),1,u],[l,zb.conjugate(),u.conjugate(),1]])
        return B,mp.matrix([p,z,ya.conjugate(),yb.conjugate()])
    def extend(B,g):
        return mp.matrix([[B[i,j] if i<4 and j<4 else g[i] if i<4 else
                           g[j].conjugate() if j<4 else 1 for j in range(5)] for i in range(5)])
    B,g=full_at(v)
    B0,g0=full_at(mp.mpf(0))
    G0=extend(B0,g0)
    aa,cc,dd=[mp.mpf(x)/1000000 for x in (-532549,-706160,-519471)]
    x=g[:2,0]
    d=mp.matrix([-aa*x[1]+mp.j*cc,aa*x[0]+mp.j*dd])
    scale=mp.sqrt((d.H*d)[0].real/(x.H*x)[0].real)
    tol=mp.mpf("1e-48")
    for sign in [-1,0,1]:
        h=mp.mpf(sign)/100
        def matrix(r):
            t=v*(1-v)*r
            a=2*mp.atan(t*scale)
            c=mp.cos(a)*x+mp.sin(a)*d/scale
            return extend(B,mp.matrix([*c,g[2]*mp.exp(2*mp.j*mp.atan(h*t)),g[3]]))
        r=mp.findroot(lambda r: trace(matrix(r)**3)-trace(G0**3),(mp.mpf(".97"),mp.mpf("1.03")))
        assert mp.mpf(".97")<r<mp.mpf("1.03")
        G=matrix(r)
        assert all(abs(trace(G**k)-trace(G0**k))<tol for k in (2,3))
        assert mp.eighe(G,eigvals_only=True)[0]>0
        phase=G[2,4]/g[2]
        assert abs(phase-1)<tol if sign==0 else sign*phase.imag>0
        ix=[4,1,2,0,3]
        P=mp.matrix([[G[i,j] for j in ix] for i in ix])
        U=mp.diag([mp.j,-1,1,-mp.j,1])
        Rephased=U*P*U.H
        assert abs(Rephased[2,0]/(U[2,2]*g[2]*U[0,0].conjugate())-phase)<tol

if __name__=="__main__":
    print("PASS full-trace direct inverse and Bernstein phase covers:",bernstein(Q(1,16)),bernstein(Q(1,8)))
    assert removal()
    print("PASS removing the quadratic moment permits original-phase cubic contact at 1/16")
    switch_control()
    print("PASS direct full-Gram sign-switch points and relabel/rephase controls")
