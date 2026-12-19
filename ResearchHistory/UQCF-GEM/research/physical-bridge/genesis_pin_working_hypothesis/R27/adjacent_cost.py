"""Pure R27 quartet. Exact complementary signal certificates."""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from direction_recovery import G,V,s,mat,edges,R,combinations
def target(e):
    i,j=e
    return 144*(V[:,i]*V[:,i].H-V[:,j]*V[:,j].H).reshape(1,9)
for e in edges:
    side=tuple(f for f in edges if len(set(e)&set(f))==1)
    B=mat(side)
    C=target(e)
    sol,t=B.T.gauss_jordan_solve(C.T)
    z=sol.subs(t[0],0).applyfunc(s.expand)
    n=sol.diff(t[0]).applyfunc(s.expand)
    x=(z-n*((n.H*z)[0]/(n.H*n)[0])).applyfunc(s.simplify)
    assert (B.T*x-C.T).applyfunc(s.expand)==s.zeros(9,1)
    assert all(x[2*k+1]==x[2*k].conjugate() for k in range(4))
    constant=s.simplify((x.H*x)[0]/2)
    key=int(abs(G[e[0],e[1]])**2)
    assert constant=={3844:R(4944960,17161),4770:R(22376088,858275),3490:R(5448,25)}[key]
    for f in side:
        reduced=mat([k for k in side if k!=f])
        assert reduced.rank()==6 and reduced.col_join(C).rank()==7
    print(e,'neighbors',side,'constant',constant,'coefficients',list(x[::2]))
# Witness H swaps the first and third coordinates and kills the second.
H=s.Matrix([[0,0,1],[0,0,0],[1,0,0]])
W=s.diag(8,s.sqrt(3),s.sqrt(5))*V/s.sqrt(72)
h=2*s.sqrt(5)/9
assert H.eigenvals()=={0:1,1:1,-1:1}
T=(W.H*H*W).applyfunc(s.simplify)
assert list(T.diagonal())==[h,-h,h,-h]
t=s.symbols('t',real=True)
for i,j in edges:
    g=G[i,j]/72
    d2=1-g*s.conjugate(g)
    assert d2>0
    z=(1+t*(T[i,i]+T[j,j])/2)**2-(g+t*T[i,j])*s.conjugate(g+t*T[i,j])
    slope=T[i,i]/12 if (i,j) in [(0,2),(1,3)] else 0
    assert s.simplify(z-d2-t*slope)==0 and d2>abs(slope)
    print('Branch radicand',(i,j),s.simplify(s.expand(z)))
# Equal-distance rank-four control in the nonorthogonal ray basis.
with contextlib.redirect_stdout(io.StringIO()):
    from intrinsic_planes import G as realGram
A=realGram/72
D=s.diag(1,-1,1,-1)
Y=(A*D+D*A)/2
assert Y.H==Y
for i,j in edges:
    assert s.simplify(Y[j,i]-A[j,i]*(Y[i,i]+Y[j,j])/2)==0
for sign in [1,-1]:
    # Gershgorin gives norm Y <= 4. The smallest Gram eigenvalue > .009/72.
    assert R(4,100000)<R(9,72000)
    assert (A+sign*Y/100000).is_positive_definite
print('Rank-four witness: positive effects at strength 1/100000, all six constraints zero.')
print('PASS')
