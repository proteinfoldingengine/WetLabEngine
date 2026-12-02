"""Test every shape-preserving site order and label order on the complete rank-two A cohort."""
import json
from collections import Counter, defaultdict
from itertools import permutations, product
from common import prepared, producer, verifier, moves_and_priors, originals


def relabel(row, indices, mask_map):
    return tuple(mask_map[row[j]] for j in indices)


def backmap(sites):
    return tuple(sum((mask >> old & 1) << new for new, old in enumerate(sites)) for mask in range(128))


def main():
    ch, par, _ = verifier.cached_topology(verifier.SHAPES['A'])
    records = {}
    raw_cases = list(prepared())
    for num, shape, q, path, err in raw_cases:
        assert err is None
        by_key = defaultdict(list)
        for i, j, u, sent, prior in moves_and_priors(path, par, 7):
            by_key[tuple(path[i]),j,u].append((i,sent,prior))
        records[tuple(path[0])] = (num,q,path,by_key)
    assert len(records) == len(raw_cases)
    counts = Counter()
    examples = {}
    id_sites, id_labels = tuple(range(7)), tuple(range(3))
    for tips, outer in product(permutations((2,3,4)), permutations((5,6))):
        sites = (0,1,*tips,*outer)
        forward = backmap(sites)
        for labels in permutations(id_labels):
            if sites == id_sites and labels == id_labels:
                continue
            for initial, (num,q,path,events) in records.items():
                alt_num, new_q, other, indexed = records[relabel(initial, labels, forward)]
                assert q == new_q
                counts['fixed_input_transformed_comparisons'] += 1
                for (old,j,u), group in events.items():
                    mapped = relabel(old, labels, forward)
                    aj, au = labels.index(j), sites.index(u)
                    for k, amount, before in indexed.get((mapped,aj,au),()):
                        for i, sent, prior in group:
                            counts['matched_visits'] += 1
                            if sent == amount:
                                continue
                            counts['unequal_sent'] += 1
                            if prior[j] != before[aj]:
                                continue
                            counts['equal_label_prior'] += 1
                            if tuple(prior[h] for h in labels) != before:
                                continue
                            tags = ['equal_all_priors']
                            if labels == id_labels:
                                tags.append('site_order_only')
                            if sites == id_sites:
                                tags.append('palette_only')
                            same = len(path)-i == len(other)-k and all(
                                relabel(s,labels,forward) == tuple(t) for s,t in zip(path[i:],other[k:]))
                            if same:
                                tags.append('identical_suffix')
                            for tag in tags:
                                counts[tag] += 1
                                score = (i+k,num,sites,labels,i,k)
                                if tag in examples and examples[tag][0] <= score:
                                    continue
                                assert producer.normalize(path[0],verifier.SHAPES['A'],3,list(q)) == path
                                assert producer.normalize(other[0],verifier.SHAPES['A'],3,list(q)) == other
                                got = [originals(path,i,j,u,ch,par), originals(other,k,aj,au,ch,par)]
                                assert got == [[sent,prior[j],prior[j]+sent],[amount,before[aj],before[aj]+amount]]
                                examples[tag]=(score,dict(case=num,alternate_stock_index=alt_num,frames=[i,k],
                                    source=u,parent=par[u],label=j,start=initial,common=old,parent_grade=prior,
                                    site_order=sites,label_order=labels,typed_source_prior_posterior=got,
                                    identical_suffix=same))
    for tag in ('equal_label_prior','equal_all_priors','identical_suffix'):
        counts.setdefault(tag,0)
    return dict(counts=counts, examples={k:v[1] for k,v in examples.items()})


if __name__ == '__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
