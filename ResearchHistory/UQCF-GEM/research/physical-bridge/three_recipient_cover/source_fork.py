"""Run beside the two frozen #221 replay scripts."""
from collections import defaultdict, Counter
from itertools import product, permutations
import json
from independent import reconstruct
from replay import outer

def run():
    counts = Counter()
    tables = defaultdict(lambda: defaultdict(dict))
    witnesses = {}
    for initial in product(range(3), repeat=4):
        if len(set(initial)) != 3:
            continue
        for order in permutations(range(4)):
            for palette in permutations(range(3)):
                edits, frames, events, endpoint = reconstruct(initial, order, palette)
                stock, peak = outer(initial, order, palette, False)
                assert stock == edits and peak <= 1
                counts['calls'] += 1
                for cut, x, donor, receiver, original, _, active in events:
                    counts['transfers'] += 1
                    if not original:
                        continue
                    prefix = edits[:cut-1]
                    assert all(e != 2*(10*x+2+donor) for e in prefix)
                    before = frames[cut-1]
                    assert edits[cut-1:cut+1] == bytes([2*(10*x+2+donor),2*(10*x+2+receiver)+1])
                    assert [i for i,row in enumerate(before) if not row & (1<<x)] == [receiver]
                    counts['original'] += 1
                    base = (initial,tuple(before),x,receiver)
                    case = dict(initial=initial, order=order,palette=palette, rows=before,
                                label=x, donor=donor, receiver=receiver,cut=cut,
                                unsettled=active, prefix=prefix.hex(), word=edits.hex(),endpoint=endpoint)
                    local_words = tuple(bytes(e for e in prefix if (e//2)%10 == site) for site in range(10))
                    for criterion, extra in [('physical',()),('palette',(palette,)),('prefix',(prefix,)),
                                             ('prefix_palette',(prefix,palette)),('endpoint',(endpoint,)),
                                             ('endpoint_palette',(endpoint,palette)),
                                             ('local_palette',(local_words,palette)),
                                             ('sole_local_palette',(local_words,palette)),
                                             ('local_endpoint',(local_words,endpoint)),
                                             ('sole_prefix_palette',(prefix,palette))]:
                        if criterion.startswith('sole_') and active != 1:
                            continue
                        donors = tables[criterion][base+extra]
                        if donor not in donors and donors and criterion not in witnesses:
                            witnesses[criterion] = [next(iter(donors.values())),case]
                        donors.setdefault(donor,case)
    summary = {name:[len(groups),sum(len(v)>1 for v in groups.values())] for name,groups in tables.items()}
    return dict(counts=dict(counts),groups_and_mixed=summary,witnesses=witnesses)
if __name__ == '__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
