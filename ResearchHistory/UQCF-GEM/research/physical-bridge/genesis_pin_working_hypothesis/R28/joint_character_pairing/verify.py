from itertools import combinations_with_replacement, permutations, product
from collections import Counter
F=list(product(range(3), repeat=2))
pairs=(((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2)))
def add(a,b):return tuple((x+y)%3 for x,y in zip(a,b))
def sub(a,b):return tuple((x-y)%3 for x,y in zip(a,b))
def scale(a,k):return tuple(k*x%3 for x in a)
def pairing(W):
    return {add(W[i],W[j]) for (i,j),(k,l) in pairs if add(W[i],W[j])==add(W[k],W[l])}
def reflection(W):
    C=Counter(W)
    return {chi for chi in F if all(C[x]==C[sub(chi,x)] for x in F)}
def determinant_support(W):
    # Independent support graph perfect matching, not a numerical determinant.
    return {chi for chi in F if any(all(add(W[i],W[p[i]])==chi for i in range(4)) for p in permutations(range(4)))}
def projectively_faithful(W):
    return all(len({(a*x+b*y)%3 for x,y in W})>1 for a,b in F if (a,b)!=(0,0))
def word_spectrum(W,a,b):return sorted((a*x+b*y)%3 for x,y in W)
def matrix_maps():
    for a,b,c,d in product(range(3),repeat=4):
        if (a*d-b*c)%3:
            yield lambda w,a=a,b=b,c=c,d=d:((a*w[0]+b*w[1])%3,(c*w[0]+d*w[1])%3)
P=list(zip((0,1,2,0),(2,0,0,1)))
N=list(zip((0,1,2,0),(0,0,2,1)))
assert projectively_faithful(P) and projectively_faithful(N)
assert all(word_spectrum(P,*g)==word_spectrum(N,*g)==[0,0,1,2] for g in [(1,0),(0,1)])
assert pairing(P)==reflection(P)==determinant_support(P)=={(0,0)}
assert pairing(N)==reflection(N)==determinant_support(N)==set()
assert word_spectrum(N,1,1)==[0,1,1,1]
assert word_spectrum(P,1,1)==[1,1,2,2]
assert P==[(0,2),(1,0),(2,0),(0,1)]
# Tensor weights after permutation: w00=P0, w01=P1, w10=P2, w11=P3.
assert add(P[0],P[3])==add(P[1],P[2])
for W in (P,N):
    for perm in permutations(W):
        assert pairing(perm)==pairing(W)
    for t in F:
        assert pairing([add(w,t) for w in W])=={add(k,scale(t,2)) for k in pairing(W)}
    for T in matrix_maps():
        assert pairing([T(w) for w in W])=={T(k) for k in pairing(W)}
    # Each generator alone: 2+1+1 admits a reflected pairing.
    for i in (0,1):
        assert pairing([(w[i],0) for w in W])
assert pairing([(0,0)]*4)=={(0,0)}
assert pairing([(1,2)]*4)=={(2,1)}
assert not pairing([(0,0)]*3+[(1,0)])
# Odd-order restriction is crucial: in Z2, SWAP has three trivial/one sign weights, no equal-sum pairing.
swap=[0,0,0,1]
assert not any((swap[i]+swap[j]-swap[k]-swap[l])%2==0 for (i,j),(k,l) in pairs)
hist=Counter()
for W in combinations_with_replacement(F,4):
    a=pairing(W)
    assert a==reflection(W)==determinant_support(W)
    hist[len(a)]+=1
assert sum(hist.values())==495
print("matched individual exact spectra and faithful labeled C3^2: PASS")
print("positive joint pairing:",sorted(pairing(P)),"negative:",sorted(pairing(N)))
print("word UV spectra:",word_spectrum(P,1,1),word_spectrum(N,1,1))
print("all 24 coordinate permutations, 9 common phases, 48 generator basis maps, removal/identity/degenerate/SWAP controls: PASS")
print("495 joint weight multisets; equal-sum/reflection/determinant-support equivalence:",sorted(hist.items()))
