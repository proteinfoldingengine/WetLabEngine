"""Additional coordinator check. Run beside verify.py."""
from verify import D, edits
from collections import Counter
def shells(s):
    seen = set()
    front = {s}
    counts = []
    for _ in range(4):
        counts.append(len(front))
        seen.update(front)
        front = {t for x in front for t in edits(x)} - seen
    return tuple(counts)
pairs = Counter((shells(x),shells(y)) for x,y in D.items() if max(x)<15)
print(pairs)
if pairs != Counter({((1,7,21,48),(1,7,21,46)):96}):
    raise ValueError("distance mismatch")
