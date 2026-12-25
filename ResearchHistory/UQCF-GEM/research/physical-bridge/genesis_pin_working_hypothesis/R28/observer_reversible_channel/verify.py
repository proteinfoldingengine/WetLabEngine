import sympy as s

I = s.I

def adj(A,U):
    return U*A*U.H

def record(u):
    d=len(u)
    return (s.eye(d)-u*u.H/(u.H*u)[0])/(d-1)

def replay(d):
    E=s.eye(d); v=E[:,0]; Q=v*v.H; P=E-Q
    rays=[]
    for k in range(1,d):
        w=E[:,k]
        rays += [v+w,v-w,v+I*w,2*v+w]
    for j in range(1,d):
        for k in range(j+1,d):
            rays += [v+E[:,j]+E[:,k],v+E[:,j]+I*E[:,k]]
    states=[record(u) for u in rays]
    rank=s.Matrix.hstack(*[a.reshape(d*d,1) for a in states]).rank()
    assert rank==d*d
    G=[I*Q+P,Q+I*P,Q+P-2*E[:,1]*E[:,1].H]
    if d>2:
        T=E.copy(); T[1,1]=s.Rational(3,5); T[1,2]=s.Rational(-4,5); T[2,1]=s.Rational(4,5); T[2,2]=s.Rational(3,5); G.append(T)
    checks=0
    for z in [1,-1,I]:
        U=z*Q+P
        assert U.H*U==E
        for a in states[:4]:
            b=adj(a,U)
            assert adj(b,U.H)==a
            assert s.trace(Q*b)==s.trace(Q*a)
            for g in G:
                assert adj(adj(a,g),U)==adj(b,g)
                assert adj(a,g)==adj(adj(a,g),E)
                checks+=1
    # Noncovariant reversible map; input has t=4/5.
    a=record(2*v+E[:,1]); W=E.copy(); W.row_swap(0,1)
    b=adj(a,W); assert adj(b,W)==a
    assert s.trace(Q*a)==s.Rational(1,5*(d-1))
    assert s.trace(Q*b)==s.Rational(4,5*(d-1))
    assert adj(adj(a,G[0]),W)!=adj(b,G[0])
    # Irreversible covariant reset and dephasing.
    def reset(x): return s.trace(x)*Q
    def dephase(x): return Q*x*Q+P*x*P
    c=record(2*v-E[:,1]); assert a!=c
    assert reset(a)==reset(c)==Q and s.trace(Q*reset(a))!=s.trace(Q*a)
    assert dephase(a)==dephase(c) and s.trace(Q*dephase(a))==s.trace(Q*a)
    for g in G:
        for f in [reset,dephase]: assert f(adj(a,g))==adj(f(a),g)
    assert adj(a,E)==a
    print(f'd={d}: interior records={len(states)}, span={rank}, covariance/recovery controls={checks}; swap, reset, dephase, identity PASS')

if __name__=='__main__':
    for d in [2,3,4,9]: replay(d)
    print('PASS (finite exact controls, not exhaustive channel search)')
