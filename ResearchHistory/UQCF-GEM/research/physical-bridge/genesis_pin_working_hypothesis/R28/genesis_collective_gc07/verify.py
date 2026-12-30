"""GC07. Run python3 verify.py without -O. Nonzero minors mod p certify rank over Q."""
from itertools import combinations
p = 1000003
points = [(1,2),(3,-1),(2,5),(-2,3),(-4,-1),(5,4)]
def rank(rows):
    piv = {}
    for row in rows:
        r = [x%p for x in row]
        for j in range(len(r)):
            if not r[j]: continue
            if j not in piv:
                u = pow(r[j],-1,p)
                piv[j] = [x*u%p for x in r]
                break
            r = [(x-r[j]*y)%p for x,y in zip(r,piv[j])]
    return len(piv)
def row(edge,n):
    i,j = edge
    x,y = points[i]
    a,b = points[j]
    # q=(1,x+iy)/sqrt(D), F=N/(D*E)
    D,E = 1+x*x+y*y,1+a*a+b*b
    A,B = 1+x*a+y*b,x*b-y*a
    N = A*A+B*B
    assert 0<N<D*E and A and D*E%p
    # row scaled by D*E/2 and chart columns at i,j by D,E
    r = [0]*(2*n)
    r[2*i:2*i+2] = [D*(A*a+B*b)-N*x,D*(A*b-B*a)-N*y]
    r[2*j:2*j+2] = [E*(A*x-B*y)-N*a,E*(A*y+B*x)-N*b]
    return r
for n in range(4,7):
    V = range(n)
    pairs = list(combinations(V,2))
    rows = {e:row(e,n) for e in pairs}
    subsets = [(set(combinations(S,2)),2*k-3) for k in range(4,n)
               for S in combinations(V,k)]
    count = rejected = hubless = checks = 0
    for G in combinations(pairs,2*n-2):
        if any(len(S.intersection(G))>bound for S,bound in subsets):
            rejected += 1
            continue
        count += 1
        hubless += all(sum(i in e for e in G)<n-1 for i in V)
        for h in G:
            assert rank([rows[e] for e in G if e!=h])==len(G)-1
            # two lifts using unnormalized (1,x+iy,sqrt(t)*z).
            # last column = (D*E/2)*dF/dt at zero
            def lift(sign):
                out=[]
                for e in G:
                    i,j=e
                    x,y=points[i]
                    a,b=points[j]
                    A=1+x*a+y*b
                    N=A*A+(x*b-y*a)**2
                    loss=sum(pow(1+sum(w*w for w in points[k]),-1,p)
                             for k in e if k in h)
                    out.append((sign*A*(e==h)-N*loss*pow(2,-1,p))%p)
                return out
            plus,minus=lift(1),lift(-1)
            assert [e for e,u,v in zip(G,plus,minus) if u!=v]==[h]
            assert any(rank([rows[e]+[w] for e,w in zip(G,c)])==len(G)
                       for c in (plus,minus))
            checks+=1
    print(n,count,rejected,hubless,checks)
