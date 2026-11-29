"""Recover archived rank-dependent continuations and test bounded visible memory."""
from collections import Counter, defaultdict
from hashlib import sha1
from itertools import permutations
from unittest.mock import patch
import gzip
import json
import subprocess

from replay import DEMOS

from cut_precedence import PRIOR_SIX, completions, masks, preparations, serializations
from terminal_record import atom, atom_verifier, producer, verifier

BLOB = '9dd2e4445bca36dfe59f10fc7b7debd1ee2bc81e'
STAR = producer.Q
BRANCHES = (1,2,3,4)


def archive_rows():
    doc = producer.produce()
    plain = (json.dumps(doc,sort_keys=True,separators=(',',':'))+'\n').encode()
    archive = (DEMOS / 'v16.53-four-child-boundary' / 'evidence' / 'science'
               / 'scientific' / 'CERTIFICATE.json.gz')
    if archive.is_file():
        compressed = archive.read_bytes()
    else:
        # A sparse checkout can retain the Git blob without materializing this file.
        compressed = subprocess.check_output(['git', '-C', str(DEMOS.resolve()),
                                              'cat-file', 'blob', BLOB])
    assert gzip.decompress(compressed) == plain
    assert sha1(b'blob '+str(len(compressed)).encode()+b'\0'+compressed).hexdigest() == BLOB
    assert len(doc['records']) == 2863
    return doc['records']


def next_edit(a,b):
    changes = [(j,new^old,bool(new & (new^old))) for j,(old,new) in enumerate(zip(a,b)) if old!=new]
    (j,bit,addition), = changes
    assert bit.bit_count()==1
    return (bit.bit_length()-1,j,addition)


def family(k):
    # All labels occur below the root at entry; increasing k does not add
    # labels that exist only in metadata. The receiver is always branch 4.
    return [list(range(k)),[0],[0,1],[0]]


def cut_from_common(k,lose):
    start = producer.encode_roots(k,family(k))
    views = [[site for site in range(5) if label_mask & (1<<site)] for label_mask in start]
    receipt = atom.atomic([-1,0,0,0,0],views,lose,3)
    delta,trigger = atom_verifier.verify_atomic(receipt)
    assert (delta,trigger) == (int(lose==0),lose==0)
    after = [sum(1<<s for s in view) for view in receipt['after']]
    return after


def path_from(start,k,q):
    path = producer.normalize(start,STAR,k,[q])
    verifier.path_check(STAR,k,[q],path,start,verifier.model(STAR,[q],k)[2])
    return path


def fork(k,records=None):
    starts = [cut_from_common(k,lose) for lose in (1,0)]
    paths = []
    for q,start in enumerate(starts,1):
        assert verifier.profile_check(STAR,k,start) == [q]
        paths.append(path_from(start,k,q))
    if records is not None:
        ids = {2:(317,311,314),3:(2410,2396,2403)}[k]
        assert records[ids[0]]['start'] == producer.encode_roots(k,family(k))
        for idx,start,path in zip(ids[1:],starts,paths):
            assert records[idx]['identity'][:2] == ['R',k]
            assert records[idx]['start']==start and records[idx]['path']==path
    a,b = paths
    assert len(a)==len(b)==7*(k-1)+1
    same = [t for t,(left,right) in enumerate(zip(a,b)) if left==right]
    assert same == list(range(k,6*(k-1)+1)) and len(same)==5*(k-1)
    full = [31]*k
    hub = 3*(k-1)
    split = same[-1]
    assert a[hub]==b[hub]==full
    assert a[split]==[31]+[17]*(k-1)
    edits = [next_edit(path[split],path[split+1]) for path in paths]
    assert edits==[(4,1,False),(4,0,False)]
    assert all(verifier.profile_check(STAR,k,a[t])==[1] for t in (hub,split))
    # A fresh entry is a control. Its measured rank is one for either history.
    restarted = path_from(full,k,1)
    assert restarted[1:] == a[hub+1:] and restarted != b[hub:]
    return dict(k=k,entry_ranks=[1,2],first_common=same[0],last_common=split,
                all_full_frame=hub,consecutive_common_frames=len(same),
                next_edits=edits,total_frames=len(a)),paths


