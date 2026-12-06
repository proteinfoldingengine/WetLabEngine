"""One registered nested fixture, preserving physical labels across original recursive calls."""
from collections import Counter
from itertools import permutations
from pathlib import Path
import json
import sys

from first_anchor_input import edits
from silent_repair_case25 import pinned


def run(root):
    folder='v16.52-recursive-ternary-composition/'
    worker=pinned(root,'ternary',folder+'producer.py','90108c926299ca7cb66dca6acc4530bafcdb4a7e')
    sys.path.insert(0,str(root/'ResearchHistory/UQCF-GEM/demos'/folder))
    check=pinned(root,'validator',folder+'verifier.py','93fb1a7f40e304fc8fd05767a086b912cf4288a6')
    cut=pinned(root,'atomic','v16.26-consistency-increment-law/engine.py','c10ac57f988a439144e21898bd2b33ece0838a9b')
    verify=pinned(root,'atomic_check','v16.26-consistency-increment-law/verify.py','91cd1e507e955683e744fbdbb0745cac19d66cb3')
    rows={'R':{0,1,2,3},'A':{0,1,2},'U':{0,1},'V':{0,1},'Z':{2},'B':{0,1},'C':{3}}
    orderings=tuple(permutations(range(4)))
    examples={}
    tally=Counter()
    loss_orders=Counter()
    failures=Counter()
    final_owner_examples={}
    for outer in permutations(('A','B','C')):
        tree=tuple(((),(),()) if c=='A' else () for c in outer)
        children=worker.layout(tree)
        parents=tuple(next((u for u,cs in enumerate(children) if v in cs),-1) for v in range(7))
        for inner in permutations(('U','V','Z')):
            addresses=['R']
            for name in outer:
                addresses.append(name)
                if name=='A':
                    addresses.extend(inner)
            source=addresses.index('B')
            receiver=addresses.index('A')
            twin_sites={addresses.index('U'),addresses.index('V')}
            initial=[sum(1<<v for v,name in enumerate(addresses) if z in rows[name]) for z in range(4)]
            for released in (0,1):
                kept=1-released
                start=initial.copy()
                start[released]^=1<<source
                receipt=cut.atomic(parents,[tuple(v for v in range(7) if m>>v&1) for m in initial],
                                   released,source)
                verify.verify_atomic(receipt)
                assert start==[sum(1<<v for v in ys) for ys in receipt['after']]
                assert check.profile_check(tree,4,start)==[2,2]
                for palette in orderings:
                    observed={}
                    def watch(f,event,arg):
                        if event=='call' and f.f_code is worker._normalize.__code__ and len(f.f_locals['t'])==3:
                            return lines
                    def lines(f,event,arg):
                        s=f.f_locals
                        if event=='line' and f.f_lineno==99:
                            depth='outer' if s['t']==tree else 'inner'
                            observed[depth]=(s['state'][:],s['chosen'],s['anchor'])
                            if depth=='inner':
                                enclosing=f.f_back.f_back.f_locals
                                observed['binding']=enclosing['labels'][:]
                        if event=='line' and f.f_lineno==125 and s['t']!=tree:
                            observed['sweep']=s['path'][:]
                        return lines
                    previous=sys.gettrace()
                    try:
                        sys.settrace(watch)
                        path=worker.normalize(start,tree,4,[2,2],list(palette))
                    except worker.ConstructionFailure as exc:
                        failures[str(exc.original)]+=1
                        continue
                    finally:
                        sys.settrace(previous)
                    canonical=check.model(tree,[2,2],4)[2]
                    check.path_check(tree,4,[2,2],path,start,[canonical[palette.index(z)] for z in range(4)])
                    assert observed['outer'][2]==kept
                    assert {outer[i] for i in observed['outer'][1]}=={'A','B'}
                    binding=observed['binding']
                    assert binding[0]==kept and binding[observed['inner'][2]]==kept
                    assert {inner[i] for i in observed['inner'][1]}=={'U','V'}
                    local_losses=list(edits(observed['sweep']))
                    physical=[(binding[z],inner[v-1],sign) for z,v,sign in local_losses]
                    assert len(physical)==2 and set(physical)=={(released,t,'-') for t in ('U','V')}
                    # Use the actual expanded path, so a subtree replay cannot fabricate a delivery.
                    owners={(z,v):v for z,m in enumerate(initial) for v in range(7) if m>>v&1}
                    owners[released,source]=0
                    received=[]
                    retained_at_sweep=None
                    for z,v,sign in edits(path):
                        if sign=='+':
                            continue
                        packet=[u for (role,u),owner in owners.items() if role==z and owner==v]
                        for u in packet:
                            owners[z,u]=parents[v]
                        if v in twin_sites and len(received)<2:
                            assert z==released and packet==[v] and parents[v]==receiver
                            received.append(addresses[v])
                            if len(received)==2:
                                retained_at_sweep=sorted(addresses[u] for (role,u),w in owners.items()
                                                         if role==released and w==receiver)
                    assert received==[t for _,t,_ in physical]
                    assert set(retained_at_sweep)=={'A','U','V'}
                    tally[str(released)]+=1
                    loss_orders[''.join(received)]+=1
                    if outer==('A','B','C') and inner==('U','V','Z') and palette==(0,1,2,3):
                        examples[str(released)]=dict(source_cut=addresses[source],released= released,
                            inner_masks=observed['inner'][0],inner_sweep=observed['sweep'],
                            local_to_outer=binding,selected_physical_role=kept,
                            deliveries=physical,originals_at_A=retained_at_sweep)
                        final_owner_examples[str(released)]={addresses[v]:addresses[owners[released,v]]
                                                             for v in twin_sites}
    assert sum(tally.values())+sum(failures.values())==2*24*6*6
    if not failures:
        assert examples['0']['inner_sweep']==examples['1']['inner_sweep']
    return dict(successful=tally,construction_failures=failures,orders_of_delivery=loss_orders,
                examples=examples,final_twin_owners_in_example=final_owner_examples)


if __name__=='__main__':
    print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
