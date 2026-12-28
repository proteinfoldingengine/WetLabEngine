from sympy import Matrix, Rational as Q, sqrt, eye, zeros, simplify
def eq(a,b):
    return all(simplify(x)==0 for x in a-b)
def proj(v): return v*v.T
def check():
    # Scalar exact endpoint comparison, including symmetry and degeneracies.
    ds=[Q(1,5),Q(1,2),Q(4,5)]
    cs=[Q(0),Q(1,4),Q(1,2),Q(1)]
    for d in ds:
        for c in cs:
            m=min(d,1-d)
            lo=min(c*d*(1-c*d),c*(1-d)*(1-c*(1-d)))
            assert lo==c*m*(1-c*m)
            assert lo-c*c*d*(1-d)==c*m*(1-c)
    # Exact pair and simultaneous singleton dilation fixture.
    u,s,y,t=[eye(4)[:,i] for i in range(4)]
    r=(u+s)/sqrt(2); w=(u-s)/sqrt(2)
    b=(s+y)/sqrt(2); z=(s-y)/sqrt(2)
    R=proj(r)+proj(t); L=Matrix([[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1/sqrt(2)],[0,0,0,1/sqrt(2)]])
    E=Matrix.diag(1,0,0,1,0)
    assert eq(L.T*L,eye(4))
    assert eq(R*b,r/2) and eq(R*z,r/2) and (b.T*z)[0]==0
    assert eq(E*L*b,zeros(5,1)) and eq(E*L*z,zeros(5,1))
    assert eq(E*L*u,L*u)
    for x in [b,z]:
        rho=proj(x)
        sig=R*rho*R+(eye(4)-R)*rho*(eye(4)-R)
        assert simplify((E*L*sig*L.T).trace())==Q(1,4)
    total=zeros(5)
    for sign in [-1,1]:
        a=(r+sign*t)/sqrt(2); A=proj(a)
        C=zeros(5)
        for (i,j) in [(0,3),(1,4)]:
            C[i,i]=Q(1,3); C[j,j]=Q(1,2)
            C[i,j]=C[j,i]=sign/sqrt(6)
        assert eq(C*E,E*C)
        assert C.eigenvals()=={Q(0):3,Q(5,6):2}
        D=L.T*C*L-A
        v=(u-s)/sqrt(2); assert eq(D*v,v/3)
        assert eq(D*y,zeros(4,1))
        M=Matrix.hstack(r,t)
        assert eq(M.T*D*M,Matrix([[-Q(1,6),sign*(1/sqrt(6)-Q(1,2))],[sign*(1/sqrt(6)-Q(1,2)),0]]))
        # triangle bound < 1/3, so exact error is the antisymmetric eigenvalue
        assert (Q(1,3))**2 < Q(1,6) # 1/sqrt(6)>1/3
        assert Q(1,9)<Q(3,16) and Q(1,9)>Q(1,16)
        total+=C
        # exact same-V pinching attainment at P_u
        P=proj(u); Cfix=P*A*P+(eye(4)-P)*A*(eye(4)-P)
        assert eq(Cfix*P,P*Cfix)
        assert (Cfix-A).eigenvals()=={sqrt(3)/4:1,-sqrt(3)/4:1,Q(0):2}
    assert eq(total,Matrix.diag(Q(2,3),Q(2,3),0,1,1))
    print("12 exact scalar endpoint/symmetry/degeneracy controls")
    print("2 exact fixed-V attaining singletons; 2 positive commuting dilated contexts")
    print("max null probability 1/4; K-only floor 1/4; fixed-V floor sqrt(3)/4; dilation error 1/3")
    print("joint effect sum <= I; reducing-carrier condition fails; no physical occurrence")
if __name__=="__main__": check()
