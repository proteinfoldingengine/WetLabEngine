"""Exploratory exact-rank order check for the five writes after the common prefix."""
from itertools import permutations
from collections import Counter
import json
start=(3,1,15)
goal=(15,1,1)
toggles=[(0,2),(0,3),(2,1),(2,2),(2,3)]
accepted=[]
for order in permutations(toggles):
    state=list(start)
    for z,v in order:
        state[z]^=1<<v
        if 15 not in state:  # rank one requires a label covering every leaf
            break
    else:
        assert tuple(state)==goal
        accepted.append(order)
assert len(accepted)==12 and all(all(z==0 for z,v in p[:2]) for p in accepted)
print(json.dumps({'total':120,'accepted':len(accepted),'first_recipients':dict(Counter(p[0][1] for p in accepted))},indent=2))
