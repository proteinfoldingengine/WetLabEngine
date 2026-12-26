"""Three exact full-rank candidates with identical data and five identical rows.
The inherited.py module implements the original 27D test and its earlier controls.
"""
from inherited import *
if not __debug__:raise RuntimeError("Assertions required")

def stock_matrices(rr):
    A,R,U,C,V,S=rr
    return tuple(M.applyfunc(sp.simplify) for M in (
        A.H*A,R.H*R,C.H*C,S.H*S,R.H*S+S.H*R,U.H*U+V.H*V,U.H*V+V.H*U))

def audit(rr,sign):
    A,R,U,C,V,S=rr
    silent=(sign==0)
    N=check(rr,True,False,silent,True)
    M=stock_matrices(rr)
    for m,val in zip(M,(a,a,b,b,0,1,0)):
        eq(tr(m),val);eq(tr(X*m))
    eq(M[4],sp.zeros(2));eq(M[6],sp.zeros(2))
    eq(24*pull(gram,rr),24*D)
    eq((3*S/2+eta*R).H*C,sp.zeros(2))
    eq((R+eta*S).H*U+V.H*(S+eta*R),target)
    st=sp.Matrix.vstack(*(sp.Matrix(1,6,list(ar)) for ar in rr))
    ranks=(st.rank(),A.rank(),N.rank())
    assert ranks==(6,2,(2 if silent else 1))
    vals=tuple(J(rr,B,z) for B in priors)
    expected=((0,0) if silent else (
        q(1010633,278889408)+sign*153*rt(15)/1936732,
        q(1010633,278889408)+sign*459*rt(5)/1936732))
    for j,v in zip(vals,expected):eq(j,v)
    if sign:assert min(vals)>0 and sign*(vals[1]-vals[0])>0
    H=3*R/2+eta*S
    projection=eye-H*(H.H*H).inv()*H.H
    eq(projection,h(z))
    overlap=A.H*projection*A
    score=sp.simplify(tr(overlap)+abs(tr(X*overlap)))
    eq(score,(0 if silent else a))
    print('Sign',sign,'all 7 stocks passed; ranks(stack,A0,N) =',ranks,'J =',vals,'overlap score =',score)
    return M

def silent_full():
    dlt=a*(1-q(81,100)); aa=a+dlt; bb=b-dlt
    f2=1-q(81,100)*a-q(121,100)*b
    assert f2>0
    w=a/(1+k2)
    h0=(aa*(a-bb)-k2*w*w)/(aa-bb)
    p2=(k2*w-h0)/(k2-1); t2=(h0-w)/(k2-1)
    assert p2>0 and t2>0
    p,t=rt(p2),rt(t2)
    A=x*sp.Matrix([[p,I*t]])+u*sp.Matrix([[-I*k*t,-k*p]])
    Q=(sp.diag(aa,bb)-A.H*A).applyfunc(sp.simplify)
    eq(tr(Q),b);eq(Q.det())
    assert Q[0,0]>0 and Q[1,1]>0
    C=z*sp.Matrix([[rt(Q[0,0]),Q[0,1]/rt(Q[0,0])]])
    eq(C.H*C,Q)
    R,S=identity[1],identity[5]
    U=q(9,10)*rt(a)*u*ex
    V=(q(11,10)*rt(b)*x+rt(f2)*z)*eu
    print('Full silent case. f²,p²,t²,Q₁₁ =',f2,p2,t2,Q[0,0])
    return (A,R,U,C,V,S)

def Nbeta(rr, ep):
    A,R,U,C,V,S=rr
    v=sp.Matrix([1,-ep])/rt(2)
    eq((3*R/2+eta*S).H*A*v,sp.zeros(2,1));eq(fro2(A*v),a/2)
    return True
silent=silent_full()
M=audit(silent,0)
P0=M[0]
d=sp.factor(P0.det()/a)
eq(d,q(21870,484183))
for ep in (1,-1):
    r2=P0[0,0]-d
    t2=P0[1,1]-d
    assert r2>0 and t2>0
    r=rt(r2)
    t=(P0[0,1]-ep*d)/r
    eq(t.conjugate()*t,t2)
    p=rt(d/(1+k2))
    L=z*sp.Matrix([[r,t]])+(x-ep*k*u)*sp.Matrix([[p,ep*p]])
    test=(L,*silent[1:])
    W=audit(test,ep)
    assert Nbeta(test,ep)
    for m,l in zip(M,W):eq(m,l)
    print('All seven matrices identical, five rows unchanged, rank loss and nonzero response versus rank equality and silence.')
