from collections import defaultdict, Counter
from itertools import product
groups = defaultdict(list)
for e in product(range(3),repeat=5):
    state = sum(e)%4,e[-1]
    omega = sum(abs(u-v) for u,v in zip(e,e[1:]))%5,(e[0]+2*e[2]+e[4])%5
    groups[state,omega].append(e)
print('observable groups by number of distinct event strings',sorted(Counter(map(len,groups.values())).items()))
assert len(groups)==151
errors=0
for events in groups.values():
    labels=[kind==0 for e in events for kind in range(6)]
    assert set(labels)=={False,True}
    errors+=min(labels.count(False),labels.count(True))
print('minimum exact-label mistakes under equal row weights',errors,'of',6*3**5)
assert errors==243
print('singleton example',next((k,v) for k,v in groups.items() if len(v)==1))
