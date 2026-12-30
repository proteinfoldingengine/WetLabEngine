"""Memory-bounded cross-term calculation for [104]. Argument is 02_noncommuting_readout/twin_analog.out.json."""
import json,sys
from itertools import combinations,product
from math import comb
import numpy as np
if not __debug__:
    raise RuntimeError('Assertions required')
for row in json.load(open(sys.argv[1])):
    k,m,r=(row[x] for x in ('types','held_by_source','split_types_per_history'))
    # Each arrangement gives 2^r choices on each side. Both bit strings have
    # weight 2m-r and intersection 2m-2r. Simultaneous permutations act
    # transitively on ordered string pairs of that type. Total mass is 2^r.
    bits=[set(x) for x in combinations(range(2*k),2*m-r)]
    mask=np.array([[len(x&y)==2*m-2*r for y in bits] for x in bits])
    cross=mask*(2**r/mask.sum())
    value=round(float(abs(np.linalg.eigvalsh(cross)).sum()),9)
    assert value==row['leak_trace_norm'],(row,value)
    print(k,m,r,value)
