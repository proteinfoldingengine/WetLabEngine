"""Native path replays, alternative orders, direct controls, and compact-width checks."""
from collections import Counter,defaultdict
from itertools import combinations,permutations,product
from pathlib import Path
import argparse,gzip,hashlib,json,random
import model_run as w
import swap_worker
from remote_edits import crossings,marked_receiver

HERE=Path(__file__).resolve().parent
def save(out,name,data):
    payload=(json.dumps(data,sort_keys=True,separators=(',',':'))+'\n').encode()
    if name.endswith('.gz'):
        with (out/name).open('wb') as f:
            with gzip.GzipFile(filename='',fileobj=f,mode='wb',mtime=0) as z:z.write(payload)
    else:(out/name).write_bytes(payload)

def freeze(rows):
    return tuple((k,tuple(sorted(v))) for k,v in sorted(rows.items()))

def trace(result,branch):
    names=result['names'];palette=result['palette']
    word=[]
    for f,g in zip(result['path'],result['path'][1:]):
        j,=(j for j in range(len(f)) if f[j]!=g[j])
        change=f[j]^g[j]
        assert change.bit_count()==1
        name=names[change.bit_length()-1]
        if name==branch or name.startswith(branch+'.'):
            word.append((name,palette[j],bool(g[j]&change)))
    return word

def widths(result):
    return [result['width'][v] for v in ('G','H','A','B')]

def pair(tree,raw,after,pal=None):
    p=w.run(tree,raw,pal);q=w.run(tree,after,pal)
    assert p['profile']['G']==q['profile']['G']==2
    assert p['profile']['H']==1 and q['profile']['H']==2
    assert all(p['profile'][v]==q['profile'][v] for v in p['profile'] if v!='H')
    return p,q

def binary_arms(tree,rows):
    (site,label,after,receipt),=w.cuts(tree,rows)
    assert not w.cuts(tree,after)
    assert (receipt['trigger'],receipt['tau_before'],receipt['tau_after'])==(True,1,2)
    return site,label,after,receipt

def sample_trace(result):
    return {k:result[k] for k in ('names','palette','path','steps','profile','width')}

def order_tree(tree,rng,root_order,inner_order):
    def walk(node):
        name,cs=node
        if name=='G':cs=tuple(cs[k] for k in root_order)
        elif name=='H':cs=tuple(cs[k] for k in inner_order)
        elif cs:cs=tuple(rng.sample(list(cs),len(cs)))
        return name,tuple(walk(c) for c in cs)
    return walk(tree)

