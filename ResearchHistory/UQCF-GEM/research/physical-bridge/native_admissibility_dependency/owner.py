"""Single-owner selection controls. An equivariant choice must fix each input symmetry."""
from anonymous import V,N,example,encode,decode,relabel,product,permutations
for n in (14,7):
    X=example(n)
    Y=encode(X)
    back={H:e for e,H in Y.items()}
    def symmetry(p):
        q=[back[frozenset(p[i] for i in Y[e])] for e in V]
        assert relabel(Y,p,q)==Y and relabel(X,p,q)==X
        return p,q
    allowed={e:set(X[e]) for e in V}
    swapped=set()
    for shift in product(range(n),repeat=N//n):
        for sign in product((-1,1),repeat=N//n):
            for swap in permutations(range(N//n)):
                p,q=symmetry([swap[i//n]*n+(shift[i//n]+sign[i//n]*(i%n))%n for i in V])
                for e in V:
                    if q[e]!=e:continue
                    allowed[e]={v for v in allowed[e] if p[v]==v}
                    if all(p[i]!=i for i in Y[e]):swapped.add(e)
    assert swapped==set(V) and not any(allowed.values())
    generators=[]
    for block in range(N//n):
        for f in (lambda x:x+1,lambda x:-x):
            generators.append(symmetry([block*n+f(i%n)%n if i//n==block else i for i in V]))
    if n==7:generators.append(symmetry([(i+n)%N for i in V]))
    def invariant(assignment):
        return all(all(p[assignment[e]]==assignment[q[e]] for e in V) for p,q in generators)
    total=ok=0
    for choice in product(*(sorted(Y[e]) for e in V)):
        total+=1
        ok+=invariant(choice)
    assert total==2**N and ok==0 and decode(Y)==X
    print('cycle size',n,'swappable records',len(swapped),'fixed owners in input',sum(map(len,allowed.values())),
          'invariant ownership assignments',ok,'of',total)
