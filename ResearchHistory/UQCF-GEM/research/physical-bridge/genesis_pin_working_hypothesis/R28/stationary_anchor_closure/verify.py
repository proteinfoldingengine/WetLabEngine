from itertools import combinations, permutations
from sympy import Matrix, eye, zeros, diag, trace


def proj(v):
    return v*v.T/(v.dot(v))


def closed(spectrum, anchors, target):
    n=len(spectrum)
    sectors=[[i for i,x in enumerate(spectrum) if x==s] for s in sorted(set(spectrum))]
    pieces=[]
    for a,v in enumerate(anchors):
        for k,I in enumerate(sectors):
            w=Matrix([v[i] if i in I else 0 for i in range(n)])
            if w!=zeros(n,1): pieces.append((a,k,w))
    comps=[]
    for a,k,w in pieces:
        hits=[j for j,c in enumerate(comps) if any(a==b or (k==l and w.dot(z)!=0) for b,l,z in c)]
        merged=[(a,k,w)]
        for j in reversed(hits): merged+=comps.pop(j)
        comps.append(merged)
    for c in comps:
        M=Matrix.hstack(*(w for a,k,w in c))
        if M.row_join(target).rank()==M.rank(): return True
    for I in sectors:
        if any(target[i]!=0 for i in range(n) if i not in I): continue
        cols=[w for a,k,w in pieces if k==sectors.index(I)]
        M=Matrix.hstack(*cols) if cols else zeros(n,0)
        if len(I)-M.rank()==1 and M.T*target==zeros(M.cols,1): return True
    return False


def commutator_basis(spectrum, anchors):
    n=len(spectrum)
    units=[]
    for i in range(n):
        for j in range(n):
            if spectrum[i]==spectrum[j]:
                E=zeros(n); E[i,j]=1; units.append(E)
    ps=[proj(v) for v in anchors]
    cols=[Matrix([x for P in ps for x in E*P-P*E]) for E in units]
    M=Matrix.hstack(*cols) if ps else zeros(0,len(units))
    return [sum((c*E for c,E in zip(v,units)),zeros(n)) for v in M.nullspace()]


def main():
    cases=0
    for spectrum in [(1,1),(1,2),(1,1,1),(1,1,2),(1,2,3),(1,1,2,2),(0,0,1,2)]:
        n=len(spectrum); e=[eye(n)[:,i] for i in range(n)]
        rays=e+[e[i]+s*e[j] for i,j in combinations(range(n),2) for s in (1,-1)]
        # exhaustive all zero/singleton anchors and pairs from first n+2 rays
        subsets=[()]+[(v,) for v in rays]+list(combinations(rays[:n+2],2))
        for A in subsets:
            B=commutator_basis(spectrum,A)
            for t in rays:
                P=proj(t)
                assert closed(spectrum,A,t)==all(X*P==P*X for X in B)
                cases+=1
    # Degenerate state: anchor e0, target e1, collateral e2 and e1+e2.
    e=[eye(3)[:,i] for i in range(3)]; a,t,b,c=e[0],e[1],e[2],e[1]+e[2]
    rho=eye(3)/3; U=Matrix([[1,0,0],[0,0,1],[0,1,0]])
    assert U*rho*U.T==rho and U*U.T==eye(3)
    assert U*proj(a)*U.T==proj(a) and U*proj(t)*U.T!=proj(t)
    assert U*proj(b)*U.T!=proj(b) and U*proj(c)*U.T==proj(c)
    assert closed((1,1,1),(a,b),t) and not closed((1,1,1),(a,c),t)
    assert not closed((1,1,1),(a,),t)
    assert all(eye(3)*proj(v)*eye(3)==proj(v) for v in (a,t,b,c))
    recovery=0
    for i in range(3):
        for j in range(3):
            E=e[i]*e[j].T
            assert U.T*(U*E*U.T)*U==E; recovery+=1
    relabel=0
    for perm in permutations(range(3)):
        W=eye(3)[:,list(perm)]
        for A in [(a,),(a,b),(a,c)]:
            assert closed((1,1,1),A,t)==closed((1,1,1),tuple(W*v for v in A),W*t); relabel+=1
    # complex control: conjugate all operators by diagonal phase, exact adjoints
    from sympy import I
    V=diag(1,I,1); L=V*U*V.H
    assert L*rho*L.H==rho and L.H*L==eye(3)
    for v,flag in [(a,False),(t,True),(b,True),(c,False)]:
        P=V*proj(v)*V.H; assert (L*P*L.H!=P)==flag
    print(f'closure_vs_commutator={cases}; matrix_units={recovery}; relabel={relabel}; complex_control=4; degenerate_minimum=1; identity=PASS')


if __name__=='__main__': main()
