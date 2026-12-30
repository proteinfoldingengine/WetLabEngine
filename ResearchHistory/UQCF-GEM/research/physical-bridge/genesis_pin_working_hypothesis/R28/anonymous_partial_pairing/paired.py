"""Exact paired endpoint test on the 64 common representatives in witness.py.

The paired quotient variant allows an arbitrary scalar phase per retained
edge occurrence. Existence claims here use original, unrelaxed placements.
A failed single-split search is decisive only if no representative passes
any three faces, checked explicitly. No exceptional triangle is restricted
when deriving a lower bound. All output counts refer to the fixed input.
"""
from collections import Counter
from itertools import product, permutations, combinations
from witness import E,F,V,Z,W,TUV,ray,bar,dot,frames,formula

R = tuple(product(range(2),range(2),range(16)))


def permutations_of_list(t,u,v):
    data = [ray(t),ray(t,u),ray(t,bar(v)),ray(t,u,bar(v))]
    return sorted(set(permutations(data)))


def endpoints(rep):
    a,b,s = rep
    X,Y = frames(Z,a,0), frames(W,b,s)
    for e,(i,j) in enumerate(E):
        K = [ray(dot(X[j][r],X[i][c]),bar(dot(Y[j][r],Y[i][c])))
             for r,c in product(range(2),repeat=2)]
        result = []
        for P in permutations_of_list(*TUV[e]):
            q = [ray(x,p) for x,p in zip(K,P)]
            if ray(q[0],q[3]) != ray(q[1],q[2]):
                continue
            d = {i:ray(q[0],bar(q[1])), j:ray(q[2],bar(q[0]))}
            result.append((d,q[0]))
        yield result


def fit(options,edges):
    """Check paired row ratios, then test the row-0 scalar closure.

    For a triangle in lexicographic order, q[ab](00)*q[bc](00)=q[ac](00).
    A tree has no additional closure once its vertex row ratios agree.
    """
    relative = absolute = False
    for choices in product(*(options[e] for e in edges)):
        if any(len({d[v] for d,p in choices if v in d})>1 for v in V):
            continue
        relative = True
        if len(edges)==3 and ray(choices[0][1],choices[2][1]) != choices[1][1]:
            continue
        absolute = True
    return relative,absolute


def same_pair(r,t,i,j):
    z = r[2]^t[2]
    return (z>>i&1)==(z>>j&1)


def pass_by_parity(rep, k, es):
    """Two-edge equations or a uniform parity on the three roles."""
    a,b,s = rep
    if len(es)<2:
        return True
    if len(es)==2:
        return formula(a,b,s)[es]
    return all(((s>>i&1)^a^b)==(k&1) for i in V if i!=k)


def census():
    all_sets = sorted({tuple(e for e in f if m>>e&1) for f in F for m in range(64)})
    rows = {}
    checks = parity_checks = 0
    for r in R:
        opts = list(endpoints(r))
        assert list(map(len,opts)) == [1,4,1,8,4,8]
        for es in all_sets:
            free,exact = fit(opts,es)
            checks += 1
            assert free == exact, (r,es)
            rows[r,es] = exact
        for k,f in enumerate(F):
            for n in range(4):
                for es in combinations(f,n):
                    assert rows[r,es] == pass_by_parity(r,k,es), (r,k,es)
                    parity_checks += 1
    print("Face-specific parity checks for both phase models",parity_checks)
    print("Distinct common representative / face-edge tests",checks)
    print("Extra fits from arbitrary edge scalars",0)
    costs = {4: [], 5: [], 6: []}
    for m in range(64):
        faces = [tuple(e for e in f if m>>e&1) for f in F]
        passed = [set(r for r in R if rows[r,es]) for es in faces]
        if set.intersection(*passed):
            costs[4].append(m)
            continue
        triples = [set.intersection(*(passed[h] for h in V if h!=k)) for k in V]
        if not any(triples):
            costs[6].append(m)
            continue
        # Positive witness using native local triangle signs, sufficient for existence.
        match = next((k,d,r,t) for k in V for d in V if k!=d for r in sorted(triples[k])
                     for t in sorted(passed[k]) if same_pair(r,t,*sorted(set(V)-{k,d})))
        print("One-split witness",m,"(exceptional face, split role, shared, local)",match)
        costs[5].append(m)
    # Full mask upper bound. For each chosen common face F_d keep its three
    # roles fixed. Align each other face F_k along its shared edge.
    for d in V:
        r = next(r for r in sorted(passed[d])
                 if all(any(same_pair(r,t,*sorted(set(V)-{k,d})) for t in passed[k])
                        for k in V if k!=d))
        lifts = [r if k==d else next(t for t in sorted(passed[k])
                                    if same_pair(r,t,*sorted(set(V)-{k,d}))) for k in V]
        print("Full six upper bound",d,lifts)
    for cost,ms in costs.items():
        print("Minimum",cost,"count",len(ms),"masks",ms)
    assert list(map(len,costs.values()))==[45,13,6]
    assert costs[6]==[31,55,59,61,62,63]


if __name__ == "__main__":
    census()