def controls(out):
    tree,raw=w.fixture();site,label,after,receipt=binary_arms(tree,raw)
    before_norm,after_norm=pair(tree,raw,after)
    assert w.pairs(raw)==w.pairs(after) and w.pairs(raw)[2]==1
    assert w.pairs(before_norm['end'])==(1,2,1) and w.pairs(after_norm['end'])==(2,3,0)
    assert (widths(before_norm),widths(after_norm))==([4,3,2,3],[5,5,2,3])
    normal_forms=[]
    for res in (before_norm,after_norm):
        assert not w.cuts(tree,res['end'])
        twice=w.run(tree,res['end'])
        assert twice['end']==res['end']
        normal_forms.append(dict(repeat_steps=twice['steps'],enabled_losses=0))
    assert len({freeze(s) for s in (raw,after,before_norm['end'],after_norm['end'])})==4
    save(out,'matched_native_paths.json.gz',dict(tree=tree,receipt=receipt,uncut=sample_trace(before_norm),
                                                cut=sample_trace(after_norm)))
    inner=tree[1][0]
    direct=[]
    for arm in (raw,after):
        restricted={n:arm[n] for n in w.layout(inner)[0]}
        normalized=w.run(inner,restricted)
        cs=[normalized['end'][n] for n in ('U','V','R')]
        direct.append(dict(active=len(set.union(*map(set,cs))),overlaps=sorted(len(a&b) for a,b in combinations(cs,2))))
    assert [d['active'] for d in direct]==[3,5]
    n_cases=0;streams=Counter();boundary_events=Counter();rng=random.Random(251129)
    for ro in permutations(range(3)):
        for lo in permutations(range(3)):
            for _ in range(2):
                t=order_tree(tree,rng,ro,lo)
                pal=rng.sample(list(range(7)),7)
                p,q=pair(t,raw,after,pal)
                assert (w.pairs(p['end']),w.pairs(q['end']))==((1,2,1),(2,3,0))
                same=tuple(b for b in ('A','B') if trace(p,b)==trace(q,b))
                if t[1][0][0] in ('A','B'):assert t[1][0][0] in same
                starts=crossings(t,p);finals=crossings(t,q)
                assert finals
                boundary_events[str((bool(starts),finals[-1]['receipt']['trigger']))]+=1
                streams[','.join(same) or 'neither']+=1;n_cases+=1
    # Matched same-site counterfactual with equal edit size.
    t,alt=w.family(1);alt={**alt}
    alt['U.1']=frozenset([7]);alt['U']=alt['U']-{1}|{7}
    for n in ('G','H','R'):alt[n]=alt[n]|{7}
    opts=w.cuts(t,alt);assert sorted((r,x) for r,x,_,_ in opts)==[('R',0),('R',7)]
    plain=w.run(t,alt)
    interventions=[]
    for r,x,arm,rec in opts:
        result=w.run(t,arm)
        interventions.append(dict(lost=x,site=r,trigger=rec['trigger'],equal_to_uncut=result['end']==plain['end'],
                                  shared=w.pairs(result['end'])[2]))
    assert {(r['trigger'],r['equal_to_uncut'],r['shared']) for r in interventions}=={(True,False,0),(False,True,1)}
    return dict(sites=len(raw),labels=len(raw['G']),only_initial_atomic_loss=[site,label],
                remote_initial=w.pairs(raw)[2],uncut_width=widths(before_norm),cut_width=widths(after_norm),
                pair_order=['H-A','H-B','A-B'],uncut_pairs=w.pairs(before_norm['end']),cut_pairs=w.pairs(after_norm['end']),
                steps=[before_norm['steps'],after_norm['steps']],global_h=[receipt['h_before'],receipt['h_after']],
                isolated_source=direct,normal_forms=normal_forms,matched_permutation_cases=n_cases,
                identical_complete_remote_branch_traces=dict(streams),
                uncut_ever_disjoint_and_cut_last_crossing_trigger=dict(boundary_events),same_site_controls=interventions)

def prior(out):
    # Original IDs are the H root, its three receivers, then their twelve tips.
    with gzip.open(HERE/'inputs'/'physical_histories.json.gz','rt') as f:logs=json.load(f)
    tree,base=w.fixture();inner=tree[1][0]
    branches=('U','V','R')
    keys=['H',*branches]+[f'{b}.{i}' for b in branches for i in range(4)]
    parents=[-1,0,0,0]+[v for v in (1,2,3) for _ in range(4)]
    start=[frozenset(range(6))]+[frozenset([0,1,2,3+i]) for i in range(3)]
    start+=[frozenset([x]) for i in range(3) for x in (0,1,2,3+i)]
    cache={};conditional=defaultdict(dict);summary=[]
    for row in logs:
        state=tuple(start)
        for op in row['ops'][:-1]:
            if op[0]=='exchange':
                route=swap_worker.Path(state);route.swap_roots(*op[-2:])
                assert all(all(s) and all(s[v]<=s[p] for v,p in enumerate(parents) if v) for s in route.vertices)
                state=route.last
            else:
                _,r,x=op;views=[[i for i,z in enumerate(state) if j in z] for j in range(6)]
                rec=w.engine.atomic(parents,views,x,r+1)
                assert w.verify.verify_atomic(rec)==(rec['delta_h'],rec['trigger'])
                state=tuple(z-{x} if i==r+1 else z for i,z in enumerate(state))
        if state not in cache:
            raw={**base,**dict(zip(keys,state))}
            site,x,after,rec=binary_arms(tree,raw)
            p,q=pair(tree,raw,after)
            cache[state]=(site,x,freeze(p['end']),freeze(q['end']),w.pairs(p['end']),w.pairs(q['end']))
        site,x,e0,e1,k0,k1=cache[state]
        assert [branches[row['receiver']],row['lost']]==[site,x] and (k0,k1)==((1,2,1),(2,3,0))
        first=tuple(row['ops'][0][:5]);donor=row['donor']
        conditional[first][donor]=e1
        summary.append(dict(first=first,donor=donor,cut=[site,x],overlaps=[k0,k1]))
    assert len(logs)==144 and len(conditional)==18
    assert all(len(k)==2 and len(set(k.values()))==1 for k in conditional.values())
    assert len({v[2] for v in cache.values()})==len({v[3] for v in cache.values()})==1
    save(out,'prior_replays.json.gz',summary)
    return dict(physical_histories=len(logs),distinct_pre_cut_states=len(cache),first_exchanges=len(conditional),
                donor_distinguishable_after_normalization=0,canonical_endpoints_per_arm=[1,1])

