"""Score the single missing parent label at each of the three productive siblings."""
from hashlib import sha256
from pathlib import Path
import json
import sys
entry=Path(sys.argv.pop(1))
assert sha256((entry/"test_entry.py").read_bytes()).hexdigest()=="e20073467e7d6ecfdc535dd1c6b2ff52a870509ca66eb5230f49342c33d48c67"
sys.path.insert(0,str(entry))
from test_entry import left, native, packed, menu, update
from functools import cache
@cache
def completions(state):
    vals=(*state,31)
    @cache
    def tree(p, others):
        if not others: return 1
        return sum(forest(p,others,k) for k in range(2,min(4,others.bit_count())+1))
    @cache
    def forest(p,subset,k):
        if not k: return int(not subset)
        if subset.bit_count()<k:return 0
        first=subset & -subset
        block=subset
        total=0
        while block:
            if block & first:
                rest=forest(p,subset^block,k-1) if k>1 or block==subset else 0
                if rest:
                    vertices=block
                    while vertices:
                        v=vertices & -vertices
                        vertices-=v
                        i=v.bit_length()-1
                        if vals[i]&vals[p]==vals[i]:
                            total+=rest*tree(i,block^v)
            block=(block-1)&subset
        return total
    return tree(11,(1<<11)-1)
assert completions(left)==len(native["completions"](packed(left)))
def score(state):
    old=completions(state)
    out={}
    for child in (1,6,10):
        missing=state[7] & ~state[child]
        if not missing: continue
        assert missing.bit_count()==1
        if (child,missing) not in menu(state,31):
            out[child]={"gain":missing,"allowed":False}
            continue
        new=completions(update(state,(child,missing)))
        assert new >= old
        out[child]={"gain":missing,"allowed":True,"compatible_after":new,"added":new-old}
    return {"compatible_before":old,"candidates":out}
# The archive stops at 100,000 enumerated maps. Raise only its resource limit
# for an independent check against the exact unlabeled-child partition recurrence.
import ast
from collections import Counter
from test_entry import s
import copy
f=copy.deepcopy(s["completions"])
limits=[n for n in ast.walk(f) if isinstance(n,ast.Constant) and n.value==100000]
assert len(limits)==1
limits[0].value=150000
ns={"Counter":Counter}
exec(compile(ast.Module(body=[f],type_ignores=[]),"archive-with-larger-budget","exec"),ns)
a=update(left,(10,4))
for state in (a,update(left,(6,1)),update(a,(6,1))):
    assert completions(state)==len(ns["completions"](packed(state)))
print(json.dumps({"initial":score(left),"after_site10":score(a)},indent=2))
