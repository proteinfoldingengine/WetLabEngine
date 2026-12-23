"""Run with python3.13 via stdin in pinned v15.54 study directory."""
from copy import deepcopy
from itertools import product
from pathlib import Path
from fractions import Fraction as F
import operational_family as family
import retained_reduction as reduction
import target_equivalence as target
import operational_witness as witness
import nonclassicality_contract as contract
import verify_nonclassicality as verify

for name,op in [('C4',lambda a,b:(a+b)%4),('V4',lambda a,b:a^b)]:
    arrows={(x,op(g,x)) for g,x in product(range(4),repeat=2)}
    assert len(arrows)==16
    order4=any(op(g,op(g,x))!=x for g,x in product(range(4),repeat=2))
    assert order4==(name=='C4')
    print(name,len(arrows),order4)
c=contract.load_contract(Path.cwd().parents[3])
local,other,box=family.enumerate_raw_candidates(c)
clone=deepcopy(box)
clone['operational_table']=deepcopy(local['operational_table'])
for a in [box,clone]:
    assert family.check_admissibility(c,a)['admissible']
assert reduction.reduce_to_retained(c,box)==reduction.reduce_to_retained(c,clone)
assert not target.are_equivalent(c,box,clone)
scores=[witness.evaluate_witness(c,a)['score'] for a in (box,clone)]
assert scores==[[4,1],[2,1]]
print('same carrier and operations',scores)
assert {a*(u+v)+b*(u-v) for a,b,u,v in product([-1,1],repeat=4)}=={-2,2}
# Outside the historical list: mixture of always-00 and always-11.
t={k:{'00':F(1,3),'01':F(0),'10':F(0),'11':F(2,3)} for k in family.CONTEXTS}
assert verify._score(t)==2
result=verify._comparator(t,4)
assert result=='NO_COMPARATOR_IN_FROZEN_CLASS'
print('unequal local mixture, verifier output',result)
