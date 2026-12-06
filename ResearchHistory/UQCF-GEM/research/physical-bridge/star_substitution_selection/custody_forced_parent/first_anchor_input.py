"""Read the original anchor selection and resolve its recursive indices to physical sites."""
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import gzip
import json
import sys

from silent_repair_case25 import pinned


def edits(path):
    for before, after in zip(path, path[1:]):
        z, = [i for i,(a,b) in enumerate(zip(before,after)) if a != b]
        bit = before[z] ^ after[z]
        assert bit.bit_count() == 1
        yield z, bit.bit_length()-1, '+' if after[z] & bit else '-'


def observe(producer, verifier, tree, start, q):
    result = {}
    def capture(frame, event, arg):
        if frame.f_code is not producer._normalize.__code__:
            return None
        if event != 'line' or frame.f_lineno != 99 or result:
            return capture
        local = frame.f_locals
        if not local['middle']:
            return capture
        sites = list(range(len(local['nodes'])))
        labels = list(range(local['k']))
        frame_count = 0
        cursor = frame.f_back
        while cursor:
            if cursor.f_code is producer._normalize.__code__:
                upper = cursor.f_locals
                frame_count += len(upper['path'])-1
                sites = [upper['vs'][v] for v in sites]
                labels = [upper['labels'][z] for z in labels]
            cursor = cursor.f_back
        result.update(frame=frame_count,sites=sites,labels=labels,raw=local['state'][:],
                      chosen=[sites[local['children'][i]] for i in local['chosen']],
                      physical_label=labels[local['anchor']])
        return capture

    previous = sys.gettrace()
    try:
        sys.settrace(capture)
        path = producer.normalize(start, tree, len(start), q)
    finally:
        sys.settrace(previous)
    verifier.path_check(tree,len(start),q,path,start,verifier.model(tree,q,len(start))[2])
    nodes = producer.layout(tree)
    site = result['sites'][0]
    children = nodes[site]
    candidates = [(a,b,z) for a,b in combinations(children,2) for z,mask in enumerate(start)
                  if mask >> a & 1 and mask >> b & 1]
    assert candidates[0] == (*result['chosen'],result['physical_label'])
    branch = result['sites']
    before_read = list(edits(path[:result['frame']+1]))
    assert all(v not in branch or (v==site and sign=='+') for _,v,sign in before_read)
    # Independent local-input prediction, including filters at saturated ancestors.
    parent = {child:v for v,cs in enumerate(nodes) for child in cs}
    target = dict(zip((v for v,cs in enumerate(nodes) if cs),q))
    ancestors = []
    v = site
    while v:
        ancestors.append((parent[v],v))
        v = parent[v]
    kept = list(range(len(start)))
    for ancestor, child in reversed(ancestors):
        if target[ancestor] != 1:
            assert target[ancestor] == len(nodes[ancestor])
            kept = [z for z in kept if start[z] >> child & 1]
    predicted = [1 + sum(1 << i for i,v in enumerate(branch[1:],1) if start[z] >> v & 1)
                 for z in kept]
    assert kept == result['labels'] and predicted == result['raw']
    result['entry_candidates'] = candidates
    result['prefix_edits'] = len(before_read)
    result['pre_read_losses'] = sum(s=='-' for _,_,s in before_read)
    return result,path


