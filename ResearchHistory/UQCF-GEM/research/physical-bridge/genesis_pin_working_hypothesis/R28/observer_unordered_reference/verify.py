import sympy as s
R=s.Rational
I=s.I

def proj(v): return v*v.H

def eq(A,B): return (A-B).applyfunc(s.simplify)==s.zeros(*A.shape)

def tr(A): return s.simplify(s.trace(A))

def rule(Q,T):
    d=Q.rows; A=Q+T; c=s.sqrt(tr(Q*T)); E=A*(A-(1-c)*s.eye(d))/(2*c*(1+c))
    return s.eye(d)+(I-1)*E

def overlaps(Q,T,r): return sorted([tr(Q*r),tr(T*r)])

fixtures=contrast=controls=covariance=recovery=distances=0
for d in (3,4,9):
    e=s.eye(d); a,b=e[:,0],e[:,1]
    G=e.copy(); G[0,0]=G[1,1]=0; G[0,1]=I; G[1,0]=1
    assert eq(G*G.H,e)
    for c,h in [(R(4,5),R(3,5)),(R(12,13),R(5,13))]:
        Q,T=proj(c*a+h*b),proj(c*a-h*b)
        U=rule(Q,T)
        assert eq(U*U.H,e) and eq(U,rule(T,Q))
        assert eq(rule(G*Q*G.H,G*T*G.H),G*U*G.H); covariance+=1
        assert not eq(Q*T,T*Q)
        fixtures+=1
        records=[]
        for x,y in [(R(3,5),R(4,5)),(R(5,13),R(12,13)),(R(8,17),R(15,17))]:
            L=proj(x*a+y*b); rho=(e-L)/(d-1); out=U*rho*U.H
            assert eq(U.H*out*U,rho); recovery+=1
            assert overlaps(Q,T,rho)!=overlaps(Q,T,out)
            assert tr(Q*out)==tr(T*out); contrast+=1
            assert overlaps(U*Q*U.H,U*T*U.H,out)==overlaps(Q,T,rho); controls+=1
            assert overlaps(Q,T,rho)==overlaps(Q,T,e*rho*e); controls+=1
            assert eq(out,(e-proj(U*(x*a+y*b)))/(d-1))
            records.append((rho,out))
        for j,(rho,out) in enumerate(records):
            for rho2,out2 in records[j+1:]:
                # Difference of rank-one projectors: D^2 = Tr((rho-rho2)^2)/2.
                assert tr((rho-rho2)**2)==tr((out-out2)**2); distances+=1
        for v in [a,b,e[:,2]]:
            rho=(e-proj(v))/(d-1); assert eq(U*rho*U.H,rho); controls+=1
        # Surviving conditional state of the two source rays.
        P=e-Q; post=P*(e-T)*P; post=post/tr(post)
        assert eq(post*Q,Q*post)
        assert not eq(post*T,T*post)
        controls+=1
print(f'fixtures={fixtures} contrast={contrast} recovery={recovery} covariance={covariance} trace_distance_pairs={distances} controls={controls}; PASS')
