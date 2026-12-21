"""Bounded archival controls; not historical producer/checker replay."""
from itertools import combinations, product
V=tuple(range(6))
H=set(combinations(V,2))-{(4,5)}
def edge(u,v): return tuple(sorted((u,v)))
def subs(v):
    return [set(c) for n in range(len(v)+1) for c in combinations(v,n)]
sets=subs(V)
covers=[C for C in sets if len(C)<=4 and all(C.intersection(e) for e in H)]
assert covers==[{0,1,2,3}]
def matchings(v):
    if not v: yield set(); return
    a,*tail=v
    for b in tail:
        for m in matchings([x for x in tail if x!=b]):
            yield {edge(a,b)}|m
M=[G for G in matchings(list(V)) if G<=H]
assert len(M)==12
def neigh(G,I): return {v for e in G if I.intersection(e) for v in e}-I
def independent(G,I): return not any(set(e)<=I for e in G)
def reserve(G,a):
    return any(I and independent(G,I) and len(I)>len(neigh(G,I)) and not (I & C & {v for v in V if a[v]==1}) for C in covers for I in sets)
def escapes(G,a):
    out=[]
    for v in V:
        T={e for e in G if v in e}
        if a[v]<2 and not any(v not in C for C in covers): continue
        if not T: out.append(('V',v))
        for w,z in product(V,repeat=2):
            if len({v,w,z})==3 and edge(v,w) in H and edge(w,z) in H and T<={edge(v,w)}:
                out.append(('X',v,w,z))
    return out
n=0
for G,a in product(M,product((1,2),repeat=6)):
    E=escapes(G,a)
    assert E and all(x[0]=='X' for x in E)
    assert all(len(I)<=len(neigh(G,I)) for I in sets if independent(G,I))
    assert not reserve(G,a)
    n+=1
assert n==768
print(f'Perfect matching: {len(M)} matchings x 64 profiles = {n}; X yes, static reserve no.')
G={edge(u,v) for u in [1,2] for v in [3,4,5]}
a=(1,1,1,2,1,1)
assert reserve(G,a) and not escapes(G,a)
assert reserve(G,(2,1,1,2,1,1)) and ('V',0) in escapes(G,(2,1,1,2,1,1))
print('Opposite boundary: static reserve yes, first escape no; duplicate pinned type permits V.')
# Check the named substitution's shared saturated bridge floor.
G={(0,4),(1,5),(2,3)}
a=(2,)*6
stars={v:{e for e in H if v in e} for v in V}
F={(v,i):set(stars[v]) for v in V for i in range(a[v])}
x=(0,0); y=(4,0); bridge=(0,4)
def support(e): return sum(e in S for S in F.values())
def covers4():
    labels=list(F)
    return any(set().union(*(F[u] for u in C))==H for k in range(1,5) for C in combinations(labels,k))
def safe():
    return all(support(e)>=(a[e[0]]+a[e[1]] if e in G else 1) for e in H) and covers4() and all(any(S<=star for star in stars.values()) for S in F.values())
assert safe()
for e in sorted(F[x]-{bridge}): F[x].remove(e); assert safe()
F[x].add((1,4)); assert safe()
for e in sorted(stars[4]-F[x]): F[x].add(e); assert safe()
assert support(bridge)==4
F[y].remove(bridge)
assert support(bridge)==3 and not safe()
print('Named substitution: already-counted bridge support 4 -> 3 violates floor 4.')
# Exhaust all two-view prefix-closed covers of a small tree, all positive evidence K.
parents={1:0,2:1,3:1,4:0}
U=set(range(5))
def anc(v):
    s={v}
    while v: v=parents[v];s.add(v)
    return s
def pref(S): return 0 in S and all(anc(v)<=S for v in S)
P=[S for S in subs(tuple(U)) if pref(S)]
def leaves(S): return {v for v in S if not any(v!=w and v in anc(w) for w in S)}
def B(K,Y): return {0}|set().union(*(anc(v) for v in Y&leaves(K|Y)))
tested=0
for K,Y,Z in product(P,repeat=3):
    T=Y|Z
    if not K<=T: continue
    assert B(K,Y)|B(K,Z)==T
    for i,W in enumerate((Y,Z)):
        for Fout in P:
            if not Fout<=W: continue
            if not B(K,W)<=Fout:
                Q=K|W
                l=next(l for l in leaves(Q)&W if l not in Fout)
                assert l!=0 and pref(Q-{l}) and (W|(Q-{l}))==Q
                assert l not in Fout|(Q-{l})
    tested+=1
print(f'Positive-extension safety: {tested} two-view K/cover tuples; omitted mandatory tip countercontrols passed.')
# Core write projection identity on an exhaustive small support alphabet.
core={0,1}; alphabet={0,1,2}; checked=0
for S in subs(tuple(alphabet)):
    for a in alphabet:
        full=S^{a}; effect=(S&core)^{a} if a in core else S&core
        assert full&core==effect
        checked+=1
print(f'Core projection: {checked} exact toggles; adaptive equality follows by induction for common commands/masks.')
