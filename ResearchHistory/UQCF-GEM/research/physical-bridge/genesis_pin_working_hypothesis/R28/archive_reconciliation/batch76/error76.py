"""Independent replay of the one-error control suggested in Grok's review."""
from check76 import C, via, patterns, rect
T,W=patterns[1]
E=rect(W,T)&C
need=E-via
allowed=E|{(210,282)}
four=[rect([i for i,j in need if j==t],[t]) for t in (266,307,323)]
four.append(rect([147,210],[282,332]))
assert (E&via)|set.union(*four)==allowed and len(allowed-E)==1
# Any two of these four still require a forbidden cross entry.
subset={(161,266),(147,282),(238,307),(126,323)}
assert subset<=need
for i,a in subset:
    for j,b in subset:
        if i!=j:
            assert (i,b) not in allowed or (j,a) not in allowed
print('Pattern II with recorded intermediates fixed and 210->282 permitted: minimum 4')
