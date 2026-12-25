from itertools import product, permutations
from fractions import Fraction

D=3
I=tuple(tuple(int(i==j) for j in range(D)) for i in range(D))
def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(D)) for j in range(D)) for i in range(D))
def tr(A): return sum(A[i][i] for i in range(D))
def sq(A): return sum(x*x for row in A for x in row)
def transpose(A): return tuple(zip(*A))
# Integers A=2P. First three coordinate rays; next six pair rays, plus then minus.
vectors=[tuple(int(i==j) for i in range(D)) for j in range(D)]
for i in range(D):
    for j in range(i+1,D):
        for s in (1,-1):
            vectors.append(tuple(int(k==i)+s*int(k==j) for k in range(D)))
As=[tuple(tuple(2*I[i][j]-2*v[i]*v[j]//sum(x*x for x in v) for j in range(D)) for i in range(D)) for v in vectors]
assert all(A==transpose(A) and mm(A,A)==tuple(tuple(2*x for x in row) for row in A) for A in As)
assert tuple(tuple(sum(A[i][j] for A in As) for j in range(D)) for i in range(D))==tuple(tuple(12*x for x in row) for row in I)
assert tuple(tuple(sum(mm(A,A)[i][j] for A in As) for j in range(D)) for i in range(D))==tuple(tuple(24*x for x in row) for row in I)
prev=None; perm_witness=None; anis_witness=None; total=0
for n in range(1,5):
    weights={}; anis={}
    for w in product(range(9), repeat=n):
        B=I; M=I
        for i in w:
            B=mm(As[i],B)
            M=mm(mm(As[i],M),As[i])
        weights[w]=sq(B); anis[w]=sum(B[k][0]**2 for k in range(D))
        assert weights[w]==tr(M)
    assert sum(weights.values())==3*24**n
    assert sum(anis.values())==24**n
    assert all(weights[w]==weights[w[::-1]] for w in weights)
    if prev:
        assert all(sum(weights[w+(i,)] for i in range(9))==24*v and sum(weights[(i,)+w] for i in range(9))==24*v for w,v in prev.items())
    if perm_witness is None:
        for w in weights:
            for v in sorted(set(permutations(w))):
                if weights[w]!=weights[v]:
                    perm_witness=(w,v,str(Fraction(weights[w],3*24**n)),str(Fraction(weights[v],3*24**n))); break
            if perm_witness: break
    if anis_witness is None:
        for w in anis:
            if anis[w]!=anis[w[::-1]]:
                anis_witness=(w,w[::-1],str(Fraction(anis[w],24**n)),str(Fraction(anis[w[::-1]],24**n))); break
    # Reject substitution: replacing a word by an unequal value cannot match canonical contraction.
    unequal=next((w for w in weights if weights[w]!=weights[next(iter(weights))]),None)
    if unequal is not None:
        M=I
        for i in unequal: M=mm(mm(As[i],M),As[i])
        assert tr(M)!=weights[next(iter(weights))]
    total+=len(weights)
    print(f'n={n} words={len(weights)} normalization={sum(weights.values())}/{3*24**n} reversal=PASS contraction=PASS prefix_suffix={"PASS" if prev else "NA"} substitution={"REJECTED" if unequal is not None else "NA"}')
    prev=weights
assert perm_witness is not None and anis_witness is not None
print('total',total)
print('permutation witness',perm_witness)
print('anisotropic reversal witness',anis_witness)
