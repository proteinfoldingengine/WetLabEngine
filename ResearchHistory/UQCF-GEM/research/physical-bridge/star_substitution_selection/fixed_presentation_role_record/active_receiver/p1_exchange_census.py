"""Group all tight stock traces by a common pre-loss table and source edit."""
from collections import Counter, defaultdict
import json

from erased_target_census import physical_runs, tight_records
from reentry import run_cases
import vacancy_space as space


def census():
    counts = Counter()
    witnesses = {}
    paths = tight_records()
    for start, outcomes, weight in physical_runs(paths):
        groups = defaultdict(lambda:defaultdict(dict))
        for target, variants in outcomes.items():
            for path in sorted(variants):
                delivered = 0
                for i in range(2,len(path),2):
                    bit = path[i-1] ^ path[i]
                    role = (bit.bit_length()-1)%4
                    root = tuple((delivered & (0x111 << z)).bit_count() for z in range(4))
                    mass = int(bool(start & bit and not delivered & bit))
                    for fix_target in (False,True):
                        for prior,grade in (('any',()),('role',root[role]),('all',root)):
                            group = groups[fix_target,prior]
                            k = (target if fix_target else None,path[i-1],bit,grade)
                            group[k].setdefault(mass,(path,i,root))
                    delivered |= bit & start
        for (fixed,prior),index in groups.items():
            label = ('same_target' if fixed else 'any_target')+'_'+prior
            counts[label+'_keys'] += weight*len(index)
            for key,examples in index.items():
                if len(examples)!=2:
                    continue
                counts[label+'_contrasts'] += weight
                if label not in witnesses:
                    witnesses[label] = [dict(mass=m,root_before=r,loss_frame=i,
                                             path=[space.decode(n) for n in p])
                                        for m,(p,i,r) in sorted(examples.items())]
    return {key:{suffix:counts[key+'_'+suffix] for suffix in ('keys','contrasts')}
            for key in ('any_target_any','any_target_role','any_target_all',
                        'same_target_any','same_target_role','same_target_all')},witnesses


def post_loss():
    stats = Counter()
    for path,_ in run_cases(tight=False):
        delivered=0
        for i in range(2,len(path),2):
            bit=path[i-1]^path[i]
            column=0x111 << ((bit.bit_length()-1)%4)
            if delivered & path[i-1] & column:
                stats['pre_loss_with_returned_original_site']+=1
            delivered |= bit & path[0]
            assert delivered & column == path[0] & ~path[i] & column
            stats['losses']+=1
        stats['calls']+=1
    return dict(stats)


if __name__=='__main__':
    counts,witnesses=census()
    print(json.dumps(dict(groups=counts,examples=witnesses,post_loss=post_loss()),sort_keys=True,indent=2))
