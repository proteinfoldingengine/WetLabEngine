"""Exact, standalone Batch 41 reconstruction. Standard library only.

This is a new check of the repaired center_access_growth/RESULT.md and a
finite diagnostic for its coarse-graining identity. It does not run the
historical workflow or claim to re-screen the 16 files of the law search.
"""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
import json


def check(test, label):
    if not test:
        raise AssertionError(label)


def eye(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def outer(v):
    # Every control here admits real amplitudes.
    return [[Q(x * y, sum(z*z for z in v)) for y in v] for x in v]


def linear(a, b, x=1, y=1):
    return [[x*s+y*t for s, t in zip(r, u)] for r, u in zip(a, b)]


def mul(a, b):
    return [[sum(x*y for x, y in zip(r, c)) for c in zip(*b)] for r in a]


def tr(a):
    return sum(r[i] for i, r in enumerate(a))


def law(atoms, rho):
    result = [tr(mul(z, rho)) for z in atoms]
    check(min(result) >= 0 and sum(result) == 1, 'probability law')
    return result


def tv(p, q):
    return Q(sum(abs(x-y) for x, y in zip(p, q)), 2)


def conditional_center(atoms, rho):
    # E_Z(rho) for orthogonal atoms of a commutative algebra.
    n = len(rho)
    result = [[Q(0)] * n for _ in range(n)]
    for z, mass in zip(atoms, law(atoms, rho)):
        result = linear(result, z, 1, mass / tr(z))
    return result


def controls():
    I = eye(4)
    a, b, c, d = map(outer, I)
    p, s = linear(a,b), linear(c,d)
    q, r = linear(a,c), linear(b,d)

    # C1. sigma_z tensor I has a negative eigenvalue. Its positive
    # spectral projection is a valid effect in M_2 tensor I.
    Z = linear(p,s,1,-1)
    check(tr(mul(Z,c)) == -1 and linear(I,Z,Q(1,2),Q(1,2)) == p, 'observable')
    check(tv(law([I],a),law([I],c)) == 0 and
          tv(law([p,s],a),law([p,s],c)) == 1, 'C1')

    # C2. A smaller algebra can erase old central weights without retention.
    rho = linear(a,b,Q(1,2),Q(1,2))
    out = conditional_center([q,r],rho)
    check(out == linear(I,I,Q(1,4),0) and law([p,s],rho)[0] == 1
          and law([p,s],out)[0] == Q(1,2), 'C2')

    # C3. Changing the basis by source label manufactures a contrast.
    zero, one = map(outer, eye(2))
    plus, minus = outer([1,1]), outer([1,-1])
    comp, had = [zero,one], [plus,minus]
    check(tv(law(comp,zero), law(had,zero)) == Q(1,2), 'C3')

    # C4. Pinching by the joint swap sectors preserves the input law.
    F = [I[j] for j in (0,2,1,3)]
    anti = linear(I,F,Q(1,2),-Q(1,2))
    sym = linear(I,F,Q(1,2),Q(1,2))
    sectors = [anti,sym]
    check(mul(F,F) == I and mul(F,r) != mul(r,F), 'swap and local reader')
    for state, weight in [(a,0),(c,Q(1,2))]:
        pinched = linear(state, mul(mul(F,state),F), Q(1,2),Q(1,2))
        check(law(sectors,state) == law(sectors,pinched) == [weight,1-weight], 'C4')

    # C5. Strict growth alone need not reveal a particular pair.
    distances = [tv(law(comp,x), law(comp,y))
                 for x, y in [(zero,one),(zero,plus),(plus,minus)]]
    check(distances == [1,Q(1,2),0], 'C5')

    # C6. At the middle stage the retained algebra still contains blocks.
    # Its tracial expectation preserves both input diagonal states.
    u = linear(a,c,Q(1,2),Q(1,2))
    v = linear(b,d,Q(3,4),Q(1,4))
    coarse, fine = [p,s], [a,b,c,d]
    for state in [u,v]:
        middle = linear(mul(mul(p,state),p),mul(mul(s,state),s))
        final = conditional_center(fine,middle)
        check(state == middle == final and law(coarse,state) == law(coarse,final),
              'C6 persistence')
    trajectory = [tv(law(reader,u),law(reader,v))
                  for reader in [[I],coarse,fine,coarse]]
    check(trajectory == [0,Q(1,4),1,Q(1,4)], 'C6 contrast')
    return {'C1_to_C6':'pass','C5_TV':list(map(str,distances)),
            'C6_initial_middle_final_old_at_final':list(map(str,trajectory))}


def partitions(n):
    if n == 0:
        yield ()
        return
    for part in partitions(n-1):
        yield part + ((n-1,),)
        for j in range(len(part)):
            yield part[:j] + (part[j]+(n-1,),) + part[j+1:]


def diagnostic():
    # A finite regression, not a proof. Use integer quarter-units for
    # masses and doubled TV units for every comparison.
    parts = list(partitions(4))
    laws = [p for p in product(range(5),repeat=4) if sum(p)==4]
    counts = Counter()
    for old, new in product(parts,repeat=2):
        children = [[j for j,c in enumerate(new) if set(c)<=set(block)]
                    for block in old]
        if sum(map(len,children)) != len(new):
            continue
        counts['refinements_including_identity'] += 1
        for u,v in product(laws,repeat=2):
            delta = [y-x for x,y in zip(u,v)]
            before = [sum(delta[i] for i in atom) for atom in old]
            after = [sum(delta[i] for i in atom) for atom in new]
            check(before == [sum(after[i] for i in ch) for ch in children],
                  'old signed mass preserved')
            gain = sum(map(abs,after)) - sum(map(abs,before))
            cancellation = sum(min(sum(max(after[i],0) for i in ch),
                                   sum(max(-after[i],0) for i in ch))
                               for ch in children)
            mixed = any(min(after[i] for i in ch) < 0 < max(after[i] for i in ch)
                        for ch in children)
            check(gain == 2*cancellation and (gain>0) == mixed, 'gain')
            counts['ordered_comparisons'] += 1
            if old != new:
                counts['strict_gain' if gain else 'strict_refinement_no_gain'] += 1
    check(len(parts)==15 and len(laws)==35 and counts['ordered_comparisons']==73500,
          'domain')
    return dict(counts,partitions=len(parts),quarter_grid_laws=len(laws))


if __name__ == '__main__':
    print(json.dumps(dict(controls=controls(),diagnostic=diagnostic()),
                     indent=2,sort_keys=True))
