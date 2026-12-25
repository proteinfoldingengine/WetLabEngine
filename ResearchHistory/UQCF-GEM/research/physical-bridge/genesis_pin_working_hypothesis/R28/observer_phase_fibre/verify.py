import sympy as s
I=s.I
phases=[1,-1,I,-I,(3+4*I)/5,(3-4*I)/5]
count=0; pairs=0; cov=0; endpoints=0
for d in (3,4,9):
    eye=s.eye(d); v=eye[:,0]; w=eye[:,1]
    P=lambda x: eye-x*x.H
    simp=lambda x:x.applyfunc(s.simplify)
    V=P(v)
    U=eye.copy(); U[0,0]=U[1,1]=s.Rational(3,5); U[0,1]=s.Rational(4,5)*I; U[1,0]=s.Rational(4,5)*I
    assert simp(U.H*U)==eye
    for a,b in [(s.Rational(3,5),s.Rational(4,5)),(s.Rational(5,13),s.Rational(12,13)),(s.sqrt(2)/2,s.sqrt(2)/2)]:
        t=a*a; expected=(eye-v*v.H-(1-t)*w*w.H)/(d-2+t)
        prior=[]
        for z in phases:
            u=a*v+b*z*w; Q=simp(u*u.H); R=simp(V*P(u)*V); T=s.simplify(s.trace(R))
            assert T==d-2+t and simp(R/T)==expected
            assert simp(expected*v)==s.zeros(d,1) and simp(expected*w)==t*w/(d-2+t)
            assert expected.rank()==d-1
            assert s.simplify(d*T/(d-1)**2)==d*(d-2+t)/(d-1)**2
            prior.append(Q); count+=1
            Vu=P(U*v); Ru=simp(Vu*P(U*u)*Vu)
            assert simp(Ru/T-U*expected*U.H)==s.zeros(d); cov+=1
        for j in range(len(prior)):
            for k in range(j):
                assert prior[j]!=prior[k]
                delta=simp((prior[j]-prior[k])/(d-1))
                assert delta.rank()==2 and s.trace(delta)==0
                if (k,j)==(0,1): assert s.simplify(s.trace(delta**2)/2-4*t*(1-t)/(d-1)**2)==0
                pairs+=1
    assert (V*P(w)*V).rank()==d-2
    assert V*P(v)*V==V
    endpoints+=2
print(f'generic exact phase cases={count}; pair collisions={pairs}; unitary covariance checks={cov}; endpoint checks={endpoints}')