def run(root):
    sub = 'v16.52-recursive-ternary-composition/'
    base = root/'ResearchHistory/UQCF-GEM/demos'/sub
    p = pinned(root,'ternary',sub+'producer.py','90108c926299ca7cb66dca6acc4530bafcdb4a7e')
    sys.path.insert(0,str(base))
    check = pinned(root,'validator',sub+'verifier.py','93fb1a7f40e304fc8fd05767a086b912cf4288a6')
    aggregate = pinned(root,'grades','v16.23-overlap-descent/engine.py','b18f52109ccff9c7dc77542d3b8f3e5d5989102a')
    atomic = pinned(root,'cut','v16.26-consistency-increment-law/engine.py','c10ac57f988a439144e21898bd2b33ece0838a9b')
    validate = pinned(root,'cut_check','v16.26-consistency-increment-law/verify.py','91cd1e507e955683e744fbdbb0745cac19d66cb3')
    certificate = (base/'evidence/science/scientific/CERTIFICATE.json.gz').read_bytes()
    assert sha256(certificate).hexdigest()=='374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9'
    cases=json.loads(gzip.decompress(certificate))['cases']
    archives={}
    for i in (4599,4521):
        case=cases[i]
        spec=case['spec']
        hit,path=observe(p,check,p.TREES[spec['tree']],case['start'],spec['q'])
        assert path==case['path']
        archives[i]=hit

    tree=(((),()),((),(),()))
    parents=(-1,0,1,1,0,4,4,4)
    x,y,z=range(3)
    a,b,c=5,6,7

    def apply(state,role,v,sign):
        row=state[role]
        if sign=='+':
            assert v not in row and parents[v] in row
            row[v]=[]
            return []
        receipt=atomic.atomic(parents,[tuple(sorted(r)) for r in state],role,v)
        validate.verify_atomic(receipt)
        packet=row.pop(v)
        row[parents[v]].extend(packet)
        return sorted(packet)

    def local_glue(state):
        views=[tuple(v-4 for v in sorted(row) if v>=4) for row in state[:2]]
        grades=[tuple(len(row[v+4]) for v in view) for row,view in zip(state,views)]
        try:
            source=aggregate.glue((-1,0,0,0),*views,*grades,positive=True)
        except ValueError as error:
            return dict(compatible=False,reason=str(error))
        return dict(compatible=True,source=list(map(int,source)))

    def fixture(tag):
        rows=[{x,y,z},{x,y,z},{x,y},{x},{x,y,z},{x,y},{x,z},{y}]
        state=[{v:[v] for v in range(8)} for role in range(3)]
        for role in (x,y,z):
            for v in reversed(range(1,8)):
                if role not in rows[v]:
                    apply(state,role,v,'-')
        if tag=='empty_x':
            for v in (a,b):
                apply(state,x,v,'-')
                apply(state,x,v,'+')
        if tag=='empty_y':
            apply(state,x,c,'+')
            for v in (a,c):
                apply(state,y,v,'-')
                apply(state,y,v,'+')
            apply(state,x,c,'-')
        if tag=='remove_b_x':
            apply(state,x,b,'-')
        if tag=='exterior':
            apply(state,y,2,'-')
        start=[sum(1<<v for v in r) for r in state]
        assert check.profile_check(tree,3,start)==[1,1,2]
        hit,path=observe(p,check,tree,start,[1,1,2])
        prefix=list(edits(path[:hit['frame']+1]))
        positive=[]
        for role,v,s in prefix:
            packet=apply(state,role,v,s)
            if packet:
                positive.append([role,v,packet])
        at_read=local_glue(state)
        leg_packets=[[role,u,w,list(state[role][u]),list(state[role][w])]
                     for u,w,role in hit['entry_candidates']]
        first=None
        for k,(role,v,s) in enumerate(edits(path[hit['frame']:]),hit['frame']+1):
            packet=apply(state,role,v,s)
            if v==a:
                first=dict(frame=k,role=role,site=v,sign=s,originals=packet,
                           parent=parents[v],after=local_glue(state))
                break
        assert first and first['sign']=='-'
        return dict(start=start,hit=hit,leg_packets=leg_packets,local_glue=at_read,
                    positive_prefix=positive,first_at_a=first,path=path)

    fixtures={name:fixture(name) for name in ('baseline','empty_x','empty_y','remove_b_x','exterior')}
    baseline=fixtures['baseline']
    for name in ('empty_x','empty_y'):
        f=fixtures[name]
        assert f['start']==baseline['start'] and f['path']==baseline['path']
        assert not f['local_glue']['compatible'] and f['hit']['physical_label']==x
    assert baseline['local_glue']['compatible']
    assert fixtures['empty_x']['leg_packets']==[[x,a,b,[],[]],[y,a,c,[a],[c]]]
    assert fixtures['empty_y']['leg_packets']==[[x,a,b,[a],[b]],[y,a,c,[],[]]]
    assert fixtures['empty_x']['first_at_a']['originals']==[a]
    assert fixtures['empty_y']['first_at_a']['originals']==[]
    assert fixtures['remove_b_x']['hit']['physical_label']==y
    assert [fixtures[key]['first_at_a']['role'] for key in ('baseline','remove_b_x')]==[y,x]
    assert all(f['first_at_a']['after']['compatible'] for f in fixtures.values())
    assert fixtures['exterior']['hit']['raw']==baseline['hit']['raw']
    assert fixtures['exterior']['hit']['frame']!=baseline['hit']['frame']
    assert fixtures['exterior']['positive_prefix']!=baseline['positive_prefix']
    return dict(archived=archives,fixture=fixtures)


if __name__=='__main__':
    print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