def scales(out):
    rows=[]
    for m in (1,2,3,4):
        tree,raw=w.family(m);site,x,after,rec=binary_arms(tree,raw)
        p,q=pair(tree,raw,after)
        assert widths(p)==[5*m,4*m,3*m,3*m] and widths(q)==[6*m,6*m,3*m,3*m]
        assert w.pairs(p['end'])==(2*m,2*m,m) and w.pairs(q['end'])==(3*m,3*m,0)
        assert len(raw['G'])==7*m and len(raw['A']&raw['B'])==len(after['A']&after['B'])==m
        rows.append(dict(m=m,sites=len(raw),palette=7*m,source_widths=[4*m,6*m],remote_overlap=[m,0],
                         active_union=[5*m,6*m],moves=[p['steps'],q['steps']],sole_loss=[site,x]))
    save(out,'scale_replays.json',rows)
    return rows

def cost(h,a,b,k):
    return max(a+b-k,h+k)

def exact_cost():
    tested=0
    for h,a,b in product(range(1,13),repeat=3):
        # Count the three kinds of pair-shared labels separately; fill the unused capacities with singleton labels.
        observed={}
        for ha in range(min(h,a)+1):
            for hb in range(min(h-ha,b)+1):
                for ab in range(min(a-ha,b-hb)+1):
                    if not (ha+hb+ab):continue  # the target cover is exactly two
                    active=h+a+b-ha-hb-ab
                    observed[ab]=min(observed.get(ab,active),active)
        assert len(observed)==min(a,b)+1
        for k,active in observed.items():
            assert active==cost(h,a,b,k);tested+=1
    return dict(width_triples=12**3,overlap_constrained_minima=tested)

def pins():
    want={'normalizer/producer.py':'0501a1b32c0a660646ff95ecbb8a37a8f2e04b80',
          'normalizer/verifier.py':'54e23706c170d0bb82c1b78161290145b6b99af7',
          'normalizer/feasibility.py':'9e995e21c9a477034a2fd4be615e28a2551b0bf9',
          'normalizer/coverage.py':'e90576a0285357f62ca2f9d9cac872b2a226e823',
          'normalizer/cover.py':'7680cbacb22eac984f5377ad0b679e95b4632785',
          'atomic/engine.py':'c10ac57f988a439144e21898bd2b33ece0838a9b',
          'atomic/verify.py':'91cd1e507e955683e744fbdbb0745cac19d66cb3',
          'atomic/swap_worker.py':'a4a6407990c36084ab3b6e8e7da9022a4f9d63a8'}
    for name,pin in want.items():
        data=(HERE/name).read_bytes()
        assert hashlib.sha1(('blob '+str(len(data))+'\0').encode()+data).hexdigest()==pin
    return want

def main(out):
    from profile_memory import multiple_parents,all_prior_losses
    out.mkdir(parents=True,exist_ok=True)
    result={'pins':pins(),'witness':controls(out),'prior':prior(out),'scales':scales(out),
            'cost':exact_cost(),'remote_event':marked_receiver(out),'two_parents':multiple_parents(),'loss_census':all_prior_losses(out)}
    save(out,'summary.json',result);print(json.dumps(result,indent=2))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable Python assertions.')
    ap=argparse.ArgumentParser();ap.add_argument('output',type=Path);main(ap.parse_args().output)