def swap_planned_assignment(k,paths):
    # This is an intervention on one return value, not an archival execution.
    # Preserve the rank passed to normalize, all guards, and every tree bit.
    original = producer.palettes
    result = []
    for q,path in enumerate(paths,1):
        calls = []
        def swap(palette,widths,rank):
            assert rank==q and widths==[1,1,1,1]
            calls.append(rank)
            return original(palette,widths,3-rank)
        with patch.object(producer,'palettes',side_effect=swap):
            try:
                producer.normalize(path[0],STAR,k,[q])
            except producer.ConstructionFailure as exc:
                attempted = exc.path
                error = str(exc.original)
            else:
                raise AssertionError('wrong destination assignment passed')
        common = path.index([31]*k)
        crossed = path[:common]+paths[2-q][common:]
        assert attempted == crossed and calls == [q]
        assert error == 'recursive call requires exact parent'
        try:
            verifier.path_check(STAR,k,[q],attempted,path[0],verifier.model(STAR,[q],k)[2])
        except verifier.InterfaceNotPreserved as exc:
            assert str(exc)=='exact canonical endpoint'
        else:
            raise AssertionError('wrong terminal rank passed the independent check')
        result.append(dict(entry_rank=q,injected_assignment_rank=3-q,producer_error=error,
                           attempted_last_frame=attempted[-1]))
    return result


def order_control():
    k=2
    starts = [cut_from_common(k,lose) for lose in (1,0)]
    counts = Counter()
    for names in permutations(BRANCHES):
        for labels in permutations(range(k)):
            paired = []
            for rank,start in enumerate(starts,1):
                raw = [1+sum(1<<i for i,n in enumerate(names,1) if start[j] & (1<<n)) for j in labels]
                path = path_from(raw,k,rank)
                paired.append(path)
                ends = {tuple(j for j,z in enumerate(path[-1]) if z & (1<<i)) for i in BRANCHES}
                assert len(ends)==rank and all(len(s)==1 for s in ends)
            assert paired[0].index([31]*k)==paired[1].index([31]*k)
            first = paired[0][-1]
            second = paired[1][-1]
            changed = [n for i,n in enumerate(names,1)
                       if any((x^y)&(1<<i) for x,y in zip(first,second))]
            assert changed == [names[-1]]
            counts[changed[0]]+=1
    return dict(differing_terminal_site_counts=counts,matched_presentations=sum(counts.values()))


def census(records):
    by_state = defaultdict(dict)
    by_mode = {}
    hub_suffix = {}
    groups = Counter()
    for ordinal,r in enumerate(records):
        if r['identity'][0]!='R' or r['q'] not in ([1],[2]):
            continue
        assert r['status']=='ok'
        q, = r['q']
        k = r['k']
        assert r['q']==verifier.profile_check(STAR,k,r['start'])
        verifier.path_check(STAR,k,[q],r['path'],r['start'],verifier.model(STAR,[q],k)[2])
        path = tuple(map(tuple,r['path']))
        full = (31,)*k
        assert path.count(full)==1
        hub=path.index(full)
        groups[k,q]+=1
        assert hub_suffix.setdefault((k,q),path[hub:])==path[hub:]
        for t,h in enumerate(path):
            key = (k,h)
            suffix=path[t:]
            by_state[key].setdefault(suffix,(ordinal,t,q))
            mode = (k,h,q,t<hub)
            assert by_mode.setdefault(mode,suffix)==suffix

    histogram = Counter(len(suffixes) for suffixes in by_state.values())
    assert groups=={(1,1):1,(2,1):31,(2,2):50,(3,1):721,(3,2):1548}
    assert histogram=={1:1984,2:358,3:9}
    small = by_state[(2,(31,29))]
    assert len(small)==3
    return dict(archived_runs=sum(groups.values()),
                by_palette_and_entry_rank={str(k):v for k,v in sorted(groups.items())},
                distinct_suffixes_per_visible_state=histogram,
                three_suffix_example=dict(label_masks=[31,29],occurrences=sorted(small.values())))


def six_site_control():
    tree, = completions(PRIOR_SIX,4)
    starts=preparations(PRIOR_SIX,tree)
    comparisons = matches = 0
    for shape,names in serializations(tree):
        for priority in permutations(sorted(PRIOR_SIX['R'])):
            histories=[]
            for rows in starts.values():
                raw=masks(rows,names,priority)
                rank=verifier.profile_check(shape,5,raw)
                path=producer.normalize(raw,shape,5,rank)
                verifier.path_check(shape,5,rank,path,raw,verifier.model(shape,rank,5)[2])
                histories.append(set(map(tuple,path)))
            matches+=bool(histories[0]&histories[1])
            comparisons+=1
    assert (comparisons,matches)==(1440,0)
    return dict(matched_presentations=comparisons,any_shared_frame=matches)


def main():
    records=archive_rows()
    summary=census(records)
    panel=[]
    controls={}
    for k in (2,3,4,5,8,16,32):
        stats,paths=fork(k,records if k in (2,3) else None)
        panel.append(stats)
        if k<4:
            controls[k]=swap_planned_assignment(k,paths)
    print(json.dumps(dict(campaign_blob=BLOB,full_campaign_records=len(records),census=summary,
                          family=panel,assignment_intervention=controls,
                          two_label_permutations=order_control(),six_site=six_site_control()),
                     sort_keys=True,indent=2))


if __name__=='__main__':
    main()
