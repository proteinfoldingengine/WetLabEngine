from fractions import Fraction as F
from itertools import product
from collections import defaultdict
import sympy as s

q=[F(i,5) for i in range(-5,6)]
records=set(); groups=defaultdict(list)
for a,b,c,d in product(q,repeat=4):
    # Gram residual vector lengths and complex Cauchy-Schwarz, exact rational
    if (c-a*b)**2+d*d <= (1-a*a)*(1-b*b):
        records.add((a,b,c,d)); groups[a,b].append((c,d))
assert len(records)==3369 and len(groups)==121
pairs=0
for (a,b),zs in groups.items():
    for (c,d),(e,f) in product(zs,repeat=2):
        assert (c-e)**2+(d-f)**2 <= 4*(1-a*a)*(1-b*b)
        pairs+=1
assert pairs==166681
I=s.I; Q=s.Rational
z=Q(16,25)+I*Q(9,25)
G=s.Matrix([[1,Q(4,5),z],[Q(4,5),1,Q(4,5)],[s.conjugate(z),Q(4,5),1]])
r=G/3; t=s.conjugate(r); delta=r-t
assert G.det()==0 and G.rank()==2
assert r.charpoly().as_expr()==t.charpoly().as_expr()
assert delta.eigenvals()=={Q(-6,25):1,Q(6,25):1,0:1}
E=s.Matrix([[1,0,I],[0,0,0],[-I,0,1]])/2
assert E*E==E and E.trace()==1
assert s.trace(E*delta)==Q(6,25)
assert all(s.trace(M*delta)==0 for M in [s.diag(1,0,0),s.diag(0,1,0),s.diag(0,0,1),s.Matrix([[0,1,0],[1,0,0],[0,0,0]]),s.Matrix([[0,0,0],[0,0,1],[0,1,0]])])
print(f'grid={len(q)**4} accepted={len(records)} pairs={pairs} endpoint_rank=2 trace_distance=6/25 phase_effect_gap=6/25')
