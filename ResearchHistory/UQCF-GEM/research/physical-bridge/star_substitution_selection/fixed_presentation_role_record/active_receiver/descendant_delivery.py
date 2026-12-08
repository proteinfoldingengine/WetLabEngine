"""Replay each physical presentation of the hidden-descendant controls."""
from collections import Counter
from hashlib import sha1
from importlib.util import module_from_spec, spec_from_file_location
from itertools import permutations, product
import json

from recursive_p1_packet import SOURCE, verifier
import producer


def exact_engine():
    path=SOURCE.parent/'v16.25-pruning-refinement-closure/engine.py'
    raw=path.read_bytes()
    assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='e9c576a2590c8e16812f1b3fa0436111e3648f1c'
    spec=spec_from_file_location('exact_p1',path)
    mod=module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


EXACT=exact_engine()
ARMS={'A_only':('0','0','0','2'), 'B_only':('0','1','0','0'),
      'left_birth':('01','0','0','2'), 'right_birth':('0','01','0','2')}


def presentation(order,flip_a,flip_b,roles,leaves):
    names=['R']
    tree=[]
    for child in order:
        names.append(child)
        if child=='C':
            tree.append(())
            continue
        tree.append(((),()))
        pair=[child+'1',child+'2']
        names.extend(pair[::-1] if (flip_a if child=='A' else flip_b) else pair)
    holdings=dict(R='0123',A='01',B='02',C='3',**dict(zip(('A1','A2','B1','B2'),leaves)))
    start=[sum(1<<v for v,name in enumerate(names) if str(role) in holdings[name]) for role in roles]
    return tuple(tree),names,start


def replay(tree,names,start,roles):
    ch,par,internal=verifier.topology(tree)
    ranks=verifier.profile_check(tree,4,start)
    _,_,end=verifier.model(tree,ranks,4)
    trace=[]
    path=producer.normalize(start,tree,4,ranks,trace=trace)
    verifier.path_check(tree,4,ranks,path,start,end)
    assert trace[0]['kind']=='anchor' and trace[0]['end']==0 and roles[trace[0]['label']]==0
    assert {names[ch[0][i]] for i in trace[0]['pair']}=={'A','B'}
    owners=[[1<<v if row & (1<<v) else 0 for v in ch] for row in start]
    root_start=tuple(row[0] for row in owners)
    rooted=[]
    moves=[]
    first_positive=None
    for index,(before,after) in enumerate(zip(path,path[1:]),1):
        z,=[i for i in range(4) if before[i]!=after[i]]
        bit=before[z]^after[z]
        v=bit.bit_length()-1
        gain=bool(after[z]&bit)
        cargo=owners[z][v]
        if gain:
            assert cargo==0
        else:
            parent=par[v]
            fine = tuple(i for i in ch if before[z] & (1 << i))
            coarse = tuple(i for i in ch if after[z] & (1 << i))
            parents = tuple(par.get(i, -1) for i in ch)
            for birth in ch:
                birth_bit = 1 << birth
                if not start[z] & birth_bit:
                    continue
                source = [int(bool(owners[z][i] & birth_bit)) for i in fine]
                expected = tuple(
                    int(bool((owners[z][i] | (cargo if i == parent else 0)) & birth_bit))
                    for i in coarse
                )
                assert EXACT.push_between(parents, fine, coarse, source) == expected
            if cargo and first_positive is None:
                first_positive=(names[v],roles[z])
            if cargo and parent==0 and not rooted:
                assert tuple(row[0] for row in owners)==root_start
                rooted.append((names[v],roles[z],tuple(sorted(names[i] for i in ch if cargo & (1<<i))),index))
            owners[z][parent]|=cargo
            owners[z][v]=0
        moves.append((names[v], '+' if gain else '-',roles[z]))
    edge,z,births,cut=rooted[0]
    root_final=owners[roles.index(z)][0]
    assert all(root_final & (1<<names.index(b)) for b in births)
    surface=tuple(m for m in moves if m[0] in ('A','B','C'))
    target={names[i]:sorted(roles[j] for j,mask in enumerate(end) if mask&(1<<i)) for i in ch}
    return dict(packet=(edge,z,births),cut=cut,first=moves[0],first_positive=first_positive,
                surface=surface,target=target,rank=dict(zip((names[i] for i in internal),ranks)),
                path=moves,root_grade=sum(1 for i in ch if root_final&(1<<i)))


def run():
    summaries={name:{k:Counter() for k in ('packet','first','first_positive','cut','root_grade')}
               for name in ARMS}
    examples={}
    crossings=Counter()
    combined=0
    for order,fa,fb,roles in product(permutations('ABC'),(False,True),(False,True),permutations(range(4))):
        sample={}
        for arm,leaves in ARMS.items():
            tree,names,start=presentation(order,fa,fb,roles,leaves)
            item=replay(tree,names,start,roles)
            sample[arm]=item
            expected={'A_only':('A',1,('A',)),'B_only':('B',2,('B',)),
                      'left_birth':('A',1,('A','A1')),'right_birth':('A',1,('A','A2'))}[arm]
            assert item['packet']==expected
            for k,b in summaries[arm].items():
                b[item[k]]+=1
            if arm not in examples:
                examples[arm]=item
            if arm in ('A_only','B_only'):
                other='B_only' if arm=='A_only' else 'A_only'
                _,_,other_start=presentation(order,fa,fb,roles,ARMS[other])
                supplied=verifier.profile_check(tree,4,other_start)
                assert supplied!=verifier.profile_check(tree,4,start)
                try:
                    crossed=producer.normalize(start,tree,4,supplied)
                    _,_,goal=verifier.model(tree,supplied,4)
                    verifier.path_check(tree,4,supplied,crossed,start,goal)
                except (producer.ConstructionFailure,verifier.InterfaceNotPreserved,ValueError) as exc:
                    crossings[type(exc).__name__]+=1
                else:
                    raise AssertionError('crossed target accepted')
        for arm in ('left_birth','right_birth'):
            assert sample[arm]['surface']==sample['A_only']['surface']
            assert sample[arm]['target']==sample['A_only']['target']
            assert sample[arm]['rank']==sample['A_only']['rank']
        combined+=1
    assert combined==576
    return dict(presentations_per_arm=combined,crossed_rejections=dict(crossings),examples=examples,
                distributions={a:{k:[dict(value=v,count=n) for v,n in sorted(b.items())]
                for k,b in summary.items()} for a,summary in summaries.items()})


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
