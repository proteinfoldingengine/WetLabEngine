"""Exact finite controls. Python 3.10+, standard library only."""
from itertools import product, permutations, combinations
from fractions import Fraction as F
def check(ok):
    if not ok: raise ValueError("control failed")
def det(t,r):
    a,b,c=t
    return 1-3*r*r+2*a*b*c*r**3
def factors(X,R,T):
    return all(R(x)!=R(y) or T(x)==T(y) for x,y in product(X,repeat=2))
triples=list(product((-1,1),repeat=3))
r=F(3,4)
X=[x for x in triples if det(x,r)>=0]
check(1-r*r>0 and len(X)==4 and all(a*b==c for a,b,c in X))
print("det (+,-)",det((1,1,1),r),det((1,1,-1),r))
for i,j,k in permutations(range(3)):
    target=lambda x:x[k]
    pair=lambda x:(x[i],x[j])
    check(factors(X,pair,target) and not factors(X,lambda x:x[i],target))
    check(all(x[i]*x[j]==x[k] for x in X))
    for sign in (-1,1):
        check(sorted(x[i] for x in X if x[k]==sign)==[-1,1])
    check(not factors(triples,pair,target))
print("ordered recovery tests",6)
def support(x,y):
    return sum(a!=b for a,b in zip(x,y))
print("directed distinct pairs",sum(support(x,y)==2 for x,y in permutations(X,2)))
check(all(support(x,y)==2 for x,y in permutations(X,2)))
maps=list(product(X,repeat=4))
bijections=[m for m in maps if len(set(m))==4]
check(len(bijections)==24 and tuple(X) in bijections)
print("self maps, bijections, stationary bijections",len(maps),len(bijections),sum(m==tuple(X) for m in bijections))
for m in bijections:
    for x in X:check(m.index(m[X.index(x)])==X.index(x))
check(all(det(t,F(1,3))>0 for t in triples))
print("weak contrast admissible",len(triples))
# Fixed family of requested tasks: all subsets of the three coordinates.
# Compare every four-valued record against the joint task.
cases=0
for k in range(4):
    for J in combinations(range(3),k):
        tasks=[lambda x,j=j:x[j] for j in J]
        joint=lambda x:tuple(t(x) for t in tasks)
        for vals in product(range(4),repeat=4):
            record=lambda x:vals[X.index(x)]
            check(factors(X,record,joint)==all(factors(X,record,t) for t in tasks))
            cases+=1
print("joint-task checks",cases)
# Coexisting fixed records on disjoint sets of classical registers.
for a,b,c in X:
    check((a,b,c)==(a,b,a*b))
    check((b,c)==(b,a*b) and b*c==a)
print("static assignments",len(X))
