"""Exact E1 (leaf-relabeling lift) Knill-Laflamme criterion for erasure of a chart set S, from column multisets.
World = Counter{frozenset(holder charts): multiplicity}. Codewords |A~>,|B~> = normalized sums over distinct
leaf-column arrangements. Lemmas (proof in RESULT.md; brute-force validated):
 L1 diag(rho_S) equal            <=> S-pattern histograms equal
 L2 Tr_Sc|A~><B~| == 0           <=> S^c-pattern histograms differ
 L4 (pair-mixed worlds) offdiag(rho_S) equal <=> mixed-class counts mu(p,q) equal, where a mixed class is a set
    of columns with equal S^c-pattern but different S-patterns; 'pair-mixed' = every mixed class consists of
    exactly two multiplicity-1 columns.
KL(S) holds <=> L1-equal and L2-differ and L4-equal."""
from collections import Counter, defaultdict

def proj(world, S, keep):
    out=Counter()
    for c,m in world.items():
        out[(c & S) if keep else (c - S)]+=m
    return +out

def mixed_profile(world, S):
    groups=defaultdict(Counter)
    for c,m in world.items(): groups[c - S][c & S]+=m
    prof=Counter(); pairtype=True
    for g in groups.values():
        if len(g)>1:
            if len(g)!=2 or any(v!=1 for v in g.values()): pairtype=False
            prof[frozenset(g.items())]+=1
    return prof, pairtype

def kl_E1(A, B, S):
    S=frozenset(S)
    diag_eq = proj(A,S,True)==proj(B,S,True)
    cross_zero = proj(A,S,False)!=proj(B,S,False)
    pa,ta=mixed_profile(A,S); pb,tb=mixed_profile(B,S)
    offdiag_eq = (pa==pb) if (ta and tb) else None
    if not diag_eq: return 'fail_diagonal'
    if not cross_zero: return 'fail_noncommuting'
    if offdiag_eq is None: return 'unresolved'
    return 'pass' if offdiag_eq else 'fail_noncommuting'
