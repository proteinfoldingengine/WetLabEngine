from itertools import permutations
from fractions import Fraction as F

def key(i,j):
    return tuple(sorted((i,j)))

def tally(graph):
    raw=set(graph)
    plain=weighted=0
    fixed_pair=True
    for p in permutations(range(8)):
        if {key(p[i],p[j]) for i,j in raw} != raw:
            continue
        plain += 1
        fixed_pair &= {p[0],p[1]}=={0,1}
        if all(graph[key(p[i],p[j])]==w for (i,j),w in graph.items()):
            weighted += 1
    return plain,weighted,fixed_pair

graph={(0,1):F(1,2)}
for i in range(3):
    t=[F(2,25),F(4,750),F(5,750)][i]
    r=[F(119,200),F(3,5),F(121,200)][i]
    graph[0,2+i]=(1+t)/2
    graph[1,2+i]=(1-t)/2
    graph[key(2+i,5+i)]=(1+r)/2
    graph[key(2+(i+1)%3,5+i)]=(1-r)/2
original=tally(graph)
del graph[0,1]
without=tally(graph)
assert original==(12,1,True) and without==(12,1,True), (original,without)
print("GC22 n=3 automorphisms: unweighted 12, weighted 1; anchor pair fixed setwise, with or without calibration edge")
