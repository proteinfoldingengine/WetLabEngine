"""Direct physical-set construction for the two prepared shapes; no stock imports."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, permutations, product
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
O,S,T = (1,2,5),(3,4),(6,7,8)


def physical(outer, source, anchor, pal, vacant=False, wide=False):
    k = len(pal)
    rows = ([set(range(k)),{3},{0,1,2},{0},{1},{4,5},{4},{4},{5}] if wide else
            [set(range(k)),{2},{0,1},{0},{0},{3,4},{3},{3},{4}])
    event = 2 if wide else 1
    if vacant:
        rows[2].remove(event)
    codes = []
    histories = [tuple(frozenset(row) for row in rows)]
    child = {0:outer,2:source,5:anchor}
    def edit(v,z,add):
        assert (z not in rows[v]) == add
        if add:
            rows[v].add(z)
        else:
            rows[v].remove(z)
        codes.append(2*(9*z+v)+add)
        histories.append(tuple(frozenset(row) for row in rows))
    def replace(v,old,new):
        footprint = [site for site in (v,*child.get(v,())) if old in rows[site]]
        assert new not in rows[v] and footprint
        for site in footprint:
            edit(site,new,True)
        for site in reversed(footprint):
            edit(site,old,False)
    slots = []
    first_read = trim = None
    for branch in outer:
        input_roles = [z for z in pal if z in rows[branch]]
        kept = input_roles[:2 if branch==5 or branch==2 and wide else 1]
        if branch==2 and not wide:
            for v in source:
                for z in input_roles:
                    if z not in rows[v]:
                        edit(v,z,True)
            for v in source:
                for z in input_roles[1:]:
                    edit(v,z,False)
        elif branch==2 and wide:
            assert tuple(source)==S and tuple(pal)==tuple(range(6)) and [rows[i] for i in S]==[{0},{1}]
        elif branch==5:
            first_read = len(codes)
            overlaps = [{*rows[u]} & rows[v] for u,v in combinations(anchor,2)]
            assert [x for x in overlaps if x] == [{4 if wide else 3}]
            first, second = input_roles
            for v,z in zip(anchor,(first,second,first)):
                old, = rows[v]
                if old!=z:
                    replace(v,old,z)
        for z in input_roles[len(kept):]:
            if branch==2 and z==event:
                trim = len(codes)
            edit(branch,z,False)
        slots.extend((branch,z) for z in kept)
    # Realize the canonical disjoint blocks. Each slot explicitly carries its
    # physical owner and live label. An in-branch exchange uses one outside slot.
    def put(i,z):
        v, old = slots[i]
        replace(v,old,z)
        slots[i]=(v,z)
    def exchange(i,j):
        vi, a = slots[i]
        vj, b = slots[j]
        assert vi!=vj
        put(i,b)
        put(j,a)
    for i,z in enumerate(pal[:len(slots)]):
        if slots[i][1]==z:
            continue
        occupied = [j for j,(_,label) in enumerate(slots) if label==z]
        if not occupied:
            put(i,z)
            continue
        j, = occupied
        if slots[i][0]!=slots[j][0]:
            exchange(i,j)
        else:
            pivot=next(n for n,(v,_) in enumerate(slots) if v!=slots[i][0])
            exchange(i,pivot)
            exchange(j,pivot)
            exchange(i,pivot)
    phase = 'absent' if trim is None else 'pre' if trim < first_read else 'post'
    return bytes(codes),histories,phase


def word(states, indices):
    output=[]
    for frame in states:
        row=tuple(frame[v] for v in indices)
        if not output or output[-1]!=row:
            output.append(row)
    return tuple(output)


def signature(table):
    return dict(Counter('+'.join(sorted(group)) for group in table.values()))


def verify(doc):
    tables={s:defaultdict(dict) for s in ('tip3','joint','all_sites')}
    digest=sha256()
    counts=Counter()
    domain=list(product(permutations(O),permutations(S),permutations(T),permutations(range(5))))
    for i, args in enumerate(domain):
        codes, states, phase=physical(*args)
        digest.update(bytes([len(codes)])+codes)
        counts[phase]+=1
        for name, sites in [('tip3',(3,)),('joint',(0,1,3,4,5,6,7,8)),('all_sites',tuple(range(9)))]:
            key=word(states,sites)
            tables[name][key].setdefault(phase,i)
        # First nontrivial tip state is {0,1}. The next is the retained source role.
        third=word(states,(3,))[2][0]
        assert third==({1} if phase=='absent' else {0})
        (final_role,) = states[-1][3]
        assert (args[3].index(final_role)<2) == (args[0].index(2)<args[0].index(5))
        if phase=='pre':
            clean, other, other_phase=physical(*args,vacant=True)
            digest.update(bytes([len(clean)])+clean)
            assert other_phase=='absent' and states[5:]==other
            assert word(states[:5],(3,)) != word(other[:1],(3,))
            counts['coalesced']+=1
            counts['matched_returns']+=int(1 in states[-1][2])
    assert counts==doc['counts'] and digest.hexdigest()==doc['digest']
    for name, data in tables.items():
        report=doc['partitions'][name]
        assert signature(data)==report['classes'] and len(data)==report['distinct']
        pairs={'+'.join(p) for group in data.values() for p in combinations(sorted(group),2)}
        assert pairs==set(report['examples'])
        for pair,ref in report['examples'].items():
            a,b=ref['cases']
            ix={'tip3':(3,), 'joint':(0,1,3,4,5,6,7,8), 'all_sites':tuple(range(9))}[name]
            ac,ap,at=physical(*domain[a])
            bc,bp,bt=physical(*domain[b])
            assert [at,bt]==pair.split('+') and word(ap,ix)==word(bp,ix)
            assert bytes(e for e in ac if (e//2)%9 in ix).hex()==ref['edits']
    for label,args,wide in [('narrow_example',domain[doc['narrow_example']['case']],False),
                            ('wide_example',(O,S,T,tuple(range(6))),True)]:
        codes,states,_=physical(*args,wide=wide)
        clean,other,_=physical(*args,vacant=True,wide=wide)
        ex=doc[label]
        assert ex['factual']==codes.hex() and ex['vacant']==clean.hex()
        guard=ex['guard']
        assert states[guard['factual']]==other[guard['initially_vacant']]
        assert (guard['writes'],guard['factual'])==((4,29) if wide else (6,17))
        if wide:
            assert states[1:]==other and word(states,(0,1,3,4,5,6,7,8))==word(other,(0,1,3,4,5,6,7,8))
    return dict(counts=counts,words={name:signature(table) for name,table in tables.items()},
                frame_digest=digest.hexdigest())


if __name__=='__main__':
    doc=json.loads((HERE/'paths.json').read_bytes())
    result=verify(doc)
    domain=list(product(permutations(O),permutations(S),permutations(T),permutations(range(5))))
    def check_pair(ids, phases, receipt):
        arms=[physical(*domain[j]) for j in ids]
        assert [arm[2] for arm in arms]==phases
        assert arms[0][0]==arms[1][0]==bytes.fromhex(receipt)
        assert arms[0][1]==arms[1][1]
    ex=doc['partitions']['all_sites']['examples']['post+pre']
    check_pair(ex['cases'],['post','pre'],ex['edits'])
    rejected=[]
    for fault,ids,phases,receipt in [
        ('duplicate run', [ex['cases'][0]]*2, ['post','pre'], ex['edits']),
        ('reversed precedence',ex['cases'],['pre','post'],ex['edits']),
        ('missing last primitive',ex['cases'],['post','pre'],ex['edits'][:-2])]:
        try:
            check_pair(ids,phases,receipt)
        except AssertionError:
            rejected.append(fault)
        else:
            raise AssertionError('corruption passed: '+fault)
    result['rejected_controls']=rejected
    print(json.dumps(result,sort_keys=True,separators=(',',':')))
