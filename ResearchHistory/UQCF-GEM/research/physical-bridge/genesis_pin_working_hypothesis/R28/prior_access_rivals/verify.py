from itertools import product
import sympy as s
I=s.I
sites=list(product(range(4),repeat=3)); n=len(sites)
idx={v:i for i,v in enumerate(sites)}
e=lambda v:s.SparseMatrix(n,1,{(idx[v],0):1})
occ=[(0,0,0),(0,0,1),(1,1,2),(1,2,3)]
psi=sum((e(v) for v in occ),s.zeros(n,1))/2
pairs=[((0,0,0),(1,0,0)),((1,2,3),(0,2,3))]
phase_sites=[(0,0,0),(2,0,0)]
P=sum(((e(a)-e(b))*(e(a)-e(b)).T/2 for a,b in pairs),s.zeros(n))
Q=sum((e(v)*e(v).T for v in phase_sites),s.zeros(n))
E=s.eye(n); Z=(1,I,-1,-I)
assert P*P==P and Q*Q==Q and P.T==P and Q.T==Q
assert s.trace(P)==s.trace(Q)==2
assert (psi.T*P*psi)[0]==(psi.T*Q*psi)[0]==s.Rational(1,4)
def direct(z,mode):
    M=s.eye(n)
    if mode=='loss':
        for a,b in pairs:
            j,k=idx[a],idx[b]
            M[j,j]=M[k,k]=(1+z)/2 if isinstance(z,s.Basic) else s.Rational(1+z,2)
            M[j,k]=M[k,j]=(1-z)/2 if isinstance(z,s.Basic) else s.Rational(1-z,2)
    else:
        for v in phase_sites: M[idx[v],idx[v]]=z
    return M
# exact phases, including sympified +/-1
Z=tuple(map(s.sympify,Z))
def simplify(M):return M.applyfunc(s.expand)
def law(v,coords):
    d={k:s.S.Zero for k in product(range(4),repeat=len(coords))}
    for j,a in enumerate(sites):d[tuple(a[c] for c in coords)]+=s.expand(v[j]*s.conjugate(v[j]))
    return d
def recover(v):
    ab=law(v,(0,1)); bc=law(v,(1,2)); p=law(v,(1,))
    assert p[(1,)]==p[(2,)]==s.Rational(1,4)
    # Fixed A decoder: 1 -> B1; 0 -> B2. C decoder: 2 -> B1; 3 -> B2.
    success=2*(ab[(1,1)]+ab[(0,2)])
    optimal=2*sum(max(ab[(a,1)],ab[(a,2)]) for a in range(4))
    tv=2*sum(abs(ab[(a,1)]-ab[(a,2)]) for a in range(4))
    cs=2*(bc[(1,2)]+bc[(2,3)])
    return success,optimal,tv,cs
states={};basis_checks=0;law_checks=0
for mode,R in [('loss',P),('never',Q)]:
    states[mode]=[]
    for z in Z:
        U=E+(z-1)*R; V=direct(z,mode)
        assert simplify(U-V)==s.zeros(n)
        assert simplify(U.H*U)==E
        assert simplify(U*direct(s.conjugate(z),mode))==E
        for j in range(n):
            assert simplify(U[:,j]-V[:,j])==s.zeros(n,1)
            basis_checks+=1
        v=simplify(U*psi);states[mode].append(v)
        for coords in [(0,),(1,),(2,),(1,2)]:
            assert law(v,coords)==law(psi,coords);law_checks+=1
        expected=(3-s.re(z))/4 if mode=='loss' else s.Rational(1,2)
        assert recover(v)==(expected,expected,2*expected-1,1)
    assert states[mode][0]==psi
    assert simplify(direct(-s.S.One,mode)**2)==E
    assert simplify(direct(-s.S.One,mode)**2*psi)==psi
    assert states[mode][2]*states[mode][2].H!=psi*psi.H
    print(mode,'fixed decoder',','.join(str(recover(v)[0]) for v in states[mode]))
for j,z in enumerate(Z):
    for k,w in enumerate(Z):
        expected=(3+s.conjugate(z)*w)/4
        for mode in states:
            assert s.expand((states[mode][j].H*states[mode][k])[0])==expected
assert states['loss'][2]*states['loss'][2].H!=states['never'][2]*states['never'][2].H
# Four independently detectable damage controls.
reject=0
# omitted spectator swap breaks the marginal matching
U=E-(e(pairs[1][0])-e(pairs[1][1]))*(e(pairs[1][0])-e(pairs[1][1])).T
assert law(U*psi,(0,))!=law(psi,(0,));reject+=1
# omitted inverse fails complete endpoint equality
assert direct(-s.S.One,'loss')*psi!=psi;reject+=1
# decoder changed to constant (accuracy no longer 1 at transfer)
assert 2*sum(law(states['loss'][2],(0,1))[(a,1)] for a in range(4))==s.Rational(1,2)!=recover(states['loss'][2])[0];reject+=1
# phase on two occupied sites spoils the matched Gram
bad=psi-e(occ[0])-e(occ[1])
assert (psi.H*bad)[0]!=(psi.H*states['loss'][2])[0];reject+=1
print('basis images',basis_checks,'fixed law checks',law_checks,'complex Gram entries',16,'damage controls',reject)
print('same full endpoint density and identity composite on all 64 inputs; both nonconstant midpoints')
