from inherited import *
for name,rr,eg,ek,er,eb,ej in [('identity',identity,True,True,(1,0),a,[q(17,4032)]*2),('silent',rows,True,True,(2,2),0,[0,0]),('badsign',badsign,True,False,(1,0),a,[0,0]),('badgram',badgram,False,True,(1,0),a,[0,0])]:
    A,R,U,A3,V,S=rr
    N=((3*R/2+eta*S).H*A).applyfunc(sp.simplify)
    N2=((3*S/2+eta*R).H*A3).applyfunc(sp.simplify)
    if name!='silent': T,K=stocks(rr)
    else:
        for M,v in [(A.H*A,a),(R.H*R,a),(A3.H*A3,b),(S.H*S,b),(R.H*S+S.H*R,0),(U.H*U+V.H*V,1),(U.H*V+V.H*U,0)]:
            eq(tr(M),v);eq(tr(X*M))
        T=24*pull(gram,rr);K=((R+eta*S).H*U+V.H*(S+eta*R)).applyfunc(sp.simplify)
    eq(N2,sp.zeros(2));eq(tr(N));eq(tr(X*N))
    assert (A.rank(),N.rank())==er
    ks=N.nullspace()
    Pk=sp.zeros(2)
    if ks:
        Qk=sp.Matrix.hstack(*ks);Pk=Qk*(Qk.H*Qk).inv()*Qk.H
    eq(max((Pk*A.H*A*Pk).applyfunc(sp.simplify).eigenvals()),eb)
    assert (T.applyfunc(sp.simplify)==24*D)==eg
    assert (K==target)==ek
    for E in effects:
        M=pull(E,tuple(r*Wi for r in rr))-pull(E,base)
        for B in priors:eq(tr(B*M))
    for B,j in zip(priors,ej):eq(J(rr,B,z),j)
    print(name,'30/30 comparisons, 7/7 stocks; Gram',eg,'K',ek,'ranks',er,'beta^2',eb,'J',ej)
for beta,c in [(q(1,2),1),(q(1,5),2),(q(1,11),4)]:
    eq(max(1,(1+1/beta)/3),c)
    F=lambda u:260*u+200*u*u
    assert F(q(1,3000))<q(37,400)<F(q(1,2800))
    for B in priors:
        assert min((Wi*B*Wi).applyfunc(sp.simplify).eigenvals())>q(1,10)
    print('beta',beta,'c',c,'root bracket',q(1,3000*c),q(1,2800*c),'J lower',q(17,233280000000*c*c))

