"""Independent finite control. Enumerate increasing rooted trees with <=5 vertices."""
from itertools import product, combinations_with_replacement
pairs=triples=failed=0
for n in range(1,6):
    for parents in product(*(range(i) for i in range(1,n))):
        parent=(0,)+parents
        views=[set(i for i in range(n) if mask>>i&1) for mask in range(1,2**n,2)
               if all(mask>>parent[i]&1 for i in range(n) if mask>>i&1)]
        def project(x,V):
            y=[0]*n
            for i,w in enumerate(x):
                while i not in V:
                    i=parent[i]
                y[i]+=w
            return tuple(y)
        def sources(V):
            for a,b in combinations_with_replacement(sorted(V),2):
                yield tuple(int(i==a)+int(i==b) for i in range(n))
        for A,B in product(views,repeat=2):
            union=A|B
            possible={(project(s,A),project(s,B)) for s in sources(union)}
            for a,b in product(sources(A),sources(B)):
                j=project(a,A&B)
                if j!=project(b,A&B):
                    continue
                pairs+=1
                x=tuple(u+v-w for u,v,w in zip(a,b,j))
                assert project(x,A)==a and project(x,B)==b
                assert (min(x)>=0)==((a,b) in possible)
                failed+=int(min(x)<0)
            for C in views:
                triples+=1
                for i in range(n):
                    x=tuple(int(j==i) for j in range(n))
                    assert project(project(x,A|B),A)==project(x,A)
                    assert project(project(x,A),B)==project(x,A&B)
                    assert project(project(x,A|B|C),A|B)==project(x,A|B)
print(pairs,"compatible ordered source pairs,",failed,"infeasible,",triples,"ordered view triples checked for projection identities")
