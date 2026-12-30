import sympy as s
K=s.kronecker_product
I=s.eye(3)
P=I[:,2]*I[:,2].H
q=I[:,0]
Q=q*q.H
S=s.eye(9)[:,[3*j+i for i in range(3) for j in range(3)]]
U=(s.eye(9)+s.I*S)/s.sqrt(2)
assert s.simplify(U.H*U)==s.eye(9)
for a,b,c in [(0,1,1),(3,4,5),(5,12,13),(7,24,25),(99,20,101)]:
 for phase in [1,s.I]:
    t=(a*q+phase*b*I[:,1])/c
    T=t*t.H
    r=s.trace(Q*T)
    Z=(q+t)*(q+t).H/(2+2*s.Rational(a,c))
    X=K(I-Q,I-T)/4
    Y=U*X*U.H
    for R,gap in [(K(Q,T),(1-r)**2/16),(K(P,P),0),(K(P,Q),(1-r)/16),(K(Q,P),(1-r)/16),(K(P,Z),0),(X,(4-(1+r)**2)/64)]:
        assert s.trace(R)==1
        assert abs(s.simplify(s.trace(R*(X-Y))))/2==gap
    assert S*K(P,Z)!=K(P,Z)*S
print("PASS 10 exact pair cases x 6 references. Tests comparator identities only.")