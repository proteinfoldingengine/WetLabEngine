"""Compare the entire normalized paired Gram output of the two methods."""
import axis as A
import axis_gram as B
from itertools import combinations, product
from collections import Counter
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError('Use assertions')
def standard(G):
    # Relabel each role's classes by first occurrence, in ascending face order.
    order=[]
    label=[]
    for i in A.V:
        seen=[]
        for k in A.faces[i]:
            x=G[k][i]
            if x not in seen:
                seen.append(x)
                order.append(x)
        label.append(''.join(str(seen.index(G[k][i])) for k in A.faces[i]))
    return tuple(label),order
def vector_set():
    result=set()
    for p in A.patterns():
        G=A.groups(p)
        key,order=standard(G)
        mode,answers=A.solve(G)
        for q,_,_,d in answers:
            rows=tuple(tuple(A.dot(d[x][b],d[y][b]) for x,y in combinations(order,2)) for b in (0,1))
            result.add((key,rows,q))
    return result
def gram_set():
    result=set()
    for key,roles,F in B.partitions():
        for mats in B.signs(roles,F,Counter()):
            if any(all(mats[0][u][v]!=None for u in f for v in h) and
                   B.det(mats[0],f,h)*B.det(mats[1],f,h)<0 for f,h in combinations(F,2)):
                continue
            plan=B.order_gluing(mats[0],F)
            for (M,s),(N,t) in product(*(B.complete(m,plan,F) for m in mats)):
                if s!=t: continue
                v=B.costs(roles,M,N)
                if v is None: continue
                rows=tuple(tuple(T[i][j] for i,j in combinations(range(6),2)) for T in (M,N))
                result.add((key,rows,max(v[0])))
    return result
a,b=vector_set(),gram_set()
assert a==b and len(a)==168
print('Equal complete sets of (equality pattern, both Gram triangles, squared distance)',len(a))
print('Feasible patterns',len(set(k for k,r,d in a)))
print('Minimum squared distance',min(d for k,r,d in a))
print('All minimizers',sorted(k for k,r,d in a if d==Q(1,9)))
