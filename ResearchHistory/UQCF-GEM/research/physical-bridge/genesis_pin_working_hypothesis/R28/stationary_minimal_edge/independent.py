from itertools import combinations, product
from fractions import Fraction
# Complex integers only. Pair operations are exact.
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a): return a[0],-a[1]
def add(a,b): return a[0]+b[0],a[1]+b[1]
def sub(a,b): return a[0]-b[0],a[1]-b[1]
def positive(a): return a[1]==0 and a[0]>0
def same(a,b): return positive(mul(a,conj(b)))
one=(1,0)
z=[(0,0),(1,1),(1,-1),(0,2)]
w=[(0,0),(2,0),(-1,1),(1,1)]
E=list(combinations(range(4),2))
T=[(one,one,one),(one,(1,-1),one),(one,one,one),((3,-4),(2,1),(13,-9)),(one,(1,-1),(1,-1)),((3,4),(13,-9),(2,1))]
def overlap(v,i,j):
    a,b=v[i],v[j]
    return [[add(one,mul(b,conj(a))),sub(b,a)],[conj(sub(a,b)),add(one,mul(conj(b),a))]]
# For each orientation and edge the rank-one quotient determines endpoint row-phase ratios.
# This independently decides every forest via the intersection of endpoint constraints.
orientations=list(product(range(2),repeat=2))
endpoint={}
for e,h in orientations:
    for k,(i,j) in enumerate(E):
        X,Y=overlap(z,i,j),overlap(w,i,j)
        t,u,v=T[k]
        Q=[[mul(mul(mul(mul(t,conj(v) if r else one),u if s else one),conj(X[r][s]) if e else X[r][s]),Y[r][s] if h else conj(Y[r][s])) for s in range(2)] for r in range(2)]
        assert all(q!=(0,0) for row in Q for q in row)
        assert same(mul(Q[0][0],Q[1][1]),mul(Q[0][1],Q[1][0]))
        endpoint[e,h,k,i]=mul(Q[0][0],conj(Q[0][1]))
        endpoint[e,h,k,j]=mul(Q[1][0],conj(Q[0][0]))
def forest_fit(subset,o):
    for i in range(4):
        v=[endpoint[*o,k,i] for k in subset if i in E[k]]
        if v and not all(same(v[0],a) for a in v): return False
    return True
triangles={tuple(k for k,edge in enumerate(E) if set(edge)<=set(face)) for face in combinations(range(4),3)}
counts=[]
for n in range(4):
    good=bad=0
    for subset in combinations(range(6),n):
        if subset in triangles: continue
        ok=[o for o in orientations if forest_fit(subset,o)]
        if ok: good+=1
        else: bad+=1
        if n==3: assert not ok,subset
        if n<=2: assert ok,subset
    counts.append((n,good,bad))
print('forest subset counts (size, compatible, incompatible):',counts)
# Explicit minimal star: two incident edge sets force opposite singleton orientations.
for a,b in [(0,1),(1,2),(0,2)]:
    print('star pair', E[a],E[b], [''.join(map(str,o)) for o in orientations if forest_fit((a,b),o)])
